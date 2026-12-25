---
shots:
- id: 86-01
  file: images/86-01-the-panel.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-28-sustainability
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 3
  setup: |
    # The tool's panel, drawn in the Properties editor so crop: properties can frame it.
    import os, sys
    for name in ("CCW_PT_cap", "CCW_PT_shot"):   # left by an earlier, failed run
        stale = getattr(bpy.types, name, None)
        if stale:
            bpy.utils.unregister_class(stale)
    repo = os.path.dirname(os.path.dirname(C._project_dir()))
    sys.path.insert(0, os.path.join(repo, "project", "tools"))
    import corner_curtain_wall
    if not hasattr(bpy.types.Scene, "corner_curtain_wall"):
        corner_curtain_wall.register()
    # The panel as this chapter's ui.py listing has it (Chapter 88 adds the agent bridge's box).
    def draw(self, context):
        props = context.scene.corner_curtain_wall
        layout = self.layout
        layout.use_property_split = True
        layout.prop(props, "mullion_type")
        layout.prop(props, "glass_type")
        layout.prop(props, "module")
        layout.prop(props, "height")
        layout.prop(props, "name")
        container = tool.Root.get_default_container()
        layout.label(text=f"In: {container.Name if container else 'no default container'}", icon="OUTLINER_COLLECTION")
        layout.operator("corner_curtain_wall.add", icon="MOD_LATTICE")
    clone = type("CCW_PT_shot", (bpy.types.Panel,), {"bl_idname": "CCW_PT_shot", "bl_label": "Corner Curtain Wall",
        "bl_space_type": "PROPERTIES", "bl_region_type": "WINDOW", "bl_context": "scene", "draw": draw})
    bpy.utils.register_class(clone)
    bpy.app.driver_namespace["ccw_cap"] = clone
    f = tool.Ifc.get()
    level4 = next(s for s in f.by_type("IfcBuildingStorey") if s.Name == "Level 4")
    from bonsai.core import spatial as spatial_core
    spatial_core.set_default_container(tool.Spatial, container=level4)
    props = bpy.context.scene.corner_curtain_wall
    props.mullion_type = str(next(t for t in f.by_type("IfcMemberType") if t.Name == "MU-60x200").id())
    props.glass_type = str(next(t for t in f.by_type("IfcPlateType") if t.Name == "GL-40").id())
    props.height = 3.0
    props.name = "Level 4 test curtain wall"
    # Step 2's guide: three connected vertices on Level 4, active.
    import bmesh
    z = tool.Root.get_default_container_elevation()
    mesh = bpy.data.meshes.new("Glass line")
    bm = bmesh.new()
    v = [bm.verts.new(p) for p in ((60, 10, z), (60, 0, z), (75, 0, z))]
    bm.edges.new(v[:2]); bm.edges.new(v[1:])
    bm.to_mesh(mesh); bm.free()
    guide = bpy.data.objects.new("Glass line", mesh)
    bpy.context.scene.collection.objects.link(guide)
    C.select(guide)
    C.restore_panels()
    win, screen = C._ws()
    max((a for a in screen.areas if a.type == "PROPERTIES"), key=lambda a: a.x).spaces[0].context = "SCENE"
    C.properties_width(800)
    C.solo(["CCW_PT_shot"])
  teardown: |
    C.unsolo()
    clone = bpy.app.driver_namespace.pop("ccw_cap", None)
    if clone:
        bpy.utils.unregister_class(clone)
    import corner_curtain_wall
    corner_curtain_wall.unregister()
    C.restore_panels()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [136 · Undoable operators, panels and properties](../v1-5-part-17/136.md).

# 86. Writing undoable operators, panels and properties

--8<-- "tested-on.md"

[Chapter 85](85-geometry-from-code.md) wrote `add_corner_curtain_wall`, a function that builds a corner curtain wall in any IFC model. In Bonsai, though, people don't call functions: they draw, select, set a few values in a panel and press a button, and expect ++ctrl+z++ to take it back. This chapter wraps the function as exactly that: a Blender **operator** that Bonsai's undo understands, a **panel** in the Viewport's sidebar, and **properties** that hold its settings. By the end you'll draw a glass line on Building A's Level 4, press **Add Corner Curtain Wall**, and get 40 parametric parts you can select, edit and undo.

The short files are in [`project/tools/corner_curtain_wall/`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/tools/corner_curtain_wall) beside `core.py`.

## Concepts

### Operators, panels and properties

| Blender's piece | What it is | Here |
| --- | --- | --- |
| **Operator** | An action, with an ID like `corner_curtain_wall.add`. A button, a menu item, a shortcut and a script all run it the same way | Build the curtain wall |
| **Panel** | Something that draws buttons and fields in a region of the interface | The sidebar tab *Curtain Wall* |
| **Property group** | A set of typed values stored on a Blender data block and saved with the `.blend` | Types, module, height, name, on the scene |

Every one of Bonsai's own tools is built from these three, and so is every add-on.

### Why Bonsai's operators are different

A Blender operator's `execute` changes Blender data, and Blender's undo snapshots that data. But the IFC model isn't Blender data: it lives in IfcOpenShell, in memory beside Blender. Undo the operator in plain Blender and the Blender objects go back, but the IFC entities stay.

Bonsai solves this with a mix-in class, `tool.Ifc.Operator`. Derive an operator from it, put the work in `_execute` instead of `execute`, and Bonsai wraps every call in an IfcOpenShell transaction ([Chapter 83](83-ifcopenshell-python.md#types-and-occurrences)) and records it in its own history beside Blender's. ++ctrl+z++ then rolls back both. That one line in the class definition is the difference between a tool that's safe to use and one that leaves orphans in the model.

## The settings: `prop.py`

*Blender Python · extension source · register study properties in a clean profile*

```python
"""The tool's settings, stored on the scene so they're remembered between uses.

Licence: GPL-3.0-or-later.
"""
import bpy
import bonsai.tool as tool
import ifcopenshell.util.element

_cache = {}         # Blender needs enum item strings kept alive while they're shown


def _rectangle(material):
    return material.MaterialProfiles and material.MaterialProfiles[0].Profile.is_a("IfcRectangleProfileDef")


def _types(ifc_class, material_class, check=lambda material: True):
    model = tool.Ifc.get()
    if model is None:
        return []
    items = []
    for element_type in sorted(model.by_type(ifc_class), key=lambda t: t.Name or ""):
        material = ifcopenshell.util.element.get_material(element_type)
        if material is not None and material.is_a(material_class) and check(material):
            items.append((str(element_type.id()), element_type.Name or "Unnamed", element_type.Description or ""))
    _cache[ifc_class] = items
    return items


def mullion_types(self, context):
    return _types("IfcMemberType", "IfcMaterialProfileSet", _rectangle)


def glass_types(self, context):
    return _types("IfcPlateType", "IfcMaterialLayerSet")


class CornerCurtainWallProperties(bpy.types.PropertyGroup):
    mullion_type: bpy.props.EnumProperty(name="Mullion Type", items=mullion_types,
                                         description="An IfcMemberType with a rectangular profile")
    glass_type: bpy.props.EnumProperty(name="Glass Type", items=glass_types,
                                       description="An IfcPlateType with a material layer set")
    module: bpy.props.FloatProperty(name="Module", default=1.35, min=0.3, unit="LENGTH",
                                    description="Width of a full panel, centre to centre of the mullions")
    height: bpy.props.FloatProperty(name="Height", default=3.4, min=0.3, unit="LENGTH",
                                    description="From the storey's elevation to the top of the top transom")
    name: bpy.props.StringProperty(name="Name", default="Curtain wall")
```

The two type fields are **dynamic enums**: their choices are worked out from the open model each time they're drawn, so they list only member types with a rectangular profile and plate types with layers. Each choice's value is the type's step ID as a string. That's safe to use within one session; it isn't a GlobalId, and it isn't kept when the model is reloaded, so the enum is worked out afresh then.

`_cache` is a Blender quirk worth knowing. Blender doesn't copy the strings a dynamic enum returns, and if Python frees them while the menu is open, the menu shows garbage or Blender crashes. Keeping a reference to the last list prevents it.

## The action: `operators.py`

*Studio · operator module · writes one assembly through the IFC transaction*

```python
"""The operator: build a corner curtain wall along the active object's path.

Licence: GPL-3.0-or-later.
"""
import bpy
import bonsai.tool as tool
import bonsai.bim.import_ifc as import_ifc
import ifcopenshell.util.element

from .core import CornerError, add_corner_curtain_wall


def path_points(obj):
    """The vertices of a mesh drawn as one open path, in order, in world plan coordinates."""
    mesh = obj.data
    links = {v.index: [] for v in mesh.vertices}
    for edge in mesh.edges:
        a, b = edge.vertices
        links[a].append(b)
        links[b].append(a)
    ends = [i for i, n in links.items() if len(n) == 1]
    if len(ends) != 2 or any(len(n) > 2 for n in links.values()) or len(mesh.edges) != len(mesh.vertices) - 1:
        raise CornerError("draw the glass line as one open path of connected edges")
    order, previous, current = [ends[0]], None, ends[0]
    while len(order) < len(mesh.vertices):
        current, previous = next(n for n in links[current] if n != previous), current
        order.append(current)
    world = obj.matrix_world
    return [tuple((world @ mesh.vertices[i].co)[:2]) for i in order]


def load(elements):
    """Make Blender objects for new IFC elements, as Bonsai does for openings."""
    settings = import_ifc.IfcImportSettings.factory()
    importer = import_ifc.IfcImporter(settings)
    importer.file = tool.Ifc.get()
    importer.calculate_unit_scale()
    importer.process_context_filter()
    importer.material_creator.load_existing_materials()
    importer.create_generic_elements(set(elements))
    for obj in importer.added_data.values():
        tool.Collector.assign(obj, should_clean_users_collection=False)
    return list(importer.added_data.values())


class AddCornerCurtainWall(bpy.types.Operator, tool.Ifc.Operator):
    bl_idname = "corner_curtain_wall.add"
    bl_label = "Add Corner Curtain Wall"
    bl_description = "Build a curtain wall along the active object's path, glazed at its corners"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        if tool.Ifc.get() is None:
            cls.poll_message_set("Open or create an IFC project first")
            return False
        if obj is None or obj.type != "MESH" or tool.Ifc.get_entity(obj):
            cls.poll_message_set("Make a mesh drawn along the glass line the active object; not an IFC element")
            return False
        if tool.Root.get_default_container() is None:
            cls.poll_message_set("Set a default container (a storey) first")
            return False
        return True

    def _execute(self, context):
        props = context.scene.corner_curtain_wall
        model = tool.Ifc.get()
        guide = context.active_object
        try:
            if not props.mullion_type or not props.glass_type:
                raise CornerError("the project needs a mullion type and a glass type")
            wall = add_corner_curtain_wall(
                model, tool.Root.get_default_container(), path_points(guide), props.height,
                model.by_id(int(props.mullion_type)), model.by_id(int(props.glass_type)),
                module=props.module, name=props.name)
        except CornerError as error:
            self.report({"ERROR"}, str(error))
            return {"CANCELLED"}
        objects = load([wall] + list(ifcopenshell.util.element.get_decomposition(wall)))
        guide.hide_set(True)
        for obj in context.selected_objects:
            obj.select_set(False)
        for obj in objects:
            obj.select_set(True)
        context.view_layer.objects.active = tool.Ifc.get_object(wall)
        parts = len(objects) - 1
        self.report({"INFO"}, f"{props.name}: {parts} parts")
```

Line by line, the parts that matter:

- **`bl_options = {"REGISTER", "UNDO"}`**: register it so it appears in the operator search and the *Adjust Last Operation* panel, and push an undo step after it.
- **`poll`** says when the button can be pressed: a project is open, the active object is a mesh that isn't already an IFC element, and there's a default container. `poll_message_set` is what the user reads in the tooltip when it can't be pressed. That's better than an error after they've pressed it.
- **`path_points`** turns the guide mesh into the function's glass line: vertices in path order, in world coordinates, flattened to plan. It refuses a mesh that isn't one open path, with the same `CornerError` as the function's own checks.
- **`_execute`** reads the settings, calls the function, and turns its refusals into an error report. Because every check in `add_corner_curtain_wall` runs before it creates anything, a refusal leaves the model untouched.
- **`load`** makes Blender objects for the new IFC elements. The function built them in IfcOpenShell only; Bonsai's importer, used the way Bonsai itself loads new openings, creates the objects, meshes and materials and puts them in the right collections.

Finally the operator hides the guide, selects the new parts and makes the curtain wall the active object, so the next thing the user does acts on what they just made.

## The panel: `ui.py`

*Blender Python · panel module · exposes the operator in the sidebar*

```python
"""The panel, in the Viewport's sidebar (N), on its own tab.

Licence: GPL-3.0-or-later.
"""
import bpy
import bonsai.tool as tool


class VIEW3D_PT_corner_curtain_wall(bpy.types.Panel):
    bl_label = "Corner Curtain Wall"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Curtain Wall"

    @classmethod
    def poll(cls, context):
        return tool.Ifc.get() is not None

    def draw(self, context):
        props = context.scene.corner_curtain_wall
        layout = self.layout
        layout.use_property_split = True
        layout.prop(props, "mullion_type")
        layout.prop(props, "glass_type")
        layout.prop(props, "module")
        layout.prop(props, "height")
        layout.prop(props, "name")
        container = tool.Root.get_default_container()
        layout.label(text=f"In: {container.Name if container else 'no default container'}", icon="OUTLINER_COLLECTION")
        layout.operator("corner_curtain_wall.add", icon="MOD_LATTICE")
```

`bl_space_type` and `bl_region_type` put it in the Viewport's sidebar, and `bl_category` gives it a tab of its own. `use_property_split` lays the fields out with their labels in a column, as Bonsai's own panels do. The panel shows which storey the wall will go in, because the default container is set elsewhere in Bonsai and is easy to forget.

## Registering it: `__init__.py`

As it stood at this point; [Chapter 87](87-packaging-an-extension.md) adds a version check to `register`, and [Chapter 88](88-mcp-server.md) three more classes.

*Blender Python · package initializer · disable the study extension to unregister*

```python
"""Corner Curtain Wall: a Bonsai tool for curtain walls that turn their corners in glass.

`core` is plain IfcOpenShell and imports nothing from Blender, so it can be used and tested
anywhere. The Blender parts (`prop`, `operator`, `ui`) are imported only when Blender registers
the extension.

Licence: GPL-3.0-or-later.
"""

_classes = []


def register():
    import bpy
    from . import operator, prop, ui

    _classes[:] = [prop.CornerCurtainWallProperties, operator.AddCornerCurtainWall, ui.VIEW3D_PT_corner_curtain_wall]
    for cls in _classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.corner_curtain_wall = bpy.props.PointerProperty(type=prop.CornerCurtainWallProperties)


def unregister():
    import bpy

    del bpy.types.Scene.corner_curtain_wall
    for cls in reversed(_classes):
        bpy.utils.unregister_class(cls)
```

The Blender modules are imported inside `register`, not at the top of the file. That keeps `import corner_curtain_wall.core` working in a plain Python with no Blender, which is what the tests in Chapter 85 need.

## Try it on Building A

Until [Chapter 87](87-packaging-an-extension.md) packages it, load the tool from its folder. In Blender's *Text Editor*, with `ARC-28-sustainability.ifc` open, run:

*Blender Python · disposable undo experiment in background Studio*

```python
import sys
sys.path.insert(0, "/path/to/bonsai-book-v2/project/tools")
import corner_curtain_wall
corner_curtain_wall.register()
```

Then:

1. Make **Level 4** the default container: in *Project Overview › Spatial Decomposition*, click the storey's container icon.
2. Draw the glass line: add a plane, enter Edit Mode, and delete its faces and edges until you have three connected vertices, at (60, 10), (60, 0) and (75, 0) on plan; or add any mesh and shape it into one open path. A mesh made from the snap tools or a traced polyline works the same.
3. With the guide active, open the sidebar (++n++), choose the **Curtain Wall** tab, and set **Mullion Type** `MU-60x200`, **Glass Type** `GL-40`, **Height** 3.0 m and a **Name**.
4. Click **Add Corner Curtain Wall**.

![Screenshot 86-01 · The tool's panel with step 3's settings and the guide active: Mullion Type MU-60x200, Glass Type GL-40, Module 1.4 m, Height 3 m, the name, "In: Level 4", and the Add Corner Curtain Wall button, ready](images/86-01-the-panel.png){ width="800" }

The **Module** field shows 1.4 m, though it's 1.35 m: Blender rounds a length for display to the field's width. Double-click the field to see and edit the full value. To show more digits, give the `FloatProperty` a `precision=`: `precision=2` would show 1.35 m. The tool keeps Blender's default.

In the tested run, that took 0.35 s and made one `IfcCurtainWall` on Level 4 with 40 parts, each with its own object. The guide was hidden, and the wall was the active object.

Now press ++ctrl+z++. The wall, its parts and their objects go. Checking the model's side of that in the test, both of the operator's steps came off Bonsai's history and the model had no curtain wall named *Level 4 test curtain wall* left.

Try a guide with a corner that isn't square. The operator reports *every corner must be a right angle* and the model doesn't change.

!!! note "Testing operators without a screen"
    Everything above was tested in a background Blender (`blender -b`), which can run operators but has no window, so `bpy.ops.ed.undo` can't run there. The test checks undo on the IFC side through Bonsai's own history instead: `IfcStore.undo()` rolls the model back as ++ctrl+z++ would. The Blender side of undo is Blender's own, and is checked by hand.

## Without the mix-in: an experiment

*Why Bonsai's operators are different*, above, says that an operator without `tool.Ifc.Operator` leaves the model behind on undo. It's worth seeing, because the failure isn't the one you'd expect. [`scripts/undo_experiment.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/scripts/undo_experiment.py) loads `ARC-28-sustainability.ifc` in a background Blender with the tool installed, and adds a second operator, `add_plain`: the same work, derived from `bpy.types.Operator` alone, with it in `execute`, as a first add-on usually is. Then it builds walls on Level 4 and undoes them through Bonsai's history, `IfcStore.undo()`, which is what ++ctrl+z++ calls on the IFC side:

*Terminal · run Blender beside the copied script and ARC-28*

```text
$ blender -b --python undo_experiment.py -- ARC-28-sustainability.ifc
                                             Entities  Earlier   Test  History
1. The tool's operator, tool.Ifc.Operator
   after the operator                            +752        0      1        1
   after Ctrl+Z                                    +0        0      0        0
2. An earlier wall, then the plain operator
   after the earlier wall                        +752        1      0        1
   after the plain operator                     +1504        1      1        1
   after Ctrl+Z                                  +752        0      1        0
```

*Entities* counts what's been added to the IFC since the model was loaded; *History*, the steps in Bonsai's undo history.

The first case is the tool as written: one step in the history, 752 entities for the wall and its 40 parts, and undo takes all of them out.

The second case is the trap. An earlier wall is built with the tool's operator, and recorded. Then the plain operator builds the test wall: 752 more entities, and the history doesn't change, because nothing told Bonsai a transaction was happening. Undo then takes back the last step Bonsai *has* recorded, the **earlier** wall. The test wall the user meant to undo stays in the model.

In the interface it would be worse than the table shows, though a background Blender can't run Blender's own undo to prove it. That undo, which ++ctrl+z++ runs at the same time, does know about the plain operator, because the operator is marked `UNDO`, and would take back *its* objects. So after one ++ctrl+z++, the test wall's IFC entities would still be in the model with no objects to show them, and the earlier wall's objects still in the scene with no IFC entities behind them. Neither would show as an error, and the saved file would hold a wall nobody can see, while the scene showed one that isn't in it.

That's the case for the mix-in in one table: it isn't there to make undo work for your operator, but to keep undo from going wrong for every operation in the session.

## Common problems

**The button is greyed out.**
: Hover over it: the tooltip gives `poll`'s reason. Usually the guide isn't active, or no default container is set.

**The type menus are empty.**
: No member type in the project has a rectangular profile set, or no plate type has a layer set. Make them as in [Chapter 24](../part-4-data/24-materials-layers-profiles.md).

**`ValueError: bpy_struct "..." registration error` when you run `register()` twice.**
: The classes are already registered. Run `corner_curtain_wall.unregister()` first, or restart Blender.

**The wall is in the wrong place, or very small.**
: The guide object has a rotation or scale that wasn't applied, and its vertices aren't where you think. `path_points` uses world coordinates, so what you see is what you get; check the guide's vertices in the sidebar's *Item* tab.

**Undo leaves the parts behind.**
: The operator doesn't derive from `tool.Ifc.Operator`, or it does its work in `execute` instead of `_execute`.

## Checkpoint

No checkpoint: the Level 4 wall was a test. The operator, panel and properties are in `project/tools/corner_curtain_wall/`.

## Next

[Chapter 87](87-packaging-an-extension.md) packages the folder as a Blender extension that anyone can install, pinned to the Bonsai it was tested with.

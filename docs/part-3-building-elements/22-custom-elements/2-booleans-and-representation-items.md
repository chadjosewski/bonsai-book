---
shots:
- id: 22-2-00
  file: ../images/22-2-00-sloped-cut.svg
  kind: diagram
  status: manual
- id: 22-2-01
  file: ../images/22-2-01-add-item-for-a-wall.png
  kind: ui
  status: recipe
  checkpoint: 22-custom-elements
  crop:
  - 990
  - 288
  - 1245
  - 373
  wait: 3
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import math, mathutils
    import ifcopenshell.util.element as E
    C.restore_panels()
    C.properties_width(610)


    def box(o):
        vs = [o.matrix_world @ mathutils.Vector(v) for v in o.bound_box]
        return [min(v[i] for v in vs) for i in range(3)], [max(v[i] for v in vs) for i in range(3)]


    wall = next(o for e in tool.Ifc.get().by_type("IfcWall")
                if (c := E.get_container(e)) and c.Name == "Level 2" and (o := tool.Ifc.get_object(e)) and box(o)[0][0] > 17)
    top = box(wall)[1][2]
    for e in tool.Ifc.get().by_type("IfcSpace"):
        tool.Ifc.get_object(e).hide_set(True)
    C.select(wall)
    from bonsai.bim.module.geometry.data import ViewportData
    ViewportData.is_loaded = False
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, active_object=wall, object=wall, selected_objects=[wall]):
        bpy.ops.bim.import_representation_items()
    gp = tool.Geometry.get_geometry_props()
    body = [i.obj for i in gp.item_objs if i.obj][0]
    C.select(body)
    C.popup("BIM_MT_add_representation_item", 1200, 1700)
  teardown: |
    gp = tool.Geometry.get_geometry_props()
    if gp.mode != "OBJECT":
        win, area, region = C.v3()
        with bpy.context.temp_override(window=win, area=area, region=region):
            gp.mode = "OBJECT"
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    C.close_popups()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 22-2-02
  file: ../images/22-2-02-half-space-added.png
  kind: ui
  status: recipe
  checkpoint: 22-custom-elements
  crop: &id001
  - 1100
  - 300
  - 2950
  - 1700
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import math, mathutils
    import ifcopenshell.util.element as E
    C.restore_panels()
    C.properties_width(610)


    def box(o):
        vs = [o.matrix_world @ mathutils.Vector(v) for v in o.bound_box]
        return [min(v[i] for v in vs) for i in range(3)], [max(v[i] for v in vs) for i in range(3)]


    wall = next(o for e in tool.Ifc.get().by_type("IfcWall")
                if (c := E.get_container(e)) and c.Name == "Level 2" and (o := tool.Ifc.get_object(e)) and box(o)[0][0] > 17)
    top = box(wall)[1][2]
    for e in tool.Ifc.get().by_type("IfcSpace"):
        tool.Ifc.get_object(e).hide_set(True)
    C.select(wall)
    from bonsai.bim.module.geometry.data import ViewportData
    ViewportData.is_loaded = False
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, active_object=wall, object=wall, selected_objects=[wall]):
        bpy.ops.bim.import_representation_items()
    gp = tool.Geometry.get_geometry_props()
    body = [i.obj for i in gp.item_objs if i.obj][0]
    C.select(body)
    bpy.context.scene.cursor.location = (18, 6, top - 0.6)
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.add_half_space_solid_item()
    half = next(o for i in gp.item_objs if (o := i.obj) and tool.Geometry.get_active_representation(o).is_a("IfcHalfSpaceSolid"))
    C.select(half)
    C.view((18, 6, top - 1.5), azimuth=60, elevation=20, distance=20, overlays=True)
  teardown: |
    gp = tool.Geometry.get_geometry_props()
    if gp.mode != "OBJECT":
        win, area, region = C.v3()
        with bpy.context.temp_override(window=win, area=area, region=region):
            gp.mode = "OBJECT"
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    C.close_popups()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 22-2-03
  file: ../images/22-2-03-sloped-wall-top.png
  kind: ui
  status: recipe
  checkpoint: 22-custom-elements
  crop: *id001
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import math, mathutils
    import ifcopenshell.util.element as E
    C.restore_panels()
    C.properties_width(610)


    def box(o):
        vs = [o.matrix_world @ mathutils.Vector(v) for v in o.bound_box]
        return [min(v[i] for v in vs) for i in range(3)], [max(v[i] for v in vs) for i in range(3)]


    wall = next(o for e in tool.Ifc.get().by_type("IfcWall")
                if (c := E.get_container(e)) and c.Name == "Level 2" and (o := tool.Ifc.get_object(e)) and box(o)[0][0] > 17)
    top = box(wall)[1][2]
    for e in tool.Ifc.get().by_type("IfcSpace"):
        tool.Ifc.get_object(e).hide_set(True)
    C.select(wall)
    from bonsai.bim.module.geometry.data import ViewportData
    ViewportData.is_loaded = False
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, active_object=wall, object=wall, selected_objects=[wall]):
        bpy.ops.bim.import_representation_items()
    gp = tool.Geometry.get_geometry_props()
    body = [i.obj for i in gp.item_objs if i.obj][0]
    C.select(body)
    bpy.context.scene.cursor.location = (18, 6, top - 0.6)
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.add_half_space_solid_item()
    half = next(o for i in gp.item_objs if (o := i.obj) and tool.Geometry.get_active_representation(o).is_a("IfcHalfSpaceSolid"))
    pivot = half.matrix_world.translation.copy()
    half.matrix_world = (mathutils.Matrix.Translation(pivot) @ mathutils.Matrix.Rotation(math.radians(-8), 4, "X")
                         @ mathutils.Matrix.Translation(-pivot) @ half.matrix_world)
    C.select(body)            # selecting another object makes Bonsai save the moved item
    tool.Geometry.sync_item_positions()
    with bpy.context.temp_override(window=win, area=area, region=region):
        gp.mode = "OBJECT"
    C.select(wall)
    C.view((18, 6, top - 1.5), azimuth=60, elevation=20, distance=20, overlays=True)
  teardown: |
    gp = tool.Geometry.get_geometry_props()
    if gp.mode != "OBJECT":
        win, area, region = C.v3()
        with bpy.context.temp_override(window=win, area=area, region=region):
            gp.mode = "OBJECT"
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    C.close_popups()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 22-2-04
  file: ../images/22-2-04-booleans-panel.png
  kind: ui
  status: recipe
  checkpoint: 22-custom-elements
  crop: properties
  wait: 3
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import math, mathutils
    import ifcopenshell.util.element as E
    C.restore_panels()
    C.properties_width(610)


    def box(o):
        vs = [o.matrix_world @ mathutils.Vector(v) for v in o.bound_box]
        return [min(v[i] for v in vs) for i in range(3)], [max(v[i] for v in vs) for i in range(3)]


    wall = next(o for e in tool.Ifc.get().by_type("IfcWall")
                if (c := E.get_container(e)) and c.Name == "Level 2" and (o := tool.Ifc.get_object(e)) and box(o)[0][0] > 17)
    top = box(wall)[1][2]
    for e in tool.Ifc.get().by_type("IfcSpace"):
        tool.Ifc.get_object(e).hide_set(True)
    C.select(wall)
    from bonsai.bim.module.geometry.data import ViewportData
    ViewportData.is_loaded = False
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, active_object=wall, object=wall, selected_objects=[wall]):
        bpy.ops.bim.import_representation_items()
    gp = tool.Geometry.get_geometry_props()
    body = [i.obj for i in gp.item_objs if i.obj][0]
    C.select(body)
    bpy.context.scene.cursor.location = (18, 6, top - 0.6)
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.add_half_space_solid_item()
    half = next(o for i in gp.item_objs if (o := i.obj) and tool.Geometry.get_active_representation(o).is_a("IfcHalfSpaceSolid"))
    pivot = half.matrix_world.translation.copy()
    half.matrix_world = (mathutils.Matrix.Translation(pivot) @ mathutils.Matrix.Rotation(math.radians(-8), 4, "X")
                         @ mathutils.Matrix.Translation(-pivot) @ half.matrix_world)
    C.select(body)            # selecting another object makes Bonsai save the moved item
    tool.Geometry.sync_item_positions()
    with bpy.context.temp_override(window=win, area=area, region=region):
        gp.mode = "OBJECT"
    C.select(wall)
    C.tab("GEOMETRY")
    C.open_panels(["BIM_PT_tab_geometric_relationships"], ["BIM_PT_tab_geometric_relationships", "BIM_PT_booleans"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_booleans"])
    C.pscroll(-3000)
  teardown: |
    gp = tool.Geometry.get_geometry_props()
    if gp.mode != "OBJECT":
        win, area, region = C.v3()
        with bpy.context.temp_override(window=win, area=area, region=region):
            gp.mode = "OBJECT"
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    C.close_popups()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [28 · Booleans, representation items and repair](../../v1-5-part-03/028.md).


# 22.2 Booleans and representation items

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

An element's shape in IFC isn't one mesh. It's a list of **representation items**, each a piece of geometry of a particular kind: an extrusion of a profile, a set of faces, a curve. A **boolean** combines two items into one: one cuts another, adds to it, or keeps only where they overlap. A wall trimmed under a sloping roof, a column with a notch, a slab with a chamfered edge are all booleans.

Chapter 22 showed the *Representations*, *Representation Items* and *Representation Utilities* panels, which list an element's shape. This sub-chapter edits it: in **IFC Item Mode**, which Chapter 5.1 introduced, you add items and booleans, and move them in the Viewport.

Open [`22-custom-elements.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/22-custom-elements.ifc). The exercise isn't part of the checkpoints, so save under another name, or close without saving.

## Booleans or openings?

Both cut a shape, and they're stored differently:

| | Opening | Boolean |
| --- | --- | --- |
| Is | An element of its own (`IfcOpeningElement`), with a name and properties | Part of the shape of the element it cuts |
| Can hold | A door or window | Nothing |
| Shows in schedules and quantities | As an opening, and many take-off rules deduct openings | Only as a smaller shape |
| Use for | Holes something goes into, and holes that must be listed or tracked | Trimming, notching and shaping an element |

Doors and windows make their openings for you ([Chapter 18](../18-openings-doors-windows.md)). This sub-chapter is about the other kind.

## IFC Item Mode

Select an element and press ++tab++ (or choose **IFC Item Mode** from the drop-down on the right of the Viewport header). Bonsai hides the element and shows each of its items as an object of its own, named after its class, such as `IfcExtrudedAreaSolid`. Then:

| To | Do this |
| --- | --- |
| Select an item | Click it |
| Move or turn an item | ++g++ and ++r++. Bonsai writes the new position when you select something else |
| Add an item | ++shift+a++ with the pointer over the Viewport, for **Add Item** (below) |
| Edit an item's mesh | Select it and press ++tab++ again, for IFC Edit Mode. Only items Bonsai can edit as a mesh or a profile |
| Leave | ++esc++, or ++tab++ with nothing selected |

**Add Item** offers what the shape can take. For a shape made of faces, such as the shop counter, it offers mesh primitives (**Mesh Plane**, **Mesh Cube** and so on) and **Half Space Solid**. For an extrusion, it offers an extruded cube and cylinder, and **Half Space Solid**. For an element built from a material layer set or a profile set, such as the KMU walls, it offers **Half Space Solid** only, because the rest of the shape comes from the layers:

![Screenshot 22-2-01 · Add Item for a wall: only Half Space Solid](../images/22-2-01-add-item-for-a-wall.png){ width="255" }

New items appear at the 3D cursor.

## Cut a wall with a half space

A **half space** is a plane that divides the world in two: everything on one side of it is cut away. It's the standard way to trim an element under a roof or along a slope, and the item to use for layered walls.

Give the east wall of Level 2 a sloping top:

1. Select the east wall on Level 2. Hide Level 2's space first if it gets in the way.
2. Press ++tab++. The wall shows its one item, an `IfcExtrudedAreaSolid`. Select it.
3. Put the 3D cursor where the cut should pivot: halfway along the wall, 0.6 m below its top. Type it in *Sidebar (++n++) › View › 3D Cursor › Location*: X `18`, Y `6`, Z `9.58` (the wall's top is at +10.18).
4. Press ++shift+a++ and choose **Half Space Solid**.

Bonsai adds a level half space at the 3D cursor and subtracts it from the wall straight away. Everything above it is cut off. The small square at the cursor is the half space:

![Screenshot 22-2-02 · The east wall of Level 2 with a half space 0.6 m below its top, in IFC Item Mode](../images/22-2-02-half-space-added.png){ width="925" }

5. Select the half space (the square) and turn it about the global X axis: ++r++ ++x++ `-8` ++enter++. The sign matters: −8° makes the cut fall towards the north end of the wall (higher Y); +8° would make it fall towards the south. The cut turns with it.
6. Select the wall's item again, so Bonsai writes the half space's new angle, then press ++esc++ to leave Item Mode.

The wall's top now falls 8° towards the north:

![Screenshot 22-2-03 · The wall with its sloping top, back in IFC Object Mode](../images/22-2-03-sloped-wall-top.png){ width="925" }

Look at the south end. From the pivot, half the wall's length is 6 m, and over 6 m an 8° slope rises 6 × tan 8° ≈ 0.84 m, more than the 0.6 m between the pivot and the wall's top. So for the first 1.7 m or so from the south end, the cutting plane is above the wall and cuts nothing: the top stays flat there, then slopes down to +8.74 at the north end. For one uninterrupted slope, put the pivot at the south end instead (Y `0`).

![The east wall seen from the east: the cutting plane turns −8° about the 3D cursor at (18, 6, 9.58); for the first 1.73 m from the south end it's above the wall, so the top stays flat there](../images/22-2-00-sloped-cut.svg){ width="800" }

In a real project the top would meet the roof. Leave the gap here: the exercise is about the boolean.

## The Booleans panel

In *Properties › Geometry and Materials › Geometric Relationships*, open **Booleans**. With the wall selected, it counts its booleans:

![Screenshot 22-2-04 · One boolean on the wall, and it's manual](../images/22-2-04-booleans-panel.png){ width="610" }

| Control | What it does |
| --- | --- |
| *N Booleans Found (N Manual)* | How many booleans the shape has. Bonsai makes some itself, such as a wall cut by a roof it's connected to, and remakes them when things move. **Manual** ones, like yours, are left alone |
| **Enable Editing Booleans** (arrow) | Lists the booleans, to select or remove them. Works in IFC Item Mode only |
| **Mark Booleans as Manual** (pin) | Makes every boolean on the shape manual, so Bonsai stops remaking them. Click again to unmark |

While you're editing booleans (in Item Mode, after clicking the arrow):

| Control | What it does |
| --- | --- |
| Operation | **DIFFERENCE** (cut away), **UNION** (add) or **INTERSECTION** (keep only the overlap). Used by the + beside it |
| **Add Boolean** (+) | Combines the selected items: the other selected items are applied to the active one with the operation |
| List | The booleans, nested where a boolean is itself an operand of another |
| **Select Boolean** (arrow) | Selects the highlighted boolean's operand in the Viewport. ++shift++-click selects every level of nested booleans |
| **Remove Boolean** (X) | Removes the highlighted boolean. The cut goes, and its operand becomes a separate item again |

### Booleans between two items

**Half Space Solid** adds its boolean straight away. With any other item, you combine them yourself. For example, to cut a notch out of the shop counter:

1. Select the counter and press ++tab++.
2. Put the 3D cursor at a corner, press ++shift+a++ and add a **Mesh Cube**. It's 0.5 m across, centred on the cursor.
3. Click the cube, then ++shift++-click the counter's own item, so the counter's item is active (the last one selected).
4. In **Booleans**, click the arrow to edit them, choose **DIFFERENCE**, and click **+**.

The cube disappears into the counter's shape as a cut. **UNION** would add it instead, and **INTERSECTION** would leave only the part of the counter inside the cube.

## Representation items in the Properties editor

*Geometry and Materials › Representation › Representation Items* lists the items of the active representation, the way Item Mode shows them in the Viewport. Click the arrow to load the list. For the highlighted item, it shows and sets its surface style, its presentation layer and its shape aspect, the named part of the shape it belongs to, such as a window's frame or glazing. Remove an item with the X. [Reference › Representation Items](../../reference/geometry-and-materials.md#representation-items) lists every control.

## Common problems

**++tab++ entered aggregate mode.** The element is part of an aggregate ([Chapter 10.1](../../part-2-project-setup/10-spatial-structure/1-assemblies-and-nesting.md)). Use the drop-down in the Viewport header to choose **IFC Item Mode**.

**The half space cut away the wrong side.** Turn it over: select it and press ++r++ ++x++ `180` ++enter++.

**Moving an item did nothing to the shape.** Bonsai writes the new position when you select something else. Click another item.

**The + in Booleans is greyed out or says *At least 2 objects need to be selected*.** Select two items, in Item Mode.

**A boolean came back after I removed it.** It's one Bonsai makes, such as the cut where a wall meets a roof. Remove the connection that causes it, or mark the booleans as manual first.

Next: [Part 4 · Data](../../part-4-data/index.md) starts with [Chapter 23](../../part-4-data/23-types-and-occurrences.md): types and occurrences.

---
shots:
- id: 21-1-01
  file: ../images/21-1-01-boundaries-by-element.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop: &id001
  - 683
  - 77
  - 3171
  - 2015
  wait: 5
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    space = next(s for s in f.by_type("IfcSpace") if s.Name == "0.01")
    so = tool.Ifc.get_object(space)
    so.hide_set(False)
    so.hide_viewport = False
    C.select(so)
    tool.Model.get_model_props().boundary_class = "IfcRelSpaceBoundary2ndLevel"
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.add_boundary()
    bobjs = {b: tool.Ifc.get_object(b) for b in space.BoundedBy}
    def solo_boundaries():
        for e in f.by_type("IfcProduct"):
            o = tool.Ifc.get_object(e)
            if o and (e.is_a("IfcElement") or e.is_a("IfcSpace")):
                o.hide_set(True)
        for o in bpy.context.selected_objects:
            o.select_set(False)
    solo_boundaries()
    from bonsai.bim.module.boundary.decorator import BoundaryDecorator
    BoundaryDecorator.uninstall()
    bpy.ops.bim.colour_by_related_building_element()
    C.view((9, 6, 1.5), azimuth=200, elevation=35, distance=25, overlays=True)
    def _obj_colour():
        win, area, region = C.v3()
        area.spaces[0].shading.color_type = "OBJECT"
        for b, o in bobjs.items():
            o.color = __import__("bonsai.bim.module.boundary.operator", fromlist=["x"]).get_colour(b)
    bpy.app.timers.register(_obj_colour, first_interval=1.0)
  teardown: |
    from bonsai.bim.module.boundary.decorator import BoundaryDecorator
    BoundaryDecorator.uninstall()
    win, area, region = C.v3()
    area.spaces[0].shading.color_type = "MATERIAL"
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 21-1-02
  file: ../images/21-1-02-boundaries-decorated.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop: *id001
  wait: 5
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    space = next(s for s in f.by_type("IfcSpace") if s.Name == "0.01")
    so = tool.Ifc.get_object(space)
    so.hide_set(False)
    so.hide_viewport = False
    C.select(so)
    tool.Model.get_model_props().boundary_class = "IfcRelSpaceBoundary2ndLevel"
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.add_boundary()
    bobjs = {b: tool.Ifc.get_object(b) for b in space.BoundedBy}
    def solo_boundaries():
        for e in f.by_type("IfcProduct"):
            o = tool.Ifc.get_object(e)
            if o and (e.is_a("IfcElement") or e.is_a("IfcSpace")):
                o.hide_set(True)
        for o in bpy.context.selected_objects:
            o.select_set(False)
    solo_boundaries()
    C.view((9, 6, 1.5), azimuth=200, elevation=35, distance=25, overlays=True)
  teardown: |
    from bonsai.bim.module.boundary.decorator import BoundaryDecorator
    BoundaryDecorator.uninstall()
    win, area, region = C.v3()
    area.spaces[0].shading.color_type = "MATERIAL"
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 21-1-03
  file: ../images/21-1-03-space-boundaries-panel.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop: properties
  wait: 5
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    space = next(s for s in f.by_type("IfcSpace") if s.Name == "0.01")
    so = tool.Ifc.get_object(space)
    so.hide_set(False)
    so.hide_viewport = False
    C.select(so)
    tool.Model.get_model_props().boundary_class = "IfcRelSpaceBoundary2ndLevel"
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.add_boundary()
    bobjs = {b: tool.Ifc.get_object(b) for b in space.BoundedBy}
    def solo_boundaries():
        for e in f.by_type("IfcProduct"):
            o = tool.Ifc.get_object(e)
            if o and (e.is_a("IfcElement") or e.is_a("IfcSpace")):
                o.hide_set(True)
        for o in bpy.context.selected_objects:
            o.select_set(False)
    C.select(so)
    C.tab("GEOMETRY")
    C.open_panels(["BIM_PT_tab_geometric_relationships"], ["BIM_PT_tab_geometric_relationships", "BIM_PT_SpaceBoundaries"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_SpaceBoundaries"])
    C.pscroll(-3000)
  teardown: |
    from bonsai.bim.module.boundary.decorator import BoundaryDecorator
    BoundaryDecorator.uninstall()
    win, area, region = C.v3()
    area.spaces[0].shading.color_type = "MATERIAL"
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 21-1-04
  file: ../images/21-1-04-boundary-panel.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop: properties
  wait: 5
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    space = next(s for s in f.by_type("IfcSpace") if s.Name == "0.01")
    so = tool.Ifc.get_object(space)
    so.hide_set(False)
    so.hide_viewport = False
    C.select(so)
    tool.Model.get_model_props().boundary_class = "IfcRelSpaceBoundary2ndLevel"
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.add_boundary()
    bobjs = {b: tool.Ifc.get_object(b) for b in space.BoundedBy}
    def solo_boundaries():
        for e in f.by_type("IfcProduct"):
            o = tool.Ifc.get_object(e)
            if o and (e.is_a("IfcElement") or e.is_a("IfcSpace")):
                o.hide_set(True)
        for o in bpy.context.selected_objects:
            o.select_set(False)
    b = next(b for b in space.BoundedBy if b.RelatedBuildingElement and b.RelatedBuildingElement.is_a("IfcWindow"))
    C.select(bobjs[b])
    C.tab("GEOMETRY")
    C.open_panels(["BIM_PT_tab_geometric_relationships"], ["BIM_PT_tab_geometric_relationships", "BIM_PT_Boundary"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_Boundary"])
    C.pscroll(-3000)
  teardown: |
    from bonsai.bim.module.boundary.decorator import BoundaryDecorator
    BoundaryDecorator.uninstall()
    win, area, region = C.v3()
    area.spaces[0].shading.color_type = "MATERIAL"
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [25 · Space boundaries and adjoining elements](../../v1-5-part-03/025.md).


# 21.1 Space boundaries

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

A space knows its own shape. A **space boundary** records where that shape touches the building: this face of the shop is the inside of the south wall, this patch of it is a window, the floor is the ground slab. Energy and daylight analysis need exactly that, because heat and light pass through particular walls and windows, not through "the shop". Facility management and quantity rules can use it too, for example to find the wall area each room is responsible for.

This sub-chapter generates the shop's boundaries, shows them, and explains what each one records. Open [`21-spaces.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/21-spaces.ifc). Don't save the result over the checkpoint: later chapters don't expect boundaries in it.

## What a boundary records

In IFC a space boundary is a relationship, `IfcRelSpaceBoundary`, with a surface of its own:

| Attribute | Holds |
| --- | --- |
| **RelatingSpace** | The space it bounds |
| **RelatedBuildingElement** | The wall, slab, window or door on the other side |
| **ConnectionGeometry** | The surface itself, a flat face on the space's side |
| **PhysicalOrVirtualBoundary** | `PHYSICAL` for a real element, `VIRTUAL` for an imaginary line between two spaces that share a room, such as a kitchen area in an open-plan office |
| **InternalOrExternalBoundary** | Whether the other side is another space (`INTERNAL`), outside (`EXTERNAL`), the ground (`EXTERNAL_EARTH`), water or fire wall, or `NOTDEFINED` |
| **ParentBoundary** | For a window's or door's boundary: the wall's boundary it sits in |
| **CorrespondingBoundary** | For an internal wall: the matching boundary of the space on the other side |

IFC4 has three classes of boundary. Plain `IfcRelSpaceBoundary` says nothing about the level of detail. **1st level** boundaries (`IfcRelSpaceBoundary1stLevel`) follow each element the space touches, but ignore what's on the other side. **2nd level** boundaries (`IfcRelSpaceBoundary2ndLevel`) are split wherever the other side changes, so every piece faces exactly one thing, which is what energy analysis needs. Choose 2nd level unless the software you're sending the model to asks for something else.

## Generate the shop's boundaries

1. In the Viewport, show the spaces if they're hidden: ++shift+h++ with the space tool active ([Chapter 21](index.md#the-spatial-tool) has the tool).
2. Select the shop, space *0.01*, alone.
3. In the space tool's settings, set the class drop-down beside **Add Boundary** to **IfcRelSpaceBoundary2ndLevel**.
4. Click **Add Boundary**, or press ++shift+b++.

Bonsai looks for walls, slabs and virtual elements within 10 cm of the space, finds the faces that lie flat against one of the space's faces (parallel, facing the other way, and less than 5 cm apart) and makes a boundary from each overlap. For every opening in a wall boundary it adds a boundary for the window or door that fills it, with the wall's boundary as its parent. Then it loads the new boundaries as objects and selects them.

The shop gets eight:

- four walls, one on each side;
- two windows and one door, all in the south wall along grid A (y = 0), the shop front;
- the ground floor slab.

There's no ceiling boundary. The space is only 3.0 m high ([Chapter 21](index.md#generate-the-spaces)), so its top face is about 0.8 m below the Level 1 slab, far outside the 10 cm Bonsai searches. Give a space its real height and it gets a ceiling boundary too.

![Screenshot 21-1-01 · The shop's boundaries, coloured by what they face: walls orange, the slab beige, windows blue, the door white. The spaces and elements are hidden](../images/21-1-01-boundaries-by-element.png){ width="925" }

The screenshot shows them with everything else hidden, coloured by element. **Apply Colour Based on Related Building Elements** (the brush in *Project Overview › Geometry › Space Boundaries*) colours each boundary by what it faces: walls orange, windows blue, doors white, slabs beige, roofs green, virtual boundaries magenta, and anything without an element red. It switches the Viewport to object colours; set *Viewport Shading › Color* back to **Material** afterwards.

The window and door boundaries lie exactly on the wall's, so they flicker in the Viewport. That's expected: the wall's boundary is its whole face, openings included, and each window boundary says which part of that face is glass.

**The boundaries' sides.** The shop's wall boundaries are `NOTDEFINED`, not `EXTERNAL`. Bonsai sets the side from the wall's `Pset_WallCommon.IsExternal`, which these walls don't have yet; [Chapter 27](../../part-4-data/27-bulk-editing.md) adds it. The slab's boundary is `EXTERNAL_EARTH`, because the ground floor slab's predefined type is `BASESLAB`. Generate the boundaries after the properties are in, or edit the sides afterwards (below).

There's no ceiling boundary: the top of the shop isn't within 5 cm of the underside of Level 1's slab, and a boundary is only made where the faces are that close.

## Show, hide and decorate

Boundaries are objects only while they're loaded. Selecting them, colouring them and saving don't need them loaded; seeing them does.

| To | Do this |
| --- | --- |
| Show the boundaries of the selected spaces | ++alt+b++, or **Load Selected Space Boundaries** in the Space Boundaries panel (below) |
| Hide them again | ++alt+b++ again |
| Show every boundary in the project | **Load All Project Space Boundaries** in *Project Overview › Geometry › Space Boundaries* |
| Outline them | ++alt+v++ (**Toggle Boundaries Decorations**) |

Decorations draw each loaded boundary as an outlined, see-through patch in Bonsai's decorator colours, with selected boundaries in the selection colour (both are set in Bonsai's preferences, [Reference › Preferences](../../reference/preferences.md)). They make boundaries easy to see against the walls without hiding anything.

![Screenshot 21-1-02 · The same boundaries with decorations on](../images/21-1-02-boundaries-decorated.png){ width="925" }

## The Space Boundaries panel

Select the shop and open *Geometry and Materials › Geometric Relationships › Space Boundaries*.

![Screenshot 21-1-03 · The shop's eight boundaries](../images/21-1-03-space-boundaries-panel.png){ width="610" }

**Load Selected Space Boundaries** loads them, and the arrow beside it selects them all. Each row is one boundary: its ID, and the element it faces. The arrow at the end loads and selects that one.

## One boundary

Select one boundary, here the first window's, and the same tab shows a **Space Boundary** panel instead.

![Screenshot 21-1-04 · A window's boundary: its space, its window, and the wall boundary it sits in](../images/21-1-04-boundary-panel.png){ width="610" }

| Part | Does |
| --- | --- |
| **Edit** | Lets you change the space, the element, the parent and corresponding boundaries, and the two sides. **Save Attributes** saves |
| Buttons beside a space or element | Select it; select all its boundaries; select the boundaries of every element of the same type |
| Button beside a parent boundary | Selects it |
| **Update Boundary Geometry** | After you've reshaped a boundary in edit mode (++tab++ on it), writes the new shape back to IFC |

To make a boundary by hand, for example against a column the automatic search doesn't use, select the space and the element and press ++shift+b++. Bonsai uses the face of the space nearest the element, if one is within 1 m of it.

## Common problems

**Add Boundary says no building elements were found.** Nothing is within 10 cm of the space. Check that the space reaches the walls: **Regen** (++shift+g++) reshapes it to them.

**A wall is missing from the boundaries.** Its face isn't parallel to the space's face, or is more than 5 cm away, for example because the space was drawn to the wall's centre line. Make the space touch the wall's inside face, or add the boundary by hand.

**Columns aren't boundaries.** The automatic search uses walls, slabs and virtual elements only. Add a column's boundary by hand.

**Every boundary is `NOTDEFINED`.** The walls and slabs have no `IsExternal` property. Add it, delete the boundaries and generate them again, or edit each one.

Next: [Chapter 22](../22-custom-elements/index.md) covers elements that don't have a dedicated tool.

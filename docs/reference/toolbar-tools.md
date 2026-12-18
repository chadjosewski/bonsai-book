---
shots:
- id: tt-01
  file: images/tt-01-multi-object-tool.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None

    C.properties_width(610)
    C.tool_panel("bim.bim_tool")
  teardown: |
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 145
      r: 20
    - badge: '2'
      at:
      - 1200
      - 145
      r: 20
    - badge: '3'
      at:
      - 20
      - 224
      r: 20
    - badge: '4'
      at:
      - 1091
      - 182
      r: 20
    - badge: '5'
      at:
      - 1150
      - 182
      r: 20
    - badge: '6'
      at:
      - 20
      - 306
      r: 20
    - badge: '7'
      at:
      - 20
      - 473
      r: 20
    - badge: '8'
      at:
      - 20
      - 744
      r: 20
    - badge: '9'
      at:
      - 851
      - 700
      r: 20
    - badge: '10'
      at:
      - 20
      - 852
      r: 20
    - badge: '11'
      at:
      - 20
      - 1150
      r: 20
- id: tt-02
  file: images/tt-02-wall-tool.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None

    C.properties_width(610)
    C.tool_panel("bim.wall_tool")
  teardown: |
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 165
      r: 20
    - badge: '2'
      at:
      - 1087
      - 122
      r: 20
    - badge: '3'
      at:
      - 1146
      - 122
      r: 20
    - badge: '4'
      at:
      - 20
      - 247
      r: 20
    - badge: '5'
      at:
      - 20
      - 331
      r: 20
    - badge: '6'
      at:
      - 20
      - 412
      r: 20
    - badge: '7'
      at:
      - 20
      - 488
      r: 20
    - badge: '8'
      at:
      - 20
      - 552
      r: 20
    - badge: '9'
      at:
      - 20
      - 615
      r: 20
- id: tt-03
  file: images/tt-03-wall-tool-wall.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    o = C.obj("IfcWall"); C.select(o)
    C.properties_width(610)
    C.tool_panel("bim.wall_tool")
  teardown: |
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 291
      r: 20
    - badge: '2'
      at:
      - 20
      - 355
      r: 20
    - badge: '3'
      at:
      - 20
      - 420
      r: 20
    - badge: '4'
      at:
      - 20
      - 482
      r: 20
    - badge: '5'
      at:
      - 1200
      - 291
      r: 20
    - badge: '6'
      at:
      - 20
      - 611
      r: 20
    - badge: '7'
      at:
      - 20
      - 675
      r: 20
    - badge: '8'
      at:
      - 20
      - 739
      r: 20
    - badge: '9'
      at:
      - 20
      - 803
      r: 20
    - badge: '10'
      at:
      - 20
      - 866
      r: 20
    - badge: '11'
      at:
      - 20
      - 930
      r: 20
    - badge: '12'
      at:
      - 20
      - 994
      r: 20
    - badge: '13'
      at:
      - 20
      - 1058
      r: 20
    - badge: '14'
      at:
      - 20
      - 1122
      r: 20
    - badge: '15'
      at:
      - 20
      - 1185
      r: 20
    - badge: '16'
      at:
      - 20
      - 1314
      r: 20
    - badge: '17'
      at:
      - 20
      - 1378
      r: 20
    - badge: '18'
      at:
      - 20
      - 1441
      r: 20
    - badge: '19'
      at:
      - 20
      - 1505
      r: 20
    - badge: '20'
      at:
      - 20
      - 1632
      r: 20
    - badge: '21'
      at:
      - 20
      - 1696
      r: 20
    - badge: '22'
      at:
      - 20
      - 1823
      r: 20
    - badge: '23'
      at:
      - 20
      - 1951
      r: 20
    - badge: '24'
      at:
      - 20
      - 2015
      r: 20
    - badge: '25'
      at:
      - 1085
      - 575
      r: 20
- id: tt-04
  file: images/tt-04-slab-tool-slab.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    o = C.obj("IfcSlab"); C.select(o)
    C.properties_width(610)
    C.tool_panel("bim.slab_tool")
  teardown: |
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 291
      r: 20
    - badge: '2'
      at:
      - 1200
      - 291
      r: 20
    - badge: '3'
      at:
      - 20
      - 1186
      r: 20
- id: tt-05
  file: images/tt-05-beam-tool-beam.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    o = C.obj("IfcBeam"); C.select(o)
    C.properties_width(610)
    C.tool_panel("bim.beam_tool")
  teardown: |
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 291
      r: 20
    - badge: '2'
      at:
      - 20
      - 356
      r: 20
    - badge: '3'
      at:
      - 20
      - 675
      r: 20
    - badge: '4'
      at:
      - 20
      - 738
      r: 20
    - badge: '5'
      at:
      - 20
      - 803
      r: 20
    - badge: '6'
      at:
      - 20
      - 1762
      r: 20
- id: tt-06
  file: images/tt-06-door-tool-door.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    o = C.obj("IfcDoor"); C.select(o)
    C.properties_width(610)
    C.tool_panel("bim.door_tool")
  teardown: |
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 297
      r: 20
- id: tt-07
  file: images/tt-07-duct-tool-duct.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    o = C.obj("IfcDuctSegment"); C.select(o)
    C.properties_width(610)
    C.tool_panel("bim.duct_tool")
  teardown: |
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 675
      r: 20
    - badge: '2'
      at:
      - 20
      - 739
      r: 20
    - badge: '3'
      at:
      - 20
      - 805
      r: 20
    - badge: '4'
      at:
      - 20
      - 869
      r: 20
    - badge: '5'
      at:
      - 20
      - 995
      r: 20
- id: tt-08
  file: images/tt-08-cad-tool-profile.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    o = C.obj("IfcSlab"); C.select(o)
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.enable_editing_extrusion_profile()
    C.properties_width(610)
    C.tool_panel("bim.cad_tool")
  teardown: |
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.disable_editing_extrusion_profile()
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 140
      r: 20
    - badge: '2'
      at:
      - 622
      - 140
      r: 20
    - badge: '3'
      at:
      - 20
      - 206
      r: 20
    - badge: '4'
      at:
      - 1200
      - 206
      r: 20
    - badge: '5'
      at:
      - 20
      - 270
      r: 20
    - badge: '6'
      at:
      - 20
      - 396
      r: 20
    - badge: '7'
      at:
      - 20
      - 460
      r: 20
    - badge: '8'
      at:
      - 20
      - 524
      r: 20
    - badge: '9'
      at:
      - 20
      - 588
      r: 20
    - badge: '10'
      at:
      - 20
      - 652
      r: 20
    - badge: '11'
      at:
      - 20
      - 716
      r: 20
    - badge: '12'
      at:
      - 20
      - 780
      r: 20
    - badge: '13'
      at:
      - 20
      - 844
      r: 20
- id: tt-09
  file: images/tt-09-cad-tool-axis.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    o = C.obj("IfcBeam"); C.select(o)
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.enable_editing_extrusion_axis()
    C.properties_width(610)
    C.tool_panel("bim.cad_tool")
  teardown: |
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.disable_editing_extrusion_axis()
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 140
      r: 20
    - badge: '2'
      at:
      - 20
      - 396
      r: 20
- id: tt-10
  file: images/tt-10-covering-tool.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None

    C.properties_width(610)
    C.tool_panel("bim.covering_tool")
  teardown: |
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 152
      r: 20
    - badge: '2'
      at:
      - 1107
      - 108
      r: 20
    - badge: '3'
      at:
      - 1167
      - 108
      r: 20
    - badge: '4'
      at:
      - 20
      - 230
      r: 20
- id: tt-11
  file: images/tt-11-covering-tool-header.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop:
  - 683
  - 82
  - 3228
  - 113
  wrap:
  - 1095
  - 2144
  wrap_gap: 24
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    win, area, region = C.v3()
    area.spaces[0].show_region_tool_header = True
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.wm.tool_set_by_id(name="bim.covering_tool")
  teardown: |
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.wm.tool_set_by_id(name="builtin.select_box")
  annotate:
    pad:
    - 0
    - 48
    - 0
    - 0
    items:
    - badge: '1'
      at:
      - 200
      - 24
      r: 20
    - badge: '2'
      at:
      - 620
      - 24
      r: 20
    - badge: '3'
      at:
      - 1040
      - 24
      r: 20
    - badge: '4'
      at:
      - 1490
      - 24
      r: 20
    - badge: '5'
      at:
      - 1940
      - 24
      r: 20
    - badge: '6'
      at:
      - 350
      - 134
      r: 20
    - badge: '7'
      at:
      - 950
      - 134
      r: 20
    - badge: '8'
      at:
      - 1540
      - 134
      r: 20
    - badge: '9'
      at:
      - 1985
      - 134
      r: 20
- id: tt-12
  file: images/tt-12-annotation-tool.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.activate_drawing("GROUND FLOOR PLAN")
    bpy.context.scene.BIMAnnotationProperties.object_type = "TEXT"
    C.properties_width(610)
    C.tool_panel("bim.annotation_tool")
  teardown: |
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 146
      r: 20
    - badge: '2'
      at:
      - 1200
      - 146
      r: 20
    - badge: '3'
      at:
      - 20
      - 210
      r: 20
    - badge: '4'
      at:
      - 1200
      - 210
      r: 20
    - badge: '5'
      at:
      - 20
      - 273
      r: 20
    - badge: '6'
      at:
      - 20
      - 338
      r: 20
    - badge: '7'
      at:
      - 20
      - 402
      r: 20
    - badge: '8'
      at:
      - 20
      - 465
      r: 20
    - badge: '9'
      at:
      - 20
      - 528
      r: 20
    - badge: '10'
      at:
      - 495
      - 593
      r: 20
- id: tt-13
  file: images/tt-13-explore-tool.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None

    C.properties_width(610)
    C.tool_panel("bim.explore_tool")
  teardown: |
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 140
      r: 20
    - badge: '2'
      at:
      - 20
      - 204
      r: 20
    - badge: '3'
      at:
      - 20
      - 268
      r: 20
    - badge: '4'
      at:
      - 20
      - 332
      r: 20
    - badge: '5'
      at:
      - 20
      - 396
      r: 20
    - badge: '6'
      at:
      - 20
      - 460
      r: 20
    - badge: '7'
      at:
      - 20
      - 523
      r: 20
    - badge: '8'
      at:
      - 20
      - 588
      r: 20
    - badge: '9'
      at:
      - 20
      - 652
      r: 20
    - badge: '10'
      at:
      - 20
      - 715
      r: 20
    - badge: '11'
      at:
      - 20
      - 780
      r: 20
- id: tt-14
  file: images/tt-14-spatial-tool.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    o = tool.Ifc.get_object(tool.Ifc.get().by_type("IfcSpace")[0])
    o.hide_viewport = False
    o.hide_set(False)
    C.select(o)
    C.properties_width(610)
    C.tool_panel("bim.spatial_tool")
  teardown: |
    tool.Ifc.get_object(tool.Ifc.get().by_type("IfcSpace")[0]).hide_viewport = True
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 146
      r: 20
    - badge: '2'
      at:
      - 20
      - 216
      r: 20
    - badge: '3'
      at:
      - 20
      - 281
      r: 20
    - badge: '4'
      at:
      - 20
      - 344
      r: 20
    - badge: '5'
      at:
      - 20
      - 408
      r: 20
    - badge: '6'
      at:
      - 20
      - 473
      r: 20
    - badge: '7'
      at:
      - 1200
      - 473
      r: 20
    - badge: '8'
      at:
      - 20
      - 536
      r: 20
    - badge: '9'
      at:
      - 20
      - 600
      r: 20
- id: tt-15
  file: images/tt-15-structural-tool.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None

    C.properties_width(610)
    C.tool_panel("bim.structural_tool")
  teardown: |
    C.tool_panel_off()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 146
      r: 20
---

<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-10.
Using a newer release? Tools move between versions; see [This edition](../about/edition.md).
</div>

# Toolbar tools

Bonsai adds its own tools to the 3D Viewport's toolbar, on the left: one for each kind of element, plus tools for profiles, coverings, annotation, exploring, spaces and structure. Choose a tool, and its settings and commands appear in three places: in the **tool header**, a row above the Viewport; in the sidebar's **Tool** tab (++n++); and in the Properties editor's **Tool** tab. They're the same commands. This page shows them in the Properties editor, where they're drawn as a column with their names, and gives each tool's settings with nothing selected and with elements selected, since that changes what a tool offers.

![The Bonsai tools in the Viewport toolbar](../part-1-foundations/images/05-06-bonsai-tools-in-the-viewport-toolbar.png){ width="465" }

Most commands have a hotkey, shown on the right of the button: an arrow is ++shift++. The hotkeys work while the pointer is over the Viewport and the tool is active. The **Options** and **Workspace** panels under each tool are Blender's own: **Affect Only** moves origins, locations or parents instead of whole objects.

## Multi Object Tool and the element tools

The **Multi Object Tool** creates and edits elements of any class. Each of the element tools, from **Wall Tool** to **Cable Tool**, is the same tool limited to one class of type, and they all share its settings. What they show depends on the selection: with nothing selected, settings for creating an element; with elements selected, commands for editing them.

??? info "Multi Object Tool: buttons and settings"

    --8<-- "reference/toolbar-tools.md:toolbar-multi-object-tool-about"

    --8<-- "reference/toolbar-tools.md:toolbar-multi-object-tool"

??? info "Element tools: buttons and settings"

    --8<-- "reference/toolbar-tools.md:toolbar-element-tools-about"

    --8<-- "reference/toolbar-tools.md:toolbar-element-tools"

### With nothing selected

![Screenshot tt-01 · The Multi Object Tool, ready to place a beam](images/tt-01-multi-object-tool.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Type Class** | Which class of type to place, such as `IfcBeamType`. Only the Multi Object Tool shows it: the element tools have their class built in |
| 2 | Search | Finds a class by name |
| 3 | Type | The type to place: here the beam type BE-300x500. *No …s Found* until the project has one, with buttons to create one |
| 4 | Search | Finds a type by name |
| 5 | **Launch Type Manager** (grid) | Opens the Type Manager, to browse, edit and create types |
| 6 | Description | The type's description |
| 7 | Thumbnail | What the type looks like. Click it for the Type Manager |
| 8 | Placement settings | For profile-based types, the **Axis** the profile sits on (its cardinal point); for others, a height, a relative level and so on |
| 9 | **Length** | How long to make it. Press ++shift+a++ in the Viewport to place it at the 3D cursor |
| 10 | **Options** | Blender's tool options |
| 11 | **Workspace** | Blender's workspace settings |

![Screenshot tt-02 · The Wall Tool, ready to draw](images/tt-02-wall-tool.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Type | The wall type to draw: here EW-340, the exterior wall |
| 2 | Search | Finds a type by name |
| 3 | **Launch Type Manager** | As above |
| 4 | Description | The type's description |
| 5 | **Load Thumbnails** | Draws the type's thumbnail, once per session |
| 6 | **Launch Type Manager** | As above |
| 7 | **Relative Level** | How far above the storey to start |
| 8 | **Height** | How high to make it |
| 9 | **Slope** | How far it leans |

Press ++shift+a++ to add a wall at the 3D cursor, or click points in the Viewport to draw a run of walls ([Chapter 14](../part-3-building-elements/14-walls/index.md)).

### With elements selected

![Screenshot tt-03 · A wall selected](images/tt-03-wall-tool-wall.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Height** | The selected walls' height, |
| 2 | **Length** | length, |
| 3 | **Slope** | slope, |
| 4 | **Offset** | and which face is on the drawn line: **Exterior**, **Centreline** or **Interior** |
| 5 | **Update** | Applies a changed value to every selected wall |
| 6 | **Regen** | Rebuilds the geometry from the parameters |
| 7 | **Extend** | Extends or shortens the walls to the 3D cursor |
| 8 | **Extend Height** | Extends the walls' height to the 3D cursor |
| 9 | **Trim** | Joins two walls that aren't parallel, trimming both at the corner |
| 10 | **Unjoin Walls** | Removes the joins |
| 11 | **Merge** | Joins two walls in line into one |
| 12 | **Split** | Splits a wall in two at the 3D cursor |
| 13 | **Rotate 90** | Turns the wall 90 degrees |
| 14 | **Flip** | Flips it to the other side of its line |
| 15 | **Add Void** | Cuts an opening with the selected shape, or applies a door's or window's opening |
| 16 | **Exterior** | Aligns the selected elements to the active one, by their exterior faces, |
| 17 | **Centreline** | centrelines |
| 18 | **Interior** | or interior faces |
| 19 | **Mirror** | Mirrors the selected elements |
| 20 | **Assign** | Puts the selected elements in an aggregate: the active one, such as a curtain wall |
| 21 | **Unassign** | Takes them out again |
| 22 | **Perform Quantity Take-off** | Works out the selected elements' quantities ([Chapter 34](../part-6-model-to-site/34-quantity-takeoff.md)) |
| 23 | **Toggle Openings** | Shows or hides the opening objects |
| 24 | **Decomposition** | Selects the parts the element is made of |
| 25 | Hotkeys | Each command's hotkey |

The other element tools show what suits their class. Here are the differences.

![Screenshot tt-04 · A slab selected](images/tt-04-slab-tool-slab.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Angle** | The slab's slope |
| 2 | **Update** | Applies it |
| 3 | **Edit Profile** | Edits the slab's outline with the CAD Tool (below) |

Roofs, ramps and coverings are similar. Slabs and roofs also get **Add From Closed Loop**, with walls selected, to make a slab inside them; and **Add From Perimeter**, to make walls around a slab.

![Screenshot tt-05 · A beam selected](images/tt-05-beam-tool-beam.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Axis** | Where the profile sits on the beam's line: its cardinal point |
| 2 | **Length** | The beam's length |
| 3 | **Edit Axis** | Edits the beam's line with the CAD Tool |
| 4 | **Butt** | Joins two profile elements end to face |
| 5 | **Mitre** | Joins them with a mitred corner |
| 6 | **Edit Axis** | The same, under *Mode* |

![Screenshot tt-06 · A door selected](images/tt-06-door-tool-door.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Relative Level** | The door's sill height above the storey. Its size and style are in the type's parametric settings: see *Geometry and Materials › Door* |

![Screenshot tt-07 · A duct segment selected](images/tt-07-duct-tool-duct.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Fitting** | Adds a fitting between two selected segments |
| 2 | **Add Bend** | Adds a bend between them |
| 3 | **Add Transition** | Adds a transition, for different sizes |
| 4 | **Add Obstruction** | Adds, removes or toggles an obstruction on the segment |
| 5 | **Connect MEP Elements** | Connects two elements by their nearest ports, and adjusts them to meet |

Pipes, cable carriers and cables work the same way ([Chapter 38](../part-6-model-to-site/38-services-and-systems/index.md)).

**Item mode.** With an element open in item mode, to edit the individual shapes it's made of, the tool shows the representation's context and type, an **Add Item** menu, and the active item's profile and attributes with **Update Item Attributes**.

## CAD Tool

--8<-- "reference/toolbar-tools.md:toolbar-cad-tool-about"

Edits 2D profiles and axes: a slab's outline, a profile's shape, a beam's line. It's active while you're editing one: choose **Edit Profile** or **Edit Axis** from an element tool, and Bonsai switches to it.

![Screenshot tt-08 · Editing a slab's outline](images/tt-08-cad-tool-profile.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Edit Profile Mode* | What's being edited |
| 2 | **Align View** | Looks straight at the profile |
| 3 | **Apply** | Saves the profile to the element |
| 4 | Apply and continue | Saves without leaving the edit |
| 5 | **Cancel** | Leaves without saving |
| 6 | **Extend** | Extends or trims the selected edge to another |
| 7 | **Join** | Joins two edges at a corner |
| 8 | **Fillet** | Rounds a corner |
| 9 | **Offset** | Offsets the selected edges |
| 10 | **Rectangle** | Draws a rectangle between two selected vertices |
| 11 | **Circle** | Draws a circle |
| 12 | **3-Point Arc** | Makes three selected vertices an arc |
| 13 | **Reset Vertex** | Makes an arc's vertices plain again |

![Screenshot tt-09 · Editing a beam's axis](images/tt-09-cad-tool-axis.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Edit Axis Mode* | Editing a line, not an outline |
| 2 | Tools | Only the line tools: **Extend**, **Join**, **Fillet** and **Offset** |

??? info "Buttons and settings"

    --8<-- "reference/toolbar-tools.md:toolbar-cad-tool"

## Covering Tool

--8<-- "reference/toolbar-tools.md:toolbar-covering-tool-about"

Adds coverings: floor finishes, ceilings, cladding and so on ([Chapter 20](../part-3-building-elements/20-coverings-and-finishes.md)).

![Screenshot tt-10 · Ready to add a floor finish](images/tt-10-covering-tool.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Type | The covering type: here FL-80, a floor finish |
| 2 | Search | Finds a type by name |
| 3 | **Launch Type Manager** | As above |
| 4 | **Load Thumbnails** | Draws the type's thumbnail |

The adding commands are in the tool header, above the Viewport:

![Screenshot tt-11 · The Covering Tool's header](images/tt-11-covering-tool-header.png){ width="1220" }

The header is one long strip; it's shown here in two rows.

| # | Control | What it does |
| --- | --- | --- |
| 1 | Type | The same type picker, search and **Launch Type Manager** as in the Properties editor |
| 2 | **RL** | The height above the storey at which Bonsai cuts the walls to find a room's outline. 1 m by default |
| 3 | **Ceiling Height** | How far above the storey **Add Ceiling From Cursor** puts a ceiling. 2.7 m by default |
| 4 | **Add** | Adds a covering of the type at the 3D cursor, with the type's own shape |
| 5 | **Add Flooring From Cursor** | Fills the room the 3D cursor is in with a floor covering, shaped to the walls. Needs a FLOORING type |
| 6 | **Add Ceiling From Cursor** | The same for a ceiling, at **Ceiling Height**. Needs a CEILING type, so it's greyed out here |
| 7 | **Add Flooring From Walls** | Adds floor coverings bounded by the selected walls. The active object must be a layered wall |
| 8 | **Add Ceiling From Walls** | The same for ceilings |
| 9 | **Regen** | Reshapes the selected covering to the room it's in, after the walls have moved |

++shift+a++ picks the right command for you: from walls if a wall is active and selected, from the cursor if there's a default container, otherwise a plain **Add**. ++shift+g++ is **Regen**.

!!! warning "Add Ceiling From Cursor with something selected"
    In 0.9.0post1, **Add Ceiling From Cursor** only works with nothing selected. With an object selected it measures from that object but never sets the ceiling height, and stops with an error. Deselect first (++alt+a++).

??? info "Buttons and settings"

    --8<-- "reference/toolbar-tools.md:toolbar-covering-tool"

## Annotation Tool

--8<-- "reference/toolbar-tools.md:toolbar-annotation-tool-about"

Adds annotations to the active drawing: text, dimensions, tags, symbols and so on ([Chapter 30](../part-5-documentation/30-annotation.md)).

![Screenshot tt-12 · On the ground floor plan, ready to add text](images/tt-12-annotation-tool.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Annotation kind | **Text**, **Dimension**, **Tag**, **Symbol** and so on |
| 2 | Search | Finds a kind by name |
| 3 | Annotation type | A type for it, such as a text style or a tag. **Untyped** makes a plain one |
| 4 | Type buttons | Find a type, and open the **Annotation Type Manager** |
| 5 | **Add** | Adds one. For most kinds, click points in the drawing |
| 6 | Rotation | For tags: **No Rotation**, along one of the element's axes, or level with the view |
| 7 | **Bulk Tag** | Tags every selected element |
| 8 | **Readjust** | Moves tags back onto the elements they tag |
| 9 | **Filter by Camera** | Deselects elements the drawing doesn't cut or see. Greyed out with nothing selected |
| 10 | **Viewport Annotations** | Shows annotations in the Viewport while you work |

With an annotation selected, the tool adds **Edit Text** (++shift+e++) for text, and **Copy To Drawing**, which copies the selected annotations to another drawing.

??? info "Buttons and settings"

    --8<-- "reference/toolbar-tools.md:toolbar-annotation-tool"

## Explore Tool

--8<-- "reference/toolbar-tools.md:toolbar-explore-tool-about"

For looking around a model without changing it, especially linked models ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md)). The items in italics are hotkeys, not buttons.

![Screenshot tt-13 · The Explore Tool](images/tt-13-explore-tool.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Query Object* | Right-click an element of a linked model to show its data |
| 2 | *Walk Mode* | Walk through the model, with Blender's walk navigation |
| 3 | *Add Clipping Plane* | Places a plane that cuts the view, where you click |
| 4 | *Flip Clipping Plane* | Flips the cut, to see the other side |
| 5 | *Set Orbit Center* | ++alt++ and the middle mouse button: orbit around the point clicked |
| 6 | *Enable Culling* | Speeds up moving around a large model: while the view moves, objects are drawn simply. ++alt+c++ again turns it off |
| 7 | **Hide Queried Element** | Hides the element clicked. Shift-click hides everything else in its model |
| 8 | **Measure Tool** | Measures, with the type below. The X clears the measurements |
| 9 | **Measure Type** | **Single** (a distance), **Polyline** (a run of distances), **Polyline Area** and **Face Area** |
| 10 | **Image Scaling Tool** | Scales a reference image annotation, such as a scanned plan, to a known length. Select the image first |
| 11 | **Generate UV Map** | Adds texture coordinates to the selected mesh |

??? info "Buttons and settings"

    --8<-- "reference/toolbar-tools.md:toolbar-explore-tool"

## Spatial Tool

--8<-- "reference/toolbar-tools.md:toolbar-spatial-tool-about"

Adds and edits spaces ([Chapter 21](../part-3-building-elements/21-spaces-and-zones/index.md)).

![Screenshot tt-14 · A space selected](images/tt-14-spatial-tool.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **RL** | The level to add spaces at, above the storey |
| 2 | **Generate Space from Cursor** | Makes a space from the walls around the 3D cursor |
| 3 | **Toggle Space Visibility** | Shows spaces as wireframes or solids |
| 4 | **Toggle Hide Spaces** | Hides or shows all spaces |
| 5 | **Regen** | Rebuilds the selected spaces from the walls around them |
| 6 | Boundary class | The kind of space boundary to add |
| 7 | **Add Boundary** | Adds a boundary: from the selected space and an element, or from the space's surroundings alone |
| 8 | **Boundaries** | Shows the selected space's boundaries |
| 9 | **Decorate Boundaries** | Draws the boundaries in the Viewport |

??? info "Buttons and settings"

    --8<-- "reference/toolbar-tools.md:toolbar-spatial-tool"

## Structural Tool

--8<-- "reference/toolbar-tools.md:toolbar-structural-tool-about"

Builds the structural analysis model ([Chapter 37](../part-6-model-to-site/37-structural-analysis.md)).

![Screenshot tt-15 · Nothing selected](images/tt-15-structural-tool.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Placeholder** | In Bonsai 0.9.0post1 the tool is a placeholder: this button does nothing, and selecting structural items adds nothing. Build the analysis model in the **Structural Analysis** tab and *Object Information*, as Chapter 37 does |

??? info "Buttons and settings"

    --8<-- "reference/toolbar-tools.md:toolbar-structural-tool"


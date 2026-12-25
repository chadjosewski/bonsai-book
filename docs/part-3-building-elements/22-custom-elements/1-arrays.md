---
shots:
- id: 22-1-01
  file: ../images/22-1-01-array-editing.png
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
    import ifcopenshell.util.element as E
    import ifcopenshell.util.placement as P
    C.restore_panels()
    C.properties_width(610)
    level1 = sorted((e for e in tool.Ifc.get().by_type("IfcWindow")
                     if (c := E.get_container(e)) and c.Name == "Level 1"),
                    key=lambda e: P.get_local_placement(e.ObjectPlacement)[0][3])
    first = tool.Ifc.get_object(level1[0])
    for e in level1[1:]:          # the second and third windows go: the array replaces them
        tool.Ifc.get_object(e).select_set(True)
    bpy.context.view_layer.objects.active = tool.Ifc.get_object(level1[1])
    bpy.ops.bim.override_object_delete(is_batch=False)
    C.select(first)
    bpy.ops.bim.add_array()
    bpy.ops.bim.enable_editing_array(item=0)
    a = tool.Model.get_array_props(first)
    a.count = 3
    a.x = 6
    C.tab("GEOMETRY")
    C.open_panels(["BIM_PT_tab_parametric_geometry"], ["BIM_PT_tab_parametric_geometry", "BIM_PT_array"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_array"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 22-1-02
  file: ../images/22-1-02-arrayed-windows.png
  kind: ui
  status: recipe
  checkpoint: 22-custom-elements
  crop:
  - 1100
  - 500
  - 2950
  - 1600
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E
    import ifcopenshell.util.placement as P
    C.restore_panels()
    C.properties_width(610)
    level1 = sorted((e for e in tool.Ifc.get().by_type("IfcWindow")
                     if (c := E.get_container(e)) and c.Name == "Level 1"),
                    key=lambda e: P.get_local_placement(e.ObjectPlacement)[0][3])
    first = tool.Ifc.get_object(level1[0])
    for e in level1[1:]:          # the second and third windows go: the array replaces them
        tool.Ifc.get_object(e).select_set(True)
    bpy.context.view_layer.objects.active = tool.Ifc.get_object(level1[1])
    bpy.ops.bim.override_object_delete(is_batch=False)
    C.select(first)
    bpy.ops.bim.add_array()
    bpy.ops.bim.enable_editing_array(item=0)
    a = tool.Model.get_array_props(first)
    a.count = 3
    a.x = 6
    bpy.ops.bim.finish_editing_array()
    C.select(first)
    for e in tool.Ifc.get().by_type("IfcSpace"):
        tool.Ifc.get_object(e).hide_set(True)
    C.view((9, 0, 5), azimuth=0, elevation=8, distance=26, overlays=True)
  teardown: |
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 22-1-03
  file: ../images/22-1-03-array-layer.png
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
    import ifcopenshell.util.element as E
    import ifcopenshell.util.placement as P
    C.restore_panels()
    C.properties_width(610)
    level1 = sorted((e for e in tool.Ifc.get().by_type("IfcWindow")
                     if (c := E.get_container(e)) and c.Name == "Level 1"),
                    key=lambda e: P.get_local_placement(e.ObjectPlacement)[0][3])
    first = tool.Ifc.get_object(level1[0])
    for e in level1[1:]:          # the second and third windows go: the array replaces them
        tool.Ifc.get_object(e).select_set(True)
    bpy.context.view_layer.objects.active = tool.Ifc.get_object(level1[1])
    bpy.ops.bim.override_object_delete(is_batch=False)
    C.select(first)
    bpy.ops.bim.add_array()
    bpy.ops.bim.enable_editing_array(item=0)
    a = tool.Model.get_array_props(first)
    a.count = 3
    a.x = 6
    bpy.ops.bim.finish_editing_array()
    C.select(first)
    C.tab("GEOMETRY")
    C.open_panels(["BIM_PT_tab_parametric_geometry"], ["BIM_PT_tab_parametric_geometry", "BIM_PT_array"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_array"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [27 · Arrays and repeated components](../../v1-5-part-03/027.md).


# 22.1 Arrays

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Buildings repeat things at regular spacings: windows along a facade, columns along a grid line, fins on a sun screen, bays in a car park. An **array** makes the copies for you from one original and keeps them in step with it. Change the spacing or the count and Bonsai moves, adds or removes the copies; move the original and they follow.

The copies are ordinary IFC elements, so schedules, quantities and exports count each one. What makes them an array is a property set on the original, `BBIM_Array`, which records the settings and the copies' IDs. Other software ignores it and just sees the elements.

This sub-chapter rebuilds the Level 1 windows of the reference building as an array. Open [`22-custom-elements.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/22-custom-elements.ifc). The exercise isn't part of the checkpoints, so save under another name, or close without saving.

## Turn three windows into one window and an array

Chapter 18 placed three W02 windows on Level 1 of the south wall, 6 m apart: at 2.25 m, 8.25 m and 14.25 m from the west end. Replace the second and third with an array of the first:

1. Select the Level 1 windows at 8.25 m and 14.25 m and press ++x++ to delete them. Bonsai deletes their openings too, so the wall closes up.
2. Select the remaining window at 2.25 m.
3. In *Properties › Geometry and Materials › Parametric Geometry*, open **Array**. It says *No Array Found*.
4. Click **Add Array** (+), then the pencil on the new layer to edit it.
5. Set **Count** to `3`, leave **Method** as **Offset** and **Use Local Space** ticked, and set **X** to `6 m`.

![Screenshot 22-1-01 · Editing the array: three windows, 6 m apart along the window's own X axis](../images/22-1-01-array-editing.png){ width="610" }

6. Click the tick beside **Count** to finish.

Bonsai adds two copies of the window, each with its own opening in the wall, 6 m and 12 m from the original:

![Screenshot 22-1-02 · The Level 1 windows as an array: the original (selected) and two copies. Level 2 still has its three separate windows](../images/22-1-02-arrayed-windows.png){ width="925" }

The panel now shows the array as a layer: *3 Items (Offset)* and its offsets.

![Screenshot 22-1-03 · The finished array layer](../images/22-1-03-array-layer.png){ width="610" }

## The settings

| Setting | What it does |
| --- | --- |
| **Count** | How many there are in all, the original included. 3 makes two copies |
| **Method** | **Offset**: X, Y and Z are the distance from each one to the next. **Distribute**: X, Y and Z are the distance from the original to the last copy, and the copies are spread evenly between. Count 3 and X 12 m with **Distribute** gives the same windows as X 6 m with **Offset** |
| **Use Local Space** | Measures X, Y and Z along the original's own axes, so the array follows the element when it's rotated. Turn it off to use the project's axes |
| **X**, **Y**, **Z** | The offsets. The button beside each takes the value from the 3D cursor: put the cursor where the next copy should go and click it |
| **Copy Array Properties** | Pick another arrayed element to copy its settings |

While you edit, the Viewport shows the array's handles too: the count above the original, **−** and **+** to remove or add a copy, and arrows to drag the offset.

## Changing an array

| To | Do this |
| --- | --- |
| Change the count or spacing | The pencil on the layer, change the values, then the tick |
| Move the whole array | Move the original; the copies follow |
| Change the windows | Change the original, or its type. If the copies don't update, click **Regenerate Array** (the circular arrows) |
| Select the original from a copy | Select a copy and click **Select Array Parent** |
| Select everything in the array | **Select All Array Objects** |
| Make a grid | Click **Add Array** (+) again for a second layer. It repeats the whole first layer: a layer of 3 along X, then a layer of 2 along Z, gives six |
| Make the copies independent | **Apply Array** (the tick on the last layer). The copies stay; the array settings go |
| Remove the array | **Remove Array** (X) deletes the layer and its copies. Selecting all the copies of the last layer and deleting them does the same |

Copies are locked to the original: you can't move one on its own. To make one copy different, apply the array first.

!!! tip "Do the same on Level 2"
    Repeat the exercise for the Level 2 windows, but instead of typing the settings, pick the Level 1 window under **Copy Array Properties**.

## Arrays and openings

When the original fills an opening, as a window or door does, each copy gets its own opening in the same wall. That's what you want for windows. If the copies shouldn't cut the host, for example a row of signs fixed to a wall, the array's **Per-Child Opening** setting can be turned off; it's stored in `BBIM_Array` and isn't on the panel in this release, so set it with a script ([Chapter 83](../../part-13-programming-bonsai/83-ifcopenshell-python.md)) if you need it.

## Common problems

**The copies are in the wrong direction.** **Use Local Space** is on and the original is rotated, or off and you meant the element's own direction. Toggle it.

**A copy can't be moved.** That's deliberate. Move the original, or apply the array.

**There are more copies than I asked for.** The element has two layers. Look at the panel: each layer multiplies the one before.

Next: [Booleans and representation items](2-booleans-and-representation-items.md).

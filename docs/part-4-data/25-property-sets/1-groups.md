---
shots:
- id: 25-1-01
  file: ../images/25-1-01-groups-panel.png
  kind: ui
  status: recipe
  checkpoint: 25-psets
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.group as G
    f = tool.Ifc.get()
    review = G.add_group(f, name="Facade review", description="Elements to check with the facade consultant")
    windows = G.add_group(f, name="Windows")
    walls = G.add_group(f, name="External walls")
    G.assign_group(f, products=[windows, walls], group=review)
    G.assign_group(f, products=f.by_type("IfcWindow"), group=windows)
    G.assign_group(f, products=f.by_type("IfcWall"), group=walls)
    bpy.ops.bim.load_groups()
    tool.Group.toggle_group(review, "IfcGroup", "EXPAND")
    tool.Group.import_groups("IfcGroup")
    gp = tool.Group.get_group_props()
    gp.active_group_index = next(i for i, g in enumerate(gp.groups) if g.ifc_definition_id == windows.id())
    C.tab("PROJECT")
    C.open_panels(["BIM_PT_tab_grouping_and_filtering"], ["BIM_PT_tab_grouping_and_filtering", "BIM_PT_groups"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_groups"])
    C.pscroll(-3000)
  teardown: |
    tool.Group.disable_editing_group()
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 25-1-02
  file: ../images/25-1-02-group-editing.png
  kind: ui
  status: recipe
  checkpoint: 25-psets
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.group as G
    f = tool.Ifc.get()
    review = G.add_group(f, name="Facade review", description="Elements to check with the facade consultant")
    windows = G.add_group(f, name="Windows")
    walls = G.add_group(f, name="External walls")
    G.assign_group(f, products=[windows, walls], group=review)
    G.assign_group(f, products=f.by_type("IfcWindow"), group=windows)
    G.assign_group(f, products=f.by_type("IfcWall"), group=walls)
    bpy.ops.bim.load_groups()
    tool.Group.toggle_group(review, "IfcGroup", "EXPAND")
    tool.Group.import_groups("IfcGroup")
    gp = tool.Group.get_group_props()
    gp.active_group_index = next(i for i, g in enumerate(gp.groups) if g.ifc_definition_id == windows.id())
    bpy.ops.bim.enable_editing_group(group=review.id())
    gp.active_group_index = next(i for i, g in enumerate(gp.groups) if g.ifc_definition_id == review.id())
    C.tab("PROJECT")
    C.open_panels(["BIM_PT_tab_grouping_and_filtering"], ["BIM_PT_tab_grouping_and_filtering", "BIM_PT_groups"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_groups"])
    C.pscroll(-3000)
  teardown: |
    tool.Group.disable_editing_group()
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 25-1-03
  file: ../images/25-1-03-object-groups.png
  kind: ui
  status: recipe
  checkpoint: 25-psets
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.group as G
    f = tool.Ifc.get()
    review = G.add_group(f, name="Facade review", description="Elements to check with the facade consultant")
    windows = G.add_group(f, name="Windows")
    walls = G.add_group(f, name="External walls")
    G.assign_group(f, products=[windows, walls], group=review)
    G.assign_group(f, products=f.by_type("IfcWindow"), group=windows)
    G.assign_group(f, products=f.by_type("IfcWall"), group=walls)
    bpy.ops.bim.load_groups()
    tool.Group.toggle_group(review, "IfcGroup", "EXPAND")
    tool.Group.import_groups("IfcGroup")
    gp = tool.Group.get_group_props()
    gp.active_group_index = next(i for i, g in enumerate(gp.groups) if g.ifc_definition_id == windows.id())
    C.select(tool.Ifc.get_object(f.by_type("IfcWindow")[0]))
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_tab_misc"], ["BIM_PT_tab_misc", "BIM_PT_object_groups"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_object_groups"])
    C.pscroll(-3000)
  teardown: |
    tool.Group.disable_editing_group()
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 25-1-04
  file: ../images/25-1-04-isolated-group.png
  kind: ui
  status: recipe
  checkpoint: 25-psets
  crop:
  - 683
  - 77
  - 3171
  - 2015
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.group as G
    f = tool.Ifc.get()
    review = G.add_group(f, name="Facade review", description="Elements to check with the facade consultant")
    windows = G.add_group(f, name="Windows")
    walls = G.add_group(f, name="External walls")
    G.assign_group(f, products=[windows, walls], group=review)
    G.assign_group(f, products=f.by_type("IfcWindow"), group=windows)
    G.assign_group(f, products=f.by_type("IfcWall"), group=walls)
    bpy.ops.bim.load_groups()
    tool.Group.toggle_group(review, "IfcGroup", "EXPAND")
    tool.Group.import_groups("IfcGroup")
    gp = tool.Group.get_group_props()
    gp.active_group_index = next(i for i, g in enumerate(gp.groups) if g.ifc_definition_id == windows.id())
    bpy.ops.bim.set_group_visibility(group=review.id(), mode="ISOLATE")
    for o in bpy.context.selected_objects:
        o.select_set(False)
    C.view((9, 6, 5), azimuth=-30, elevation=25, distance=42, overlays=True)
  teardown: |
    tool.Group.disable_editing_group()
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [11 · Assemblies, nesting, groups and spatial membership](../../v1-5-part-02/011.md).


# 25.1 Groups

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

The spatial structure says where an element is, and a type says what it is. A **group** says what else it belongs with, for any reason you like: the elements of a work package, the things to check with a consultant, everything a fire strategy depends on. An element can be in any number of groups, and a group can hold elements from anywhere in the building.

IFC uses groups for several special purposes too. A zone ([Chapter 21](../../part-3-building-elements/21-spaces-and-zones/index.md#group-the-spaces-into-zones)) is a group of spaces, a distribution system ([Chapter 38](../../part-6-model-to-site/38-services-and-systems/index.md)) a group of the elements in one circuit, and a structural load group a group of loads. Those have panels of their own. This sub-chapter is about plain groups, `IfcGroup`, which carry no meaning except the one you give them.

Open [`25-psets.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/25-psets.ifc) and use **Save IFC Project As** to save a copy under another name: the exercise adds groups that later chapters don't expect, so don't save over the checkpoint. The model should have eight windows and twelve exterior walls.

## Make a group with two subgroups

The exercise builds a *Facade review* group for a meeting with the facade consultant, with the windows and the exterior walls as subgroups of it.

1. Open *Project Overview › Grouping and Filtering › Groups* and click the pencil (**Load Groups**). The panel lists the project's groups. At the start there are none: the two tenancy zones are zones, not plain groups.
2. Click **+** in the panel header (**Add New Group**). A group called *Unnamed* appears.
3. With it highlighted, click the pencil in the row of buttons above the list (**Enable Editing Group**), set **Name** to *Facade review* and **Description** to *Elements to check with the facade consultant*, and click **Save Group**.
4. Click **+** in the row of buttons twice. Each click adds a subgroup to the highlighted group. Name them *Windows* and *External walls* in the same way.
5. Clear the selection: click in empty space in the Viewport, or press ++alt+a++. A search *adds* to whatever is already selected, so always start from nothing.
6. Select all the windows with a search for `IfcWindow` ([Chapter 27](../27-bulk-editing.md)). The status bar should show eight objects selected.
7. Highlight *Windows* in the list and click **Assign Group** (the folder with an arrow).
8. Clear the selection again. Then change the search to `IfcWall` (replace `IfcWindow`, don't add to it) and run it: twelve walls selected, and nothing else.
9. Highlight *External walls* and click **Assign Group**.
10. Check both: highlight *Windows* and click the arrow (**Select**): eight objects, all `IfcWindow`. Clear the selection, then do the same for *External walls*: twelve, all `IfcWall`.

![Screenshot 25-1-01 · The Facade review group, unfolded, with Windows highlighted](../images/25-1-01-groups-panel.png){ width="610" }

**Assign Group** puts every selected element into the group; ++alt++-click unassigns them instead. A group can hold other groups as well as elements, which is what the **+** in the button row does: it makes a new group and assigns it to the highlighted one.

## The Groups panel in full

The header shows how many groups the project has, with **+** to add a top-level group and the cross to close the list. The buttons above the list act on the highlighted group:

| Button | Does |
| --- | --- |
| Arrow | Selects the group's elements, including those of its subgroups. ++alt++-click leaves out the subgroups |
| Arrows pointing in | Isolates the group: hides everything else and shows the group's elements |
| Eye | Shows the group's elements |
| Closed eye | Hides them |
| Folder with an arrow | **Assign Group**: puts the selected elements in the group. ++alt++-click takes them out |
| Pencil | Edits the group's attributes |
| **+** | Adds a subgroup |
| X | Removes the group. Its elements stay in the model; only the grouping goes |

The show, hide and isolate buttons include subgroups too, unless you ++alt++-click them.

![Screenshot 25-1-02 · Editing the Facade review group's attributes](../images/25-1-02-group-editing.png){ width="610" }

A group has the usual root attributes: **Name**, **Description** and **ObjectType**, a free-text field for the kind of group, such as *Review set* or *Work package*. Other software can filter by it.

Under the list, **Group Property Sets** and **Group Quantity Sets** add property and quantity sets to the highlighted group itself, in the same way [Chapter 25](index.md) adds them to elements: a review date and status, say, or the total area of a package.

## See an element's groups

Select one of the windows and open *Object Information › Misc › Groups*.

![Screenshot 25-1-03 · A window's groups](../images/25-1-03-object-groups.png){ width="610" }

It lists every group the element is directly in. The arrow selects the group's elements, and X takes this element out of that group. It doesn't list the groups above: the window is in *Facade review* only through *Windows*.

## Use the group

Highlight *Facade review* and click the isolate button. Everything except the walls and windows is hidden, ready for the consultant.

![Screenshot 25-1-04 · The Facade review group isolated: walls and windows only](../images/25-1-04-isolated-group.png){ width="925" }

Groups work wherever Bonsai filters elements. In a search ([Chapter 27](../27-bulk-editing.md)) the **Group** filter finds the elements of a group by name, so a group can feed a bulk edit, a schedule, an IDS check or a drawing's filter. In the other direction, **Save Search** stores a search as a group, with the query in the group's description and the elements it found assigned to it. Bonsai's drawings use groups the same way, to hold each drawing's annotations ([Chapter 30](../../part-5-documentation/30-annotation.md)).

A saved group is a fixed list. If you add a window later, it isn't in *Windows* until you assign it.

## Common problems

**The Groups panel shows nothing.** Click the pencil to load the list.

**My zone isn't in the list.** The panel lists plain `IfcGroup` groups only. Zones are in the Zones panel, systems in the Systems panel.

**Assign Group did nothing.** Nothing was selected, or the highlighted group isn't the one you meant: the buttons act on the highlighted row, not the one you clicked last in the Viewport.

**I removed a group and lost the elements.** You didn't: **Remove Group** deletes only the group. If the elements are hidden, *Object › Show/Hide › Show Hidden Objects* (++alt+h++) brings them back.

Next: [Chapter 26](../26-classification-and-bsdd.md) adds classification codes, and shows how the buildingSMART Data Dictionary can supply property definitions for you.

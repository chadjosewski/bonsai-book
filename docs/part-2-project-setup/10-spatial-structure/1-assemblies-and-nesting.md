---
shots:
- id: 10-1-01
  file: ../images/10-1-01-stair-aggregate.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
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
    C.restore_panels()
    C.properties_width(610)
    flight = C.obj("IfcStairFlight")
    C.select(flight)
    bpy.context.scene.cursor.location = flight.matrix_world.translation
    bpy.ops.bim.add_aggregate(ifc_class="IfcStair", aggregate_name="ST01")
    C.select(flight)
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_aggregate"], ["BIM_PT_aggregate", "BIM_PT_linked_aggregate"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_aggregate"])
    C.pscroll(-3000)
  teardown: |
    from bonsai.bim.module.geometry.data import ViewportData
    p = tool.Aggregate.get_aggregate_props()
    if p.in_aggregate_mode:
        bpy.ops.bim.disable_aggregate_mode()
    p.aggregate_decorator = False
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 10-1-02
  file: ../images/10-1-02-aggregate-mode.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop:
  - 1100
  - 400
  - 2950
  - 1700
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E
    C.restore_panels()
    C.properties_width(610)
    parts = [tool.Ifc.get_object(e) for e in tool.Ifc.get().by_type("IfcColumn") + tool.Ifc.get().by_type("IfcBeam")]
    for o in parts:
        o.select_set(True)
    bpy.context.view_layer.objects.active = parts[-1]
    bpy.context.scene.cursor.location = (0, 0, 0)
    bpy.ops.bim.add_aggregate(ifc_class="IfcElementAssembly", aggregate_name="Ground floor frame")
    C.select(parts[0])
    for e in tool.Ifc.get().by_type("IfcProduct"):
        o = tool.Ifc.get_object(e)
        c = E.get_container(e)
        if o and (e.is_a("IfcSpace") or (e.is_a("IfcElement") and c and c.Name != "Ground Floor")):
            o.hide_set(True)
    import bonsai.core.aggregate
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, space_data=area.spaces[0]):
        bonsai.core.aggregate.enter_aggregate_mode(tool.Aggregate, parts[0])
    C.view((9, 6, 1.5), azimuth=-25, elevation=35, distance=24, overlays=True)
  teardown: |
    from bonsai.bim.module.geometry.data import ViewportData
    p = tool.Aggregate.get_aggregate_props()
    if p.in_aggregate_mode:
        bpy.ops.bim.disable_aggregate_mode()
    p.aggregate_decorator = False
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [11 · Assemblies, nesting, groups and spatial membership](../../v1-5-part-02/011.md).


# 10.1 Assemblies and nesting

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Chapter 10 built the spatial structure: the site, the building and its storeys, each the *whole* of the level below it. IFC uses the same whole-and-part relationship, called **aggregation**, for physical things too: a stair made of flights and landings, a roof made of slabs and rafters, a steel frame made of columns and beams, a prefabricated bathroom pod made of panels and fittings. A second relationship, **nesting**, attaches parts that belong *to* an element rather than make it up, such as the ports of a pipe.

This sub-chapter shows how to make an aggregate, work inside it, and keep copies of one in step. It uses the reference building from Chapter 19 on; open [`21-spaces.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/21-spaces.ifc). The exercises change the model in ways the later chapters don't expect, so don't save over a checkpoint: save under another name, or close without saving.

## Aggregation, containment and nesting

| Relationship | Means | Example | An element can have |
| --- | --- | --- | --- |
| **Containment** | The element is *in* a storey or space ([Chapter 10](index.md)) | A wall in the ground floor | One container |
| **Aggregation** | The element is *part of* a whole | A stair flight, part of a stair | One whole, and any number of parts |
| **Nesting** | The element is *attached to* a host | A port on a duct segment | One host, and any number of components |

An element that's part of an aggregate isn't contained in a storey itself: its whole is. Bonsai takes care of that for you. When you make a wall part of an assembly, the wall leaves the storey and the assembly joins it.

Aggregates matter because other software reads them. A schedule can count stairs instead of flights, a quantity take-off can price a prefabricated unit as one item, and a structural model can treat a frame as one thing. And in Bonsai, a whole can be selected, moved and copied with all its parts.

## Make an aggregate: a stair

In IFC, a stair flight should be part of a stair (`IfcStair`), even when there's only one flight. Chapter 19's flight isn't, yet.

1. Select the stair flight.
2. Put the 3D cursor where the new stair's origin should go, for example at the bottom of the flight: ++shift++-right-click there, or leave it where it is.
3. In *Properties › Object Information › Object*, open **Aggregates**. It says *No Whole Relationship Found*: the flight is part of nothing.
4. Click **Add Aggregate** (+). A dialog asks for the class and name of the new whole.
5. Set **IFC Class** to `IfcStair` and **Name** to `ST01`, and click **OK**.

The panel now shows the flight's whole, **IfcStair/ST01**:

![Screenshot 10-1-01 · The flight is now part of IfcStair ST01](../images/10-1-01-stair-aggregate.png){ width="610" }

Bonsai has made a new element, `IfcStair` ST01, with no shape of its own (it's drawn as an empty at the 3D cursor). It has put the stair in the ground floor and taken the flight out of it, and made the flight its part. Click **Select Aggregate** (the square) to select the stair; in its own **Aggregates** panel it says *1 Part*.

!!! tip "Any class can be a whole"
    **Add Aggregate** suggests `IfcElementAssembly`, the general-purpose whole for a set of elements made or delivered together. Use a more specific class when one fits: `IfcStair`, `IfcRamp`, `IfcRoof` (made of slabs), `IfcCurtainWall` (made of plates and members), or `IfcBuildingElementProxy` for something with no better class.

## An assembly of several elements

Select several elements before you click **Add Aggregate**, and they all become parts of the new whole. Try it with the ground floor's structural frame:

1. Select the two columns and the beam they carry.
2. Put the 3D cursor at the building's origin: with the **Select** tool active, press ++shift+c++ with the pointer over the Viewport (this also zooms out to show everything).
3. Click **Add Aggregate** (+), keep **IFC Class** as `IfcElementAssembly`, set **Name** to `Ground floor frame`, and click **OK**.

The three are now parts of one assembly, contained in the ground floor.

## Work inside an aggregate

Clicking a part selects just that part. To work on the parts of one aggregate without touching anything else, use **aggregate mode**:

1. Select a part, such as one of the columns.
2. Press ++tab++ with the pointer over the Viewport.

Everything outside the aggregate turns to wireframe and can't be selected, and Bonsai draws a dashed box around the aggregate:

![Screenshot 10-1-02 · Aggregate mode on the ground floor frame: the rest of the model is wireframe](../images/10-1-02-aggregate-mode.png){ width="925" }

Now you can select, move and edit the parts as usual. Press ++esc++, or ++tab++ with nothing selected, to leave aggregate mode.

The **Aggregate Decorator** (the eye at the top of the **Aggregates** panel, also in *Overlays › Bonsai Decorators*) shows the aggregate of whatever you select without entering aggregate mode: a box around its parts, a cross at the aggregate's origin, and a dotted line between them.

## Select and change parts

| To | Do this |
| --- | --- |
| Select the whole from a part | **Aggregates › Select Aggregate** (the square) |
| Select the whole and all its parts | **Select Aggregate** with the arrow. ++ctrl++-click selects only one level down |
| Select the parts from the whole | **Select Parts** (the arrow beside *N Parts*) |
| Take a part out of its whole | Select it and click **Unassign Object From Aggregation** (X). It goes back into the storey the whole is in |
| Make an element part of an existing whole | The pencil, then pick the whole under **Whole** |
| Make an element part of this one | The pencil, then pick it under **Or Part** |

Deleting only the whole leaves its parts in the model. To delete an assembly completely, select the whole and its parts first (**Select Aggregate** with the arrow). Deleting all the parts of a whole deletes the empty whole too.

## Linked aggregates: repeated units

A building often repeats the same unit: the same bathroom pod on every floor, the same balcony on every bay. **Linked aggregates** are copies of an aggregate that Bonsai can keep identical.

1. Select the whole (or any part of it).
2. Put the 3D cursor where the copy should go.
3. In **Aggregates › Linked Aggregates**, click **Duplicate Linked Aggregate to 3D Cursor**. Or press ++ctrl+shift+d++ to duplicate the selected aggregate and move it with the mouse, as ++shift+d++ does for one element.

The panel now says *2 Linked Aggregates* on each copy. Copies aren't updated as you work. When you've changed one, select it and click **Refresh Linked Aggregate**: Bonsai replaces every other copy with a copy of this one, in its own place. **Break Link to Other Aggregates** (X) makes the selected copy independent, so it keeps your changes and a refresh no longer touches it.

!!! warning "Refreshing replaces the other copies"
    A refresh deletes the other copies and makes them again. Anything you changed only on one of them, such as a property set, is lost. Make changes on one copy, refresh from it, and break the link on any copy that has to differ.

## Nesting

Nesting attaches *components* to a *host*: the element is the host's, but not a piece of its shape. IFC uses it for ports on distribution elements, which Bonsai nests for you when you draw ducts and pipes ([Chapter 38](../../part-6-model-to-site/38-services-and-systems/index.md)), and you can use it for accessories such as a handle on a door or a sign on a wall.

Nesting works like aggregation, in *Object Information › Object › Nest*:

| To | Do this |
| --- | --- |
| Nest an element in a host | Select it, click the pencil, pick the host, and click the tick |
| See the host | The panel shows it with an up arrow; the arrow beside it selects it |
| See the components | *N Components*, with an arrow that selects them |
| Un-nest | The X beside the host |

++tab++ on a nested element enters **nest mode**, which works like aggregate mode: the host and its components stay editable and everything else turns to wireframe. ++esc++ leaves it. The **Nest** decorator in *Overlays › Bonsai Decorators* draws the host's outline.

## Common problems

**The new aggregate appeared somewhere odd.** Its origin is the 3D cursor at the time you clicked **Add Aggregate**. The parts haven't moved. Move the whole with ++g++ to move everything.

**++tab++ entered Item Mode instead of aggregate mode.** The element isn't part of an aggregate, or you selected the whole. Select a part.

**I can't select anything.** You're in aggregate or nest mode and clicking outside it. Press ++esc++.

**A part is no longer in its storey.** That's correct: its whole is. The Spatial Decomposition list shows it under the whole.

Next: [Chapter 11](../11-grids-and-levels.md) adds the structural grid.

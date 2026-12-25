---
shots:
- id: 38-00
  file: ../images/38-00-bend-ports.svg
  kind: diagram
  status: manual
- id: 38-01
  file: ../images/38-01-duct-run.png
  kind: ui
  size: [900, 705]
  status: recipe
  checkpoint: 38-services
  crop: [1275, 565, 2695, 1677]
  wait: 2
  setup: |
    import ifcopenshell.util.element as E
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    f = tool.Ifc.get()
    for e in f.by_type("IfcProduct"):
        o = tool.Ifc.get_object(e)
        if not o:
            continue
        c = E.get_container(e)
        if e.is_a("IfcSpace") or e.is_a("IfcGrid") or e.is_a("IfcAnnotation") or (c and c.Name in ("Level 2", "Roof")):
            o.hide_set(True)
    for o in bpy.context.view_layer.objects:
        element = tool.Ifc.get_entity(o)
        if element and element.is_a("IfcGridAxis"):
            o.hide_set(True)
    run = [tool.Ifc.get_object(e) for e in f.by_type("IfcDuctSegment") + f.by_type("IfcDuctFitting")]
    for o in run:
        o.select_set(True)
    bpy.context.view_layer.objects.active = run[-1]
    C.restore_panels()
    C.properties_width(610)
    C.view((9, 6, 3.5), azimuth=-25, elevation=38, distance=30, overlays=True, xray=True)
    win, area, region = C.v3()
    overlay = area.spaces[0].overlay   # selection outlines, but no floor grid or axes
    overlay.show_floor = overlay.show_axis_x = overlay.show_axis_y = overlay.show_cursor = False
    area.spaces[0].show_gizmo = False
- id: 38-02
  file: ../images/38-02-systems-ports.png
  kind: ui
  size: [1200, 1380]
  status: recipe
  checkpoint: 38-services
  crop: [3230, 230, 3830, 920]
  teardown: C.restore_panels(["BIM_PT_systems", "BIM_PT_ports", "BIM_PT_flow_controls"])
  setup: |
    C.restore_panels()
    props = bpy.context.scene.BIMSystemProperties
    props.system_class = "IfcDistributionSystem"
    bpy.ops.bim.load_systems()
    props.active_group_index = [i for i, s in enumerate(props.systems) if s.name == "SA-01 Supply air"][0]
    C.select(tool.Ifc.get_object(tool.Ifc.get().by_type("IfcDuctSegment")[-1]))
    C.open_panels(["BIM_PT_systems", "BIM_PT_flow_controls", "BIM_PT_ports"], {"BIM_PT_systems", "BIM_PT_ports"})
    C.tab("SERVICES")
    C.properties_width(610)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [45 · Building services, systems and ports](../../v1-5-part-06/045.md).

# 38. Services and systems (MEP)

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Mechanical, electrical and plumbing services are modelled in IFC much like the building: as typed elements in storeys. What's different is that they **connect**. A duct knows which bend it runs into, the bend knows the next duct, and together they belong to a **system** that carries something, here supply air. In this chapter you'll draw a supply air duct on Level 1, join it with a bend, put it in a system, and set its flow direction.

Services design is usually done by consultants in their own software, and arrives in your model as a reference ([Chapter 40](../40-linking-and-coordinating/index.md)). Modelling a run yourself is still the best way to learn what their files contain, and it's how you'd sketch a coordination zone or a riser early in design.

## Concepts

| IFC concept | What it is | In this chapter |
| --- | --- | --- |
| Flow segment | A straight run: `IfcDuctSegment`, `IfcPipeSegment`, `IfcCableCarrierSegment` | Two 400 × 200 mm ducts |
| Flow fitting | A bend, tee, transition or cap between segments: `IfcDuctFitting`, `IfcPipeFitting` | One 90° bend |
| `IfcDistributionPort` | A connection point on an element, with a flow direction | Two ports on each segment and on the bend |
| `IfcDistributionSystem` | A named system the elements belong to, with a type such as `VENTILATION` or `DOMESTICCOLDWATER` | SA-01 Supply air |

Two connected ports say *these two elements are joined here*. A port's **flow direction** says which way the medium moves: `SOURCE` where it leaves an element, `SINK` where it enters. Connectivity and direction are what let other software trace a system, size it, or check that nothing is left open.

## Create a duct type

Carry on in your file from the previous chapter, or open [`37-structural.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/37-structural.ifc) if you're starting here.

1. In *Spatial Decomposition*, set **Level 1** as the default container, so the duct is placed on that storey.
2. In the toolbar, choose the **Duct Tool**.
3. With no duct type in the project yet, the tool header shows **Quick Create IfcDuctSegmentType**. Click it.

Bonsai creates a rectangular duct type with a 400 × 200 mm profile. As with other types ([Chapter 23](../../part-4-data/23-types-and-occurrences.md)), rename it `DU-400x200`, and name its profile `Duct 400x200`. Pipe and cable carrier types are made the same way with the **Pipe Tool** and **Cable Carrier Tool**; a pipe's default profile is round.

Now look at the profile's **Material**. Quick Create doesn't know what a duct is made of, so it takes a material that's already in the project: here *Render*, the external wall finish. Left like that, the ducts would count as render in a material schedule and in anything you export. Add a material `Galvanised steel` (category *steel*), as in [Chapter 24](../../part-4-data/24-materials-layers-profiles.md), and set it as the profile's material. Whenever you use Quick Create, check the material it chose.

## Draw the run

The duct runs east along the north of the office floor, 3 m from the north wall, then turns south:

| Point | x | y |
| --- | --- | --- |
| Start | 2.00 | 9.00 |
| Corner | 15.00 | 9.00 |
| End | 15.00 | 3.00 |

1. Hover over the Viewport and press ++shift+a++. The polyline tool starts, as it did for walls in [Chapter 14](../../part-3-building-elements/14-walls/index.md).
2. Type the first point by coordinates: press ++tab++ twice to reach **X**, type `2`, press ++tab++, type `9`, and press ++enter++.
3. Type `13`, press ++tab++, type `0`, and press ++enter++: 13 m east.
4. Type `6`, press ++tab++, type `90`, and press ++enter++: a right turn, 6 m south.
5. Press ++enter++ again to create the ducts.

Bonsai creates two duct segments at Level 1's floor level, mitred at the corner, with their ports **connected**. Lift them into the ceiling void: select both, press ++g++ ++z++, type `2.8`, and press ++enter++. Their centre line is now at +6.800, the top 80 mm below the Level 2 slab.

### Replace the mitre with a bend

Real ducts don't mitre. Select both segments and press ++shift+y++ (**Add Fitting**). Bonsai shortens the segments, inserts a 90° bend, and connects the bend's ports to both of them. It also creates a fitting type, *Bend*, that later bends reuse.

![Screenshot 38-01 · The supply air run on Level 1: two segments and a bend, selected](../images/38-01-duct-run.png){ width="560" }

| Element | Length |
| --- | --- |
| East run | 12.50 m |
| Bend | 90°, 400 × 200 |
| South run | 5.50 m |

Check that the bend really fits. Look at it from above: its two ends should meet the ends of the runs face to face, with no gap and no overlap, the east run ending at x = 14.50 and the bend picking up there, the south run starting at y = 8.50. *Connected* in the Ports panel isn't proof on its own: two ports can be connected however far apart they are. With **Show Ports** on (below), the bend's ports should sit exactly on the runs' ports, at (14.50, 9.00) and (15.00, 8.50). If they don't, undo the bend (++ctrl+z++), check that the two runs meet at the corner, and add it again.

![The bend from above: in release 1.4 of this book's files it was mirrored, its inlet 0.80 m from the run it was connected to; corrected, both pairs of ports meet](../images/38-00-bend-ports.svg){ width="800" }

The Duct Tool has more for editing a run: **Extend** (++shift+e++) to the 3D cursor, **Add Transition** between two sizes, **Add Bend**, and **Add Obstruction** for a cap.

## Put the run in a system

1. Open the **Services and Systems** tab and expand **Services › Systems**. If the class list is hidden, click **Load Systems** beside the system count.
2. Choose `IfcDistributionSystem` in the class list. Click the **+** beside the project count to add a top-level system. The **+** beside the class list makes a subsystem of the selected row.
3. Click the new system's pencil. Set **Name** to `SA-01 Supply air` and **PredefinedType** to `VENTILATION`, and confirm.
4. Select the two segments and the bend, and click the filled diamond (**Assign System**) on the system's row.

![Screenshot 38-02 · The SA-01 system, and the ports of the east run](../images/38-02-systems-ports.png){ width="610" }

The list also shows the two tenancy zones from [Chapter 21](../../part-3-building-elements/21-spaces-and-zones/index.md). An `IfcZone` is a kind of system too. Deselect everything, then click **Select System Products And Set Active System** on the SA-01 row. Check that only the two segments and their bend are selected.

## Ports and flow direction

Select the east run. In *Services › Ports*, identify the open west end and the east end connected to the bend. The question mark means the direction is undefined. The test starts with all six occurrence ports unset. If you opened the finished checkpoint, use the last column to inspect it. An IFC query returns eight ports in `38-services.ifc`. Two belong to the bend **type**. Leave those out of the walk. The six on the placed objects lie at Z = 6.80 m.

1. Click **Show Ports**. At (14.50, 9.00) select the port **owned by the east run**. In *Services › Port*, check that the partner belongs to the bend. The two objects share one position. Use the owner’s port row to select the right one.
2. Use **Cycle Flow Direction** on the selected side until it reads `SOURCE`. Read the other side too. It changes to `SINK`. The bend’s far side is still unset.
3. With that same east-run port selected, click **Establish Path Direction**. It starts on the **connected** side, the bend’s inlet. Check the pair at (15.00, 8.50) and then the open end.

| Owner and end | After cycling the east run | After establishing the path |
| --- | --- | --- |
| East run, open west | Unset | Unset |
| East run, at bend | SOURCE | SOURCE |
| Bend, inlet | SINK | SINK |
| Bend, outlet | Unset | SOURCE |
| South run, at bend | Unset | SINK |
| South run, open end | Unset | SOURCE |

The operation crosses the first two-port element, then continues along two-port flow segments. On reaching a further fitting it can set the arriving port and stop. At a tee or cross, inspect each outlet yourself. The command cannot choose the branch directions. Use **Hide Ports** when finished.

## The services controls in full

### The Duct, Pipe and Cable Carrier tools

With a segment selected, the tool header adds these to the usual tools:

| Control | What it does |
| --- | --- |
| **Extend** (++shift+e++) | Extends the segment's end to the 3D cursor |
| **Extend Height** (++ctrl+e++) | Extends to the 3D cursor's height |
| **Add Fitting** (++shift+y++) | With two segments selected, fits what joins them: a bend for the same size at an angle, a transition for different sizes in line. Tees and crosses aren't made at this version. With one segment, a cap |
| **Add Bend** | A bend between two selected segments, with **Start Length** and **End Length** (straight parts, 0.1 m), and **Bend Inner Radius** (0.2 m) in the redo panel |
| **Add Transition** | A transition between two selected segments of different sizes, with **Start Length**, **End Length** and **Transition Angle** (30°) |
| **Add Obstruction** | A cap on a segment's end, with **Obstruction Length** (0.1 m), **Obstruction Position** (*At Cursor*, *At Start* or *At End*) and **Mode** (*Add*, *Remove* or *Toggle*) |
| **Connect MEP Elements** | Shown when the selection has ports. Joins two selected elements at their closest ports, moving them to meet |

The redo panel is the box at the bottom left of the Viewport, after you run the command.

### Systems

*Services and Systems › Services › Systems*, from the top:

- **Should Draw Decorations**: draws the selected system's flow in the Viewport.
- **Active system**, with its name, a select arrow and an **X** to remove the selected elements from it, or *No active system is selected*.
- **Active object systems**: the systems the selected element is in, each with a select arrow and **X**. Or *No System associated with active object*.
- *N Systems Found in Project* and the **import** icon to load the list. Once loaded: a class drop-down, **+** to add a system of that class, and the cross to close.

The classes are `IfcDistributionSystem` (the usual one, with a predefined type such as `VENTILATION`, `ELECTRICAL` or `DRAINAGE`), `IfcDistributionCircuit`, `IfcBuildingSystem`, `IfcZone` and, in IFC4X3, `IfcBuiltSystem`. For each system in the list: the select arrow, the filled diamond (**Assign System**: adds the selected elements), the hollow diamond (**Unassign System**), a **pencil** for its attributes and **X**.

### Ports

For the selected element: *N Ports Found*, with:

| Button | What it does |
| --- | --- |
| Plug (**Connect MEP Elements**) | As in the tool header |
| Eye and crossed eye | **Show Ports** and **Hide Ports**: ports appear as small objects you can select |
| **+** (**Add Port**) | Adds a port at the 3D cursor |

Then *Ports located in: element and connected Port/Objects*, one row per port. A row has a connect or **disconnect** button, the port's **flow direction** (click to cycle **SOURCE** → **SINK** → **SOURCEANDSINK** → **NOTDEFINED**), an arrow to select it, and, if it's connected, the other port's direction and name and the element it belongs to. *Port is hidden* means the ports aren't shown; *Port is disconnected* means nothing's attached.

### Port

Select a port after **Show Ports** to see its owner, **Remove Port**, the direction control and the connected partner. **Connect Ports** pairs two selected port objects. Select the downstream port first and the upstream port last so its direction is active. **Disconnect Ports** separates the pair. **Establish Path Direction** starts with the partner and has the two-port limit described above.

### Flow Controls

For a flow element, such as a duct, or a control element, such as a damper actuator or sensor:

- On a flow element: *Controls assigned to the element*, or *No controls assigned to the flow element*. With a control selected too, **+** assigns it.
- On a control: *Flow element controlled by the flow control*, or *No flow element controlled by the flow control*, with **+**.

Each listed element has an **X** to unassign it and an arrow to select it.

## Common problems

**The ducts aren't connected.**
: Check the owner and neighbour in *Ports*. For already positioned ports use **Connect Ports** on the two port objects. Use **Connect MEP Elements** only when you want the nearest ports and have checked which elements may move.

**Add Fitting does nothing, or the bend is in the wrong place.**
: Both segments must be selected, and they must meet at a corner. Bonsai reports the angle it found.

**The duct is at floor level.**
: The polyline tool draws at the default container's elevation. Move the run up afterwards.

## Checkpoint

[`38-services.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/38-services.ifc): everything from Chapter 37, with the DU-400x200 duct type in galvanised steel, two duct segments and a bend on Level 1, their ports meeting, the SA-01 Supply air system, and flow directions from the east run onwards.

## Next

[38.1 Solar access](1-solar-access.md) places the sun for a date and time and shows the building's shadows. Then [Chapter 39](../39-facility-management/index.md) hands the building over to its operators: asset data, COBie, and maintenance.

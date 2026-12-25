---
shots:
- id: 37-00
  file: images/37-00-frame-diagram.svg
  kind: diagram
  status: manual
- id: 37-01
  file: images/37-01-frame-loads.png
  kind: ui
  size: [1100, 345]
  status: recipe
  checkpoint: 37-structural
  crop: [900, 790, 2870, 1408]
  wait: 3
  teardown: 'C.close_popups()   # Esc ends Show Loads

    from bonsai.bim.module.structural.operator import LoadsDecorator

    LoadsDecorator.uninstall()'
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.show_only(["IfcBeam", "IfcColumn", "IfcStructuralItem"])
    C.properties_width(610)
    C.view((9, 6, 3), azimuth=-8, elevation=12, distance=17, xray=True)


    def show_loads():
        # Show Loads, as the chapter's button does: a modal operator that draws until Esc.
        win, area, region = C.v3()
        with bpy.context.temp_override(window=win, area=area, region=region):
            bpy.ops.bim.show_loads("INVOKE_DEFAULT")


    bpy.app.timers.register(show_loads, first_interval=0.3)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [44 · Physical members and structural analysis](../v1-5-part-06/044.md).

# 37. Structural analysis models

--8<-- "tested-on.md"

The columns and beams you modelled in [Chapter 17](../part-3-building-elements/17-columns-and-beams.md) are *physical*: solids with a profile and a material. A structural engineer analyses something else: lines and points with supports and loads. IFC can carry that **analytical model** alongside the physical one, so the engineer's analysis software starts from the architect's geometry instead of tracing it again.

In this chapter you'll build the analytical model of one frame of the reference building: the two ground floor columns and the beam on grid line B, with supports and a dead load. Bonsai's structural tools are among its least finished at this version, so part of the work is a short script, and the chapter is frank about what's missing.

## Concepts

| IFC entity | What it is | In this chapter |
| --- | --- | --- |
| `IfcStructuralAnalysisModel` | A group holding one analytical model | "Frame B, ground floor" |
| `IfcStructuralCurveMember` | A beam or column as a line, with an axis for its section's orientation | Two columns, three beam spans |
| `IfcStructuralPointConnection` | A node where members meet, or a support | Six nodes |
| Boundary condition | How a node is restrained: fixed, pinned, or springs | Fixed column bases, pinned beam ends |
| `IfcStructuralLoadCase` and load groups | A set of loads analysed together, such as dead or imposed load | "G - Dead load" |
| `IfcStructuralLinearAction` | A load applied along a member | 36 kN/m on the beam |

### Analytical is not physical

Analytical members run along centre lines, and meet at nodes even where the physical elements don't touch:

![The analytical frame on grid line B: members, nodes and supports](images/37-00-frame-diagram.svg){ width="640" }

| Node | Position (x, y, z) | Support |
| --- | --- | --- |
| N-B1 | 0, 6, 3.53 | Pinned: the beam bears on the west wall |
| N-B2, N-B3 | 6 / 12, 6, 3.53 | None: column heads |
| N-B4 | 18, 6, 3.53 | Pinned: the beam bears on the east wall |
| S-B2, S-B3 | 6 / 12, 6, 0 | Fixed: column bases |

The beam's analytical line is at its centroid, 3.53 m: the underside at 3.28 m plus half its 500 mm depth. The columns run up to that line, past their physical top at 3.28 m. That's correct: an analytical model describes how forces flow, not what the elements look like.

## Create the analysis model

If you're starting here, open [`36-work-schedule.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/36-work-schedule.ifc).

1. Open the **Structural Analysis** tab and find **Structural Analysis Models**.
2. Click the pencil to load the list, then the **+**. Bonsai adds a model of type `LOADING_3D` and opens its attributes.
3. Set **Name** to `Frame B, ground floor` and confirm with the tick.

## Add members and connections with a script

Bonsai can add a structural member from **Add Element** (++shift+a++, class `IfcStructuralCurveMember`), but it's always a 1 m line along X at the 3D cursor. Editing the line's end point in Edit Mode isn't saved back to the IFC at this version, so members can't be placed accurately by hand. A script does it in one go.

1. Switch an area to the **Text Editor**, click **Open** and choose [`project/scripts/frame_b.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/scripts/frame_b.py) from the repository.
2. Click **Run Script** (▶). The Info area reports *Created 5 members and 6 connections*.

The script uses Bonsai's own **Add Element** for each member and node, then sets the line's end point and section axis. Its main data is two tables you can adapt to other frames:

```python
members = {
    "C-B2": ((6, 6, 0), (6, 6, z), (1, 0, 0)),     # start, end, section axis
    "C-B3": ((12, 6, 0), (12, 6, z), (1, 0, 0)),
    "B-B1-2": ((0, 6, z), (6, 6, z), (0, 0, 1)),
    ...
}
nodes = {
    "N-B1": (0, 6, z), "N-B2": (6, 6, z), ...
}
```

It also:

- adds **force units** (newtons, and newtons per metre), which the project didn't have and the load display needs;
- **connects** each member to its end nodes;
- **links** each analytical member to the physical column or beam it represents (an `IfcRelAssignsToProduct`), so analysis results can be traced back to the physical model;
- shows the `IfcStructuralItem` collection, which Bonsai hides by default.

Then assign everything to the analysis model: select the eleven structural objects in the Outliner, and in **Structural Analysis Models** click the assign icon on "Frame B, ground floor".

## Supports

For each support node:

1. Select the node, for example `S-B2`. In the **Object Information** tab, expand **Misc › Structural Boundary Conditions**.
2. Click the **+**, then the pencil.
3. Tick all three translational and all three rotational stiffnesses for a **fixed** base (S-B2, S-B3). Tick only the three translational ones for a **pinned** end (N-B1, N-B4).
4. Name it `Fixed` or `Pinned` and confirm.

A ticked stiffness means rigid in that direction. You can also enter a spring stiffness instead of a tick.

## Loads

A load has three parts: the **load** itself (a value, defined once and reusable), a **load case** with its load groups, and an **activity** that applies the load to a member within a group.

1. In **Structural Loads**, add an `IfcStructuralLoadLinearForce`. Name it `Slab and finishes, 36 kN/m` and set **LinearForceZ** to `-36000` (N/m, downwards).
2. In **Structural Load Cases**, click **Add Structural Load Case**. With the pencil, name it `G - Dead load`, with **ActionType** `PERMANENT_G` and **ActionSource** `DEAD_LOAD_G`.
3. While the case is open for editing, click its **+** to add a load group, and name it `G - Beam line load`.
4. Select the three beam members `B-B1-2`, `B-B2-3` and `B-B3-4`. Click the group's activities icon, choose `IfcStructuralLoadLinearForce` and the 36 kN/m load, and click **Add**.

The 36 kN/m is a round teaching figure, chosen so the exercise has a load to send; it isn't worked out from this building. Worked out from the slab and floor finish in this model, the load over a 6 m strip would be about 41 kN/m (0.22 m of concrete at 2,400 kg/m³, 70 mm of screed at 2,000 kg/m³ and 10 mm of tiles at 2,300 kg/m³: 691 kg/m², × 6 m × 9.81 m/s²), and that's before imposed loads and safety factors. Loads for a real design come from your structural engineer, not from this book.

!!! bug "Adding activities shows an error"
    **Add** creates the three activities, then fails with an `AttributeError` while listing them, and the list stays empty. The activities are in the model. Listed as [E-12](../appendices/upstream-errata.md).

Bonsai doesn't link the load case to the analysis model. Do it in the Python Console:

```python
import bonsai.tool as tool
model = tool.Ifc.get()
model.by_type("IfcStructuralAnalysisModel")[0].LoadedBy = model.by_type("IfcStructuralLoadCase")
```

### Show the loads

In **Show Loads**, choose the load case and click **Show Loads**:

![Screenshot 37-01 · The dead load on frame B, with the physical columns and beam in X-ray](images/37-01-frame-loads.png)

The arrows show the line load along the three spans. Press ++esc++ in the viewport to hide them.

!!! warning "Show Loads needs force units and a linked load case"
    Without a force unit in the project, **Show Loads** fails with an `IndexError`; without a load case linked to the analysis model it fails with a `ValueError`. The script and the console line above provide both. Listed as [E-13](../appendices/upstream-errata.md).

## Exchanging with analysis software

Bonsai describes the model; it doesn't analyse it. Save the IFC and give it to the engineer, whose software reads IFC structural analysis models: the *Structural Analysis View* of IFC. Support varies, so test a small model like this one first, and check:

- members and nodes arrive with their positions and connections;
- the supports have the right restraints;
- the load case and its 36 kN/m arrive in the right direction and units.

Results can come back the same way: IFC has entities for reactions and internal forces (`IfcStructuralResultGroup`), and **Show Loads** can display external reactions when they're present.

## The structural panels in full

### In the Structural Analysis tab

**Structural Analysis Models.** *N Structural Analysis Models Found* and a **pencil** to load the list; while it's open, **+** adds a model and the cross closes the list. Each model has a **pencil** for its attributes (**Name**, **PredefinedType**, **OrientationOf2DPlane** and others) and **X**. With an object selected, each row also has a keyframe icon: hollow to **assign** the selected objects to that model, filled to **unassign** them.

**Structural Load Cases.** **Add Structural Load Case**. Each case has a **pencil** for its attributes (**ActionType**, **ActionSource**, **Coefficient**, **SelfWeightCoefficients** and others) and **X**. While a case is open, **+** adds a load group to it. Each load group lists *No Load Groups Found* or its name, with an activities icon and **X**. In a group's activities: a load class drop-down, a load drop-down, **Add** (applies the load to the selected members) and the list of activities with their load classes.

**Show Loads.** **Show Loads** draws the loads in the Viewport; ++esc++ hides them. **Reference Frame** is *Global* or *Local* (along each member). **Activity Type** chooses what to draw: *Actions* (applied loads), *External Reactions* (at supports) or *Internal Reactions* (in members), from analysis results. **Load Groups** picks which case, combination or group, labelled *L.Case*, *L.Comb* or *L.Gr*. Not shown in IFC2X3 projects.

**Structural Loads.** The load library: *N Structural Loads Found*, a **pencil** to open it, a class drop-down (`IfcStructuralLoadLinearForce`, `IfcStructuralLoadSingleForce`, `IfcStructuralLoadPlanarForce`, `IfcStructuralLoadTemperature` and others) and **+**. Each load shows its name, how many activities use it, and its class, with a **pencil** for its values and **X**.

**Boundary Conditions.** A library of named restraints, built the same way: a class drop-down (`IfcBoundaryNodeCondition` for points, `IfcBoundaryEdgeCondition` for edges, `IfcBoundaryFaceCondition` for faces), **+**, and a **pencil** and **X** on each. A library condition can be shared by many connections.

### On a selected structural element

These panels are in *Object Information › Misc*:

- **Structural Member**, for a curve member: **Edit Axis** turns the section's orientation by an **axis angle**.
- **Structural Connection**, for a point connection: a button to edit the **Connection CS**, its own coordinate system, with **X Angle**, **Y Angle** and **Z Angle**. For a curve connection: **Edit Axis**, as for members.
- **Structural Boundary Conditions**, for a connection: *No Boundary Condition Found* with **+**, or the condition's type with a **pencil** and **X**. Each stiffness has a tick box for rigid, or a number for a spring, and a round **null** button to leave it free.
- **Connected Structural Members**, for a connection: a member drop-down and **+** to connect it, and *To Member #name* for each connected member. Each connection can have its own condition at that end, with a **pencil** and **X**, for a hinge at one member but not another.

## Common problems

**The structural objects aren't visible.**
: Bonsai hides the `IfcStructuralItem` collection. Click its eye in the Outliner.

**Edit Axis fails with a `TypeError`.**
: The member has no axis yet; the edit fails on that. The script sets an axis on every member it creates. Listed as [E-11](../appendices/upstream-errata.md).

**Show Loads fails.**
: See the warning above.

## Checkpoint

[`37-structural.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/37-structural.ifc): everything from Chapter 36, with force units, the "Frame B, ground floor" analysis model, five members, six connections, supports, and the dead load case.

## Next

[Chapter 38](38-services-and-systems/index.md) turns from structure to services: ducts, pipes, and the systems they belong to.

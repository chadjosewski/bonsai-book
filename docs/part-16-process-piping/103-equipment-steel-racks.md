---
shots:
- id: 103-01
  file: images/103-01-plant-from-the-south-west.jpg
  kind: render
  size: [1920, 1080]
  status: manual
  note: project/gasplant/deliverables/views.py, view 01 in views.json, on MBR-federated.ifc, Cycles 48 samples
- id: 103-02
  file: images/103-02-compression-and-the-rack.jpg
  kind: render
  size: [1920, 1080]
  status: manual
  note: project/gasplant/deliverables/views.py, view 02 in views.json
- id: 103-03
  file: images/103-03-plot-plan.svg
  kind: diagram
  status: manual
  note: project/gasplant/deliverables/plot_plan.py, from MBR-EQP, MBR-STR and MBR-CIV
- id: 103-04
  file: images/103-04-slug-catcher-ports.png
  kind: ui
  status: recipe
  project: gasplant
  checkpoint: MBR-EQP
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    C.restore_panels()
    f = tool.Ifc.get()
    tank = next(e for e in f.by_type("IfcTank") if e.Name.startswith("V-102"))
    C.select(tool.Ifc.get_object(tank))
    C.open_panels(["BIM_PT_ports"], {"BIM_PT_ports"})
    C.tab("SERVICES")
    C.properties_width(800)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_ports"])
  teardown: C.restore_panels(["BIM_PT_ports"])
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [125 · Equipment, steelwork and pipe racks](../v1-5-part-16/125.md).


# 103. Equipment, steel structures and pipe racks

--8<-- "tested-on.md"

Before a single pipe is routed, the plant has a shape: the equipment on the plot, a pipe rack down the middle for the lines to run along, platforms where people have to reach valves and nozzles, and foundations under all of it. That arrangement decides how long the pipes are, how many bends they need, whether an operator can reach a valve, and whether the plant is safe: the flare far enough from the control room, the tanks far enough apart. This chapter models the equipment with its nozzles, the rack and the platforms, and checks the layout against the brief's spacing rules. By the end you'll have the equipment, steel and civil models, a plot plan drawn from them, and a check that says how far every spacing rule is from failing.

## Concepts

### Layout follows the process, and the rack

A small plant is usually laid out along its process: units in the order the gas flows through them, either side of a pipe rack that carries the lines between them. Moorbrück's runs west to east: inlet, compression, dehydration, metering and export, with liquids south of the rack and relief to the north-east. Equipment that's connected stands close, so its lines are short; equipment that's dangerous stands far from people and from what could ignite it; and everything needs access for a crane, a truck or a forklift, which is what the ring road is for.

![The Moorbrück gas plant from the south-west: the inlet vessels on the left, the compressor shelter, the rack down the middle, the tanks on the right and the flare in the far corner. Pipes are coloured by service: process gas blue, flare red, fuel gas yellow, TEG purple](images/103-01-plant-from-the-south-west.jpg)

### Equipment is an envelope with nozzles

A piping designer needs three things from a piece of equipment: the space it takes, where its nozzles are, and what it stands on. The rest, its internals, its trim, its paint, comes from the vendor later. So each item here is a simple solid of the right size: a horizontal vessel is a cylinder with two heads on saddles, a vertical vessel a cylinder on its base, a compressor package a box. What matters is that the **nozzles** are exactly right, because every pipe in Chapter 104 is routed to them. Each nozzle is a port at its face, pointing out, and a short stub behind it so it shows.

### Steel is profiles on axes

A pipe rack is a row of portal frames, two columns and a beam at each tier, tied together by stringers along its length and braced in its end bays. Each member is a profile, `HEB 300` or `IPE 300`, swept along an axis between two points, as in [Chapter 17](../part-3-building-elements/17-columns-and-beams.md). Bonsai stores a member's profile in its type's material profile set, so a schedule can count metres of `HEB 300` and an analysis model can read the sections ([Chapter 74](../part-11-building-disciplines/74-structural.md)).

## The equipment model

The equipment comes from [`s01_equipment.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/build/s01_equipment.py), and every position and size from [`definitions.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/build/definitions.py). An item's definition, the slug catcher:

```python
_h("V-102", "Slug catcher", "IfcTank", "PRESSUREVESSEL", 40.0, 53.0, 2.4, 12.0, 1.0, [
    Nozzle("in", (34.0, 53.0, 2.2), W, 400), Nozzle("gas", (45.0, 53.0, 3.4), UP, 300),
    Nozzle("liquid", (46.0, 53.0, 1.4), E, 100), Nozzle("drain", (35.5, 53.0, 1.0), DOWN, 50)]),
```

A horizontal vessel (`_h`) centred at x 40, y 53, 2.4 m in diameter and 12 m long overall, its underside 1.0 m above the pad, with four nozzles: each a name, the point of its face in plant coordinates, the way it faces, and its size. The build turns that into:

- an `IfcTank` with the type `V-102 Slug catcher` (`PRESSUREVESSEL`), its `MBR_Equipment` property set on the type;
- a body: the shell, two heads, two saddles down to the pad, and a stub behind each nozzle;
- four `IfcDistributionPort`s, `V-102/in` and so on, with their flow direction: `SINK` for an inlet, `SOURCE` for an outlet, so Chapter 104's checks and Chapter 102's diagram can tell which way the gas goes.

Every item is contained in its area: `V-102` in *Inlet*, `K-201A` in *Compression*.

### Doing it in Bonsai

You can build the same thing by hand, and for a one-off item, such as a vendor skid that arrives late, you would:

1. Create an `IfcTankType`, `PRESSUREVESSEL`, with the **Add Element** dialog, and add an occurrence of it, as in [Chapter 23](../part-4-data/23-types-and-occurrences.md).
2. Model its body in Blender (a cylinder for the shell, two for the heads) and let Bonsai store it as a tessellated body, as in [Chapter 22](../part-3-building-elements/22-custom-elements/index.md).
3. For each nozzle, put the 3D cursor at the nozzle's face (++shift+s++, **Cursor to Selected** on a vertex there, or type its location in the sidebar's **View › 3D Cursor**), select the vessel, and click **+** (**Add Port**) in *Ports*. Set the port's flow direction.

![Screenshot 103-04 · The Ports panel with V-102 selected: 4 ports, each with an icon for its flow direction (arrows out for the three outlets, in for the inlet), hidden until shown with the eye, and disconnected, because the pipes that meet them are in MBR-PIP, another file](images/103-04-slug-catcher-ports.png){ width="800" }

Step 3 is where hand-built equipment goes wrong: a port placed by eye is a few millimetres off, and Chapter 104's check is strict about where a pipe meets a nozzle. When positions come from a vendor's datasheet, type them.

### A frame that faces the wrong way

Every solid in the plant is a profile extruded along a direction, and every element has a placement. Both are axis placements in IFC: a point, a Z direction and an X direction. For an upright element, Z is up, and X should be east, so that the placement is simply a move: no turn. The first build of this model chose X as *south* for upright frames, a perfectly valid frame, but a turned one. The boxes and cylinders didn't show it, because they look the same turned a quarter. The horizontal vessels did: they lay north–south instead of east–west, though their nozzles, placed separately, were where they should be.

Nothing in IFC is wrong with a turned placement, so no validator catches it, and no piping check did either: they read ports, and the ports were right. The plot plan below found it, the first time it was drawn, because the vessels and their nozzle stubs visibly disagreed. The lesson for scripted models: make an upright placement the identity, look at the plan of what you built, and don't trust checks that only read ports to tell you the geometry is right. Fixing it moved the vessels' bodies, and the clash check in Chapter 104 then found two new problems, a stub sticking out of the flare stack and a guard rail across a pipe, both fixed before this chapter was written.

## The pipe rack

The rack is in the steel model, [`s03_structure.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/build/s03_structure.py):

| Item | Value |
| --- | --- |
| Length | 66 m, x 31 to 97: eleven 6 m bays, twelve frames |
| Width | 6 m, y 36 to 42 |
| Tiers | Lower and upper, top of steel +5.000 and +7.000 |
| Columns | `HEB 300`, 24 |
| Frame beams | `IPE 300`, two per frame, 24 |
| Stringers | `HEA 200` along both sides at both tiers, 44 |
| Bracing | `L 80×8` in the two end bays, both sides |

Two tiers is common: the big process lines on the lower tier, where they're easier to reach and support; the flare header, utilities and small lines on the upper. Lines change tier only at the rack's ends, or where they leave it. The clear height under the lower tier's beams is 4.7 m, enough for maintenance vehicles to pass beneath.

![The compression area: the shelter roof over the two compressor packages, the rack behind it, the condensate tanks on the right](images/103-02-compression-and-the-rack.jpg)

The beams sit with their tops at the tier level: a beam's axis runs 150 mm below, half an `IPE 300`'s depth. Pipes sit on the beams on **pipe shoes**, short welded supports that keep the pipe off the steel and let it slide; the build places a shoe wherever a rack line crosses a frame, 27 in all, as `IfcMember` with a user-defined type `PIPESHOE` and the line's number in an `MBR_Support` property set. A shoe is the first thing a stress engineer asks about, and having one per frame per line in the model means the support schedule writes itself.

### Doing it in Bonsai

A rack is repetitive, which is what Bonsai's arrays are for:

1. Make the three types first: `Rack column HEB 300`, `Rack beam IPE 300`, `Rack stringer HEA 200`, each an `IfcColumnType` or `IfcBeamType` with its profile, as in [Chapter 17](../part-3-building-elements/17-columns-and-beams.md).
2. Model one frame: two columns from the pad to +7.000, and a beam at each tier with its top at the tier level.
3. Select the frame's members and add an array along x, 12 items at 6 m, as in [Chapter 22](../part-3-building-elements/22-custom-elements/1-arrays.md).
4. Add the stringers bay by bay, and the bracing in the end bays.

## Platforms and ladders

Wherever an operator has to reach a valve, a nozzle or an instrument more than 2 m up, there's a platform. Moorbrück has four:

| Platform | Level | Serves |
| --- | --- | --- |
| `V-103` | +2.000 | The inlet separator's top nozzles and relief valve |
| `V-201A` | +5.000 | Scrubber A's outlet and relief valve |
| `V-201B` | +3.400 | Scrubber B's outlet and relief valve |
| `C-301` | +8.500 | The contactor's lean TEG inlet and level instruments |

Each is a grating (`IfcSlab`, `FLOOR`, with the type `Grating 30 mm`), four posts, a guard rail with a knee rail at 0.5 m and a top rail at 1.1 m (`IfcRailing`, `GUARDRAIL`), and a ladder (`IfcStairFlight`, `LADDER`). The rail runs on the open sides: not on the side against the vessel, and not on the ladder's side, where the ladder's own stiles carry on above the deck. At `C-301` the ladder stands on the south side, because the lean TEG line comes in from the north.

The two scrubbers are identical, and their platforms shouldn't differ. They do on purpose: `V-201A`'s is set at +5.000, in the path of its relief line, to plant the brief's third fault, a line routed straight through a grating. Chapter 104's checks find it; in Chapter 104's render it's the red pipe dropping through the deck.

## Foundations, roads and the control room

The civil model, [`s04_civil.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/build/s04_civil.py), is deliberately plain: it's there so the other models have something to stand on and something to clash with.

| Element | IFC | Count |
| --- | --- | --- |
| Gravel pad, 110 × 70 m, 300 mm | `IfcSlab`, `PAVING` | 1 |
| Ring road and gate, 6 m wide | `IfcPavement`, `FLEXIBLE` | 4 |
| Footings: rack columns, equipment, saddles | `IfcFooting`, `PAD_FOOTING` | 52 |
| Fence, 2.4 m | `IfcRailing`, `FENCE` | 5 runs, gap at the gate |
| Compressor shelter: roof on four columns | `IfcSlab` `ROOF`, `IfcColumn` | 5 |
| Control room and electrical building | `IfcBuilding` with walls, floor and roof | 1 |

Every item of equipment that stands on the pad has a foundation under it, one per horizontal vessel's saddle, so the civil engineer's foundation schedule and the equipment list agree.

## The plot plan and the spacing check

The brief has three spacing rules, minimums from published loss-prevention guidance, marked *(illustrative)* because nobody has checked them for this plant:

1. The flare at least 90 m from the control room.
2. The control room at least 15 m from the nearest process equipment.
3. Storage tanks at least one diameter apart, shell to shell.

They're checked by [`check_spacing.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/checks/check_spacing.py), which measures between the elements' footprints in plan:

```bash
cd project/gasplant
python checks/check_spacing.py MBR-EQP.ifc MBR-CIV.ifc
```

```text
pass  Flare to control room: FL-701: 101.0 m, minimum 90 m, margin +11.0 m
pass  Control room to process equipment: nearest is V-103: 22.9 m, minimum 15 m, margin +7.9 m
pass  Tank to tank: T-601 and T-602: 4.0 m, minimum 4 m, margin +0.0 m
pass  Tank to tank: T-602 and T-603: 4.0 m, minimum 4 m, margin +0.0 m
```

A footprint is the element's silhouette from above: every triangle of its body projected onto the plan and merged, so a vessel's footprint includes its nozzles and saddles ([`footprints.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/build/footprints.py)). Distances are edge to edge, which is how spacing rules are written: the flare stack's edge to the control room's wall, not centre to centre.

Read the margins, not just the verdicts. The tanks pass with nothing to spare: they're exactly one diameter apart. That's a layout decision worth recording, because moving either tank a few centimetres towards the other fails the rule. The check prints the margin so the decision is visible every time it runs.

The same footprints draw the plot plan, with [`plot_plan.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/deliverables/plot_plan.py):

![The plot plan, 1:400 on A3, drawn from the equipment, steel and civil models: every item tagged and coloured by area, the rack with its eleven bays, platforms dashed, and the 101.0 m from the control room's walls to the flare](images/103-03-plot-plan.svg){ width="900" }

It isn't a drawing from Bonsai's drawing system ([Chapter 29](../part-5-documentation/29-drawings-and-views/index.md)): it's an SVG written straight from the models' geometry, because a plot plan is mostly outlines, tags and one dimension, and a script that reads the IFC can't fall out of date. Bonsai's plan drawing of the same models works too, and gives you its annotation tools; what it doesn't do is measure a spacing rule.

### Why the margins are in plan

Spacing rules are about fire and gas spreading across the ground, so they're measured in plan. The flare's is different in practice: what matters is the heat radiated from the flame at the top of the stack, which depends on the flare's height and the gas it burns. That's a calculation for a process safety engineer, not a distance check. The 90 m here is a floor below which nobody would start that calculation.

## Common problems

**A vessel lies the wrong way, but its nozzles are right.**
: Its placement or its body's axis placement has a turned X direction. Check the element's placement matrix: an upright element should have X = (1, 0, 0). See *A frame that faces the wrong way*, above.

**A footprint includes something far from its element.**
: A nozzle stub placed in the wrong frame. Footprints are exact silhouettes, so a stray stub shows as a separate island in plan.

**The spacing check reports 0.0 m between two tanks.**
: They touch, or the check measured the wrong elements. Tank footprints come from the `IfcTank` elements whose predefined type is `STORAGE`; a pressure vessel isn't included.

**Steel members are turned 90° about their axis.**
: A member's profile orientation comes from its placement's X direction. Columns need their web along the rack's frame, beams their web vertical; set the X direction explicitly for each kind of member.

## Checkpoint

`MBR-EQP.ifc`, `MBR-STR.ifc` and `MBR-CIV.ifc` in `project/gasplant/`, with the spacing check in `checks/check_spacing.py` and the plot plan in `deliverables/MBR-plot-plan.svg`. CI runs the spacing check with the piping checks.

## Next

[Chapter 104](104-piping.md) routes the 54 lines between the nozzles, along the rack, and checks them against the equipment and the steel.

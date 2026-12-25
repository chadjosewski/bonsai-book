---
shots:
- id: 102-01
  file: images/102-01-block-flow.svg
  kind: diagram
  status: manual
  note: project/gasplant/deliverables/block_flow.py, from MBR-PIP and MBR-EQP
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [124 · The plant brief and the process behind the model](../v1-5-part-16/124.md).


# 102. The gas plant brief: process, equipment, pipe classes and line numbers

--8<-- "tested-on.md"

Every part of this book so far has been about buildings. Part 16 models a different kind of facility: a small gas processing plant, where the building is a control room by the gate and almost everything else is equipment, steel and pipe. Plant design has its own software (AVEVA E3D, Hexagon Smart 3D, AutoCAD Plant 3D) and its own deliverables, and Bonsai doesn't replace them. What it can do is hold a plant model in open IFC, with real piping systems connected port to port, check it, and exchange it with those tools and with everyone who doesn't own them. This chapter sets the plant up: the brief it's modelled from, the process in one diagram, the equipment list, the four pipe classes, and the line numbers that tie every pipe to its line. By the end you'll know what each of the four models holds and why it's built the way it is.

## Concepts

### A plant is a process first

A building is designed around rooms; a process plant is designed around what flows through it. The engineer starts from a **process flow diagram** (PFD): the main equipment and the streams between them, with flows, pressures and temperatures. The **piping and instrumentation diagram** (P&ID) adds every line, valve and instrument. Only then does anyone place equipment on a plot and route pipe. The 3D model comes last, and it has to agree with the P&IDs: every line on a P&ID is in the model, with the same number, the same size and the same valves.

This book doesn't draw P&IDs: that's 2D schematic work with its own tools. Instead, the plant's lines are a table, `lines.csv`, that plays the P&ID's part: each row is a line, with its number, where it starts and ends, its valves and how it's routed. The model is built from that table, and the line list Chapter 105 writes from the model has to match it.

### Equipment, piping and steel are separate models

A plant project splits by discipline the way a building does, but the disciplines are different. Process and mechanical engineers own the **equipment**; piping designers own the **piping**; structural engineers own the **steel**; civil engineers own the **foundations, roads and buildings**. Each is a separate IFC model, federated for review, as the Rheinhafen Quarter's are ([Chapter 66](../part-10-coordination-in-practice/66-federating-in-the-viewer.md)). What ties them together is position: a pipe ends where a nozzle is, a pipe shoe sits where a beam is, a vessel stands on its foundation. The checks in Chapter 104 test exactly those meetings.

### IFC4X3 for plant

IFC4's spatial structure was written for buildings: a site, a building, storeys. A plant isn't a building with storeys; it's a facility divided into areas. IFC4X3 ADD2 has the classes for that, `IfcFacility` and `IfcFacilityPartCommon`, and it's the current standard, so the plant's models are IFC4X3, as the Rheinhafen Quarter's infrastructure model is ([Chapter 93](../part-14-specialist-domains/93-infrastructure-ifc4x3.md)). The distribution classes, pipes, fittings, valves, tanks, pumps, compressors, are the same in both. Where IFC has no enumeration for a plant item, such as a pig trap or an air-cooled exchanger, the type is `USERDEFINED` with the plant's name for it. Bonsai 0.9 opens, edits and saves IFC4X3 models, including their piping systems and ports.

## The brief

The brief is [`project/gasplant/BRIEF.md`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/BRIEF.md). Like the Rheinhafen Quarter's, it's the specification the model is built from, and it comes first: change the brief, then the build. It's fictional, and it says so. The field, the operator and every number are invented to exercise Bonsai, and values marked *(illustrative)* are plausible but unchecked by any engineer. Don't use it for a real plant.

In one paragraph: Moorbrück is a small onshore gas field in Lower Saxony. Its gas arrives by one gathering line, wet and warm, with some condensate and water. The plant separates the liquids, compresses the gas from 35 to 70 bar(g), dries it with triethylene glycol (TEG), meters it and sends it into the transmission grid. Anything the plant has to relieve goes to an elevated flare through a knock-out drum.

| Item | Value |
| --- | --- |
| Plot | 110 × 70 m inside the fence, a gravel pad, ±0.00 = 18.20 m NHN |
| Coordinates | `EPSG:25832`, plant origin at the south-west fence corner, plant north = true north |
| Design flow | 1.2 million Sm³/d *(illustrative)* |
| Pressures | Inlet 35 bar(g), export 70 bar(g) *(illustrative)* |
| Piping code | ASME B31.3 Process Piping |
| Models | `MBR-EQP` equipment, `MBR-PIP` piping, `MBR-STR` steel, `MBR-CIV` civil |

The brief's § 11 records the decisions made walking through its first draft. One of them is worth reading as an example of how a brief gets corrected: the first draft put the dehydration unit in the Class 300 pipe class, but the contactor runs after the compressors, at 70 bar(g), above what Class 300 carbon steel flanges are rated for at the design temperature. So dehydration moved to the Class 600 class. A reader who knows piping would have caught that; the point of writing the brief down is that someone can.

## The process

The plant has six areas, west to east in process order, either side of one central pipe rack:

1. **Inlet.** A pig receiver (`V-101`) for cleaning pigs sent down the gathering line; a slug catcher (`V-102`) that takes the slugs of liquid that arrive with the gas; a three-phase inlet separator (`V-103`) that splits gas, condensate and water.
2. **Compression.** Two trains, each half the plant's capacity: a suction scrubber (`V-201A/B`), a reciprocating compressor driven by a gas engine (`K-201A/B`), and an air-cooled aftercooler (`E-201A/B`).
3. **Dehydration.** The gas flows up through a glycol contactor (`C-301`) against lean TEG flowing down; the TEG takes the water. A packaged regeneration skid (`X-302`) boils the water out of the rich TEG and sends it back. A gas/glycol exchanger (`E-301`) sits on the gas outlet.
4. **Metering and export.** Two ultrasonic fiscal meter runs (`FT-401A/B`), either able to take the full flow, and a pig launcher (`V-501`) on the export line.
5. **Liquids.** Two condensate tanks and a produced water tank, each with a truck loading pump.
6. **Relief and utilities.** A flare header from every relief valve to a knock-out drum (`V-701`) and the flare (`FL-701`); a closed drain drum, buried (`V-801`); instrument air; and a fuel gas scrubber feeding the compressors' engines and the TEG reboiler.

Here it is as a block flow diagram: one box per item, and an arrow wherever the piping joins one item's outlet to another's inlet.

![The Moorbrück gas plant's block flow diagram, drawn from the piping model: process gas from the gathering line through inlet, compression, dehydration and metering to the grid; condensate and produced water to their tanks; every relief to the flare knock-out drum. Drains, fuel gas and instrument air are left off](images/102-01-block-flow.svg){ width="900" }

The diagram isn't drawn by hand. [`block_flow.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/deliverables/block_flow.py) places the boxes, but every arrow comes from the piping model: it walks each connected network of pipes, fittings and valves, finds the equipment nozzles at its open ends, and joins every outlet to every inlet on the same network. So the diagram can catch a modelling mistake. Look at `V-102`, the slug catcher: it's the only pressure vessel in the inlet and compression areas with no red arrow to the flare. That's one of the brief's four planted faults (§ 10), a vessel with no relief path, and Chapter 104's check finds it too.

## The equipment list

The brief lists about 30 items, each with a tag, an IFC class and a size for the model. Tags follow the common plant convention: a letter for the kind of item, a three-digit number whose first digit is the area, and a letter for a duplicate.

| Letter | Kind | Examples |
| --- | --- | --- |
| `V` | Vessel, drum, pig trap | `V-102` slug catcher, `V-701` flare knock-out drum |
| `C` | Column | `C-301` glycol contactor |
| `K` | Compressor | `K-201A/B` |
| `E` | Heat exchanger | `E-201A/B` aftercoolers, `E-301` |
| `P` | Pump | `P-601A/B` |
| `T` | Tank | `T-601` condensate tank |
| `X` | Package | `X-302` TEG regeneration |
| `FT`, `FL` | Meter, flare | `FT-401A/B`, `FL-701` |

Choosing IFC classes for plant equipment takes some care, because IFC's classes are about what an element does, not what a plant engineer calls it:

| Item | IFC class and type | Why |
| --- | --- | --- |
| Pressure vessels, drums, the contactor | `IfcTank`, `PRESSUREVESSEL` | IFC4X3 has no vessel or column class; a pressure vessel is a tank that holds pressure |
| Storage tanks | `IfcTank`, `STORAGE` | |
| Pig traps | `IfcPipeFitting`, `USERDEFINED`, its type's `ElementType` `PIGTRAP` | A pig trap is part of the line, with a flanged barrel; no enumeration fits |
| Compressors | `IfcCompressor`, `RECIPROCATING` | |
| Aftercoolers | `IfcHeatExchanger`, `USERDEFINED`, `AIRCOOLED` | `IfcHeatExchangerTypeEnum` has plate, shell-and-tube and turnout heating, none air-cooled |
| Meter runs | `IfcFlowMeter`, `GASMETER` | |
| The flare | `IfcBurner`, `USERDEFINED`, `FLARETIP`, on an `IfcColumn` for the stack | `IfcBurnerTypeEnum` has no values but user-defined |
| The TEG package | `IfcElementAssembly`, with its reboiler, column, pumps and filter as its parts | A vendor package is many items delivered as one |

Every item's type carries an `MBR_Equipment` property set with its tag, service, design pressure and temperature, and size. Its **nozzles** are ports (`IfcDistributionPort`), each at the nozzle's face, pointing out, with its size: the slug catcher has four, the contactor six. Ports are what the piping connects to, and how a check knows where a pipe should end ([Chapter 38](../part-6-model-to-site/38-services-and-systems/index.md#ports-and-flow-direction) introduced them).

!!! note "Why the equipment isn't detailed"
    A real equipment model comes from the vendor: a compressor package with its frame, cylinders, bottles and coolers, as a STEP file or an IFC export. Here every item is a simple solid, a shell with heads, a box, a cylinder, with its nozzles in the right places. That's what the piping designer needs from equipment: its envelope, its nozzles and its supports. [Chapter 107](../part-17-detailing-for-visualisation/107-render-only-detail.md) swaps detail in for a render without putting it in the IFC.

## Pipe classes

A **pipe class** (or piping specification) is a named set of rules for every line that uses it: the pressure rating, the pipe material and wall thickness, the flange and gasket types, the bolting, the corrosion allowance and which valves to use. Classes are what keep a plant buildable: a designer picks the class, and every component follows. The plant has four, in [`pipe-classes.csv`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/pipe-classes.csv):

| Class | Rating | Material | Schedule | Used for |
| --- | --- | --- | --- | --- |
| `A1` | Class 150 | Carbon steel, ASTM A106 Gr. B | 80 to DN 40, 40 above | Utilities, condensate, produced water, flare, drains, TEG regeneration |
| `C1` | Class 300 | Carbon steel, ASTM A106 Gr. B | 80 to DN 40, 40 above | The inlet at 35 bar(g), up to the compressor suction |
| `B1` | Class 600 | Carbon steel, ASTM A106 Gr. B | 80 | Compressor discharge, dehydration, metering, export |
| `G1` | Class 150 | Galvanised steel, ASTM A53 Gr. B, threaded | 80 to DN 40, 40 above | Instrument air |

The classes change where the pressure does. A compressor's suction is `C1` and its discharge `B1`; a level control valve on the inlet separator's condensate outlet drops the pressure into the tank, so the line upstream of it is `C1` and downstream `A1`. Those **spec breaks** are where a valve of the higher class meets a pipe of the lower, and the model marks them (Chapter 104).

In the model, a class is a set of types. Each class and size has its own pipe segment type, `PIPE-B1-DN250`, with an `MBR_PipeClass` property set (class, rating, material, size) and a material profile set: the pipe's steel and its round hollow profile, outside diameter from ASME B36.10M and wall thickness from the class's schedule. Bends, tees, caps and valves have types the same way: `BEND-B1-DN250`, `CHECK-CL600-DN250`. A valve's rating is in its type's name and in its `MBR_Valve` property set, so a check can compare it with its line's class.

## Line numbers

Every line has a number that says what it is, in the brief's format `<size>-<service>-<sequence>-<class>-<insulation>`:

```text
250-PG-2005-B1-N
 │   │   │   │  └── insulation: N none, H hot (heat conservation)
 │   │   │   └───── pipe class
 │   │   └───────── sequence: first digit is the area (2 = compression)
 │   └───────────── service: PG process gas
 └───────────────── nominal size, DN
```

Services are two-letter codes: `PG` process gas, `FG` fuel gas, `CO` condensate, `PW` produced water, `TG` TEG, `FL` flare, `DR` drains, `IA` instrument air. A line runs from one piece of equipment, or a tee on a header, to another, and its number changes where any part of it would: at a change of size, of class or of service.

The line number goes on every element of the line, in an `MBR_Line` property set with the line's size, service, class and insulation as separate properties too. That way a schedule can group by line, a check can find a line's elements, and an isometric can follow one line from end to end (Chapter 105). Each element also belongs to the `IfcDistributionSystem` for its service, `PG`, `FL` and so on, with its `PredefinedType` set to match (`GAS`, `EXHAUST`, `DRAINAGE`), so a reviewer in Bonsai can show or hide a whole service at once.

!!! note "Why not one system per line"
    Bonsai's **Systems** panel lists systems, and a plant has hundreds of lines. One system per service keeps that list short and matches how people review a plant: "show me all the flare piping". The line is a property, which every schedule and filter can read.

## The line table

[`lines.csv`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/lines.csv) is the P&ID in table form, 54 lines. Four rows:

| Line | From | To | Route | Valves |
| --- | --- | --- | --- | --- |
| `300-PG-1003-C1-N` | `V-102/gas` | `V-103/in` | `rack-upper` | `ball@start;inst:PT-1003` |
| `250-PG-2005-B1-N` | `K-201A/discharge` | `E-201A/in` | `rack-lower` | `check@start;gate-cl300@start` |
| `100-CO-1005-C1-N` | `V-103/condensate` | `cv:LV-1005` | `direct@0.4` | `ball@end` |
| `80-FL-7012-A1-N` | `psv:PSV-2011A` | `tee:TEE-7012` | `direct@8.0` | |

The **From** and **To** columns name a nozzle (`V-103/in`), a control valve (`cv:LV-1005`, the spec break between `C1` and `A1`), a relief valve on a nozzle (`psv:`), a tee on another line (`tee:`), a cap on a header's end (`cap:`) or a battery limit at the fence (`bl:`). The **Route** says how the line gets there: straight across at a height (`direct@4.15`), or up into the rack on its lower or upper tier. **Valves** lists the valves at each end and the instrument connections on the line (`inst:PT-1003`, a pressure transmitter's tapping); `gate-cl300` is a deliberate mistake, the second of the planted faults, a Class 300 gate valve on a Class 600 line.

The build reads this table, routes each line ([`routing.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/build/routing.py)), and creates its pipes, bends, tees and valves. Chapter 104 covers that. The point here is that the lines are data first: they can be reviewed, counted and compared before anyone routes a pipe.

## Build the plant

The four models are built by scripts, as the Rheinhafen Quarter's infrastructure and services models are, because Bonsai 0.9 can't make tees or route a header in its interface (Chapter 104 says what it can do). From the repository's root:

```bash
python scripts/build_project.py gasplant
```

```text
MBR-EQP                        2100 entities    0.2 s
MBR-PIP                       22197 entities    2.1 s
MBR-STR                        3133 entities    0.2 s
MBR-CIV                        1214 entities    0.1 s
```

The models land in `build/gasplant/`; the committed copies are in `project/gasplant/`. Each build step is one model:

| Step | Model | Builds |
| --- | --- | --- |
| [`s01_equipment.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/build/s01_equipment.py) | `MBR-EQP` | 27 items of equipment with their nozzles |
| [`s02_piping.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/build/s02_piping.py) | `MBR-PIP` | 54 lines: 298 pipe segments, 206 fittings, 60 valves, 7 instrument connections, in 8 systems |
| [`s03_structure.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/build/s03_structure.py) | `MBR-STR` | The pipe rack, four platforms with ladders and rails, pipe shoes |
| [`s04_civil.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/build/s04_civil.py) | `MBR-CIV` | The pad, foundations, the ring road, the fence, the shelter roof and the control room |

All four read [`definitions.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/build/definitions.py): the equipment and its nozzles, the rack, the platforms, the classes and the lines. That's what keeps them in step: there's one place where `V-103`'s inlet nozzle is, and the vessel, the pipe that meets it and the platform beside it all read it from there.

### The spatial structure

Every model has the same tree, IFC4X3's for a facility that isn't a building:

```text
IfcProject  Moorbrück gas plant
└── IfcSite  Moorbrück gas plant
    └── IfcFacility  Moorbrück gas plant
        ├── IfcFacilityPartCommon  Inlet              (ABOVEGROUND, UsageType REGION)
        ├── IfcFacilityPartCommon  Compression
        ├── IfcFacilityPartCommon  Dehydration
        ├── IfcFacilityPartCommon  Metering and export
        ├── IfcFacilityPartCommon  Liquids
        ├── IfcFacilityPartCommon  Relief
        ├── IfcFacilityPartCommon  Utilities
        ├── IfcFacilityPartCommon  Pipe rack
        └── IfcFacilityPartCommon  Buildings and roads
```

The areas are facility parts, not storeys: a plant's areas are plan regions, and its elements stand at every height. `IfcFacilityPart` is abstract in IFC4X3 ADD2, so the parts are `IfcFacilityPartCommon`, the general-purpose one, with `UsageType` `REGION`. The civil model adds an `IfcBuilding` for the control room, with one storey. Every element is contained in its area, so Bonsai's **Spatial Decomposition** panel ([Chapter 10](../part-2-project-setup/10-spatial-structure/index.md)) lists the plant area by area.

The georeference is the same in every model: a map conversion from plant coordinates to `EPSG:25832`, origin at 370 000 E, 5 840 000 N, height 18.20 m NHN, no rotation, set up as in [Chapter 12](../part-2-project-setup/12-georeferencing.md).

### Open it in Bonsai

1. Open `project/gasplant/MBR-EQP.ifc` with **File › Open IFC Project**.
2. In *Project Overview › Spatial Decomposition*, expand the facility. The nine areas are listed with their element counts.
3. Select the slug catcher, `V-102`. *Object Information* shows it as an `IfcTank` of type `V-102 Slug catcher`, `PRESSUREVESSEL`; *Properties › MBR_Equipment* on its type gives its design pressure, 40 bar(g).
4. Expand **Ports** and click the eye icon (**Show Ports**, [Chapter 38](../part-6-model-to-site/38-services-and-systems/index.md#ports-and-flow-direction)). Four ports appear at the vessel's nozzles, named `V-102/in`, `V-102/gas`, `V-102/liquid` and `V-102/drain`.

Then link the other three models to see the plant whole: in *Project Overview › Links*, click **Link IFC** for each, as in [Chapter 45](../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md).

## Common problems

**Bonsai lists the areas under the site, with no facility.**
: The model is IFC4, not IFC4X3. `IfcFacility` doesn't exist in IFC4: rebuild from the scripts, which set `IFC4X3_ADD2`.

**A port is in the wrong place.**
: Nozzle positions are in `definitions.py`, in plant coordinates from the south-west fence corner, not relative to the vessel. Check the nozzle's `at` against the vessel's position and size.

**The line table and the model disagree.**
: The model is built from the table, so they can't unless the model was edited by hand afterwards. Rebuild, or update the table and rebuild. The line list in Chapter 105 is how to find the difference.

## Checkpoint

New: `project/gasplant/`, with the brief, `lines.csv`, `pipe-classes.csv`, the build in `build/` and the four models `MBR-EQP.ifc`, `MBR-PIP.ifc`, `MBR-STR.ifc` and `MBR-CIV.ifc`. CI rebuilds them and compares them with the committed copies.

## Next

[Chapter 103](103-equipment-steel-racks.md) places the equipment on the plot, builds the pipe rack and the platforms, and checks the layout against the brief's spacing rules.

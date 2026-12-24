---
shots:
- id: 104-01
  file: images/104-01-contactor-platform.jpg
  kind: render
  size: [1920, 1080]
  status: manual
  note: project/gasplant/deliverables/views.py, view 03 in views.json, on MBR-federated.ifc
- id: 104-02
  file: images/104-02-planted-clash.jpg
  kind: render
  size: [1920, 1080]
  status: manual
  note: project/gasplant/deliverables/views.py, view 04 in views.json
- id: 104-03
  file: images/104-03-process-gas-system.png
  kind: ui
  status: recipe
  project: gasplant
  checkpoint: MBR-PIP
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    C.restore_panels()
    import ifcopenshell.util.element as U
    props = bpy.context.scene.BIMSystemProperties
    props.system_class = "IfcDistributionSystem"
    bpy.ops.bim.load_systems()
    props.active_group_index = [i for i, s in enumerate(props.systems) if s.name == "PG"][0]
    f = tool.Ifc.get()
    pipe = next(p for p in f.by_type("IfcPipeSegment") if U.get_pset(p, "MBR_Line", "LineNumber") == "300-PG-1003-C1-N")
    C.select(tool.Ifc.get_object(pipe))
    C.open_panels(["BIM_PT_systems"], {"BIM_PT_systems"})
    C.tab("SERVICES")
    C.properties_width(800)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_systems"])
  teardown: C.restore_panels(["BIM_PT_systems"])
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [126 · Pipe routing, fittings, valves and instruments](../v1-5-part-16/126.md).


# 104. Piping: specifications, routing, fittings, valves and instrument connections

--8<-- "tested-on.md"

Piping is most of a process plant's model, by element count and by the work that goes into it. Each of Moorbrück's 54 lines runs from a nozzle, a header or a battery limit to another, in its class and size, with a long-radius bend at every turn, tees where branches join, valves where the P&ID puts them, and tappings for instruments. Every joint is a pair of connected ports, so the model knows what's joined to what, and which way things flow. This chapter covers how the piping is built, what Bonsai 0.9 can do to it by hand, and the checks that make it trustworthy: every end meets a nozzle, every valve is rated for its line, nothing runs through steel, and every vessel can relieve to the flare. By the end you'll have the piping model, and a check that finds the brief's four planted faults and nothing else.

## Concepts

### What a line is made of

A line in the model is a chain of elements joined port to port:

| Element | IFC | Type, for example |
| --- | --- | --- |
| Straight pipe | `IfcPipeSegment`, `RIGIDSEGMENT` | `PIPE-B1-DN250` |
| Bend, long radius (1.5 × the outside diameter) | `IfcPipeFitting`, `BEND` | `BEND-B1-DN250` |
| Tee, where a branch joins a header | `IfcPipeFitting`, `JUNCTION` | `TEE-A1-DN300x80` |
| Cap on a header's dead end | `IfcPipeFitting`, `OBSTRUCTION` | `CAP-B1-DN300` |
| Battery limit, where the line leaves the plant | `IfcPipeFitting`, `USERDEFINED` `BATTERYLIMIT` | |
| Isolating and check valves | `IfcValve`, `ISOLATING` or `CHECK` | `BALL-CL600-DN250` |
| Control valves, at the spec breaks | `IfcValve`, `REGULATING` | `CONTROL-C1-DN80` |
| Relief valves, on vessel nozzles | `IfcValve`, `PRESSURERELIEF` | `PSV-DN80x80` |
| Instrument connections | `IfcSensor`, with `MBR_Instrument` | |

Every one carries the line's `MBR_Line` property set and belongs to its service's system. The ports at each joint are connected, and their flow directions run with the gas: the upstream element's port is `SOURCE`, the downstream one's `SINK`. That's what lets Chapter 102's diagram, and Chapter 105's isometrics, follow a line from end to end.

### Routing rules

Pipe routing is a craft with rules of thumb, and the build encodes a few of them in [`routing.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/build/routing.py):

- **Orthogonal runs.** Pipes run east–west, north–south or vertical, never diagonally, so they can be supported, drawn and fabricated.
- **A straight length out of every nozzle, tee and valve,** at least 0.6 m here, before the first bend: room for the flange, the bolts and a spanner.
- **Rack lanes.** Each rack line has its own lane across the rack's width, with 250 mm clear between pipes, and stays in it from end to end.
- **Cross below, then rise.** A line joining the rack crosses to its lane 0.85 m below its tier, then rises onto it, so it never crosses another line at the same height.
- **Long-radius bends**, 1.5 × the outside diameter, at every change of direction.

These are simplified. A real piping designer also thinks about stress, drainage, access, and how the line will be erected. The rules are there to give a model that's plausible and consistent, and to show what a scripted route can hold.

### Spec breaks and relief

A line changes class where its pressure changes, and the change is always at a valve of the higher class. On Moorbrück that's the four control valves: `LV-1005` and `LV-1007` drop the inlet separator's liquids from 35 bar(g) to the tanks, `LV-3004` the rich TEG into the regeneration package, `PV-6001` the fuel gas taken from the export line. Each carries an `MBR_SpecBreak` property set saying which class is upstream. Relief valves join two classes too: the vessel's at the inlet, the flare header's at the outlet.

Every pressure vessel needs a relief path: a relief valve on a nozzle, and a line from it to the flare header, through the knock-out drum to the flare. A vessel without one is a safety finding, not a drafting one.

## What Bonsai 0.9 does with piping

Tested on Bonsai 0.9 with this chapter's model, or, where it says so, from Bonsai's own tool list:

| | |
| --- | --- |
| Open the piping model: segments, fittings, valves, ports, systems | Yes: 571 elements, 1,133 ports, 8 systems; ports show with **Show Ports** |
| Draw a run with the **Pipe Tool**, with bends at its corners (**Add Fitting**) | Yes, as for ducts in [Chapter 38](../part-6-model-to-site/38-services-and-systems/index.md#draw-the-run) |
| Add a cap (**Add Obstruction**) or a transition between sizes | Yes |
| Make a tee | Not at this version: **Add Fitting** makes bends, transitions and caps |
| Split a segment at the 3D cursor (**Split Pipe Segment at Cursor**) | Yes: on `300-PG-1003-C1-N`'s longest pipe, 15.37 m, it made two connected segments, both with the line's properties |
| Extend a segment to the 3D cursor; join two segments (**Join MEP Segments**) | In the tool list at this version; not needed on this model, so not tested here |
| Select a run (**Select MEP Path Members**) | Yes: from a pipe of `300-PG-1003-C1-N`, its pipes and bends, 16 elements, stopping at its valve |
| Set a segment's profile from its type's material profile set | **Set MEP segment Material Profile** is in the tool list; this model's segments already carry their types' profiles |
| Connect a pipe to a nozzle in another model | No: ports connect within one model. Across models, ends meet by position, and a check proves it |
| Route a line through a rack, or check a pipe class | No |

So the plant's piping is built by a script, and Bonsai is where it's reviewed, edited and checked. That's how most plant projects use a general-purpose BIM tool anyway: the routing happens in plant design software, and the IFC is for everyone else.

### Editing a line in Bonsai

The common edit on a finished line is to add something to it: a tapping, a drain, a spool break. To split a pipe where an instrument will go:

1. Open `MBR-PIP.ifc`. In *Services and Systems › Services › Systems*, load the systems and select `PG` with its select arrow, then hide everything else (++shift+h++), so only process gas shows.
2. Select one pipe of `300-PG-1003-C1-N`, press ++f3++ and run **Select MEP Path Members**: the line's pipes and bends are selected, 16 elements, up to its ball valve.
3. Select only the longest pipe, the 15.37 m run on the rack. Snap the 3D cursor to where the instrument goes (++shift+right-button++ on the pipe, or type the point in *Sidebar › View › 3D Cursor*).
4. Run **Split Pipe Segment at Cursor**. The pipe becomes two, joined by a pair of connected ports, both with `MBR_Line` and both in the `PG` system.

![Screenshot 104-03 · Services › Systems on MBR-PIP: the plant's eight line systems, PG highlighted, and a pipe of 300-PG-1003-C1-N selected, in PG](images/104-03-process-gas-system.png){ width="800" }

What Bonsai doesn't do is put a tee or an instrument connection in the gap: that's the scripted build's job here, from the `inst:` entries in the line table. If you edit the model by hand, keep the line table in step, or the next build will undo your edit. The line table is the source of truth, as the brief is for the building in Part 7.

## How the piping is built

[`s02_piping.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/build/s02_piping.py) reads the routes and builds them. For one line, `250-PG-2005-B1-N`, the discharge of compressor A to its aftercooler:

1. **The route.** `routing.py` turns the line table's `rack-lower` into a polyline: out of `K-201A`'s discharge nozzle northwards, up to just under the lower tier, across to the line's lane, onto the tier, along the rack, and down into `E-201A`'s inlet.
2. **The components along it.** The valves from the table, a check valve and a gate valve at the start, take their length (1.5 × the outside diameter plus 0.2 m) out of the first leg; the rest of each leg is pipe.
3. **The bends.** At each corner of the polyline, the legs are cut back by the bend's radius, 1.5 times the outside diameter, and an elbow fills the gap, with a port at each end facing along the pipe. The elbow is a part: its type, `BEND-B1-DN250` for this line, holds the shape once, the pipe's hollow section swept 90° along a quarter-circle arc (an `IfcFixedReferenceSweptAreaSolid` along a trimmed `IfcCircle`), and every elbow of that class and size is a mapped copy of it, placed and turned at its corner. Tees are parts the same way: the run and the branch as hollow extrusions, per class and size.
4. **Types and ports.** Each component gets its type, by class and size, and a port at each end, connected to the next component's: `SOURCE` downstream, `SINK` upstream.
5. **Properties and systems.** `MBR_Line` on every component, and every component in the `PG` system.

The line's two ends are left open. Its first component meets `K-201A`'s discharge nozzle and its last meets `E-201A`'s inlet, but those nozzles are in `MBR-EQP`, a different file. IFC can't connect ports across files, so the piping's open ends sit exactly on the nozzles' ports, and the check below proves they do.

![The contactor's platform: the lean TEG line (purple) comes in from the north above the guard rail and drops inside the platform to its nozzle; the gas outlet (blue) leaves the top of the column](images/104-01-contactor-platform.jpg)

### Why the elbows are swept areas, not swept disks

IFC has a simpler way to model a bend: an `IfcSweptDiskSolid`, a disk swept along a curve. The first build used it, and it's valid IFC: IfcOpenShell draws a true arc from it. Bonsai doesn't. It brings a swept disk into Blender as a curve object with a round bevel, and approximates the arc with two straight pieces, so every bend shows as a mitred kink, and anything that works on meshes, a render or a USD export, leaves it out. A swept area along the same arc comes in as a mesh with a true curve. Making the elbow a type has two more benefits: the plant's 175 bends are 13 shapes, not 175, and a change to a size's elbow is a change to one type.

### Valves and instruments

A valve is modelled as a body, a short cylinder 1.4 times the pipe's diameter, with a stub for its stem, and two ports. Its type says its kind and rating: `BALL-CL600-DN250` is a full-bore ball valve, Class 600, DN 250. The `MBR_Valve` property set repeats them, with `EndConnection` `Flanged, RF`, so a check can compare its rating with its line's class without parsing names.

Instrument connections are `IfcSensor` elements with a predefined type for the measurement (`PRESSURESENSOR`, `TEMPERATURESENSOR`, `FLOWSENSOR`), placed on the pipe, with an `MBR_Instrument` property set: the tag, such as `PT-1003`, and the connection, a DN 20 nipple with an isolating valve. The instruments themselves aren't modelled: their positions and tags are what the piping designer is responsible for.

## The checks

[`check_piping.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/checks/check_piping.py) checks the piping against the equipment and the steel, across the three models:

1. **Ends.** Every open port on a line must meet a nozzle, within 5 mm, facing it. Two open ports at the same point are a joint that was never connected; one alone is a loose end.
2. **Ratings.** Every isolating and check valve must have its line's class rating: Class 150 in `A1`, 300 in `C1`, 600 in `B1`. Control and relief valves are skipped: they're where the class changes.
3. **Clashes.** No pipe, fitting or valve may pass through a platform's grating. This one uses the same geometry tree as Bonsai's clash detection ([Chapter 68](../part-10-coordination-in-practice/68-clash-detection-rules.md)): both sets go into one tree, and triangles that might touch are tested.
4. **Relief.** Every pressure vessel must have a relief valve on one of its nozzles whose outlet line reaches the flare knock-out drum, through the connected ports.

```bash
cd project/gasplant
python checks/check_piping.py MBR-PIP.ifc MBR-EQP.ifc MBR-STR.ifc
```

```text
1137 ports, 69 nozzles met, 60 valves, 4 platforms
Ends: 1 problem(s)
  100-DR-8001-A1-N, 50-DR-8014-A1-N: unconnected joint at (66.80, 27.80, -0.99)
Ratings: 1 problem(s)
  250-PG-2005-B1-N: 250-PG-2005-B1-N gate valve is Class 300, its class B1 needs Class 600
Clashes: 1 problem(s)
  80-FL-7012-A1-N: passes through the V-201A platform
Relief: 1 problem(s)
  V-102 Slug catcher: no relief valve on it reaches the flare
```

Exactly the brief's four planted faults, and nothing else. That's what CI checks, with [`test_checks.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/checks/tests/test_checks.py): a fifth finding fails the build, and so does one of the four going missing. A check that's never seen to fail can't be trusted, so the planted faults stay in the model as the check's own test.

### The four findings

**An unconnected joint.** Scrubber B's drain line, `50-DR-8014-A1-N`, ends where it should, at a tee on the drain header `100-DR-8001-A1-N`, buried 1 m below the pad. The two ports are in the same place, facing each other, but they aren't connected. In the model that's a missing relationship; in the field it's a drain that was never welded in. Bonsai shows it: select the tee, and in *Ports* its branch port reads *Port is disconnected*. To fix it, select the drain line's last pipe and the tee, and click the plug icon (**Connect MEP Elements**).

**A valve of the wrong class.** Compressor A's discharge has a Class 300 gate valve on a Class 600 line, where it would fail at the discharge pressure. A typical cause on a real project is a valve copied from the suction side, which is Class 300. The fix is a type change: `B1`'s isolating valves are full-bore ball valves, so assign `BALL-CL600-DN250`, the type the line's other valves already use.

**A line through a platform.** The relief line from scrubber A's relief valve to the flare header, `80-FL-7012-A1-N`, drops straight through the grating of the scrubber's platform.

![The planted clash: scrubber A's relief line (red) drops through its platform's grating; scrubber B, behind, has its platform lower and its relief line clear](images/104-02-planted-clash.jpg)

The fix is a route change in the line table: take the line off the platform's edge before it drops, or move the platform.

**A missing relief path.** The slug catcher, `V-102`, is a pressure vessel with no relief valve. Chapter 102's block flow diagram showed it first, as the one inlet vessel without a red arrow to the flare. The fix is a process decision, a relief valve and its line, which is why it's in the brief as a planted fault and not just a modelling error.

### Clashes across all the models

The platform check is one clash set; the full picture comes from IfcClash ([Chapter 68](../part-10-coordination-in-practice/68-clash-detection-rules.md)), with the piping against each of the other three models:

| Clash set | Clashes | What they are |
| --- | --- | --- |
| Pipe vs pipe | 0 | |
| Pipe vs equipment | 0 | Every pipe meets its nozzle face to face, without entering the vessel |
| Pipe vs steel | 1 | The planted one: `80-FL-7012-A1-N` through `V-201A`'s platform |
| Pipe vs civil | 5 | Drain lines through the gravel pad, to the buried drain drum: expected |

The five drain clashes are the kind of result a clash rule should filter out: buried lines are meant to pass through the pad. Filter them out of the rule, with a filter on the civil group as Chapter 68's rules use: the pad (`IfcSlab`, `PAVING`) left out of the civil group, or the drain service left out of the piping group.

Getting to zero took work, and the findings along the way are typical of a first routed model: lines crossing at the same height (fixed by the cross-below rule), bends running into vessel heads (fixed by moving nozzles and trimming the heads to the brief's sizes), the compressor shelter's roof too low for the discharge lines (raised to +6.5, and the brief updated), a ladder in front of a line (moved to the platform's other side), and a guard rail across the lean TEG line at the contactor (the line rerouted to come in above the rail). Each one was a change to `definitions.py` or the line table, and a rebuild.

## Common problems

**A pipe ends at a nozzle, but the check says it meets no nozzle.**
: It's more than 5 mm off, or it doesn't face the nozzle. Print the port's position and the nozzle's, and compare. A port placed by eye is almost always a few millimetres out.

**Split Pipe Segment at Cursor does nothing.**
: The 3D cursor isn't on the pipe's axis. Snap it to the pipe, or put it on the line between the segment's ports.

**The valve rating check flags a control valve.**
: It shouldn't: control and relief valves are skipped by their predefined types, `REGULATING` and `PRESSURERELIEF`. Check the valve's type.

**A line's elements aren't in its system.**
: Elements added by hand in Bonsai aren't assigned to a system unless you assign them: select them and click **Assign System** on the service's system.

**After a rebuild, a hand edit is gone.**
: The model is built from the line table. Make the change in `lines.csv` or `definitions.py` and rebuild.

## Checkpoint

`MBR-PIP.ifc` in `project/gasplant/`, with the checks in `checks/`: `check_piping.py` and its tests. CI rebuilds the four models, compares them with the committed ones, and checks that the piping check finds the four planted faults and only those.

## Next

[Chapter 105](105-deliverables-and-exchange/index.md) turns the models into the documents a plant project issues: the line list, the equipment list, isometrics, the plot plan, and a federated model checked with IDS, and exchanges them with plant design software.

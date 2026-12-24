---
shots:
- id: 75-01
  file: ../images/75-01-ventilation-level-1.svg
  kind: diagram
  status: manual
  note: project/tools/scripts/plan_figure.py, MEC-03-handover.ifc over ARC-28, Level 1
- id: 75-02
  file: ../images/75-02-systems-and-ports.png
  kind: ui
  status: recipe
  project: harbour-mec
  checkpoint: MEC-02-systems
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 3
  setup: |
    C.restore_panels()
    props = bpy.context.scene.BIMSystemProperties
    props.system_class = "IfcDistributionSystem"
    bpy.ops.bim.load_systems()
    props.active_group_index = [i for i, s in enumerate(props.systems) if s.name == "Office supply air"][0]
    f = tool.Ifc.get()
    t = next(e for e in f.by_type("IfcAirTerminal") if e.Name and e.Name.startswith("Level 1"))
    C.select(tool.Ifc.get_object(t))
    C.open_panels(["BIM_PT_systems", "BIM_PT_flow_controls", "BIM_PT_ports"], {"BIM_PT_systems", "BIM_PT_ports"})
    C.tab("SERVICES")
    C.properties_width(800)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_systems", "BIM_PT_ports"])
  teardown: C.restore_panels(["BIM_PT_systems", "BIM_PT_ports", "BIM_PT_flow_controls"])
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [96 · Mechanical scope, air demand and equipment](../../v1-5-part-12/096.md) · [98 · Rebuilding a complete supply floor](../../v1-5-part-12/098.md) · [99 · Airflow, velocity and duct sizing](../../v1-5-part-12/099.md).

# 75. HVAC: equipment, ductwork, systems, ports and sizing

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Haustechnik Süd's first model, `MEC-01-mechanical.ifc`, put the ventilation in the right places: the air handling unit on the roof, risers in the west core, mains and branches in each office floor's ceiling void, diffusers, the shops' ducts, the car park's fans, an MVHR unit in each apartment. But it's geometry without connections. No element is in a system, no duct is joined to the next, and nothing says how much air goes where. A coordinator can clash it; nobody can size it, trace it or hand it over. In this chapter you'll develop it into `MEC-02-systems.ifc`: every element in its system, Level 1's office supply rebuilt as a connected network of segments, fittings and terminals joined port to port, and design airflows on the diffusers, then sum the airflow through the network and check every duct's velocity, the first calculation an HVAC engineer makes.

## Concepts

### What makes a model a ventilation system

Four things turn ducts into a system, and each is a different part of IFC:

| | IFC | What it gives |
| --- | --- | --- |
| **Elements by role** | Segments (`IfcDuctSegment`), fittings (`IfcDuctFitting`: bends, junctions, transitions), terminals (`IfcAirTerminal`), equipment (`IfcUnitaryEquipment`, `IfcFan`), controls (`IfcDamper`) | What each piece is, so it can be scheduled and priced |
| **Systems** | `IfcDistributionSystem`, with a predefined type such as `VENTILATION` or `EXHAUST` | Which air each element carries: a schedule per system, a colour per system, a handover record per system |
| **Ports and connections** | `IfcDistributionPort` on each element, `IfcRelConnectsPorts` between two ports | What's joined to what: the network a calculation follows |
| **Flow direction** | Each port's `FlowDirection`: `SOURCE` where the air leaves an element, `SINK` where it enters | Which way it flows: upstream and downstream |

[Chapter 38](../../part-6-model-to-site/38-services-and-systems/index.md) introduced each on a single run of duct, drawn with the **Duct Tool**, which adds the ports and connects them as it draws. A model that arrives from another tool, or is built by script, needs them added. Without ports, a model is a picture of the ducts; with them, it's a network.

### Junctions, not overlaps

In `MEC-01` each office floor's supply main is one 31.6 m segment, and every branch starts on the main's centre line, inside it. That's how a quick model looks, and it's wrong in three ways: the main's size is the same from the riser to the last branch, though it carries less air after each; the overlap is volume counted twice; and there's nothing at the joint to connect the branch's port to. A real main is a series of segments, one between each pair of branches, with a **junction** fitting at each branch, and every joint is a pair of ports. That's how it's built, and the only way a calculation can follow it.

### Sizing data

The engineer designs a ventilation system from the air each room needs, and the model carries the result:

| Where | Property | Example |
| --- | --- | --- |
| Each air terminal | `Pset_AirTerminalOccurrence.AirFlowRate`, m³/s | 250/3600 = 0.06944 m³/s (250 m³/h) per office diffuser |
| Each duct type | Its size. An engineer's software writes `Pset_DuctSegmentTypeCommon.NominalDiameterOrWidth` and `NominalHeight`; Haustechnik Süd's types carry it only in their names | `SD-RECT-500x300`: 0.5, 0.3 |
| The air handling unit | Its design airflow. Here it's only in the type's name, `AHU-01 12000 m³/h`: Haustechnik Süd's model has no property for it | 12,000 m³/h |

From the terminals' airflows and the connections, every duct's airflow is the sum of everything downstream of it, and its velocity is that airflow divided by its section. Velocity is what matters on site: above about 5 to 6 m/s in an office's ceiling void, the duct is heard in the room.

The airflows in this chapter are teaching figures: 250 m³/h per diffuser, fourteen diffusers per office floor. The real figures come from the engineer's calculation of each room's fresh air and cooling needs.

## Put every element in a system

Start with what every model can have without being redrawn. Open `MEC-01-mechanical.ifc`.

1. In *Services › Systems*, add five systems with **+**, and set each one's name and type with the pencil:

| System | Predefined type | Its elements |
| --- | --- | --- |
| Office supply air | `VENTILATION` | Supply riser, supply mains and branches, diffusers on levels 1 to 3 |
| Office extract air | `EXHAUST` | Extract riser and extract mains |
| Shop supply air | `VENTILATION` | The three shop supply ducts |
| Car park extract | `EXHAUST` | The car park's fans and extract duct |
| Apartment ventilation | `VENTILATION` | The ten MVHR units on levels 4 and 5 |

2. For each, select its elements (*Search* by name does it: `IfcDuctSegment, Name=/.*extract main.*/` for the office extract mains), and click the system's **Assign System** icon in the list. The arrow icon beside it selects a system's elements, to check.
3. The air handling unit, `AHU-01`, belongs to both office systems: it supplies one and extracts the other. Assign it to both.

Everything now has a system, so a schedule of ductwork can be split by system, and a clash rule or a drawing filter can pick one system's elements.

![Screenshot 75-02 · The Systems panel with MEC-02's five systems, Office supply air active, and the Ports panel for a Level 1 diffuser: its one port, connected](../images/75-02-systems-and-ports.png){ width="700" }

## Rebuild Level 1's supply as a network

The office supply on Level 1 is rebuilt from the riser to the diffusers, as Haustechnik Süd would at the next stage. In Bonsai, with the **Duct Tool** ([Chapter 38](../../part-6-model-to-site/38-services-and-systems/index.md#draw-the-run)).

**Before you delete anything.** `MEC-01-mechanical.ifc` has no fitting types and no ports at all: Haustechnik Süd's first model is geometry. So:

- *File › Save As* a working copy, `MEC-01-network.ifc`, and do this section in that. Keep `MEC-01` as it is: deleting the main is undone with ++ctrl+z++ only until you save, and the untouched file is the way back after that.
- Bring in the two fitting types from the supplied result, `MEC-02-systems.ifc`: in *Project Setup › Project Library*, choose **Select Library File**, pick `MEC-02-systems.ifc`, open *IfcDuctFittingType*, and **Append** `DF-JUNCTION-500` and `DF-BEND-500` ([Chapter 13](../../part-2-project-setup/13-libraries.md)). They're the shapes only: a fitting's ports belong to each fitting you place, not to its type, and you add them as you connect.

Each fitting, once it's connected, has this many ports. Check yours against it after you save and reopen:

| Fitting | How many | Inlets (`SINK`) | Outlets (`SOURCE`) | Connected to |
| --- | --- | --- | --- | --- |
| The takeoff (`DF-JUNCTION-500`) | 1 | 1 | 1 | Its inlet to the port you add on the riser; its outlet to the connector |
| The bend (`DF-BEND-500`) | 1 | 1 | 1 | The connector in, the main out, facing east |
| Through junctions, at x 18 to 38 (`DF-JUNCTION-500`) | 6 | 1 each | 3 each | The main in; the next stretch of main and the two branches out |
| The last junction, at x 42 | 1 | 1 | 2 | The main in; the two branches out, and nothing onward |

1. Delete Level 1's supply main, its fourteen branches and fourteen diffusers.
2. **The takeoff.** At Level 1, on the south side of the supply riser, add a `DF-JUNCTION-500`: the riser's air leaves through it. Add a port on the riser at the fitting (*Ports* panel, **+**), and connect the two: select both elements and click **Connect MEP Elements**, which joins them by their nearest ports.
3. **The connector and bend.** From the takeoff, draw a 500 × 300 mm duct south along x 14.4 to the main's line, y 8.0, and add a bend there (++shift+y++), turning east.
4. **The main.** Draw it east from the bend, then split it at each branch, at x 18, 22, 26, 30, 34, 38 and 42, with a junction at each: seven segments and seven junctions. The last junction, at x 42, has no outlet east; the main ends there.
5. **The branches and diffusers.** From each junction, a 300 × 200 mm branch south to y 2.5 and north to y 13.5, with an `AT-DIFF-600` diffuser at each end.
6. Check the ports: with **Show Ports** on, every port should sit on its partner, and in the *Ports* panel every one should be connected, with the air flowing away from the riser: `SOURCE` on the upstream side of each joint, `SINK` on the downstream side. Set a port's direction with its arrow icon (**Cycle Flow Direction**); **Establish Path Direction** then carries it along the connected run.
7. **Break one, on purpose.** Reverse the inlet of junction 1 (make it `SOURCE`), save, and run the airflow check further down on your file: every diffuser's path now stops at that junction, so the first stretch of main, the connector and the riser carry nothing, while the main beyond the junction still shows its 3,000 m³/h. A walk that stops early looks like a quiet duct, not an error. Set the port back, save, and run the check again: 3,500 m³/h at the riser.

!!! note "What's verified here, and how"
    The supplied `MEC-02-systems.ifc` is built by script, and the checks that follow were run on it. The steps by hand use Bonsai's own tools and give the same network, but this edition hasn't been retested step by step from `MEC-01` on the pinned release: compare yours with `MEC-02` with the table above, and with IfcDiff ([Chapter 72](../../part-10-coordination-in-practice/72-comparing-issues-with-ifcdiff.md)). If a junction won't connect, check that it has its ports (the *Ports* panel lists them); a fitting with none can be placed, but nothing joins to it. The figure further down shows the finished result.

To rebuild `MEC-02` from `MEC-01` yourself, as the book does, run the build from a copy of the example files' repository, at its top level:

```bash
python scripts/build_project.py harbour-mec --until 2 --compare
```

It writes `MEC-01-mechanical.ifc` and `MEC-02-systems.ifc` into `build/harbour-mec/` and reports each as `matches` the supplied file. The step that makes the network is a module that the build runs, not a script on its own.

That's the takeoff, the connector and the bend, 7 main segments, 7 junctions, 14 branches and 14 diffusers: 45 new elements (22 duct segments, 9 fittings, 14 air terminals). Between them they have 89 ports, every one connected; with the port you added on the riser, 90. Drawing it by hand teaches what the network is; on a real project, the engineer's software or a script draws it. The build step, [`project/harbour-mec/build/s02_systems.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-mec/build/s02_systems.py), builds the same network, and makes `MEC-02-systems.ifc` from `MEC-01` with everything in this chapter. Its two small helpers are the whole idea of a network:

```python
def port(model, element, point, direction):
    """A port on element at the world point, with its flow direction."""
    p = ifcopenshell.api.system.add_port(model, element=element)
    p.FlowDirection = direction
    p.PredefinedType = "DUCT"
    p.SystemType = "VENTILATION"
    matrix = np.eye(4)
    matrix[:3, 3] = point
    ifcopenshell.api.geometry.edit_object_placement(model, product=p, matrix=matrix, is_si=True)
    return p


def join(model, a, b):
    """Connect port a (where the air leaves) to port b (where it arrives)."""
    ifcopenshell.api.system.connect_port(model, port1=a, port2=b, direction="SOURCE")
```

A port is placed at the exact point where two elements meet. `join` connects the outlet of one element to the inlet of the next, and sets the flow direction on both, `SOURCE` on the first and `SINK` on the second. The rest of the script is the geometry: where each segment starts and ends.

!!! warning "A connection doesn't set the direction unless you ask"
    `connect_port` with its default direction, `NOTDEFINED`, connects the two ports and sets *both* to `NOTDEFINED`, overwriting the directions you gave them. Pass `direction="SOURCE"` for a connection from the first port to the second, as `join` does. In Bonsai, set each port's direction in the *Ports* panel after connecting.

Drawn over the architecture with [`plan_figure.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/tools/scripts/plan_figure.py), the rebuilt network shows something its own checks can't:

![Diagram 75-01 · Level 1's office supply over the architecture: a main from the west core with seven branches, the first at x 18; the west office's western part, x 0 to 17, has no air terminal](../images/75-01-ventilation-level-1.svg)

The branches start at x 18, but the west office, 01.03, runs from the west façade at x 0.2 to x 24, round the lobby and the core. West of x 17 lie 176 m² of its 216 m², with no diffuser. The network is right in itself, ports joined and airflows summed; it just serves the wrong area. That's what [Chapter 91](../../part-13-programming-bonsai/91-ifc-data-outside-blender.md) measures, as 2.3 m³/(h·m²) in the west offices against 5.9 in the east, and the plan is why: raise it with Haustechnik Süd with this drawing attached.

## Add the design airflows

Each diffuser gets its design airflow:

1. Select all fourteen of Level 1's diffusers.
2. In *Object Information › Property Sets*, add `Pset_AirTerminalOccurrence` to the active one, set **AirFlowRate** to `250/3600` (m³/s: 250 m³/h). Blender works the expression out when you press ++enter++ and saves 0.06944…; typed as `0.0694`, the fourteen diffusers would add up to 3,498 m³/h, not 3,500, and copy it to the selected ([Chapter 25](../../part-4-data/25-property-sets/index.md)).
3. Do the same on levels 2 and 3: their diffusers get the same figure, though their ducts aren't connected yet.

The airflow is on the occurrence, not the type: the same diffuser type serves rooms that need different amounts of air.

## Sum the airflow and check the velocities

With every diffuser's airflow and every connection in the model, the airflow in each duct is the sum of the diffusers downstream of it. This walks upstream from each diffuser, through each element's inlet port to the element connected to it, adding the diffuser's airflow to everything it passes:

```python
import re
from collections import defaultdict
import ifcopenshell
import ifcopenshell.util.element as U
import ifcopenshell.util.system as S

model = ifcopenshell.open("harbour-mec/MEC-02-systems.ifc")

# The project's velocity limits, in m/s, by where the duct runs: one table, used by the check and
# by the sizing below. They're this project's assumptions, not a standard.
LIMITS = {"riser": 6.0, "ceiling": 5.0}

def limit(element):
    return LIMITS["riser"] if "riser" in element.Name.lower() else LIMITS["ceiling"]

def upstream(element):
    """The element the air comes from: the one connected to this element's inlet (SINK) port."""
    inlets = [S.get_connected_port(p) for p in S.get_ports(element) if p.FlowDirection == "SINK"]
    inlets = [p for p in inlets if p]
    if len(inlets) > 1:
        raise ValueError(f"{element.Name} has {len(inlets)} connected inlets: which way does the air come?")
    return S.get_port_element(inlets[0]) if inlets else None

flow, unknown = defaultdict(float), []
for terminal in model.by_type("IfcAirTerminal"):
    q = U.get_pset(terminal, "Pset_AirTerminalOccurrence", "AirFlowRate")
    if q is None:
        unknown.append(terminal.Name)        # no airflow is unknown, not zero: report it
        continue
    element, seen = terminal, set()
    while element is not None:
        if element.id() in seen:
            raise ValueError(f"The path from {terminal.Name} loops back to {element.Name}")
        seen.add(element.id())
        flow[element] += q
        element = upstream(element)

def section(element):
    """The duct's section in m²: from its type's Pset_DuctSegmentTypeCommon if it has one, or else from
    a type name that follows the convention exactly (SD-RECT-500x300, in mm). Anything else stops."""
    kind = U.get_type(element)
    common = U.get_pset(kind, "Pset_DuctSegmentTypeCommon") or {}
    w, h = common.get("NominalDiameterOrWidth"), common.get("NominalHeight")
    if w and h:
        return w * h
    match = re.fullmatch(r"SD-RECT-(\d+)x(\d+)", kind.Name)
    if not match:
        raise ValueError(f"{element.Name}: no size in {kind.Name}'s properties or name")
    return int(match[1]) / 1000 * int(match[2]) / 1000

print(f"{'Segment':<30}{'Flow (m³/h)':>12}{'Size':>10}{'v (m/s)':>9}")
for element in sorted((e for e in flow if e.is_a("IfcDuctSegment")), key=lambda e: -flow[e]):
    v = flow[element] / section(element)
    note = f"  over {limit(element):g}" if v > limit(element) else ""
    print(f"{element.Name:<30}{flow[element] * 3600:>12.0f}{U.get_type(element).Name[8:]:>10}{v:>9.1f}{note}")

print(f"{len(unknown)} air terminals with no airflow:", unknown)
expected = [e for e in model.by_type("IfcFlowSegment") + model.by_type("IfcFlowFitting") if e.is_a("IfcDuctSegment") or e.is_a("IfcDuctFitting")]
portless = sorted(e.Name for e in expected if not S.get_ports(e))
print(f"{len(portless)} ducts and fittings with no ports at all")
open_ends = [p for e in model.by_type("IfcDistributionFlowElement") for p in S.get_ports(e)
             if not S.get_connected_port(p)]
print(f"{len(open_ends)} unconnected ports:", sorted({S.get_port_element(p).Name for p in open_ends}))

# Suggest a size for each main: the narrowest standard width, at the same 300 mm depth, within its limit
for element in sorted((e for e in flow if e.Name.startswith("Level 1 supply main")), key=lambda e: e.Name):
    width = next((w for w in range(200, 1300, 100) if flow[element] / (w / 1000 * 0.3) <= limit(element)), None)
    print(f"{element.Name}: {f'{width}x300' if width else 'wider than 1200 mm: for the engineer'}")
```

From the repository's `project` folder:

```text
Segment                        Flow (m³/h)      Size  v (m/s)
Level 1 supply main 1                 3500   500x300      6.5  over 5
Level 1 supply connector              3500   500x300      6.5  over 5
Supply riser                          3500   800x500      2.4
Level 1 supply main 2                 3000   500x300      5.6  over 5
Level 1 supply main 3                 2500   500x300      4.6
…
Level 1 supply main 7                  500   500x300      0.9
Level 1 supply branch south 1          250   300x200      1.2
…
0 air terminals with no airflow: []
38 ducts and fittings with no ports at all
0 unconnected ports: []
Level 1 supply main 1: 700x300
Level 1 supply main 2: 600x300
Level 1 supply main 3: 500x300
Level 1 supply main 4: 400x300
Level 1 supply main 5: 300x300
Level 1 supply main 6: 200x300
Level 1 supply main 7: 200x300
```

Three findings, each one a question for the engineer:

- **The first two stretches are fast.** 3,500 m³/h through 500 × 300 mm is 6.5 m/s, and the next stretch's 3,000 m³/h is 5.6 m/s: both over the 5 m/s this project allows above an office ceiling (the riser, in its shaft, is allowed 6). 700 × 300 mm and 600 × 300 mm bring them to 4.6 m/s.
- **The main is oversized at its far end.** The last stretch carries 500 m³/h at 0.9 m/s. A main that steps down after each branch, as the suggested sizes do, uses less steel and takes less width in the ceiling, which is why a real main does. All the sizes here keep the 300 mm depth; saving depth would mean a wider, flatter duct, with its own fittings and insulation to check in section. The velocity is one check; the engineer's pressure-loss and noise calculations decide the size.
- **The riser carries only Level 1's air.** Levels 2 and 3 aren't connected yet, so their 7,000 m³/h doesn't reach it. Connected, the riser would carry 10,500 m³/h at 7.3 m/s: the same check, at the next stage, finds it too small.

The last three counts are checks in their own right, and they answer different questions. A terminal with no airflow is unknown, not zero, so it's listed rather than skipped. A duct with no ports at all can't be an open end, so the unconnected-ports count never sees it: here the 38 are Levels 2 and 3 and the other systems, still drawn as geometry only, and "0 unconnected ports" says nothing about them. Count what should be in the network, check that it's connected, reconcile the airflow at the riser, and check the rooms are served, each separately; a pass in one doesn't stand for the others. The walk also stops with a message where an element has two inlets or the path loops back on itself, instead of following the first match or adding airflow forever.

A port with no partner is an open end, either a duct that stops short or a connection that was never made. On a finished system, the only unconnected ports are the ones that should be: none on a duct network, except where it ends at a terminal outside the model.

!!! tip "Why the script needs the directions"
    `upstream` finds the element connected to each element's `SINK` port. With every direction `NOTDEFINED`, there's no upstream: the walk stops at the diffuser, and every duct shows no airflow. That's how the warning above was found.

## Exchange with the engineer's software

HVAC engineers calculate in their own software, and the exchange is the same as for any discipline ([Chapter 70](../../part-10-coordination-in-practice/70-round-trips-with-other-tools.md)), with three things to agree specifically:

| Item | What to agree |
| --- | --- |
| Systems | One `IfcDistributionSystem` per system, with the project's names, so schedules and colours match across firms |
| Ports | Whether the receiving software reads ports and connections, or only geometry. Test with a small network like Level 1's: if the connections arrive, a sizing run can start from the model |
| Sizing data | Which property sets carry airflows and sizes. The `Pset_` sets are understood everywhere; a firm's own sets only by agreement |

What comes back is usually a new issue of the model, with sizes changed and fittings added. Compare two issues with IfcDiff, *attributes type container*, to see which ducts changed size ([Chapter 72](../../part-10-coordination-in-practice/72-comparing-issues-with-ifcdiff.md)). In this book's files, the pair to try it on is `MEC-05-coordinated` and `MEC-06-riser-shaft` ([Chapter 75.1](1-construction-issue.md)): of the 225 duct segments in both, six change type, three from 500 × 300 to 600 × 300 and three to 700 × 300, and the fittings go from 36 to 42; added and removed ducts are listed apart. `MEC-02` to `MEC-03` is a different comparison: `MEC-03` adds handover data, manufacturers and asset tags ([Chapter 80](../../part-12-construction-and-operation/80-handover-brick-digital-twins.md)), and changes no size, so a size comparison between them is empty.

## Check your model

| Check | Expected in `MEC-02-systems.ifc` |
| --- | --- |
| Systems | 5, each element in one, the AHU in two |
| Level 1 supply | 1 takeoff, 1 connector, 1 bend, 7 main segments, 7 junctions, 14 branches, 14 diffusers |
| Ports | 90, all connected, every connection `SOURCE` to `SINK` |
| Airflow script | 3,500 m³/h in the first main segment and the connector; 0 unconnected ports |
| Diffusers | `Pset_AirTerminalOccurrence.AirFlowRate` 0.06944 (250/3600) on the 42 office diffusers |
| The shop duct through transfer beam B | Still there: the engineer's to reroute, from the BCF topic |
| Validation | No issues |

## Common problems

**Every duct shows no airflow in the script.**
: The ports' flow directions are `NOTDEFINED`, so there's no upstream. Set them with **Cycle Flow Direction** and **Establish Path Direction** in the *Ports* panel, or connect with a direction in a script.

**The script stops at a junction.**
: The junction's inlet port isn't connected, or is connected to the wrong element. Select the junction, and look at its ports in the *Ports* panel.

**Two ports are connected, but far apart.**
: A connection is a relationship, not a position: Bonsai doesn't check that the ports touch. With **Show Ports** on, look for ports that don't sit on their partner ([Chapter 38](../../part-6-model-to-site/38-services-and-systems/index.md#replace-the-mitre-with-a-bend)).

**An element appears in two systems' schedules.**
: It's assigned to both. That's right for an air handling unit, which serves supply and extract, and wrong for a duct. Unassign it from one.

**The velocity check fails on a duct whose type has no size in its name.**
: The script reads the size from the type name, as Haustechnik Süd names its types. For another firm's names, read `Pset_DuctSegmentTypeCommon.NominalDiameterOrWidth` and `NominalHeight` instead.

## Checkpoint

`project/harbour-mec/MEC-02-systems.ifc`: the mechanical model with its five systems, Level 1's office supply as a connected network, and design airflows on the office diffusers.

## Next

[Chapter 75.1](1-construction-issue.md) takes the mechanical model to its construction issue: every floor, the apartments, the heating and cooling, and Building B, and checks it the same way. [Chapter 76](../76-plumbing-drainage-sprinklers/index.md) does the same for water: supply pipework, drainage that falls, and the sprinklers under the car park's slab.

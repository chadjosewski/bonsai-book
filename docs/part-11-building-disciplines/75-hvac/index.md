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

In `MEC-01-mechanical.ifc` the office ducts, extract mains, supply riser, diffusers and roof plant are geometry only. First assign the systems. Then practise the connections on two terminals before rebuilding Level 1 and testing your own saved floor against `MEC-02-systems.ifc`.

## Concepts

### What makes a model a ventilation system

Four things turn ducts into a system, and each is a different part of IFC:

| | IFC | What it gives |
| --- | --- | --- |
| **Elements by role** | Segments (`IfcDuctSegment`), fittings (`IfcDuctFitting`: bends, junctions, transitions), terminals (`IfcAirTerminal`), equipment (`IfcUnitaryEquipment`, `IfcFan`), controls (`IfcDamper`) | What each piece is, so it can be scheduled and priced |
| **Systems** | `IfcDistributionSystem`, with a predefined type such as `VENTILATION` or `EXHAUST` | Which air each element carries: a schedule per system, a colour per system, a handover record per system |
| **Ports and connections** | `IfcDistributionPort` on each element, `IfcRelConnectsPorts` between two ports | What's joined to what: the network a calculation follows |
| **Flow direction** | Each port's `FlowDirection`: `SOURCE` where the air leaves an element, `SINK` where it enters | Which way it flows: upstream and downstream |

[Chapter 38](../../part-6-model-to-site/38-services-and-systems/index.md) introduced each on a single run drawn with the **Duct Tool**. The tool can add and connect ports as it draws. For an imported or scripted model, inspect the ports on the placed elements. Check both ends of each pair before adding anything.

### Junctions, not overlaps

In `MEC-01` each office floor's supply main is one 31.6 m segment, and every branch starts on the main's centre line, inside it. That's how a quick model looks, and it's wrong in three ways: the main's size is the same from the riser to the last branch, though it carries less air after each; the overlap is volume counted twice; and there's nothing at the joint to connect the branch's port to. A real main is a series of segments, one between each pair of branches, with a **junction** fitting at each branch, and every joint is a pair of ports. That's how it's built, and the only way a calculation can follow it.

### Sizing data

The engineer designs a ventilation system from the air each room needs, and the model carries the result:

| Where | Property | Example |
| --- | --- | --- |
| Each air terminal | `Pset_AirTerminalOccurrence.AirFlowRate`, m³/s | Enter `250/3600` (about 0.06944 m³/s) for 250 m³/h per office diffuser |
| Each duct type | Its size. An engineer's software writes `Pset_DuctSegmentTypeCommon.NominalDiameterOrWidth` and `NominalHeight`; Haustechnik Süd's types carry it only in their names | `SD-RECT-500x300`: 0.5, 0.3 |
| The air handling unit | Its design airflow. Here it's only in the type's name, `AHU-01 12000 m³/h`: Haustechnik Süd's model has no property for it | 12,000 m³/h |

From the terminals' airflows and the connections, every duct's airflow is the sum of everything downstream of it, and its velocity is that airflow divided by its section. Velocity is what matters on site: above about 5 to 6 m/s in an office's ceiling void, the duct is heard in the room.

The airflows in this chapter are teaching figures: 250 m³/h per diffuser, fourteen diffusers per office floor. The real figures come from the engineer's calculation of each room's fresh air and cooling needs.

## Put every element in a system

Save your current work. Before assigning anything, find `project/harbour-mec/MEC-01-mechanical.ifc` in the example package. Record its full path and SHA-256. From the package root in PowerShell run

```powershell
Get-FileHash .\project\harbour-mec\MEC-01-mechanical.ifc -Algorithm SHA256 | Format-List Path, Hash
```

Open that IFC and immediately use **File › Save IFC Project As** to make `MEC-01-network.ifc` in your exercise copy of the same folder. Reopen the new IFC. Read the active path and run the command again on the original. Its hash must be unchanged. Make the assignments below only in the working copy.

1. Open *Services › Systems*. Click **Load Systems** beside the count if the class list is hidden. Choose **`IfcDistributionSystem`** even if the list opens on `IfcBuildingSystem`. Click the **+** beside the project count to create a top-level system. The other **+** adds a subsystem. Use the pencil to set **Name** and **PredefinedType**, then confirm. Repeat for all five rows.

| System | Predefined type | Its elements |
| --- | --- | --- |
| Office supply air | `VENTILATION` | Supply riser, supply mains and branches, diffusers on levels 1 to 3 |
| Office extract air | `EXHAUST` | Extract riser and extract mains |
| Shop supply air | `VENTILATION` | The three shop supply ducts |
| Car park extract | `EXHAUST` | The car park's fans and extract duct |
| Apartment ventilation | `VENTILATION` | All twelve MVHR units, six on Level 4 and six on Level 5 |

2. For each row, clear the selection and select its elements. For the office extract mains, for example, use `IfcDuctSegment, Name=/.*extract main.*/` in *Search*. Add the extract riser to that selection. Click the filled diamond (**Assign System**) beside **Office extract air**.
3. The air handling unit, `AHU-01`, belongs to both office systems: it supplies one and extracts the other. Assign it to both.

Save the IFC and reopen `MEC-01-network.ifc`. Load the list again. Deselect everything before using **Select System Products And Set Active System** on each row. With the equipment visible, expect **89, 5, 3, 3 and 12** members in table order. The total counts AHU-01 twice. Check its two memberships. There should still be zero ports. Set this file aside for the two-terminal exercise. The screenshot shows the later comparison model, after the connections have been made.

![Screenshot 75-02 · The Systems panel with MEC-02's five systems, Office supply air active, and the Ports panel for a Level 1 diffuser: its one port, connected](../images/75-02-systems-and-ports.png){ width="700" }

## Rebuild Level 1's supply as a network

The supply main and branches in MEC-01 overlap. To make joints, you need room for the fittings and a port on each side of every connection. The two types `DF-JUNCTION-500` and `DF-BEND-500` in MEC-02 have **no mapped body and no type ports**. Their placed occurrences carry the geometry. Appending only the type cannot give you a working fitting.

### Clear just the old supply

1. Check the active path again. In `MEC-01-network.ifc` select **Level 1 supply main**, the fourteen **Level 1 supply branch** segments and the fourteen **Level 1 diffuser** occurrences. Count **29**. Leave the supply riser, extract main, AHU and the other floors unselected.
2. Use **IFC Delete** in Object Mode. Confirm the remaining file has 39 duct segments and 28 terminals. If either count differs, close the trial and restart from the backup.
3. Save the cleared state with **File › Save IFC Project As** under `MEC-01-cleared.ifc` beside the working file. Close it. The original and your assigned backup must remain untouched.

### Prepare the 45 replacement bodies

In the online edition of this chapter, download [`prepare_floor.py`](../../downloads/air-network/prepare_floor.py) from `downloads/air-network/` to the root of your trusted example package. Use the package that contains `project/harbour-mec/build/s02_systems.py` and `project/harbour/build/`. From that root run

```powershell
python prepare_floor.py unpaired.ifc --cleared project/harbour-mec/MEC-01-cleared.ifc
```

The helper uses the same geometry as the checkpoint and leaves you **nine fittings and zero ports**. It preserves your retained elements and assigns the replacements to **Office supply air**. It refuses to overwrite an existing output. If repeating the exercise, give the output a fresh name.

Open `unpaired.ifc`. Confirm five systems and the Level 1 bodies. Use **File › Save IFC Project As** to save this stage back to your disposable `project/harbour-mec/MEC-01-network.ifc`. Verify the path before replacing that working file. Reopen it. Check that the original and separate backup still match the hashes you recorded.

### Check the owners before connecting

On the takeoff select the **fitting occurrence**. *Services › Ports* must show **0 Ports Found** on the prepared geometry. **Show Ports** cannot reveal a port that does not exist. Inspect each owner before clicking **+**. If you made a segment with the Duct Tool, reuse its correctly placed ports. Extra ports would change the following counts.

| Fitting | How many | Inlets (`SINK`) | Outlets (`SOURCE`) | Connected to |
| --- | --- | --- | --- | --- |
| The takeoff (`DF-JUNCTION-500`) | 1 | 1 | 1 | Its inlet to the port you add on the riser; its outlet to the connector |
| The bend (`DF-BEND-500`) | 1 | 1 | 1 | The connector in, the main out, facing east |
| Through junctions, at x 18 to 38 (`DF-JUNCTION-500`) | 6 | 1 each | 3 each | The main in; the next stretch of main and the two branches out |
| The last junction, at x 42 | 1 | 1 | 2 | The main in; the two branches out, and nothing onward |

### Make each connection

Use project metres with an unshifted origin. The centreline Z is **7.35 m** on every row, 0.55 m below Level 2 at 7.90 m. Check the 500 × 300 mm connector and mains, 300 × 200 mm branches and 600 mm square fitting bodies. Air leaves the riser towards the south, turns east at the bend and splits north and south at each station.

1. Set the 3D cursor to **(14.40, 15.15, 7.35)**. Select **Supply riser** and use *Services › Ports › Add Port*. Select **Level 1 supply takeoff** and add its **own** inlet at the unchanged cursor. Verify each owner and location. Set each port to `DUCT` and `VENTILATION` as in the two-terminal exercise.
2. Cycle the riser outlet to `SOURCE` and takeoff inlet to `SINK`. Select just those port objects, inlet first, outlet last. Use **Connect Ports** in *Services › Port*. Confirm the two owner names and both directions. Avoid **Connect MEP Elements** here. It may choose a different nearby port and move the elements.
3. For each remaining row, create or check **both** ports at the stated point before pairing them. Set the first owner’s port to `SOURCE` and the second to `SINK`. Inspect both rows after connecting. A port inherits its owner’s rotation when you add it. Use the face and partner to check its position and **FlowDirection** for the air path.

| Outlet owner | Inlet owner | X, Y in metres |
| --- | --- | --- |
| Takeoff, south | Connector, north | 14.40, 14.55 |
| Connector, south | Bend, north | 14.40, 8.30 |
| Bend, east | Main 1, west | 14.70, 8.00 |
| Main i, east | Junction i, west | x − 0.30, 8.00 |
| Junction i, east, for i = 1–6 only | Main i + 1, west | x + 0.30, 8.00 |
| Junction i, south | South branch i | x, 7.70 |
| South branch i | South diffuser i | x, 2.50 |
| Junction i, north | North branch i | x, 8.30 |
| North branch i | North diffuser i | x, 13.50 |

Use X positions **18, 22, 26, 30, 34, 38, 42** for stations 1–7. At junction 1, read the west inlet at X 17.70 against main 1, the east outlet at 18.30 against main 2 and both branch outlets against their branch inlets. That makes **one SINK and three SOURCE** ports. Check this pattern through station 6. At X 42 omit the east pair. Junction 7 has **one SINK and two SOURCE** ports. Stop if an east outlet remains.

Set these directions explicitly. **Establish Path Direction** cannot decide the outlets on a three- or four-port fitting. Use **Show Ports** on the owners and check every paired location. Hide the ports and clear the selection. Select the products of **Office supply air**. Check for the 45 replacements and the riser among its 105 members (89 − 29 + 45). Save and reopen. Count 45 pairs and 90 ports, including the riser port. Assign demand below before testing any fault.

### How the comparison model was built

To rebuild `MEC-02` from `MEC-01` yourself, as the book does, run the build from a copy of the example files' repository, at its top level:

```bash
python scripts/build_project.py harbour-mec --until 2 --compare
```

It writes `MEC-01-mechanical.ifc` and `MEC-02-systems.ifc` into `build/harbour-mec/` and reports each as `matches` the supplied file. The step that makes the network is a module that the build runs, not a script on its own.

The script places 22 duct segments, nine fittings and fourteen air terminals. The [build step](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-mec/build/s02_systems.py) uses these helpers for the same pairs you just made.

**Implementation excerpt.** Read the complete `project/harbour-mec/build/s02_systems.py` alongside this pair of helpers.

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

Drawn over the architecture with [`plan_figure.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/scripts/plan_figure.py), the rebuilt network shows something its own checks can't:

![Diagram 75-01 · Level 1's office supply over the architecture: a main from the west core with seven branches, the first at x 18; the west office's western part, x 0 to 17, has no air terminal](../images/75-01-ventilation-level-1.svg)

The branches start at x 18, but the west office, 01.03, runs from the west façade at x 0.2 to x 24, round the lobby and the core. West of x 17 lie 176 m² of its 216 m², with no diffuser. The network is right in itself, ports joined and airflows summed; it just serves the wrong area. That's what [Chapter 91](../../part-13-programming-bonsai/91-ifc-data-outside-blender.md) measures, as 2.3 m³/(h·m²) in the west offices against 5.9 in the east, and the plan is why: raise it with Haustechnik Süd with this drawing attached.

## Add the design airflows

Each diffuser gets its design airflow:

1. Clear the selection. Select just the fourteen Level 1 diffusers, with one of them active.
2. In *Object Information › Property Sets*, add `Pset_AirTerminalOccurrence` to the active diffuser. Enable **AirFlowRate**, enter `250/3600` in m³/s and confirm. Entering just `0.0694` gives only 3,497.76 m³/h across fourteen terminals.
3. Keep the same selection. Reopen the occurrence set with its pencil. While editing, click **Copy Property To Selection** beside **AirFlowRate**, then confirm with the tick. Check a second diffuser independently. See [the property set controls](../../part-4-data/25-property-sets/index.md).
4. Repeat for the fourteen diffusers on Level 2 and then the fourteen on Level 3. Their ducts are still unconnected.

Keep the demand on each occurrence. Save and reopen `MEC-01-network.ifc`. Check 42 demand values, fourteen on the connected floor. Keep this file active for the baseline, fault and recovery.

## Sum the airflow and check the velocities

Use external Python 3.13 with IfcOpenShell 0.9.0.post1 at the root of the extracted examples. Copy [sizes.py](../../downloads/edition/sizes.py) from `docs/downloads/edition/` into that root. This read-only calculation follows inlet connections upstream, accumulates the demand on each segment and checks the rectangular ducts. The packaged `airflow.py` also handles round sections and conflicting type data.

```bash
python sizes.py project/harbour-mec/MEC-02-systems.ifc
```

Then substitute your restored `MEC-01-network.ifc`. Keep both input hashes and compare the connected branch counts. If an input is missing, restore the matching file and rerun. Read this excerpt beside the complete loop in `sizes.py`.

```python
path = Path(sys.argv[1]).resolve(strict=True)
print(path, hashlib.sha256(path.read_bytes()).hexdigest())
```

Expected extract for the restored floor. The first line of your own output gives the path and SHA-256.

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

What comes back is usually a new issue of the model, with sizes changed and fittings added. Compare two issues with IfcDiff, *attributes type container*, to see which ducts changed size ([Chapter 72](../../part-10-coordination-in-practice/72-comparing-issues-with-ifcdiff.md)). For a control, compare `MEC-02` with `MEC-03`. `MEC-03` adds handover data, manufacturers and asset tags ([Chapter 80](../../part-12-construction-and-operation/80-handover-brick-digital-twins.md)), and changes no size, so a size comparison between them is empty. Save the filter for [the second comparison](1-construction-issue.md#the-shaft-and-the-issue-after-it).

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
: Inspect both sides of each connection. Use **Cycle Flow Direction** to set the pair. Check each outlet manually at a junction.

**The script stops at a junction.**
: Select the junction. Check the west port is a `SINK`, its partner is the preceding main’s `SOURCE` and every branch leaves a separate `SOURCE`. A connected pair can still point the wrong way.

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

---
shots:
- id: 76-01
  file: ../images/76-01-sprinklers-b1.svg
  kind: diagram
  status: manual
  note: project/tools/scripts/plan_figure.py, PLU-03-systems.ifc over ARC-28, B1
- id: 76-02
  file: ../images/76-02-systems.png
  kind: ui
  status: recipe
  project: harbour-plu
  checkpoint: PLU-03-systems
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 3
  setup: |
    C.restore_panels()
    import ifcopenshell.util.system
    props = bpy.context.scene.BIMSystemProperties
    props.system_class = "IfcDistributionSystem"
    bpy.ops.bim.load_systems()
    props.active_group_index = [i for i, s in enumerate(props.systems) if s.name == "Soil and waste"][0]
    f = tool.Ifc.get()
    system = next(s for s in f.by_type("IfcDistributionSystem") if s.Name == "Soil and waste")
    C.select(tool.Ifc.get_object(next(e for e in ifcopenshell.util.system.get_system_elements(system) if e.is_a("IfcSanitaryTerminal"))))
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

**Earlier chapter numbering.** In this edition, see [105 · Water services, fixtures and distribution](../../v1-5-part-13/105.md) · [106 · Gravity drainage, the yard and the receiving point](../../v1-5-part-13/106.md) · [107 · Sprinklers and the plumbing construction issue](../../v1-5-part-13/107.md).

# 76. Plumbing, drainage and sprinklers

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Water is less forgiving than air. Supply pipework is pressurised and can go anywhere, but drainage runs on gravity: every pipe must fall towards its stack, and a branch that's level in the model is a blockage on site. Sprinklers are laid out to a standard's spacing rules, and their position is set by the space they protect and the clear height under them. The plumbing consultant's reissue, `PLU-02-plumbing.ifc`, fixed its datum in Chapter 66, and Chapter 68 found its sprinkler heads too low. In this chapter you'll take it to `PLU-03-systems.ifc`: raise the sprinklers to clear the car park's 2.50 m, put every element in its system, drain each WC and basin to its stack through a branch that falls at 1:50, connected port to port, and check the result three ways: every branch's fall, each stack's flow, and the sprinkler layout's coverage.

## Concepts

### Three kinds of system, three kinds of rule

| System | Moves by | The rules that shape the model |
| --- | --- | --- |
| **Water supply**, cold and hot | Pressure | Sizes from the flow each fixture needs; hot water insulated and kept short; routes are free |
| **Drainage**, soil and waste | Gravity | Every horizontal pipe falls towards its stack, typically 1:50 for branches; pipes get no smaller downstream; stacks are vertical and ventilated |
| **Sprinklers** | Pressure, from a tank and pumps | Head spacing and the area each head covers, from the hazard class; heads at a set distance below the ceiling; mains sized by hydraulic calculation |

So the model carries different data for each. Supply pipes need sizes and connections; drainage pipes need connections *and* their falls, which are in their geometry; sprinkler heads need their positions, their type's discharge coefficient, the K-factor, and the area each one covers.

### Falls are geometry

A drainage branch's fall is the difference in height between its ends, divided by its length in plan. IFC has no attribute for it: it's in where the pipe starts and ends. So a branch has to be drawn falling, and checked by measuring. The **Pipe Tool** draws a run between the points you give it: start the branch at the fixture's trap outlet and end it at the stack, lower by the fall over the run, and the pipe follows. Its ports, at its two ends, record the same heights, which is what a check reads.

### Discharge units

Drainage is sized from **discharge units** (DU), a figure for each kind of fixture in litres per second, from DIN EN 12056-2: 2.0 for a WC with a 6-litre cistern, 0.5 for a basin, in the standard's *system I* (a single stack with partly filled branches, the usual system in Germany). A stack's design flow isn't the sum of its fixtures' units, because they're never all used at once: it's *Qww* = *K* × √ΣDU, with *K* = 0.5 for dwellings and offices. *Qww* is then compared with the capacity of the stack's diameter and ventilation, from the standard's tables. The figures here are the standard's for those fixtures, but the system choice and the capacity check are the engineer's.

### Sprinkler coverage

A sprinkler protects the area around it. The hazard class, *ordinary hazard* for a car park in EN 12845, sets the limits: no more than 4.0 m between heads, no more than 12 m² per head, and no more than half the spacing, 2.0 m, from a head to a wall. A layout is checked against the space it protects, not only against itself. The K-factor, the head's discharge coefficient, sets how much water it gives at a pressure, and so how big the pipes feeding it must be.

## Raise the sprinklers

The first task is the BCF topic from Chapter 69: the heads' deflectors are at 2.377 m above the car park floor, the mains' undersides at 2.440 m, and the car park needs 2.50 m clear. Raising the whole installation by 125 mm brings the lowest point, the heads, to 2.502 m.

1. Select every sprinkler pipe and head: *Search* `IfcPipeSegment, Name=/Sprinkler.*/ + IfcFireSuppressionTerminal`.
2. Move them up 0.125 m: ++g++ ++z++ `0.125` ++enter++.
3. Run the car park clear height check again ([Chapter 68](../../part-10-coordination-in-practice/68-clash-detection-rules.md#write-the-clash-sets)), with `PLU-03` in place of `PLU-02`.

It finds `0` clashes where there were 106. Add a comment to the BCF topic, *Resolved in PLU-03: installation raised 125 mm*, and set it to *Resolved* for the coordinator to close ([Chapter 69](../../part-10-coordination-in-practice/69-bcf-and-bcf-servers.md#the-next-week)).

The ceiling above has room: the soffit of the slab over the car park, the yard podium and Building A's ground floor, is 3.15 m above the car park floor, and the mains' tops are now 2.68 m up. A real raise would also be checked against the car park's ducts, lights and signs, which the next clash run does.

## Put every element in a system

As for the ventilation ([Chapter 75](../75-hvac/index.md#put-every-element-in-a-system)), in *Services › Systems*:

| System | Predefined type | Its elements |
| --- | --- | --- |
| Domestic cold water | `DOMESTICCOLDWATER` | The two cold water risers |
| Domestic hot water | `DOMESTICHOTWATER` | The two hot water risers |
| Soil and waste | `WASTEWATER` | The two soil stacks, every WC and basin, and the branches below |
| Car park sprinklers | `FIREPROTECTION` | The two mains, their branches and heads |

The WCs and basins are in the soil and waste system because that's what they discharge into; they're also fed by the water systems, but a fixture is usually scheduled with its drainage.

![Screenshot 76-02 · Services › Systems on PLU-03: the four plumbing systems, Soil and waste highlighted; under Active object systems, the selected WC's one system, Soil and waste](../images/76-02-systems.png){ width="800" }

## Drain the fixtures to their stacks

Each core has a WC and a basin on every storey it serves: ten fixtures in the west core, up to Level 3, and fourteen in the east, up to Level 5. Each needs a branch to its core's soil stack: 100 mm for a WC, 50 mm for a basin, falling at 1:50.

For each fixture, with the **Pipe Tool** and the branch's type:

1. Put the 3D cursor at the fixture's trap outlet: 300 mm below a WC's centre, 550 mm below a basin's, at the fixture's position in plan.
2. Measure the branch's length in plan, from there to the stack's surface. The WC branches are about 1.1 m, the basins' about 1.8 m.
3. Draw the branch from the outlet to the stack, ending lower by the length over 50: 22 mm for a WC branch, 36 mm for a basin's.
4. Connect the fixture to the branch, and the branch to the stack, with **Connect MEP Elements**; set the flow direction from the fixture towards the stack. A stack gets one port for each branch that joins it.
5. Add a property set `KMU_Drainage` to the fixture with **DischargeUnits**: 2.0 for a WC, 0.5 for a basin.

Twenty-four branches by hand is a morning; the script in [`project/harbour-plu/build/s03_systems.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-plu/build/s03_systems.py) does the same for every fixture, and makes `PLU-03-systems.ifc` from `PLU-02` with everything in this chapter. Its drainage function is the steps above:

```python
def drainage(model, soil_system):
    """A branch from each WC and basin to its core's soil stack, falling at 1:50."""
    branch_type = C.element_type(model, "IfcPipeSegmentType", "SV-DN100-BRANCH", "RIGIDSEGMENT")
    small_type = C.element_type(model, "IfcPipeSegmentType", "WV-DN50-BRANCH", "RIGIDSEGMENT")
    stacks = {s.Name.split(" soil")[0]: s for s in model.by_type("IfcPipeSegment") if s.Name.endswith("soil riser")}
    elements = []
    for terminal in model.by_type("IfcSanitaryTerminal"):
        core = "West core" if "West core" in terminal.Name else "East core"
        stack = stacks[core]
        sx, sy, _ = location(stack)
        tx, ty, tz = location(terminal)
        kind = ifcopenshell.util.element.get_type(terminal).PredefinedType
        outlet_z = tz - (0.30 if kind == "TOILETPAN" else 0.55)       # the trap's outlet under the fixture
        start = np.array([tx, ty, outlet_z])
        end = np.array([sx + 0.06, sy, 0.0])                           # the stack's surface
        end[2] = outlet_z - FALL * float(np.linalg.norm(end[:2] - start[:2]))
        size = (0.11,) if kind == "TOILETPAN" else (0.055,)
        branch = C.segment(model, "IfcPipeSegment", branch_type if kind == "TOILETPAN" else small_type,
                           ifcopenshell.util.element.get_container(terminal), tuple(start), tuple(end), size,
                           f"{terminal.Name} waste branch")
        out_terminal = port(model, terminal, tuple(start), "SOURCE", "DRAINAGE")
        b_in, b_out = port(model, branch, tuple(start), "SINK", "DRAINAGE"), port(model, branch, tuple(end), "SOURCE", "DRAINAGE")
        stack_in = port(model, stack, tuple(end), "SINK", "DRAINAGE")
        join(model, out_terminal, b_in)
        join(model, b_out, stack_in)
        pset = ifcopenshell.api.pset.add_pset(model, product=terminal, name="KMU_Drainage")
        ifcopenshell.api.pset.edit_pset(model, pset=pset, properties={"DischargeUnits": DISCHARGE_UNITS[kind]})
        elements.append(branch)
    ifcopenshell.api.system.assign_system(model, products=elements, system=soil_system)
```

The fall is worked out from the branch's length in plan: the end's height is the outlet's, less the length over 50. The ports go at the exact ends, so the fixture, the branch and the stack are joined where they meet, and every connection runs from the fixture towards the stack.

## Check the falls

The check reads every drainage pipe's two ports, its inlet and its outlet, and works out the fall between them:

```python
import ifcopenshell
import ifcopenshell.util.placement
import ifcopenshell.util.system as S

model = ifcopenshell.open("harbour-plu/PLU-03-systems.ifc")
drainage = next(s for s in model.by_type("IfcDistributionSystem") if s.PredefinedType == "WASTEWATER")
problems = 0
for pipe in S.get_system_elements(drainage):
    if not pipe.is_a("IfcPipeSegment"):
        continue
    ports = {p.FlowDirection: p for p in S.get_ports(pipe)}
    if set(ports) != {"SINK", "SOURCE"}:
        continue                                   # a stack, with a port per branch
    inlet = ifcopenshell.util.placement.get_local_placement(ports["SINK"].ObjectPlacement)[:3, 3]
    outlet = ifcopenshell.util.placement.get_local_placement(ports["SOURCE"].ObjectPlacement)[:3, 3]
    run = ((outlet[0] - inlet[0]) ** 2 + (outlet[1] - inlet[1]) ** 2) ** 0.5
    fall = inlet[2] - outlet[2]
    gradient = fall / run if run else 0
    if gradient < 0.01:
        print(f"{pipe.Name}: falls {gradient:.1%}, less than 1%")
        problems += 1
branches = [e for e in S.get_system_elements(drainage) if e.is_a("IfcPipeSegment") and len(S.get_ports(e)) == 2]
print(f"{len(branches)} branches, {problems} without enough fall")
```

```text
24 branches, 0 without enough fall
```

The stacks are skipped: they have a port for every branch, not one inlet and one outlet. Raise one branch's outlet by the 20 mm it should fall, so it's level, and the check lists it by name. The 1% threshold is the minimum for a branch in most practice; the office's standard or the engineer may set 1:50, 2%, as the design rule and 1% as the tolerance.

The check trusts the ports. A pipe redrawn by hand without moving its ports has the old fall in its ports and a new one in its geometry; the Pipe Tool moves both together, but a script or a moved element may not.

## Check the stacks

From the connections, each stack knows which branches join it, and each branch which fixture drains into it:

```python
import ifcopenshell
import ifcopenshell.util.element as U
import ifcopenshell.util.system as S

K = 0.5   # frequency factor, DIN EN 12056-2: 0.5 for dwellings and offices

model = ifcopenshell.open("harbour-plu/PLU-03-systems.ifc")
for stack in (p for p in model.by_type("IfcPipeSegment") if p.Name.endswith("soil riser")):
    units, fixtures = 0.0, 0
    for port in S.get_ports(stack):
        branch = S.get_port_element(S.get_connected_port(port)) if S.get_connected_port(port) else None
        fixture = branch and S.get_connected_from(branch)
        for f in fixture or []:
            units += U.get_pset(f, "KMU_Drainage", "DischargeUnits") or 0
            fixtures += 1
    print(f"{stack.Name}: {fixtures} fixtures, {units:.1f} DU, Qww = {K * units ** 0.5:.2f} l/s")
```

```text
West core soil riser: 10 fixtures, 12.5 DU, Qww = 1.77 l/s
East core soil riser: 14 fixtures, 17.5 DU, Qww = 2.09 l/s
```

The engineer compares each *Qww* with the capacity of a 100 mm stack with its ventilation, from the standard's table, and adds the other fixtures, the apartments' kitchens and bathrooms, which this model doesn't have yet. The script's value is that it's reproducible: when a fixture is added, the stack's flow is recalculated from the model, not from a spreadsheet that has to be kept in step.

## Check the sprinkler coverage

The sprinkler layout came through the clearance check; it also has to cover the car park. This compares the heads' positions with the car park's extent, the raft's outline from the structural model, against EN 12845's spacing rules for ordinary hazard:

```python
import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.placement as P
import numpy as np

MAX_SPACING, MAX_AREA = 4.0, 12.0      # m, m²: EN 12845, ordinary hazard (the engineer confirms)

model = ifcopenshell.open("harbour-plu/PLU-03-systems.ifc")
heads = np.array([P.get_local_placement(h.ObjectPlacement)[:2, 3] for h in model.by_type("IfcFireSuppressionTerminal")])
xs, ys = np.unique(heads[:, 0].round(2)), np.unique(heads[:, 1].round(2))
print(f"{len(heads)} heads in {len(ys)} rows of {len(xs)}")

settings = ifcopenshell.geom.settings()
settings.set("use-world-coords", True)
structure = ifcopenshell.open("harbour-str/STR-01-structure.ifc")
raft = next(s for s in structure.by_type("IfcSlab") if s.Name == "B1 raft")
verts = np.array(ifcopenshell.geom.create_shape(settings, raft).geometry.verts).reshape(-1, 3)
(x0, y0), (x1, y1) = verts.min(axis=0)[:2], verts.max(axis=0)[:2]
print(f"car park {x1 - x0:.1f} x {y1 - y0:.1f} m")

for axis, lines, lo, hi in (("x", xs, x0, x1), ("y", ys, y0, y1)):
    gaps = np.diff(lines)
    print(f"spacing along {axis}: {gaps.min():.1f} to {gaps.max():.1f} m; to the walls {lines[0] - lo:.1f} and {hi - lines[-1]:.1f} m")
    for a, b in zip(lines, lines[1:]):
        if b - a > MAX_SPACING:
            print(f"  gap {a:.1f} to {b:.1f}: {b - a:.1f} m, more than {MAX_SPACING} m")
    for name, d in (("start", lines[0] - lo), ("end", hi - lines[-1])):
        if d > MAX_SPACING / 2:
            print(f"  {name}: {d:.1f} m to the wall, more than {MAX_SPACING / 2} m")
area = (x1 - x0) * (y1 - y0) / len(heads)
print(f"{area:.1f} m² per head on average; {np.diff(xs).max() * np.diff(ys).min():.1f} m² at the closest rows, limit {MAX_AREA} m²")
```

```text
52 heads in 4 rows of 13
car park 48.0 x 32.0 m
spacing along x: 3.6 to 3.6 m; to the walls 1.8 and 3.0 m
  end: 3.0 m to the wall, more than 2.0 m
spacing along y: 3.6 to 8.4 m; to the walls 10.2 and 6.2 m
  gap 13.8 to 22.2: 8.4 m, more than 4.0 m
  start: 10.2 m to the wall, more than 2.0 m
  end: 6.2 m to the wall, more than 2.0 m
29.5 m² per head on average; 13.0 m² at the closest rows, limit 12.0 m²
```

The layout isn't a design. Two mains with heads either side cover two bands across the middle of the car park, 3.6 m wide, and nothing between them or to the north and south walls. Even where there are heads, the 3.6 × 3.6 m grid gives 13 m² per head, over the 12 m² limit. A layout to the rules needs rows no more than 4 m apart from wall to wall in both directions: about thirteen columns by nine rows, some 117 heads, fed by branches off more than two mains.

That's normal at design stage: the consultant's first model shows the system's principle, and the full layout comes with the next stage's calculation. What the check does is make it a known, recorded gap rather than a surprise. Raise it as a BCF topic for the plumbing consultant, with the script's output as its description, and the layout as a requirement for `PLU-04`.

In plan, the gaps the script reports are plain to see, drawn with [`plan_figure.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/tools/scripts/plan_figure.py):

![Diagram 76-01 · The car park's sprinkler layout over the basement: four rows of heads on two mains, nothing within 10 m of the south wall or 6 m of the north, and an 8.4 m gap between the pairs of rows](../images/76-01-sprinklers-b1.svg)

## Exchange with the engineer's software

Plumbing and sprinkler engineers each calculate in software of their own: drainage and water supply in one, sprinkler hydraulics in another. The exchange is as for ventilation ([Chapter 75](../75-hvac/index.md#exchange-with-the-engineers-software)): the systems by name, the ports and connections, and the data each calculation needs, discharge units on fixtures and K-factors on heads. Agree two things specifically:

- **Falls.** Whether the receiving software reads a branch's fall from its geometry, or needs it as a property. If it needs a property, add it to the office's property set, and have the check above compare the property with the geometry.
- **Sprinkler layouts.** Hydraulic software usually lays out the heads itself, from the ceiling and the hazard. What comes back is a new model with the final heads and pipe sizes, to be checked for clearance and clashes as before.

## Check your model

| Check | Expected in `PLU-03-systems.ifc` |
| --- | --- |
| Car park clear height, with `PLU-03` | 0 clashes |
| Systems | 4: cold water, hot water, soil and waste, sprinklers |
| Drainage branches | 24, from each WC and basin to its core's stack, connected port to port |
| Falls script | `24 branches, 0 without enough fall` |
| Stacks script | West 12.5 DU, 1.77 l/s; east 17.5 DU, 2.09 l/s |
| Sprinkler head type | `Pset_FireSuppressionTerminalTypeSprinkler`: DischargeCoefficient 80, CoverageArea 12 |
| Coverage script | The gaps above: a BCF topic for the consultant |
| Validation | No issues |

## Common problems

**A branch drawn with the Pipe Tool is level.**
: The tool draws between the points you give it, and both were at the same height. Give the end point its lower height, or edit the branch's axis (++alt+e++) and lower its end.

**The falls check reports a branch falling the wrong way.**
: Its flow direction is reversed: the inlet is the stack end. Cycle the ports' flow directions so the fixture end is the `SINK` of the branch.

**The stacks script counts no fixtures.**
: The branches aren't connected to the stack, or to their fixtures. Look at the stack's *Ports* panel: it should list one connected port per branch.

**The clear height check still finds the heads after the raise.**
: The heads weren't selected with the pipes, so they stayed where they were. Select the `IfcFireSuppressionTerminal` elements too.

## Checkpoint

`project/harbour-plu/PLU-03-systems.ifc`: the plumbing model with its sprinklers raised clear of the car park's height, four systems, and every WC and basin drained to its stack at 1:50.

## Next

[Chapter 76.1](1-external-works.md) goes outside: the external works' levels, and where the rain goes once it's on the ground. [Chapter 77](../77-electrical/index.md) takes the electrical model from its patched state in Chapter 67 to circuits, containment, lighting and the roof's photovoltaics.

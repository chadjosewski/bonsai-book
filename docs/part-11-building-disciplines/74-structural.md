---
shots:
- id: 74-01
  file: images/74-01-structure-level-1.svg
  kind: diagram
  status: manual
  note: project/tools/scripts/plan_figure.py, STR-02-analysis.ifc over ARC-28, Level 1
- id: 74-02
  file: images/74-02-analysis-model.png
  kind: ui
  status: recipe
  project: harbour-str
  checkpoint: STR-02-analysis
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    C.restore_panels()
    C.properties_width(800)
    bpy.ops.bim.load_structural_analysis_models()
    C.tab("STRUCTURE")
    C.open_panels(["BIM_PT_tab_structural"], {"BIM_PT_tab_structural", "BIM_PT_structural_analysis_models"})
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_structural_analysis_models"])
    C.pscroll(-3000)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [93 · From physical structure to analysis](../v1-5-part-11/093.md) · [94 · Connections, reinforcement and structural drawings](../v1-5-part-11/094.md).

# 74. Structural: physical and analysis models, connections, reinforcement

--8<-- "tested-on.md"

Statik Rhein's model so far is the frame as the architect drew it: columns, beams, slabs and walls, extracted from KMU's model and given to the engineer ([Chapter 66](../part-10-coordination-in-practice/66-federating-in-the-viewer.md)). An engineer's model needs more: members that bear on something rather than stopping at its face, connections that say how steel meets steel, an analysis model the calculation software can read, and the reinforcement the concrete is designed with. In this chapter you'll take the structure from `STR-01-structure.ifc` to `STR-02-analysis.ifc`: you'll seat the warehouse's existing beams in pockets in its brick walls and count the shared volume once, connect the new gallery column to the beam above it, generate an analysis model of the transfer structure under Building A's double shop from its physical members, reinforce one transfer beam, and send it all to analysis software and back.

## Concepts

### How members meet

Every junction in a structure is one of a few kinds, and each is modelled differently:

| Junction | In the building | In the model |
| --- | --- | --- |
| **Bearing** | A beam end sits on a wall or a seat, over a *bearing length* | The beam runs into the wall by the bearing length, and a **pocket**, an opening, is cut in the wall for it |
| **Framing in** | A beam meets a column's side, and is connected to it | The beam stops at the column's face; the connection is a plate, bolts or welds, or continuous reinforcement |
| **Continuous** | A column passes through a slab, or a slab spans over a wall | One element runs through; the other stops at its face, or is cut by it |
| **Resting on** | A column stands on a slab or a beam | The column starts where the other ends; nothing overlaps |

The rule under all of them is that **no two elements claim the same volume**. Where they do, each element's quantity counts the shared part, and the total counts it twice. [Chapter 17](../part-3-building-elements/17-columns-and-beams.md#place-the-beam) let a beam run through two walls to keep the exercise short, and said so: the beam and the walls both claimed 0.102 m³ of concrete. This chapter does it properly.

The KMU building's beam was concrete in concrete walls, where the junction is cast as one and *who owns the concrete* is a convention: the office decides, for instance, that walls are measured to the underside of beams and beams between walls. The warehouse's beams are steel in brick, where the junction really is a pocket: the beam end sits in a hole in the wall, packed with mortar. Either way the model should say it, so the take-off needs no correction.

### Physical and analysis models

The physical model is what's built: solids with profiles and materials. The **analysis model** is what's calculated: lines and points, with supports, loads and the stiffness of each connection ([Chapter 37](../part-6-model-to-site/37-structural-analysis.md)). The two are linked member by member, so results can be traced back to the column or beam they're about.

The analysis line isn't the physical element's edge or its axis in the drawing. It's the line the calculation assumes: a column's centre line, a beam's centroid line, extended to meet the members it connects to at a **node**. A beam that stops at a column's face in the physical model runs to the column's centre line in the analysis model; a column that stops under a slab runs up to the beam or slab's analysis line. Getting this wrong, with members that almost meet but don't, is the commonest reason an analysis model fails to solve.

Chapter 37 placed members by hand from a table. For a building, they're generated from the physical model: that's what this chapter's script does.

### Connections and reinforcement in IFC

A steel **connection** is its parts, a plate and bolts, plus the relationship that says what they connect: `IfcRelConnectsWithRealizingElements`, which names the two members and the elements that realise the connection. Bolts are `IfcMechanicalFastener`, with a nominal diameter and length; plates are `IfcPlate`.

**Reinforcement** is one `IfcReinforcingBar` per bar or set of identical bars, with its diameter, length, cross-section area and surface, and a swept-disk solid along its centre line. The bars are parts of the element they reinforce: aggregated into the beam, so the beam's decomposition lists them, and a bar schedule is a list of the beam's parts.

Bonsai 0.9.0post1 has tools for plates and fasteners through **Add Element**, and none yet for reinforcement: bars come from the engineer's own software, or from a script. That's normal: reinforcement is designed and detailed by the engineer, and the architect's model only needs to show it, schedule it and check it against openings and fixings.

### The round trip with analysis software

| Goes to the analysis software | Comes back |
| --- | --- |
| The analysis model: members, nodes, supports | Reactions at the supports |
| The members' profiles and materials, through their physical elements | Internal forces and deflections, as `IfcStructuralResultGroup` |
| Load cases and loads | A design: sizes that changed, reinforcement |

Analysis programs differ more in what they read than in what they calculate. Some import the IFC analysis model; many import only the physical model and build their own analysis model from it; a few read IFC results back. So the round trip is agreed and tested with the engineer, like any exchange ([Chapter 70](../part-10-coordination-in-practice/70-round-trips-with-other-tools.md)): what comes back to the model is usually a revised physical model, sizes and reinforcement, rather than the analysis results themselves.

Level 1 of the structural model, drawn over the architecture by [`plan_figure.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/scripts/plan_figure.py), shows what this chapter works on: the two cores' walls and the 20 columns on the 8 m grid, inside the architect's façade and partitions.

![Diagram 74-01 · Level 1 of SRG's structural model over the architecture: two concrete cores and 20 columns](images/74-01-structure-level-1.svg)

## Check where volumes are shared

Before changing anything, find every place two structural elements claim the same volume. A bounding box can only say two elements are near each other; this script works out the volume they share, with `trimesh` (`pip install trimesh manifold3d`):

```python
import sys
import ifcopenshell
import ifcopenshell.geom
import numpy as np
import trimesh

model = ifcopenshell.open(sys.argv[1])
settings = ifcopenshell.geom.settings()
settings.set("use-world-coords", True)

def mesh(element):
    geometry = ifcopenshell.geom.create_shape(settings, element).geometry
    verts = np.array(geometry.verts).reshape(-1, 3)
    faces = np.array(geometry.faces).reshape(-1, 3)
    return trimesh.Trimesh(verts, faces)

members = model.by_type("IfcBeam") + model.by_type("IfcColumn") + model.by_type("IfcMember")
others = members + model.by_type("IfcWall") + model.by_type("IfcSlab")
meshes = {e: mesh(e) for e in others}
total, seen = 0.0, set()
for a in members:
    for b in others:
        if a == b or (b, a) in seen:
            continue
        seen.add((a, b))
        lo = np.maximum(meshes[a].bounds[0], meshes[b].bounds[0])
        hi = np.minimum(meshes[a].bounds[1], meshes[b].bounds[1])
        if (hi - lo <= 0.001).any():
            continue   # their boxes don't even meet
        shared = meshes[a].intersection(meshes[b]).volume
        if shared > 0.0005:
            total += shared
            print(f"{a.Name} / {b.Name}: {shared:.3f} m3")
print(f"{total:.3f} m3 counted twice")
```

```bash
python check_overlaps.py harbour-str/STR-01-structure.ifc
```

On `STR-01` it lists the warehouse's fourteen rafters, each sharing 0.001 m³ with the wall plate it sits on, and ends `0.015 m3 counted twice`. That's the frame's quality: Building A's beams stop at its columns' faces, its columns at its slabs' undersides. The rafters' overlap is a litre each, where the rafter's sloped end cuts the wall's top corner: within modelling tolerance, and not worth a pocket.

What the script doesn't list is the problem: the warehouse's three existing steel beams under the gallery, `Warehouse beam 1` to `3`, stop exactly at the inside faces of the brick walls. They share nothing because they touch nothing. In the model they're held up by nothing; in the building they bear 200 mm into the walls.

## Seat the gallery beams in the walls

For each of the three beams:

1. Select the beam and lengthen it by 200 mm at each end, so it runs into both walls. With the **Beam Tool** active, set **Length** to 13.38 m (12.98 m plus 2 × 0.2 m) and refresh, then move the beam 0.2 m outwards along its length so both ends are in the walls; or put the 3D cursor 0.2 m inside each wall and use **Extend** (++shift+e++) on each end ([Chapter 17](../part-3-building-elements/17-columns-and-beams.md#column-edit-tools)).
2. Add a plain cube (++shift+a++ › *Mesh › Cube*, not an IFC element) the size of the pocket: the beam end's section plus 10 mm all round, 170 × 320 mm, and 200 mm deep into the wall from its inside face, plus the 10 mm at the beam's end. Place it round the beam's end.
3. Select the cube and the wall, and ++shift++-click **Apply Opening** (++shift+o++ with ++shift++ held). Bonsai cuts an opening of the cube's shape in the wall, and **Shift** keeps it where you placed it, instead of moving it to the wall's axis as it would for a door.
4. Repeat at the other end, in the other wall.

Run the overlap check again. With the beams lengthened and no pockets, it reports each beam end sharing 0.009 m³ with its wall: six ends, 0.054 m³, plus the rafters. With the pockets cut, the beams are back to sharing nothing, and the two walls' volume has dropped from 103.569 to 103.500 m³: the pockets, clearance included. Each element's own quantity is now right, and adding them up counts every cubic metre once.

!!! tip "When concrete meets concrete"
    A concrete beam cast with its wall needs no pocket, but the same rule: one of them owns the junction. Decide which, write it in the office standard ([Chapter 50](../part-8-data-that-works/50-office-standard.md)), and model to it: usually the wall stops under the beam, or the beam stops at the wall's face. The overlap script finds the places where the model doesn't follow the rule.

## Connect the gallery column to its beam

The new steel column at the gallery's edge, `Market hall column, gallery edge`, stands under `Warehouse beam 3`. It's connected by a cap plate: a 250 × 250 × 15 mm steel plate on the column's top, bolted to the beam's bottom flange with four M16 bolts.

1. Shorten the column by the plate's thickness, 15 mm, so the plate sits between the column and the beam.
2. Add the plate: **Add Element**, class `IfcPlate`, predefined type *SHEET*, 0.25 × 0.25 × 0.015 m, on the column's top. Give it the material *Steel*.
3. Add four bolts: **Add Element**, class `IfcMechanicalFastener`, predefined type *BOLT*, at 100 mm across the beam and 180 mm along it. Set **NominalDiameter** 0.016 and **NominalLength** 0.06 in *Attributes*.
4. Record what connects what. Bonsai has no panel for the relationship; in the Python Console, with the column, the beam, the plate and the bolts selected:

```python
import bonsai.tool as tool
import ifcopenshell.guid
model = tool.Ifc.get()
selected = [tool.Ifc.get_entity(o) for o in bpy.context.selected_objects]
column = next(e for e in selected if e.is_a("IfcColumn"))
beam = next(e for e in selected if e.is_a("IfcBeam"))
parts = [e for e in selected if e.is_a("IfcPlate") or e.is_a("IfcMechanicalFastener")]
model.createIfcRelConnectsWithRealizingElements(
    ifcopenshell.guid.new(), None, "Cap plate connection", None, None,
    column, beam, parts, "BOLTED_CAP_PLATE")
```

The plate and bolts are now the connection's *realizing elements*: a schedule of connections, or the steel fabricator's software, can find them from either member.

## Generate the analysis model

The transfer structure under Building A's double shop is eight members: the two transfer beams along grids A and B, the four ground floor columns they span between at grids 3 and 5, and the two level 1 columns, 4/A and 4/B, that stand on them mid-span. Placing their analysis lines by hand would mean working out every centre line and node. The script derives them from the physical members instead. Its two key functions:

```python
def physical_axis(element):
    """The member's analysis line: a column's centre line; a beam's centroid line along its length."""
    lo, hi = world_box(element)
    centre = (lo + hi) / 2
    if element.is_a("IfcColumn"):
        return np.array([centre[0], centre[1], lo[2]]), np.array([centre[0], centre[1], hi[2]])
    along = int(np.argmax(hi[:2] - lo[:2]))
    start, end = centre.copy(), centre.copy()
    start[along], end[along] = lo[along], hi[along]
    return start, end


def snap(axes, tolerance=0.5):
    """Beam ends move onto the column lines they meet; column ends onto the beams they meet."""
    columns = [e for e in axes if e.is_a("IfcColumn")]
    beams = [e for e in axes if e.is_a("IfcBeam")]
    for beam in beams:
        for i in (0, 1):
            point = axes[beam][i]
            for column in columns:
                c = axes[column][0]
                if np.hypot(*(point[:2] - c[:2])) < tolerance:
                    point[:2] = c[:2]
    for column in columns:
        for i in (0, 1):
            point = axes[column][i]
            for beam in beams:
                a, b = axes[beam]
                inside = all(min(a[k], b[k]) - 1e-6 <= point[k] <= max(a[k], b[k]) + 1e-6 for k in (0, 1))
                if inside and abs(point[2] - a[2]) < 1.0:
                    point[2] = a[2]
    return axes
```

`physical_axis` finds each member's analysis line from its shape: a column's centre line from bottom to top, a beam's centroid line along its longer plan dimension. `snap` then makes them meet: each beam end moves onto the centre line of the column it's within half a metre of, and each column end onto the beam it reaches within a metre, so the level 1 columns start on the beams' axes, 3.80 m up, not on the slab at 4.50 m.

The rest of the script, in the repository as [`project/harbour-str/build/s02_analysis.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-str/build/s02_analysis.py), turns the lines into IFC:

- an **IfcStructuralPointConnection** for every distinct end point, so members that meet share one node;
- an **IfcStructuralCurveMember** for each line, connected to its end nodes, with its section axis, and assigned to its physical element;
- connections from each transfer beam to the node where a column stands on it mid-span, because the beam isn't split there;
- **fixed** supports at the four column bases, all six stiffnesses ticked as in Chapter 37;
- a load case `G - Dead load` with a group `G - Columns above`, and a single force of 1,200 kN downwards on the top node of each level 1 column, for the floors above. That's a round teaching figure, not the engineer's: the real load comes from the floors' areas and build-ups, and from the structural engineer.

It also adds the force unit and the `Reference` geometry context the analysis model needs ([Chapter 37](../part-6-model-to-site/37-structural-analysis.md#show-the-loads)). To run it on the structure, from the repository's `project/harbour-str/build/` folder:

```python
import ifcopenshell, s02_analysis
model = ifcopenshell.open("../STR-01-structure.ifc")
s02_analysis.build(model).write("../STR-02-analysis.ifc")
```

That also makes the pockets, the cap plate and the reinforcement, so you can skip the steps above and below and compare your own work with it. Open `STR-02-analysis.ifc`, and in *Structural Analysis Models*, load the models: *Building A transfer structure* is there.

![Screenshot 74-02 · Structural Analysis Models on STR-02, loaded: Building A transfer structure](images/74-02-analysis-model.png){ width="800" }

### Read it back

This reports the analysis model from the file, the way you'd check one the engineer sends:

```python
import ifcopenshell
import ifcopenshell.util.element as U

model = ifcopenshell.open("harbour-str/STR-02-analysis.ifc")
for sam in model.by_type("IfcStructuralAnalysisModel"):
    items = [o for rel in sam.IsGroupedBy for o in rel.RelatedObjects]
    members = [i for i in items if i.is_a("IfcStructuralMember")]
    nodes = [i for i in items if i.is_a("IfcStructuralConnection")]
    print(f"{sam.Name}: {len(members)} members, {len(nodes)} nodes")
    for m in members:
        edge = m.Representation.Representations[0].Items[0]
        a, b = (v.VertexGeometry.Coordinates for v in (edge.EdgeStart, edge.EdgeEnd))
        physical = next(r.RelatingProduct.Name for r in m.HasAssignments if r.is_a("IfcRelAssignsToProduct"))
        ends = len(m.ConnectedBy)
        print(f"  {m.Name[2:]:<24} {tuple(round(c, 2) for c in a)} → {tuple(round(c, 2) for c in b)}  "
              f"{ends} nodes  ({physical})")
    supports = [n for n in nodes if n.AppliedCondition]
    print(f"  supports: {len(supports)} x {supports[0].AppliedCondition.Name}")
    for case in sam.LoadedBy or []:
        for group in (o for rel in case.IsGroupedBy for o in rel.RelatedObjects):
            actions = [o for rel in group.IsGroupedBy for o in rel.RelatedObjects]
            for action in actions:
                load = action.AppliedLoad
                node = action.AssignedToStructuralItem[0].RelatingElement
                print(f"  {case.Name} / {group.Name}: {load.ForceZ / 1000:.0f} kN at {node.Name}")
```

```text
Building A transfer structure: 8 members, 12 nodes
  Transfer beam A 3-5      (16.0, 0.58, 3.8) → (32.0, 0.58, 3.8)  3 nodes  (Transfer beam A 3-5)
  Transfer beam B 3-5      (16.0, 6.0, 3.8) → (32.0, 6.0, 3.8)  3 nodes  (Transfer beam B 3-5)
  Ground floor column 3/A  (16.0, 0.58, 0.0) → (16.0, 0.58, 3.8)  2 nodes  (Ground floor column 3/A)
  Ground floor column 3/B  (16.0, 6.0, 0.0) → (16.0, 6.0, 3.8)  2 nodes  (Ground floor column 3/B)
  Ground floor column 5/A  (32.0, 0.58, 0.0) → (32.0, 0.58, 3.8)  2 nodes  (Ground floor column 5/A)
  Ground floor column 5/B  (32.0, 6.0, 0.0) → (32.0, 6.0, 3.8)  2 nodes  (Ground floor column 5/B)
  Level 1 column 4/A       (24.0, 0.58, 3.8) → (24.0, 0.58, 7.65)  2 nodes  (Level 1 column 4/A)
  Level 1 column 4/B       (24.0, 6.0, 3.8) → (24.0, 6.0, 7.65)  2 nodes  (Level 1 column 4/B)
  supports: 4 x Fixed
  G - Dead load / G - Columns above: -1200 kN at N 24.0/0.6/7.65
  G - Dead load / G - Columns above: -1200 kN at N 24.0/6.0/7.65
```

Every beam runs from column centre to column centre, 16.0 m, though the physical beam is 15.6 m between faces; every transfer beam has three nodes, its two ends and the column it carries; the four bases are fixed; and the two loads are where the columns above stand. The twelve nodes are the four bases, the four beam ends, the two mid-span nodes and the two column tops.

In Bonsai, *Show Loads* with the case `G - Dead load` draws the two arrows at the tops of columns 4/A and 4/B.

## Reinforce a transfer beam

Transfer beam A carries a column at mid-span over a 16 m span: it's the most heavily reinforced element in the building, and the one where coordination with the services matters most, because a sleeve through it has to miss the bars. The script reinforces it as the engineer's detail drawing would show it, simplified: six 25 mm bottom bars and three 16 mm top bars, inside 10 mm links at 200 mm, with 40 mm cover. Each bar is made by one function:

```python
def bar(model, host, name, points, diameter, predefined_type, steel):
    rebar = ifcopenshell.api.root.create_entity(model, ifc_class="IfcReinforcingBar", name=name,
                                                predefined_type=predefined_type)
    rebar.NominalDiameter = diameter
    rebar.CrossSectionArea = np.pi * diameter ** 2 / 4
    rebar.BarLength = float(sum(np.linalg.norm(np.subtract(b, a)) for a, b in zip(points, points[1:])))
    rebar.BarSurface = "TEXTURED"
    place_at_origin(model, rebar)
    curve = model.createIfcPolyline([model.createIfcCartesianPoint(tuple(map(float, p))) for p in points])
    rep = model.createIfcShapeRepresentation(body(model), "Body", "AdvancedSweptSolid",
                                             [model.createIfcSweptDiskSolid(curve, diameter / 2, None, None, None)])
    ifcopenshell.api.geometry.assign_representation(model, product=rebar, representation=rep)
    ifcopenshell.api.material.assign_material(model, products=[rebar], material=steel)
    return rebar
```

The bar's geometry is a swept disk along its centre line: a straight line for a main bar, a closed rectangle for a link. Its diameter, area and length are attributes, so a schedule needs no geometry. The 87 bars are aggregated into the beam.

The bar schedule comes from the beam's parts:

```python
from collections import defaultdict
import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as U
import ifcopenshell.util.shape

model = ifcopenshell.open("harbour-str/STR-02-analysis.ifc")
settings = ifcopenshell.geom.settings()
for host in model.by_type("IfcBeam") + model.by_type("IfcColumn") + model.by_type("IfcSlab"):
    bars = [p for p in U.get_parts(host) if p.is_a("IfcReinforcingBar")]
    if not bars:
        continue
    rows = defaultdict(lambda: [0, 0.0])
    for b in bars:
        d = round(b.NominalDiameter * 1000)
        key = (b.PredefinedType, d, round(b.BarLength, 2))
        rows[key][0] += 1
        rows[key][1] += b.BarLength
    print(host.Name)
    print(f"  {'Kind':<10}{'d (mm)':>7}{'Length (m)':>12}{'No.':>5}{'Total (m)':>11}{'Mass (kg)':>11}")
    total = 0.0
    for (kind, d, length), (n, run) in sorted(rows.items()):
        mass = run * 0.00617 * d ** 2     # kg per metre of a round bar: 0.00617 x d²
        total += mass
        print(f"  {kind:<10}{d:>7}{length:>12.2f}{n:>5}{run:>11.1f}{mass:>11.1f}")
    volume = ifcopenshell.util.shape.get_volume(ifcopenshell.geom.create_shape(settings, host).geometry)
    print(f"  {total:.0f} kg of steel, {total / volume:.0f} kg per m3 of concrete")
```

```text
Transfer beam A 3-5
  Kind       d (mm)  Length (m)  No.  Total (m)  Mass (kg)
  LIGATURE       10        2.64   78      205.9      127.1
  MAIN           16       15.52    3       46.6       73.5
  MAIN           25       15.52    6       93.1      359.1
  560 kg of steel, 66 kg per m3 of concrete
```

Mass per metre is 0.00617 × d² kg for a round bar of d millimetres. 66 kg/m³ is low for a transfer beam, which might have two or three times as much: the bars here are a simplified illustration, with no laps, anchorage into the columns or extra bars over the supports. The engineer's detail decides the real reinforcement, and the model should be updated from it, not the other way round.

!!! tip "Check the sleeves against the bars"
    The mechanical engineer's shop supply duct passed through transfer beam B ([Chapter 68](../part-10-coordination-in-practice/68-clash-detection-rules.md)). With the bars in the model, a clash set of *IfcReinforcingBar* against the services finds whether a proposed sleeve would cut a bar, before anyone drills.

## Send it to the analysis software

Agree the round trip with the engineer on a small test, as with any exchange: this model's transfer structure is a good one.

1. **Extract the structure the engineer needs**, if their software can't filter: IfcPatch's **ExtractElements** with `IfcStructuralItem + IfcColumn + IfcBeam` makes a file with the analysis model and its physical members ([Chapter 67](../part-10-coordination-in-practice/67-patching-consultants-models/index.md)).
2. **Check what arrives**, in their software: eight members of the right lengths and sections, twelve nodes, four fixed supports, and 1,200 kN downwards at the two column tops, in kN, not N or kg.
3. **Run the analysis there.** By hand, the check is simple: each transfer beam carries 1,200 kN at mid-span over 16 m, so each end column takes 600 kN, and with fixed bases the beam's mid-span moment is a little under the simply supported *P × L / 4* = 4,800 kNm. A result far from that means something didn't arrive.
4. **Bring back what changed**: if the engineer resizes the beams or details the reinforcement, the physical model is updated, in their tool or in Bonsai, and reissued as `STR-03`. Results, if their software writes `IfcStructuralResultGroup`, can be shown in Bonsai's *Show Loads* as reactions.

## Check your model

| Check | Expected in `STR-02-analysis.ifc` |
| --- | --- |
| Overlap script | `0.015 m3 counted twice`: the rafters only |
| Pockets | Six `IfcOpeningElement`, *Pocket for warehouse beam 1* to *3*, in the two ground floor walls |
| Gallery beams | 13.38 m, 200 mm into each wall |
| Cap plate connection | One plate and four bolts, realizing the connection between the gallery column and beam 3 |
| Analysis model | *Building A transfer structure*: 8 members, 12 nodes, 4 fixed supports, 1 load case with 2 point loads |
| Reinforcement | 87 bars in transfer beam A: 78 links, 9 main bars; 560 kg |
| Validation | `python -m ifcopenshell.validate STR-02-analysis.ifc`: no issues |

## Common problems

**The pocket moved to the middle of the wall.**
: **Apply Opening** was clicked without ++shift++, so the opening snapped to the wall's axis as a door's would. Undo, and ++shift++-click it.

**The overlap script reports a beam and a slab sharing a large volume.**
: Their bounding boxes overlap, and so do they: a downstand beam modelled to the slab's top instead of its underside. Decide which owns the junction and trim the other.

**The analysis software says the model is unstable.**
: Members don't meet: a beam end a few centimetres from a column line, or a column ending under a beam's axis. Check every member's nodes: a transfer beam with only two nodes isn't connected to the column it carries.

**The loads arrive a thousand times too big or small.**
: The force unit. The script adds newtons; the receiving software may expect kilonewtons and read the number as given. Check the units on import.

**A bar schedule lists every link separately.**
: The schedule groups bars by kind, diameter and length; links of slightly different lengths, from a beam that tapers, become separate rows. Round the length to the detailing tolerance, 10 mm, in the grouping key.

## Checkpoint

`project/harbour-str/STR-02-analysis.ifc`: the structure with its pockets, the gallery column's connection, the transfer structure's analysis model and transfer beam A's reinforcement. The architecture is unchanged.

## Next

[Chapter 75](75-hvac/index.md) turns to the mechanical engineer's model: equipment, ductwork and the systems that join them.

---
shots:
- id: 68-01
  file: images/68-01-clash-sets.png
  checkpoint: ARC-25-linked
  crop: properties
  wait: 4
  cut_top: 365
  trim: 16
  scale: 2
  max_height: 1170
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import os
    C.consultants()
    root = C._project_dir()
    props = bpy.context.scene.BIMClashProperties
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
    bpy.ops.bim.import_clash_sets(filepath=os.path.join(root, "clash", "RHQ-clash-sets.json"))
    for clash_set in props.clash_sets:
        for source in list(clash_set.a) + list(clash_set.b):
            source.name = os.path.normpath(os.path.join(root, source.name)) if not os.path.isabs(source.name) else source.name
    props.export_path = os.path.join(root, "clash", "RHQ-clashes.json")
    props.should_create_clash_snapshots = False
    props.active_clash_set_index = 0
    bpy.ops.bim.execute_ifc_clash(filepath=props.export_path)
    props.active_clash_index = 0
    C.tab("QUALITY")
    C.open_panels(["BIM_PT_ifcclash"], {"BIM_PT_ifcclash"})
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.pscroll(-3000)
  project: harbour
  kind: ui
  status: recipe
- id: 68-02
  file: images/68-02-car-park-set.png
  checkpoint: ARC-25-linked
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import os
    C.consultants()
    root = C._project_dir()
    props = bpy.context.scene.BIMClashProperties
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
    bpy.ops.bim.import_clash_sets(filepath=os.path.join(root, "clash", "RHQ-clash-sets.json"))
    for clash_set in props.clash_sets:
        for source in list(clash_set.a) + list(clash_set.b):
            source.name = os.path.normpath(os.path.join(root, source.name)) if not os.path.isabs(source.name) else source.name
    props.export_path = os.path.join(root, "clash", "RHQ-clashes.json")
    props.should_create_clash_snapshots = False
    props.active_clash_set_index = [i for i, c in enumerate(props.clash_sets) if c.name == "Car park clear height"][0]
    C.tab("QUALITY")
    C.open_panels(["BIM_PT_ifcclash"], {"BIM_PT_ifcclash"})
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_ifcclash"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()
    C.restore_panels()
  project: harbour
  kind: ui
  status: recipe
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [83 · Clash rules, clearances and exclusions](../v1-5-part-10/083.md).

# 68. Clash detection rules and matrices

--8<-- "tested-on.md"

[Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md#check-for-clashes) ran two clash sets between two models and got seven results. Check every Rheinhafen model against every other with no rules, and you'd get thousands: every duct through every wall it's meant to pass through, every pipe through every slab. Most of those are the design working as intended. In this chapter you'll write the project's clash rules as a matrix, turn the rules into clash sets, run them, and read the results: one real clash, and one design decision that breaks the car park's clear height a hundred times over.

## Concepts

### A clash matrix

A clash matrix says, for each pair of disciplines, what to check and how. Write it before you run anything, agree it with the team, and keep it with the project:

| A | B | Mode | Setting | Why |
| --- | --- | --- | --- | --- |
| STR beams and columns | MEC, all | Intersection | 2 mm | A duct can't go through a beam or a column without the engineer's approval and a sleeve |
| STR beams and columns | PLU, all | Intersection | 2 mm | The same for pipes |
| STR beams and columns | ELE, all | Intersection | 2 mm | The same for trays and boards |
| STR B1 raft | PLU sprinklers, MEC car park ducts and fans | Clearance | 2.50 m | The car park's clear height: cars and vans must pass under everything |
| STR walls and slabs | Services | Not checked | | Services pass through walls and slabs on purpose, in openings the builder forms: the *builder's work* drawings handle those, not clash checks |
| ARC | Services | Not checked yet | | At the design stage the services are schematic; check against ceilings and partitions at the tender stage |

The last two rows matter as much as the first four. A rule that produces hundreds of expected results trains everyone to ignore the list.

### Clash sets are files on disk

Each row becomes a **clash set** in Bonsai's *Clash Sets* panel. A clash set reads its models from files, not from what's open, so it can compare models you haven't linked at all, including two consultants' models against each other. The sets themselves can be saved as a JSON file and loaded again: keep the project's in `clash/`, so every week's check runs the same rules.

### Clearance

A **Clearance** check reports pairs of elements closer than a distance. Used against a floor, it's a clear-height check: anything closer to the car park floor than 2.50 m is in a car's way. The result's distance says by how much.

### The three modes in full

| Mode | Reports | Its settings |
| --- | --- | --- |
| **Intersection** | Elements that pass into each other by more than the **Tolerance**: a duct through a beam. Each result is a *pierce* or a *collision*, with the depth | **Tolerance**: ignore overlaps smaller than this, such as two surfaces modelled 1 mm into each other. **Check All** |
| **Collision** | Elements that touch or overlap at all | **Allow Touching**: whether surfaces that only touch count. Strict, and useful for checking that nothing overlaps in a model you're about to hand over |
| **Clearance** | Elements closer than the **Clearance** distance, with the distance found | **Clearance**: the distance. **Check All** |

**Check All** decides how hard each pair is searched. Without it, Bonsai stops at the first point it finds that breaks the rule, which is enough to say *there's a problem here* but not *by how much*. With it, every part of each pair is checked and the result is the worst point. For the car park check, the difference is the evidence: without **Check All**, the mains are reported 2.497 m above the floor, 3 mm too low; with it, 2.440 m, the real underside, 60 mm too low. Tick it for clearance checks, whose distance you'll quote; leave it off for intersection checks with many results, where it only costs time.

## Write the clash sets

If you're starting here, open `ARC-25-linked.ifc`. The checks don't need it, but the results are easiest to review with the models linked ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md#link-the-services-model)). Link `STR-01`, `MEC-01`, `PLU-02` and `ELE-01-patched` now.

Open *Quality and Coordination › Clash Detection › Clash Sets*, and add one set per row of the matrix:

| Set | Mode | Group A | Group B |
| --- | --- | --- | --- |
| `STR vs MEC` | Intersection, tolerance 0.002 | `STR-01-structure.ifc`, include `IfcBeam, IfcColumn` | `MEC-01-mechanical.ifc`, all |
| `STR vs PLU` | Intersection, tolerance 0.002 | the same | `PLU-02-plumbing.ifc`, all |
| `STR vs ELE` | Intersection, tolerance 0.002 | the same | `ELE-01-patched.ifc`, all |
| `Car park clear height` | Clearance, 2.5, **Check All** ticked | `STR-01-structure.ifc`, include `IfcSlab, Name="B1 raft"` | `PLU-02-plumbing.ifc`, include `IfcPipeSegment, IfcFireSuppressionTerminal, Name=/Sprinkler.*/`; and `MEC-01-mechanical.ifc`, include `IfcDuctSegment, IfcFan, Name=/Car park.*/` |

Group B of the last set has two sources: click **+** twice. Each source has its own file and filter.

![Screenshot 68-02 · The car park set in Clash Sets: Clearance, 2.5 m, Check All ticked, the structure in Group A and two sources in Group B, the plumbing and the mechanical model, each with its own filter](images/68-02-car-park-set.png){ width="610" }

**Inside the three Filter rows.** The capture shows them collapsed. Expand each triangle and set **Include** for just that source. Reopen the saved set and compare with `project/harbour/clash/RHQ-clash-sets.json`.

| Source | Class filter | Name filter |
|---|---|---|
| A · STR-01 | `IfcSlab` | Exact `B1 raft` |
| B · PLU-02 | `IfcPipeSegment` or `IfcFireSuppressionTerminal` | Pattern `/Sprinkler.*/` |
| B · MEC-01 | `IfcDuctSegment` or `IfcFan` | Pattern `/Car park.*/` |

Search each source on its own first. A zero count means you must check the file and filter before trusting an empty clash list.

Save the sets with the **export** icon next to **Add Clash Set** as `clash/RHQ-clash-sets.json`. The repository has the same file: [`project/harbour/clash/RHQ-clash-sets.json`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/clash/RHQ-clash-sets.json). Load it with the **import** icon instead of typing the sets.

!!! note "Paths are relative to your model"
    The file paths in a saved clash set are relative to the model you have open. The repository's are written from `project/harbour/`, so `../harbour-str/STR-01-structure.ifc` is the structure model in its own folder beside it. Keep the job folder's layout ([Chapter 66](66-federating-in-the-viewer.md#one-viewer-project-per-job)) and the sets work on every computer.

## Run them

Set **Export Path** to `clash/RHQ-clashes.json` and click **Execute IFC Clash**. Bonsai runs every set and lists the results of the highlighted one:

| Set | Results | What they are |
| --- | --- | --- |
| STR vs MEC | 1 | The double shop's supply duct at x 24 through transfer beam B: a pierce of 600 mm, the beam's full width |
| STR vs PLU | 0 | |
| STR vs ELE | 0 | |
| Car park clear height | 106 | Both sprinkler mains, all 52 branches and all 52 heads are less than 2.50 m above the floor: the mains' undersides at 2.44 m, the branches' at 2.48 m, the heads' deflectors at 2.38 m |

### The duct through the beam

Highlight `STR vs MEC`, select its one result and click **Select Clash**. The view zooms to the double shop's ceiling, where the supply duct runs north–south straight through transfer beam B on grid B. The transfer beams carry the columns above the double shop: there's no question of a hole through one. The duct has to go under it, or around it, and the shop's ceiling height depends on which.

### A hundred and six results, one decision

The clear height set's 106 results are one problem. The sprinkler installation hangs at one height across the whole car park: the mains 60 mm too low, the branches above them a little too low, and the heads, which drop below the branches, 120 mm too low. Raise the installation and every main, branch and head moves together.

So report it as one issue, not 106. That's what grouping is for:

- **By element.** The results list shows each clash's two elements by name: *Sprinkler main 1* and *2*, *Sprinkler branch 1.1* to *2.13*, *Sprinkler head 1.1s* to *2.13n*. Three kinds of element, one cause.
- **Smart Clash Manager.** In the *Clash Manager* panel, **Smart Group Clashes** groups nearby clashes into one each. At 0.9.0post1 it needs the Python package *scikit-learn*, which Bonsai doesn't install: install it once with **Pip Install** in the *Debug* panel ([Chapter 67.1](67-patching-consultants-models/1-merging-extracting-optimising.md#the-debug-panel-in-full)), as [40.1](../part-6-model-to-site/40-linking-and-coordinating/1-smart-clash-grouping.md) describes.

Either way: one issue, for the plumbing consultant, with the evidence (the heads' deflectors at 2.38 m and the mains' undersides at 2.44 m, against 2.50 m required), and the request: raise the installation by at least 125 mm, which brings the lowest point, the heads, to the clear height.

!!! tip "Check the rule, not just the result"
    When a set returns a large number, look at the first few results before reporting anything. Here they're real: every head is below the clear height. Had they been the sprinkler risers, which stand on the floor and run up through the car park by design, the rule would need a filter, not the consultant a phone call.

![The four clash sets imported, and STR vs MEC run: one clash, the shop duct through a transfer beam](images/68-01-clash-sets.png)

## Each week

Run the same sets on the new versions each week ([Chapter 66](66-federating-in-the-viewer.md#the-weekly-review)), and compare: a clash that's gone was fixed; a new one is new. Turn the new ones into BCF topics ([Chapter 69](69-bcf-and-bcf-servers.md)). When the matrix changes, at the tender stage say, change the JSON, commit it, and say so in the meeting.

## Run them from a terminal

The clash sets are a plain JSON file, and IfcClash, which Bonsai uses to run them, is also a command-line tool. Install it once with `pip install ifcclash`, then from `project/harbour/`:

```bash
python -m ifcclash clash/RHQ-clash-sets.json -o clash/RHQ-clashes.json
```

It prints `Found clashes: 1`, `0`, `0` and `106`, and writes the same results file Bonsai does, in a second or two. That's how the weekly check can run on a server when a consultant's new model is committed (Chapter 90, in the Advanced volume), with nobody opening Blender.

### Summarise the results

A results file of 106 clashes is a list nobody reads. This summarises each set by the kinds of element involved, their names with the numbers taken off, and the range of distances:

```python
import json
import re
import sys
from collections import defaultdict

def kind(name):
    """'Sprinkler branch 2.13' -> 'Sprinkler branch …': the name without its number."""
    return re.sub(r"[\d.\-]+[a-z]?$", "…", name or "?")

for clash_set in json.load(open(sys.argv[1])):
    clashes = clash_set["clashes"].values()
    print(f"{clash_set['name']}: {len(clashes)} results")
    groups = defaultdict(list)
    for c in clashes:
        groups[(kind(c["a_name"]), kind(c["b_name"]), c["type"])].append(c["distance"])
    for (a, b, how), distances in sorted(groups.items()):
        print(f"  {len(distances):>4} x {b} against {a} ({how}), "
              f"distance {min(distances):.3f} to {max(distances):.3f} m")
```

```bash
python summarise.py clash/RHQ-clashes.json
```

```text
STR vs MEC: 1 results
     1 x Transfer beam B … against Shop supply duct x … (pierce), distance 0.600 to 0.600 m
STR vs PLU: 0 results
STR vs ELE: 0 results
Car park clear height: 106 results
    52 x Sprinkler branch … against B1 raft (clearance), distance 2.476 to 2.476 m
    52 x Sprinkler head … against B1 raft (clearance), distance 2.377 to 2.377 m
     2 x Sprinkler main … against B1 raft (clearance), distance 2.440 to 2.440 m
```

The 106 results are three lines, and the three lines are one issue: that's the summary to bring to the meeting. It works because the consultants name their elements consistently, which the BIM execution plan should ask for.

### What changed since last week

Keep each week's results, `clash/RHQ-clashes-2026-12-18.json` and so on, and compare the last two. A clash is identified by its set and its two elements' GlobalIds, so a clash that's gone was fixed, and one that wasn't there is new:

```python
import json
import sys

def results(path):
    return {(s["name"], key): c for s in json.load(open(path)) for key, c in s["clashes"].items()}

last, this = results(sys.argv[1]), results(sys.argv[2])
for (name, key) in sorted(last.keys() - this.keys()):
    c = last[(name, key)]
    print(f"fixed  {name}: {c['a_name']} / {c['b_name']}")
for (name, key) in sorted(this.keys() - last.keys()):
    c = this[(name, key)]
    print(f"new    {name}: {c['a_name']} / {c['b_name']}")
print(f"{len(last.keys() & this.keys())} still open, "
      f"{len(last.keys() - this.keys())} fixed, {len(this.keys() - last.keys())} new")
```

When the mechanical engineer reroutes the shop duct under the beam, next week's results no longer have the STR vs MEC clash, and the comparison prints:

```text
fixed  STR vs MEC: Shop supply duct x 24 / Transfer beam B 3-5
106 still open, 1 fixed, 0 new
```

That's the agenda's first line: what was fixed, what's new, and what's still open, before anyone opens a model.

## The construction issue: 175 clashes, then none

The sets above check the design issue, when each consultant's model was still a sketch of a system. By the construction issue every model is complete: the mechanical engineer's MEC-04 has every duct, panel, loop and valve down to the apartments, PLU-04 every fixture and stack, ELE-03 every board, fitting and socket ([mechanical services](../v1-5-part-12/index.md) and [plumbing and electrical services](../v1-5-part-13/index.md) are in Parts **12–13**). That's when the services meet each other, not just the structure, so the matrix grows to six sets: the structure's beams and columns against each service, and each service against the other two. They're in `clash/RHQ-construction-clash-sets.json`, and the first run finds 175 clashes.

The summary above groups by trailing numbers, but the construction models number their rooms at the front (`04.13 underfloor heating loop`), so it still prints a line per room. Group by the words alone instead, and by both elements whichever side they're on. This is `clash/by_kind.py`:

```python
import json
import re
import sys
from collections import Counter

def kind(name):
    """'04.13 underfloor heating loop' and 'Apartment soil stack 05' -> the kind of element."""
    return " ".join(w for w in (name or "?").split() if not re.fullmatch(r"[\d./\-]+[a-z]?|[A-Z]?-?\d+[\d.]*", w))

for path in sys.argv[1:]:
    counts = Counter()
    for clash_set in json.load(open(path)):
        for c in clash_set["clashes"].values():
            counts[(clash_set["name"], *sorted((kind(c["a_name"]), kind(c["b_name"]))))] += 1
    print(f"{path}: {sum(counts.values())} clashes in {len(counts)} kinds")
    for (name, a, b), n in counts.most_common():
        print(f"  {n:>4}  {name:<10} {a} / {b}")
```

```bash
python -m ifcclash clash/RHQ-construction-clash-sets.json -o clash/RHQ-construction-clashes.json
python clash/by_kind.py clash/RHQ-construction-clashes.json
```

```text
clash/RHQ-construction-clashes.json: 175 clashes in 34 kinds
    21  MEC vs ELE ceiling panel / smoke detector
    15  MEC vs ELE Level luminaire east / ceiling panel
    12  MEC vs PLU Apartment soil stack / underfloor heating loop
    12  MEC vs PLU Apartment cold riser / underfloor heating loop
    12  MEC vs PLU Apartment hot riser / underfloor heating loop
    12  MEC vs PLU Apartment kitchen waste stack / underfloor heating loop
    12  MEC vs ELE Level luminaire west / ceiling panel
     8  MEC vs PLU Downpipe / underfloor heating loop
…
     1  STR vs PLU Sewer connection / column 4/A
     1  STR vs PLU Double shop sprinkler main / Transfer beam B
     1  MEC vs ELE AHU-01 / PV inverter
     1  PLU vs ELE West core cold riser / cable ladder
```

Group the 34 kinds by the decision needed and the consultant responsible.

| What the clashes are | Whose decision | What changed |
| --- | --- | --- |
| Stacks and risers through the offices' mains, ceiling panels and the apartments' loops and kitchen ducts (90) | Plumbing, then mechanical | Each apartment's stacks take the place in its bathroom nearest the north-west corner that is clear all the way down (PLU-05). The panels they then pass through are left out and boxed in; the loops are laid round them; an extract duct a stack stands in goes the other way round its corner (MEC-05) |
| Office light fittings and detectors in the ceiling panels (48) | Electrical | The fittings are laid out again 1 m either side of the supply branches, in rows clear of the panels (ELE-04) |
| Sockets beside stacks, lights below the gallery beams and a car park detector on a column (7) | Electrical | Lower the gallery lights and move the other fittings to the nearest clear place in each room (ELE-04) |
| The shops' sprinklers against their supply ducts and transfer beam B (9) | Plumbing and mechanical, together | The ducts at 3.00 m, the sprinkler mains at 3.20 m beside them, the branches above at 3.90 m and the heads below (MEC-05, PLU-05) |
| The downpipes on the shop ducts' lines (10) | Plumbing | 0.6 m towards the gables (PLU-05) |
| The sewer connection through columns 4/A and 4/B (2) | Plumbing | 2 m west of grid 4 (PLU-05) |
| The north branches into the east core, the trays over the west connector, the inverter in the AHU (7) | Mechanical and electrical | The branches stop at the core wall; the trays rise 60 mm; the inverter stands beside the unit (MEC-05, ELE-04) |
| The west core's riser and ladder through a sprinkler branch and a cold-water riser (2) | Electrical | The ladder runs beside the plumbing risers, at x 10.2 (ELE-04) |

**Check the pendant drops by hand.** Isolate the two market hall mains and the six light fittings in plan. The ducts already run outside the two rows of lights in MEC-04. The electrical model shows the fittings. Project each fitting up to the roof to check the space its suspension needs. A clean intersection report alone cannot tell you whether a rod added during rendering will cross a duct.

Every change is in a script, `build/s05_coordinated.py` in each consultant's folder, that reads the other disciplines' latest issues and moves its own elements clear of them. That's the point of keeping the coordination in scripts: when the plumbing engineer moves a stack again, the mechanical and electrical issues are built again against it, and nobody nudges panels by hand. The shared part, finding the boxes of the other models' elements and the smallest move that clears one, is `project/harbour/build/coordinate.py`.

The coordinated issues are PLU-05, MEC-05 and ELE-04, and `clash/RHQ-coordinated-clash-sets.json` is the same six sets pointing at them:

```bash
python -m ifcclash clash/RHQ-coordinated-clash-sets.json -o clash/RHQ-coordinated-clashes.json
python clash/by_kind.py clash/RHQ-coordinated-clashes.json
```

```text
clash/RHQ-coordinated-clashes.json: 0 clashes in 0 kinds
```

None isn't the end of coordination: the sets check only what they're set up to check. Clearances for maintenance, the space a fitter needs round a valve, and the order things are installed in are the next questions, and the next sets.

## Check your results

| Check | Expected |
| --- | --- |
| Clash sets | Four, saved in `clash/RHQ-clash-sets.json` |
| STR vs MEC | 1: the shop duct through transfer beam B |
| STR vs PLU, STR vs ELE | 0 each |
| Car park clear height | 106: the sprinklers, reported as one issue; the heads at 2.377 m with **Check All** |
| Construction clash sets | 175 clashes in 34 kinds against MEC-04, PLU-04 and ELE-03 |
| Coordinated clash sets | 0 against MEC-05, PLU-05 and ELE-04 |

## Common problems

**A clash set returns nothing at all.**
: A file path is wrong, or a filter matches nothing. Check each source's file, and test its filter in *Search* on that model.

**Hundreds of results from walls and slabs.**
: The structure group isn't filtered, so every service through every wall and slab is reported. Filter group A to beams and columns.

**Results are in a different place from the models.**
: IfcClash places each model by its own coordinates, not by the corrections in a Viewer project. A model that needs a correction to line up ([Chapter 66](66-federating-in-the-viewer.md#position-trust-the-georeferencing-check-it-anyway)) gives wrong clash results until it's fixed at the source: that's why the clear height check uses `PLU-02`, not `PLU-01`.

**A clearance result's distance doesn't match what you measure.**
: **Check All** is off, so the first point found was reported, not the worst. Tick it and run again.

**`python -m ifcclash` can't find a model.**
: The paths in the JSON are relative to the folder you run it from. Run it from `project/harbour/`, the folder the paths were written from.

## Checkpoint

No model changes in the design issue. The clash sets are `clash/RHQ-clash-sets.json`; the results come from running them. The construction issue's sets are `clash/RHQ-construction-clash-sets.json` and `clash/RHQ-coordinated-clash-sets.json`, and the coordinated models are `project/harbour-plu/PLU-05-coordinated.ifc`, `project/harbour-mec/MEC-05-coordinated.ifc` and `project/harbour-ele/ELE-04-coordinated.ifc`.

## Next

[Chapter 69](69-bcf-and-bcf-servers.md) turns these results into issues and sends them to the consultants.

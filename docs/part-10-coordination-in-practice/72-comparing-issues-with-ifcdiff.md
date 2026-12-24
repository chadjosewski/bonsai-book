---
shots:
- id: 72-01
  file: images/72-01-diff-panel.png
  kind: ui
  status: recipe
  project: harbour-plu
  checkpoint: PLU-02-plumbing
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 3
  setup: |
    import os
    C.restore_panels()
    repo = os.path.dirname(os.path.dirname(C._project_dir()))
    props = tool.Blender.get_diff_props()
    props.active_file = "NEW"
    props.old_file = os.path.join(repo, "project", "harbour-plu", "PLU-01-plumbing.ifc")
    props.should_load_changed_elements = False
    props.diff_relationships.clear()
    for r in ("type", "container"):
        props.diff_relationships.add().relationship = r
    bpy.ops.bim.execute_ifc_diff(filepath=os.path.join(C._project_dir(), "PLU-01-to-02.json"))
    f = tool.Ifc.get()
    C.select(tool.Ifc.get_object(f.by_type("IfcPipeSegment")[0]))
    C.open_panels(["BIM_PT_diff"], {"BIM_PT_diff"})
    C.tab("QUALITY")
    C.properties_width(800)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_diff"])
  teardown: C.restore_panels(["BIM_PT_diff"])
- id: 72-02
  file: images/72-02-plumbing-moves.svg
  kind: diagram
  status: manual
  note: project/harbour/diff/moves_figure.py, on ARC-25 and PLU-01 and PLU-02
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [87 · Comparing revisions with IfcDiff](../v1-5-part-10/087.md).

# 72. Comparing issues with IfcDiff

--8<-- "tested-on.md"

"What changed since last time?" is the first question about every new issue: from a consultant, so you know what to check, and from your own office, so the covering note is right. Git can say which lines of a file changed; IfcDiff says which *elements* changed, and how. In this chapter you'll compare a consultant's two issues, compare KMU's own design issue with today's model, choose what to compare so the answer comes quickly and means something, and read the result. There's no checkpoint.

## Concepts

### What IfcDiff compares

IfcDiff matches the elements of an old and a new file by **GlobalId**, and sorts them three ways: **added** (only in the new file), **deleted** (only in the old) and **changed** (in both, but different). It works on any two IFC files, from any tool, renumbered or not, as long as the GlobalIds are stable ([Chapter 70](70-round-trips-with-other-tools.md#their-file-into-bonsai)).

What counts as *different* is up to you, as a list of **relationships** to compare:

| Relationship | Reports a change when | Speed |
| --- | --- | --- |
| **attributes** | Any attribute differs: name, tag, description, predefined type | Fast |
| **property** | A property set or quantity set value differs, including inherited ones | Slow: every property of every element is compared |
| **type** | The element has a different type | Fast |
| **container** | It's in a different storey or space, or its container changed | Fast |
| **aggregate** | It's part of something else | Fast |
| **classification** | Its classification references differ | Fast |
| **geometry** | Its shape or placement differs | Slow: every shape is compared |

Compare only what you need. On the Rheinhafen architecture, about 1,400 elements, attributes, type and container take under a second; adding properties takes about twenty minutes, and geometry about as long again.

!!! bug "The Diff panel offers five of the seven"
    At 0.9.0post1, the *Diff* panel's list of relationships has **Type**, **Property**, **Container**, **Aggregate** and **Classification**. **attributes** and **geometry** are only on the command line and in a script ([below](#from-the-command-line)). And when you add no relationship at all, IfcDiff uses its default, which is **attributes** and **geometry**: the slow comparison, without your asking for it. In the panel, always add at least one. Listed as [E-39](../appendices/upstream-errata.md).

!!! bug "Classification compares in no fixed order"
    At 0.9.0post1, the **classification** relationship compares an element's references as a list in whatever order they come, and that order isn't fixed. An element classified in two systems can be reported as changed when nothing changed. Use it only on models with one classification per element, or check its results by hand. Listed as [E-32](../appendices/upstream-errata.md).

### Reading the result

IfcDiff's output is a JSON file: each changed element's GlobalId, with what changed. For properties, it gives the set, the property, and the old and new values ([Chapter 71](71-git-and-revisions.md#compare-any-two-files)). In Bonsai, the *Diff* panel loads the result and can select, and colour, the added, deleted and changed elements in the model you have open.

## A consultant's reissue

Haustechnik Süd sent `PLU-02` to correct the datum ([Chapter 66](66-federating-in-the-viewer.md#when-the-corrected-model-arrives)). Check that the datum is the only change.

1. Open `PLU-02-plumbing.ifc` in Bonsai.
2. *Quality and Coordination › Quality Control › Diff*. **Active File** is *New*: the open model is the new one. Choose `PLU-01-plumbing.ifc` as the **Old IFC File**.
3. Add two relationships with **+**: **Type** and **Container**.
   Turn off **Load Changed Elements**: when it's on, IfcDiff also brings the old version of every changed and deleted element into the scene, in collections called *IfcDiff Changed Elements* and *IfcDiff Deleted Elements*. That's useful for a handful, and 136 duplicate pipes here.
4. Click **Execute IFC Diff** and save the result as `PLU-01-to-02.json`.

![Screenshot 72-01 · The Diff panel after comparing PLU-01 with the open PLU-02 on type and container: 0 added, 0 deleted, 136 changed, and the selected pipe's one change, its container](images/72-01-diff-panel.png){ width="800" }

The result: nothing added, nothing deleted, 136 changed, every element in the model. Select one and look at *Active Object Changes*: *container changed*. Each element is where it was in its storey; the storeys and the site moved, so IfcDiff reports the change as one in their container. Nothing else changed: no types, no new pipes. The panel can't compare names; the command-line run below, with **attributes** added, gives the same 136 and nothing more. The reissue is what it says it is.

!!! tip "Every element changed means one thing changed"
    When a diff reports every element changed, look for one cause above them all: a moved site or storey, a changed unit, a new georeferencing. Here it was the datum. It's when a *few* elements change that you have something to check one by one.

## Your own issue against today

The client asks what's changed in the architecture since design issue 1. Compare the issued model with the current one:

1. Open today's model, `ARC-25-linked.ifc`.
2. In *Diff*, choose the design issue as the **Old IFC File**: `ARC-17-issue.ifc`, or check it out from the tag `design-issue-1` ([Chapter 57](../part-8-data-that-works/57-model-quality.md#issue-it)).
3. Relationships: **Type**, **Container** and **Property**. Leave out **geometry**: what was added shows as new elements anyway. With properties, the run takes about twenty minutes; start it and get on with something else.
4. Filter to elements: one search group, **Class** `IfcElement`. Without a filter, IfcDiff compares the elements and also the spatial elements, the storeys and spaces, whose areas and names aren't what the covering note is about.
5. **Execute IFC Diff**.

Four elements added: the cycle stands of revision P02 ([Chapter 60](../part-9-documentation-at-scale/60-annotation-at-scale.md#mark-a-revision)). And 107 changed, in two groups. The 63 doors changed because each inherits its type's hardware set, which the ironmonger set in [Chapter 64](../part-9-documentation-at-scale/64-schedules-that-round-trip.md#hardware-sets-to-the-ironmonger-and-back). Select one and expand its changes:

```text
KMU_Door.HardwareSet: HS-DP-100-210 → HS-04
```

The other 44 are the apartments' French windows, and nothing about them changed. They carry the `SoundReduction` table from [Chapter 52](../part-8-data-that-works/52-advanced-property-sets.md), and at 0.9.0post1 IfcDiff can't compare a table property: it fails on it and reports the element as changed ([E-33](../appendices/upstream-errata.md)). Their changes say only *properties changed*, with no property named. Check such elements by hand, or leave them out of the comparison.

So the covering note is: *P02: four cycle stands added in front of the warehouse (C-07); door hardware sets from the ironmonger's schedule, HS-01 to HS-07.* The tenancies, the classifications and the areas from Part 8 aren't listed, because they were already in design issue 1.

!!! note "Changed by inheritance"
    The hardware set changed on seven door *types*, but IfcDiff reports 63 door *occurrences*, because it compares each element's properties as Bonsai shows them, inherited ones included. That's usually what a reader of the note wants: which doors are affected. To see the types themselves, filter to `IfcDoorType`.

## From the command line

For a large model, or a weekly check of every consultant's issue, run IfcDiff outside Blender:

```bash
python -m ifcdiff PLU-01-plumbing.ifc PLU-02-plumbing.ifc -o PLU-01-to-02.json -r "attributes type container"
```

It prints the counts and writes the same JSON, which Bonsai's *Diff* panel can load with **JSON Output** to colour the model.

### Install it, and what the JSON holds

The command needs IfcDiff, which comes with Bonsai but not with a plain Python: install it with `pip install ifcdiff`. On the plumbing issues it runs in half a second and prints:

```text
 - 0 item(s) were added
 - 0 item(s) were deleted
 - 149 item(s) are common to both models
 - 136 item(s) were changed
# Diff finished in 0.49 seconds
```

149 in common, not 136: without a filter, the storeys and the site are compared too, and their own changes count as *simple*. The JSON has three keys, `added` and `deleted`, lists of GlobalIds, and `changed`, a GlobalId for each changed element with what changed: `{"container_changed": true}` for every plumbing element, and, for a property, the set and property with both values:

```json
"3fIOYTYPnPWvGFtUBDtVHm": {"properties_changed": {"values_changed": {
    "root['KMU_Door']['HardwareSet']": {"old_value": "HS-D-100-210", "new_value": "HS-01"}}}}
```

The command line can't filter, and comparing properties on every element is what takes twenty minutes. From Python, it can.

### A covering note in a second

The covering note needs counts by kind, not 103 GlobalIds. [`diff/diff_summary.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/diff/diff_summary.py) runs IfcDiff with a filter, and groups what it finds:

```python
import re
import sys
from collections import Counter
import ifcopenshell
from ifcdiff import IfcDiff

old, new = ifcopenshell.open(sys.argv[1]), ifcopenshell.open(sys.argv[2])
def label(e):
    return f"{e.is_a()} " + re.sub(r"[\d.\-]+[a-z]?$", "…", e.Name or "")

query = sys.argv[3] if len(sys.argv) > 3 else "IfcElement"
diff = IfcDiff(old, new, ["attributes", "type", "container", "property"], filter_elements=query)
diff.diff()

print(f"\nAdded: {len(diff.added_elements)}")
for name, n in Counter(label(new.by_guid(g)) for g in diff.added_elements).most_common():
    print(f"  {n} x {name}")
print(f"Deleted: {len(diff.deleted_elements)}")
for name, n in Counter(label(old.by_guid(g)) for g in diff.deleted_elements).most_common():
    print(f"  {n} x {name}")
print(f"Changed: {len(diff.change_register)}")
changes = Counter()
for guid, change in diff.change_register.items():
    element = new.by_guid(guid)
    for key, value in change.items():
        if key == "properties_changed" and isinstance(value, dict):
            for path, values in value.get("values_changed", {}).items():
                prop = path.replace("root['", "").replace("']['", ".").rstrip("']")
                changes[f"{element.is_a()}: {prop} {values['old_value']} → {values['new_value']}"] += 1
            for kind in value.keys() - {"values_changed"}:
                changes[f"{element.is_a()}: properties {kind.replace('_', ' ')}"] += 1
        else:
            changes[f"{element.is_a()}: {key}"] += 1
for what, n in changes.most_common():
    print(f"  {n} x {what}")
```

```bash
python diff_summary.py ARC-17-issue.ifc ARC-25-linked.ifc "IfcDoor, IfcFurniture"
```

```text
Added: 4
  4 x IfcFurniture Cycle stand …
Deleted: 0
Changed: 63
  24 x IfcDoor: KMU_Door.HardwareSet HS-DP-100-210 → HS-04
  13 x IfcDoor: KMU_Door.HardwareSet HS-D-100-210 → HS-01
  12 x IfcDoor: KMU_Door.HardwareSet HS-D-135-250 → HS-07
  6 x IfcDoor: KMU_Door.HardwareSet HS-D-129-230 → HS-02
  4 x IfcDoor: KMU_Door.HardwareSet HS-D-135-230 → HS-03
  2 x IfcDoor: KMU_Door.HardwareSet HS-D-220-260 → HS-05
  2 x IfcDoor: KMU_Door.HardwareSet HS-D-360-315 → HS-06
```

That's the covering note, in under a second, because properties were compared on 65 doors and four stands rather than on 1,400 elements. Filter by what you expect to have changed, then run the slow comparison of everything overnight to catch what you didn't expect. Don't include the French windows in a quick run: their table property is what makes a property comparison slow, and wrong ([E-33](#your-own-issue-against-today)); a run filtered to `IfcWindow` alone hadn't finished after ten minutes.

### Geometry: what moved, not how

**geometry** answers one question: does the element occupy the same place and shape as before? On the plumbing issues, which moved everything 0.5 m:

```bash
python -m ifcdiff harbour-plu/PLU-01-plumbing.ifc harbour-plu/PLU-02-plumbing.ifc -o geometry.json -r "geometry"
```

It reports all 136 elements, each with only `"geometry_changed": true`, in 0.6 seconds. So it sees a move as well as a reshape, because it compares where the shape is, not only its form. It doesn't say by how much or in which direction: for that, open both versions and measure, as in [Chapter 66](66-federating-in-the-viewer.md#check-every-models-position).

The time is in the number and complexity of shapes. A services model of 136 elements takes a second; the architecture's 1,400, with their openings and layers, takes as long as the property comparison. Use **geometry** on a consultant's model when you need to know which elements to look at, and on your own only overnight.

### By how much: measuring the moves

When geometry has changed, the next question is by how much and which way. [`diff/measure_moves.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/diff/measure_moves.py) matches elements by GlobalId, as IfcDiff does, and compares each one's bounding box in world coordinates: how far its centre moved, and whether its size changed. Elements that moved the same way are counted together:

```python
for guid in before.keys() & after.keys():
    (a0, a1), (b0, b1) = before[guid], after[guid]
    move = (b0 + b1) / 2 - (a0 + a1) / 2
    resize = (b1 - b0) - (a1 - a0)
```

```text
$ python measure_moves.py PLU-01-plumbing.ifc PLU-02-plumbing.ifc
136 in both: 0 unchanged in place and size
    60 x IfcPipeSegment             moved (0.0, 0.0, -0.5), size unchanged
    52 x IfcFireSuppressionTerminal moved (0.0, 0.0, -0.5), size unchanged
    24 x IfcSanitaryTerminal        moved (0.0, 0.0, -0.5), size unchanged
```

All 136 elements moved down exactly 0.5 m and none changed shape: the datum correction of [Chapter 66](66-federating-in-the-viewer.md#when-the-corrected-model-arrives), measured, in a second and a half. Had one pipe also been rerouted, it would have shown as a line of its own, with a different move or a changed size. That's what a reviewer needs from a geometry diff: not "136 changed", but "136 moved by the same amount, as asked, and nothing else".

Drawn as a section, the move is plain. [`diff/moves_figure.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/diff/moves_figure.py) plots each WC's and basin's lowest point, before and after, against the architecture's floors:

```text
$ python moves_figure.py ../ARC-25-linked.ifc ../../harbour-plu/PLU-01-plumbing.ifc ../../harbour-plu/PLU-02-plumbing.ifc moves.svg
24 sanitary terminals; before: +0.900 to +1.300 m off the nearest floor; after: -0.500 m moved
```

![Diagram 72-02 · The plumbing's 24 WCs and basins in section along Building A, against the architecture's floors from B1 to Level 5: PLU-01's circles each half a metre above PLU-02's dots, every arrow the same length and straight down](images/72-02-plumbing-moves.svg)

Every arrow is the same: 0.5 m straight down, on every floor, in both cores. A picture like this is what to attach to the reply to the consultant: it shows the fix was what was asked, and nothing else moved.

Run on the architecture, design issue 1 against today, it takes 18 seconds for 1,169 elements and reports every one unchanged in place and size. That confirms the covering note: P02 changed data, not geometry. The four cycle stands are new, so they're in the IfcDiff's *added*, not here.

A bounding box is a coarse measure. It catches a move, a stretch or a change of extent, but not a reshape inside the same box: a wall whose opening moved, a duct rerouted within its old extents. For those, IfcDiff's **geometry** relationship says *that* something changed, and this script says whether it was a move.

!!! tip "A diff per firm, every week"
    The weekly routine of [Chapter 66](66-federating-in-the-viewer.md#check-every-new-version-on-arrival) checks each new model's place; a diff of each firm's new issue against its last, with `attributes type container geometry`, says what to look at in it. Together they take a few seconds per firm, and the clash comparison of [Chapter 68](68-clash-detection-rules.md#what-changed-since-last-week) says what that changed for coordination.

## Check your results

| Comparison | Relationships | Added | Deleted | Changed |
| --- | --- | --- | --- | --- |
| PLU-01 → PLU-02 | type, container (and attributes, on the command line) | 0 | 0 | 136, all by their container |
| ARC-17 → ARC-25, elements | type, container, property (attributes add nothing) | 4 cycle stands | 0 | 107: 63 doors, by their hardware set; 44 French windows, falsely (E-33) |
| PLU-01 → PLU-02, measured | Bounding boxes | | | 136 moved (0, 0, −0.5), none resized |
| ARC-17 → ARC-25, measured | Bounding boxes | | | 0 of 1,169 moved or resized |

## Common problems

**Everything is added and everything deleted.**
: The two files have different GlobalIds for the same elements: a tool that writes new ones at each export, or a file rebuilt from scratch. IfcDiff can't match them. Ask for stable GlobalIds ([Chapter 70](70-round-trips-with-other-tools.md)).

**The diff takes very long.**
: **geometry** is in the relationships, or the comparison isn't filtered to elements. Remove geometry, and filter. In the panel, a run with no relationship added compares geometry too (E-39): add the ones you want.

**Unchanged elements are reported as changed.**
: Check which relationship reported them, and what it says. **classification** can do that at this version (E-32), and so can **property** on elements with table properties, reporting *properties changed* without naming one (E-33).

**Every element moved by the same small amount.**
: Look for one cause, as with a container change: a moved site, storey or map conversion. A move of the same size in different directions is more likely a rotation about a point.

**`python -m ifcdiff` says `No module named ifcdiff`.**
: It isn't installed in that Python. `pip install ifcdiff`, or run it with Blender's Python, which has Bonsai's copy.

**The summary script reports `properties type changes` or `properties dictionary item added`.**
: A property changed its kind of value, or a property set was added or removed. Look at the element's JSON entry for the detail.

## Next

[Chapter 73](73-design-options-and-studies.md) uses branches and IfcDiff to study a design option.

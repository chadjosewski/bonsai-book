# 39. Clash detection

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · Windows, macOS and Linux · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Two models that each look right can still collide: a duct through a beam, a pipe through a column, a cable tray too close to a slab to install. **Clash detection** finds those places automatically. In this chapter you'll check the services model against the building's structure, both for hard clashes and for clearance, and review the results.

## Concepts

### Clash sets

A **clash set** compares two groups of elements, **A** and **B**. Each group is one or more IFC files, optionally filtered to some elements. Bonsai's clash engine, IfcClash, checks every element in A against every element in B.

| Mode | Finds | Setting |
| --- | --- | --- |
| **Intersection** | Elements that pierce or protrude into each other | **Tolerance**: ignore overlaps smaller than this |
| **Collision** | Elements that touch or overlap at all | **Allow Touching**: ignore surfaces that only touch |
| **Clearance** | Elements closer than a distance, even if they don't touch | **Clearance**: the minimum gap |

Intersection is the everyday check. Clearance catches what intersection can't: a duct with 20 mm to spare under a slab is not a clash, but nobody can install, insulate or maintain it.

### Files, not the open model

Clash sources are **files on disk**. IfcClash reads them fresh, so save your model before running a check. The linked services model is already a file.

## Set up the clash sets

If you're starting here, open [`38-validated.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/38-validated.ifc) and link `disciplines/kmu-mep.ifc` ([Chapter 37](../37-federation.md)).

Open **Quality and Coordination › Clash Detection › Clash Sets**.

### Services against structure

1. Click **Add Clash Set**. Name it `Services vs structure`, with mode **Intersection** and **Tolerance** `0.002` m.
2. Next to **Group A**, click **+**. Choose `38-validated.ifc` with the folder icon, and set the mode to **Include**.
3. Expand **Filter** and add a filter for the classes `IfcBeam, IfcColumn, IfcSlab, IfcWall`, as you would in a search ([Chapter 24](../../part-4-data/24-bulk-editing.md)).
4. Next to **Group B**, click **+**, choose `disciplines/kmu-mep.ifc`, and leave it on **All Elements**.

![Screenshot 39-01 · The intersection clash set: structure in group A, the services model in group B](../images/39-01-clash-set.png){ width="610" }

**Include** keeps only the filtered elements; **Exclude** keeps everything except them. **All Elements** isn't literally everything: it takes every `IfcElement` except openings and other features, so spaces, which aren't elements, are never included, and neither are openings. What it does include is coverings, furniture, doors, windows and the like. For this building, group A unfiltered happens to give the same single clash, but on a real project it would bring in floor finishes, ceilings and furniture that you don't want to coordinate against services. Filter group A to the disciplines you mean to check.

### Clearance under the structure

Add a second set, `Services clearance`, with mode **Clearance** and **Clearance** `0.1` m. Group A is `38-validated.ifc` including `IfcBeam, IfcSlab`; group B is the services model, all elements.

A 100 mm clearance is a common allowance for hangers, insulation and access. Your project's services brief will say what yours is.

## Run the check

1. Set **Export Path** to `clash/kmu-clashes.json`.
2. Click **Execute IFC Clash**.

Both sets run in a fraction of a second for the reference building. Bonsai saves the results and lists them at the bottom of *Clash Sets*, for the highlighted clash set.

| Clash set | Clashes | What they are |
| --- | --- | --- |
| Services vs structure | 1 | The SA-02 branch through beam BE-300x500: a pierce of 200 mm |
| Services clearance | 6 | Every duct run is 80 mm below a slab, less than 100 mm: SA-01's two segments and bend under the Level 2 slab, SA-02's main run and branch under the Level 1 slab. And the branch passes through the beam |

That's seven results, but only six problems: the branch and the beam appear in both sets. These figures are with **Tolerance** at 2 mm and **Check All** off, the defaults. With **Check All** on, Bonsai keeps looking for the worst point of each clash, and the same branch reports a pierce of 300 mm instead of 200 mm. Compare depths only between runs with the same settings.

![Screenshot 39-02 · The clearance results under Clash Sets](../images/39-02-clash-results.png)

The clearance result is the more useful one here. The consultant ran the ducts as high as possible, which is usually right, but left no room for hangers. Either the ducts drop by 20 mm, or the team agrees that 80 mm is enough for this duct size.

## Review a clash

In *Clash Sets*, highlight the clash set, select a clash in the results list, and click **Select Clash**:

- the element from your model is selected, and the view zooms to the clash point;
- the clash type and depth are drawn in the Viewport, here *Pierce 200mm*;
- the linked model is selected as a whole, because its elements aren't separate objects.

![Screenshot 39-03 · Select Clash on the beam and the SA-02 branch, in X-ray](../images/39-03-clash-in-view.png){ width="560" }

The icon next to **Select Clash** hides the clash marker again. The tick box on each row is a reviewed flag for your own use: it isn't saved in the results.

### Grouping

On a real project, one duct run can cause hundreds of clashes. **Smart Clash Manager**, in the *Clash Manager* panel, groups nearby clashes into one issue each. At this version it needs the Python package *scikit-learn*, which isn't installed with Bonsai, and fails with `No module named 'sklearn'` without it. Listed as [E-18](../../appendices/upstream-errata.md). [39.1 Smart clash grouping](1-smart-clash-grouping.md) shows how to install it, and what the grouping makes of the reference building's clashes.

### Saving the setup

The import and export icons next to **Add Clash Set** save the clash sets themselves, without results, as a JSON file. Keep one in the project folder, so every check runs the same way.

## From clashes to issues

A clash list says *where*; it doesn't say *who* or *what next*. Choose a **.bcf** file instead of **.json** as the export path, and every clash becomes a BCF topic, with a viewpoint, that the team can comment on and track. [Chapter 40](../40-bcf.md) does that.

## The clash panels in full

### Clash Sets

| Control | What it does |
| --- | --- |
| **Add Clash Set**, import, export | Adds a set; loads or saves all sets as JSON |
| The list | The clash sets. Click one to edit it |
| **Name** and **X** | Renames or removes the set |
| **Mode** | **Intersection** (protrusions and pierces), **Collision** (any contact) or **Clearance** (closer than a distance) |
| **Tolerance** | Intersection only: overlaps smaller than this are ignored. 2 mm by default |
| **Allow Touching** | Collision only: surfaces that only touch don't count |
| **Clearance** | Clearance only: the minimum distance. 10 mm by default |
| **Check All** | Intersection and clearance: keeps checking every triangle to report the worst point of each clash, instead of stopping at the first. Slower |
| **Group A**, **Group B** | **+** adds a source: a file path (or the folder icon) and a mode, **All Elements**, **Include** or **Exclude**. Include and exclude show a **Filter** with search groups. **X** removes the source |
| **Create Snapshots** | Writes a BCF file with a viewpoint and snapshot per clash |
| **Export Path** | Where to save results: `.json` for Bonsai's results, `.bcf` for BCF |
| **Execute IFC Clash** | Runs every clash set |

**The results**, at the bottom of the panel, for the highlighted clash set: *N Clashes Found*, with a **trash** icon that unloads them (*Clashes Are Not Loaded*). The list shows **#**, **Group A Element**, **Group B Element**, **Type** (protrusion, pierce, collision or clearance) and a tick box you can use to mark clashes as reviewed; it isn't saved. **Select Clash** selects and zooms to the highlighted clash; the eye icon hides its marker.

### Clash Manager

The panel itself is empty at this version. **Smart Clash Manager**, inside it, groups a results file's clashes by distance: choose the results file and an output file, set **Smart Clash Grouping Max Distance** (3 m), and click **Smart Group Clashes**. **Load Smart Groups for Active Clash Set** lists the groups; **Select Smart Group** selects a group's elements. It needs *scikit-learn* (see [Grouping](#grouping)).

## Common problems

**Every element clashes with everything.**
: The groups aren't filtered, so coverings, furniture and other non-structural elements are being checked. (Spaces and openings never are.) Include only what matters in group A.

**Execute IFC Clash says a source doesn't exist.**
: Clash sources are absolute file paths. Save your model first, and check the path.

**Results don't reflect my latest change.**
: Save the model and run the check again. IfcClash reads files, not the open model.

## Checkpoint

No model changes in this chapter. The clash setup is in [`project/clash/kmu-clash-sets.json`](https://github.com/cjosewski/bonsai-book/blob/main/project/clash/kmu-clash-sets.json); import it, then point the sources at your copies of the two files: Bonsai needs absolute paths.

## Next

[39.1 Smart clash grouping](1-smart-clash-grouping.md) groups nearby clashes into issues. Then [Chapter 40](../40-bcf.md) turns the clashes into BCF issues and tracks them with the consultant.

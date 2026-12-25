---
shots:
- id: 95-p1
  file: ../downloads/edition/cuts.svg
  kind: diagram
  status: manual
  note: Wall 204, skipped and applied opening
- id: 95-01
  file: images/95-01-advanced-load.png
  kind: ui
  size: [1200, 768]
  status: recipe
  checkpoint: 58-validated
  crop: [2645, 200, 3835, 962]
  setup: |
    # The tower is generated, as the chapter does, the first time.
    import os, sys, runpy
    root = C._project_dir()
    if os.path.basename(tool.Ifc.get_path() or "") != "kmu-tower.ifc":
        tower = os.path.join(os.path.dirname(root) if root.endswith("large") else root, "large", "kmu-tower.ifc")
        os.makedirs(os.path.dirname(tower), exist_ok=True)
        if not os.path.exists(tower):
            argv = sys.argv
            sys.argv = ["make_tower.py", tower, "20"]
            try:
                runpy.run_path(os.path.join(root, "scripts", "make_tower.py"), run_name="__main__")
            finally:
                sys.argv = argv
        bpy.ops.bim.load_project(filepath=tower, is_advanced=True)
    props = bpy.context.scene.BIMProjectProperties
    props.filter_mode = "DECOMPOSITION"
    for category in props.filter_categories:
        category.is_selected = category.name in ("IfcBuildingStorey/Level 00", "IfcBuildingStorey/Level 01")
    C.tab("PROJECT")
    # Loading may still be replacing the screen, so resize once it has settled.
    bpy.app.timers.register(lambda: C.properties_width(1200) and None, first_interval=1.0)
  wait: 3
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [133 · Large models, memory, caches and performance](../v1-5-part-17/133.md).

# 95. Working with large models

--8<-- "tested-on.md"

The Rheinhafen Quarter's architecture model opens in under two seconds; the gas plant's federated model in less. Real projects grow past that: a hospital or an office tower runs to tens of thousands of elements, and federated with its other disciplines, more. Bonsai handles them, but differently from a small model, and a few decisions, made early, decide whether a large project stays pleasant to work on. In this chapter you'll measure where the time goes on a deliberately heavy test model, load only what you need, make files smaller without losing anything, and decide when a model should be split. By the end you'll have numbers for your own machine and a rule for each of the choices.

## Concepts

### Where the time goes

Opening an IFC in Bonsai is three jobs: IfcOpenShell **reads** the file, the geometry engine **builds** a shape for each element, and Bonsai **creates a Blender object** for each one, with its mesh, materials and links back to the IFC. Reading is fast: the 60-storey test file below, 15 MB and 311,000 entities, reads in about half a second. The other two scale with the number of elements, and the last one, creating objects, is what you feel. Every object also costs a little to draw, every time the Viewport redraws.

So the levers are the number of elements Bonsai loads, the number it draws, and the size of the file it reads and writes. They're independent: a file can be small and slow, if it has many simple elements, or large and quick, if a few elements carry heavy geometry.

### A file is mostly geometry definitions

Most of an IFC file's entities aren't elements. In the test tower, the commonest entity is `IfcDirection`, 100,000 of them, then `IfcCartesianPoint` and placements: one set per element, most of them identical. A file written by a careful tool shares them; one written element by element repeats them. That's what IfcPatch's **Optimise** recipe removes, below.

## The test model

[`make_tower.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/scripts/make_tower.py) generates a synthetic office tower, KMU's office stacked: each storey 36 × 24 m with a slab, four façade walls with window openings, 35 columns, 24 partitions and 192 desks. The desks share one type and one mapped representation, as library furniture would. The south façade has 36 openings per storey, more than Bonsai's default void limit of 30.

*Terminal · checkout root · external Python, create large derived IFCs*

```bash
python project/kmu/scripts/make_tower.py large/kmu-tower-20.ifc 20
python project/kmu/scripts/make_tower.py large/kmu-tower-60.ifc 60
```

| | 20 storeys | 60 storeys |
| --- | --- | --- |
| Elements | 6,680 | 20,040 |
| Blender objects when loaded | 5,144 | 15,424 |
| File entities | about 104,000 | 311,267 |
| File size | 4.9 MB | 15.0 MB |

The towers aren't in the repository: they're quicker to make than to download. For scale, the quarter's architecture model `ARC-28` has 1,241 objects, and the gas plant's federated model 937.

## Measure it

The times below were measured on the book's capture machine with Blender 5.2.5 and Bonsai 0.9, in a background Blender (no Viewport), each case in a fresh session, so they show the loading itself; in the interface add the time to draw. Yours will differ; the proportions hold. The script, a few lines of `bpy.ops.bim.load_project` and a timer, is worth running on your own models before you decide anything:

| Model | Load | Objects | Time | Save |
| --- | --- | --- | --- | --- |
| `ARC-28-sustainability.ifc` | Everything | 1,241 | 1.7 s | 0.4 s |
| `MBR-federated.ifc` | Everything | 937 | 1.4 s | 0.2 s |
| Tower, 20 storeys | Everything | 5,144 | 3.2 s | 0.7 s |
| Tower, 60 storeys | Everything | 15,424 | 9.5 s | 1.7 s |
| Tower, 60 storeys | Advanced mode, everything | 15,424 | 10.4 s | |
| Tower, 60 storeys | Advanced mode, **Load Geometry** off | 15,424 | 13.0 s | |
| Tower, 60 storeys | Advanced mode, two storeys by **Decomposition** | 576 | 3.1 s | |
| Tower, 60 storeys | Advanced mode, all classes but `IfcFurniture` | 3,903 | 5.4 s | |

In advanced mode, reading the file before any loading took 0.4 s every time. Read the table like this:

- **Load time follows the object count**, about two thirds of a millisecond per object here, on top of a fixed second or two for starting a project.
- **Filtering is the lever.** Two storeys of sixty load in a third of the time; leaving out furniture, three quarters of the tower's objects, halves it.
- **Load Geometry off doesn't help.** Bonsai still creates an object per element, and here it was slower, not faster. It's for inspecting data, not for speed.
- **Saving is cheap.** IfcOpenShell writes 15 MB in under two seconds. Saving the whole file every time is not a reason to split, until files reach hundreds of megabytes.

## Load only what you need

In the file browser of **File › Open IFC Project**, tick **Enable Advanced Mode** in the sidebar and open the tower. Bonsai reads the file but creates no objects, and *Project Info* shows the loading settings instead:

![Screenshot 95-01 · Advanced loading: two storeys of 20 ticked, by decomposition](images/95-01-advanced-load.png){ width="610" }

Set a **Filter Mode**, tick what you want, then click **Load Project Elements**.

| Filter mode | Use it to |
| --- | --- |
| **Decomposition** | Work on one or two storeys, or one building of several |
| **IFC Class** | Work on one discipline's elements in a combined model, or leave out furniture and fittings |
| **IFC Type** | Check or edit every occurrence of a few types |
| **Whitelist** / **Blacklist** | Load, or skip, what a selector query matches, as in [Chapter 27](../part-4-data/27-bulk-editing.md): for example `IfcWall, IfcSlab` |

A load filter limits what you see. The whole IFC remains open. A type, material or shared property set may serve occurrences on hidden storeys. Before a shared edit, save a separate working copy and identify all users of the definition. Close and reopen without a filter, compare the **whole file** with the untouched baseline by GlobalId, including inherited values, materials, relationships and geometry. Reject unexplained differences.

### Change one wall and check two floors

Use two fresh copies of `project/kmu/28-validated.ifc`. In Studio choose Advanced loading, **Decomposition**, and select only Ground Floor. Inspect EW-340 wall #204. A second wall, #309 on Level 1, is hidden. Both use type #194. Record the occurrence GlobalIds before editing. For this trial use `Pset_WallCommon.Reference`. FireRating already has an occurrence value on #204.

1. Edit the **type** Reference to `STUDY`. Save as `shared.ifc`. Reopen fully and check both walls as well as the other users of #194.
2. Start again from the untouched copy. Set **only #204’s occurrence** Reference to `STUDY` in its own property set. Save as `local.ifc`. Reopen fully and inspect the two effective values and the underlying type.

| After full reload | Ground Floor #204 | Level 1 #309 |
|---|---|---|
| Baseline | EW-340 | EW-340 |
| Shared type | STUDY | STUDY |
| Occurrence override | STUDY | EW-340 |

These are scripted Studio results in Blender 5.2.0 LTS with Bonsai 0.9.0post1 (`scripts/check_filtered_load.py`). The script uses the advanced importer, edits the loaded IFC through IfcOpenShell and saves through Bonsai. Discard both studies after review.

### The other settings

| Setting | Use |
| --- | --- |
| **Filter Spatial Elements** | Shown once a filter is set: also skip the storeys and spaces that hold nothing you've loaded; off by default |
| **CPU Multiprocessing** | Process geometry on several cores. On by default; leave it on |
| **Clean Meshes** | Converts triangles to quads where possible. Off by default |
| **Load Geometry** | Off creates the objects without shapes |
| **Merge Materials by Colour** | One Blender material per colour instead of per style, for models with thousands of styles |
| **Load Indexed Maps** | Loads UV and colour maps, which texture coordinates need ([Chapter 106](../part-17-detailing-for-visualisation/106-render-ready-detail.md)); off by default |
| **Geometry Library** | *Hybrid CGAL-OCC* by default; *OpenCASCADE* alone when geometry comes out wrong; *CGAL Simple* skips boolean cuts |
| **Deflection / Angular Tolerance** | How finely curves are tessellated: raise them for lighter meshes of round things, such as a plant's pipes |
| **Void Limit** | Openings an element can have before it's loaded without them (30) |
| **Style Limit** | Styles before they're merged automatically (300) |
| **Distance Limit**, **False Origin Mode** | When and how a false origin is applied to geometry far from the origin ([Chapter 12](../part-2-project-setup/12-georeferencing.md)) |
| **Element limit** | *Load Everything*, or *Load Subset of Elements* with an offset and a count; a red *Large Model* warning appears above it for files of more than 30,000 elements |

### The void limit

Opening the tower in the ordinary way, the console warns *Excessive voids were found and skipped* for the south façades, each with 36 openings. An element with more openings than **Void Limit** is loaded uncut, because cutting dozens of openings into one wall is slow, and *Project Info* shows **Opening Cuts Skipped**, with **Apply Openings** to cut them now. For clearance, penetration and shaft reviews apply the cuts before judging an intersection.

![Wall 204 and the same test line through opening 1232, first with the cut skipped and then applied](../downloads/edition/cuts.svg)

On a copy, set **Void Limit** below three, then reload wall #204. Inspect opening #1232, x = 2.00–4.40 m and z = 0.50–2.90 m. Test a line perpendicular to the wall at x = 3.20, z = 1.70 m. Isolate the host and void for this comparison. Hide the window temporarily. With cuts skipped you see an apparent hit. Apply Openings and check the same line. If no void relationship exists, report a missing opening. If a solid still crosses the cut edge, report a real intersection. Restore the window and check **it** too. This is a diagnostic sightline, never permission to route a service through glazing.

### Just looking? Use Bonsai Viewer

Everything above is about working on a large model in Studio, which loads each element as a Blender object. When you only need to look at a large model, or at several together, open it in **Bonsai Viewer** ([Chapter 3](../part-1-foundations/03-bonsai-viewer.md#large-models)) instead. It keeps a cache beside each IFC file, streams geometry from the graphics card, draws small elements simplified, and opens a model the second time from its cache, much faster than the first.

## Make the file smaller

IfcPatch's **Optimise** recipe ([Chapter 89](../part-13-programming-bonsai/89-ifcpatch-recipes.md)) merges identical geometry definitions, points, directions, placements and so on, so each is written once:

| File | Before | After | Entities | Time |
| --- | --- | --- | --- | --- |
| Tower, 60 storeys | 15.0 MB | 2.9 MB | 311,267 → 46,584 | 9.9 s |
| `ARC-28-sustainability.ifc` | 3.0 MB | 1.3 MB | 49,979 → 17,489 | 2.2 s |

The optimised tower has the same 20,040 elements of the same classes and validates with no errors. Optimise changes how the file is written, not what it says: GlobalIds, properties and relationships are untouched. But it does renumber every entity, so a Git diff of an optimised file against its original is useless. Optimise copies you issue or share, not the working files you keep under version control ([Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md)), and validate the result.

## Outside Blender

Much of what's done to a large model doesn't need it loaded in Bonsai at all: a report, a check, a split, a count. IfcOpenShell on its own opens a file without making a single Blender object. [`make_tower.py`'s companion, `large_outside_blender.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/scripts/large_outside_blender.py), times the usual jobs on the towers, with the IfcOpenShell that comes with Bonsai, on the capture machine's 24 cores:

| Job | Time | Result |
| --- | --- | --- |
| Open the 60-storey tower | 0.43 s | 311,267 entities in memory |
| `by_type("IfcElement")` | 0.01 s | 20,040 elements |
| Selector query `IfcWall, location="Level 30"` | 0.03 s | 28 walls |
| Every element's container and type | 0.46 s | 11,520 with both (the desks) |
| Write it back | 0.97 s | 16.1 MB |
| **ExtractElements**, one storey of the sixty | 1.25 s | 334 elements |
| One file per storey of the 20-storey tower, with **ExtractElements** | 18.3 s | 20 files of 0.25 MB |
| Shapes of the 20-storey tower, one core | 3.22 s | 6,680 shapes, 111,360 triangles |
| The same, 24 cores | 0.55 s | the same |

Compare the first line with the loading table above: the tower that takes 9.5 s to load as Blender objects opens in under half a second as data. Questions about a model, *how many*, *which*, *where*, are fastest asked of the file, and the scripts of [Chapter 83](../part-13-programming-bonsai/83-ifcopenshell-python.md) work the same on 20,000 elements as on 200. Shapes are the expensive part, and the one that scales with cores: the iterator spread the tower's geometry over 24 cores six times faster than over one. On a two-core laptop, expect little gain: tried on a two-core cloud machine, the second core made it slower, the extra process costing more than the simple extrusions it shared.

### Splitting by storey, on Windows

IfcPatch has a recipe for one file per storey, **SplitByBuildingStorey**, and the obvious way to split the tower is to use it. On Windows, it fails:

```text
  File "…\ifcpatch\recipes\SplitByBuildingStorey.py", line 63, in patch
    self.file.write(temp_file.name)
RuntimeError: Failed to write to path: '…\AppData\Local\Temp\tmprj18ul4d.ifc', could not replace the existing file.
```

The recipe makes a temporary file and writes the model to it while it's still open, which Windows doesn't allow; on Linux and macOS it works. When it fails, it leaves the temporary copy behind. In the book's Linux workspace it split the 20-storey tower in 200 s, into files of 1.17 MB each: every storey's file keeps the whole model's definitions. Listed as [E-40](../appendices/upstream-errata.md), with a fix drafted in [Chapter 92](../part-13-programming-bonsai/92-contributing-upstream.md#a-small-fix-start-to-finish). There's a second reason not to use it, on any system: its files lose the parts of aggregates and the openings ([E-41](../appendices/upstream-errata.md)). Split with **ExtractElements**, one query per storey, as the script does; on the same tower that took 18.3 s and wrote files of 0.25 MB.

ExtractElements follows a storey down through its aggregates, so a curtain wall's members and plates come with it, and through each wall to its openings. It doesn't copy the relationships *between* what it copied: windows and doors arrive without the openings they fill, and walls without their corner joins ([E-42](../appendices/upstream-errata.md)). The file validates, so nothing tells you. On the Rheinhafen Quarter's Level 1 that's 17 fills and 7 wall joins. [`extract_storey.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/scripts/extract_storey.py) runs the recipe, then copies each fill and path connection whose two ends both came across:

*External Python · beside the extraction helper · write new storey files*

```python
from extract_storey import extract_storey

for storey in tower.by_type("IfcBuildingStorey"):
    part, restored = extract_storey(tower, path, storey.Name)
    part.write(f"storeys/{storey.Name}.ifc")
```

```text
Level 1: 184 elements -> L1.ifc; restored {'IfcRelFillsElement': 17, 'IfcRelConnectsPathElements': 7}
```

What it still leaves behind is what lives outside the storey: the tasks the elements are assigned to, and the drawings' tags. A storey's file is for working on the storey, not for the programme or the drawings.

## When to split a model

Filtered loading helps you work with a big file. It doesn't fix a file that's too big for the team. Split when:

- **Different people edit different parts.** Two people can't save the same IFC. Split by discipline first, then by building or zone, and link the parts, as the quarter is split ([Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md)) and the gas plant is ([Chapter 102](../part-16-process-piping/102-gas-plant-brief.md)).
- **Most of the model is context you never edit**: existing buildings, the site, a furniture library. Keep it in a linked model, which loads as a light reference and isn't saved with your work.
- **The loaded set routinely passes 20,000 objects** on your hardware. Measure first: the numbers above say a 60-storey tower is still workable in one file.

Don't split for file size alone: a 15 MB file saves in under two seconds. The patch recipes in [Chapter 67.1](../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md) do the splitting: **ExtractElements** for any query, **SplitByBuildingStorey** for one file per storey.

### Lighter models

- **Type your repeated elements.** The tower's 11,520 desks share one type and one mapped representation: in the file they cost one shape. Each is still an object when loaded, so leave furniture out of the load when you're not working on it.
- **Don't model what nobody needs.** A schedule needs a door's data, not its hinges. Detail that's only for pictures belongs in a render layer ([Chapter 107](../part-17-detailing-for-visualisation/107-render-only-detail.md)), and detail that is information in a detail model ([Chapter 106](../part-17-detailing-for-visualisation/106-render-ready-detail.md)).
- **Coarsen curves for coordination.** A plant model's thousands of pipe bends are curved surfaces; a higher **Deflection Tolerance** makes them lighter in the Viewport, at no cost to the IFC.

## Common problems

**Openings are missing in some walls.**
: They have more openings than the void limit. Click **Apply Openings**, or raise **Void Limit** in advanced mode.

**The model is invisible, or the Viewport clips it.**
: The geometry is far from the origin. Check **False Origin Mode**.

**Bonsai warns about a large model.**
: Over 30,000 elements, advanced mode shows a warning. Filter before loading.

**An optimised file shows changes everywhere in Git.**
: Optimise renumbers every entity. Keep optimised files out of version control, as issued copies.

## Checkpoint

No model changes. The tower is generated, not stored. New: `project/kmu/scripts/large_outside_blender.py`, `project/kmu/scripts/extract_storey.py`.

## Next

[Chapter 96](96-point-clouds-survey-to-bim.md) brings point clouds into the project and models from them.

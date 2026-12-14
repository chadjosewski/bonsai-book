# 42. Working with large models

--8<-- "tested-on.md"

The reference building loads in a quarter of a second. Real projects don't: a hospital or an office tower runs to tens of thousands of elements, and federated with other disciplines, more. In this chapter you'll load a deliberately heavy test model, see where the time goes, and use Bonsai's loading options to work with just the part you need.

## The test model

[`make_tower.py`](https://github.com/cjosewski/bonsai-book/blob/main/project/scripts/make_tower.py) generates a 20-storey office tower. Each storey has a slab, four facade walls with window openings, 35 columns, 24 partitions and 192 desks:

| | |
| --- | --- |
| Elements | 6,680, of which 1,560 are openings |
| Desks | 3,840, sharing one type and one mapped representation |
| File size | 5.2 MB |

Generate it with any Python that has IfcOpenShell (`pip install ifcopenshell`), from the `project` folder:

```
python scripts/make_tower.py large/kmu-tower.ifc 20
```

It's not in the repository: at 5 MB it's quicker to make than to download. The timings below are from the test machine, an Intel Core Ultra 9 285K with 96 GB of memory; yours will differ, but the proportions hold.

## Opening it

**File › Open IFC Project** opens the tower in **11 seconds**. Two things happen along the way:

- The console warns *Excessive voids were found and skipped* for the 20 south facades, each with 36 openings (0.6 m windows at 1 m centres, separate openings that don't overlap). Bonsai's **Void Limit** is 30: an element with more openings is loaded uncut, because cutting dozens of openings is slow. The Project panel then shows **Opening Cuts Skipped**, with **Apply Openings** to cut them now, or the cancel icon to leave them.
- Every element becomes a Blender object: 5,144 of them, three quarters of them desks. Creating objects, not reading the file, is where the time goes, as the table below shows.

Once open, the model behaves normally on this machine. On a smaller one, the Viewport slows down first: every object costs something to draw, however simple.

## Load only what you need

In the file browser of **File › Open IFC Project**, tick **Enable Advanced Mode** in the sidebar and open the tower. Bonsai reads the file but creates no objects, and **Project Info** shows the loading settings instead:

![Screenshot 42-01 · Advanced loading: two storeys of 20 ticked, by decomposition](images/42-01-advanced-load.png){ width="610" }

Set a **Filter Mode**, tick what you want, then click **Load Project** at the bottom of the panel.

| Load | Objects | Time |
| --- | --- | --- |
| Everything, default | 5,144 | 11.2 s |
| Everything, advanced mode | 5,144 | 9.6 s |
| Everything, **Load Geometry** off | 5,144 | 8.9 s |
| Filter by **Decomposition**: Level 00 and Level 01 | 536 | 1.1 s |
| Filter by **IFC Class**: everything except `IfcFurniture` | 1,303 | 1.8 s |

Read it like this:

- **Filtering is what makes the difference.** Two storeys load ten times faster than twenty. Leaving out the furniture saves more than half the objects.
- **Load Geometry off barely helps.** Bonsai still creates an object for every element; it's the number of objects that costs, not their shapes.
- **Filters by class, type or query** suit discipline work: load only walls and slabs to edit the envelope, or only one type to check it.

Filtered-out elements are still in the IFC file. Bonsai doesn't show or edit them, and saving keeps them as they were.

### The other settings

| Setting | Use |
| --- | --- |
| **Whitelist / Blacklist** filter | A selector query, as in [Chapter 24](../part-4-data/24-bulk-editing.md), for what to load or skip |
| **Filter Spatial Elements** | Shown once a filter is set. Also skip the storeys and spaces that hold nothing you've loaded; off by default, so every storey loads |
| Filter list | For **Decomposition**, **IFC Class** and **IFC Type**: *Total* elements, tick-all and untick-all buttons, and a tick box per storey, class or type |
| **CPU Multiprocessing** | Process geometry on several cores. On by default; leave it on |
| **Clean Meshes** | Converts triangles to quads where possible. Off by default |
| **Load Geometry** | Off creates the objects without shapes, as in the table above |
| **Merge Materials by Colour** | Makes one Blender material per colour instead of per style, for models with thousands of styles |
| **Load Indexed Maps** | Loads UV and colour maps. Slow; off by default |
| **Geometry Library** | The geometry engine: *Hybrid CGAL-OCC* by default (CGAL first, OpenCASCADE as a fallback); *OpenCASCADE* alone for accuracy when geometry comes out wrong; *CGAL Simple* skips boolean cuts |
| **Deflection / Angular Tolerance** | How finely curves are tessellated. Raise them for lighter meshes of round things |
| **Void Limit** | Openings an element can have before it's loaded without them (30) |
| **Style Limit** | Styles before they're merged automatically (300) |
| **Distance Limit**, **False Origin Mode** | When and how a false origin is applied to geometry far from the origin: *Automatic* by default ([Chapter 10](../part-2-project-setup/10-georeferencing.md)) |
| **Element limit** | *Load Everything*, or *Load Subset of Elements* with an **Element Range**: an offset and a count (30,000). A red *Large Model* warning appears above it for files of more than 30,000 elements |

### Just looking? Use Bonsai Viewer

Everything above is about working on a large model in Studio, which loads each element as a Blender object. When you only need to look at a large model, or at several together, open it in **Bonsai Viewer** ([Chapter 2.1](../part-1-foundations/02-installation/1-bonsai-viewer.md#large-models)) instead. It keeps its own cache beside each IFC file, streams geometry from the graphics card as you move, draws small elements simplified, and has a status-bar warning and an **Unload Model** command for when graphics memory runs out. The second time you open a model, it comes from that cache, much faster than the first.

## When to split a model

Filtered loading helps you work with a big file. It doesn't fix a file that's too big for the team. Split when:

- **Different people edit different parts.** Two people can't save the same IFC. Split by discipline first (architecture, structure, services), then by building or zone, and link the parts ([Chapter 37](37-federation.md)).
- **Saving takes longer than a coffee.** Every save writes the whole file.
- **Most of the model is context you never edit**: existing buildings, the site, a library of furniture. Keep it in a linked model.

The patch recipes in [Chapter 38](38-merging-and-patching.md) do the splitting: **ExtractElements** for any query, **SplitByBuildingStorey** for one file per storey.

### Lighter models

- **Type your repeated elements.** The desks share one type and one representation; 3,840 desks cost little in the file, though each is still an object when loaded.
- **Don't model what nobody needs.** A schedule needs a door's data, not its hinges.
- **Run Optimise on files for viewing** ([Chapter 38](38-merging-and-patching.md#optimise)), and validate them afterwards.

## Common problems

**Openings are missing in some walls.**
: They have more openings than the void limit. Click **Apply Openings**, or raise **Void Limit** in advanced mode.

**The model is invisible, or the Viewport clips it.**
: The geometry is far from the origin. Check **False Origin Mode**.

**Bonsai warns about a large model.**
: Over 30,000 elements, advanced mode shows a warning. Filter before loading.

## Checkpoint

No changes to the reference model. Close the tower and carry on with [`38-validated.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/38-validated.ifc).

## Next

That completes Part 7. [Part 8](../part-8-extending/index.md) opens Bonsai up: IfcOpenShell scripting, patch recipes of your own, version control and automation.

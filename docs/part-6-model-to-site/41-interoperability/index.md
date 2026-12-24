---
shots:
- id: 41-01
  file: ../images/41-01-sample-house.png
  kind: ui
  size: [700, 617]
  status: recipe
  checkpoint: 58-validated
  crop: [1296, 565, 2544, 1665]
  wait: 4
  setup: |
    import os, urllib.request
    # buildingSMART's Simple-Scene architecture model, as the chapter downloads it.
    url = "https://raw.githubusercontent.com/buildingSMART/Sample-Test-Files/main/IFC%204.0.2.1%20(IFC%204%20ADD2%20TC1)/Simple-Scene/Building-Architecture.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "Building-Architecture.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    if os.path.normpath(tool.Ifc.get_path() or "") != os.path.normpath(sample):
        bpy.ops.bim.load_project(filepath=sample)


    def frame_house():
        # Runs once the new session is in place: Load Project replaces the screen.
        import mathutils
        house = [o for o in bpy.context.view_layer.objects if o.type == "MESH" and "house" in o.name]
        pts = [o.matrix_world @ mathutils.Vector(c) for o in house for c in o.bound_box]
        centre = [(min(p[i] for p in pts) + max(p[i] for p in pts)) / 2 for i in range(3)]
        for o in bpy.context.view_layer.objects:
            o.select_set(False)
        C.properties_width(610)
        C.view(centre, azimuth=-35, elevation=28, distance=16)


    bpy.app.timers.register(frame_house, first_interval=1.0)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [49 · Exchanging and checking IFC files](../../v1-5-part-06/049.md).

# 41. Interoperability

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

IFC is the common language, but every tool speaks it with an accent. A model exported from SketchUp, Revit or Archicad arrives in Bonsai as valid IFC that still looks and behaves differently from one you modelled yourself, and a Bonsai model arriving in those tools loses some of what made it useful. This chapter is about knowing what to expect in each direction, and the checks that save you from surprises.

## What IFC carries well, and what it doesn't

| Usually survives | Often lost or changed |
| --- | --- |
| Element classes, names, GlobalIds | Parametric behaviour: a wall is just a solid or a mesh in the other tool |
| Geometry, placed correctly | Editability: imported elements are often "dumb" geometry |
| Storeys, spaces, zones | Element joins and openings that update automatically |
| Property and quantity sets | Custom property sets, unless mapped on export and import |
| Materials and layer sets | Styles beyond simple colours |
| Types | Drawings, sheets and annotation |
| Classifications | Cost, schedule, structural and system data, depending on the tool |

The upshot: IFC is excellent for **coordination** ([Chapter 40](../40-linking-and-coordinating/index.md)), **handover** (Chapter 39) and **checking** (Chapter 28). It's a poor way to hand an editable design from one authoring tool to another, whichever two tools they are.

## Receiving a model from another tool

buildingSMART publishes small test models exported from real tools. The *Simple-Scene* architecture model, exported from SketchUp with the IFC Manager plug-in, comes in IFC2X3 and IFC4 versions: download both from the [Sample-Test-Files repository](https://github.com/buildingSMART/Sample-Test-Files).

Open the IFC4 one with **File › Open IFC Project**. It loads in a fraction of a second:

![Screenshot 41-01 · buildingSMART's SketchUp sample house in Bonsai](../images/41-01-sample-house.png){ width="480" }

Now look at what you've got. The same house in its two versions:

| | IFC2X3 export | IFC4 export |
| --- | --- | --- |
| Elements | 4 walls, 3 slabs, 1 roof, 1 furnishing, 5 proxies | 4 walls, 3 slabs, 1 roof, 1 furniture, 1 chimney, 3 proxies |
| Geometry | `Brep` (faceted solids) | `Tessellation` (meshes) |
| Length unit | Millimetres | Millimetres |
| Georeferencing | None | Map conversion, grid north rotated 60° |

Things to notice:

- **Classes depend on the schema.** IFC2X3 has no `IfcChimney`, so the exporter wrote a proxy. Migrating the IFC2X3 file to IFC4 later doesn't bring the chimney back: a proxy stays a proxy.
- **The walls aren't Bonsai walls.** They have a material but no layer set usage, and their geometry is a mesh. In Bonsai you can edit them as meshes (++tab++), but the Wall Tool's thickness, extend and join commands don't apply.
- **Units are the sender's.** Bonsai converts on the fly; the file keeps millimetres. Mixed units only matter when you merge ([Chapter 67.1](../../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md)), which converts the second model to the first's units.

### A checklist for incoming models

1. **Coordinates**: link it ([Chapter 40](../40-linking-and-coordinating/index.md)) and check it lands where your model is.
2. **Classes**: count the proxies. Many proxies means the exporter's class mapping needs work; ask the sender to fix it at source.
3. **Data**: check the property sets you need are there, with an IDS ([Chapter 28](../../part-4-data/28-ids-validation.md)).
4. **Validity**: run *Debug › Validate IFC File* ([Chapter 67.1](../../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md#check-your-own-model-first)).
5. **GlobalIds**: ask the sender to keep them stable between versions. Without that, clash and BCF history breaks ([Chapter 40](../40-linking-and-coordinating/index.md)).

### Geometry only

For a visualisation, or a backdrop you'll never query, **File › Import › IFC (Geometry Only)** brings a model in as plain Blender objects, without its IFC data.

!!! danger "Not with your project open"
    The import converts the **whole scene** to plain Blender objects, not just the imported model. With the reference model open, its objects lose their IFC data and the project closes. Undo doesn't bring it back; reopen the IFC file. See [erratum E-20](../../appendices/upstream-errata.md).

    Import into a new, empty Blender file, save that as a `.blend`, and append its objects (**File › Append**) where you need them.

## Sending a Bonsai model to other tools

The reference model is IFC4, and that's what to send: Revit, Archicad, Tekla, Vectorworks, Allplan and Solibri all read IFC4 Reference View files.

### IFC2X3

Some recipients still ask for IFC2X3. The **Migrate** patch recipe converts between versions ([Chapter 67.1](../../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md)), and Bonsai warns that downgrading is lossy. For the reference model at this version, it doesn't get that far:

| Migration | Result |
| --- | --- |
| SketchUp sample, IFC2X3 → IFC4 | Works. Some IFC4-only attributes are left empty, with warnings |
| Reference model, IFC4 → IFC2X3 | Fails: 87 entities have no IFC2X3 equivalent |
| Reference model's walls, slabs, windows and doors only, IFC4 → IFC2X3 | Fails: 23 entities |

The failures are things IFC2X3 can't express: material profile sets (the columns and beams), georeferencing (`IfcMapConversion`), the `IfcDuration` warranty periods from Chapter 39, and schedule and classification attributes IFC2X3 doesn't have. Migrate stops rather than write a file that silently drops them.

If IFC2X3 is a contract requirement, agree it before modelling starts, and model within what IFC2X3 can carry. Better: ask whether IFC4 is acceptable. Most tools have read it for years.

### What the recipient sees

Whatever tool opens a Bonsai IFC, expect:

- **Walls, slabs, columns and beams as solids** with the right class, materials and properties, but not as native, editable walls with layers that update.
- **Doors and windows as solids** placed in their openings, not as parametric families or objects.
- **Your property sets and classifications**, if their importer maps them.
- **No drawings.** Sheets and drawings stay in Bonsai; send PDFs or SVGs separately (Part 5).

The recipient should *link* or *reference* the IFC, not open and edit it, for the reasons in [Chapter 40](../40-linking-and-coordinating/index.md).

## Bonsai's import and export menus

Besides **File › Open IFC Project** (its options are in [Chapter 7](../../part-1-foundations/07-exploring-a-model/index.md)), Bonsai adds these to Blender's **File** menu:

| Menu | Item | Reads or writes | Chapter |
| --- | --- | --- | --- |
| **File › Import** | **IFC (Geometry Only)** | An IFC model as plain Blender objects | This chapter |
| | **Cost Schedule (.csv)** | A cost schedule from a CSV of items, rates and queries | [33](../35-cost-schedules.md#import-a-schedule-from-csv) |
| | **Work Schedule (.csv)** | A work schedule from a CSV of tasks | [34](../36-work-schedules-4d/index.md#exchange-with-scheduling-software) |
| | **P6 (.xml)**, **P6 (.xer)** | A Primavera P6 programme | 34 |
| | **Powerproject (.pp)** | An Asta Powerproject programme | 34 |
| | **Microsoft Project (.xml)** | A Microsoft Project programme | 34 |
| | **Alignment (.csv)** | A road or rail alignment, for infrastructure models | — |
| **File › Export** | **P6 (.xml)**, **Microsoft Project (.xml)** | The first work schedule | 34 |

Everything else leaves Bonsai as IFC, or through the panels for drawings (SVG, DXF, PDF), schedules and spreadsheets (CSV, XLSX, ODS), COBie and BCF described in Parts 5 and 6.

## Common problems

**Elements from another tool are all `IfcBuildingElementProxy`.**
: The exporter's class mapping is missing. Ask the sender to map their categories to IFC classes and export again.

**The model arrives far away from mine.**
: Different coordinate systems or origins. See [Chapter 40](../40-linking-and-coordinating/index.md#true-coordinates).

**Migrate stops with a list of entities.**
: The target schema can't express them. Send IFC4, or remove what can't be migrated first.

## Checkpoint

No model changes in this chapter.

## Next

[41.1 CityJSON](1-cityjson.md) brings the neighbouring buildings in from a city model. Then [Chapter 42](../42-visualization-in-cycles/index.md) turns the model into presentation renders without losing any of its IFC data.

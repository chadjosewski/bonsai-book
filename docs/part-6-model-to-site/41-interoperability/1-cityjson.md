---
shots:
- id: 41-1-01
  file: ../images/41-1-01-cityjson-converter.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    from pathlib import Path
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    C.restore_panels()
    C.properties_width(610)
    p = bpy.context.scene.ifccityjson_properties
    p.input = str(Path("scratch/city/kmu-neighbours.city.json").resolve())
    bpy.ops.bim.find_cityjson_lod()
    p.output = str(Path("scratch/city/kmu-neighbours.ifc").resolve())
    p.name = "name"
    p.split_lod = False
    p.load_after_convert = False
    p.lod = "1"
    C.tab("QUALITY")
    C.open_panels(["BIM_PT_tab_collaboration"], ["BIM_PT_tab_collaboration", "BIM_PT_ifccityjson"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_ifccityjson"])
    C.pscroll(-3000)
  teardown: |
    p = bpy.context.scene.ifccityjson_properties
    p.input = ""
    p.output = ""
    p.lods.clear()
    p.is_lod_found = False
    pp = tool.Project.get_project_props()
    for i, l in reversed(list(enumerate(pp.links))):
        if "neighbours" in l.name:
            bpy.ops.bim.unlink_ifc(link_index=i)
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 41-1-02
  file: ../images/41-1-02-neighbours-linked.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop:
  - 683
  - 77
  - 3171
  - 2015
  wait: 5
  setup: |
    from pathlib import Path
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    C.restore_panels()
    bpy.ops.bim.link_ifc(filepath=str(Path("scratch/city/kmu-neighbours.ifc").resolve()), use_relative_path=False)
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    for e in tool.Ifc.get().by_type("IfcSpace"):
        if (o := tool.Ifc.get_object(e)):
            o.hide_set(True)
    C.view((10, 12, 3), azimuth=-30, elevation=30, distance=75, overlays=True)
  teardown: |
    p = bpy.context.scene.ifccityjson_properties
    p.input = ""
    p.output = ""
    p.lods.clear()
    p.is_lod_found = False
    pp = tool.Project.get_project_props()
    for i, l in reversed(list(enumerate(pp.links))):
        if "neighbours" in l.name:
            bpy.ops.bim.unlink_ifc(link_index=i)
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [123 · CityJSON in both directions](../../v1-5-part-15/123.md).


# 41.1 CityJSON

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

A building doesn't stand alone. For a shadow study, a view from the street or a planning submission, you want the buildings around it, and cities publish them: many have 3D city models, often as **CityJSON**, a compact JSON form of the CityGML standard. Bonsai can convert a CityJSON file to IFC, which you then link to your model like any other ([Chapter 40](../40-linking-and-coordinating/index.md)).

This sub-chapter converts three neighbouring buildings and links them to the reference building. At this version the converter has two bugs, so the conversion is done with a short script; the panel and both bugs are explained too.

## The example file

The book's project folder has [`city/kmu-neighbours.city.json`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/city/kmu-neighbours.city.json): three made-up buildings around the reference building, in the same coordinate system as Chapter 12 (EPSG:25832, with its origin at 456 500 E, 5 428 500 N, 115 m).

| Building | Name attribute | Levels of detail |
| --- | --- | --- |
| East, a workshop | *Werkstatt Ost* | LoD 1: a block 8 m high |
| West, a house | *Wohnhaus West* | LoD 1: a block 12 m high |
| North, a house | *Wohnhaus Nord* | LoD 1: a block 13 m high; LoD 2.2: walls, a gabled roof and ground, each surface labelled with its type |

**LoD**, level of detail, is how far a city model goes: LoD 1 is a block of the building's footprint and height, LoD 2 adds the roof shape, and so on. A file can hold several for the same building.

## The CityJSON panel

Open *Quality and Coordination › Collaboration › CityJSON*.

![Screenshot 41-1-01 · The converter, set up for the neighbours file, LoD 1 only](../images/41-1-01-cityjson-converter.png){ width="610" }

| Field | Does |
| --- | --- |
| **CityJSON Input** | The file to convert |
| **Find LODs in CityJSON File** | Reads which levels of detail the file has, and fills the **LOD** list. Here: 1 and 2.2 |
| **IFC Output** | The IFC file to write |
| **Identifier** | The CityJSON attribute to name the IFC elements by, here `name`. Empty, each element is named with its city object's ID |
| **Should Split LOD** | Writes one IFC file per level of detail, with the level added to the file name (`kmu-neighbours1.ifc`, `kmu-neighbours2.2.ifc`) |
| **Load After Converting** | Opens the IFC when it's done. With **Should Split LOD** on, it looks for the file without the level in its name, which isn't written |
| **LOD** | With one chosen, converts only that level |
| **Convert CityJSON to IFC** | Converts |

Each city object becomes an element: a building an `IfcBuilding` with its block as the body, a wall surface an `IfcWall`, a roof surface an `IfcRoof`, and so on. Each level of detail gets its own representation context, `LOD1`, `LOD2.2`. The CityJSON's coordinate system becomes an `IfcProjectedCRS` and `IfcMapConversion`, so the result is georeferenced.

## Two bugs at this version

**Every georeferenced file fails.** Click **Convert CityJSON to IFC** with the neighbours file and Bonsai stops with `TypeError: 'NoneType' object does not support item assignment`. Bonsai reads the file without applying its coordinate transform, and the converter then believes there's none, so it has nowhere to put the map conversion. That affects any CityJSON with a coordinate system, which is nearly all of them ([E-26](../../appendices/upstream-errata.md)).

**Semantic surfaces fail.** LoD 2.2 of *Wohnhaus Nord*, a solid whose faces are labelled as wall, roof and ground, fails with `TypeError: unhashable type: 'list'` ([E-27](../../appendices/upstream-errata.md)). LoD 1 blocks, which have no labelled faces, convert.

## Convert with a script

This does what the button does, with the first bug worked around. Paste it into Blender's Python Console, with the two paths changed to yours:

```python
from cjio import cityjson
from ifccityjson.cityjson2ifc.cityjson2ifc import Cityjson2ifc

city_model = cityjson.load(r"C:\path\to\kmu-neighbours.city.json", transform=False)
city_model.is_transformed = city_model.transform is not None   # the fix
converter = Cityjson2ifc()
converter.configuration(file_destination=r"C:\path\to\kmu-neighbours.ifc",
                        name_attribute="name", split=False, lod="1")
converter.convert(city_model)
```

`lod="1"` keeps the LoD 2.2 geometry out, because of the second bug. The result has three `IfcBuilding`s named from their `name` attributes, on a site, with the map conversion of the CityJSON file. The book's project folder has it too: [`city/kmu-neighbours.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/city/kmu-neighbours.ifc).

## Link the neighbours

1. Open the reference building, [`40-federated.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/40-federated.ifc).
2. In *Project Overview › Links*, click **Link IFC**, choose `kmu-neighbours.ifc`, and click **Link IFC**.

Both files have the same map conversion, so the neighbours land in place without any moving ([Chapter 40](../40-linking-and-coordinating/index.md) explains how links are positioned).

![Screenshot 41-1-02 · The reference building with its three neighbours, linked from the converted CityJSON](../images/41-1-02-neighbours-linked.png){ width="925" }

With the neighbours in place, [38.1](../38-services-and-systems/1-solar-access.md)'s shadow study shows where they shade the building, and where it shades them.

A city model is context, not design: link it, don't merge it.

The converted file isn't a clean IFC, either. Validated on its own (open it and run *Validate IFC File*, as in [Chapter 67.1](../../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md#check-your-own-model-first)), it reports eight issues: three shape representations without the placement they need, three shape representations whose type doesn't match their items, a person with no name at all, and a project without a name. They come from the converter. For visual context they don't matter, and the three buildings still land in the right place, but don't pass this file on as an IFC deliverable, and validate your own model separately, without the link. Its elements carry no types, materials or properties beyond the attributes the CityJSON had, and you'll want to replace it when the city publishes a new one.

## Common problems

**`TypeError: 'NoneType' object does not support item assignment`.** The first bug. Use the script.

**`TypeError: unhashable type: 'list'`.** The second: a level of detail with labelled surfaces. Convert a level without them, usually LoD 1.

**The neighbours are kilometres away.** One of the two files has no map conversion, or they use different coordinate systems. Check both in *Project Overview › Geometry › Georeferencing*.

**Load After Converting found no file.** **Should Split LOD** was on, so the file names have the level added. Open the one you want by hand.

Next: [Chapter 42](../42-visualization-in-cycles/index.md) turns the model into presentation renders without losing any of its IFC data.

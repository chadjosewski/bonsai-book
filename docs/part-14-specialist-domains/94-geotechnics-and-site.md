---
shots:
- id: 94-01
  file: images/94-01-boreholes-section.svg
  kind: diagram
  status: manual
  note: project/harbour-geo/section_figure.py, beside GEO-01-boreholes.ifc and ARC-28-sustainability.ifc
- id: 94-02
  file: images/94-02-borehole-psets.png
  kind: ui
  status: recipe
  project: harbour-geo
  checkpoint: GEO-01-boreholes
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(800)
    C.select(tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type("IfcBorehole") if e.Name == "BH03")))
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_tab_object_metadata"], ["BIM_PT_tab_object_metadata", "BIM_PT_object_psets"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_object_psets"])
    C.pscroll(-3000)
- id: 94-03
  file: images/94-03-gravel-idw.png
  kind: diagram
  status: manual
  note: project/harbour-geo/gis/qgis_interpolate.py, run with QGIS 4.2.3
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [118 · Boreholes, terrain and subsurface conditions](../v1-5-part-15/118.md).

# 94. Geotechnics and site: AGS boreholes and terrain

--8<-- "tested-on.md"

Everything in the Rheinhafen Quarter stands on ground nobody has seen: harbour fill over river silt over the Rhine's gravels, with groundwater a few metres down. What's known about it comes from a **site investigation**: boreholes drilled across the site, logged layer by layer, and delivered as a data file. This chapter brings that file into IFC as a model of its own, checks it against the surveyed terrain of [Chapter 45](../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md), and asks the question the structural engineer will: what does Building A's basement raft actually stand on? By the end you'll have `GEO-01-boreholes.ifc`, and two findings for the design team.

## Concepts

### What a site investigation delivers

| | What it says | In the AGS file |
| --- | --- | --- |
| Where each borehole is | Map coordinates and ground level at the top (the **collar**), depth drilled | Group `LOCA` |
| What it found | Each stratum's top and base depth below ground, description, legend code and geological unit | Group `GEOL` |
| Groundwater | The depth where water was struck | Group `WSTK` |
| Tests | In-situ and laboratory results | Many more groups |

**AGS4** is the data format for this, from the UK's Association of Geotechnical and Geoenvironmental Specialists and used well beyond the UK. It's a CSV file where every line starts with a tag: `GROUP` names a table, `HEADING` its columns, `UNIT` and `TYPE` their units and types, and `DATA` its rows.

### Geotechnics in IFC4X3

| Class | What it is |
| --- | --- |
| `IfcBorehole` | One borehole: an assembly with its strata as parts |
| `IfcGeotechnicalStratum` | One layer of ground, `SOLID`, `WATER` or `VOID`; here, one layer as one borehole found it |
| `IfcGeomodel`, `IfcGeoslice` | Interpreted ground models between boreholes, in 3D or in section |

The properties are standard: `Pset_BoreholeCommon` has **GroundwaterDepth**; strata have `Qto_LinearStratumBaseQuantities` (length and diameter), and soil properties in `Pset_SolidStratumComposition` and `Pset_SolidStratumCapacity` when the investigation measured them.

### What Bonsai does

Bonsai 0.9 opens an IFC4X3 model with boreholes and strata and shows every stratum in place, as tested with this chapter's model. It has no AGS import and no tools for geotechnical elements. Like [Chapter 93](93-infrastructure-ifc4x3.md), this is a scripting chapter; Bonsai displays and checks the result.

## The investigation's file

The Rheinhafen Quarter's site investigation (fictional, like the project, but typical of the Upper Rhine) drilled four boreholes in March 2026: [`harbour-geo/survey/RHQ-SI-boreholes.ags`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-geo/survey/RHQ-SI-boreholes.ags).

```text
"GROUP","LOCA"
"HEADING","LOCA_ID","LOCA_TYPE","LOCA_NATE","LOCA_NATN","LOCA_GREF","LOCA_GL","LOCA_FDEP","LOCA_STAR"
"UNIT","","","m","m","","m","m","yyyy-mm-dd"
"TYPE","ID","PA","2DP","2DP","X","3DP","2DP","DT"
"DATA","BH01","CP","451558.80","5429047.57","EPSG:25832 / DHHN2016","107.105","15.00","2026-03-10"
…
"GROUP","GEOL"
"HEADING","LOCA_ID","GEOL_TOP","GEOL_BASE","GEOL_DESC","GEOL_LEG","GEOL_GEOL"
…
"DATA","BH01","0.00","2.10","MADE GROUND: brown sandy gravel with brick and concrete fragments, ash (harbour fill)","MG","MADE GROUND"
```

Each borehole found the same three layers at different depths: about 2 m of harbour fill, about 1.8 m of soft to firm alluvial clay, and the Rhine gravels to the bottom of the hole. Water was struck between 2.7 and 3.1 m down.

## Reading AGS

The format is simple enough to read with Python's `csv` module:

```python
def read_ags(path):
    """An AGS4 file as {group: [row, ...]}, each row a dict by heading. AGS4 is CSV with every
    line tagged GROUP, HEADING, UNIT, TYPE or DATA."""
    groups, group, headings = {}, None, []
    with open(path, newline="", encoding="utf-8") as stream:
        for line in csv.reader(stream):
            if not line:
                continue
            tag, values = line[0], line[1:]
            if tag == "GROUP":
                group = values[0]
                groups[group] = []
            elif tag == "HEADING":
                headings = values
            elif tag == "DATA":
                groups[group].append(dict(zip(headings, values)))
    return groups
```

`read_ags(path)["GEOL"]` is then a list of dictionaries, one per stratum, keyed by heading. For a real project, with many more groups and the AGS data dictionary's checks, the AGS's own Python library or the consultant's software is worth using; for the three groups a model needs, this is enough.

## The boreholes in IFC

The build step, [`s01_boreholes.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-geo/build/s01_boreholes.py), makes an IFC4X3 model with the project's georeferencing, and for each borehole:

```python
for hole in ags["LOCA"]:
    # Map coordinates and height above sea level, into the project's coordinates.
    x, y, z = ifcopenshell.util.geolocation.enh2xyz(
        float(hole["LOCA_NATE"]), float(hole["LOCA_NATN"]), float(hole["LOCA_GL"]),
        D.ORIGIN[0], D.ORIGIN[1], D.ORIGIN[2], abscissa, ordinate)
    borehole = ifcopenshell.api.root.create_entity(model, ifc_class="IfcBorehole", name=hole["LOCA_ID"])
    borehole.Description = f"Cable percussion, drilled {hole['LOCA_STAR']}, to {hole['LOCA_FDEP']} m"
    ifcopenshell.api.spatial.assign_container(model, products=[borehole], relating_structure=site)
    ifcopenshell.api.geometry.edit_object_placement(model, product=borehole, matrix=_at(x, y, z))
    water = [w for w in ags.get("WSTK", []) if w["LOCA_ID"] == hole["LOCA_ID"]]
    pset = ifcopenshell.api.pset.add_pset(model, product=borehole, name="Pset_BoreholeCommon")
    if water:
        ifcopenshell.api.pset.edit_pset(model, pset=pset, properties={"GroundwaterDepth": float(water[0]["WSTK_DEP"])})

    strata = []
    for layer in (g for g in ags["GEOL"] if g["LOCA_ID"] == hole["LOCA_ID"]):
        top, base = float(layer["GEOL_TOP"]), float(layer["GEOL_BASE"])
        stratum = ifcopenshell.api.root.create_entity(model, ifc_class="IfcGeotechnicalStratum",
                                                      name=f"{hole['LOCA_ID']} {layer['GEOL_GEOL'].title()}",
                                                      predefined_type="SOLID")
        stratum.Description, stratum.Tag = layer["GEOL_DESC"], layer["GEOL_LEG"]
        ifcopenshell.api.spatial.assign_container(model, products=[stratum], relating_structure=site)
        ifcopenshell.api.geometry.edit_object_placement(model, product=stratum, matrix=_at(x, y, z - base))
        solid = model.createIfcExtrudedAreaSolid(
            model.createIfcCircleProfileDef("AREA", None, None, DIAMETER / 2),
            model.createIfcAxis2Placement3D(model.createIfcCartesianPoint((0.0, 0.0, 0.0))),
            model.createIfcDirection((0.0, 0.0, 1.0)), base - top)
        ifcopenshell.api.geometry.assign_representation(model, product=stratum, representation=model.createIfcShapeRepresentation(
            body, "Body", "SweptSolid", [solid]))
        quantities = ifcopenshell.api.pset.add_qto(model, product=stratum, name="Qto_LinearStratumBaseQuantities")
        ifcopenshell.api.pset.edit_qto(model, qto=quantities, properties={"Length": base - top, "Diameter": DIAMETER})
        strata.append(stratum)
    ifcopenshell.api.aggregate.assign_object(model, products=strata, relating_object=borehole)
```

The borehole's map coordinates and ground level go through `enh2xyz` with the project's map conversion, so they land in project coordinates, where the building models are: BH01 at (−2.00, 20.00, −0.39), 2 m west of Building A. Each stratum is a 200 mm cylinder from its base up to its top. The borehole itself has no shape: it's the assembly of its strata, and carries the groundwater depth.

## Checking it against the survey and the basement

Two questions, one script, [`founding.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-geo/founding.py), reading the borehole model, the surveyor's terrain and the architecture model:

```python
"""What Building A's raft stands on (Chapter 94).

Reads the borehole model, the surveyor's terrain and the architecture model from the current
folder, and for each borehole prints its collar against the survey, and the stratum, the gravel
and the groundwater at the raft's underside.

    python founding.py      # beside GEO-01-boreholes.ifc, SIT-01-survey.ifc, ARC-28-sustainability.ifc

Licence: GPL-3.0-or-later.
"""
import numpy as np
import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as U
import ifcopenshell.util.placement as P

geo = ifcopenshell.open("GEO-01-boreholes.ifc")
survey = ifcopenshell.open("SIT-01-survey.ifc")
architecture = ifcopenshell.open("ARC-28-sustainability.ifc")
settings = ifcopenshell.geom.settings()
settings.set("use-world-coords", True)


def mesh(element):
    geometry = ifcopenshell.geom.create_shape(settings, element).geometry
    return np.array(geometry.verts).reshape(-1, 3), np.array(geometry.faces).reshape(-1, 3)


terrain = mesh(next(e for e in survey.by_type("IfcGeographicElement") if e.PredefinedType == "TERRAIN"))


def ground_at(x, y):
    """The surveyed ground's height at (x, y): the triangle of the terrain under the point."""
    verts, faces = terrain
    for a, b, c in verts[faces]:
        d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        l1 = ((b[1] - c[1]) * (x - c[0]) + (c[0] - b[0]) * (y - c[1])) / d
        l2 = ((c[1] - a[1]) * (x - c[0]) + (a[0] - c[0]) * (y - c[1])) / d
        if min(l1, l2, 1 - l1 - l2) >= -1e-9:
            return l1 * a[2] + l2 * b[2] + (1 - l1 - l2) * c[2]


raft = next(s for s in architecture.by_type("IfcSlab") if U.get_type(s) and U.get_type(s).Name == "RF-400")
raft_verts, _ = mesh(raft)
underside = raft_verts[:, 2].min()
print(f"Raft underside {underside:+.2f} m ({107.50 + underside:.2f} m NHN)")

for borehole in sorted(geo.by_type("IfcBorehole"), key=lambda b: b.Name):
    x, y, collar = P.get_local_placement(borehole.ObjectPlacement)[:3, 3]
    surveyed = ground_at(x, y)
    water = collar - U.get_pset(borehole, "Pset_BoreholeCommon", "GroundwaterDepth")
    strata = sorted(U.get_decomposition(borehole), key=lambda s: -P.get_local_placement(s.ObjectPlacement)[2, 3])
    at_raft = next((s for s in strata if P.get_local_placement(s.ObjectPlacement)[2, 3] <= underside), None)
    gravel = next(s for s in strata if s.Tag == "SAGR")
    gravel_top = P.get_local_placement(gravel.ObjectPlacement)[2, 3] + U.get_pset(gravel, "Qto_LinearStratumBaseQuantities", "Length")
    print(f"{borehole.Name}: collar {collar:+.2f}, survey {surveyed:+.2f} ({collar - surveyed:+.2f}); "
          f"water {water:+.2f}; at the raft's underside: {at_raft.Tag}, gravel from {gravel_top:+.2f} "
          f"({underside - gravel_top:+.2f}); water {water - underside:+.2f} above the underside")
```

```text
Raft underside -3.80 m (103.70 m NHN)
BH01: collar -0.39, survey -0.40 (+0.00); water -3.24; at the raft's underside: CLAY, gravel from -4.29 (+0.49); water +0.56 above the underside
BH02: collar -0.51, survey -0.51 (-0.00); water -3.21; at the raft's underside: CLAY, gravel from -4.81 (+1.01); water +0.59 above the underside
BH03: collar +0.13, survey -0.19 (+0.32); water -2.97; at the raft's underside: SAGR, gravel from -3.47 (-0.33); water +0.83 above the underside
BH04: collar -0.41, survey -0.41 (-0.00); water -3.21; at the raft's underside: CLAY, gravel from -4.41 (+0.61); water +0.59 above the underside
```

Drawn as a section, west to east, with [`section_figure.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-geo/section_figure.py), the same model says it at a glance:

![Diagram 94-01 · The four boreholes in section with Building A's raft: the raft's underside in the clay, the groundwater above it, and BH03 standing higher than the rest](images/94-01-boreholes-section.svg)

**Finding 1: BH03's level is wrong.** Three boreholes' collars agree with the surveyor's terrain to the centimetre; BH03's is 0.32 m higher. Ground doesn't rise 32 cm in one spot on a flat harbour site, and the surveyor's terrain agrees with itself all around it. The likeliest explanation is a levelling or transcription error in the investigation's log. It matters: taken at face value, BH03 says the raft bears on gravel, with water 0.83 m above its underside. With its collar corrected to the survey, the gravel starts 1 cm above the underside, so the raft only just reaches it there, and the water is 0.51 m above the underside, close to the others. Ask the investigation's contractor to check BH03's level before anyone designs from it.

**Finding 2: the raft bears on soft clay, under water.** At the three reliable boreholes, Building A's raft, its underside at 103.70 m NHN, sits in the alluvial clay, 0.5 to 1.0 m above the gravel, with groundwater about 0.6 m above the underside. That's two questions for the structural engineer: will the soft clay settle under the raft, or should it be dug out and replaced with compacted gravel down to the Rhine gravels; and the raft must resist about 6 kN/m² of uplift where the building is light. The brief's choice of watertight concrete for the basement, `BW-300` and `RF-400` ([Chapter 48](../part-7-a-larger-project/48-basements-ramps-below-grade.md)), is confirmed by the water level. Raise both as BCF topics, the first for the investigation's contractor and the second for SRG, with this output attached.

Neither finding comes from looking at boreholes alone, or at the building alone. Both come from putting them in the same coordinates.

## Between the boreholes

Finding 2 raises the structural engineer's first question: if the clay under the raft is dug out and replaced with compacted gravel, how much is there? Four boreholes are all the evidence, and only one of them, BH02, is under the raft: BH01 and BH03 are 2 m and 4 m outside its edges, and BH04 47 m east of it. But a first estimate, with its basis stated, is what the engineer and the cost planner need to decide whether to look further.

[`replacement.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-geo/replacement.py) fits a plane to the top of the gravel at the four boreholes by least squares, with BH03's level corrected to the survey. Then it adds up, in 0.5 m squares over the raft's outline, the clay between the raft's underside and that plane:

```python
names, xs, ys, zs = zip(*tops)
design = np.column_stack([np.ones(len(xs)), xs, ys])
(a, b, c), *_ = np.linalg.lstsq(design, np.array(zs), rcond=None)
…
        if outline.contains(shapely.geometry.Point(x, y)):
            depth = underside - (a + b * x + c * y)
            area += CELL * CELL
            if depth > 0:
                volume += depth * CELL * CELL
```

```text
$ python replacement.py
BH01: gravel at -4.29, the plane -4.37
BH02: gravel at -4.81, the plane -4.73
BH03: gravel at -3.79, the plane -3.75
BH04: gravel at -4.41, the plane -4.45
The plane falls 56 mm per 10 m
Raft 1536 m², underside -3.80: clay below it up to 1.27 m deep, about 686 m³ to replace
```

Read the first four lines before the last. A plane misses each borehole by 4 to 8 cm, which is small beside the clay's thickness of up to 1.27 m: the gravel's top is close to a plane, as far as four holes can say. The raft's whole 1,536 m², Building A and the basement under its yard, has clay under it, up to 1.27 m deep, about 690 m³ of it.

How much does the estimate depend on BH03? Run it without the correction, and the volume is 664 m³: 3 % less. The deepest clay is 1.45 m instead of 1.27, and the plane tilts more steeply, so the correction matters more to the depth at one corner than to the total. That's worth knowing when deciding what to ask for next.

Say what the number rests on when you send it: four boreholes, one of them under the raft and one 47 m away, and a plane between them. Between the holes, alluvial clay can thicken in an old channel or thin over a gravel bar, and nothing here would show it. The figure is for deciding whether replacing the clay is worth pricing, and whether two or three more boreholes under the raft's footprint would pay for themselves. It isn't a quantity to build from.

### A second opinion in QGIS

A plane is one way to fill the space between four boreholes. A GIS offers others, and trying two of them is quick: if they agree with the plane, the estimate stands on firmer ground; if they don't, the difference is the uncertainty.

[`gis/to_gis.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-geo/gis/to_gis.py) writes the gravel's top at each borehole and the raft's outline as CSV in EPSG:25832, through the architecture model's map conversion. [`gis/qgis_interpolate.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-geo/gis/qgis_interpolate.py) runs two of QGIS's Processing algorithms on them, as you'd find them in the *Processing Toolbox* under *Interpolation*, and counts the clay under the raft on a 0.5 m grid, as `replacement.py` does:

- **TIN interpolation**, linear: the surface is the triangles between the boreholes, flat across each.
- **IDW interpolation**, power 2: each cell's level is an average of the four, weighted by one over the distance squared.

```text
> python-qgis.bat qgis_interpolate.py gravel-tops.csv raft.csv out
Raft 1536 m², underside -3.80, 0.5 m cells
  TIN: covers  31% of the raft; clay up to 1.00 m deep,  266 m³ where it covers
  IDW: covers 100% of the raft; clay up to 1.01 m deep,  942 m³ where it covers
```

In the Processing Toolbox the same two runs are a dialog each: choose the layer, the attribute `Top`, the raft's extent and a pixel size of 0.5; the script passes the same values in a dictionary, `processing.run("qgis:idwinterpolation", {...})`.

![Figure 94-03 · The IDW surface of the gravel's top under the raft, with 0.1 m contours: a bowl around BH02, at −4.81, rising to −3.8 towards BH03. BH04 is 47 m east](images/94-03-gravel-idw.png){ width="900" }

The three methods, side by side:

| Method | Covers the raft | Deepest clay | Clay to replace |
| --- | --- | --- | --- |
| Plane, least squares (`replacement.py`) | All of it | 1.27 m | 686 m³ |
| IDW, power 2 | All of it | 1.01 m | 942 m³ |
| TIN, linear | 31 % | 1.00 m | 266 m³ in that 31 % |

What each one does with four points:

- **TIN** only fills the triangles between the boreholes. Three of them are outside the raft and the fourth is under its north edge, so the triangles cover less than a third of it. It doesn't guess beyond its points, which is honest, and of little use here.
- **IDW** never goes above the highest borehole or below the lowest: every cell is a weighted average of them. So it makes a bowl around BH02, the low one, and flattens everywhere else towards the average of the four. Those concentric contours around a single borehole are IDW's signature, not the ground's.
- **The plane** tilts, and carries the tilt to the raft's corners, beyond the boreholes: deeper clay at one corner, less elsewhere. It's the simplest surface that does that, and with four points it's the only one that can be checked against them: it misses each by 4 to 8 cm.

The estimates run from 690 to 940 m³ depending on the method, a spread of about a third. That doesn't change the answer to the question asked, which was whether replacing the clay is worth pricing: at either end, yes. It does sharpen the second question: two or three more boreholes under the raft, especially between BH02 and BH03, would narrow it more than any choice of method can. Send the spread with the number.

## Check it in Bonsai

Open `GEO-01-boreholes.ifc`. The four boreholes stand as stacks of three cylinders; select one stratum, and *Object Information* shows its class and its predefined type, `SOLID`, with the stratum's description in its **Description**. The boreholes themselves are in the Outliner, each with its three strata as parts; their **Pset_BoreholeCommon** has the groundwater depth.

To see them with the building, federate the two as you would a consultant's model ([Chapter 66](../part-10-coordination-in-practice/66-federating-in-the-viewer.md)): BH02 stands in the yard over the basement, its alluvium from −4.81 to −3.01, the raft's underside at −3.80 inside it.

![Screenshot 94-02 · BH03's property sets in Bonsai: Pset_BoreholeCommon, GroundwaterDepth 3.1 m below its collar](images/94-02-borehole-psets.png){ width="800" }

## Check your work

| Check | Expected |
| --- | --- |
| `GEO-01-boreholes.ifc` | IFC4X3_ADD2, validates without errors; 4 boreholes, 12 strata |
| BH01's placement | (−2.00, 20.00, −0.39) in project coordinates |
| Collars against the survey | Within 1 cm, except BH03, +0.32 m |
| Under the raft | Alluvial clay at BH01, BH02 and BH04, gravel 0.5–1.0 m below; water about 0.6 m above |
| Clay under the raft | About 690 m³, up to 1.27 m deep, with BH03 corrected; 664 m³ without |

## Common problems

**An estimate between boreholes looks too precise.**
: It's only as good as the number of holes and how far apart they are. Give the boreholes it rests on, and round the result.

**The boreholes are hundreds of kilometres away.**
: Their map coordinates went into the model unconverted. Convert eastings, northings and heights to project coordinates with the project's map conversion, as `enh2xyz` does.

**The boreholes stand 105 m above the building.**
: The ground levels are heights above sea level, and the project's ±0.00 is 107.50 m above it. The conversion subtracts the map conversion's orthogonal height.

**A borehole's strata overlap or leave gaps.**
: The AGS file's tops and bases don't meet. That's the investigation's data: report it, don't fix it silently in the model.

**`csv` reads the AGS file's DATA lines as one column.**
: The file isn't comma-separated with quoted fields, or has a byte-order mark. Open it with `encoding="utf-8-sig"`.

## Checkpoint

`project/harbour-geo/GEO-01-boreholes.ifc`, from `project/harbour-geo/survey/RHQ-SI-boreholes.ags`; the check, `project/harbour-geo/founding.py`; the estimate, `replacement.py`; the section, `section_figure.py`; and for QGIS, `gis/to_gis.py`, its two CSV files and `gis/qgis_interpolate.py`.

## Next

[Chapter 95](95-large-models.md) deals with models far bigger than any here.

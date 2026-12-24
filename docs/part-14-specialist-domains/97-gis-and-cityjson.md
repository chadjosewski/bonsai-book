---
shots:
- id: 97-01
  file: images/97-01-context-map.svg
  kind: diagram
  status: manual
  note: project/harbour/gis/map_figure.py, on RHQ-context.geojson
- id: 97-02
  file: images/97-02-qgis-layout.png
  kind: diagram
  status: manual
  note: project/harbour/gis/qgis_map.py, run with QGIS 4.2.3's python-qgis.bat; RHQ-map-layout.png
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [116 · The coordinate agreement and survey acceptance](../v1-5-part-15/116.md) · [121 · QGIS, GeoPackage and GeoJSON](../v1-5-part-15/121.md) · [123 · CityJSON in both directions](../v1-5-part-15/123.md).

# 97. GIS integration and CityJSON

--8<-- "tested-on.md"

A city sees the Rheinhafen Quarter as a few shapes on a map: two building outlines with heights, a new road, some boreholes. Those shapes live in a **GIS**, a geographic information system, where the planning office, the utilities and the city's 3D model keep everything they know about the place. [Chapter 41.1](../part-6-model-to-site/41-interoperability/1-cityjson.md) brought the neighbours in from the city's CityJSON model. This chapter goes the other way: it checks that the models are where they claim to be on the Earth, and hands the project to GIS as a file any GIS reads. By the end you'll have checked the georeferencing against the map projection itself, made `RHQ-context.geojson` with the buildings, the road and the boreholes, and turned the buildings into blocks for the city's 3D model.

## Concepts

### Four kinds of coordinate

| | What it is | The Rheinhafen Quarter |
| --- | --- | --- |
| **Project** | The model's own metres, with an origin and axes the design team chose | Grid A/1 at (0, 0, 0); +x along the street |
| **Projected (map)** | A flat map grid of a region | ETRS89 / UTM zone 32N, EPSG:25832: eastings and northings in metres |
| **Geographic** | Latitude and longitude on the ellipsoid | WGS84 (EPSG:4326), what web maps and GeoJSON use |
| **Height** | Height above a vertical datum | DHHN2016 (NHN): ±0.00 is 107.50 m |

`IfcMapConversion` links the first two: where the project's origin is on the map (**Eastings**, **Northings**, **OrthogonalHeight**), which way the project's x axis points on it (**XAxisAbscissa**, **XAxisOrdinate**), and a **Scale**. `IfcProjectedCRS` names the map: here `EPSG:25832`. A library such as pyproj does the rest, from map to geographic coordinates.

### Three norths

**Grid north** is up on the map grid. **True north** is towards the pole. On a UTM map they differ by the **meridian convergence**, which grows with the distance from the zone's central meridian, 9° E for zone 32. A building's sun studies need true north; its position on the map needs grid north. The model records both, and they should differ by exactly the convergence.

### Scale

A projected map isn't exact: a metre on the ground is slightly more or less than a metre on the grid, by the projection's **scale factor**. On UTM it's 0.9996 at the central meridian, rising to just over 1 at the zone's edges. Most building projects keep the map conversion's **Scale** at 1.0 and accept the difference over the site's size. That's a choice to make with the surveyor, knowing its size.

## Check the georeferencing

The architecture model's georeferencing was set up in [Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md). Check it against the projection itself, with IfcOpenShell's geolocation helpers and pyproj (`pip install pyproj`), [`gis/check_georef.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/gis/check_georef.py):

```python
import sys

import pyproj

import ifcopenshell
import ifcopenshell.util.geolocation as G

model = ifcopenshell.open(sys.argv[1])
conversion = model.by_type("IfcMapConversion")[0]
crs = conversion.TargetCRS.Name
e, n, h = G.auto_xyz2enh(model, 0.0, 0.0, 0.0)
lon, lat = pyproj.Transformer.from_crs(crs, "EPSG:4326", always_xy=True).transform(e, n)
factors = pyproj.Proj(crs).get_factors(lon, lat)
grid, true = G.get_grid_north(model), G.get_true_north(model)
print(f"Project origin: {e:.2f} E, {n:.2f} N, {h:.2f} m in {crs}; {lat:.6f}° N, {lon:.6f}° E")
print(f"Grid north {grid:.2f}° and true north {true:.2f}° from the project's +y: they differ by {grid - true:.2f}°")
print(f"The projection's meridian convergence there: {factors.meridian_convergence:.2f}°")
print(f"Scale factor there: {factors.meridional_scale:.6f}; the model's map conversion: {conversion.Scale or 1.0}")
print(f"Over 100 m, the two differ by {abs(1 - factors.meridional_scale / (conversion.Scale or 1.0)) * 100_000:.0f} mm")
```

```text
$ python check_georef.py ARC-28-sustainability.ifc
Project origin: 451560.00 E, 5429027.50 N, 107.50 m in EPSG:25832; 49.012237° N, 8.337567° E
Grid north 2.30° and true north 1.80° from the project's +y: they differ by 0.50°
The projection's meridian convergence there: -0.50°
Scale factor there: 0.999629; the model's map conversion: 1.0
Over 100 m, the two differ by 37 mm
```

Three checks in one:

- **The origin is where the brief says**: 451,560 E, 5,429,027.5 N, 107.50 m, which is 49.01° N, 8.34° E, on the Südbecken quay of Karlsruhe's Rheinhafen. A swapped easting and northing, or a model left at the default (0, 0), shows up here at once.
- **The two norths differ by the convergence.** The model's grid north and true north are 0.50° apart, and pyproj gives a meridian convergence of 0.50° at that point. Its sign is the projection's convention; the brief's wording, "2.3° east of the map's north and 1.80° east of true north", is the check on the direction.
- **The scale factor is 0.999629, the model's 1.0.** Over 100 m they differ by 37 mm: a distance measured in the model is 37 mm per 100 m longer than the same distance taken from map coordinates. For Building A, 48 m long, that's 18 mm end to end. It doesn't matter for the building, whose dimensions are the model's, but it does for anything set out from map coordinates over a distance, such as the road of [Chapter 93](93-infrastructure-ifc4x3.md). Leave the Scale at 1.0 here, and record the decision and its size, as the survey consultant's to make.

## Hand the project to GIS

**GeoJSON** is the simplest format every GIS reads: a JSON file of features, each a geometry (point, line or polygon) in WGS84 longitude and latitude, with properties. [`gis/to_geojson.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/gis/to_geojson.py) reads three of the project's models and writes one file:

```python
import json

import numpy as np
import pyproj
import shapely
import shapely.geometry
import shapely.ops

import ifcopenshell
import ifcopenshell.api.alignment
import ifcopenshell.geom
import ifcopenshell.ifcopenshell_wrapper as W
import ifcopenshell.util.element as U
import ifcopenshell.util.geolocation as G
import ifcopenshell.util.placement as P

architecture = ifcopenshell.open("ARC-28-sustainability.ifc")
road = ifcopenshell.open("RD-01-road.ifc")
boreholes = ifcopenshell.open("GEO-01-boreholes.ifc")
to_wgs84 = pyproj.Transformer.from_crs("EPSG:25832", "EPSG:4326", always_xy=True)
settings = ifcopenshell.geom.settings()
settings.set("use-world-coords", True)


def lon_lat(model, x, y, z=0.0):
    """Project coordinates to longitude and latitude, through the model's map conversion and EPSG:25832."""
    e, n, _ = G.auto_xyz2enh(model, x, y, z)
    return to_wgs84.transform(e, n)


def footprint(building):
    """The plan outline of a building above ground: its walls, curtain walls, roofs and roof slabs
    (not the floor slabs, which on Building A include the yard's podium), with the holes filled. The
    bridge to the warehouse is left out: it's in Building A's level 1, but an LoD1 block made from a
    footprint that includes it would stand the bridge 25 m tall."""
    triangles, top = [], 0.0
    for storey in U.get_decomposition(building, is_recursive=False):
        if not storey.is_a("IfcBuildingStorey") or storey.Elevation < 0:
            continue
        for element in U.get_decomposition(storey):
            roof_slab = element.is_a("IfcSlab") and U.get_predefined_type(element) == "ROOF"
            if not (element.is_a() in ("IfcWall", "IfcPlate", "IfcMember", "IfcCovering") or roof_slab) or not element.Representation:
                continue
            if (element.Name or "").startswith("Bridge "):
                continue
            geometry = ifcopenshell.geom.create_shape(settings, element).geometry
            verts = np.array(geometry.verts).reshape(-1, 3)
            top = max(top, verts[:, 2].max())
            for face in np.array(geometry.faces).reshape(-1, 3):
                triangle = shapely.geometry.Polygon(verts[face][:, :2])
                if triangle.area > 1e-6:
                    triangles.append(triangle)
    outline = shapely.ops.unary_union(triangles).buffer(0.01).buffer(-0.01)
    if outline.geom_type == "MultiPolygon":
        outline = max(outline.geoms, key=lambda g: g.area)
    return shapely.geometry.Polygon(outline.exterior), top


features = []
for building in architecture.by_type("IfcBuilding"):
    outline, top = footprint(building)
    ring = [lon_lat(architecture, x, y) for x, y in outline.exterior.coords]
    features.append({"type": "Feature", "geometry": {"type": "Polygon", "coordinates": [ring]},
                     "properties": {"name": building.Name, "kind": "building", "area_m2": round(outline.area, 1),
                                    "height_m": round(float(top), 2), "ifc": building.GlobalId}})

alignment = road.by_type("IfcAlignment")[0]
curve_settings = ifcopenshell.geom.settings()
curve_settings.set("dimensionality", W.CURVES_SURFACES_AND_SOLIDS)
points = np.array(ifcopenshell.geom.create_shape(curve_settings, ifcopenshell.api.alignment.get_curve(alignment)).verts).reshape(-1, 3)
features.append({"type": "Feature", "geometry": {"type": "LineString",
                 "coordinates": [lon_lat(road, x, y, z) for x, y, z in points[::10]] + [lon_lat(road, *points[-1])]},
                 "properties": {"name": alignment.Name, "kind": "road centreline", "ifc": alignment.GlobalId}})

for borehole in boreholes.by_type("IfcBorehole"):
    x, y, z = P.get_local_placement(borehole.ObjectPlacement)[:3, 3]
    features.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": lon_lat(boreholes, x, y)},
                     "properties": {"name": borehole.Name, "kind": "borehole", "ground_level_nhn": round(float(z) + 107.5, 2),
                                    "groundwater_depth_m": U.get_pset(borehole, "Pset_BoreholeCommon", "GroundwaterDepth")}})

with open("RHQ-context.geojson", "w", encoding="utf-8") as stream:
    json.dump({"type": "FeatureCollection", "features": features}, stream, indent=1)
```

```text
building Building A Polygon {'area_m2': 806.4, 'height_m': 25.03}
building Building B Polygon {'area_m2': 549.2, 'height_m': 11.68}
road centreline Hafenstraße extension LineString {}
borehole BH01 Point {}
…
```

Each model converts its own coordinates through its own map conversion, so the road from the IFC4X3 file and the boreholes from theirs land on the same map as the buildings, without the script knowing anything about where they are.

The building outline comes from the shapes of the walls, curtain wall, roofs and roof coverings above ground, joined in plan, with any holes filled. The floor slabs are left out on purpose: Building A's ground floor slab includes the yard's podium over the basement, which isn't the building's footprint. So is the bridge to the warehouse: it's modelled in Building A's level 1, but a link 9 m long and 4.5 m above the yard isn't part of either building's outline, and the LoD1 block below would stand it the full height of Building A. A city model that needs the bridge carries it as a building part of its own. The result is 806.4 m², exactly Building A's 48.0 × 16.8 m. Building B's 549.2 m² includes the lean-to shed and the roofs' overhangs. That's what a GIS footprint should be: what you'd see from above.

!!! warning "What the outline leaves out, on purpose"
    The script makes each building one polygon with one height, and that loses things a city's model may want. It fills holes, so a courtyard becomes roof. If the shapes join into more than one piece, a detached wing, it keeps the largest and drops the rest. And `height_m` is the top of the building above the project's zero, not its height above its base: a building standing on a podium at +3 m with its top at +12 m is 9 m tall, but would be written as 12. Keep the base, the top and the datum as three values when they differ, and say which datum (here the project's zero, 107.5 m above sea level in DHHN2016, the figure the boreholes add). Test the script on a second site with a courtyard, a detached wing and a raised podium before trusting it on one.

Drawn on the map grid by [`gis/map_figure.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/gis/map_figure.py), which turns the GeoJSON's longitudes and latitudes back to eastings and northings, it's the project as the city will see it:

![Diagram 97-01 · RHQ-context.geojson on the EPSG:25832 grid: the two buildings with their heights, the road's centreline and the four boreholes](images/97-01-context-map.svg)

The buildings sit turned 2.3° on the grid, as the project's grid north says they should, and the boreholes and the road, from two other models, land where they belong around them.

Drag `RHQ-context.geojson` into a GIS such as QGIS, over a background map, and the buildings, the road and the boreholes appear where they'll be. A planning office can measure from them, a utility can check its pipes against them, and the city can put the outlines and heights into its own models.

### Check the hand-off

A file that's left the project should be checked from the other side, the way its reader will use it. [`gis/check_geojson.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/gis/check_geojson.py) reads the GeoJSON's outlines, turns them from WGS84 back to EPSG:25832, then back through the architecture model's map conversion into project coordinates:

```python
for lon, lat in feature["geometry"]["coordinates"][0]:
    e, n = to_map.transform(lon, lat)
    x, y, _ = G.auto_enh2xyz(model, e, n, 107.5)          # back through the model's map conversion
    ring.append((x, y))
```

```text
$ python check_geojson.py RHQ-context.geojson ARC-28-sustainability.ifc
Building A: x -0.000 to 48.000, y -0.000 to 16.800, 806.4 m²
Building B: x 56.700 to 89.300, y -0.418 to 19.704, 549.2 m²
```

Building A comes back on grid A/1 at (0, 0), 48.000 by 16.800 m, to the millimetre. The round trip uses the same map conversion both ways, so it can't catch a wrong conversion: [Check the georeferencing](#check-the-georeferencing) does that, against the projection. What it catches is everything between: a swapped longitude and latitude, a lost precision when the coordinates were written, a script that converted one model's coordinates through another's conversion.

### Open it in QGIS

The person at the other end opens the file in a GIS, and QGIS is the one most offices have. Doing the same yourself is the real test of a hand-off: it shows what they'll see, and it answers questions a script that only reads the GeoJSON back can't.

**By hand.** In QGIS, set the project's CRS first: *Project › Properties › CRS*, `EPSG:25832`. Then:

1. *Layer › Add Layer › Add Vector Layer*, and choose `RHQ-context.geojson`. QGIS reads it as WGS84, as GeoJSON always is, and reprojects it on the fly. The buildings, the road and the boreholes come in as three layers, one per geometry type.
2. *Layer › Add Layer › Add Delimited Text Layer*, and choose the surveyor's `RHQ-VMW-ZZ-ZZ-SU-SIT-0001.csv`. Set **X field** to `Easting`, **Y field** to `Northing` and the **Geometry CRS** to `EPSG:25832`, the survey's own. Its 247 points land among the buildings.
3. Style and label to taste, and in *Layer Properties › Source* give the survey layer the filter `"Code" = 'GR'`, to keep only the ground points.
4. *Project › New Print Layout*: add the map, a legend, a scale bar and a north arrow, and export it.

**By script.** QGIS comes with its own Python, and everything in its interface is in its API. [`gis/qgis_map.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/gis/qgis_map.py) does the four steps above and three checks, without opening QGIS. On Windows, run it with the Python that comes with QGIS, `python-qgis.bat` in QGIS's `bin` folder:

```text
> "C:\Program Files\QGIS 4.2.3\bin\python-qgis.bat" qgis_map.py RHQ-context.geojson RHQ-VMW-ZZ-ZZ-SU-SIT-0001.csv out
Areas: model, grid, ellipsoid
  Building A     806.4    806.40    807.00 m²
  Building B     549.2    549.20    549.61 m²
Boreholes against the nearest ground point
  BH01  collar 107.11  point 1011 at  3.1 m: 107.05  (+0.06)
  BH02  collar 106.99  point 1066 at  1.6 m: 106.97  (+0.02)
  BH03  collar 107.63  point 1126 at  0.9 m: 107.32  (+0.31)
  BH04  collar 107.09  point 1190 at  2.8 m: 107.05  (+0.04)
rendered out\RHQ-map.png
layout out\RHQ-map-layout.png at 1:1,500
written out\RHQ-context.gpkg
```

It took 24 seconds, most of it QGIS starting. The heart of it is three calls: a layer per source, a filter by kind on the GeoJSON, and a delimited-text layer for the survey:

```python
layer = QgsVectorLayer(f"{geojson}|subset=\"kind\" = '{kind}'", name, "ogr")
uri = (f"file:///{survey_csv}?delimiter=,&xField=Easting&yField=Northing&crs=EPSG:25832")
survey = QgsVectorLayer(uri, "Survey points", "delimitedtext")
```

![Figure 97-02 · The print layout the script exports: the two buildings, turned 2.3° off grid north, the road's curve to the north, the four boreholes, and the surveyor's ground points shaded by level, at 1:1,500](images/97-02-qgis-layout.png){ width="900" }

**What the three checks say.**

- **Area on the grid, area on the ground.** QGIS measures Building A at 806.40 m² on the EPSG:25832 grid, exactly the model's 806.4: the GeoJSON's round trip through WGS84 lost nothing. Measured on the ellipsoid, as *Project › Properties › General › Measurements* does with GRS 80 set, it's 807.00 m². The difference, 0.6 m² or 0.074 %, is the projection's scale factor squared: 1 ÷ 0.999629². Areas in the GIS are bigger than the model's, by that much, here. Neither is wrong; they're different questions, and a planning authority that measures plot coverage in its GIS should know which one it's comparing with the drawings.
- **The boreholes against the survey.** QGIS's spatial index finds each borehole's nearest ground point. Three collars agree with the surveyor's levels within 6 cm, at points 1.6 to 3.1 m away. BH03 is 0.31 m higher than a point 0.9 m from it: the same error [Chapter 94](94-geotechnics-and-site.md#checking-it-against-the-survey-and-the-basement) found from the surveyor's terrain model. Two methods, two programs, one answer, which is what makes it worth a phone call to the investigation's contractor.
- **The north arrow.** The layout's arrow points to grid north, and the buildings sit turned 2.3° from it, as the project's map conversion says they should. A building drawn square to the page in a GIS is a sign something dropped the rotation.

**The GeoPackage.** The script also writes `RHQ-context.gpkg`, one file with a table per layer: `buildings` (2), `road` (1), `boreholes` (4) and `survey_points` (212, the ground points), all in EPSG:25832. A GeoPackage is a SQLite database with a standard layout, and it's what a GIS office prefers to receive: one file, any number of layers, in the project's own CRS, with no reprojection to WGS84 and back. Send GeoJSON to the web and GeoPackage to the GIS.

**The QGIS project.** Finally, `RHQ-context.qgz` saves the layers with their styles and labels, so whoever opens it sees what the layout shows. Its paths point at the files you gave the script: keep them beside it.

## LoD1 for the city's 3D model

CityJSON is the city's 3D model format, and [Chapter 41.1](../part-6-model-to-site/41-interoperability/1-cityjson.md) reads it into Bonsai. Bonsai 0.9 has no way to write it from IFC. For the city's simplest level of detail, **LoD1**, it doesn't need one: an LoD1 building is a block, its footprint extruded to its height, and the GeoJSON already has both.

[`gis/to_cityjson.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/gis/to_cityjson.py) makes each building a closed solid in EPSG:25832, with heights above NHN:

```python
ring = [to_map.transform(lon, lat) for lon, lat in feature["geometry"]["coordinates"][0]]
outline = shapely.geometry.Polygon(ring).simplify(0.005)
outline = shapely.geometry.polygon.orient(outline, 1.0)
points = list(outline.exterior.coords)[:-1]
top = GROUND + feature["properties"]["height_m"]
low = [vertex(x, y, GROUND) for x, y in points]
high = [vertex(x, y, top) for x, y in points]
n = len(points)
shell = [[low[::-1]], [high]]                                                       # floor seen from below, roof from above
shell += [[[low[i], low[(i + 1) % n], high[(i + 1) % n], high[i]]] for i in range(n)]
```

Three details matter, because a city's validator checks them:

- **Every face points outwards.** CityJSON wants each face's points anticlockwise seen from outside the solid. `orient` turns the outline anticlockwise seen from above, which is right for the roof. The floor is seen from below, so its points go the other way round. Each wall runs from one floor corner to the next, then up.
- **No points in line.** The outline from the model's shapes has extra points along straight edges, where triangles met. `simplify(0.005)` drops any point within 5 mm of the line between its neighbours, so Building A is 6 faces, not 17.
- **Integer coordinates.** CityJSON stores vertices as integers with a scale and an offset. The script stores millimetres from the lowest corner and gives the scale (0.001) and offset in the file's `transform`.

```text
$ python to_cityjson.py RHQ-context.geojson RHQ-LoD1.city.json
Building A: 806.4 m², 25.03 m, 6 faces
Building B: 549.2 m², 11.68 m, 12 faces
```

The file is 5.7 kB. To check it, it was read back with the same two libraries Bonsai's CityJSON import uses, cjio and ifccityjson, in a Blender with Bonsai 0.9, and converted to IFC:

```text
['CityJSON version = 2.0', 'EPSG = 25832', '|-- Building (2)', 'materials = False', 'textures = False']
IFC Building A True
IFC Building B True
```

cjio reads it as CityJSON 2.0 in EPSG:25832 with two buildings, and ifccityjson makes each an `IfcBuilding` with a shape. cjio's own `validate` needs a validator library, `cjvalpy`, that Bonsai doesn't bundle. If the city asks for a validated file, run it through the CityJSON project's validator, **cjval**, or ask the city to check it on import.

The heights are each building's highest point above ±0.00, so Building A's block includes its roof plant and parapets. LoD1 has no roofs and no storeys: it's what a city uses for shadows, views and wind. For more, LoD2 with roof shapes, ask the city what they import before writing anything.

## Check your work

| Check | Expected |
| --- | --- |
| Project origin | 451,560.00 E, 5,429,027.50 N, 107.50 m; 49.012237° N, 8.337567° E |
| Norths | 0.50° apart, the meridian convergence |
| Scale | Projection 0.999629, model 1.0: 37 mm per 100 m, recorded |
| `RHQ-context.geojson` | Two building polygons (806.4 and 549.2 m²), one road line, four borehole points |
| Back in project coordinates | Building A 0 to 48.000 by 0 to 16.800 m |
| In QGIS | Building A 806.40 m² on the grid, 807.00 on the ellipsoid; BH03 0.31 m above its nearest ground point; the other boreholes within 6 cm |
| `RHQ-context.gpkg` | Four layers in EPSG:25832: 2 buildings, 1 road, 4 boreholes, 212 ground points |
| `RHQ-LoD1.city.json` | Two LoD1 buildings, 6 and 12 faces, 25.03 and 11.68 m tall, in EPSG:25832 |

## Common problems

**The buildings are in the sea off West Africa.**
: Latitude 0, longitude 0: the coordinates were written without converting them, or the map conversion is empty. Check the model has an `IfcMapConversion`, and convert with it.

**Everything is in the right place but turned.**
: XAxisAbscissa and XAxisOrdinate are swapped, or the angle's sign is wrong. Check one corner against a map.

**The GIS says the GeoJSON's coordinates are invalid.**
: GeoJSON is longitude first, then latitude, always in WGS84. With pyproj, pass `always_xy=True` so the order doesn't depend on the CRS's definition.

**The city's validator says faces point inwards.**
: The floor and roof go opposite ways round: anticlockwise seen from outside. Orient the outline first, then reverse it for the floor.

**cjio's `validate` stops with `name 'cjvalpy' is not defined`.**
: The validator library isn't installed with Bonsai's copy of cjio. Validate with cjval instead.

**The outline has spikes or slivers.**
: Triangles that only touch along an edge leave hairline gaps when they're joined. Grow the union by a centimetre and shrink it back, as the script does.

## Checkpoint

No model changes. `project/harbour/gis/check_georef.py`, `to_geojson.py`, `check_geojson.py`, `to_cityjson.py`, `map_figure.py` and `qgis_map.py`. The GeoJSON and CityJSON files are made from the models when needed, not committed.

## Next

Part 15 turns to running BIM in a practice, starting with [Chapter 98](../part-15-running-bim-in-a-practice/98-bim-execution-plan.md), a BIM execution plan on open standards.

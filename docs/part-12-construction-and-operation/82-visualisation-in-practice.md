---
shots:
- id: 82-01
  file: images/82-01-across-the-basin.jpg
  kind: render
  size: [1920, 1080]
  status: manual
  note: project/visual/context/site_views.py, view 01 in views.json, Cycles 48 samples
- id: 82-02
  file: images/82-02-aerial-from-the-north-east.jpg
  kind: render
  size: [1920, 1080]
  status: manual
  note: project/visual/context/site_views.py, view 02 in views.json
- id: 82-03
  file: images/82-03-from-the-street.jpg
  kind: render
  size: [1920, 1080]
  status: manual
  note: project/visual/context/site_views.py, view 03 in views.json
- id: 82-04
  file: images/82-04-shadow-study.jpg
  kind: render
  status: manual
  note: project/visual/context/site_views.py with shadow-study.json, laid out by shadow_sheet.py
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [143 · Surveyed context, terrain, sun and water](../v1-5-part-18/143.md) · [148 · Camera sets, batch rendering and image review](../v1-5-part-18/148.md).


# 82. Visualisation in practice: site context and batch rendering

--8<-- "tested-on.md"

A render of a building floating in a grey void answers the wrong question. Clients, planners and neighbours want to see the building where it will stand: next to what's there, at the right height above the water, in the light it will get. This chapter puts the Rheinhafen Quarter into its real surroundings at Karlsruhe's Südbecken, from open data: the state's 1 m terrain model, prepared with QGIS's tools, and the buildings and streets from OpenStreetMap. Then it sets the sun for a real date and time and renders a batch of views with one command. The context stays out of the IFC: it's for pictures, and it's rebuilt from its sources whenever they change. By the end you'll have a scripted context pipeline, a sun you can trust, and three views of the quarter from across the basin, from the air and from the street.

## Concepts

### Context is render-only

What surrounds the site isn't part of the design, and nobody should schedule, cost or check it. So it doesn't go in the IFC. It's built in Blender, from its sources, every time the views are rendered, and thrown away afterwards. The exceptions are the things the design depends on: the ground the buildings stand on, as an `IfcGeographicElement` in the site model ([Chapter 94](../part-14-specialist-domains/94-geotechnics-and-site.md)), and the existing trees the brief keeps. Everything else, neighbouring buildings, streets, water and distant terrain, stays render-only.

### Real coordinates make context free

Because the model is georeferenced ([Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md)), any data in the same coordinate system lands in the right place without being fitted by hand. The map conversion turns map coordinates into the model's own: subtract the origin's easting and northing, rotate by the grid's angle, subtract the datum. The scripts below read those numbers from the IFC itself, so if the georeference changes, the context follows.

### The sources, and their licences

| Data | Source | Licence | What you must do |
| --- | --- | --- | --- |
| Terrain, 1 m grid | DGM1 from the LGL, Baden-Württemberg's surveying office, [opengeodata.lgl-bw.de](https://opengeodata.lgl-bw.de) | Datenlizenz Deutschland – Namensnennung 2.0 | Credit "Datenquelle: LGL, www.lgl-bw.de, dl-de/by-2-0", and say that you changed the data |
| Buildings, streets | OpenStreetMap, through the Overpass API | Open Database Licence | Credit "© OpenStreetMap contributors"; share changes to the data itself under the same licence |

Other German states publish their terrain models too, with their own licences; elsewhere, national mapping agencies and the EU's Copernicus DEM are the places to look. The LGL also publishes LoD2 building models with measured heights and roof shapes, which make better context than OpenStreetMap's footprints where they're available.

## Terrain from the DGM1

The DGM1 comes as 2 × 2 km tiles of plain text, one height per square metre: `dgm1_32_451_5428_2_bw.zip` covers eastings 451 to 453 km and northings 5428 to 5430 km. The window round the site, 1.4 × 1.1 km, takes two tiles, `449_5428` and `451_5428`, and 1 m is more than a render needs at that size.

QGIS comes with GDAL, which does the preparation in three commands. In QGIS itself they're **Raster › Miscellaneous › Build Virtual Raster**, **Raster › Projections › Warp (Reproject)** with a clip extent and a 2 m resolution, and **Raster › Conversion › Translate** to the ASCII grid format:

```
gdalbuildvrt -a_srs EPSG:25832 -input_file_list tiles.txt dgm1.vrt
gdalwarp -te 450900 5428600 452300 5429700 -tr 2 2 -r average dgm1.vrt RHQ-DGM1-2m.tif
gdal_translate -of AAIGrid RHQ-DGM1-2m.tif RHQ-DGM1-2m.asc
```

The ASCII grid is 700 × 550 heights after a six-line header, which Blender's Python reads without any GIS library. Compressed, it's 0.8 MB: [`project/visual/context/data/RHQ-DGM1-2m.asc.gz`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/visual/context/data).

Use the site model for surveyed levels. The project zero is 107.50 m NHN. The render uses the brief’s nominal 0.80 m fall, which puts the illustrative quay edge at 106.70 m NHN. The [surveyed coping](../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md#levels-one-000-for-both-buildings) is 20 mm lower. All twelve QW points, including 1210, read 106.680 m NHN (−0.820 m). Use those points when checking the model against the survey. Over the basin the DGM holds the water surface at 103.6–103.9 m, flat to a few centimetres. The script uses that to distinguish water from land.

## Buildings and streets from OpenStreetMap

An Overpass query fetches buildings, streets, railways, water and land use in a box round the site as an `.osm` file. [`prepare.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/context/prepare.py) runs outside Blender, with IfcOpenShell and pyproj, and turns it into the model's coordinates using the model's own map conversion:

```python
model = ifcopenshell.open(sys.argv[1])
conversion = model.by_type("IfcMapConversion")[0]
E0, N0, H0 = conversion.Eastings, conversion.Northings, conversion.OrthogonalHeight
a, b = conversion.XAxisAbscissa, conversion.XAxisOrdinate  # the project's x axis, on the map
to_utm = pyproj.Transformer.from_crs(4326, conversion.TargetCRS.Name, always_xy=True)


def to_project(lon, lat):
    e, n = to_utm.transform(lon, lat)
    de, dn = e - E0, n - N0
    return round(a * de + b * dn, 2), round(-b * de + a * dn, 2)
```

Each building keeps its outline and a height: its `height` tag if it has one, otherwise its number of storeys at 3.5 m, otherwise three storeys. Streets keep their centrelines and a width by class. Anything standing on the plot would be left out, because the design replaces it; on this quay there's nothing there. The result, `context.json`, is 456 buildings and 324 streets in 116 kB.

```
$ python prepare.py ../../harbour/ARC-28-sustainability.ifc
456 buildings, 324 roads; datum 107.5 m
```

OpenStreetMap's heights are rough: most of these buildings have no height tag, and a three-storey guess is wrong for a grain silo. For context at a distance it's enough; for a neighbour whose height matters, such as one that shades the site, measure it or use the LoD2 model.

## The scene and the sun

[`site_views.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/context/site_views.py) runs in a background Blender with Bonsai, like Chapter 101's render:

```
blender -b --python site_views.py -- ARC-28-sustainability.ifc views.json renders/
```

It opens the model, hides what isn't built (demolished elements, spaces, openings), and gives the rest a plain look by IFC material from [`site-look.json`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/context/site-look.json). Then it builds the context:

- **The terrain** as one mesh of 385,000 points, made with NumPy and `foreach_set` rather than point by point, which takes seconds instead of minutes. Faces below −3.3 get the water material; faces on the plot are left out, and the plot gets a flat ground just under ±0.00 with a gap where the ramps go down.
- **The buildings** as plain extrusions from the lowest ground under them to their height, in one light grey, so they read as context and not as design.
- **The streets** as flat strips laid on the terrain.

The sun comes from the date, the time and the place. The script uses NOAA's approximation, which is good to a fraction of a degree, and turns the azimuth from true north into the model's directions using the true north the model stores:

```python
when = datetime.datetime.fromisoformat(view["when"])   # e.g. 2027-09-21T16:00+02:00
azimuth, elevation = sun_position(when)
# Azimuth is from true north; the project's +y is TRUE_NORTH degrees east of it.
a = math.radians(azimuth - TRUE_NORTH); e = math.radians(elevation)
towards_sun = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
```

Times carry their UTC offset (`+02:00` in summer, `+01:00` in winter) because Blender's Python on Windows has no time-zone database. Get the true north wrong and every shadow is wrong with it; at 1.80° here it's a small error, but on a site turned 40° it's the difference between a sunny and a shaded terrace.

## A batch of views

The views are data, in [`views.json`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/context/views.json): a name, a date and time, a camera, what it looks at, a lens, and an exposure. Eye-level views keep the camera level and shift the lens instead of tilting, so verticals stay vertical:

```json
{"name": "01-across-the-basin", "when": "2027-06-21T19:30+02:00",
 "camera": [40, 133, 1.3], "target": [46, 20, 1.3], "lens": 35, "shift_y": 0.12, "exposure": -0.8}
```

One run renders all of them, and reports the sun it used for each:

```text
VIEW 01-across-the-basin: sun azimuth 286.2° from true north, elevation 17.2°
VIEW 02-aerial-from-the-north-east: sun azimuth 136.6° from true north, elevation 33.5°
VIEW 03-from-the-street: sun azimuth 102.9° from true north, elevation 42.1°
DONE, model unchanged
```

Three views at 1920 × 1080 and 48 samples took under a minute on the test machine, context included. When the design changes, the same command renders the same views again, from the same places, in the same light: a series of images you can compare, not a new set of guesses.

![The quarter from the north quay, across the Südbecken](images/82-01-across-the-basin.jpg)

*From the opposite quay at 7.30 pm on midsummer's day, when the evening sun comes round far enough to graze the north façades: across 83 m of water, the warehouse and Building A face the basin.*

![The quarter from the air, from the north-east](images/82-02-aerial-from-the-north-east.jpg)

*From the north-east at 11 am in September: the plot on the Südbecken's south quay, the basin in front, Südbeckenstraße behind, and the harbour's sheds and halls round it as OpenStreetMap has them.*

![Building A from the street](images/82-03-from-the-street.jpg)

*From the street at the south-west corner at 10 am in June, with the glass base turning the corner ([Chapter 84](../part-13-programming-bonsai/84-corner-curtain-wall.md)).*

### What the context shows

- **Scale.** Building A's six storeys stand well above the long, low halls round it, as far as OpenStreetMap's guessed heights can tell. Whether that's right is a planning question, and the aerial view is how you ask it.
- **The water.** The quay edge stands 2.8 m above the basin, and the brief's planted strip is all that stands between the yard and that drop. Whether it needs a guard rail is a question for the landscape design; the model doesn't answer it yet.
- **The north light.** From across the basin, the façades the brief turns to the water are in shade for most of the year. That's normal for a north façade, and worth showing the client before the renders that sell the flats are all south-facing.

## A shadow study

A planning application for a six-storey building next to a public quay will be asked where its shadow falls. The answer is a *shadow study*: plans of the site at set dates and times, the equinox and the two solstices, morning, noon and afternoon, so that anyone can see which spaces are in shade, and when.

The scene above already has the sun in the right place for any date and time, so a shadow study is nine more views: plans, looking straight down. [`shadow-study.json`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/context/shadow-study.json) has one per date and time, with `ortho_scale`, which tells `site_views.py` to make the camera orthographic, square to the ground, the project's +y up the image, that many metres wide:

```json
{"name": "shadow-12-21-12", "when": "2027-12-21T12:00+01:00",
 "camera": [46, 5, 400], "ortho_scale": 170, "exposure": -0.3}
```

The file also turns the sky down and the sun up, `"sky": 0.08` and `"sun": 6.0`: a shadow study is about where the shadows fall, and a bright sky lights the shadows until they're hard to see. With the scene's normal sky, the first run's shadows were barely visible. The same command renders them, nine plans at 1000 × 700 and 32 samples in 40 seconds:

```text
blender -b --python site_views.py -- ARC-28-sustainability.ifc shadow-study.json renders/
```

and [`shadow_sheet.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/context/shadow_sheet.py) lays them out as one sheet, dates down, times across:

![Figure 82-04 · The shadow study: the quarter in plan on 21 March, 21 June and 21 December at 9:00, 12:00 and 15:00, local time, the basin at the top. In December, Building A's shadow crosses the yard and the quay at every hour; in June, it stays close to the north façade](images/82-04-shadow-study.jpg){ width="900" }

The renders show where the shade is; a number says how much. [`shadow_reach.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/context/shadow_reach.py) uses the same sun as the renders and works out how far north Building A's shadow reaches from its north façade, from the parapet's top at +22.60. The yard between the façade and the plot's edge on the quay is 26.2 m deep:

```text
$ python shadow_reach.py shadow-study.json
when               azimuth elevation  shadow   north  of the yard's depth
2027-03-21T09:00    119.1°     22.8°   53.8 m   24.7 m  94%
2027-03-21T12:00    168.6°     40.3°   26.6 m   25.9 m  99%
2027-03-21T15:00    224.3°     31.8°   36.4 m   26.8 m  all
2027-06-21T09:00     90.7°     32.4°   35.6 m   -0.7 m  0%
2027-06-21T12:00    138.0°     59.1°   13.5 m    9.7 m  37%
2027-06-21T15:00    223.6°     58.7°   13.8 m   10.3 m  39%
2027-12-21T09:00    134.2°      4.5°  289.1 m  195.1 m  all
2027-12-21T12:00    174.1°     17.4°   72.3 m   71.6 m  all
2027-12-21T15:00    215.7°      9.7°  132.2 m  109.6 m  all
```

Read it with the brief in mind. The yard north of Building A is its residents' outdoor space and the route to the quay:

- **At the equinoxes, the yard is in Building A's shadow all day**, to 94 % of its depth at 9:00 and to the plot's edge by 15:00. **In December** the shadow falls across the quay and onto the water at every hour studied. Between those dates it's somewhere in between: add dates to the study to find where.
- **In June, most of the yard is in sun from mid-morning.** At 9:00 the sun is due east and the shadow falls west, along the façade, not across the yard; at noon and at 15:00 it reaches 10 m, under 40 % of the yard's depth.
- **The planted strip along the quay**, at the plot's edge, is in shade at every hour studied in March and December, and in sun at noon in June: plant for that.

None of this is surprising for a yard on the north side of a six-storey building. What the study does is put it in front of the client before the landscape design assumes a sunny terrace, and give the planning authority an answer with dates and times on it. A change to Building A's height is a change to one number in `shadow_reach.py`, and one run of `site_views.py` for the plans.

## Add-ons

[BlenderGIS](https://github.com/domlysz/BlenderGIS) imports DEMs and OpenStreetMap data interactively, with a map to pick the area from. The current version from its repository installs and enables on Blender 5.2.5, and its DEM, ASCII-grid, shapefile and OSM importers are there. Its coordinate systems come from a list in its preferences, which has only EPSG:3857 and EPSG:4326 until you add your own, so add EPSG:25832 there before importing. It's GPL and free. For one-off views it's the quickest route; for views that have to be rendered again after every design change, the scripts above are easier to repeat and to check, and they're what this book uses.

Blosm, another OpenStreetMap importer with more building detail, has a free version, but it's offered through a shop's checkout; this book hasn't tested it.

Two things the scripts above don't make, Blender makes without an add-on. Where OpenStreetMap has no buildings, or a view needs a district that isn't built yet, **Geometry Nodes** can make generic blocks: a grid, split into plots, each plot shrunk to leave streets between and extruded to a random height. For water, the scripts give the basin a flat, slightly glossy material, which is right from across the quay or from the air; for a close view, Blender's built-in **Ocean** modifier makes a moving surface, which needs a water material of its own and a plane cut to the basin's outline.

Neither, nor the context itself, touches the IFC. [`coexist_check.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/context/coexist_check.py) builds the context round `ARC-28-sustainability.ifc` with `site_views.py`, adds a Geometry Nodes block generator and an Ocean surface, renders, saves the IFC from Bonsai and compares it with the original:

```text
CHECK Context procedural blocks: 288 vertices, 180 faces
CHECK Context basin water: 2,500 vertices, 2,401 faces
CHECK entities 49987 -> 49987 ; classes that differ: none
CHECK GlobalIds identical: True
CHECK context leaked into the IFC: none
CHECK reopened in Bonsai: True
```

Bonsai saves only what's in its IFC, so objects it didn't make stay in Blender, whatever made them. Keep them in collections of their own all the same, so you can hide them for drawings.

Trees, cars and people bring a render to life. Take them from libraries whose licences you've read: Blender's own asset bundles, and CC0 libraries such as Poly Haven, need no credit; marketplace assets each carry their own terms. Keep them in their own collection, outside the IFC, as with any other render dressing ([Chapter 101](../part-15-running-bim-in-a-practice/101-concept-images-to-renders.md#props-what-goes-in-the-model-and-what-doesnt)).

## Interiors and animation

Interiors are the same process at a smaller scale, with the camera inside and the light coming through the windows: Chapter 101 renders the market hall from the model and matches it to its concept image. An animation is a batch of views on a path: in Blender, give the camera a **Follow Path** constraint on a curve, animate its offset over the frames, and render the frame range with the same scene. Keep the frame size and samples low for a first pass; a minute at 25 frames per second is 1,500 renders.

## Common problems

**The context is beside the site, or turned.**
: Check the model's map conversion first ([Chapter 97](../part-14-specialist-domains/97-gis-and-cityjson.md)), then the data's coordinate system. OpenStreetMap is in longitude and latitude, EPSG:4326; the DGM is in EPSG:25832.

**The terrain floats above the model, or the model sinks into it.**
: The datum. The DGM's heights are above sea level; the model's are above ±0.00. Subtract the map conversion's `OrthogonalHeight`.

**The water is ground-coloured.**
: The threshold between water and land is wrong for your site. Read heights from the DGM over the water and choose a value between the water and the lowest ground.

**Shadows point the wrong way.**
: The sun's azimuth is from true north. Turn it by the model's true north, not by grid north, and check the time's UTC offset.

**The render is mostly sky or mostly ground.**
: Keep the camera level and shift the lens. Tilting it makes verticals converge and wastes the frame.

## Checkpoint

No model changes. New: `project/visual/context/` with the terrain and OpenStreetMap data, `prepare.py`, `site_views.py`, `site-look.json` and `views.json`; for the shadow study, `shadow-study.json`, `shadow_sheet.py` and `shadow_reach.py`.

## Next

[Part 13](../part-13-programming-bonsai/index.md) opens Bonsai up: IfcOpenShell in depth, and a missing tool built from a function into an extension.

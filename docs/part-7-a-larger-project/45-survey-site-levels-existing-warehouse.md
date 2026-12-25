---
shots:
- id: 45-05
  file: images/45-05-hall-window.jpg
  kind: render
  size: [1080, 810]
  status: manual
  note: scripts/render/render_views.py on RHQ-federated-C01.ifc, look-C01.json and details-C01.json, view hall-window
- id: 45-01
  file: images/45-01-survey-points.svg
  kind: diagram
  status: manual
- id: 45-02
  file: images/45-02-warehouse-survey.svg
  kind: diagram
  status: manual
- id: 45-03
  file: images/45-03-calculator.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-07-interiors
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
    C.tab("PROJECT")
    C.open_panels(["BIM_PT_tab_geometry"], ["BIM_PT_gis", "BIM_PT_gis_calculator", "BIM_PT_tab_geometry"], ["BIM_PT_gis_blender", "BIM_PT_gis_true_north", "BIM_PT_gis_wcs"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    tool.Georeference.get_georeference_props().local_coordinates = "57,0,-0.017"
    C.solo(["BIM_PT_gis"])
    C.pscroll(-3000)
- id: 45-04
  file: images/45-04-survey-roots.png
  kind: diagram
  status: manual
  note: project/harbour/gis/qgis_survey.py, run with QGIS 4.2.3
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [55 · Establishing the common origin and two spatial trees](../v1-5-part-07/055.md) · [61 · Surveying the existing warehouse](../v1-5-part-07/061.md).

# 45. Survey data, site levels and the existing warehouse

--8<-- "tested-on.md"

Keep `ARC-01-setup.ifc` open. Use `SIT-01-survey.ifc` and the surveyor’s points to check the site levels and the position of the warehouse before anyone builds the basement. You should still have both spatial trees and no walls in your architecture file when you finish the survey check.

## Concepts

### What a surveyor delivers

Vermessung Weber, the project's surveyors, delivered two files:

| File | What's in it |
| --- | --- |
| `RHQ-VMW-ZZ-ZZ-SU-SIT-0001.csv` | 247 measured points: number, code, easting, northing, height and a remark |
| `SIT-01-survey.ifc` | The site model: the existing ground as a terrain, the quay wall and the four trees, georeferenced like the architecture model |

The points file is the raw measurement. Each point has a *code* that says what was measured: `GR` for open ground, `KB` for the kerb, `QW` for the quay wall's coping, `BLD` for a building's corner at ground level, `TR` for a tree's trunk. The site model is the surveyor's interpretation of those points: the ground as a surface of triangles between them, and the trees and the quay wall as elements.

The points are in *map coordinates*: eastings and northings in UTM zone 32N, heights above sea level in the German datum (NHN, DHHN2016). The site model has the same map conversion as the architecture model, set up in [Chapter 44](44-multi-building-project-setup.md#georeference-on-the-rotated-grid), so its local coordinates are the project's: A/1 at 0, 0, and ±0.00 at 107.50 m NHN.

![Figure 45-01 · Survey points on the local grid. The quay coping is −0.82 m at 106.68 m NHN.](images/45-01-survey-points.svg){ width="1000" }

### The ground in IFC

IFC4 has no element for the ground itself. Surveyors put it in an `IfcGeographicElement` with predefined type `TERRAIN`, whose body is the triangulated surface, contained in the `IfcSite`. Trees are geographic elements too, with predefined type `USERDEFINED` and **ObjectType** `TREE`, and the surveyor's own property set for their species, girth, crown and height.

`IfcSite` has a footprint and a reference elevation of its own, but don't put the terrain's triangles in the site's geometry: a site with a body becomes awkward to select, hide and replace.

### Levels: one ±0.00 for both buildings

The project's ±0.00 is 107.50 m NHN, the level of the warehouse's ground floor, and Building A's ground floor matches it, so the bridge between them needs only a gentle slope. Everything else on site is measured from it. The survey says the ground falls from the street to the quay:

| Where | Height (NHN) | Level |
| --- | --- | --- |
| Street boundary, in front of A/1 | 107.50 | ±0.00 |
| Warehouse, south-west corner, at the ground | 107.48 | −0.02 |
| Grid D, Building A's north face | 107.16 | −0.34 |
| Basement's north wall, under the yard | 106.89 | −0.61 |
| Quay wall's coping | 106.68 | −0.82 |

Check point 1210 in `RHQ-VMW-ZZ-ZZ-SU-SIT-0001.csv`. The twelve QW points have the same height. Subtract the project zero from 106.680 m to get −0.820 m. The warehouse corner is printed to the nearest centimetre here. Use the full value from point 1233 for the calculator.

So Building A's ground floor at ±0.00 stands at the street's level, and the yard north of it is up to 0.6 m above the old ground. That's fine over the basement, whose roof is the yard, but at its north edge the yard meets the quay strip 0.6 m higher than the trees stand.

### The existing building is modelled as found

The model of the warehouse is the building as the survey found it, before anything is changed: every wall, floor, beam, truss and window that's there today, with each element's **Status** set to `EXISTING`. Chapter 46 marks what's to be demolished, rather than deleting it, so the demolition drawings can show it.

Model it to the survey's accuracy and no further. The survey gives the walls' thicknesses, the bays, the heights and the windows. It doesn't give the beams' exact section, which the 1928 drawings call "I 30", so the model uses 150 × 300 mm and says so in the type's description, until the engineer opens a floor and measures one.

## Check the survey against the project

If you’re starting at the survey check, open `ARC-01-setup.ifc`. Keep both buildings at the agreed origin. Use the calculator before moving anything.

### A point from the file

Open `RHQ-VMW-ZZ-ZZ-SU-SIT-0001.csv` in a spreadsheet. Point 1233, code `BLD`, is the warehouse's south-west corner, which the brief puts at x = 57.0, y = 0.0 on the project's grid.

1. In *Project Overview › Geometry › Georeferencing*, open the **Georeferencing Calculator**, as in [Chapter 44](44-multi-building-project-setup.md#check-it-with-the-calculator).
2. Type the local coordinates `57`, `0`, and `-0.017` for the height.
3. Check the map coordinates against the file: easting 451 616.954, northing 5 429 025.212, height 107.483.

![Screenshot 45-03 · The Georeferencing panel with its calculator: the map conversion above, and in the calculator local 57, 0, −0.017 giving 451 616.954, 5 429 025.212, 107.483: the survey's point 1233](images/45-03-calculator.png){ width="800" }

If they agree to the millimetre, the survey and the project share one coordinate system. If they're out by a round number, such as exactly 100 m, someone has used a different false origin; if they're out by an angle, the grid's 2.3° has been applied twice or not at all. Either way, stop and ask the surveyor before you use the survey.

### Link the site model

1. In *Project Overview › Links*, click **Link IFC**, choose `SIT-01-survey.ifc`, leave the options as they are, and click **Link IFC**.
2. Press ++home++ in the Viewport.

The ground spans both building footprints. Look for the four trees on the quay strip and the quay wall along the north edge. Check the warehouse corner against the point you just converted.

Turn on **wireframe** for the link (the cube icon in its row) while you work, so the ground doesn't hide the floors.

### Read the levels and the trees

Choose the **Explore Tool** and right-click the ground or a tree. The Links panel shows what it is: `Existing ground`, an `IfcGeographicElement` with predefined type `TERRAIN`, or `Plane tree 1`, with **VMW_Tree**: *Platanus x hispanica*, girth 0.95 m, crown 9.3 m, height 14.0 m, **Protected** true.

The trees are protected, and so are their roots. The usual root protection area is the crown's spread plus 1.5 m all round. Check it against the basement:

| Tree | Trunk at | Crown | Root protection reaches south to | Basement or ramp cut north wall at y = 32.0 |
| --- | --- | --- | --- | --- |
| 1 | x 10, y 38.5 | 9.3 m | y = 32.35 | Clear, by 0.35 m |
| 2 | x 30, y 38.5 | 10.2 m | y = 31.9 | 0.1 m inside the area |
| 3 | x 64, y 38.5 | 12.0 m | y = 31.0 | 1.0 m inside the area, over the ramp cut |
| 4 | x 82, y 38.5 | 8.6 m | y = 32.7 | Clear; only the driveway's paving is inside it |

The basement's north wall just touches the root protection area of tree 2, and the ramp cut reaches 1.0 m into tree 3's. Tree 1 is clear by 0.35 m, less than the working space an excavation needs. The brief keeps all four, so the dig along there has to protect the roots: hand digging, a root curtain, no machines or stored material inside the areas. That goes to the arborist before the design goes further. Finding it now, from the survey, is why you link the survey first.

### The same check in QGIS

This optional check uses the dig geometry that the basement lesson adds. Keep your ARC-01 open. Run the script below against the separate supplied `ARC-02-basement.ifc`, or return after completing the basement.

The table above is arithmetic on the project's grid, and it's easy to get wrong: the crowns are diameters, the dig has two parts and the grid is turned 2.3° from the map. QGIS will do it in map coordinates, from the surveyor's file as delivered, and draw it for the arborist.

Two scripts in `project/harbour/gis/`. [`dig_to_gis.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/gis/dig_to_gis.py) takes the basement's raft and the ramp cut's walls from the architecture model and writes their footprints as map polygons, through the model's map conversion; [`qgis_survey.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/gis/qgis_survey.py) does the rest, headless with QGIS 4.2.3:

```text
$ python dig_to_gis.py ../ARC-02-basement.ifc dig.csv
Basement  x   0.00 to  48.00, y  0.00 to 32.00
Ramp cut  x  48.00 to  67.08, y 20.60 to 32.00
$ python-qgis qgis_survey.py ../survey/RHQ-VMW-ZZ-ZZ-SU-SIT-0001.csv dig.csv out
247 points; dig: Basement, Ramp cut
ground from 243 points: 106.68 to 107.52 m NHN
  tree at point 1240: surveyed 106.789, surface 106.787, +0.002 m
  tree at point 1241: surveyed 106.770, surface 106.769, +0.001 m
  tree at point 1242: surveyed 106.785, surface 106.785, +0.000 m
  tree at point 1243: surveyed 106.768, surface 106.771, -0.003 m
tree  crown  radius  inside the dig  reaches in  nearest
   1    9.3    6.15          0.0 m²     0.00 m   clear
   2   10.2    6.60          0.2 m²     0.10 m   Basement
   3   12.0    7.50          4.9 m²     1.00 m   Ramp cut
   4    8.6    5.80          0.0 m²     0.00 m   clear
drew out\survey-roots.png at 1:600
```

What it does, step by step:

1. **Loads the points file as it came**, a delimited text layer with `Easting` and `Northing` as x and y and EPSG:25832. The footprints load the same way, from a `wkt` column.
2. **Makes the ground** with *TIN interpolation* through the 243 points on the ground: `GR`, `KB`, `QW` and `BLD`, not the trees, whose heights are at the trunk. The surveyor's site model is also a TIN of the same points, so the two should agree, and the four trunk heights, read off the surface, are within 3 mm of what was measured. Contours every 0.1 m come from GDAL's *Contour* on the result.
3. **Draws the root protection areas.** The crown is in each tree's remark, `crown 9.3 m`; a regular expression reads it, and each trunk is buffered by half the crown plus 1.5 m.
4. **Measures them against the dig.** For each area, the part that falls inside the basement and the ramp cut, and how far it reaches in: the radius minus the trunk's distance from the dig.

The reach agrees with the table to the centimetre, which is the point of doing it twice. The areas are new: 0.2 m² of tree 2's root zone and 4.9 m² of tree 3's is where the excavation goes. That's the number the arborist needs to say whether a root curtain will do or the wall has to move, and it came from the survey and the model, not from a sketch.

![Diagram 45-04 · The site at 1:600: the ground's 0.1 m contours falling from 107.5 at the street to 106.7 at the quay, the survey's ground points, the basement and the ramp cut in red, and the four trees' root protection areas in blue, tree 3's overlapping the ramp cut's north edge and tree 2's touching the basement](images/45-04-survey-roots.png){ width="900" }

The map is a print layout ([Chapter 97](../part-14-specialist-domains/97-gis-and-cityjson.md#open-it-in-qgis) builds one step by step). The ground surface is drawn faint under the contours: its grey ramp needs no key, since the contours carry the levels.

## Model the warehouse as found

!!! abstract "Open this file now"
    **Start:** `ARC-07-interiors.ifc` with Building A complete. Use **Save IFC Project As** to create your working `ARC-08-warehouse-existing.ifc`. Link `SIT-01-survey.ifc` if it is absent and repeat the [survey check](#check-the-survey-against-the-project) at point 1233.

    **At the end:** `ARC-08-warehouse-existing.ifc` includes Building A, the existing warehouse and the shed. Keep a clean copy for phasing.

    Follow the [Part 7 project sequence](../v1-5-part-07/index.md#project-sequence) or check the [model history](../appendices/model-history.md).

![Figure 45-02 · The measured survey of the warehouse](images/45-02-warehouse-survey.svg){ width="900" }

The warehouse stands at x = 57 to 89 and y = 0 to 14. Building B's storeys are **Market hall** (±0.00) and **Gallery** (+4.20). Everything below goes in those two.

### The types

The template has `MW-510` and `MW-380` for the brick. Make the others by duplicating a type in the Type Manager and changing its layer or profile, as in [Chapter 15](../part-3-building-elements/15-slabs-and-floors.md#give-the-type-its-layer) and [Chapter 17](../part-3-building-elements/17-columns-and-beams.md#give-the-column-type-its-profile-and-material). The warehouse needs three new materials. In *Geometry and Materials › Materials*, add *Timber*, *Steel* and *Clay tiles*.

| Type | Duplicate | Change to |
| --- | --- | --- |
| `MW-240` | `MW-380` | One layer, *Brick*, 0.24 m. Existing cross walls and the shed |
| `GS-150` | `SL-250` | *Concrete*, 0.15 m. The existing ground slab |
| `TF-250` | `SL-250` | *Timber*, 0.25 m. The existing first floor |
| `RT-60` | `RS-280` | *Clay tiles*, 0.06 m. The existing roof |
| `CS-20` | `RS-280` | *Steel*, 0.02 m. The shed's corrugated roof |
| `SB-150x300` | `TB-600x900` | Profile 0.15 × 0.30, *Steel*. Description: "Existing steel beam, I 30 in the 1928 drawings, section to be verified" |
| `CI-200` | `CO-400` | Profile 0.20 × 0.20, *Steel*. Existing cast-iron column |
| `TM-100x250` | `MU-60x200` | Profile 0.10 × 0.25, *Timber*, predefined type `MEMBER`. Existing truss member |
| `D-EX-360-315` | [Custom loading pair](../part-3-building-elements/18-openings-doors-windows.md#fit-a-glazed-pair-under-a-loading-arch) | Boarded timber with iron straps |
| `W-EX-160-280`, `W-EX-160-300` | Custom arched types from Chapter 18 | Original steel windows, 1.60 m span, 0.80 m rise. Heights to the crown are 2.80 m downstairs and 3.00 m upstairs. |

### The walls

1. Set the default container to **Market hall**. Click the **Wall Tool**, choose **MW-510** and set **Height** to `4.2`.
2. Press ++shift+a++, click the corner at x = 57, y = 0 (type its position if it doesn't snap), and draw `32` at `0`, `14` at `270`, `32` at `270`, ++c++. **Direction** `POSITIVE`, ++enter++.
3. Name them `Warehouse wall south ground floor` and so on round the building.
4. Set the default container to **Gallery**. With **MW-380**, draw the same outline from the same corner, at **Height** `4.2`. The 380 mm walls stand on the 510 mm ones, flush outside, so the first floor's beams rest on the 130 mm ledge inside.
5. Select the east and west first-floor walls and set their **Height** to `7.2` in **Wall Edit Tools**. They're the gables, and for now they're rectangles up to the ridge's height, +11.40.

### Floors, beams, columns and cross walls

| Element | Container | Tool and type | Where |
| --- | --- | --- | --- |
| Ground slab | Market hall | Slab, `GS-150`, **Direction** `NEGATIVE` | From x 57.51, y 0.51: 30.98 at 0, 12.98 at 270, 30.98 at 270, ++c++ |
| First floor | Gallery | Slab, `TF-250`, **Direction** `NEGATIVE` | The same outline, so its top is at +4.20 |
| Beams, 7 | Market hall | Beam, `SB-150x300`, **Axis** `top centre` | One from x 61, y 0.51 north 12.98, at **Z** 3.95; array **Count** 7, **X** 4, **Use Local Space** off |
| Columns, 5 | Market hall | Column, `CI-200`, **Height** 3.65 | At y = 7.0 and x = 61, 65, 73, 77, 85 |
| Cross walls, 2 | Market hall | Wall, `MW-240`, **Height** 3.65 | From x 69.12, y 0.51 north 12.98, and from x 81.12; **Direction** `POSITIVE`, so they're centred on x = 69 and 81 |

The beams' tops are under the first floor, at +3.95, and the columns and cross walls stop under the beams, at +3.65. At x = 69 and 81 the cross walls carry the beams, so there's no column there.

### The roof

The roof is two planes of clay tiles at 23.2°, rising from the eaves at +8.40 on the long walls to the ridge at +11.40, with 0.3 m overhangs. Draw each with the **Slab Tool** and **RT-60** as a flat rectangle, `32.6` at `0` and `7.943` at `270`, **Direction** `POSITIVE`, then place it:

| Plane | X | Y | Z | Rotation X, Y, Z |
| --- | --- | --- | --- | --- |
| Warehouse roof south | 56.7 | −0.3 | 8.2714 | 23.199, 0, 0 |
| Warehouse roof north | 89.3 | 14.3 | 8.2714 | 23.199, 0, 180 |

7.943 m is the slope's length from the overhang to the ridge, 7.3 m on plan. Select both planes and aggregate them into an `IfcRoof` named `Warehouse roof`, with predefined type `GABLE_ROOF`, as you would aggregate the parts of any assembly.

Under the roof there are seven trusses, one on each bay line, each two rafters and a tie of `TM-100x250`, aggregated into an `IfcElementAssembly` with predefined type `TRUSS`. Make the first at x = 61, then copy it along:

| Member | Draw | X | Y | Z | Rotation X, Y, Z |
| --- | --- | --- | --- | --- | --- |
| Rafter south | Member, 7.616 | 61 | 0 | 8.264 | −66.801, 0, 0 |
| Rafter north | Member, 7.616 | 61 | 14 | 8.264 | 66.801, 0, 0 |
| Tie | Member, 13.24 | 61 | 0.38 | 8.275 | −90, 0, 0 |

Aggregate the three into `Warehouse truss 1`. Then select the truss (the assembly, not a member) and duplicate it 4 m east six times (++shift+d++, ++x++, `4`, ++enter++). A copy of an assembly brings its parts with it. Rename the copies `Warehouse truss 2` to `7`.

### The gables under the roof

The gables still stand square up to +11.40. Clip them under the roof:

1. Select the two gable walls, then ++shift++-click the south roof plane last, so it's the active object.
2. With the **Wall Tool** active, press ++shift+e++ (**Extend To Underside**).
3. Do the same with the north roof plane.

Each gable now stops at the roof's underside, with a pointed top at the ridge. Bonsai records each roof plane as what the wall is clipped to, so if the roof moves, **Regen** (++shift+g++) on the roof clips the walls again. [The clipping trial](47-complex-walls.md#tops-under-slabs-and-roofs) covers clipped and sloping tops in more detail.

### The original loading doors

Start with the second bay from the east on both long walls. Stand on Hafenstraße looking north. The centre of the south doorway is (83, 0). Across the floor the other doorway opens into the quay-side lean-to at (83, 14). Once the shed comes down it will face the quay directly. Both thresholds are at ±0.00.

Place one `D-EX-360-315` on each wall. Mark the jambs at x = 81.20 and 84.80 m, the springs at +2.62 and the crown at +3.15. The original boarded doors have steel straps and a fixed timber head. Give each pair one `IfcDoor` and one opening through all 510 mm of brick. Set the door status to `EXISTING`. Record both opening IDs. You'll reuse them when the new frames go in.

### The windows

The survey records 36 original round-headed steel windows. All span 1.60 m. From the spring line the semicircle rises 0.80 m. The four lights and three rows below the transom match the tall side windows in the hall illustration. Set the heads from the finished levels.

| Survey | Sill | Spring | Crown | Check above the crown |
| --- | ---: | ---: | ---: | --- |
| 18 lower windows | +0.90 | +2.90 | +3.70 | 250 mm to the underside of the timber floor |
| 18 upper openings | +5.00 | +7.20 | +8.00 | 400 mm to the eaves |

The upper windows fit below the existing eaves. Leave the floor, roof and gallery levels alone. Use [the custom window lesson](../part-3-building-elements/18-openings-doors-windows.md#build-a-window-for-a-brick-arch) and the [1928 wall study](../downloads/custom-parts/warehouse-1928.ifc) to inspect the filling and the cut separately. Measure a jamb on each floor. Look through the reveal from inside and check the whole head.

!!! tip "Inspect the hole in the brick"
    Hide a steel window and look through the wall from an angle. Follow the semicircular reveal through the full depth of the brick. Check the crown at +3.70 m downstairs and +8.00 m upstairs.

| Where | Type | Centres |
| --- | --- | --- |
| South and north walls, ground floor | `W-EX-160-280`, sill 0.90 | x = 59, 63, 67, 71, 75, 79 and 87. Skip both loading bays at 83 |
| South and north walls, first floor | `W-EX-160-300`, sill 0.80 | x = 59, 63 … 87, including 83 above each door |
| East and west gables, ground floor | `W-EX-160-280` | y = 3.5 and 10.5 |
| East and west gables, first floor | `W-EX-160-300` | y = 7.0 |

Count 18 ground-floor and 18 upper windows. Together with the two loading pairs that makes 38 openings. Each needs one opening and one filling. Record the two GlobalIds for the upper west window. In [Chapter 46](46-phasing.md) you'll use them to check what happens when the bridge arrives.

![C01, after the refurbishment. The four lights of the south window at x = 79 m continue into the round head. The survey fixes the outline. The new steel frame fits inside it.](images/45-05-hall-window.jpg){ width="670" }

### The shed

The lean-to shed stands against the north wall, from x = 77 to 89 and out to y = 19.5, its roof falling from +4.0 at the warehouse to +3.0 at its north wall.

1. In **Market hall**, draw its three walls with **MW-240**, starting at x = 89, y = 14: `5.5` at `90` (north), `12` at `270` (west), `5.5` at `270` (south), then ++enter++ without closing. **Direction** must put the layers inside: `POSITIVE`. Name them `Shed wall east`, `north` and `west`.
2. Set the east and west walls' **Height** to `4.0`, the north wall's to `3.0`.
3. Draw the roof with **CS-20**, **Direction** `POSITIVE`, as a rectangle `12.4` at `0` and `5.79` at `270`, and place it at **X** 76.8, **Y** 14, **Z** 4.0, **Rotation X** `-10.305`. Name it `Shed roof`.
4. Clip the east and west walls under it with ++shift+e++, as for the gables.
5. Cut the doorway in the east wall: a cube with **Location** `88.88`, `16.75`, `1.5` and **Dimensions** `0.35`, `3`, `3`, applied as a void (++shift+o++), as in [Chapter 48](48-basements-ramps-below-grade.md#the-opening-in-the-east-wall).

### Record that it's existing

1. Select everything you've made in Building B: in *Spatial Decomposition*, highlight **Market hall** and ++alt++-click **Select Elements**, then do the same for **Gallery**.
2. Open the **Scheduling** tab of the Properties editor and the **Status** panel, and click **Enable Status Filters**.
3. Click the brush beside **EXISTING** (**Assign Status**).

Bonsai writes `EXISTING` into each element's `Pset_…Common` as its **Status**. The panel now shows *EXISTING* in use, and its eye hides or shows everything existing at once.

## Check your model

| Check | Expected |
| --- | --- |
| The survey | Point 1233 converts to x 57.000, y 0.000, z −0.017 |
| The link | `SIT-01-survey.ifc` lines up: the warehouse's corners on the `BLD` points, the trees at y = 38.5 |
| Walls | 8 brick walls round the warehouse (`MW-510` below, `MW-380` above), 2 cross walls and 3 shed walls of `MW-240` |
| Gables | Clipped under both roof planes: 8.40 at the eaves, 11.40 at the ridge |
| Roof | 1 `IfcRoof`, `GABLE_ROOF`, with 2 `RT-60` planes; 7 `IfcElementAssembly`, `TRUSS`, of 3 members each |
| Floors | `GS-150` at ±0.00, `TF-250` with its top at +4.20, on 7 beams, 5 columns and the 2 cross walls |
| Loading bays | Two original arched timber pairs, street and quay |
| Windows | 36 original round-headed steel windows in the brick walls |
| Status | Every element in Building B `EXISTING` |
| Root protection, in QGIS | Trees 2 and 3 reach 0.10 and 1.00 m into the dig, over 0.2 and 4.9 m²; trees 1 and 4 clear |

## Common problems

**The survey's points land 2.3° off the buildings.**
: The calculator or the link applied the grid's rotation twice, or not at all. Check **Angle to Grid North** is 2.3 in the project, and that the site model's map conversion matches. The surveyor's file must carry the same one.

**The linked survey hides the floors.**
: The terrain is a surface over the whole site. Show the link as wireframe, or hide it while you model.

**Extend To Underside did nothing.**
: The roof plane wasn't the active object, or the Wall Tool wasn't active. Select the walls first and the roof last.

**A truss's copies came out without their members.**
: You copied a member, not the assembly. Select the truss in the Outliner, or click a member and press the **Select Aggregate** button in *Aggregates*, then copy.

**Assign Status says it changed nothing.**
: Only the selected elements change. Check that you selected the elements in both of Building B's storeys, and the trusses' members, which are parts and aren't contained in a storey: select them with the trusses.

## Checkpoint

`ARC-08-warehouse-existing.ifc`: Building A as before, and the warehouse and its shed as the survey found them, every element `EXISTING`. `SIT-01-survey.ifc` is the surveyor's site model, and `RHQ-VMW-ZZ-ZZ-SU-SIT-0001.csv` the points. `gis/dig_to_gis.py`, `gis/dig.csv` and `gis/qgis_survey.py` are the QGIS check.

Keep this file unchanged. Use a separate copy for the clipping experiment below.

## Next

[Chapter 46](46-phasing.md) decides the warehouse's future: what's demolished, what's kept, and what's new.

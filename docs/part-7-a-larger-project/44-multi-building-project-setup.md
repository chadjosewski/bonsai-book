---
shots:
- id: 44-01
  file: images/44-01-wizard-with-office-template.png
  kind: ui
  size: [661, 375]
  status: manual
- id: 44-02
  file: images/44-02-two-buildings.png
  kind: ui
  size: [661, 530]
  status: manual
- id: 44-03
  file: images/44-03-rotated-georeferencing.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-01-setup
  crop: properties
  wait: 3
  cut_top: 150
  trim: 16
  scale: 2
  teardown: C.restore_panels()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    C.restore_panels()
    C.properties_width(610)
    C.tab("PROJECT")
    C.open_panels(["BIM_PT_gis"], {"BIM_PT_gis"})
    C.solo(["BIM_PT_gis"])
- id: 44-04
  file: images/44-04-grid-a.png
  kind: ui
  size: [1600, 760]
  status: manual
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [55 · Establishing the common origin and two spatial trees](../v1-5-part-07/055.md).

# 44. Setting up a multi-building project

--8<-- "tested-on.md"

!!! abstract "Open this file now"
    **Start:** a new metric **IFC4** project. First read the survey record for `SIT-01-survey.ifc`. Confirm metres, project zero at 107.50 m NHN and ETRS89 / UTM zone 32N (EPSG:25832). Keep the geometry near the local origin. Download `ARC-01-setup.ifc` first: the template steps below copy its types into the **KMU office** template, and you keep the download untouched as the file to compare yours with. In the wizard choose IFC4, metres, square metres and cubic metres, pick *KMU office*, and save your work in a folder of its own. (The Rheinhafen Quarter's models are IFC4 throughout; the template list shows only templates of the schema you choose, so with IFC4X3 selected *KMU office* isn't there.)

    **At the end:** `ARC-01-setup.ifc`: both buildings, their storeys, the grid and the types. There are no walls, slabs or frame yet: the later chapters of this part add them, each from a file of its own.

    Follow the [Part 7 project sequence](../v1-5-part-07/index.md#project-sequence) or check the [model history](../appendices/model-history.md).

The Foundations tier set up one building in one file. In this chapter you'll set up the Rheinhafen Quarter's architecture model: one file that holds both buildings and their storeys, georeferenced on a grid that's turned 2.3° off the map's north, square to the quay, starting from an office template so the project's types are there from the first minute. By the end you'll have the same file as the checkpoint `ARC-01-setup.ifc`, and you'll know what a Bonsai template carries and what it doesn't.

Chapters 9 to 13 explain each panel used here. This chapter only repeats the steps, with the Rheinhafen Quarter's values, and spends its time on what changes when there's more than one building and more than one firm.

## Concepts

### One model per discipline, not per building

The Rheinhafen Quarter has two buildings and six disciplines ([Chapter 43](43-rheinhafen-quarter-brief.md#the-disciplines-and-their-models)). The files are split by discipline: the architecture model holds both buildings, the structural model holds both buildings' structure, and so on. Splitting by building as well would double the number of files to coordinate, and the bridge, which belongs to both buildings, would have to live in one of them anyway.

A very large project might split further, by building or even by storey, and the file-naming pattern has fields for that (the *volume* and *level* codes). Split when a file gets too slow to work in, not before.

### Two buildings on one site

Inside the file, the spatial tree has one site and two buildings, each with its own storeys:

| Building | Storeys |
| --- | --- |
| Building A, *New block* | B1 −3.40, Ground floor ±0.00, Level 1 +4.50 … Level 5 +18.10, Roof +21.50 |
| Building B, *Warehouse* | Market hall ±0.00, Gallery +4.20 |

The warehouse's storeys don't line up with Building A's: its gallery is at +4.20, not +4.50. That's normal for an existing building, and it's one reason each building gets its own storeys. Schedules, quantities and other software group elements by building, so a warehouse floor added to Building A as an extra storey would end up in Building A's totals.

Every building and storey has a placement. Building A's is at the project origin, grid A/1. Building B's is at its own south-west corner, 57.0 m east along grid A, so that its local coordinates start at its own corner, which is what a surveyor or a consultant working on the warehouse alone would expect. Bonsai doesn't move a building's storeys when you move the building, so you move them together.

### The rotated grid

The grid runs 2.3° east of the map's north, because it's square to the quay wall, and the quay doesn't run exactly east–west. The model is drawn square to the grid, as every model should be: walls along X and Y, not at 2.3°. A small angle is the usual case, and the easiest to get wrong: a model drawn square to the map instead is off by 2 m over the length of Building A, too little to see on screen and plenty to put a consultant's model on the wrong side of a wall. The rotation lives only in the georeferencing, as the direction of the model's X axis on the map. Bonsai takes it as an angle, the **Angle to Grid North**, and works out the two numbers IFC stores, **XAxisAbscissa** and **XAxisOrdinate**.

The second angle, true north, is for sun studies, and it isn't the same. In UTM zone 32N, the map's north at the Rheinhafen is 0.50° west of true north, because the site is west of the zone's central meridian ([Chapter 12](../part-2-project-setup/12-georeferencing.md#true-north-and-grid-north)). So the grid is 2.3° east of the map's north but 1.80° east of true north, and the brief gives both.

!!! note "Where the 0.50° comes from"
    It's the meridian convergence: the angle between the map's north and true north at a point, which grows the further you are from the zone's central meridian. A surveyor gives it with the coordinates, and a GIS shows it for any point. On a real project, take both angles from the survey rather than working them out.

### What an office template carries

Bonsai's **Template** list, in the New Project Wizard, starts a project with every type from a template file: walls, slabs, columns, windows and doors, each with its materials, layer sets, profiles and property sets. Put your office's types in a template and every new project starts with them, the same names and build-ups on every job.

A template carries types and only types. It doesn't bring in storeys, georeferencing, grids, property set templates, drawing styles or title blocks: a new project from a template still starts with *My Site*, *My Building* and *My Storey*, ungeoreferenced. For the rest of an office setup, keep a set-up starter file and save it under a new name, or set it up by script, as the book's build scripts do.

## Make the office template

Bonsai looks for templates in the `templates/projects` folder of its data directory, as well as in its own installation.

1. Open **Edit › Preferences › Add-ons**, expand **Bonsai**, and open its **Directories** section.
2. Note the **Data Directory**. On Windows it's `C:\Users\<you>\AppData\Roaming\bonsai\bonsai\data` unless you've changed it. If it has no `templates\projects` folder, create one.
3. Save an IFC file that holds your office's types into `templates/projects`, under the name you want in the list. For this chapter, save a copy of the checkpoint `ARC-01-setup.ifc` there as `KMU office.ifc`. Only its types are used.

!!! tip "Use the same data directory across the office"
    Point everyone's **Data Directory** at a shared folder, and the office template, libraries and title blocks are the same on every machine. Keep that folder in version control ([Chapter 50](../part-8-data-that-works/50-office-standard.md)).

## Start the project from the template

1. Choose **File › New IFC Project › New Project Wizard**.
2. Set **IFC Schema** to `IFC4`, **Unit System** to *Metric*, **Length Unit** to *Meters*, **Area Unit** to *Square Metre* and **Volume Unit** to *Cubic Metre*.
3. Set **Template** to **KMU office**.
4. Click **Create Project**.

![Screenshot 44-01 · The New Project Wizard with the office template chosen](images/44-01-wizard-with-office-template.png){ width="610" }

Bonsai creates the project and appends the template's 20 types, with their materials. They're in the Outliner's **IfcTypeProduct** collection.

Then fill in the file header and name the project, as in [Chapter 9](../part-2-project-setup/09-schemas-units-templates/index.md#fill-in-the-file-header): **Name** `Rheinhafen Quarter`, **Long Name** `Rheinhafen Quarter, Karlsruhe: architecture`, and **Phase** `Design`.

## Building A and its storeys

In *Project Overview › Spatial Decomposition*:

1. Rename **My Site** to `Rheinhafen Quarter`.
2. Rename **My Building** to `Building A`, and double-click its **Long Name** column to type `New block`.
3. Rename **My Storey** to `B1`.
4. Highlight **Building A**, choose `IfcBuildingStorey` in the drop-down, and click **+** seven times.
5. Rename the new storeys and type their elevations:

| Storey | Elevation |
| --- | --- |
| B1 | −3.4 |
| Ground floor | 0 |
| Level 1 | 4.5 |
| Level 2 | 7.9 |
| Level 3 | 11.3 |
| Level 4 | 14.7 |
| Level 5 | 18.1 |
| Roof | 21.5 |

Fill in each storey's **Elevation** attribute too, as in [Chapter 10](../part-2-project-setup/10-spatial-structure/index.md#fill-in-the-elevation-attribute), because other software reads that rather than the placement.

## Building B and its storeys

1. Highlight **Rheinhafen Quarter** (the site), choose `IfcBuilding` in the drop-down, and click **+**. A building called *My IfcBuilding* appears.
2. Rename it `Building B`, with the long name `Warehouse`.
3. Highlight **Building B**, choose `IfcBuildingStorey`, and click **+** twice.
4. Rename the storeys `Market hall`, elevation 0, and `Gallery`, elevation 4.2, and fill in their **Elevation** attributes.

![Screenshot 44-02 · Both buildings on the site; Building A collapsed, Building B with its two storeys](images/44-02-two-buildings.png){ width="610" }

Now move the warehouse to its corner:

1. In the Outliner, click **IfcBuilding/Building B**, then ++ctrl++-click **IfcBuildingStorey/Market hall** and **IfcBuildingStorey/Gallery**.
2. Hover over the Viewport and type ++g++ ++x++ `57` ++enter++.

All three move 57 m east together. Check one of them in *Object Properties › Transform*: **Location X** should read 57 m. A storey's height doesn't change when its building moves, so the elevations stay as you typed them.

!!! warning "Move the storeys with the building"
    If you move only the building, its storeys stay at the project origin, 57 m from their own building. Nothing is drawn in the wrong place, because every placement in the chain still adds up, but a storey that doesn't sit in its building is confusing for anyone reading the file, and for any script that takes a storey's position as its building's. Select the building and its storeys together, before anything is placed on them.

## Georeference on the rotated grid

Follow [Chapter 12](../part-2-project-setup/12-georeferencing.md#add-georeferencing), with these values:

1. In *Project Overview › Geometry › Georeferencing*, click **+**, then the **pencil** on the **Projected CRS** row.
2. Under **Projected CRS**: **Name** `EPSG:25832`, **Description** `ETRS89 / UTM zone 32N`, **GeodeticDatum** `ETRS89`, **VerticalDatum** `DHHN2016`, **MapProjection** `UTM`, **MapZone** `32N`, **MapUnit** METRE.
3. Under **Coordinate Operation**: **Eastings** `451560`, **Northings** `5429027.5`, **OrthogonalHeight** `107.5`, **Scale** 1.
4. Type `2.3` in **Angle to Grid North**. Bonsai fills in **XAxisAbscissa** (0.999…) and **XAxisOrdinate** (−0.040…).
5. Click the **tick**.
6. Open **True North**, click its **pencil**, type `1.8` in **Angle**, and click the **tick**.

![Screenshot 44-03 · The georeferencing, with the grid turned 2.3° from the map's north](images/44-03-rotated-georeferencing.png){ width="610" }

**DHHN2016** is Germany's height datum, the one behind the brief's "107.50 m NHN". Elsewhere, use your own country's.

### Check it with the calculator

Open the **Georeferencing Calculator**, as in Chapter 12, and type these local coordinates. The map coordinates should come out as shown:

| Point | Local X, Y | Easting | Northing |
| --- | --- | --- | --- |
| A/1, the origin | 0, 0 | 451 560.000 | 5 429 027.500 |
| A/7, the east end of grid A | 48, 0 | 451 607.961 | 5 429 025.574 |
| D/1, the north-west corner | 0, 16.8 | 451 560.674 | 5 429 044.286 |

Grid A runs 48 m along the street, gaining 47.96 m in easting and *losing* 1.93 m in northing: that's the 2.3° turn. If the northing goes up instead, the angle has the wrong sign. Type `-2.3`, or check that you typed it in **Angle to Grid North**, not in **True North**.

## Building A's grid

The grid has seven number lines at 8.0 m and four letter lines at 6.0, 4.8 and 6.0 m. Bonsai's **Add Grids** spaces lines evenly in each direction, so add an even grid and then move the two lines that differ.

1. Set **Default** to **Ground floor** in the Spatial Decomposition list, so the grid is contained in Building A's ground floor.
2. With nothing selected, open **Grids** and click **Add Grids**.
3. In **Adjust Last Operation** (++f9++), set **U Spacing** 6 m, **Number of U Grids** 4, **V Spacing** 8 m, **Number of V Grids** 7. Bonsai makes lines A–D at 0, 6, 12 and 18 m, and 01–07 at 8 m.
4. Unlock the grid with the padlock in the **Grids** header.
5. Click axis **C**, ++shift++-click axis **D**, and type ++g++ ++y++ `-1.2` ++enter++ in the Viewport. C moves to 10.8 m and D to 16.8 m.
6. Rename the number axes from `01`–`07` to `1`–`7`, as the brief has them: click each axis, and in *Object Information › Object Attributes* click **Edit**, change **AxisTag** and click **Save Attributes**.
7. Click the grid, **IfcGrid/Grid**, and rename it `Grid A` the same way, since the warehouse may get a grid of its own later.
8. Lock the grid again.

![Screenshot 44-04 · Grid A from above, after reopening the file: 1–7 at 8 m, A–D with the 4.8 m corridor bay B–C](images/44-04-grid-a.png){ width="800" }

Moving C and D leaves the number lines as long as Add Grids made them, running 3.2 m past D instead of 2 m. That's harmless; shorten them in IFC Edit Mode if it bothers you ([Chapter 11](../part-2-project-setup/11-grids-and-levels.md#change-an-axis)).

## Save under the project's file name

Use **File › Save IFC Project As** and save the model with its project name:

`RHQ-KMU-ZZ-ZZ-M3-ARC-0001.ifc`

That's the Rheinhafen Quarter (`RHQ`), from KMU Architekten (`KMU`), covering all buildings (`ZZ`) and all levels (`ZZ`), a model (`M3`) of the architecture (`ARC`), file number 1. [Chapter 43](43-rheinhafen-quarter-brief.md#file-names) explains the fields.

## Share the setup with the consultants

Before anyone models anything, send this file to every consultant as the project's setup, and ask each of them to start their model from it: open it, delete nothing, and save it under their own name, such as `RHQ-SRG-ZZ-ZZ-M3-STR-0001.ifc` for the structure.

Then all six models share the same site, buildings and storeys, with the same names, elevations and GlobalIds, the same georeferencing and the same grid. A structural column on *Level 2* sits on the same *Level 2* as the architect's slab, in every viewer and every clash test, and nobody has to agree on an origin by email. Consultants who work in other software can import this file, or read the values off it; Part 10 shows how to check that they did.

## Check your model

| Check | Expected |
| --- | --- |
| Types | 20, from `BW-300` to `W-135-240` |
| Buildings | Building A and Building B under the site *Rheinhafen Quarter* |
| Storeys | Eight in Building A, from B1 −3.40 to Roof +21.50; two in Building B, at 0 and +4.20 |
| Building B | Placement and both its storeys at X 57 m |
| Georeferencing | `EPSG:25832`, A/1 at 451 560 E, 5 429 027.5 N, 107.5 m; Angle to Grid North 2.3°; True North 1.8° |
| Grid | *Grid A* on the ground floor: 1–7 at 8 m, A–D at 0, 6.0, 10.8 and 16.8 m |

## Common problems

**The Template list doesn't show the office template.**
: The file isn't in `templates/projects` under the **Data Directory**, or it's a different schema: the list only shows templates for the schema chosen above it. Check the folder in the preferences, and that the template is IFC4.

**The template's types are there but the materials look wrong.**
: A template brings the materials its types use, and nothing else. A material the office keeps for later, such as glass for a curtain wall type you haven't made yet, doesn't come along until a type uses it.

**A new storey appeared at the project origin, not under the warehouse.**
: New storeys are created at the origin. If you add a storey to Building B after moving it, select the new storey and move it 57 m east as well.

**The map coordinates are 57 m out for the warehouse.**
: The georeferencing applies to the whole project, not to each building. Local coordinates in the calculator are project coordinates from A/1, wherever the building's own placement is.

## Checkpoint

`ARC-01-setup.ifc`: the project, georeferenced on the rotated grid, with both buildings and their storeys, Grid A and the 20 types. It also holds two materials that later steps use, glass and aluminium, which a template doesn't bring in. It's what you've just made, apart from those, one representation context a later step uses, and the file's metadata.

## Next

Check the survey against ARC-01, then use it to start the basement.

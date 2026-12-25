---
shots:
- id: 93-01
  file: images/93-01-alignment-plan-profile.svg
  kind: diagram
  status: manual
  note: project/harbour-road/setting-out/alignment_figure.py, on RD-01-road.ifc
- id: 93-02
  file: images/93-02-spatial-decomposition.png
  kind: ui
  status: recipe
  project: harbour-road
  checkpoint: RD-01-road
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
    C.open_panels(["BIM_PT_tab_spatial"], {"BIM_PT_tab_spatial", "BIM_PT_spatial_decomposition"}, {"BIM_PT_grids"})
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_spatial_decomposition"])
    C.pscroll(-3000)
- id: 93-03
  file: images/93-03-road-on-terrain.png
  kind: diagram
  status: manual
  note: project/harbour-road/setting-out/road_terrain.py, run with QGIS 4.2.3 on the LGL DGM1
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [119 · IFC4X3 alignments, roads and bridges](../v1-5-part-15/119.md).

# 93. IFC4X3 and infrastructure: alignments, roads and bridges

--8<-- "tested-on.md"

Buildings are placed on a grid; roads, railways and bridges are placed along a line. IFC4X3 added what infrastructure needs: **alignments** that describe that line as engineers design it, **linear placement** that puts things on it by station, and spatial structures for roads and bridges. This chapter models the Rheinhafen Quarter's new access road, the Hafenstraße extension, which leaves the street east of Building B, turns north and crosses the harbour basin on a bridge. It's a model of its own, in IFC4X3, with the same georeferencing as the building models. By the end you'll have `RD-01-road.ifc`, with the road's alignment, its pavement swept along it and the bridge's first pier placed by station.

## Concepts

### Why a separate model, in IFC4X3

The building models are IFC4, and they stay IFC4: their consultants' software, their IDS files and their checks are all built for it. Infrastructure needs IFC4X3, whose classes don't exist in IFC4. So the road is its own file, in its own schema, from its own author, and joins the others by sharing the project's coordinate system, exactly as the consultants' models do ([Chapter 66](../part-10-coordination-in-practice/66-federating-in-the-viewer.md)). Choose **IFC4X3** as the schema when you create such a project in Bonsai ([Chapter 9](../part-2-project-setup/09-schemas-units-templates/index.md)).

### An alignment has two descriptions

| | What it is | IFC |
| --- | --- | --- |
| **Design** ("business logic") | The engineer's parameters, segment by segment: a line 61.35 m long, an arc of radius 60 m, a constant gradient, a parabolic vertical curve | `IfcAlignment` nesting `IfcAlignmentHorizontal`, `IfcAlignmentVertical` and optionally `IfcAlignmentCant`, each nesting `IfcAlignmentSegment`s |
| **Geometry** | The curve those parameters produce, which software can evaluate at any distance | `IfcCompositeCurve` for plan, `IfcGradientCurve` for plan and profile together |

The two must agree. IfcOpenShell's alignment API writes both from the same input, so they do.

**Stations** are the distances people use: "the pier at 1+180" means 180 m from a start that's called 1+000. An `IfcReferent` of type *STATION* at the start says what the first station is.

**Linear placement** (`IfcLinearPlacement`) puts an element at a distance along the alignment's curve, with optional offsets sideways and up or down. Move the alignment, and everything placed on it moves too.

### Facilities and their parts

IFC4X3 has spatial elements for infrastructure, as IFC4 has buildings and storeys: `IfcRoad` with `IfcRoadPart`s, `IfcBridge` with `IfcBridgePart`s, and so on. A part's `UsageType` says how it divides its facility: `LONGITUDINAL` for a stretch along it, `LATERAL` for a strip across it, `VERTICAL` for a level. The alignment isn't contained in the road: it's **referenced** by it, because one alignment can serve several facilities.

## What Bonsai 0.9 does

Tested on Bonsai 0.9 with this chapter's model:

| | |
| --- | --- |
| Open an IFC4X3 model with alignments, linear placements and swept solids | Yes: the alignment shows as a curve, the pavement and the pier as solids in the right places, the referents as empties |
| Make an alignment | Only by importing a CSV file of points (**Import Alignment CSV**) |
| Edit an alignment's segments, place elements by station, sweep a section along an alignment | Not in the interface: with IfcOpenShell's API, in a script |

So this chapter is a scripting chapter. The script is the model's build step, [`s01_road.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-road/build/s01_road.py); Bonsai opens and checks its result.

## The alignment

The road is designed by the **PI method**: the points where its straights would intersect, and a curve radius at each. The profile is the same in elevation: vertical points of intersection, by distance along and height, and a parabolic curve length at each.

```python
# Plan, in project coordinates (metres from grid A/1): points of intersection and curve radii.
PI_POINTS = [(95.0, -6.0), (180.0, -6.0), (240.0, 50.0), (240.0, 150.0)]
RADII = [60.0, 80.0]
# Profile: distance along and height above ±0.00 (107.50 NHN); the end is the alignment's length.
VPI = [(0.0, -0.30), (120.0, -0.30)]
END_HEIGHT = 1.20
VERTICAL_CURVES = [80.0]
START_STATION = 1000.0
```

Heights are relative to ±0.00, which is 107.50 m above sea level (NHN), as in the building models: the road starts 30 cm below the ground floor, at the street's level.

```python
length = horizontal_length()
alignment = ifcopenshell.api.alignment.create_by_pi_method(
    model, "Hafenstraße extension", hpoints=PI_POINTS, radii=RADII,
    vpoints=VPI + [(length, END_HEIGHT)], lengths=VERTICAL_CURVES, start_station=START_STATION)
curve = ifcopenshell.api.alignment.get_curve(alignment)
ifcopenshell.api.spatial.reference_structure(model, products=[alignment], relating_structure=road)
```

The profile must end where the plan does, so the script works out the horizontal length first, on a scratch file, and puts the last vertical point there:

```python
def horizontal_length():
    """The horizontal alignment's length, worked out on a scratch file: the profile has to end there."""
    scratch = ifcopenshell.api.project.create_file(version="IFC4X3_ADD2")
    ifcopenshell.api.root.create_entity(scratch, ifc_class="IfcProject")
    ifcopenshell.api.unit.assign_unit(scratch, length={"is_metric": True, "raw": "METERS"})
    alignment = ifcopenshell.api.alignment.create_by_pi_method(scratch, "scratch", hpoints=PI_POINTS, radii=RADII)
    layout = ifcopenshell.api.alignment.get_horizontal_layout(alignment)
    return sum(s.DesignParameters.SegmentLength for s in ifcopenshell.api.alignment.get_layout_segments(layout))
```

The result, segment by segment:

| Layout | Segment | Length | |
| --- | --- | --- | --- |
| Horizontal | Line | 61.35 m | |
| | Circular arc | 45.06 m | R 60 m |
| | Line | 23.66 m | |
| | Circular arc | 65.59 m | R 80 m |
| | Line | 65.24 m | |
| Vertical | Constant gradient | 80.00 m | level |
| | Parabolic arc | 80.00 m | 0 % to 1.06 % |
| | Constant gradient | 100.89 m | 1.06 % |

![Diagram 93-01 · The Hafenstraße extension in plan and profile: two straights joined by two arcs, a level start, a parabolic vertical curve and a constant gradient; Pier 1 at 1+180](images/93-01-alignment-plan-profile.svg)

The plan and the profile have their own segments, and they don't line up: the vertical curve starts at 1+080, halfway round the first arc, and ends at 1+160, in the second. That's normal. The two layouts are designed separately, and the gradient curve combines them. [`setting-out/alignment_figure.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-road/setting-out/alignment_figure.py) draws both by evaluating the curve every metre, so the drawing shows what the model holds, not what was meant.

260.89 m in all, stations 1+000 to 1+260.890. Each layout ends with a zero-length segment, which IFC4X3 asks for. Evaluated as geometry, the gradient curve runs from (95.0, −6.0, −0.30) to (240.0, 150.0, +1.20), as designed.

### From a CSV file

Bonsai's **Import Alignment CSV** (and `ifcopenshell.api.alignment.create_from_csv`) reads the same design from a file: one line for the plan, X, Y and radius for each point; one line per profile, distance, height and curve length for each point. The first and last radius and curve length are placeholders. Unlike the format its documentation shows, every point needs its third value, the last one included ([E-38](../appendices/upstream-errata.md)):

```text
95,-6,0,180,-6,60,240,50,80,240,150,0
0,-0.3,0,120,-0.3,80,260.8903…,1.2,0
```

Imported into an IFC4X3 project, it gives the same segments as the script, to the millimetre. Rename the alignment afterwards: it's always called *Alignment_from_CSV*.

## The pavement, swept along the alignment

A road's courses follow the alignment in plan and profile. IFC4X3's `IfcSectionedSolidHorizontal` describes exactly that: cross-sections positioned at distances along a curve, and the solid between them.

```python
def along(distance, vertical=None, upright=False):
    """A placement on the alignment; `upright` keeps its z axis vertical instead of following the grade."""
    point = model.createIfcPointByDistanceExpression(model.createIfcLengthMeasure(distance), None, vertical, None, curve)
    axis = model.createIfcDirection((0.0, 0.0, 1.0)) if upright else None
    return model.createIfcAxis2PlacementLinear(point, axis, None)

# The carriageway's pavement: one cross-section swept the whole length (an IfcSectionedSolidHorizontal).
width, depth = CARRIAGEWAY
section = model.createIfcArbitraryClosedProfileDef("AREA", "Carriageway", model.createIfcPolyline(
    [model.createIfcCartesianPoint(p) for p in [(-width / 2, 0.0), (width / 2, 0.0), (width / 2, -depth),
                                                (-width / 2, -depth), (-width / 2, 0.0)]]))
solid = model.createIfcSectionedSolidHorizontal(curve, [section, section], [along(0.0), along(length)])
course = ifcopenshell.api.root.create_entity(model, ifc_class="IfcCourse", name="Pavement",
                                             predefined_type="PAVEMENT")
ifcopenshell.api.spatial.assign_container(model, products=[course], relating_structure=carriageway)
course.ObjectPlacement = model.createIfcLocalPlacement(None, model.createIfcAxis2Placement3D(
    model.createIfcCartesianPoint((0.0, 0.0, 0.0))))
ifcopenshell.api.geometry.assign_representation(model, product=course, representation=model.createIfcShapeRepresentation(
    body, "Body", "AdvancedSweptSolid", [solid]))
```

Two sections, the same 6.5 × 0.30 m rectangle at the start and the end, give a carriageway of constant cross-section. More sections, at more distances, would vary it: a widening at a junction, or crossfall changing into a bend.

**Check it.** The pavement's top surface should be its width times the alignment's length: 6.5 × 260.89 = 1,695.8 m². Measured on the triangulated shape, it's 1,695.8 m². Don't trust a volume worked out from that triangulated shape, though: on 0.9.0post1 it isn't closed and consistently oriented, so the volume comes out short ([E-37](../appendices/upstream-errata.md)). For quantities of swept courses, multiply the section's area by the length: 1.95 m² × 260.89 m = 508.7 m³.

Making these shapes also prints the kernel's debugging output to the console, blocks of `face`, `loop` and `edge`. It's harmless, if noisy.

## The bridge's first pier, by station

The pier stands at station 1+180, 5 m below the road, under the bridge over the basin:

```python
# The bridge over the basin, and its first pier, placed by station.
bridge = ifcopenshell.api.root.create_entity(model, ifc_class="IfcBridge", name="Basin bridge", predefined_type="GIRDER")
ifcopenshell.api.aggregate.assign_object(model, products=[bridge], relating_object=site)
pier = ifcopenshell.api.root.create_entity(model, ifc_class="IfcBridgePart", name="Pier 1", predefined_type="PIER")
pier.UsageType = "LONGITUDINAL"
ifcopenshell.api.aggregate.assign_object(model, products=[pier], relating_object=bridge)
distance = ifcopenshell.api.alignment.distance_along_from_station(model, alignment, PIER_STATION)
pier.ObjectPlacement = model.createIfcLinearPlacement(None, along(distance, -PIER_DEPTH, upright=True), None)
ifcopenshell.api.alignment.add_positioning_referent(
    model, name="Pier 1 1+180.000", alignment=alignment, distance_along=distance, station=PIER_STATION,
    positioned_product=pier)
representation = ifcopenshell.api.geometry.add_wall_representation(
    model, context=body, length=1.2, height=PIER_DEPTH - 0.5, thickness=width + 0.5)
ifcopenshell.api.geometry.assign_representation(model, product=pier, representation=representation)
```

Three things to notice:

- **The station becomes a distance** with `distance_along_from_station`, so the pier's position is written in the alignment's own terms. Here it's 180.0 m, since the alignment starts at 1+000.
- **`upright`** gives the placement a vertical z axis. Without it, an element on a linear placement leans with the road's gradient, which is right for a kerb and wrong for a pier.
- **The positioning referent** records, on the alignment, that *Pier 1* is positioned at 1+180. Anyone reading the alignment finds the pier there, and the referent's name is what a drawing labels.

The pier lands in the 80 m arc, so it stands turned about 11° off the grid, square to the road, from −4.66 to −0.16 m.

One detail of where it lands. The offset of 5 m down is measured in the road's own frame, square to the alignment, not plumb. On the 1.06 % grade at 1+180 that puts the pier's top 53 mm further along the road than the centreline point at 1+180: (238.484, 69.262) against (238.473, 69.209). For a pier that's within tolerance; for something that must be on the station exactly, give it no vertical offset and let its own shape go down from the road.

## Change the design, and the pier follows

Linear placement earns its keep when the design changes. Rebuilding the road with the second curve's radius at 100 m instead of 80 m, and nothing else changed:

| | R 80 m | R 100 m |
| --- | --- | --- |
| Alignment length | 260.890 m | 259.906 m |
| Pier 1, at 1+180 | (238.484, 69.262) | (237.296, 70.358) |
| Pier 1, turned off the grid | 11.21° | 13.38° |

The pier moved 1.6 m and turned 2.2° to stay square to the road at its station, with no change to the pier's own code. The profile followed too: the script ends it at the plan's new length. Had the pier been placed in project coordinates, it would now be beside the road. That's the argument for placing infrastructure by station: what the designer fixes is "the pier at 1+180", and the coordinates follow from it.

What doesn't follow is anything placed by coordinates from the old design: a drainage run drawn in another model, say, or a setting-out table already sent to site. Linear placement keeps the model consistent with itself, not with copies of it.

## Setting out from the model

The site engineer doesn't want the alignment: they want coordinates to set out. [`setting-out/setting_out.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-road/setting-out/setting_out.py) evaluates the gradient curve every 20 m and where each segment starts, and writes the station, the point in project coordinates, the same point in map coordinates and NHN heights, and the road's direction there:

```python
for distance in sorted(distances):
    matrix = A.evaluate_representation(curve, min(distance, length)).T                # rows to columns
    x, y, z = matrix[:3, 3]
    e, n, h = G.auto_xyz2enh(model, x, y, z)
    bearing = math.degrees(math.atan2(matrix[0, 0], matrix[1, 0])) % 360        # from the project's +y, clockwise
```

`evaluate_representation` gives a 4 × 4 placement at any distance along the curve: its position, and its x axis along the road. It returns the matrix with its rows and columns the other way round from IfcOpenShell's placement helpers, hence the `.T`; without it, every point comes out at the origin.

```text
$ python setting_out.py RD-01-road.ifc setting-out.csv
  1+000.000 LINE            95.000   -6.000  -0.300   451654.683  5429017.692  107.200   90.00
  1+020.000                115.000   -6.000  -0.300   451674.667  5429016.890  107.200   90.00
  …
  1+061.350 CIRCULARARC    156.350   -6.000  -0.300   451715.983  5429015.230  107.200   90.00
  1+080.000                174.701   -3.125  -0.300   451734.435  5429017.367  107.200   72.19
  …
  1+180.000                238.473   69.209   0.339   451801.059  5429087.083  107.839   11.21
  1+195.654 LINE           240.000   84.764   0.505   451803.208  5429102.564  108.005    0.00
  …
  1+260.890 END            240.000  150.000   1.200   451805.826  5429167.747  108.700    0.00
```

Read it against the design. The first straight runs due east (90°) at 107.20 NHN. The first curve starts at 1+061.350, the length of the first straight in the table above. The road levels off north (0°) after the second curve, and reaches 108.70 NHN at the end, 1.20 m above ±0.00. At 1+180 the bearing is 11.21°, which is the pier's turn.

The map coordinates come through the model's map conversion, whose scale is 1.0 ([Chapter 97](97-gis-and-cityjson.md#check-the-georeferencing)). Over the road's 261 m, the projection's scale factor makes the grid distance about 97 mm shorter than the ground distance. A surveyor setting out from map coordinates over that length needs to know that: send the table with a note of the scale, and let the surveyor apply it, or set the map conversion's scale with them before the table is made.

### The road against the ground, in QGIS

The setting-out table says where the road goes. It doesn't say how it meets the ground, and nothing in `RD-01-road.ifc` does: the model has no terrain. The state's terrain model does. `project/visual/context/data/` holds the LGL's DGM1 round the site, averaged to a 2 m grid ([Chapter 82](../part-12-construction-and-operation/82-visualisation-in-practice.md)), and QGIS can read the road's points onto it.

Run the setting-out script again every 2 m, then hand the table to QGIS:

```text
$ python setting_out.py RD-01-road.ifc road-profile.csv 2
$ python-qgis road_terrain.py road-profile.csv ../../visual/context/data/RHQ-DGM1-2m.asc.gz out \
      ../../harbour/survey/RHQ-VMW-ZZ-ZZ-SU-SIT-0001.csv
```

[`setting-out/road_terrain.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-road/setting-out/road_terrain.py) loads the table as a point layer from its easting and northing columns, and the compressed grid directly through GDAL's `/vsigzip/`, giving it EPSG:25832, since an ASCII grid carries no coordinate system. One Processing algorithm does the work:

```python
sampled = processing.run("native:rastersampling", {"INPUT": points, "RASTERCOPY": terrain, "COLUMN_PREFIX": "ground",
                                                   "OUTPUT": "memory:"})["OUTPUT"]
```

*Sample raster values* adds the cell's value under each point as `ground1`. Design level minus ground is how far the road is above the ground, written to `road-ground.csv` and grouped into stretches:

```text
136 points, 136 on the terrain model
road above the ground by -0.06 to +4.57 m
terrain model against 212 surveyed ground points: median +0.17 m, half within 0.26 m, 90 % within 0.49 m
  1+000.000 to 1+132.000  within 0.3 m of the ground
  1+134.000 to 1+136.000  0.3 to 2 m above
  1+138.000 to 1+142.000  within 0.3 m of the ground
  1+144.000 to 1+144.000  0.3 to 2 m above
  1+146.000 to 1+240.000  more than 2 m above
  1+242.000 to 1+260.890  0.3 to 2 m above
drew out\road-on-terrain.png at 1:2,000
```

![Diagram 93-03 · The road's points every 2 m on the shaded terrain, with 0.5 m contours: grey where the road is within 0.3 m of the ground, red over the basin, more than 2 m above it, and orange at the quay edges and on the north side, 0.3 to 2 m above](images/93-03-road-on-terrain.png){ width="800" }

Read it as a designer would.

- **The first 142 m follow the ground.** The road sits within 0.3 m of the existing street, which is what a pavement laid on the old one does. No earthworks.
- **The basin, 1+146 to 1+240, is the bridge.** The terrain model's level over the water is 103.85, a water level, not the bed; the road is up to 4.57 m above it. That's the bridge's clearance over the water, not an embankment. The orange points at 1+134 and 1+144 are the south quay's edge falling away under the 2 m cells.
- **The north end needs a ramp.** From 1+242 the road is 1.2 to 1.3 m above the north quay, because the profile climbs at 1.06 % to 108.70 and the quay stays at about 107.4. Either the road continues on an embankment with an abutment at the north edge, or the profile comes down. That's a question for the road designer, and it came out of two files neither of which knew about the other.
- **Trust it to a few decimetres.** The third line compares the terrain model with the surveyor's 212 ground points ([Chapter 45](../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md)): the 2 m grid is 0.17 m high in the middle, and 90 % of the points are within 0.49 m. A 2 m average of a 1 m model blurs kerbs and edges. The "within 0.3 m" band is at the edge of what the grid can tell you; for earthworks quantities, use the survey.

The map is a print layout, as in [Chapter 97](97-gis-and-cityjson.md#open-it-in-qgis): GDAL's hillshade and contours of the same grid underneath, the road's points classified by the same expression, `"nhn" - "ground1"`, and a legend that lists only the road's classes. The empty class, below the ground, stays in the legend on purpose: it says that nothing fell in it.

## Check it in Bonsai

Open `RD-01-road.ifc`. The alignment draws as a line through the road; the pavement and the pier are where the script put them; the two referents are empties on the line at 1+000 and 1+180. In *Project Overview › Spatial Decomposition*, the site holds the road, with its carriageway, and the bridge, with its pier.

![Screenshot 93-02 · Spatial Decomposition on RD-01: the site holding the Basin bridge, with Pier 1, and the Hafenstraße extension, with its Carriageway; below, the model's classes, from IfcAlignment and its 10 segments to IfcCourse](images/93-02-spatial-decomposition.png){ width="800" }

Federate it with the architecture model as you would a consultant's ([Chapter 66](../part-10-coordination-in-practice/66-federating-in-the-viewer.md)): the road starts 6 m east of Building B's east wall, on the street's line, because both models use the same georeferencing.

## Check your work

| Check | Expected |
| --- | --- |
| `RD-01-road.ifc` | IFC4X3_ADD2; validates without errors |
| Alignment | 260.89 m; horizontal and vertical layouts as in the table above; *STATION* referent 1+000 |
| Pavement | Top surface 1,695.8 m² |
| Pier 1 | Positioning referent 1+180; placed 180.0 m along, 5 m below the road, upright |
| Setting out | 1+000 at (95.000, −6.000), 107.20 NHN; 1+180 bearing 11.21°; end at (240.000, 150.000), 108.70 NHN |
| Road against the terrain | 136 points every 2 m; within 0.3 m of the ground to 1+142; up to 4.57 m above over the basin; 1.2 to 1.3 m above the north quay |

## Common problems

**The alignment is a thousand times too small.**
: The project is in millimetres, IfcOpenShell's default. Assign metres before creating the alignment: `assign_unit(model, length={"is_metric": True, "raw": "METERS"})`.

**The road stops before the end of the plan.**
: The profile is shorter than the plan. The gradient curve ends where the shorter layout does: end the profile at the horizontal length.

**`Attribute not optional` on `IfcRoadPart.UsageType`.**
: IFC4X3 requires it. Set `LONGITUDINAL`, `LATERAL` or `VERTICAL`.

**The pier leans.**
: Its linear placement follows the gradient. Give the `IfcAxis2PlacementLinear` a vertical `Axis`.

**Every setting-out point is at the origin.**
: `evaluate_representation`'s matrix is the transpose of the placement helpers': its position is in the last row. Transpose it.

**Import Alignment CSV fails with "radii should have two fewer elements".**
: Each line needs a third value after its last point ([E-38](../appendices/upstream-errata.md)).

## Checkpoint

`project/harbour-road/RD-01-road.ifc`: the Hafenstraße extension's alignment, pavement and the basin bridge's first pier, and in `setting-out/`, `setting_out.py`, `alignment_figure.py`, `road_terrain.py`, and the 2 m profile and its levels against the ground, `road-profile.csv` and `road-ground.csv`. The radius of 100 m was a test: the model keeps 80 m.

## Next

[Chapter 94](94-geotechnics-and-site.md) looks underground: boreholes and the terrain.

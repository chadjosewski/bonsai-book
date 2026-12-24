---
shots:
- id: 96-01
  file: images/96-01-scan-deviation.svg
  kind: diagram
  status: manual
  note: project/harbour-site/scan/deviation_map.py, on the scan and ARC-08-warehouse-existing.ifc
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [117 · Point clouds and survey-to-BIM](../v1-5-part-15/117.md).

# 96. Point clouds and survey-to-BIM

--8<-- "tested-on.md"

The warehouse at the Rheinhafen Quarter was built in 1928. Its drawings, if they survive, show the building its architect meant; a laser scan shows the one that was built and then stood for a century. **Survey-to-BIM** is the work between the two: getting the scan into the same coordinates as the model, modelling from it, and above all checking the model against it, so the design isn't built on dimensions the building doesn't have. This chapter brings a scan of the warehouse's walls into Bonsai, measures how far each wall is from where Chapter 45's model put it, and turns the differences into decisions. By the end you'll have `SIT-02-scan.ifc`, the scan itself, and a short list of what the model got wrong.

## Concepts

### Scan data

| Format | What it is | In Blender 5.2 and Bonsai 0.9 |
| --- | --- | --- |
| **E57** | The vendor-neutral exchange format for scans: points, intensities, colours, and the scanner's positions | Not read; convert it first |
| **LAS / LAZ** | Point clouds from surveying and LiDAR, LAZ being compressed | Not read; convert it first |
| **PLY** | A simple file of points (and optionally faces), ASCII or binary | Blender imports it: *File › Import › Stanford PLY* |
| **IFC point cloud** | Points in an IFC file, as a `PointCloud` representation of an element | Bonsai shows it as points |

Open-source tools such as CloudCompare and PDAL convert between the first three; the surveyor's own software usually exports PLY as well. Whatever the format, check the scan's coordinates before anything else: a scan is registered in the surveyor's coordinate system, which must be the project's, or be converted to it, as the boreholes' map coordinates were in [Chapter 94](94-geotechnics-and-site.md).

### What goes where

A scan is huge: tens of millions of points for one building is normal. It isn't model data, and it doesn't belong in the IFC model the design team edits. Keep the scan as the surveyor delivered it, beside the model, and put into IFC only what's needed for reference: a thinned-out copy, or the measurements taken from it.

### Two jobs: model from it, check against it

**Modelling from a scan** means placing walls, floors and openings where the points say they are. **Checking against a scan** means measuring how far a model already made is from the points. For an existing building that's been modelled from old drawings and a few tape measurements, as the warehouse was in [Chapter 45](../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md), the check comes first: it says which parts of the model can be trusted.

## The scan

The surveyor scanned the warehouse from outside in February 2026, before the refurbishment. This book can't distribute a real scan, so build step 2 of the site model, [`s02_scan.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-site/build/s02_scan.py), makes one: points on the outer faces of the warehouse walls as modelled, 120 per square metre with 3 mm of noise, and two things a real 1928 building might have that its model doesn't. You'll find them without being told which.

```python
def scan():
    rng = np.random.default_rng(1928)
    triangles, normals = wall_faces()
    points = []
    for (a, b, c), n in zip(triangles, normals):
        area = np.linalg.norm(np.cross(b - a, c - a)) / 2
        count = rng.poisson(area * DENSITY)
        r1, r2 = rng.random(count), rng.random(count)
        flip = r1 + r2 > 1
        r1[flip], r2[flip] = 1 - r1[flip], 1 - r2[flip]
        p = a + np.outer(r1, b - a) + np.outer(r2, c - a)
        p += np.outer(rng.normal(0.0, NOISE, count), n)
        if n[1] < -0.99:
            p[:, 1] -= SOUTH_OFFSET
        if n[0] > 0.99:
            p[:, 0] += EAST_LEAN * p[:, 2]
        points.append(p)
    return np.vstack(points)
```

It writes the whole scan as the surveyor would deliver it, [`scan/RHQ-VMW-warehouse-scan.ply`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-site/scan/RHQ-VMW-warehouse-scan.ply): 76,377 points in project coordinates, with holes at the windows and both loading doors. One point in ten goes into the site model as a point cloud:

```python
def build(model):
    points = scan()
    write_ply(PLY, points)
    body = ifcopenshell.util.representation.get_context(model, "Model", "Body", "MODEL_VIEW")
    cloud = ifcopenshell.api.root.create_entity(model, ifc_class="IfcAnnotation",
                                                name="Laser scan, warehouse exterior, 2026-02 (1 point in 10)")
    cloud.ObjectType = "POINTCLOUD"
    site = model.by_type("IfcSite")[0]
    ifcopenshell.api.spatial.assign_container(model, products=[cloud], relating_structure=site)
    cloud.ObjectPlacement = model.createIfcLocalPlacement(None, model.createIfcAxis2Placement3D(
        model.createIfcCartesianPoint((0.0, 0.0, 0.0))))
    sample = np.round(points[::10], 4)
    representation = model.createIfcShapeRepresentation(body, "Body", "PointCloud",
                                                        [model.createIfcCartesianPointList3D(sample.tolist())])
    ifcopenshell.api.geometry.assign_representation(model, product=cloud, representation=representation)
    return model
```

IFC4 has no class for a point cloud, so it's an `IfcAnnotation`, information rather than a physical thing, with its `ObjectType` saying what it is and a `PointCloud` representation: an `IfcCartesianPointList3D`.

## Look at it in Bonsai

Open `ARC-08-warehouse-existing.ifc`, then bring in the scan in either form:

- **The IFC point cloud**: link `SIT-02-scan.ifc` ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md)). Bonsai shows the annotation as 7,638 points.
- **The full scan**: *File › Import › Stanford PLY* and choose the PLY. Blender makes a mesh of 76,377 vertices, a plain Blender object with no IFC class, which is right: it's a reference, not part of the model.

Switch the Viewport to X-ray (++alt+z++), look along the south wall from its end, and zoom in: the points float in front of the wall's face. Look at the east gable from the side, and the points leave the wall towards its top. That's what to measure.

## Measure it

[`compare_scan.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-site/scan/compare_scan.py) takes each outer face of the warehouse in the model, collects the scan's points within 150 mm of it and clear of the corners, and fits a plane to them by least squares. The fitted plane's distance from the model's face is described as an offset, a lean with height, and a tilt along the wall:

```python
def main(ply, ifc):
    points = read_ply(ply)
    model = ifcopenshell.open(ifc)
    print(f"{len(points):,} points")
    for name, (normal, on, lo, hi) in faces(model).items():
        normal, on = np.array(normal, float), np.array(on, float)
        distance = (points - on) @ normal                       # outward from the modelled face
        axis = 0 if normal[0] == 0 else 1                      # the horizontal direction along the face
        inside = (points[:, axis] > lo[axis] + NEAR) & (points[:, axis] < hi[axis] - NEAR)   # clear of the corners
        mine = points[(np.abs(distance) < NEAR) & inside]
        # Least squares: the face's distance from the model as a + b·z + c·(position along it).
        along = mine[:, axis]
        design = np.column_stack([np.ones(len(mine)), mine[:, 2], along - along.mean()])
        (a, b, c), *_ = np.linalg.lstsq(design, (mine - on) @ normal, rcond=None)
        residual = np.std((mine - on) @ normal - design @ np.array([a, b, c]))
        bottom, top = a + b * mine[:, 2].min(), a + b * mine[:, 2].max()
        flag = "  <-- check" if max(abs(bottom), abs(top)) > TOLERANCE else ""
        print(f"{name:<6} {len(mine):>6} points: {bottom * 1000:+5.0f} mm at the bottom, {top * 1000:+5.0f} mm at "
              f"{mine[:, 2].max():.1f} m; lean {b * 1000:+.1f} mm/m; scatter {residual * 1000:.1f} mm{flag}")
```

```text
$ python compare_scan.py RHQ-VMW-warehouse-scan.ply ARC-08-warehouse-existing.ifc
76,377 points
south   22768 points:   +45 mm at the bottom,   +45 mm at 8.4 m; lean +0.0 mm/m; scatter 3.0 mm  <-- check
north   22728 points:    -0 mm at the bottom,    -0 mm at 8.4 m; lean +0.0 mm/m; scatter 3.0 mm
west    14711 points:    -0 mm at the bottom,    +0 mm at 11.3 m; lean +0.0 mm/m; scatter 3.0 mm
east    14981 points:    +0 mm at the bottom,   +45 mm at 11.4 m; lean +4.0 mm/m; scatter 3.0 mm  <-- check
```

Read it as a surveyor would:

- **Scatter 3.0 mm** on every face is the scan's own noise. If it were much larger, the face wouldn't be flat, or the points would include something else: a downpipe, a reveal, a neighbouring face. That's why the script stays clear of the corners: an early version that didn't had 9 to 14 mm of scatter, from the next wall's points.
- **The south wall is 45 mm further out than modelled**, top and bottom: the whole face is out, not leaning. The building is 45 mm wider than Chapter 45's tape measurements made it, or the south wall is thicker.
- **The east gable leans out 4 mm per metre**, 45 mm at its peak. A brick gable that's moved that far over a century has probably lost its restraint at roof level.
- **The north and west walls agree with the model** to the millimetre.

### See it

Numbers per face say how much; a picture says where. [`deviation_map.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-site/scan/deviation_map.py) colours each 250 mm square of a face by the scan's mean distance from the modelled face: red where the wall is further out than modelled, blue where it's further in, grey where they agree. It uses the same face selection as `compare_scan.py`, clear of the corners:

![Diagram 96-01 · The scan's distance from the model: the south face is evenly 45 mm out; the east gable is right at its foot and 45 mm out at its peak](images/96-01-scan-deviation.svg)

The south face is one even colour from bottom to top. The whole face is out by the same amount. The east gable shades from grey at its foot to red at its peak, which tells you it leans. The diagram comes from the earlier rectangular study. In the current scan the gaps follow the round heads. A few isolated white squares are chance gaps between samples.

### The openings

The scan can also check the model's 36 windows and two loading doors. Where there's an opening, the scan has no points on the face. [`openings_from_scan.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-site/scan/openings_from_scan.py) finds those gaps on each face, on a 200 mm grid, ignoring gaps of less than about half a square metre and the open sky above the gables. Then measure the jambs below the middle of the gap, where the sides are straight. For a semicircular window, half their separation gives the radius *r*. Use the nearest masonry below the gap for the sill.

A loading bay has no masonry below the opening. Use the survey baseline for its threshold. Sample the head near the centre and again at about three quarters of the half-span. If the second point is *d* across and *s* lower, the radius of this shallow arc is `(d² + s²) / (2s)`. Compare the result on the two long walls at x = 83 m.

At the head, a point to one side of the centre lies lower than the crown. Take its horizontal distance *d* from the centre. Add `r − √(r² − d²)` to its height and keep the lowest crown implied by the masonry above the gap. Skip a gap if you lack points to measure an edge. Match each measured gap to a different opening on the same face.

```text
$ python openings_from_scan.py RHQ-VMW-warehouse-scan.ply ARC-08-warehouse-existing.ifc
south: 16 openings in the scan, 16 in the model
   58.16 to  59.80, 0.90 to 3.69: 1.64 x 2.79 m, the model's 1.60 x 2.80 m
   58.20 to  59.82, 5.00 to 7.99: 1.63 x 3.00 m, the model's 1.60 x 3.00 m
…
   81.20 to  84.80, 0.00 to 3.14: 3.60 x 3.14 m, the model's 3.60 x 3.15 m
…
north: 16 openings in the scan, 16 in the model
west: 3 openings in the scan, 3 in the model
east: 3 openings in the scan, 3 in the model
Largest difference at an opening's edge: 38 mm
```

All 38 gaps have a match. The largest difference at an edge is 38 mm. The last sampled point can fall several centimetres short of an edge, so record the tolerance alongside the count.

That's a useful negative result. The south wall's 45 mm is out of its plane, not along it, so the windows still line up: moving the wall won't move them along the façade.

Try measuring the head as if it were level. Points on the shoulders pull the result down. The semicircle works because the survey brief gives us that shape. For a segmental arch, measure the rise separately before fitting a curve.

### How many points does a check need?

A scan is ordered by density, and density costs: time on site, file size, and the minutes every tool takes to read the file. The warehouse's scan has 120 points per square metre, about one every 90 mm. Is that more than the two checks need, or less? [`thin_scan.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-site/scan/thin_scan.py) answers by experiment: it keeps a random share of the points, from all of them down to one in a hundred, and runs both checks on what's left. The opening search runs twice, once on its 200 mm grid as it is, and once with the grid widened as the points thin, to keep about five points per cell:

```text
$ python thin_scan.py RHQ-VMW-warehouse-scan.ply ARC-08-warehouse-existing.ifc
                        Walls            Openings, 0.2 m grid        Openings, widened grid
  Kept   Points  South (mm)  East lean   Found  False  Edge mm    Grid   Found  False  Edge mm
  100%   76,377       +45.0      +3.99   38/38      0       38   0.20m   38/38      0       38
   50%   38,311       +45.0      +3.99   38/38      0       89   0.28m   38/38      0      126
   20%   15,254       +44.9      +4.00   19/38     43      319   0.45m   38/38      0      305
   10%    7,665       +45.2      +4.02    0/38      5        -   0.63m   38/38      0     1022
    5%    3,905       +44.9      +3.94    0/38      0        -   0.89m   11/38      0      919
    2%    1,513       +44.9      +3.95    0/38      0        -   1.41m    0/38      1        -
    1%      816       +44.9      +3.93    0/38      0        -   2.00m    0/38      0        -
```

The two checks need very different scans:

- **The walls need few points.** At 1% the fit uses 816 points. It still puts the south wall 45 mm out and recovers a lean of 3.93 mm/m on the east gable.
- **The openings need density.** At half density both grids find all 38. The fixed grid gives an 89 mm edge error. The wider grid gives 126 mm. At 20% the fixed grid finds just 19 real openings.
- **Check the error alongside the count.** At 10% the wider grid finds all 38 and still misplaces an edge by 1.022 m. Keep the full scan for the jambs and crowns.

So the scan's specification follows from the checks it's for. Say in the survey brief what has to be checked to what tolerance, and let the surveyor choose the density; a brief that only says "scan at high density" pays for points the wall check doesn't need and may still not get the edges the opening check does.

## Decide what to do about it

A scan check produces questions, not edits. For each finding, who decides, and what changes in the model:

**The south wall's position.** Ask the architect to confirm the surveyed thickness at a reveal before changing the model. For this exercise, move the two south walls 45 mm south (++g++ ++y++ `-0.045` ++enter++). Check their windows and brick returns. The room areas behind the walls grow by about 1.4 m² ([Chapter 56](../part-8-data-that-works/56-area-measurement.md)).

Before moving them in the model, check the move against the scan, in a copy:

```python
for wall in model.by_type("IfcWall"):
    if (wall.Name or "").startswith("Warehouse wall south"):
        matrix = ifcopenshell.util.placement.get_local_placement(wall.ObjectPlacement)
        matrix[1, 3] -= 0.045
        ifcopenshell.api.geometry.edit_object_placement(model, product=wall, matrix=matrix, is_si=True)
model.write("ARC-08-south-moved.ifc")
```

```text
$ python compare_scan.py RHQ-VMW-warehouse-scan.ply ARC-08-south-moved.ifc
south   22768 points:    -0 mm at the bottom,    +0 mm at 8.4 m; lean +0.0 mm/m; scatter 3.0 mm
north   22728 points:    -0 mm at the bottom,    -0 mm at 8.4 m; lean +0.0 mm/m; scatter 3.0 mm
west    14759 points:    -0 mm at the bottom,    +0 mm at 11.3 m; lean +0.0 mm/m; scatter 3.0 mm
east    15033 points:    +0 mm at the bottom,   +45 mm at 11.4 m; lean +4.0 mm/m; scatter 3.0 mm  <-- check
```

The south face now agrees, and only the gable is flagged. The west and east faces have a few more points than before: they're 45 mm longer, so more of them falls clear of the corners. Make the move in Bonsai, where the windows and everything that depends on the wall go with it, and run the comparison once more on the saved model.

**The east gable's lean.** Not the architect's to decide: it's the structural engineer's, because the refurbishment puts a new steel roof on the gable ([Chapter 46](../part-7-a-larger-project/46-phasing.md)). Don't model the lean as a sloping wall: the model's walls are vertical layers, and the lean is a condition, not a design. Record it where the engineer will find it: a BCF topic for SRG with a viewpoint on the gable, the script's output, and the question of whether the gable needs restraining to the new roof.

**The scan in the record.** Keep the PLY with the survey's other deliverables, in the project's survey folder, and the thinned IFC point cloud in the site model, so anyone who opens the federated model can see what the walls were measured against.

## Check your work

| Check | Expected |
| --- | --- |
| `SIT-02-scan.ifc` | One `IfcAnnotation` with a `PointCloud` representation of 7,638 points |
| `RHQ-VMW-warehouse-scan.ply` | 76,377 points, binary, in project coordinates |
| The comparison | South +45 mm throughout; east gable leaning +4.0 mm/m; north and west within 1 mm; scatter 3.0 mm everywhere |
| The openings | 16, 16, 3 and 3, all matching the model within 38 mm |
| South wall moved 45 mm | South within 1 mm; only the east gable flagged |

## Common problems

**The scan is hundreds of metres or kilometres from the model.**
: It's in the surveyor's coordinates. Ask for it in the project's, or convert it with the project's map conversion, as in Chapter 94.

**Blender hangs importing the scan.**
: A full scan is too many points for one Blender object. Thin it in the surveyor's software or with PDAL or CloudCompare before importing, or import a region at a time.

**The fitted face is several centimetres out, with a large scatter.**
: The points include more than the face: the corner of the next wall, a reveal, a downpipe or vegetation. Narrow the selection, as the script does at the corners.

**Openings come out larger than they are.**
: An edge is where the points stop, so a gap always measures a little large. By how much depends on the scan's density. Use more points per edge, or a denser scan, not a smaller grid.

**A gap is found where there's no opening.**
: Something hid the wall from the scanner: a tree, a parked lorry, a scaffold. Check it in the point cloud before modelling anything there.

**The PLY won't load in the script.**
: The script reads binary little-endian files with three float coordinates. A file with colours, normals or doubles needs its header read properly; a library such as `plyfile` does that.

## Checkpoint

`project/harbour-site/SIT-02-scan.ifc`; the scan, `project/harbour-site/scan/RHQ-VMW-warehouse-scan.ply`; and in `scan/`, the comparison `compare_scan.py`, `deviation_map.py` and `openings_from_scan.py`. The architecture model isn't changed here: moving the south walls is the architect's edit, in Bonsai.

## Next

[Chapter 97](97-gis-and-cityjson.md) looks the other way: from the site out to its city, with GIS data and CityJSON.

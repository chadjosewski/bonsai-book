---
shots:
- id: 65-01
  file: images/65-01-site-plan-with-survey.png
  checkpoint: ARC-25-linked
  drawing: SITE PLAN
  px_per_mm: 8
  setup: |
    C.consultants()
    C.link("../harbour-site/SIT-01-survey.ifc")
    bpy.context.scene.DocProperties.should_draw_linked_projects = True
    C.create_drawing("SITE PLAN")
  kind: ui
  status: recipe
  project: harbour
- id: 65-02
  file: images/65-02-south-elevation-with-survey.png
  checkpoint: ARC-25-linked
  drawing: SOUTH ELEVATION
  px_per_mm: 3
  setup: |
    C.consultants()
    C.link("../harbour-site/SIT-01-survey.ifc")
    bpy.context.scene.DocProperties.should_draw_linked_projects = True
    C.create_drawing("SOUTH ELEVATION")
  kind: ui
  status: recipe
  project: harbour
- id: 65-03
  file: images/65-03-survey-changes.svg
  kind: diagram
  status: manual
  note: project/harbour-site/reissue/survey_changes.py, P01 against P02
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [79 · Drawing linked models](../v1-5-part-09/079.md).

# 65. Drawing linked models

--8<-- "tested-on.md"

The site plan from [Chapter 59](59-interior-elevations-details-site.md#the-site-plan) shows the buildings floating on white paper: the ground, the trees and the quay wall are in the surveyor's model, not the architect's. Copying them in would make KMU responsible for the surveyor's data, and it would be out of date at the surveyor's next issue. Instead, link the surveyor's model and let Bonsai draw it, live, into the drawings that need it. In this chapter you'll link `SIT-01-survey.ifc`, decide which drawings show it, and create the site plan and elevations with the ground in them. By the end you'll have the checkpoint `ARC-25-linked.ifc`, and Part 9's design set is complete.

## Concepts

### Linked models are drawn like your own

When Bonsai creates a drawing, it cuts and projects every loaded linked model through the same camera as your own model, and writes the result into the same SVG, styled by the same stylesheet. A linked wall is cut and filled like your wall; a linked tree is drawn in projection like your column. Nothing is copied into your IFC: only the link, a document reference with the file's path, as in [Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md#link-it).

### Which drawings show a link

Three settings decide it, from the broadest to the narrowest:

| Setting | Where | Scope |
| --- | --- | --- |
| **Draw Linked Projects** | *Active Drawing* | Every drawing: draw loaded links, or none. On by default |
| A link's **Include in Drawings** tick | *Active Drawing › Linked Projects to Draw* | That link, in every drawing |
| The drawing's **Include** and **Exclude** filters | *Element Filters* | That drawing: the filters apply to linked elements as well as your own |

The first two aren't saved in the IFC: they're settings of your Blender session, and they apply to every drawing you create. So for "this drawing shows the site, that one doesn't", use the third: each drawing's filters, which are saved with it and apply whenever and by whomever it's created.

### What the surveyor's model holds

| Element | Class | Where |
| --- | --- | --- |
| Existing ground | `IfcGeographicElement`, `TERRAIN` | The whole survey area, from 0 to −0.8 m |
| Plane trees 1–4 | `IfcGeographicElement` | Along the quay, north of the buildings, 13 to 17 m high |
| Quay wall | `IfcWall` | Along the north edge of the survey, y 43 |

Both models share the same map conversion ([Chapter 45](../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md)), so the link needs no transformation: it lands where it belongs.

## Before you link: do the models agree where they are?

"Both models share the same map conversion" is a claim worth checking before you build drawings on it. A survey in other units, another coordinate system or with a different origin will link, but in the wrong place, and the error may be small enough to miss on screen and large enough to matter on site. Compare the two files' placement, from the project folder:

```python
import ifcopenshell
import ifcopenshell.util.unit

def placement(path):
    model = ifcopenshell.open(path)
    conversion = next(iter(model.by_type("IfcMapConversion")), None)
    return {
        "schema": model.schema,
        "unit": ifcopenshell.util.unit.get_project_unit(model, "LENGTHUNIT").Name,
        "crs": conversion.TargetCRS.Name if conversion else None,
        "vertical datum": conversion.TargetCRS.VerticalDatum if conversion else None,
        "eastings": conversion.Eastings if conversion else None,
        "northings": conversion.Northings if conversion else None,
        "height": conversion.OrthogonalHeight if conversion else None,
        "x axis": (conversion.XAxisAbscissa, conversion.XAxisOrdinate) if conversion else None,
        "scale": conversion.Scale if conversion else None,
    }

ours = placement("harbour/ARC-24-schedules.ifc")
theirs = placement("harbour-site/SIT-01-survey.ifc")
differences = [key for key in ours if ours[key] != theirs[key]]
for key in differences:
    print(f"{key}: ours {ours[key]}, theirs {theirs[key]}")
print("Same placement: link with no transformation" if not differences else
      f"{len(differences)} differences: sort them out before linking")
```

For the Rheinhafen Quarter it prints `Same placement: link with no transformation`. Had the surveyor set their false origin 10 m further east, it would print:

```text
eastings: ours 451560.0, theirs 451570.0
1 differences: sort them out before linking
```

What to do depends on what differs. A different **unit** or **schema** is handled by Bonsai when it links. A different origin, rotation or height is not: ask the surveyor to issue the model on the project's agreed georeferencing ([Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md)), which is better than moving the link by hand, because every other consultant links the same file.

Then look at what's in it. A linked model is drawn whole, so it's worth knowing what it holds and where before it appears on twenty drawings. This lists every element with its extent in the project's coordinates:

```python
import collections
import ifcopenshell
import ifcopenshell.geom
import numpy as np

model = ifcopenshell.open("harbour-site/SIT-01-survey.ifc")
settings = ifcopenshell.geom.settings()
settings.set("use-world-coords", True)
counts = collections.Counter(e.is_a() for e in model.by_type("IfcElement"))
print(dict(counts))
for element in model.by_type("IfcElement"):
    verts = np.array(ifcopenshell.geom.create_shape(settings, element).geometry.verts).reshape(-1, 3)
    low, high = verts.min(axis=0), verts.max(axis=0)
    print(f"{element.is_a():<22}{element.Name:<18}x {low[0]:6.1f} to {high[0]:6.1f}  "
          f"y {low[1]:6.1f} to {high[1]:6.1f}  z {low[2]:5.1f} to {high[2]:5.1f}")
```

```text
{'IfcWall': 1, 'IfcGeographicElement': 5}
IfcWall               Quay wall         x   -6.0 to  104.0  y   43.0 to   44.2  z  -6.0 to  -0.8
IfcGeographicElement  Existing ground   x   -6.0 to  104.0  y   -8.0 to   43.0  z  -0.8 to   0.0
IfcGeographicElement  Plane tree 1      x    5.3 to   14.7  y   34.1 to   42.9  z  -0.7 to  13.3
IfcGeographicElement  Plane tree 2      x   24.9 to   35.1  y   33.6 to   43.4  z  -0.7 to  14.3
IfcGeographicElement  Plane tree 3      x   58.0 to   70.0  y   32.8 to   44.2  z  -0.7 to  16.1
IfcGeographicElement  Plane tree 4      x   77.7 to   86.3  y   34.4 to   42.6  z  -0.7 to  12.6
```

That's the table in [What the surveyor's model holds](#what-the-surveyors-model-holds), from the file itself: the ground from 0 down to −0.8 m, trees up to 16.1 m above ±0.00, the quay wall at y 43. It also shows what the drawings will need: the ground covers the whole site at and just below ±0.00, so it will be in projection on every plan, which is why the plans exclude it below. Run it on each new issue from the surveyor, and a tree that has moved, or a ground that has dropped a metre, shows before it's on a sheet.

## Link the survey

If you're starting here, open `ARC-24-schedules.ifc`.

1. In *Project Overview › Links*, click **Link IFC**, and choose `SIT-01-survey.ifc`. In the repository it's in `project/harbour-site/`, beside the architecture's folder. Leave **Use Relative Path** ticked, so the link is stored as `../harbour-site/SIT-01-survey.ifc` and still works when the project folder moves.
2. The terrain, the trees and the quay wall appear around the buildings. The ground's top is at the buildings' ±0.00 along the street, and the yard falls slightly to the quay.

## Decide which drawings show it

Go through the set by kind:

| Drawings | Show the survey? | How |
| --- | --- | --- |
| Site plan | Yes: it's what the site plan is for | Nothing to do |
| Elevations and sections | Yes: the ground line and the trees in front and behind | Nothing to do |
| Building plans | No: the terrain under the ground floor would be drawn in projection, and the trees on the plans' edges | Add `IfcGeographicElement` to each plan's **Exclude** filter |
| Details, interior elevations | Not reached: their cameras don't see the survey's elements | Nothing to do |

The plans' exclude filter is the one from [Chapter 58](58-view-setup.md#change-a-setting-on-every-plan); add the new class to it on every plan except the site plan, the same way, in the Python Console:

```python
import bonsai.tool as tool
import ifcopenshell.api.pset
import ifcopenshell.util.element as U

model = tool.Ifc.get()
for camera in model.by_type("IfcAnnotation"):
    pset = U.get_pset(camera, "EPset_Drawing") or {}
    if camera.ObjectType == "DRAWING" and pset.get("TargetView") == "PLAN_VIEW" and camera.Name != "SITE PLAN":
        ifcopenshell.api.pset.edit_pset(model, pset=model.by_id(pset["id"]),
                                        properties={"Exclude": pset["Exclude"] + " + IfcGeographicElement"})
```

The quay wall is outside every plan's extents, so it needs no rule. If it weren't, `IfcWall, Name="Quay wall"` would exclude it, and only it.

## Create the site plan and the elevations

1. Activate `SITE PLAN` and check **Draw Linked Projects** in *Active Drawing*, with the survey ticked under **Linked Projects to Draw**.
2. Create it. The ground fills the plot, the four trees stand along the quay with their crowns, and the quay wall closes the site to the north. The cycle stands and the revision cloud from [Chapter 60](60-annotation-at-scale.md) are where they were.
3. Create the four elevations. Each now stands on the ground, with the trees in projection behind or in front.

The north elevation is seen from the quay, through the trees: their crowns cover part of the façade. That's what someone on the quay would see. If the drawing's purpose is the façade, not the view, exclude the trees from that drawing only, with an exclude filter on `IfcGeographicElement, Name=/Plane tree.*/`.

!!! tip "Style the linked model"
    Linked elements get the same kinds of class as your own: on the site plan the terrain and the trees are drawn as `IfcGeographicElement material-null projection`, and the quay wall as `IfcWall material-null projection`. Draw them lighter than the building with rules in `kmu.css` ([Chapter 61](61-drawing-styles-per-scale.md)), for example `.IfcGeographicElement.projection { stroke: #777777; stroke-width: 0.13; }`. That rule styles the ground and the trees alike, because they're the same class with no material: to tell them apart, the surveyor would need to give them materials, which is worth asking for.

![The site plan with the survey drawn: the terrain, the four plane trees and the quay wall](images/65-01-site-plan-with-survey.png)

![The south elevation standing on the ground, with the trees in projection](images/65-02-south-elevation-with-survey.png)

## More than one link

Part 10 links the four consultants' models as well: structure, mechanical, plumbing and electrical. Each one loaded is drawn into every drawing, which is rarely what the architect's set wants: a plan with every duct on it is the services engineer's drawing, not the architect's.

Decide per link, and per kind of drawing:

| Link | Architect's plans | Sections and elevations | Site plan |
| --- | --- | --- | --- |
| Survey | No | Yes | Yes |
| Structure | Only to check, not in the issued set | Yes, if the structure isn't modelled in the architecture | No |
| Services | No | No | No |

The ticks under **Linked Projects to Draw** are the tool for a link that no drawing in a run should show: untick the services models, and they're loaded for coordination but left out of every drawing. Because the ticks are settings of the session, not of a drawing, a set that needs a link in some drawings and not others is made in two runs: create the drawings that need it with it ticked, then untick it and create the rest. A filter can't do this, because a filter selects by class and property, and a linked column is an `IfcColumn` like your own.

Every loaded link is also cut through every camera, which takes time. Unloading the links a run doesn't need is the quickest way to speed up a batch of drawings.

## When the surveyor issues a new model

Replace `SIT-01-survey.ifc` with their new file, under the same name, and reload the link in *Links*. Create the drawings that show it again. Nothing in your model changes, because nothing of theirs is in it: that's the point of linking.

If the new file has a new name, such as `SIT-02-survey.ifc`, relink: **Unlink** the old one, **Link IFC** the new. The drawings' filters still apply, because they select by class, not by file.

### Check what changed before you draw from it

Linking makes a reissue cheap to take, which is also its risk: the next run of drawings shows whatever the surveyor changed, whether anyone noticed or not. A transmittal usually says "revised after site clearance" and little more. Before replacing the file, find out what that means.

[`reissue/survey_changes.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-site/reissue/survey_changes.py) compares two issues of a model. To try it, [`make_p02.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-site/reissue/make_p02.py) makes a second issue of the survey, P02, of the kind a return visit produces: one tree re-measured, another's height corrected, and the ground re-surveyed where an old concrete hardstanding north of Building A has been broken out. Run both from `project/harbour-site/reissue`:

```text
$ python make_p02.py ../SIT-01-survey.ifc SIT-01-survey-P02.ifc
wrote SIT-01-survey-P02.ifc: tree 4 moved 0.60 m, tree 2 now 16.5 m high, 7 ground points 0.15 m lower
$ python survey_changes.py ../SIT-01-survey.ifc SIT-01-survey-P02.ifc changes.svg
Matched 6 of 6: 0 by GlobalId, 6 by class and name
  Plane tree 2: VMW_Tree.Height 15.0 -> 16.5
  Plane tree 4: moved 0.60 m (x +0.60, y +0.00, z +0.00)
Ground: compared on a 0.5 m grid over 5,610 m²; 312.8 m² moved more than 20 mm
  from x 19.8 to 48.8, y 17.2 to 35.2; lowest -0.150 m, highest +0.000 m
  volume between the two: -26.6 m³ lower, +0.0 m³ higher
drew changes.svg
```

The first line is the one to read first. **No element kept its GlobalId.** A surveyor's software exports a new model from its own database each time, so every element is new to IFC, and a comparison by GlobalId alone, such as IfcDiff's in [Chapter 72](../part-10-coordination-in-practice/72-comparing-issues-with-ifcdiff.md), would report six elements removed and six added. The script falls back on class and name, which holds as long as the surveyor keeps naming the trees the same way. If they renumber them, match by position instead, within a tolerance.

The ground is compared as a surface, not as a list of points: both terrains are sampled on the same 0.5 m grid and subtracted. That's what a drawing will show, and it isn't the same as what the surveyor changed:

![Diagram 65-03 · P02 minus P01 in plan: a blue patch north of Building A where the ground is up to 0.15 m lower, spreading beyond the re-surveyed rectangle along the triangles' edges and reaching nearly to Building A's north wall; tree 4 drawn at its old and new positions, 0.60 m apart; the other trees unchanged](images/65-03-survey-changes.svg)

The surveyor lowered seven points in a 25 × 10 m patch. The ground they make moved over 313 m², from y 17.2 to 35.2, because every triangle with one of those points as a corner tilts down to it from the unchanged points around it. So the change reaches almost to Building A's north wall: right at the wall the ground is 13 mm lower, a metre out 43 mm. That's within a surveyor's tolerance at the wall, but enough to check the falls of the paving that will meet it, and the levels read from the survey in [Chapter 45](../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md#read-the-levels-and-the-trees).

The trees matter differently. Tree 2's height changes no drawing in plan, only the elevations and the sun studies. Tree 4's 0.60 m east moves its root protection area by the same, so [Chapter 45](../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md#the-same-check-in-qgis)'s dig check is worth running again on P02 before the next issue of the external works.

When the report is read and its findings sent back to the design team, replace the file and create the drawings. Keep the report with the transmittal: it's the record of what the next drawing issue took in.

## Check your model

| Check | Expected |
| --- | --- |
| Link | One linked model, `../harbour-site/SIT-01-survey.ifc`, no transformation |
| Plans | Exclude `IfcGeographicElement`, as well as spaces and furniture; the site plan doesn't |
| Site plan | Ground, four trees and the quay wall, with the buildings, cycle stands and revision cloud |
| Elevations | Standing on the ground line |

## Common problems

**A reissued survey shows every element as removed and added again.**
: The surveyor's software exported new GlobalIds. Compare by class and name, as `survey_changes.py` does, not by GlobalId.

**The linked model isn't in the drawing.**
: It isn't loaded (the link is listed but greyed out: load it), **Draw Linked Projects** is off, or the link's tick under **Linked Projects to Draw** is off. Those two are session settings: check them on the computer that creates the drawings.

**The plans are grey all over.**
: The terrain under the ground floor is drawn in projection. Exclude `IfcGeographicElement` from the plans.

**The link is in the wrong place.**
: The two models don't share a map conversion, or one was exported in map coordinates. Check both georeferencing settings ([Chapter 12](../part-2-project-setup/12-georeferencing.md)) before moving the link by hand.

**Someone else's drawings don't show the survey.**
: The link's path is relative to the IFC, and the survey's folder isn't beside theirs. Keep the project's folders together, as in the repository.

**Creating the set takes much longer since Part 10's links were added.**
: Every loaded link is cut through every camera. Unload the links the drawings don't need, or untick them under **Linked Projects to Draw**.

**A consultant's columns appear on the architect's plans.**
: Their model is loaded and ticked. Untick it for the run that creates the plans; a class filter would hide your own columns too.

## Checkpoint

`ARC-25-linked.ifc`: the surveyor's model linked, and drawn into the site plan, elevations and sections but not the building plans. With it, Part 9's design set is complete: twenty-four drawings on twenty-three sheets.

## Next

[Part 10](../part-10-coordination-in-practice/index.md) brings in the consultants' models and coordinates them, starting with [Chapter 66](../part-10-coordination-in-practice/66-federating-in-the-viewer.md).

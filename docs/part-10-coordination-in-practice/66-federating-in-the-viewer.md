---
shots:
- id: 66-01
  file: images/66-01-federated.png
  checkpoint: ARC-25-linked
  crop:
  - 1100
  - 300
  - 2950
  - 1700
  wait: 6
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    C.consultants()
    for path in ("../harbour-str/STR-01-structure.ifc", "../harbour-mec/MEC-01-mechanical.ifc", "../harbour-plu/PLU-01-plumbing.ifc", "../harbour-ele/ELE-01-electrical.ifc"):
        C.link(path)
    C.link("../harbour-site/SIT-01-survey.ifc")
    C.view((22, 8, 4), azimuth=-40, elevation=28, distance=80, overlays=False, xray=True)
  teardown: |
    bpy.ops.bim.new_project(preset="metric_m")
  project: harbour
  kind: ui
  status: recipe
- id: 66-02
  file: images/66-02-links.png
  checkpoint: ARC-25-linked
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    C.consultants()
    for path in ("../harbour-str/STR-01-structure.ifc", "../harbour-mec/MEC-01-mechanical.ifc", "../harbour-plu/PLU-01-plumbing.ifc", "../harbour-ele/ELE-01-electrical.ifc"):
        C.link(path)
    C.tab("PROJECT")
    C.open_panels(["BIM_PT_tab_project_setup"], ["BIM_PT_tab_project_setup", "BIM_PT_links"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_links"])
    C.pscroll(-3000)
  teardown: |
    bpy.ops.bim.new_project(preset="metric_m")
  project: harbour
  kind: ui
  status: recipe
- id: 66-03
  file: images/66-03-federation.svg
  kind: diagram
  status: manual
  note: project/harbour/checks/federation_figure.py, on ARC-25 and the five firms' first issues
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [80 · Federation and coordinate acceptance](../v1-5-part-10/080.md).

# 66. Federating five discipline models in Bonsai Viewer

--8<-- "tested-on.md"

The consultants' first models have arrived: structure from Statik Rhein, mechanical and plumbing from Haustechnik Süd, electrical from Elektroplan KA. With the architecture and the surveyor's site model, that's six files from five firms, and from now on a new version of one of them arrives most weeks. In this chapter you'll set up the job's coordination project in Bonsai Viewer, find out whether every model is where it should be, deal with one that isn't, and set up the weekly review that the rest of Part 10 runs on.

## Concepts

### One Viewer project per job

A Viewer project, an `.ifcfed` file ([Chapter 3](../part-1-foundations/03-bonsai-viewer.md#projects-and-models)), lists the models, their groups and any position corrections. It doesn't contain the models, so it stays small and anyone with the job folder can open it. Keep one per job, at the top of the job folder, and keep the latest model from each firm in a fixed place under it:

```text
rheinhafen/
  RHQ-coordination.ifcfed
  harbour/        ARC  KMU Architekten (ours)
  harbour-str/    STR  Statik Rhein GmbH
  harbour-mec/    MEC  Haustechnik Süd
  harbour-plu/    PLU  Haustechnik Süd
  harbour-ele/    ELE  Elektroplan KA
  harbour-site/   SIT  Vermessung Weber
```

That's the repository's layout too. When a consultant issues a new version, it replaces the old one in their folder (the old one stays in Git, [Chapter 71](71-git-and-revisions.md)), and the project picks it up the next time it's opened.

### Position: trust the georeferencing, check it anyway

All six models carry the same map conversion ([Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md)), so the Viewer places each one by its own georeferencing and they should line up without help. *Should*: a model can carry the right map conversion and still be modelled in the wrong place, for example set out from the wrong height datum. The georeferencing can't catch that; only looking can. So the first thing to do with any new model is to check it against a few known points.

### Corrections are temporary

The Viewer can move a model that's in the wrong place: a **Model Transformation**, saved in the project, not in the file. That lets the review go on today. But the model is still wrong for everyone else who opens it, so every correction comes with a comment to its author, and comes out when the corrected model arrives.

## Set up the project

1. Open Bonsai Viewer. On the **Home** tab, click **New Project**, then **Add Model**, then **Add IFC File**.
2. Add the six files: `ARC-25-linked.ifc`, `STR-01-structure.ifc`, `MEC-01-mechanical.ifc`, `PLU-01-plumbing.ifc`, `ELE-01-electrical.ifc` and `SIT-01-survey.ifc`. Each is processed and cached the first time.
3. In the **Models** panel, right-click empty space and **Add Group** five times: `Architecture`, `Structure`, `Services`, `Site`, and `Archive` for superseded models. Drag each model into its group; mechanical, plumbing and electrical go together under *Services*.
4. Open **Model Settings** (the gear in the Models panel's header). On the **Federation** tab, the **Federated False Origin** holds a point of the first model you added, in map coordinates, and the rotation of its grid north. Set the point to the project's agreed origin instead, grid A/1: **XYZ** 451560, 5429027.5, 107.5 ([Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md)). Leave the rotation: it's the grid's, read from the model.
5. **Save Project › Save Local** as `RHQ-coordination.ifcfed` at the top of the job folder.

![The Links panel: the survey, linked in Chapter 65, and the four consultants' models](images/66-02-links.png)

## Check every model's position

For each model, two quick checks:

1. **Its own georeferencing.** In **Model Settings › Model**, with the model selected in the Models panel, look at **Selected Model Georeferencing**: EPSG:25832, Easting 451560, Northing 5429027.5, OrthogonalHeight 107.5, and the same X axis direction for every model. All six agree.
2. **Its content against ours.** Pick something in the model that must meet something in the architecture, and measure.

| Model | Check | Result |
| --- | --- | --- |
| STR | A column against the architecture's column on the same grid | Coincide |
| MEC | The supply riser in the west core | Inside the core |
| PLU | A WC in the west core against the ground floor slab's top | **0.5 m too high** |
| ELE | A distribution board against the floor | Stands on it |
| SIT | The ground at the warehouse's door | At the threshold |

To measure the WC: hide everything but *Architecture* and the plumbing model, add a section plane through the west core, and use **Distance** from the WC's base to the slab's top: 900 mm. It's a wall-hung WC, whose pan should be 400 mm above the floor, so it's 500 mm too high. So is every element in the plumbing model: the sprinkler heads, the risers, the basins. Its georeferencing is right, so the error is in the model itself: it was set out from a datum 0.5 m above the project's ±0.00.

![The architecture in X-ray with the structure, services and survey models linked](images/66-01-federated.png)

## Check every new version on arrival

Measuring a WC finds a datum error once. A script finds it in every version, before anyone opens the Viewer. A consultant's storeys are the quickest evidence of where they set out from: if their ground floor isn't at ours, nothing in their model is. This checks each firm's file named in a list against the architecture: the same schema, the same georeferencing, and the same storeys at the same heights. The list is the issue being checked, written down: a folder holds every issue a firm has sent (the example files' `project/` has 34 files that fit the naming pattern), and a script that took them all would compare years of history with today's architecture. Run it from the example files' `project/` folder, or your job folder:

```python
import pathlib
import ifcopenshell
import ifcopenshell.util.element as U
import ifcopenshell.util.placement as P
import ifcopenshell.util.unit

TOLERANCE = 0.001   # metres

def storeys(model):
    """Each storey's height in metres, unrounded, keyed by its building and its name: two buildings
    can each have a Ground floor, but one building can't have two."""
    scale = ifcopenshell.util.unit.calculate_unit_scale(model)
    found = {}
    for s in model.by_type("IfcBuildingStorey"):
        key = (U.get_aggregate(s).Name, s.Name)
        if key in found:
            raise SystemExit(f"Two storeys called {s.Name!r} in {key[0]!r}: fix the model before comparing")
        found[key] = float(P.get_local_placement(s.ObjectPlacement)[2, 3]) * scale
    return found

def georef(model):
    """The map conversion, scale included, and the CRS's name, or None if there isn't one. Optional
    values IFC leaves out take their defaults (axis 1, 0; scale 1); two conversions stop the check."""
    conversions = model.by_type("IfcMapConversion")
    if len(conversions) > 1:
        raise SystemExit(f"{len(conversions)} map conversions: which one is the model's?")
    if not conversions:
        return None
    c = conversions[0]
    return (c.TargetCRS.Name, c.Eastings, c.Northings, c.OrthogonalHeight or 0.0,
            1.0 if c.XAxisAbscissa is None else c.XAxisAbscissa, 0.0 if c.XAxisOrdinate is None else c.XAxisOrdinate,
            1.0 if c.Scale is None else c.Scale)

# The issue being checked: one file per firm, as received. PLU-02 is the plumbing's corrected issue.
REFERENCE = "harbour/ARC-25-linked.ifc"
INCOMING = ["harbour-ele/ELE-01-electrical.ifc", "harbour-mec/MEC-01-mechanical.ifc",
            "harbour-plu/PLU-01-plumbing.ifc", "harbour-plu/PLU-02-plumbing.ifc",
            "harbour-site/SIT-01-survey.ifc", "harbour-str/STR-01-structure.ifc"]

missing = [p for p in [REFERENCE] + INCOMING if not pathlib.Path(p).is_file()]
if missing:
    raise SystemExit(f"Not found from {pathlib.Path().resolve()}: {', '.join(missing)}")
ours = ifcopenshell.open(REFERENCE)
ours_storeys, ours_georef = storeys(ours), georef(ours)
if ours_georef is None:
    raise SystemExit("Our own model has no georeferencing: nothing to compare against")
print(f"Against {REFERENCE}")
for path in map(pathlib.Path, INCOMING):
    theirs = ifcopenshell.open(path)
    problems = []
    if theirs.schema != ours.schema:
        problems.append(f"schema {theirs.schema}")
    g = georef(theirs)
    if g is None:
        problems.append("no georeferencing")
    elif g[0] != ours_georef[0] or any(abs(a - b) > 1e-6 for a, b in zip(g[1:], ours_georef[1:])):
        problems.append(f"georeferencing {g}")
    for key, z in storeys(theirs).items():
        if key not in ours_storeys:
            problems.append(f"storey {key[1]!r} in {key[0]!r} isn't ours")
        elif abs(z - ours_storeys[key]) > TOLERANCE:
            problems.append(f"{key[1]} at {z:+.4f}, ours at {ours_storeys[key]:+.4f}")
    print(f"{path.name:<24}{len(theirs.by_type('IfcElement')):>5} elements  "
          + ("ok" if not problems else "; ".join(problems[:3]) + (" …" if len(problems) > 3 else "")))
```

```text
Against harbour/ARC-25-linked.ifc
ELE-01-electrical.ifc     105 elements  ok
MEC-01-mechanical.ifc     111 elements  ok
PLU-01-plumbing.ifc       136 elements  B1 at -2.9000, ours at -3.4000; Ground floor at +0.5000, ours at +0.0000; Level 1 at +5.0000, ours at +4.5000 …
PLU-02-plumbing.ifc       136 elements  ok
SIT-01-survey.ifc           6 elements  ok
STR-01-structure.ifc      470 elements  ok
```

The plumbing model's storeys are all 0.5 m high: the same error the WC showed, found without looking. The survey has no storeys, so it passes on its georeferencing alone. The element counts are worth a glance too: a version with half the elements of the last one is usually an export with something left out.

Four details make the check worth trusting. Storeys are matched by building and name, so Building A's *Ground floor* and Building B's can't stand in for each other. Heights are compared in metres, converted with each file's own unit, and unrounded: 1.4 mm out is out, even against a 1 mm tolerance. A file with no georeferencing fails, rather than matching another file without it. And the map conversion's **Scale** is compared with the rest: a scale of 0.999629 instead of 1.0 moves a point 37.1 mm in every 100 m from the origin, enough to put a column off its grid across the site ([Chapter 97](../part-14-specialist-domains/97-gis-and-cityjson.md) has the example), while every coordinate of the origin still matches.

The script is also in the example files as [`harbour/checks/federation_check.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/checks/federation_check.py), to run rather than copy from this page. To check a later issue, change the list, and keep the old list with the old result.

The script relies on two conventions the project agreed at the start: the firms use the architecture's storey names, and every file is named `XXX-NN-description.ifc` in its firm's folder. Put both in the BIM execution plan (Chapter 98, in the Advanced volume). It's a first check, not a proof. It reads only the storeys the incoming file has, so a storey a consultant left out doesn't show here: compare against the list of storeys each discipline should have, from the BIM execution plan, to catch that. A model can also have its storeys right and its contents wrong, so keep the measured checks for the things that matter most, such as the structure's columns on the grid.

### See where they all are

A table of storeys says the plumbing is 0.5 m out. A picture of every model's position says it to someone who won't read the table, and shows what storeys can't: a model in the wrong place in plan. [`checks/federation_figure.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/checks/federation_figure.py) draws both from the files, without opening the Viewer:

```text
$ python harbour/checks/federation_figure.py harbour/ARC-25-linked.ifc federation.svg \
      harbour-str/STR-01-structure.ifc harbour-mec/MEC-01-mechanical.ifc harbour-plu/PLU-01-plumbing.ifc \
      harbour-ele/ELE-01-electrical.ifc harbour-site/SIT-01-survey.ifc
Model                    elements                 plan, m        heights, m  storeys against ours
ELE-01-electrical.ifc         105  x    1.7 to  46.0, y   2.7 to  28.3   -3.40 to 21.13  +0.000
MEC-01-mechanical.ifc         111  x    2.0 to  46.0, y   1.5 to  31.2   -0.90 to 23.70  +0.000
PLU-01-plumbing.ifc           136  x    1.0 to  47.0, y  10.2 to  25.8   -2.60 to 23.00  +0.500
SIT-01-survey.ifc               6  x   -6.0 to 104.0, y  -8.0 to  44.2   -6.00 to 16.09  none
STR-01-structure.ifc          470  x   -1.8 to  89.6, y  -1.8 to  32.0   -3.80 to 24.78  +0.000
```

For each model, the outline round all its elements' vertices in plan, and each storey's height as a tick beside the architecture's:

![Diagram 66-03 · Left: each consultant model's extent in plan over the architecture's, all within Building A or the whole site; right: each model's storeys as ticks, all level with the architecture's except the plumbing's, each 0.5 m higher](images/66-03-federation.svg)

In plan, every model is where it should be. The services stay inside Building A's 48 × 32 m, the structure covers both buildings and the bridge, and the survey covers the site. A model with the wrong false origin, out by 100 m or turned by the grid's 2.3° twice, would be a shape somewhere else on the left, and nobody would need to measure anything.

In height, the plumbing's ticks are all a step above everyone else's: the datum error, as a picture. Read the plan with one caution: the outline is the convex hull round each model, so it shows where a model is, not what's in it: the electrical model's diagonal is the hull's edge between its distribution boards, not a cable run.

Run it with the check script on every issue. The two together take a few seconds and catch the positioning errors that cost days when found in a clash report.

## Correct it for now, and tell its author

1. In **Model Settings › Model**, add a row to **Model Transformations** for `PLU-01-plumbing.ifc`: **From Point** 0, 0, 0.5 and **To Point** 0, 0, 0, in **Global** coordinates. The model drops by 0.5 m.
2. Check the WC again: on the floor.
3. Save the project.

Then write to the consultant, with the evidence: the WC's base 900 mm above the slab's top, 500 mm higher than a wall-hung pan sits, and the fix you expect, their model set out from the project's ±0.00, which is 107.50 m NHN. As a BCF topic it travels with a viewpoint ([Chapter 69](69-bcf-and-bcf-servers.md)); for now an email with a screenshot does.

!!! warning "Don't correct by patching their file"
    You could move the plumbing model with IfcPatch's **OffsetObjectPlacements** ([Chapter 67](67-patching-consultants-models/index.md)), but then you'd have a copy that differs from the consultant's, and their next version would bring the error back. Correct the view, and ask for the file.

### When the corrected model arrives

Haustechnik Süd's reissue, `PLU-02-plumbing.ifc`, sets out from the right datum. Replace the model: add `PLU-02` with **Add Model**, drag `PLU-01` into *Archive* and hide it (or remove it), and **remove the transformation**, because it would now move the corrected model 0.5 m too low. Check the WC once more: on the floor, with no correction. Save.

## The weekly review

The project is set up once. Every week after that, the same routine, in the same order:

1. **Collect.** Each firm's new version goes into its folder, replacing the last. Commit them, with the firm's issue reference in the message.
2. **Open** `RHQ-coordination.ifcfed`. New versions load from their folders; **Sync From Cloud** fetches any that come from a cloud connector ([Chapter 3](../part-1-foundations/03-bonsai-viewer.md#cloud-connectors)).
3. **Check positions** of every new version, as above. A model that has moved is the first item on the agenda.
4. **Check the open issues** from last week ([Chapter 69](69-bcf-and-bcf-servers.md)): is each one fixed in the new versions?
5. **Run the clash checks** ([Chapter 68](68-clash-detection-rules.md)) and turn new problems into issues.
6. **Walk the model** in the meeting, with the issues open, and agree who fixes what by when.
7. **Record** the result: the updated issues go back to everyone, and the project file is committed with the models it was used with.

Steps 4 to 6 are the subject of the rest of this part. At 0.9.0post1 the clash checks and BCF issues run in Bonsai Studio, with the models linked into the architecture ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md)); the Viewer is where the team looks at them together.

## Version names and what to keep

Each firm's file name carries its issue number: `PLU-01`, then `PLU-02`. Keep that number in the name, rather than overwriting `PLU-plumbing.ifc` every week, for three reasons:

- **The issue log can say which version** an issue was raised against and which one fixed it ([Chapter 69](69-bcf-and-bcf-servers.md)).
- **The arrival check lists both** while the old one is still in the folder, so a reissue that's no better than the last is obvious.
- **Git keeps the history either way** ([Chapter 71](71-git-and-revisions.md)), but a name that changes is visible to everyone in the meeting, including those who never look at Git.

When the new version is in the Viewer project and checked, move the old file out of the firm's folder, or leave it and keep it in the *Archive* group, hidden. What the project must never do is show two versions of the same model at once: every element would clash with its own copy.

## Check your project

| Check | Expected |
| --- | --- |
| Project | `RHQ-coordination.ifcfed` at the top of the job folder |
| Groups | Architecture, Structure, Services (MEC, PLU, ELE), Site, Archive |
| Federated False Origin | Grid A/1 in map coordinates, with the grid's rotation |
| Plumbing | `PLU-02` in *Services*, no transformation; `PLU-01` in *Archive* |
| Positions | Every model checked against the architecture; `federation_figure.py` shows only the plumbing out, +0.500 |

## Common problems

**A model appears kilometres away, or not at all.**
: It has no georeferencing, or a different map conversion. Check **Selected Model Georeferencing**, and ask its author for a model with the project's georeferencing.

**Models look jagged or jittery when you zoom in.**
: The **Federated False Origin** is far from the models. Set it to the project's origin, near the buildings.

**A model moved after the project was saved.**
: A transformation is still in the project, for a model that's since been corrected. Remove it.

**The project opens with a model missing.**
: Its file has been renamed or moved. The project keeps the entry and lists it as missing; add the file again from its new place.

**The arrival check says a storey "isn't ours".**
: The consultant named their storeys differently, `EG` for `Ground floor`, say. Ask them to use the project's names, which their software can usually map on export, rather than translating in the script.

**The arrival check passes but the model still looks wrong.**
: The storeys are right and the content isn't, such as one riser set out from the wrong grid. The script checks where a model says it is, not what it holds; measure it.

**Every element of one model clashes with itself.**
: Two versions of it are shown at once. Hide or remove the old one.

## Checkpoint

No model changes. The consultants' models are in the repository, each in its firm's folder: `STR-01`, `MEC-01`, `PLU-01` and `PLU-02`, `ELE-01`. The coordination project, `RHQ-coordination.ifcfed`, is the one you've made.

## Next

[Chapter 67](67-patching-consultants-models/index.md) looks inside the electrical model, which isn't wrong in position but in how it was exported.

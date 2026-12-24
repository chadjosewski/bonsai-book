---
shots:
- id: 76-11
  file: ../images/76-11-external-levels.svg
  kind: diagram
  status: manual
  note: project/harbour-site/external/levels_figure.py, on SIT-03-external-works.ifc
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [106 · Gravity drainage, the yard and the receiving point](../../v1-5-part-13/106.md).

# 76.1 External works and the yard's surface water

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-17.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

The ground between and around the buildings is a discipline of its own: the landscape architect's, with the civil engineer for the drainage. Its model is small next to the buildings', but it decides things the buildings depend on: what level every door opens onto, where the rain goes once it's off the roofs and paving, where the fire engine stands, and what happens under the trees the brief says must stay. The brief asks for a paved forecourt between the buildings for the fire brigade and deliveries, a yard over the basement, a driveway from the alley to the car park's ramps, five parking bays and cycle stands, and a planted strip on the quay edge (`BRIEF.md` § 3).

The surveyor's site model, `SIT-01-survey.ifc` ([Chapter 45](../../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md)), has the existing ground, the quay wall and the four plane trees. In this chapter its construction issue, `SIT-03-external-works.ifc`, adds the external works: nine paved areas whose top surfaces are the designed levels, the kerbs between them, the planted strip, the parking bays as spaces, eight more cycle stands from the office library, and the drains that the levels turn out to need. Then you'll check those levels with a script that finds every place where water would stand.

## Concepts

### IFC4 has no classes for it

The project's models are IFC4, and IFC4 was written for buildings. There's no paving, kerb or planting class: IFC 4.3, written for roads and rail, adds `IfcPavement`, `IfcKerb` and a `VEGETATION` type of geographic element. In IFC4 the usual stand-ins are:

| What | IFC4 | IFC 4.3 |
| --- | --- | --- |
| Paving | `IfcSlab`, `USERDEFINED`, ObjectType `PAVING` | `IfcPavement` |
| Kerb, wheel stop | `IfcBuildingElementProxy`, `USERDEFINED`, `KERB` | `IfcKerb` |
| Planting | `IfcGeographicElement`, `USERDEFINED`, `PLANTING` | `IfcGeographicElement`, `VEGETATION` |
| Parking bay | `IfcSpace`, `PARKING` | the same |
| Channel drain, gully | `IfcPipeSegment`, `GUTTER`; `IfcWasteTerminal`, `GULLYSUMP` | the same |

An ObjectType is only as good as the agreement behind it: write the mapping into the BIM execution plan ([Chapter 98](../../part-15-running-bim-in-a-practice/98-bim-execution-plan.md)), so a quantity take-off or an IDS check can find the paving by it.

### Levels are a surface, not a number

A floor has a level; paving has a surface. Every point of it needs a height, because the height is what makes water run. The rules here are the usual ones: the paving meets every door at its threshold, ±0.00 here, and falls away from the building, 1:50 for slabs and blocks; it mustn't drain onto the neighbours or the public alley; and the frontage falls to the street. The car park's ramps start at ±0.00 at the driveway's west end, and the driveway must fall away from them, so the street's water doesn't run down into the basement.

One way to meet all of those at once is to make the height a function of the distance to the nearest *wall*: the buildings' faces, the ramp cut's walls, and the plot's side boundaries. At a wall the paving is at ±0.00; every metre away from the nearest wall it's 20 mm lower. Water then runs away from every wall, and it ends up where the paving is furthest from all of them: here, at the quay walk's north edge, where it runs off into the planted strip. The strip is lower than the paving, takes the water into the ground, and is planted for it.

What the rule doesn't decide is whether every drop *gets* to the edge. Between two walls there's a valley, and a valley closed at both ends is a hollow: water stands there until it evaporates. That's what the check at the end of the chapter looks for.

### Root protection areas

The plane trees are protected, and their roots spread as far as their crowns and beyond: a tree's root protection area is the ground under its crown plus 1.5 m (DIN 18920). Inside it, nothing is dug, filled or paved. The planted strip keeps the existing ground's levels for that reason: it gets 300 mm of topsoil and no new level. The ramp cut already stands inside the protection area of tree 3, and the basement's north wall touches tree 2's, an open point recorded with the survey in Chapter 45.

## Build the external works

The construction issue is a build step like every other model's, [`s03_external_works.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-site/build/s03_external_works.py), run on the site model with the scan from Chapter 96 already in it:

```bash
python scripts/build_project.py harbour-site
```

It does six things:

1. **Paving.** Nine rectangles, each an `IfcSlab` with its build-up as its material and in `RHQ_ExternalWorks`: granite slabs along the frontage, heavy-duty concrete blocks where the fire engine and the delivery lorries go, asphalt for the driveway and the parking bays, slabs on pedestals on the podium. Each is a closed triangulated solid on a 1 m grid: its top vertices take their height from the level function, its bottom is the build-up's depth lower.
2. **Kerbs**, 150 mm granite, flush with the paving on both sides, between surfaces of different build-up. Flush, because a kerb that stands up dams the water the levels are sending across it.
3. **The parking bays**, P.01 to P.05 east of the warehouse, as `IfcSpace` elements of type `PARKING`, aggregated to the site: the first is the accessible bay, 3.5 m wide. Each has a precast wheel stop, which the water runs round.
4. **The planted strip**, from the quay walk's edge to the quay wall, at the existing ground's levels.
5. **The drains**, where the levels leave hollows (below).
6. **Eight cycle stands**, the library's Velo 2, appended from the manufacturer's file as Chapter 51 does, on the yard north of Building A, clear of the shops' service doors. The architecture model has had the other eight, along the street in front of the warehouse, since ARC-11.

Every new element's status is `NEW`, as the survey's are `EXISTING`.

![The external works' levels: the paving shaded from ±0.00 at the buildings to 364 mm lower at the quay walk's edge, the two channel drains and their gullies, the parking bays, the cycle stands and the planted strip with the four plane trees](../images/76-11-external-levels.svg)

The plan shows the rule at work. The paving is lightest against the buildings and the ramp cut, and darkens with distance from them; the deepest part, 364 mm below ±0.00, is the podium yard's north edge, 17.8 m from Building A. Between Building A and the warehouse, the forecourt is a valley 9 m wide: its middle is never more than 4.5 m from a wall, so it gets no lower than 90 mm, and it's closed to the north by the ramp cut's wall.

## Check the levels

[`check_levels.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-site/external/check_levels.py) reads the paving's top surfaces back out of the model, samples them on a 0.25 m grid, and floods them from the outlets: the row along the planted strip and the row along the street. Any part of the paving that the flood can only reach by rising is a hollow, and the script reports each with what drains it, any gully or channel drain inside it:

```bash
cd project/harbour-site/external
python check_levels.py ../SIT-03-external-works.ifc
```

On the paving alone, before any drains, it finds two:

```text
2 hollow(s)
  7.9 m², up to 3 mm deep, lowest at (-0.9, 1.4): NOT DRAINED
  47.9 m², up to 29 mm deep, lowest at (52.9, 15.6): NOT DRAINED
```

The second is the forecourt's valley. The first is the 1.5 m path down Building A's west side, between the building and the neighbour's boundary: its valley is level for 17 m and only 15 mm deep, so it barely drains either way. Neither can run onto the planted strip, so each gets a channel drain along its valley and a gully at its low point, piped to the public surface water sewer under Hafenstraße. The build step lists them as `VALLEYS`, and the check on the finished model reads:

```text
Paving                        Area m²  Highest   Lowest
Driveway                        335.4    0.000   -0.294
East path                        35.0    0.000   -0.050
Forecourt                       185.4    0.000   -0.087
Frontage                        294.0    0.000   -0.050
Parking bays                     70.0    0.000   -0.070
Podium yard                     900.9    0.000   -0.364
Quay walk                       145.5    0.000   -0.297
West path                        25.2    0.000   -0.015
Yard behind the warehouse       260.7    0.000   -0.133

2 hollow(s)
  7.9 m², up to 3 mm deep, lowest at (-0.9, 1.4): West path gully, West path channel drain
  47.9 m², up to 29 mm deep, lowest at (52.9, 15.6): Forecourt gully, Forecourt channel drain
```

Every area starts at ±0.00 at a wall, the driveway falls 294 mm from the ramps' top to the alley's boundary, and both hollows are drained. Everything else runs to the planted strip: 2,252 m² of paving onto 777 m² of planting. Whether the strip can take that much water in a heavy storm is the drainage engineer's calculation, not the model's; the model's job is to say where it goes.

## Look at it in Bonsai

Open `project/harbour-site/SIT-03-external-works.ifc`, and link `project/harbour/ARC-31-basement-and-hall.ifc` in the *Links* panel, as in Chapter 66: the paving meets the buildings' doors and the ramps' top. Select a paving slab and look at its properties: its class is `IfcSlab`, with PredefinedType `USERDEFINED` and ObjectType `PAVING` among its attributes, and its `RHQ_ExternalWorks` property set has its build-up, depth, area and fall. In the outliner, the parking bays are under the site, not under a building.

## Check your results

| Check | Expected in `SIT-03-external-works.ifc` |
| --- | --- |
| Paving | 9 slabs, `PAVING`, 2,252 m², every one at ±0.00 at its highest |
| Kerbs | 6 flush kerbs and 5 wheel stops, `KERB` |
| Parking bays | P.01 (accessible, 3.5 m) to P.05, `PARKING` |
| Planted strip | 777 m² at the existing ground's levels |
| Cycle stands | 8 Velo 2 in the yard |
| `check_levels.py` | 2 hollows, both drained |
| Status | Every new element `NEW` |

## Common problems

**The paving shows as one flat slab in Bonsai.**
: Its geometry is a mesh, not an extrusion, so Bonsai can't edit it as a slab's profile. That's expected: change the levels in the build step and build again.

**`check_levels.py` reports a hollow along a kerb.**
: The kerb stands above the paving. A kerb that water must cross has to be flush; give it a drop or a gap, or drain the hollow.

**A quantity take-off finds no paving.**
: A take-off that selects slabs by predefined type misses paving, which is `USERDEFINED`. Filter by object type `PAVING` instead, as the BIM execution plan should say.

## Checkpoint

`project/harbour-site/SIT-03-external-works.ifc`: the survey and scan with the external works added, their levels drained.

## Next

[Chapter 76.2](2-construction-issue.md) goes back inside, to the plumbing engineer's construction issue and the car park's sprinklers.

---
shots:
- id: 108-01
  file: images/108-01-curtain-wall-at-the-slab.jpg
  kind: render
  size: [1920, 1200]
  status: manual
  note: project/harbour-detail/render/details.py, view 01-curtain-wall-at-the-slab
- id: 108-02
  file: images/108-02-sheet-curtain-wall.svg
  kind: diagram
  status: manual
  note: project/harbour-detail/drawings/detail_sheet.py, DET-01 in sheets.json
- id: 108-03
  file: images/108-03-roof-edge-section.jpg
  kind: render
  size: [1920, 1200]
  status: manual
  note: project/harbour-detail/render/details.py, view 03-roof-edge-section
- id: 108-04
  file: images/108-04-sheet-roof-edge.svg
  kind: diagram
  status: manual
  note: project/harbour-detail/drawings/detail_sheet.py, DET-02 in sheets.json
- id: 108-05
  file: images/108-05-eaves-bearing-inside.jpg
  kind: render
  size: [1920, 1200]
  status: manual
  note: project/harbour-detail/render/details.py, view 04-eaves-bearing-inside
- id: 108-06
  file: images/108-06-sheet-eaves-bearing.svg
  kind: diagram
  status: manual
  note: project/harbour-detail/drawings/detail_sheet.py, DET-03 in sheets.json
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [111 · Construction details at the façade, roof edge and steel junction](../v1-5-part-14/111.md).


# 108. Construction details: façade, roof edge and steel junctions

--8<-- "tested-on.md"

A building is built from its details. The 1:100 model says there's a curtain wall on the south façade and a parapet on the roof; the 1:5 detail says how the curtain wall meets the slab without letting fire through, how the coping sheds water away from the render, and how a 2026 steel rafter sits on a 1928 brick wall. Details are usually drawn in 2D, apart from the model, and drift from it. This chapter models three of the Rheinhafen Quarter's details in 3D, in the project's coordinates, draws them as detail sheets straight from those models, checks them, and renders them. By the end you'll have three construction details that agree with the building model because they're placed in it, and sheets that agree with the details because they're cut from them.

## Concepts

### A detail is a small model in the right place

Open `project/harbour-detail/`. Start with `DET-01-curtain-wall.ifc`, `DET-02-roof-edge.ifc` or `DET-03-eaves-bearing.ifc`. Link its matching architecture as a reference. Record the detail file, revision and responsible designer on the sheet. Verify the junction against the host before issuing. A bevel added for a highlight in Blender has no standing in the issued detail.

The three permanent models cover `DET-01` the curtain wall at the Level 1 slab, `DET-02` the roof edge above it, `DET-03` the rafter bearing at the warehouse's eaves. Each is a separate IFC4 file, built by a script, at a level of detail the building model doesn't need: 3 mm coping, 2.5 mm mullion walls, 10 mm bearing plates, M16 anchors. Each sits exactly where its piece of the building is, with the same georeference, because it's built from the same definitions: `DET-03`'s rafter starts on the wall's outer face with its top flange at the eaves, as step 9 of the architecture build puts rafter 1 ([Chapter 46](../part-7-a-larger-project/46-phasing.md)). Link a detail into the architecture model in Bonsai (*Project Overview › Links › Link IFC*) and it lands on its piece of the building; if it doesn't, one of them is wrong.

### Drawn from the model

A detail sheet is a section through the detail, at 1:5 or 1:10: every material cut, filled and hatched, labelled with what it is and its size. [`detail_sheet.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-detail/drawings/detail_sheet.py) cuts each element of a detail model with a vertical plane, joins the cut edges into polygons (with holes, so a mullion's chambers show), fills each with its material's colour and a hatch for its kind (dots for concrete, waves for insulation, diagonals for brick, solid black for anything thinner than about 8 mm), and labels the elements [`sheets.json`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-detail/drawings/sheets.json) names, with leaders, top to bottom. It picks the largest of 1:2, 1:5, 1:10 and 1:20 at which the sheet's window fits A3. The sheet can't show anything the model doesn't have, and it can't miss anything the model does.

Bonsai's own drawings can cut a section through a detail model too ([Chapter 29](../part-5-documentation/29-drawings-and-views/index.md)), with hatches from its drawing styles ([Chapter 31](../part-5-documentation/31-drawing-styles.md)) and its annotation tools for leaders and dimensions. Use them when a detail sheet needs to sit in the project's drawing set with its title block and revisions. The script is here because it's short, it runs in CI with no Blender, and it shows exactly what the cut finds.

```bash
cd project/harbour-detail/drawings
python detail_sheet.py ../DET-02-roof-edge.ifc sheets.json DET-02-roof-edge.svg
```

```text
DET-02-roof-edge.svg: 15 elements cut, 13 labelled
```

## The curtain wall at the slab edge

The brief's curtain wall is unitised, aluminium, triple-glazed, 200 mm deep with its outer face on grid A, and the slabs stop at its inner face ([BRIEF.md § 6](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/BRIEF.md)). At the slab edge it needs three things the 1:100 model doesn't show:

- **An opaque band.** From outside, the slab mustn't show through the glass, so the module has a spandrel: enamelled glass between two transoms, 0.35 m below the slab's underside to 0.45 m above the floor, with an insulated back pan behind.
- **A fire stop.** Fire mustn't pass from floor to floor through the gap between the slab and the curtain wall. The slab's edge stops 20 mm short of the wall's inner face, and the joint is filled with mineral wool and a smoke seal, rated EI 90. That's a detail decision: the building model keeps the brief's line, and the 20 mm lives in the detail.
- **Brackets.** Each mullion hangs from a galvanised angle on the slab, anchored with two M12 bolts. The slab is the brief's `SL-250`, 250 mm of concrete power floated to the finished floor with no screed, so each bracket's foot sits in a 10 mm pocket cast in the slab's top, and the floor finish runs over it.

![The curtain wall module at the Level 1 slab, from inside: the spandrel's back pan between the mullions, the slab's edge, the fire stop in the joint](images/108-01-curtain-wall-at-the-slab.jpg)

![Detail sheet RHQ-A-DE-0101: the section through the module's middle, 1:10. Outside on the left: the glazing in its line, the transoms with their caps, pressure plates and chambers, the enamelled spandrel and its back pan; on the right the slab and the fire stop](images/108-02-sheet-curtain-wall.svg){ width="900" }

## The roof edge

Above the curtain wall, Levels 4 and 5 are rendered ETICS on concrete, and the roof is an extensive green roof inside a 1.10 m parapet with a coping (BRIEF.md § 6):

| From outside in | Thickness |
| --- | --- |
| Render, silicone | 10 mm |
| Mineral wool lamellas, the ETICS | 160 mm |
| Concrete wall, continuing as the parapet's upstand | 200 mm |
| XPS insulation on the upstand's inside | 80 mm |
| Bitumen membrane, turned up the upstand and over its top | two layers |
| The roof: vapour barrier, EPS 240 to falls, membrane, drainage board 25, substrate 80 | |
| A gravel strip along the parapet, 300 mm, instead of substrate | |

The coping is the part that matters for the façade's life. It's 3 mm aluminium, folded: its top falls 5 % inwards so water runs onto the roof, not down the render; its outer leg comes down 120 mm and stands 40 mm clear of the render, so drips fall clear; its inner leg overlaps the membrane's upturn. It sits on a timber batten and is held by cleats. In the model it's one `IfcArbitraryClosedProfileDef`, the folded section point by point, swept along the parapet, as an `IfcCovering` with predefined type `COPING`.

![The roof edge from the roof, cut at the end of the detail: the coping on its batten, the membrane turned up the insulated upstand, the gravel strip, the green roof's build-up, and the ETICS outside](images/108-03-roof-edge-section.jpg)

![Detail sheet RHQ-A-DE-0201: the parapet in section, 1:10, every layer labelled outside in](images/108-04-sheet-roof-edge.svg){ width="900" }

## The rafter bearing

The warehouse's new roof is steel: `HEA 200` rafters at 4 m on the 1928 bay lines, from the eaves to a ridge beam ([Chapter 46](../part-7-a-larger-project/46-phasing.md)). Where each rafter lands on the existing brick wall, 380 mm thick at the first floor, the load needs spreading and the steel needs holding down. The rafters' outward push isn't the wall's job: a [steel tie](../part-7-a-larger-project/46-phasing.md#the-roof-ties) between each pair takes it, 1.10 m inside the wall, outside this detail. The bearing itself has these parts:

| Part | What it does |
| --- | --- |
| Padstone, concrete, 300 × 280 × 150 | Built into the wall's top, spreads the rafter's load into the brick |
| Bearing plate, 10 mm, with two M16 resin anchors | Holds the rafter down against wind uplift |
| Sole plate, tapered, welded under the rafter | Takes up the roof's 23.2° pitch over a 160 mm seat, so the rafter bears flat |
| Web stiffeners, 10 mm, both sides | Stop the web buckling over the bearing |
| Inside face of the 380 mm upper wall | Keep the brick exposed up to the rafter pocket. Check the junction against the section below. |

The first version of the detail had a 280 mm seat, the padstone's full depth. The sheet showed what that meant: a sole plate tapering to 145 mm, a lump of steel nobody would weld. A 160 mm seat keeps the taper under 100 mm. That's the kind of decision a detail is for, and it was made by looking at a sheet cut from the model.

![Earlier bearing study showing the rafter pocket above the former lining](images/108-05-eaves-bearing-inside.jpg)

The earlier view shows the pocket and roof layers. Use the DET-03 section below for the current exposed brick face.

![Detail sheet RHQ-B-DE-0301: the bearing in section through the rafter's web, 1:10: the brick in its texture's colour with a brick hatch, the padstone, plates, the rafter and its stiffeners, and the roof](images/108-06-sheet-eaves-bearing.svg){ width="900" }

## Check the details

A detail model gets the same checks as any other. Two are worth running every time:

**Inside the detail, clash it against itself** ([Chapter 68](../part-10-coordination-in-practice/68-clash-detection-rules.md)). At this scale many contacts are by design: an anchor passes through the plate it holds down and the concrete it's set in; a gasket presses on its mullion. Run it once, read every pair, and write the intended ones into the rule as exclusions, so the next run shows only new problems. [`checks/self_clash.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-detail/checks/self_clash.py) runs IfcClash on one model, intersections only, with no tolerance. On `DET-01` it lists 10 pairs: the four anchors each in their bracket and the slab, and each mullion with its gaskets. All intended. The brackets used to make four more, each overlapping the slab and the fire stop; now their pockets are cut from both ([Chapter 106](106-render-ready-detail.md#cycles-or-eevee) tells how a render found them). `DET-03` has 8: the two resin anchors each through the bearing plate, the padstone and the sole plate, and the web stiffeners welded into the rafter; `DET-02` has none now; its first run found one that wasn't: a coping cleat 12 mm into the coping, fixed by stopping the cleat under the coping's falling underside.

**Against the building, link it.** Linked into `ARC-28`, each detail should sit on its piece of the building: `DET-01`'s mullions on the curtain wall's module lines, `DET-03`'s rafter on rafter 1 south. Where the detail deliberately differs, as with the slab's 20 mm fire-stop joint, record it in the detail's own description, as the build scripts' docstrings do.

### Against the building, by script

Linking shows a detail sitting in roughly the right place. To know where it doesn't, compare the faces both models describe. [`checks/against_building.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-detail/checks/against_building.py) takes pairs of a detail's element and the building's, and compares named faces of their bounding boxes, to the millimetre. For a layered wall, which the building model holds as one element, it works out where the concrete starts from the wall type's layers:

```text
$ python against_building.py
DET-01 mullion's west face      detail    9.120  building    9.120
DET-01 mullion's inner face     detail    0.200  building    0.200
DET-01 finished floor           detail    4.500  building    4.500
DET-01 slab's underside         detail    4.250  building    4.250
DET-01 slab's edge              detail    0.220  building    0.200  <- 20 mm
DET-02 roof slab's underside    detail   21.220  building   21.220
DET-02 roof slab's top          detail   21.500  building   21.500
DET-02 wall's outer face        detail    0.000  building    0.000
DET-02 parapet's top            detail   22.600  building   22.600
DET-03 rafter's west face       detail   60.900  building   60.900
DET-03 rafter's lowest point    detail    8.209  building    8.209
DET-02 concrete, outer face     detail    0.170  building    0.170
```

Eleven faces agree, and the one that doesn't is by design: the slab's edge, 20 mm short of the curtain wall for the fire stop, intended and recorded in the detail's description.

It didn't start like that. The first run of the script found three more differences, each a decision a detail had made without the building model knowing:

- **The slab's underside, 50 mm.** The detail's floor was 230 mm of concrete under 70 mm of screed, 300 mm in all; the building's `SL-250` is 250 mm of concrete to the finished floor, as the brief's type list says. Both had the floor at +4.50, so the detail's soffit was 50 mm lower, which changes every clear height on the office floors and the spandrel the curtain wall needs. The brief's type won: the detail's slab is now 250 mm, power floated, and the brackets sit in pockets rather than in a screed.
- **The concrete's outer face, 40 mm.** The detail's ETICS was 200 mm of EPS; the brief's `EW-385` is 160 mm of mineral wool, which is also what [Chapter 81](../part-12-construction-and-operation/81-sustainability-energy-carbon.md)'s U-values were calculated with. A different material changes the fire performance as well as the thickness. The brief won again: the detail now has 160 mm of mineral wool lamellas.
- **The wall's top, 1.28 m.** That one was the script's mistake, not the model's. It compared the detail's parapet with the building's Level 5 wall, which stops under the roof slab; the building's parapet is a wall of its own on the Roof storey, `Parapet south`, from +21.50 to +22.60. Paired with that, and with the detail's coping rather than its concrete upstand (the building's 1:100 wall stands for both), the two agree to the millimetre.

The last one is worth remembering: a difference the check reports is a question, and sometimes the answer is that the check asked it of the wrong element. Read the pairs before you raise a topic.

A detail is where differences like these get noticed, because it's drawn at a scale where 40 mm shows. The script is how they get reported instead of quietly drifting: run it whenever a detail or the building model changes, and raise each difference that isn't by design as a BCF topic ([Chapter 69](../part-10-coordination-in-practice/69-bcf-and-bcf-servers.md)).

## Common problems

**The sheet shows an element as a solid block where it should have holes.**
: The cut found the outline and the voids as separate rings; they're resolved even-odd, so a ring inside another is a hole. If a void fills in, the profile's void touches its outline: give it a wall.

**Elements are missing from a sheet.**
: The cut plane misses them, or they're outside the sheet's window. Move `cut_x`, or widen the `window` in `sheets.json`.

**The sheet's scale is smaller than you want.**
: The window doesn't fit A3 at the larger scale. Narrow the window to what the detail is about.

**`against_building.py` reports a difference you meant.**
: Record it, in the detail's description and in the script's list of pairs, as a known difference with its reason. A check that always reports the same intended differences stops being read.

**A linked detail lands in the wrong place.**
: Its georeference or its coordinates differ from the building's. Both are built from the harbour's `definitions.py`; check that the detail reads the same values.

## Checkpoint

New in `project/harbour-detail/`: `drawings/detail_sheet.py`, `drawings/sheets.json` and the three sheets as SVG, `checks/against_building.py` and `checks/self_clash.py`. Use the three detail models introduced here, with `DET-01`'s slab and `DET-02`'s ETICS brought into line with the brief.

## Next

[Chapter 109](109-rendering-the-finished-projects.md) renders the finished projects, details included, and closes Part 17. Then [Part 18](../part-18-digital-twins/index.md) takes the harbour and the gas plant into operation as digital twins. The [appendices](../appendices/index.md) come after it.

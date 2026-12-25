---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [112 · Building the multidisciplinary C01 set](../../v1-5-part-14/112.md).

# 77.2 The construction drawing sets

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-17.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Use the model to coordinate the work. Then close it and see whether you can follow the changes on paper. This chapter creates the first **64 sheets** of the Rheinhafen Quarter’s six sets. [Chapter 77.3](3-tags-symbols-sections.md) adds two sections per services discipline. The [C01 appendix](../../appendices/drawing-sets.md) and its six PDFs contain the resulting **70 sheets**. The table below identifies the checkpoints before those sections are added.

| Set | By | From | Sheets |
| --- | --- | --- | --- |
| A- Architecture | KMU Architekten | `ARC-33-construction-issue` | 23 |
| S- Structure | Statik Rhein GmbH | `STR-03-drawings` | 10 |
| M- Mechanical | Haustechnik Süd | `MEC-07-drawings` | 10 |
| P- Plumbing | Haustechnik Süd | `PLU-07-drawings` | 10 |
| E- Electrical | Elektroplan KA | `ELE-06-drawings` | 10 |
| L- External works | KMU Architekten | `SIT-04-drawings` | 1 |

## Concepts

### Each consultant draws from its own model

Chapters 58 to 63 drew the architect's set from the architect's model. A consultant's set works the same way, in the consultant's own IFC: the drawings are `IfcAnnotation` cameras with `EPset_Drawing`, the sheets `IfcDocumentInformation` with a layout SVG, exactly as in the architect's model. What a consultant's drawing needs that its model doesn't have is the building around the services. That comes from linking the architect's model, as [Chapter 65](../../part-9-documentation-at-scale/65-drawing-linked-models.md) linked the survey: Bonsai cuts and projects the linked model through the same camera.

A link is drawn in the same style as the model's own elements, so a services plan with the architecture linked shows walls as heavily as ducts. The stylesheet fixes that. Bonsai writes every element's IFC class into its SVG classes, so a few lines of CSS after the office stylesheet draw the walls, slabs, columns, doors and windows in grey and leave everything else in black:

```css
.IfcWall, .IfcSlab, .IfcColumn, .IfcBeam, .IfcDoor, .IfcWindow, /* … */ { stroke: #a8a8a8 !important; }
.cut.IfcWall, .cut.IfcSlab, .cut.IfcColumn, /* … */ { fill: #e4e4e4 !important; }
```

That's a rule for the services drawings, not for every set. The structural engineer's own elements *are* walls, slabs and columns, so the structural set draws on its own, without the architecture and without the grey. The external works set has its own paving as slabs, so its rule greys only the buildings' walls and openings.

### Where a services plan cuts

A plan cuts 1.6 m above the floor and looks down: under the cut, things are drawn in projection; at the cut, they're cut. Ducts, pipes, ceiling panels and light fittings are all above 1.6 m, so a plan cut there doesn't show them at all. A services plan cuts just under the slab above instead, here 20 mm under a 250 mm slab's soffit, so everything in the ceiling void is below the cut and drawn, and the walls are still cut. The cut height comes from the storeys: the next storey's elevation, less the slab and the gap.

### What a construction issue is

The design set was issued at P01 and P02, *preliminary*, suitability S2 *For information*, at the design stage. The construction issue starts the C series: every sheet at C01, suitability A1 *For construction*, stage *Construction*. Those are what the title block prints, from the sheet's `IfcDocumentInformation`, and what the register lists. A sheet revised later goes to C02; the register keeps every revision.

## Set up each consultant's drawings

The drawings, sheets and layouts are set up headless, as the architect's were in Chapters 58 and 63, by one shared module, [`project/build/drawing_sets.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/build/drawing_sets.py), and a short build step in each consultant's folder, `MEC-07`, `PLU-07` and so on. For each set it:

1. **Gives the model the project grid.** No consultant's model had one; the grid is the architect's, from the same definitions, so every set's bubbles and lines are the same.
2. **Adds the annotation contexts** Bonsai's drawings use, which a model made by a script may not have.
3. **Writes the set's stylesheet and title block.** The title block is the office's A1 with the consultant's name in place of the architect's.
4. **Adds a plan camera per storey**, cut under the soffit, with the stylesheet and an exclude filter for spaces, furniture and openings, and the automatic references: grid lines and section marks, as Chapter 58's script does.
5. **Adds a sheet per plan**, numbered `M-101` onwards, stamps it C01, and writes its layout SVG.
6. **Writes the register** as a spreadsheet.

Keep the architect's sheet numbers as you revise the views. `ARC-33-construction-issue` stamps every sheet of the design set at C01 and brings the register up to date, sorted by date; the register sheet, A-000, gets a schedule area big enough for the 46 rows it now has.

**Which hall have you drawn?** The existing and demolition plans, A-121 and A-122, both show the shed and two transverse walls. A-123 shows the finished hall. Compare it with A-111 and then check the gallery on A-112. If the shed, the lost floor or the old window assemblies reappear, add `/Pset_.*Common/.Status=DEMOLISH` to the finished camera’s **Exclude** query with ` + `. Keep its other exclusions. Leave the three phase plans on their separate filters.

The C01 build applies this rule to the architectural views, the external works and the final services sets. The consultant’s camera also sees the linked architecture. Check the hall and gallery at 109 and 110 in each services set. In Building A, follow the east lift from A-100 through A-105 and A-106 to A-107. Cross at A-102, through `A01-D001`, and find `B01-D001` on A-112. Use the [gable study](../../part-7-a-larger-project/46-phasing.md#what-carries-the-brick-above-b01-d001) to explain the change in the upper window count.

**A view that no longer covers its floor.** The B1 plan was set up at step 18 on Building A's footprint, like the floors above, and stops at y = 26.4 m. The basement runs to 32 m, and since step 31 that north strip holds the electrical room, its door `AU1-D008` and nine parking bays. In that earlier issue the schedule had all 103 door marks and the model had a tag for every one, so a check of the IFC passed, and the printed plan showed 100. Step 31 now refits the view to the whole basement, 64 × 40 m centred on y = 15 m, makes its grid and section references again for the new bounds, and writes A-100's layout at the new size. Check it the way a reader would: find `AU1-D008` on A-601, then on A-100, with its door swing and the electrical room round it. Then check every mark the same way, with [`checks/marks_on_sheets.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/checks/marks_on_sheets.py). Searching the sheets' text isn't enough: Bonsai writes a tag outside the view into the drawing's SVG too, where the sheet doesn't show it. So the check also tests each tag's position against its plan's view in the model, with room for its symbol:

```bash
python marks_on_sheets.py ../ARC-33-construction-issue.ifc ../../../docs/appendices/drawing-sets
```

```text
239 marks in the model; A-100 8, A-101 23, A-102 17, A-103 17, A-104 17, A-105 59, A-106 59, A-107 1, A-111 20, A-112 18
PASS  every mark is printed on its storey's plan sheet, its tag inside the view, and no sheet has another storey's
```

An earlier test with the shallow basement crop gave this result.

```text
FAIL  AU1-D008: its tag on A B1 PLAN is outside the view (at -11.91, +18.59 m from its centre; the view is ±32 × ±18 m)
```

**Section heads cut by the crop.** Every Building A plan printed the section B-B head as `A-3`: the line ran to the crop's edge and the crop cut the bubble. The construction issue pulls the ends of every plan's, elevation's and section's section and grid lines 15 mm inside the crop at the view's scale, 1.5 m on a 1:100 plan and 3 m on a 1:200 elevation, the services sets' rule ([Chapter 77.3](3-tags-symbols-sections.md)). The first C01 run did it on the plans only, and the elevations and sections printed every grid bubble as a half circle.

**Views placed where they were first put.** Step 23 put each view at a fixed corner, at the scale step 18 gave it. On A-001 the site plan was 1:500, 220 mm wide, near the middle of an A1 sheet that could hold it at 1:200. On every other sheet the view sat high and to the left. The construction issue lays out every sheet again by one rule: the largest scale from ISO 5455's series (1:1, 1:2, 1:5, 1:10, 1:20, 1:50, 1:100, 1:200, 1:500 and so on) at which the sheet's views fit inside the border with a 10 mm margin, clear of the title block, with their view titles. The views are then centred in that space. The space is either the full width above the title block or the full height to its left, whichever gives the larger scale. A sheet with two views moves both by the same number of steps, so they stay at one scale. That puts the site plan at 1:200 and the two details on A-501 at 1:10; every other view keeps its scale and moves to the centre. [`drawing_sets.fit_views`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/build/drawing_sets.py) does it for every set in the project, the consultants' too, and the office stylesheet gives 1:10 the details' line weights ([Chapter 61](../../part-9-documentation-at-scale/61-drawing-styles-per-scale.md)).

**Trees in front of the elevations.** The sheets are made with the site model linked, because the site plan needs the survey. So every view could see the survey's four plane trees, and on A-201 and A-202 they stood in front of the façades. The elevations now leave the trees out with their **Exclude** filter, `IfcGeographicElement, Name=/Plane tree.*/`, and keep the existing ground.

**Room tags on the apartment plans.** At 3.5 mm, `04.15 Bedroom 1` on one line was wider than the bedroom, and each tag sat at its room's centre whatever else was there: on A-105 the bedroom 04.12's name ran across a window mark and a grid line. Each apartment room's tag is now three lines at 2.5 mm, placed at the point nearest the room's centre where it fits inside the room, clear of the door and window tags, the door swings, the grid and section lines and the tags already placed. Eight halls on the two floors have three or four doors each and no such point: they get two lines, where they overlap least, and the step lists them. A 1:50 apartment plan is the proper answer for those.

Find `B00-D001` on the street and `B00-D002` on the quay on A-111. Trace their retained openings through A-121, A-122 and A-123. On A-601 look for one `D-360-315` row with both marks. The current set has 117 door marks and 122 window marks. The two loading pairs remain in the demolition record without marks.

**C01 identity check.** ARC-33 contains 119 IfcDoor occurrences. Look up the two original loading doors by GlobalId, south `1HKK822_fVrwN$a8JNRMqB` and north `00Q9AGPTjOoQcnL9l5Eqtg`. Both have unset Tag and `Pset_DoorCommon.Status` = `DEMOLISH`. Use that status and the phase drawings to justify excluding them. A blank mark alone proves nothing.

Match all 117 remaining Tags, once each, to the plan bodies and the individual marks within grouped A-601 rows. Compare the assigned type per mark. Include `A01-D001` and `B01-D001` together under `D-220-260`. Digital agreement still leaves the print test in [the drawing review](../../v1-5-part-14/114.md).

Compare [S-109](../../appendices/drawing-sets.md#s-109-market-hall-plan) with A-111 at x = 83 m. On the structural plan measure a 3.60 m gap on each long wall. On A-111 the centre leaves occupy 2.00 m between fixed sidelights. A 1.60 m gap on S-109 means the engineer still has the window from an earlier issue. Rebuild the structural extraction from ARC-09 before you reprint the sheet.

Now look beside the south wall at the gallery edge. On S-109 the rectangle in the floor marks the lift pit. Measure 1.94 m north to south and 1.69 m east to west. On A-111 the glazed frame projects 80 mm beyond the cut on each side. If the rectangle is missing, check that the slab still has its opening in STR-01.

Step 33 also writes the room and door schedules again, from the model as it is at the issue. They were last exported in Part 9, before the fit-out split each apartment into rooms grouped in an `IfcZone` and before the riser shaft took floor area from the refuse store and the meeting rooms. A schedule exported at one stage and issued at a later one prints the earlier areas: the first construction issue's A-601 still had 43.9 m² for the refuse store, which is 38.4 m² after the shaft. Now each apartment is one row, its zone, with the number of rooms and their total area, and every other space is a row of its own. The apartment tags on the plans had the same fault: they were tied to the apartment spaces the fit-out removed, so they printed their templates, `{{Name}} {{LongName}}`. The fit-out step now gives each room a tag of its own before it removes the apartment space.

To check an issue for this, compare each row of the issued schedule with the issued model, not with the step that first wrote the schedule. [`checks/room_schedule.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/checks/room_schedule.py) rebuilds every row from the model the way the schedule is made, an apartment's rooms summed unrounded and rounded once, and compares. Before it compares any total, it stops on what would make the comparison meaningless: a space with no area (unknown isn't zero), a room in two apartments (it would be counted twice), a row number twice in the schedule. In the `checks` folder:

```bash
python room_schedule.py ../ARC-33-construction-issue.ifc ../schedules/room-schedule.ods
```

```text
77 rows from the model: 12 apartments of 60 rooms, 65 other spaces; 77 rows in the schedule
Total of the rows counted: 6,495.2 m²; parking bays listed but already in their car park: 262.5 m², not added
PASS  every row matches the model: number, use, codes, area and whether it's counted
```

A parking inventory and a floor total answer different questions. U1.21–U1.41 contribute 21 × 12.5 = **262.5 m²** of nominal bays. To find physical overlap, intersect each bay footprint with the U1.07 floor polygon in ARC-33. In project metres, eleven complete bays, eight cropped to 11.75, U1.23 at 11.515 and U1.41 at 11.000 give **254.015 m²**. Check the north edge at y = 31.70 m, the notch near x = 7.95 m and the east edge at x = 47.70 m. The other 8.485 m² lies outside that polygon. For the schedule, sum only `Counted = yes`. Exclude all 21 inventory rows marked `in U1.07`. Try `--rename "00.01=Café"`. The area still agrees but the use fails.

Make it fail on purpose, twice. With `--drop 04.54` it takes apartment 04.05's living room's area away, in memory, and stops before adding anything up:

```text
FAIL  04.54 Living and kitchen: no NetFloorArea. Unknown, not zero: stopped.
```

And against the first construction issue's schedule, the one written at Part 9's stage, it lists 47 rows that differ, among them:

```text
FAIL  05.05: model 58.4030 m² (58.4), schedule 65.6
```

Before you explain the loss, answer the [client’s question](../../v1-5-part-14/115.md#reply) using the issues you would request. File your answer before opening the [worked comparison](../../v1-5-part-14/115.md#worked-comparison). A signed change in the brief cannot make a stale schedule current.

One thing goes wrong the first time. The layout SVG names each drawing by its camera's GlobalId, and Bonsai's **Create Sheets** looks the drawing up by it. The build scripts give every new entity a stable GlobalId after each step, so that rebuilding gives the same file, so the GlobalId a layout writes during the step is gone by the time the file is saved, and Create Sheets fails with *Instance with GlobalId … not found*. The module gives each camera, before it writes the layout, the GlobalId the build will give it.

## Create every drawing and sheet

For a fresh copy of the **finished** examples, run `python scripts/sync_layouts.py quarter --check` from the examples root. A layout stores both the camera’s GlobalId and the number of the reference on its sheet. A rebuild can change the second while leaving the first alone. Restore the matching IFC and layouts together. If only the numbers changed, run the command without `--check` in a working copy, repeat the check and recreate the sheets. Inspect the view titles.

In Bonsai, a set is two clicks: **Create Drawing** with all drawings selected, then **Create Sheets** with all sheets selected ([Chapter 63](../../part-9-documentation-at-scale/63-sheet-sets-and-batch-issue.md#create-everything)). For six sets on a deadline, [`scripts/drawings/create_set.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/scripts/drawings/create_set.py) does the same in a Blender without a window:

```bash
blender -b --python scripts/drawings/create_set.py -- project/harbour-mec/MEC-07-drawings.ifc project/harbour/ARC-33-construction-issue.ifc
```

It loads the model, links each other model given, switches **Draw Linked Projects** on, and then runs Bonsai's own operators: **Activate Drawing** and **Create Drawing** for each camera, **Build Schedule** for each schedule, and **Create Sheets** for each sheet. The SVGs go where Bonsai puts them, `drawings/` and `sheets/` beside the model. The mechanical set takes about half a minute; the architect's 23 sheets, with the survey linked for the site plan, about two.

Two of Bonsai's steps behave differently without a window, and the script says so when it meets them:

- **A shaded underlay is an OpenGL render**, and a background Blender has no OpenGL. The four elevations have one ([Chapter 58](../../part-9-documentation-at-scale/58-view-setup.md)). The script creates them with their linework only and reports it. To issue them with the underlay, open the model in Bonsai's interface and run **Activate Drawing** and **Create Drawing** on each of the four, then make the sheets again with the script and `--sheets-only`. The C01 elevations in this appendix use the background linework.

    The underlay is a picture of the 3D view, so whatever the view shows is in it: move the 3D cursor out of the way first, or it's drawn on the elevation. Bonsai writes each underlay as a PNG beside the drawing (`SOUTH ELEVATION-underlay.png`) and copies it beside the sheet, which links to it, so keep the PNGs with the SVGs when you send a set.
- **Build Schedule names its SVG after the spreadsheet**, `RHQ-drawing-register.svg`, but the register sheet's layout places the schedule by its name, `RHQ DRAWING REGISTER.svg`. The script copies one to the other after each build.

Mechanical Level 1, as it comes out: the architecture in grey, the ductwork, the ceiling panels and the risers in the new shaft in black, on Haustechnik Süd's title block:

![Sheet M-103: the mechanical services on Level 1, the architecture linked in grey and the ductwork, ceiling panels and the risers in their shaft in black, on Haustechnik Süd's A1 title block at C01](../../appendices/drawing-sets/M-103.svg)

The structural set, on its own: the cores, the columns on the grid and the slab edge:

![Sheet S-103: the structure on Level 1, the cores' walls and the columns on the grid, on Statik Rhein's title block](../../appendices/drawing-sets/S-103.svg)

## Print and bind the sets

Bonsai prints each sheet to PDF with the program named in **SVG to PDF Command**, usually Inkscape ([Chapter 32](../../part-5-documentation/32-sheets-and-titleblocks.md#pdf)). A set is issued bound, one file with a page per sheet. [`scripts/drawings/sheets_to_pdf.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/scripts/drawings/sheets_to_pdf.py) does both, with CairoSVG and pypdf, and adds a bookmark per sheet:

For the book, make a separate teaching copy of each finished set. Every discipline’s template carries the warning even when a sheet is detached. `prepare_quarter.py` shortens the displayed project date and gives the elevations, sections and details legible level labels in the margins. It leaves the native SVGs and IFC timestamps alone. Use an empty output folder for each set. Here is the mechanical example after [adding the two sections](3-tags-symbols-sections.md#sections).

```bash
python scripts/drawings/prepare_quarter.py project/harbour-mec/sheets build/M
python scripts/drawings/sheets_to_pdf.py build/M RHQ-M-construction-C01.pdf
```

```text
12 sheets to RHQ-M-construction-C01.pdf
```

Open the bound pages. On A-601 learn the [last-row method](../../part-9-documentation-at-scale/64-schedules-that-round-trip.md#can-you-read-the-last-row). Then inspect the bottom border and last readable columns of [the C01 schedule on A-601](../../appendices/drawing-sets.md#a-601-schedules). On M-111 separate the +4.200 gallery datum from Level 1 at +4.500. The six finished sets follow.

| Set | PDF |
| --- | --- |
| A- Architecture, 23 sheets | [RHQ-A-construction-C01.pdf](../../downloads/drawing-sets/RHQ-A-construction-C01.pdf) |
| S- Structure, 10 sheets | [RHQ-S-construction-C01.pdf](../../downloads/drawing-sets/RHQ-S-construction-C01.pdf) |
| M- Mechanical, 12 sheets | [RHQ-M-construction-C01.pdf](../../downloads/drawing-sets/RHQ-M-construction-C01.pdf) |
| P- Plumbing, 12 sheets | [RHQ-P-construction-C01.pdf](../../downloads/drawing-sets/RHQ-P-construction-C01.pdf) |
| E- Electrical, 12 sheets | [RHQ-E-construction-C01.pdf](../../downloads/drawing-sets/RHQ-E-construction-C01.pdf) |
| L- External works, 1 sheet | [RHQ-L-construction-C01.pdf](../../downloads/drawing-sets/RHQ-L-construction-C01.pdf) |

## The register

The architect's register is a schedule on its own sheet, A-000, as in [Chapter 62](../../part-9-documentation-at-scale/62-title-blocks-and-revisions.md): every sheet's revisions, the design issue's and the construction issue's, in the order they were issued.

![Sheet A-000: the drawing register, every architectural sheet at P01 or P02 for the design issue and C01 for construction](../../appendices/drawing-sets/A-000.svg)

Each consultant's register is the spreadsheet the build step writes, `drawings/register.csv` in its folder, which goes with the set as its transmittal ([Chapter 99](../../part-15-running-bim-in-a-practice/99-cde-and-opencde.md)).

## What the first 64 sheets leave to do

Open the initial service plans at MEC-07, PLU-07 and ELE-06 before adding the next chapter’s annotation. Check which questions a reader could answer without opening the model.

- **Tags and sizes.** A duct has its size on the drawing; here it's in the model, in its type name. Bonsai's tag annotations, placed per element, would print it.
- **Symbols.** Electrical drawings use symbols, not the fittings' outlines, which at 1:100 are a few millimetres. Bonsai can draw an annotation symbol per fitting type.
- **Sections and details.** Only the architect's set has them. The services need sections through the corridor and the shaft; the structure, its connections.
- **The elevations' underlay**, which needs Bonsai's interface, as above.

The next chapter adds the services tags, symbols and sections. The structural connections remain a separate design task.

## Check your results

| Check | Expected |
| --- | --- |
| `--compare` | `ARC-33`, `STR-03`, `MEC-07`, `PLU-07`, `ELE-06`, `SIT-04` match |
| `create_set.py` | Every drawing and sheet created; 23, 10, 10, 10, 10 and 1 sheets |
| Each consultant's sheets | Its own title block, at C01, *For construction*, *Construction stage* |
| Services plans | The architecture in grey; ducts, pipes, panels and fittings in black |
| A-000 | 46 register rows, all visible |

## Common problems

**Create Sheets fails with *Instance with GlobalId … not found*.**
: The layout names a drawing by a GlobalId the model no longer has. Regenerate the layout from the saved model, or give the camera its final GlobalId before writing the layout, as `drawing_sets.py` does.

**Create Sheets fails on *view-title.svg*.**
: The project hasn't got Bonsai's view-title marker in `layouts/assets/`. Bonsai copies it there when it creates the first sheet from its interface; `create_set.py` copies it if it's missing.

**A services plan shows no ducts.**
: It's cut at 1.6 m: everything in the ceiling is above the cut. Cut it under the soffit.

**The linked architecture is drawn in black.**
: The drawing's stylesheet isn't the set's: check `Stylesheet` in its `EPset_Drawing`, and that the CSS file is in `drawings/assets/`.

## Checkpoint

The six construction issues, each with its set: `project/harbour/ARC-33-construction-issue.ifc`, `project/harbour-str/STR-03-drawings.ifc`, `project/harbour-mec/MEC-07-drawings.ifc`, `project/harbour-plu/PLU-07-drawings.ifc`, `project/harbour-ele/ELE-06-drawings.ifc` and `project/harbour-site/SIT-04-drawings.ifc`, with their layouts, title blocks, stylesheets and registers.

## Next

The sets are drawn; [Chapter 77.3](3-tags-symbols-sections.md) adds what makes them services drawings: size tags on every run, symbols for the electrical fittings, and sections through the corridor and the riser shaft.

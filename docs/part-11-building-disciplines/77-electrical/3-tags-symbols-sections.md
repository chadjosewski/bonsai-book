---
shots:
- id: 77-31
  file: ../images/77-31-mechanical-tags.png
  kind: diagram
  status: manual
  note: Part of sheet M-103 as Bonsai's Create Sheets made it from MEC-08-annotation, by scripts/drawings/create_set.py
- id: 77-32
  file: ../images/77-32-electrical-symbols.png
  kind: diagram
  status: manual
  note: Part of sheet E-103 as Bonsai's Create Sheets made it from ELE-07-annotation, by scripts/drawings/create_set.py
- id: 77-33
  file: ../images/77-33-level-5-and-roof.png
  kind: ui
  size: [1800, 618]
  status: manual
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [113 · Services tags, symbols and coordinated sections](../../v1-5-part-14/113.md).


# 77.3 Tags, symbols and sections: from a printed model to services drawings

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-17.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

[Chapter 77.2](2-drawing-sets.md) drew the services sets from the models, and ended with what they didn't have: a duct's size was in the model but not on the drawing, an electrical plan showed each fitting's outline a few millimetres across, and only the architect had sections. A contractor can't price or install from that. This chapter adds the three things that make a services plan a services drawing: size tags where there is room to read them, a symbol for every electrical fitting, and sections through the corridor and the riser shaft. Each is an annotation in the consultant's own IFC, so Bonsai draws it, and the next issue keeps it.

By the end you'll have the mechanical, plumbing and electrical sets at 12 sheets each, and the checkpoints `MEC-08-annotation`, `PLU-08-annotation` and `ELE-07-annotation`.

## Concepts

### A tag is text tied to an element

In Bonsai, a tag is a text annotation assigned to a product: its text can be a template, `{{type.Name}}` or `{{Pset_…​.…}}`, which Bonsai fills in from that product each time it creates the drawing ([Chapter 60](../../part-9-documentation-at-scale/60-annotation-at-scale.md)). Change a duct's type and the next drawing says so, with nobody retyping a label. That's the difference from text typed onto a drawing, and why a tag is worth the trouble of tying it.

The services types here are named by size, `SD-RECT-500x300`, `CW-DN32`, `LAD-300`, so `{{type.Name}}` is the tag. A project whose type names say something else tags with a property instead.

### A symbol is what an electrical plan draws

An electrical plan doesn't draw a socket outlet as a box 80 mm across; it draws the socket's symbol, the same size on every drawing at every scale, from IEC 60617. Bonsai draws a symbol for a text annotation whose `EPset_Annotation.Symbol` names one in the drawing's symbols file, `drawings/assets/symbols.svg`, in paper millimetres. So a symbol is a tag with a picture, placed at the fitting, and the stylesheet leaves the fitting's own outline out.

## Place and check the size tags

A plan has hundreds of segments; it needs one tag per run, not per segment, and none on top of another. [`project/build/annotate_sets.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/build/annotate_sets.py) does it for each plan camera:

1. **Find the runs.** Each segment's geometry gives its extent; a segment much longer one way than the other, and level, runs that way. Segments of one type at one height on one line, with gaps of less than 1.5 m (a fitting or a tee), are one run.
2. **Try one tag beside each run.** Start in the middle and turn the text to read along the run. Skip horizontal runs with less than 2.5 m visible on that plan.
3. **Keep tags apart.** Each tag's box on the plan is kept, and so is every run's footprint; a tag that would overlap either tries the other side, then other places along its run, and is left off the plan if nowhere is clear. Longer runs are tagged first, so the mains get the best places.
4. **Tag the risers.** A segment that's tall and narrow is a riser; where it crosses a plan, it's tagged just east of it, in the small text size, stacked below its neighbours where several rise together in the shaft.

The mechanical step, `s08_annotation.py`, is two lines on top of it:

```python
AS.tag_runs(model, ("IfcDuctSegment", "IfcPipeSegment"))
AS.add_sections(model, CHECKPOINT, HERE.parent, "M", "Mechanical", "HTS-A1", ISSUE, first=11)
```

The plumbing step tags `IfcPipeSegment`, and the electrical step tags `IfcCableCarrierSegment`. Read the placement report before you open the drawings. Count a run or riser each time it is eligible on a plan. Keep the short runs separate. The electrical column counts containment tags only. Fitting symbols have their own check below.

| Size tags across ten plans | Mechanical | Plumbing | Electrical |
| --- | ---: | ---: | ---: |
| Short horizontal runs skipped | 38 | 39 | 0 |
| Eligible runs and risers | 210 | 354 | 31 |
| Placed | 187 | 351 | 31 |
| No clear position | 23 | 3 | 0 |

For each set, add the last two rows and compare with the eligible count. On M-103, 24 tags fit, seven short runs were skipped and seven candidates had no clear position. On P-101 two candidates had no clear position. Mark the omissions for a larger view or a separate reference. Counting just the printed tags would miss them.

![Part of sheet M-103, Level 1: the supply ductwork tagged with its sizes, the branches to the offices along them, the heating mains in the corridor, and the risers in the shaft tagged beside it](../images/77-31-mechanical-tags.png)

## Symbols for every fitting

`AS.symbols()` writes the electrical set's symbols file, with six symbols drawn after IEC 60617 (socket outlet, light fitting, emergency light fitting, detector, call point, distribution board) and the markers Bonsai's drawings use for sections and elevations, and adds the stylesheet rule that leaves the fittings' outlines out:

```css
.IfcOutlet, .IfcLightFixture, .IfcSensor, .IfcAlarm, .IfcElectricDistributionBoard { display: none !important; }
```

The rule hides exactly the classes that get a symbol, the board included: hide a class without giving it a symbol and its fittings vanish from the plan; give a class a symbol without hiding it and the plan shows both, the symbol over the outline. Protective devices and switches get neither: they're inside their boards, and the board's symbol stands for them.

Then it puts one symbol annotation on each socket, light fitting, detector, call point and board, tied to the fitting, with `Symbol` set, on the plan of the storey the fitting is contained in. That's the drawing convention, a floor plan with its ceiling's lights, and it's decided by containment, not by height. The first issue chose by height, putting a fitting on every plan whose depth took in its middle; Level 5's ceiling lights, 21.18 m up, fell inside both the Level 5 plan's range (to 21.23 m) and the roof plan's, so 70 of them were drawn on the roof plan too, and 572 fittings in all appeared twice. Now the step reports what it did: `947 placed for 947 fittings, 0 on no plan`. A fitting that's in no plan's storey, or outside its plan's crop, is listed by name, not skipped. An emergency light fitting is known by its type, `EM-3`; a name that says "emergency" on another type also works, with a warning, since a name is easier to get wrong than a type. The fittings stay in the model, with their outlines in 3D, and so do the circuits Chapter 77 gave them; only the drawing shows them as symbols.

To check a sheet, pick a fitting and follow it: `05.07 light 1` (`#8075` in ELE-07) is contained in Level 5, so it has one symbol annotation, in E LEVEL 5 PLAN's group. Look at the same place on E-107 and on E-108, the roof plan above it, with the same crop on both:

![The same part of sheets E-107 (Level 5) and E-108 (the roof), cut at the same place: 05.07 light 1's symbol, ringed, on Level 5, and nothing at that place on the roof. The architecture underlay is left out of this comparison](../images/77-33-level-5-and-roof.png)

The roof plan has one fitting symbol on the whole sheet, elsewhere: the call point by the east core's roof door, `East core door Roof call point`. A regression test for this sheet is "the light is on Level 5's plan and not on the roof's, at that place", not "the roof plan is empty": equal totals on every sheet would still pass if two floors' symbols were swapped.

The symbols themselves, on an office floor:

![Symbol key, from sheet E-103, Level 1 (an office floor, not Level 5): light fittings, sockets, detectors and the boards in the cores as IEC 60617 symbols, and the cable trays and ladders tagged](../images/77-32-electrical-symbols.png)

## Sections

`AS.add_sections()` adds two section cameras to each set, with the set's stylesheet, so the architecture is drawn in grey and the discipline's services in black:

| Section | Where | Shows |
| --- | --- | --- |
| 1-1, along the corridor | Building A at y 8.4, looking north | The services in the corridor's ceiling on every floor, and the drops to the plant |
| 2-2, through the riser shaft | x 16.0, looking east, 4.5 m deep | Every riser in the shaft from B1 to the roof, and where each floor's services leave it |

Each goes on a sheet of its own, 111 and 112 after the plans, at 1:100, and into the set's register. Then the plans' references are synced again ([Chapter 58](../../part-9-documentation-at-scale/58-view-setup.md)), so every plan the cuts cross gets the two section marks, and the sections get the grid and the levels.

Both cuts are in Building A, so the plans of the Market Hall and the Gallery have no section marks: the sync adds a mark only where the section's box crosses the plan. In each set that's eight of its ten plans with marks and two without (24 of the three sets' 30), and the two are right. Don't add marks to them to make a count come out even; check instead that each mark leads to the view it names.

The sync draws a reference line to the edge of the view, so its bubble sits on the crop's edge and prints cut in half: in the first issue, the top end of the section through the shaft on all 24 Building A plans, and its mark on the three corridor sections. The script syncs both sections once both exist, so each has the other's mark (made one after the other, the first had none, and Bonsai added it later at full length), and then moves every end of every section and grid line to 1.5 m (15 mm on the sheet) inside its crop, on the plans and the sections alike. Tags get the same rule: one whose box would cross the crop's edge isn't placed there but in the next clear place inside it. Look at the top and side edges of each sheet at full size after a rebuild: a text search finds a clipped tag as easily as a whole one.

### Can you read the levels?

On [M-111](../../appendices/drawing-sets.md#m-111-section-1-1-along-the-corridor), start at B1 (−3.400 m), find Level 4 (+14.700 m) and finish at the roof (+21.500 m). Repeat on section 112 and the two plumbing and electrical sections. Follow the two close lines at the bridge back to their own labels. At 1:100, the 300 mm drop from Level 1 to the gallery takes just 3 mm on paper.

The original text starts at the drawing’s right crop. The [teaching export](2-drawing-sets.md#print-and-bind-the-sets) reads each reference line and its level from the native SVG and adds a leader in the sheet margin. The two buildings share zero. The gallery reference belongs to B even though the section cuts A.

## Create the sets again

The drawings change, so this is a full run of [`create_set.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/scripts/drawings/create_set.py), with the architect's model linked:

```bash
python scripts/sync_layouts.py quarter --check
blender -b --python scripts/drawings/create_set.py -- project/harbour-mec/MEC-08-annotation.ifc project/harbour/ARC-33-construction-issue.ifc
python scripts/drawings/prepare_quarter.py project/harbour-mec/sheets build/M
```

Bonsai fills in every `{{type.Name}}`, draws every symbol from the set's file, and creates the 12 sheets.

One thing went wrong in testing. After the tags were changed and the model rebuilt, the sheets were created from the new IFC with the old layouts, and Create Sheets failed on the sections with `KeyError: 'Name'`. A layout names its drawing's reference by the IFC's entity id, which changes when a rebuild adds or removes anything before it, so the old layout pointed at an entity that wasn't a reference any more. A layout and its IFC go together: whenever one is rebuilt, copy both.

## Check your results

| Check | Expected |
| --- | --- |
| `--compare` | `MEC-08-annotation`, `PLU-08-annotation`, `ELE-07-annotation` match |
| The plans | Tally placed and omitted tags against the report. Inspect crowded runs and the crop at full size |
| The electrical plans | Symbols for the fittings, no outlines |
| Sheets 111 and 112 | Read the grid bubbles, floor names and elevations. Follow the marks from the eight Building A plans. The hall and gallery plans have no section marks |
| `drawings/register.csv` | 12 rows in each set |

## Common problems

**A tag prints `{{type.Name}}`.**
: The annotation isn't assigned to a product, or its product has no type. Assign it to the segment.

**A symbol doesn't draw.**
: The `Symbol` names a group that isn't in the drawing's symbols file. Check the file Bonsai's `Symbols` setting points at, in `drawings/assets/`.

**Fittings are drawn twice, outline and symbol.**
: The stylesheet rule that hides the outlines isn't in the drawing's stylesheet. Add it to the set's CSS.

**Create Sheets fails with `KeyError: 'Name'`.**
: The layout belongs to an older build of the IFC. Write the layouts and the IFC from the same build.

## Checkpoint

`MEC-08-annotation.ifc`, `PLU-08-annotation.ifc` and `ELE-07-annotation.ifc`, with the sets' new layouts, the electrical set's `symbols.svg`, and 12 sheets in each of the three sets.

The files are in the example files' repository, each set in its consultant's folder: [`harbour-mec`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/harbour-mec), [`harbour-plu`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/harbour-plu) and [`harbour-ele`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/harbour-ele) (the checkpoint, `layouts/` and `drawings/assets/`, where the electrical set has its `symbols.svg`). The sheets are generated: run `create_set.py` as above to make them, or take them from the appendix's PDFs.

## Next

That completes Part 11 and the Intermediate tier. The Advanced tier starts with [Part 12](../../part-12-construction-and-operation/index.md), *Construction and operation*: costs, programmes, handover and the building's life after it's built.

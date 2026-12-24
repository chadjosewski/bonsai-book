---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [128 · Repairing the construction issue](../../v1-5-part-16/128.md).

# 105.1 The construction issue: faults fixed, supports, instruments and drawings

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-17.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Chapter 104's check found the brief's four planted faults, and Chapter 105 issued the plant's documents with them still in. That's the design issue, P01: right for teaching the checks, wrong for building from. This chapter makes the construction issue, C01. It fixes the four faults, adds what a plant needs before it can be built and the design issue didn't have (pipe supports off the rack, and the level transmitters the control valves work from), and draws the set a piping contractor builds from: piping layouts made in Bonsai, an isometric of every line, and the plot plan. Each is checked: the piping check that found the faults finds nothing, a new support check measures every run against its span, and a clash run across the four models comes back empty.

By the end you'll have the C01 models, their checks, and the drawings, which are all in [the appendix](../../appendices/drawing-sets-gas-plant.md) and as PDFs to download.

## Concepts

### A revision keeps its elements' identities

A construction issue is the same plant, revised, not a new one. A valve swapped for one of the right rating is the same valve in the same place on the same line, and a facilities team, a twin or a 4D programme that knew it by its GlobalId at P01 should still find it at C01. In Bonsai you'd get that for free, editing the P01 file and saving it as C01. The plant's build scripts, though, make each model from nothing, so they have to keep the identities deliberately.

They do it with the GlobalId seed. Every build step gives each new element a GlobalId derived from the step's name, the element's class and name, and its count, so a rebuild writes the same file ([Chapter 57](../../part-8-data-that-works/57-model-quality.md)). A C01 step that seeds from the P01 step's name, `MBR-PIP` rather than `MBR-PIP-C01`, gives every element that's still there the GlobalId it had at P01; only what's new gets a new one. The construction issue's steps set `GUID_SEED`, and `build_project.py` uses it:

```python
CHECKPOINT = "MBR-PIP-C01"
GUID_SEED = "MBR-PIP"
```

Comparing the two issues by GlobalId shows the result:

| Model | P01 products | C01 products | Kept | Added |
| --- | --- | --- | --- | --- |
| `MBR-PIP` | 1,719 | 1,751 | 1,719 | 32: the new relief line, its relief valve and tee, a pressure transmitter, their ports |
| `MBR-EQP` | 118 | 123 | 118 | 5: V-102's relief nozzle and four level transmitters |
| `MBR-STR` | 162 | 326 | 162 | 164: the pipe supports |

Nothing was removed, and nothing that stayed changed its identity: the swapped gate valve kept its GlobalId and got a new type.

### What a support is for

A pipe between two supports sags under its own weight and its contents', and the longest span a line can have depends on its size, its wall and what's in it. ASME B31.1 publishes suggested spans for steel pipe: 2.1 m for DN25 full of water, 7.0 m for DN300, longer for gas. Plant designers use tables like it as a first check; a stress engineer checks the lines that matter. The design issue supported only the rack's lines, on a shoe at every frame. Everything off the rack, from the inlet line at +1.2 to the relief lines at +8.0, hung in the air.

## The four faults, fixed

Each fault is fixed where it was made: in the definitions the models are built from, not in the models. `definitions.construction_issue()` makes the changes, and each C01 step calls it before building:

| Fault (Chapter 104) | The fix at C01 | Where |
| --- | --- | --- |
| `50-DR-8014-A1-N` isn't joined to its tee on the drain header | Joined: the line list's `unconnected@end` is gone | `lines-C01.csv` |
| A Class 300 gate valve on `250-PG-2005-B1-N`, a Class 600 line | A Class 600 gate valve, the line class's own | `lines-C01.csv` |
| `80-FL-7012-A1-N` runs through V-201A's platform at +5.000 | The platform comes down to +3.400, like V-201B's, under the relief valve | `PLATFORMS` |
| V-102, the slug catcher, has no relief path | A relief nozzle on its top, `PSV-1021`, and a new line, `80-FL-7010-A1-N`, to a new tee on the flare header | `EQUIPMENT`, `RELIEF_VALVES`, `lines-C01.csv` |

The line list is a revision too: `lines-C01.csv` beside `lines.csv`, the way a project keeps each issue of its line list. The difference between them is the whole of the piping's change:

```text
< 250-PG-2005-B1-N,...,check@start;gate-cl300@start,Compressor A discharge to aftercooler A
> 250-PG-2005-B1-N,...,check@start;gate@start,Compressor A discharge to aftercooler A
> 80-FL-7010-A1-N,psv:PSV-1021,tee:TEE-7010,direct@8.0,,Slug catcher relief to the flare header
< 300-FL-7001-A1-N,...,tee:TEE-7011@x=40.5:UP;tee:TEE-7012@x=65.0:UP;...
> 300-FL-7001-A1-N,...,tee:TEE-7011@x=40.5:UP;tee:TEE-7010@x=43.0:UP;tee:TEE-7012@x=65.0:UP;...
< 50-DR-8014-A1-N,...,gate@start;unconnected@end,Scrubber B drain
> 50-DR-8014-A1-N,...,gate@start,Scrubber B drain
```

The new relief line is the one fix that's a design decision, not a correction: a relief valve's size and set pressure come from the process engineer's relief study, so `PSV-1021` carries "see the relief valve data sheet", as the plant's other relief valves do.

Chapter 104's check, run on the C01 models:

```bash
python checks/check_piping.py MBR-PIP-C01.ifc MBR-EQP-C01.ifc MBR-STR-C01.ifc
```

```text
1158 ports, 70 nozzles met, 61 valves, 4 platforms
Ends: OK
Ratings: OK
Clashes: OK
Relief: OK
```

The test that keeps it honest now has both halves: the P01 models must give exactly the four faults, and the C01 models must give none (`checks/tests/test_checks.py`).

## What else the construction issue needed

### A clash run across the models

Chapter 104's check looks for four things. A clash run looks for everything, and the first one on the C01 models found eleven clashes the check couldn't: every battery limit and cap was drawn over its pipe's last 150 mm, a modelling slip in the design issue's piping. From C01 on, `end_fitting` puts them beyond the pipe's end. With that and the supports below, the clash run is clean:

| Clash set | Clashes |
| --- | --- |
| Steel against piping | 0 |
| Steel against equipment | 0 |
| Steel against civil works | 0 |
| Piping against equipment | 0 |
| Piping against itself | 0 |

### Supports off the rack

The structure step now walks every horizontal run of every line off the rack, above grade, and places supports along it at most a span apart, as far apart as the span allows. Where a support can go depends on what's under the line:

| Where | Support | Number |
| --- | --- | --- |
| Open ground | An HEA 160 post from grade, an IPE 160 head across the line, a shoe on the head | 38 |
| In the compressor shelter, under its roof | A rod hanger, M20, from the roof | 11 |
| Over the shelter's roof | A post standing on the roof | 8 |
| Crossing the rack | A post on its top stringer, or a hanger from the stringer above | 9 |

A post can't stand on a road, in a building, on the rack's footprint, on a platform, on or beside equipment, or under another pipe, and it can't sit under a valve or a tee: each support is checked against all of them before it's placed. That's 66 supports on 24 lines, each a post or hanger with a `MBR_Support` property naming its line and its kind.

The spans come from B31.1: its water column for liquid services, `CO`, `PW`, `TG` and `DR`, its gas column for the rest. They're conservative for gas lines in service, and right for their hydrotest, when they're full of water.

A new check, [`checks/check_supports.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/checks/check_supports.py), measures what the build placed. It doesn't trust the build: it reads the two models, finds every horizontal run of pipe from the segments' placements, finds every element in the steel model whose `MBR_Support` names that line, and measures the longest unsupported length on each run:

```bash
python checks/check_supports.py MBR-PIP-C01.ifc MBR-STR-C01.ifc
```

```text
86 runs, 93 supports
  note: 100-PG-1004-C1-N at +5.06, x 36.2–46.5: 6.0 m unsupported, span 5.2 m (on the rack)
  note: 25-FG-6005-A1-N at +4.00, x 80.1–83.5: 3.5 m unsupported, span 2.7 m (small bore, field supported)
  ...
Supports: OK
```

The notes are the two kinds of line it lists instead of failing. Lines on the rack sit on its frames, 6 m apart, which is normal for a rack and more than B31.1's water spans for the smallest lines on it. Small-bore lines, DN50 and under, are supported in the field from the steel and the larger lines around them, as a piping set's general notes usually say; the four that the build couldn't support at their span are all small bore. Run against the design issue, the same check fails 19 runs.

### Level transmitters

Three control valves in the design issue, `LV-1005`, `LV-1007` and `LV-3004`, control vessel levels, and nothing measured them. A control valve needs its transmitter, and ISA 5.1 gives them the same loop number: `LT-1005` and `LT-1007` on the inlet separator, for its condensate and water levels, and `LT-3004` on the contactor, for its rich TEG. The slug catcher gets `LT-1002`, for its high-level alarm. They're `IfcSensor`s of type `LEVELSENSOR` on the vessels' shells in the equipment model, each with `MBR_Instrument` saying what it measures and how it's connected. On the fuel gas, the pressure control valve `PV-6001` gets the transmitter downstream of it that it controls to, `PT-6001`, as a tapping on `50-FG-6002-A1-N`.

The brief says instruments aren't modelled in detail (§ 6), and these aren't: each is a placeholder of the right class, tag and position, the way the line instruments were in Chapter 104, so it can be scheduled, tagged on drawings and found by a twin.

## Piping layouts in Bonsai

A piping layout is a plan of a part of the plant, looking down from above everything, with every line drawn and numbered and every item of equipment tagged. They're drawn here the way the Rheinhafen Quarter's services drawings were in [Chapter 77.2](../../part-11-building-disciplines/77-electrical/2-drawing-sets.md): cameras and sheets in the piping model, with the other models linked, and Bonsai's Create Drawing and Create Sheets.

The build step, `s08_layouts.py`, adds to the piping model:

1. **An overall piping plan** at 1:200, the whole plot on one A1 sheet, and **six piping layouts** at 1:100: the plot cut into three by two, each 37 by 35 m, named for what's in it.
2. **A cut at +14.0**, above the flare header's highest branches and the contactor, so the whole plant is in projection, seen from above. Only the flare stack rises through it.
3. **A stylesheet** that draws the piping black, the equipment in a mid grey and the steel and civil works in a light one, by IFC class, as Chapter 77.2's did for the services and the architecture.
4. **Labels**: every item of equipment's tag on every plan it's on, and on the layouts each line's number beside one of its horizontal runs on that sheet, turned to read along it. ([Chapter 105.2](2-construction-drawings.md) places them clear of one another.) They're Bonsai text annotations in each drawing's group, so they're in the IFC and on the drawing, and Bonsai can move them.
5. **Sheets PL-101 to PL-107**, on the piping designer's A1 title block, Emsland Anlagenplanung, at C01, *For construction*, with the register.

Then, as in Chapter 77.2, Bonsai creates them, with the equipment, steel and civil models linked:

```bash
blender -b --python scripts/drawings/create_set.py -- MBR-PIP-C01-layouts.ifc MBR-EQP-C01.ifc MBR-STR-C01.ifc MBR-CIV.ifc
```

The south layout: the two compressors in their shelter, the scrubbers, the suction and discharge headers and the condensate and produced water lines along the shelter, each numbered:

![Sheet PL-106: piping layout south, the compressors K-201A and K-201B, the scrubbers V-201A and V-201B, and the lines between them, each tagged and numbered, on Emsland Anlagenplanung's A1 title block at C01](../../appendices/drawing-sets/PL-106.svg)

## Isometrics of every line

Chapter 105's `isometrics.py` drew three lines. A construction set needs every one: 55 at C01. Running it over the whole line list found two things it couldn't do, both now fixed. It couldn't start a line at a battery limit or a cap, because it looked for the first element with an inlet, and a battery limit has only an outlet; it now starts at a one-port fitting if the line has one. And its white halos behind the labels used the SVG `paint-order` property, which browsers draw and some converters don't: CairoSVG, which prints the PDFs, drew the halo over the text and hid it. Each label's halo is now a copy of the label drawn first.

```bash
cd deliverables/C01
for line in $(cut -d, -f1 ../../lines-C01.csv | tail -n +2); do python ../isometrics.py ../../MBR-PIP-C01.ifc $line; done
```

The new relief line, from `PSV-1021` on top of the slug catcher up to +8.0, south across to the rack, and down into its tee on the flare header:

![The isometric of 80-FL-7010-A1-N, the slug catcher's new relief line: from PSV-1021 (START), up, along and down into the flare header's new tee (END), every straight run dimensioned in millimetres, with its bill of materials](../../appendices/drawing-sets/iso/80-FL-7010-A1-N.svg)

Each line's PCF is written beside its sketch, for a plant design tool or Isogen to read (Chapter 105).

**Check the title block against the line list, not by eye.** The sketch's *Pipe class* field comes from the line's pipe segments' types (`MBR_PipeClass`). The first version of the script read it from whichever part the walk met first, and on the six lines that start at a valve or a relief valve, 80-FL-7010 to 7014 and 100-CO-1006, that part has no class: they printed `None, None` while their bills of materials named an A1 pipe. The script now reads only the pipes, prints both classes if a line's pipes carry two (a specification break), and stops if a line has none.

Then check every line, not only the ones you know about. [`deliverables/check_isometrics.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/deliverables/check_isometrics.py) starts from the issue's register, `lines-C01.csv`, all 55 lines with the new relief line, and stops if a line is in it twice. Then it compares both ways: a line in the register with no sketch, PCF, spool list or pipes in the model fails, and so does a sketch or PCF for a line that isn't in the register. For each line, the class in its number (`C1` in `300-PG-1003-C1-N`) and that class's rating in `pipe-classes.csv` must be what the sketch prints, and the class what the PCF's `PIPING-SPEC` says. It then reads inside the files, because a name proves nothing about what's in a file: the sketch's title and the PCF's `PIPELINE-REFERENCE` must be the line; the spool list must have its columns, at least one row, only this line's rows, each spool once, and the same rows as the combined list; and its pipe must add up to the PCF's, from the PCF's pipe end points, within the 10 mm rounding of the list's lengths. From `deliverables/`:

```bash
python check_isometrics.py ../lines-C01.csv ../pipe-classes.csv ../MBR-PIP-C01.ifc C01
```

```text
55 lines in the register; 55 in the model, 55 sketches, 55 PCFs, 55 spool lists
PASS  every line has its sketch, PCF and spool list, and they agree with each other and the register (not checked: geometry against the model, and import into a receiving application)
```

The PASS line says what was checked, and what wasn't. The PCFs haven't been imported into a fabrication or stress-analysis application, and the check doesn't compare them with the model's geometry, so this is a consistency check on the package, not a statement that it's ready to fabricate from.

Try it on a copy of `C01` with three mistakes in it: one sketch deleted, one sketch's rating changed, and an old sketch for a line that's gone. Each is listed:

```text
FAIL  80-FL-7010-A1-N: in the register, no sketch
FAIL  80-FL-7099-A1-N: a sketch, not in the register
FAIL  80-FL-7011-A1-N: the sketch prints A1, Class 300, expected A1, Class 150
3 problem(s)
```

Two harder mistakes: swap the contents of `400-PG-1001-C1-N.pcf` and `400-PG-1002-C1-N.pcf` under their own names, both C1, so the class check can't see it, and empty `400-PG-1001-C1-N-spools.csv` but for its header. The first version of this check passed both. Now:

```text
FAIL  400-PG-1001-C1-N: the PCF is for 400-PG-1002-C1-N
FAIL  400-PG-1001-C1-N: the spool list has no rows
FAIL  400-PG-1002-C1-N: the PCF is for 400-PG-1001-C1-N
FAIL  400-PG-1002-C1-N: the spool list has 8.33 m of pipe, the PCF 30.690 m
4 problem(s)
```

The class token in a line number corroborates the class: it's how the number was made. It doesn't prove the design is right; that's the piping engineer's check of the line against the class's service, and the model's pipe types are what the sketch prints.

## Bind and issue

The plot plan, redrawn from the C01 models with the revision in its title block, opens the layout set; the isometrics are a set of their own:

```bash
python deliverables/plot_plan.py MBR-EQP-C01.ifc MBR-STR-C01.ifc MBR-CIV.ifc MBR-plot-plan-C01.svg "C01 2027-01-15 Construction issue"
python scripts/drawings/sheets_to_pdf.py layouts-and-plot-plan/ MBR-PL-construction-C01.pdf
python scripts/drawings/sheets_to_pdf.py deliverables/C01/ MBR-ISO-construction-C01.pdf
```

| Set | Drawings | PDF |
| --- | --- | --- |
| Plot plan and piping layouts | 8 | [MBR-PL-construction-C01.pdf](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/drawings/C01/MBR-PL-construction-C01.pdf) |
| Isometrics | 55 | [MBR-ISO-construction-C01.pdf](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/drawings/C01/MBR-ISO-construction-C01.pdf) |

The handover IDS from Chapter 105 passes on all three C01 models. It checks the models' products and their properties, the pipe class on every pipe type among them; it doesn't read the sheets. A title block printing `None, None` passed it, which is why the comparison above checks the drawings themselves.

## What the set doesn't have yet

A contractor would also expect:

- **Sections**, through the rack and the compressor shelter, to show the elevations the plans can't.
- **Support details**: the posts and hangers are modelled and checked, but a support has a standard detail drawing, and each support a tag that points to it.
- **A plant grid** on the layouts, from the rack's frames, to set equipment and lines out from.
- **Spools**: isometrics split into the pieces that are welded in the shop and fit on a truck, each with its own number.
- **The elevations' shading**, which needs Bonsai's interface ([Chapter 77.2](../../part-11-building-disciplines/77-electrical/2-drawing-sets.md)).

The first four are [Chapter 105.2](2-construction-drawings.md). The appendix and the PDFs show the set as it is after that chapter.

## Check your results

| Check | Expected |
| --- | --- |
| `build_project.py gasplant --compare` | All eight checkpoints match, `MBR-EQP` to `MBR-PIP-C01-layouts` |
| `check_piping.py` on C01 | Ends, Ratings, Clashes and Relief all OK |
| `check_supports.py` on C01 | Supports: OK, with notes for the rack and small bore only |
| `check_spacing.py` on `MBR-EQP-C01` | Every rule passes |
| `pytest project/gasplant/checks/tests` | 5 passed: four faults at P01, none at C01 |
| The clash run | 0 in every set |
| GlobalIds, P01 to C01 | Every P01 product kept |

## Common problems

**A rebuilt revision has all new GlobalIds.**
: The step seeds from its own name. Give it `GUID_SEED`, the name of the issue it revises.

**Supports land under valves, or on the road.**
: The placement checks each point against the line's inline items and the keep-out areas; one that's missing an obstacle places a support on it. The clash run against equipment and civil works is what finds it.

**An isometric stops at the first fitting, or fails with `StopIteration`.**
: The line starts at a battery limit or a cap, and the script looked for an inlet. Use the C01 version of `isometrics.py`.

**Labels are missing from the PDF but not from the browser.**
: The SVG relies on `paint-order` for its halos. Draw each halo as its own copy of the text, under it.

## Checkpoint

New in `project/gasplant/`: `lines-C01.csv`; the checkpoints `MBR-EQP-C01.ifc`, `MBR-STR-C01.ifc`, `MBR-PIP-C01.ifc` and `MBR-PIP-C01-layouts.ifc`; the build steps `s05` to `s08`; `checks/check_supports.py`; `layouts/` and `drawings/` for the piping layouts; and `deliverables/C01/` with the 55 isometrics, their PCF files and the C01 plot plan.

## Next

[Chapter 105.2](2-construction-drawings.md) finishes the set: a plant grid, sections, support details, and isometrics split into spools.

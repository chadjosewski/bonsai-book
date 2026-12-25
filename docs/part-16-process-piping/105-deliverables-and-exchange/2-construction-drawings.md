---
shots:
- id: 105-21
  file: ../images/105-21-layout-grid-and-marks.png
  kind: diagram
  status: manual
  note: Part of sheet PL-106 as Bonsai's Create Sheets made it from MBR-PIP-C01-drawings, by scripts/drawings/create_set.py
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [129 · Plot, layouts, sections and typical support details](../../v1-5-part-16/129.md) · [130 · Spools, field joints and loose items](../../v1-5-part-16/130.md).


# 105.2 Finishing the gas plant's drawings: grid, sections, support details and spools

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-17.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

[Chapter 105.1](1-construction-issue.md) issued the gas plant's construction drawings and listed what a piping contractor would still ask for: sections, support details, a grid to set out from, and isometrics split into spools. Its layouts also had labels on top of one another wherever the plant is busy. This chapter does all of that. The piping model gets a plant grid, equipment coordinates, support marks, two sections and a sheet of standard support details, in a new build step. The layouts' labels are placed so they stay clear of each other. And `isometrics.py` learns to cut each line into shop spools, with the field welds between them.

By the end you'll have `MBR-PIP-C01-drawings.ifc`, nine piping sheets, and 55 isometrics with 136 spools. All of them are in [the appendix](../../appendices/drawing-sets-gas-plant.md) and the PDFs.

## Concepts

### What a contractor builds from

A layout shows where the pipes go. Setting them out on site takes more than that:

- **A grid** to measure from. On a plant the pipe rack's frames are the obvious lines: the rack is built first and everything else is set out from it. Equipment is placed by **plant coordinates**, east and north from the plant's datum, which are the model's own coordinates.
- **Sections**, for heights the plan can't show: which tier a line runs on, how high a pipe is under a roof.
- **Support details**. The steel model has a post or a hanger at each support. What the site needs is the standard it follows: one drawing per kind of support, and a mark on the layouts saying which kind each one is.
- **Spools**: the pieces of each line welded in the shop and taken to site on a lorry, with the **field welds** that join them on site. A spool ends at every flanged joint (a valve bolts in between two spools) and wherever it would get too big to transport.

### Labels that don't collide

Chapter 105.1 put each line's number beside its longest run on the layout. Where two lines share the same corridor, both numbers landed in the same place. The fix is the one [Chapter 77.3](../../part-11-building-disciplines/77-electrical/3-tags-symbols-sections.md) used for the services tags. Keep a box for every label already placed. Try each candidate place in turn: the middle of the run first, then further along it, either side of the pipe, then one line further out. Use the first place that's clear. The equipment tags are placed first; the biggest lines choose next.

## The labels, placed clear

The fix is in `s08_layouts.py`, the step that made the layouts, because it was a fault in them. Its `label()` now:

1. Adds the equipment tags, and records each tag's box. The sizes come from how Bonsai prints the text classes: a 1:100 label is about 0.22 m a character and 0.4 m high, and the `large` class 1.4 times that.
2. Collects every line's horizontal runs on the layout as footprints.
3. For each line, biggest first, takes the first place that's clear of every label and every other line's pipe. If there's no such place, it takes the first place that's clear of the labels and lets the label sit over a pipe.

A line is *eligible* on a layout if it has a run there long enough for its number. There are 64 such places. 63 get a number: 53 clear of every other pipe, and 10 on another pipe, where the step's second try, which only keeps clear of the other labels, found room. The one left off is `50-TG-3005-A1-H` on PL-104, where it has no run with room beside it; it's numbered on PL-103, where the same line has room. That's 63 numbers on the layouts, for 46 different lines. The step writes each eligible place and what happened to it, with the reason for an omission, to `layouts/line-labels-MBR-PIP-C01-layouts.csv`, and prints the ten on a pipe and the one omitted: check those ten on the sheets, since a number printed over a pipe is legible but easy to read as belonging to it. PL-101, the overall plan at 1:200, carries no line numbers: at that scale they would cover the pipes.

Nine of the 55 lines have no number on any layout, and each for a reason you can check in the model:

| Lines | Why not numbered |
|---|---|
| `100-CO-6011`, `100-CO-6012` | Their runs in plan are 1.5 m long, shorter than the number. The isometrics carry them. |
| `100-DR-8001`, `50-DR-8011` to `50-DR-8015` | Buried, at −0.6 m and −1.2 m: the step numbers only runs at or above grade. The isometrics carry them. |
| `25-IA-9001` | Its 2.6 m run is split by the boundary between two layouts, leaving neither part long enough |

So a number missing from a layout isn't always a fault. The test is the line list: every line is on an isometric, and the isometrics' title blocks are checked against the list (Chapter 105.1).

## The plant grid and the coordinates

The new step, [`s09_drawings_c01.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/build/s09_drawings_c01.py), starts with an `IfcGrid` on the site: axes 1 to 12 at the rack's frames, every 6 m from 31 m to 97 m east, and A and B at its two column lines. Bonsai draws a grid on every drawing it crosses. It's the same `sync_references` call that drew the Rheinhafen Quarter's grid, so the grid lines and bubbles come onto all seven plans without extra work.

On each 1:100 layout, the step then adds:

- **Each item of equipment's coordinates** under its tag, in the small text class, such as `E 55.000 N 31.500` under K-201A. These are the same coordinates as the equipment list's. A tag that would collide is moved to the next clear place, and one that would cross the view's edge is moved inward, so the coordinate is whole on each layout that shows the item. (C-301 sits on the line between PL-103 and PL-104; in the first issue its coordinate was cut in half by both.)
- **A dimension chain** along the layout's south edge between the frames, and up its west edge from A to B where both are on it. They're Bonsai dimensions: one `DIMENSION` annotation with a point at each axis.

## Support marks

The supports are in the steel model, `MBR-STR-C01`. Each shoe and hanger carries `MBR_Support.Type`, which [Chapter 105.1](1-construction-issue.md) wrote. The step reads them and gives each type a standard mark:

| Mark | Support | In the steel model |
| --- | --- | --- |
| PS-1 | Post from grade | 38 |
| PS-2 | Post on the compressor shelter roof | 8 |
| PS-3 | Post on the rack's top stringer | 3 |
| PS-4 | Rod hanger from the shelter roof | 11 |
| PS-5 | Rod hanger from a rack stringer | 6 |
| PS-6 | Welded shoe on the rack beam | 27 |

The step finds the direction of the pipe each support carries from the line's route. It writes the mark beside the support, across the pipe, in the next clear place. PS-6 isn't marked on the plans: a shoe at every frame the line crosses is the rack's standard, and the details sheet says so. PS-3 and PS-5 are on the rack too, but they aren't the standard shoe (a post on the top stringer and a hanger from a stringer), so they are marked like the rest.

Each of the 66 other supports falls on exactly one layout, so the layouts carry 66 marks, one per support. If the near places beside a support are taken, the step tries further out; if it still finds none, it prints the support's mark and position in the build log instead of leaving it off silently. The first issue of this chapter's build had no such fallback and printed 61 marks: five supports in busy corners had none, one PS-1, two PS-2, one PS-4 and one PS-5. To check, count the marks per type on the layouts and compare them with the table above.

![Part of sheet PL-106, piping layout south: the grid's dashed axes at the rack's frames, the compressors and scrubbers tagged with their coordinates under each tag, PS-1, PS-2 and PS-4 marks beside the supports, the line numbers clear of each other, and the marks of sections 1-1 and 2-2](../images/105-21-layout-grid-and-marks.png)

## Two sections

Two section cameras go on sheet PL-108, at 1:50:

| Section | Cut | Looking | Shows |
| --- | --- | --- | --- |
| 1-1 | Across the rack at 52 m east, between frames 4 and 5 | East, 3.5 m deep, to frame 5 | Both tiers and the lines on them, grid axes A and B |
| 2-2 | Through the compressor shelter at 52 m east | East, 10.5 m deep | Both compressors, the headers under the roof, the hangers and the posts on the roof |

The plant has no storeys, so Bonsai has no levels to draw. The tiers' tops of steel, the shelter roof and grade are written beside each section as text annotations in the section's plane: `TOS UPPER TIER +7.000`, `SHELTER ROOF +6.500`. The plans' section marks come from `sync_references`, as they did for the services.

![Sheet PL-108: section 1-1 across the pipe rack, with the tiers' levels and the lines on both tiers, and section 2-2 through the compressor shelter, with both compressors and the headers under the roof](../../appendices/drawing-sets/PL-108.svg)

## The support details

PL-109 has one 1:20 cut through a real support of each type. Each is chosen clear of other lines, and cuts across the pipe just in front of the support, so you look along the pipe at the post or the hanger. The details have a stylesheet of their own, `eap-a1-details.css`, which draws the steel in black and the pipe in grey, the other way round from the layouts. Each has a note saying what it's made of, from the steel model's types:

- **PS-1** to **PS-3**: post HEA 160, head IPE 160 × 700, shoe 300 × 20.
- **PS-4** and **PS-5**: rod M20 with a pipe clamp.
- **PS-6**: welded shoe, 100 mm, guided, at every rack frame unless noted.

![Sheet PL-109, typical pipe support details: PS-1 to PS-6 at 1:20, each a cut through a support in the model, with its note](../../appendices/drawing-sets/PL-109.svg)

These are typical details drawn from the model, not a support engineer's standards. The steel is sized by rule of thumb in the build, and the details show what's modelled: no base plates, bolts or welds. A real project would draw them from the support supplier's standards, and keep the marks.

## Wider view titles

The first sheets came out with their view titles cut short, such as `PL SECTION 2-2 THRO`. Bonsai's view title is an SVG 50 mm wide, and a longer drawing name runs past its edge and is clipped. The Rheinhafen Quarter's services sections had the same fault. Every set in the book now has its own view title, 140 mm wide, with the same three fields Bonsai fills in: `{{Identification}}`, `{{Name}}` and `{{Scale}}`. `drawing_sets.write_view_title()` writes it to the set's `layouts/assets/view-title.svg`, where Bonsai looks before using its own, and every layout gives the view title that width.

## Spools

`isometrics.py` has a new option, `--spools`, that cuts each line into spools as it draws it:

1. It walks the line from start to end, as before.
2. A valve or a battery limit is a joint made on site: bolted flanges in classes A1, B1 and C1, a threaded connection in G1. The spool ends there, and the valve goes to site loose.
3. Each pipe, elbow or tee joins the current spool if the spool still fits the transport envelope, 12 × 3 × 3 m. If it doesn't fit, there's a site joint, and a new spool starts.
4. A straight pipe longer than 12 m is cut into equal pieces with site joints between them.
5. A short piece of pipe alone between two valves or flanges, under 0.3 m, isn't a spool. It's a pup, listed as loose pipe, supplied with the valve.

How a class's pieces are joined decides what the site joint is. The classes come from `pipe-classes.csv`:

| Class | Pipe and valves | Site joint at a transport split | Mark on the sketch | PCF symbols (SKEY) |
| --- | --- | --- | --- | --- |
| A1, B1, C1 | Carbon steel, butt-welded; flanged valves | A field weld | *FW* | `VVFL` valve, `ELBW` elbow, `TEBW` tee, `FLWN` flange, `CPBW` cap |
| G1 | Galvanised, threaded; threaded ball valves | A threaded field joint (a union), not a weld | *FJ* | `VBSC` valve, `ELSC`, `TESC`, `FLSC`, `CPSC` |

The table is the script's, in `JOINTS`: a class with joints of its own gets a row there, and the reviewer of the class decides what goes in it. A line with two classes stops the script rather than guessing which rules apply.

The sketch numbers each spool, S1, S2 and so on, beside its longest piece on the side away from the dimension, and marks each site joint with a red bar and *FW* or *FJ*. The spool list goes under the bill of materials and into `<line>-spools.csv`, with a row for each spool and one for each loose pup. From the C01 folder, in a Bash shell (Git Bash on Windows):

```bash
cd project/gasplant/deliverables/C01
python ../isometrics.py ../../MBR-PIP-C01.ifc --spools $(cut -d, -f1 ../../lines-C01.csv | tail -n +2)
```

Over the 55 lines, that's 136 spools, 74 field welds on the welded lines and 7 threaded field joints on the instrument air header, 81 site joints in all, and 49 loose pups of 0.10 m. The rows are collected into `MBR-spool-list-C01.csv`. Three lines have the most spools, eight each: the instrument air header and the flare header, which both run the length of the rack, and the fuel gas line `50-FG-6003-A1-N`.

![The isometric of 300-PG-1003-C1-N with its spools: five spools, S1 to S5, and four field welds where the line would leave the transport envelope, with the spool list under the bill of materials](../../appendices/drawing-sets/iso/300-PG-1003-C1-N.svg)

**What the spool list's sizes mean.** `PipeLength_m` is the pipe in the spool, end to end along its centreline: S5 of `80-PW-1008-A1-N` has 14.45 m of pipe but is bent, and its column `CentrelineExtents_m`, the spread of its centreline end points along each axis, is 10.3 × 2.9 × 1.8 m: inside the envelope. Those extents are an approximate test, not the size on the lorry: they leave out the pipe's outside diameter, the fittings' bodies, branch stubs and packing, so a straight spool shows two extents of 0.0. 93 of the 136 rows have at least one. Before booking transport, measure the spool's real box on the model, with an allowance, and check it again after any change.

**Check the pipe adds up.** The PCFs' pipe, summed piece by piece, is 937.92 m; the spool list's spools and loose pups together are 937.91 m, the difference being the rounding of 185 rows to the centimetre. Without the loose pups, the spools alone come to 933.01 m, and 4.9 m of pipe would seem to be missing: 49 pups of 0.10 m, each after a valve.

**The PCFs carry every component, caps included.** Each cap is written as a `CAP` with its one end point and the class's cap symbol; six lines have one. The PCF writer hasn't been tested against a receiving tool here: before relying on the files, import one line into the tool that will read them, and compare its component count with the bill of materials. `25-IA-9002-G1-N`, with its threaded valve and its cap, is a good one to try.

The PCFs don't carry spools: a plant design tool or Isogen makes its own spools from the PCF and its own rules. The spools here are for reading the sketch and for ordering.

## Create the set and bind it

As before, with the step's IFC in place of the layouts' and the other models linked:

```bash
blender -b --python scripts/drawings/create_set.py -- MBR-PIP-C01-drawings.ifc MBR-EQP-C01.ifc MBR-STR-C01.ifc MBR-CIV.ifc
```

Bonsai creates 15 drawings (seven plans, two sections, six details) and nine sheets. The layout set's PDF now has the plot plan and PL-101 to PL-109; the isometrics' PDF has the spooled sketches.

| Set | Drawings | PDF |
| --- | --- | --- |
| Plot plan, piping layouts, sections and support details | 10 | [MBR-PL-construction-C01.pdf](https://github.com/chadjosewski/bonsai-book-development/raw/main/drawings/C01/MBR-PL-construction-C01.pdf) |
| Isometrics with spools | 55 | [MBR-ISO-construction-C01.pdf](https://github.com/chadjosewski/bonsai-book-development/raw/main/drawings/C01/MBR-ISO-construction-C01.pdf) |

## Check your results

| Check | Expected |
| --- | --- |
| `build_project.py gasplant --compare` | Every checkpoint matches, to `MBR-PIP-C01-drawings` |
| The layouts | Grid axes 1 to 12 and A, B; coordinates under every tag; no label on another |
| The marks | 66 marks, one beside each PS-1 to PS-5 support (PS-3 and PS-5 included, though they're on the rack); no PS-6 shoes marked |
| PL-108 and PL-109 | Two sections with levels, six details with notes; full view titles |
| `MBR-spool-list-C01.csv` | 136 spools and 49 loose pups; no spool's centreline extents over 12 × 3 × 3 m; spools and pups add up to the PCFs' 937.9 m of pipe |
| `25-IA-9002-G1-N` | 8 spools, 7 threaded field joints (*FJ*), `VBSC` valve and `CPSC` cap in its PCF |

## Common problems

**The grid doesn't appear on the layouts.**
: The plans' references were synced before the grid was added. Call `sync_references` for each plan after `plant_grid()`.

**A detail cuts along the pipe, not across it.**
: The direction was taken from the shoe's shape. Take it from the line's route, at the support.

**View titles are cut off.**
: Bonsai's view title is 50 mm wide. Give the set a wider one in `layouts/assets/view-title.svg`, and the layouts its width.

**Spools of 0.1 m.**
: A short pipe between a nozzle and a valve. Treat it as a pup, supplied with the valve.

## Checkpoint

New in `project/gasplant/`: `build/s09_drawings_c01.py` and the checkpoint `MBR-PIP-C01-drawings.ifc`; `layouts/` with PL-108, PL-109 and the set's view title; `drawings/assets/eap-a1-details.css`; and in `deliverables/C01/`, the spooled isometrics, each line's `-spools.csv`, and `MBR-spool-list-C01.csv`. Changed: `build/s08_layouts.py` (labels) and `deliverables/isometrics.py` (`--spools`).

All of it is in the example files' repository, in [`project/gasplant`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/gasplant): the line list `lines-C01.csv` and the models at its top, the build steps in `build/`, the layouts in `layouts/`, and the sketches and spool lists in [`deliverables/C01`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/gasplant/deliverables/C01). The drawings and sheets are generated by `create_set.py`; the bound PDFs are in the table above.

## Next

[Part 17](../../part-17-detailing-for-visualisation/index.md) turns from data to appearance: detailing a model so it renders well, without putting render-only detail into the IFC.

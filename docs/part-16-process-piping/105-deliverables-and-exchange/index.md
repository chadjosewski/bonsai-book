---
shots:
- id: 105-01
  file: ../images/105-01-isometric-250-PG-2005.svg
  kind: diagram
  status: manual
  note: project/gasplant/deliverables/isometrics.py, line 250-PG-2005-B1-N
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [127 · Line lists, isometrics and plant exchange](../../v1-5-part-16/127.md).


# 105. Deliverables and exchange: line lists, isometrics, and plant design software

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

A plant model is judged by what comes out of it. The piping contractor buys pipe from the line list and the isometrics, the process engineer checks the equipment list against the datasheets, the owner's team reviews the plot plan, and the operator receives a federated model at handover. And on most plant projects, somebody else's piping software is in the loop: the EPC contractor's, the stress engineer's, the fabricator's. This chapter writes the plant's deliverables from its models, joins the four models into one checked with IDS, and sets out what can be exchanged with plant design software and how. By the end you'll have every document the brief asks for, generated from the models, so none of them can disagree with the model or with each other.

## Concepts

### Documents are views of the model

Every deliverable here is a script that reads the IFC and writes a file. Nothing is typed twice: the line list counts the bends the model has, the isometric draws the route the model has, the plot plan outlines the equipment the model has. When the model changes, the documents are rewritten, and a reviewer comparing two issues compares two outputs of the same process.

That's also why the documents find mistakes. A line list written from the model shows a line that doesn't end where the P&ID says it should; an isometric that follows ports from end to end stops at a joint that isn't connected.

### Isometrics and the PCF

A piping **isometric** is a drawing of one line, or a spool of it, in a 30° projection, not to scale, with every straight length dimensioned and every component listed. Fabricators cut and weld from it, and erectors install from it. Plant design software doesn't draw isometrics from scratch: it writes the line as a **Piping Component File** (PCF), a plain-text list of components with their end points, and an isometric generator, most often Hexagon's Isogen, lays out the drawing. The PCF is the de facto exchange format for piping: plant design tools import and export it, stress analysis tools read it, and it's simple enough to write from IFC with a short script.

### One federated model for handover

The four discipline models are right for design, but an operator wants one model of the plant. Federating them into one file is mostly mechanical, with one catch: each model brings its own copy of the site, the facility and the areas, so the spatial structure has to be merged.

## The line list

[`lists.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/deliverables/lists.py) writes the line list and the equipment list from the piping and equipment models:

```bash
cd project/gasplant/deliverables
python lists.py ../MBR-PIP.ifc ../MBR-EQP.ifc
```

```text
54 lines, 920 m of pipe; 27 items of equipment
```

For each line, it collects the elements with that line number, sums the pipe lengths, counts bends, tees, valves and instrument connections, and lists the line's ends: a nozzle its open port meets, a control or relief valve where its class changes, a tee on a header, a cap or a battery limit. A few rows of `MBR-line-list.csv`:

| Line | Size | Service | Class | Rating | Ends | Length (m) | Bends | Valves |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `400-PG-1001-C1-N` | DN400 | Process gas | C1 | Class 300 | BL-INLET / V-101/in | 30.7 | 0 | 1 |
| `100-CO-1005-C1-N` | DN100 | Condensate | C1 | Class 300 | V-103/condensate / LV-1005 | 3.8 | 3 | 1 |
| `100-CO-1006-A1-N` | DN100 | Condensate | A1 | Class 150 | LV-1005 / T-602/in | 44.6 | 4 | 2 |
| `300-PG-2001-C1-N` | DN300 | Process gas | C1 | Class 300 | TEE-2001 on 300-PG-1010-C1-N / V-201A/in | 3.8 | 3 | 1 |
| `50-DR-8014-A1-N` | DN50 | Drains | A1 | Class 150 | V-201B/drain / open at 50-DR-8014-A1-N pipe | 4.8 | 4 | 1 |

The last row is the planted unconnected joint again, seen from the documents: a line with one end at a nozzle and the other *open*. A reviewer reading the line list would catch it without opening the model. Compare the list with the line table, [`lines.csv`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/lines.csv), and every line in one should be in the other, with the same ends.

The pipe lengths are centre-line lengths of straight pipe only: the bends, valves and fittings are counted, not measured. That's how pipe is bought: in metres, plus a count of each fitting by size and class.

### The equipment list

The equipment list has one row per tag, with its service, IFC class and type, size, design pressure and temperature, number of nozzles and area. The `X-302` package is one row, not six: its parts are aggregated under its `IfcElementAssembly`, and the list reads the assembly.

| Tag | Service | IFC class | Type | Size | Design pressure | Nozzles | Area |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `V-102` | Slug catcher | `IfcTank` | PRESSUREVESSEL | 2.4 × 12 m | 40 bar(g) | 4 | Inlet |
| `K-201A` | Gas compressor A | `IfcCompressor` | RECIPROCATING | 12 × 5 × 4 m | 80 bar(g) | 3 | Compression |
| `FL-701` | Elevated flare | `IfcBurner` | FLARETIP | 0.6 × 30 m | 10 bar(g) | 1 | Relief |

Both lists are CSV, which opens in any spreadsheet and round-trips through IfcCSV if you want to edit properties in bulk ([Chapter 54](../../part-8-data-that-works/54-ifccsv-round-trips.md)). Bonsai's own schedules ([Chapter 64](../../part-9-documentation-at-scale/64-schedules-that-round-trip.md)) can make the same tables inside a drawing set, from the same properties.

### The line list against the model

The line list says where each line goes: `From` and `To`, a nozzle on a piece of equipment, a tee or a battery limit. The model says where it actually goes. They're written by different scripts, from the same table, so it's worth asking whether they still agree, and the question has a twist: the piping and the equipment are separate models, `MBR-PIP` and `MBR-EQP`. A pipe can't be connected to a nozzle in another file by a relationship. Its end just lands on it.

[`deliverables/check_lines_land.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/deliverables/check_lines_land.py) asks it of the federated model. It collects every equipment port, named as the list names them, `V-102/in`, `K-201A/discharge`, and every open end of every line's pipes, fittings and valves, and matches them within 5 mm. Pig traps are `IfcPipeFitting`s, typed `PIGTRAP`, so their connections are relationships, and count too:

```text
$ python check_lines_land.py MBR-federated.ifc ../lines.csv
54 lines in the list; 54 land on the nozzles the list gives
  100-DR-8001-A1-N ends at 50-DR-8014-A1-N pipe, touching it, but not connected
  50-DR-8014-A1-N ends at 100-DR-8001-A1-N tee, touching it, but not connected
```

Every line lands where the list says. The last two lines are the one end that lands on no nozzle and on another pipe: scrubber B's drain and the drain header's tee, in the same place, not joined. It's [Chapter 104](../104-piping.md#the-four-findings)'s planted unconnected joint, found again by a check that wasn't written for it. That's the case for running more than one check: the port check of Chapter 104 asks whether ports are connected, this one whether they're where the deliverables say, and each covers what the other might miss.

## Isometrics and PCF files

[`isometrics.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/deliverables/isometrics.py) writes an isometric sketch and a PCF file for each line it's given. The brief asks for three:

```bash
python isometrics.py ../MBR-PIP.ifc 300-PG-1003-C1-N 250-PG-2005-B1-N 50-TG-3003-B1-H
```

```text
300-PG-1003-C1-N: 17 components
250-PG-2005-B1-N: 20 components
50-TG-3003-B1-H: 14 components
```

It finds the line's first element, the one whose inlet port isn't connected to another element of the line, and follows the connected ports outlet to inlet to the end. That's why a line has to be connected port to port to be drawn: the script doesn't guess the order from positions.

![The isometric sketch of 250-PG-2005-B1-N, compressor A's discharge: from the compressor (START), through the check valve and the planted Class 300 gate valve, up onto the rack's lower tier, along it, and down into the aftercooler (END). Straight lengths in millimetres, centre to centre](../images/105-01-isometric-250-PG-2005.svg){ width="900" }

The sketch is an SVG: the line in the isometric projection, plant north up and to the left, each straight run dimensioned between the intersection points of its bends, valves drawn as bow ties, the bill of materials and the pipe class beside it. It's a checking sketch, not a fabrication isometric: it has no weld numbers, no spool breaks, no cut lengths and no bolt sets. Those come from an isometric generator, reading the PCF.

The bill of materials tells the same story as the check in Chapter 104: `GATE-CL300-DN250` on a `B1`, Class 600 line. A piping checker reading isometrics finds class errors exactly like this, by comparing the material list with the line's class, and it's worth a script doing it first.

### The PCF

The PCF for the same line, its first components:

```text
ISOGEN-FILES ISOGEN.FLS
UNITS-BORE MM
UNITS-CO-ORDS MM
UNITS-WEIGHT KGS
UNITS-BOLT-DIA MM
UNITS-BOLT-LENGTH MM
PIPELINE-REFERENCE 250-PG-2005-B1-N
    PIPING-SPEC B1
PIPE
    END-POINT 53000.0 34000.0 3000.0 250
    END-POINT 53000.0 34100.0 3000.0 250
VALVE
    END-POINT 53000.0 34100.0 3000.0 250
    END-POINT 53000.0 34710.0 3000.0 250
    SKEY VVFL
    ITEM-DESCRIPTION CHECK-CL600-DN250
```

A header says the units and the line; then one block per component: its kind (`PIPE`, `ELBOW`, `TEE`, `VALVE`, `FLANGE`, `CAP`), its end points (one for a cap) in millimetres with the bore, a centre point for elbows and tees, and an `SKEY`, the symbol key an isometric generator uses to draw it (`ELBW` a butt-welded elbow, `VVFL` a flanged valve, `TEBW` a butt-welded tee; the threaded class G1 gets the screwed symbols, `ELSC`, `VBSC` and so on, as [Chapter 105.2](2-construction-drawings.md#spools) lists). `PIPING-SPEC` is the class of the line's pipe segments. Coordinates are plant coordinates in millimetres: the receiving tool places the line where the model has it.

The PCFs here are minimal: each component's kind and geometry, without weights, materials or item codes. A receiving tool maps `PIPING-SPEC B1` to one of its own specifications and fills in the rest from it. They haven't been tested in an isometric generator or in another tool's PCF import for this book, so treat them as a starting point: the format is documented by its vendors, and each importer has its own expectations, so try one line first and read the importer's log.

## The plot plan

The plot plan is [Chapter 103](../103-equipment-steel-racks.md#the-plot-plan-and-the-spacing-check)'s, written by [`plot_plan.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/deliverables/plot_plan.py) from the equipment, steel and civil models at 1:400 on A3, with the flare's distance from the control room on it. As a deliverable, it carries a drawing number, `MBR-PIP-DR-0001`, and a title block that says what it was drawn from.

## The federated model

[`federate.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/deliverables/federate.py) joins the four models:

```bash
python federate.py MBR-federated.ifc ../MBR-EQP.ifc ../MBR-PIP.ifc ../MBR-STR.ifc ../MBR-CIV.ifc
```

```text
MBR-federated.ifc: 830 elements, 13 spatial elements: 9 IfcFacilityPartCommon, 1 IfcBuilding, 1 IfcBuildingStorey, 1 IfcFacility, 1 IfcSite
```

It runs IfcPatch's **MergeProjects** recipe ([Chapter 89](../../part-13-programming-bonsai/89-ifcpatch-recipes.md)), which puts all four under one project. That leaves four sites, four facilities and 36 areas, one set from each model, because each model created its own. So the script then merges the spatial tree from the top: under each parent, spatial elements of the same class and name become one, and whatever the duplicates contained or aggregated moves to the one that's kept, along with their children's placements. The elements themselves are untouched: same GlobalIds, geometry and properties. The 13 are the site, the plant (`IfcFacility`), its nine areas, and the control room building (an `IfcBuilding`, a kind of facility) with its one storey. The script counts exact classes: `by_type("IfcFacility")` would count the building as well, because it's a subtype.

!!! note "Joining the spatial structure is a step of its own"
    MergeProjects puts the models under one project; it doesn't decide which site, facility or storey in one model is the same as one in another, and it doesn't join them. So agree, in the BEP ([Chapter 98](../../part-15-running-bim-in-a-practice/98-bim-execution-plan.md)), how equivalent spatial elements are recognised: shared GlobalIds, or as here class and name under the same parent. Then join them in a step you can name and rerun, as `federate.py` does, and check the result: the count by exact class, no duplicate GlobalIds, every element still contained, and one element's position in world coordinates before and after. Matching under the same parent matters: two buildings may both have a "Ground floor", and a join by name alone would make them one. For a review that needs no single file, link the models instead ([Chapter 40](../../part-6-model-to-site/40-linking-and-coordinating/index.md)).

### Checked with IDS

The handover requirements are an IDS, [`ids/MBR-handover.ids`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/ids/MBR-handover.ids), written with IfcTester as in [Chapter 55](../../part-8-data-that-works/55-ids-for-an-eir.md). Six specifications:

| Specification | Applies to | Requires | Federated model |
| --- | --- | --- | --- |
| Every pipe has its line | `IfcPipeSegment` | `MBR_Line`: `LineNumber`, `PipeClass`, `NominalDiameter` | 298 pass |
| Every piping fitting has its line | `IfcPipeFitting` with an `MBR_PipeClass` | `MBR_Line.LineNumber` | 206 pass |
| Every valve has a rating | `IfcValve` | `MBR_Valve.Rating` | 60 pass |
| Every pipe is in a system | `IfcPipeSegment` | Part of an `IfcDistributionSystem` | 298 pass |
| Every vessel is tagged | `IfcTank` | `Tag` | 14 pass |
| Every pipe has a material | `IfcPipeSegment` | A material | 298 pass |

The second specification's applicability is narrower than its name, on purpose: the pig traps are `IfcPipeFitting`s too, but they're equipment, with no line number, so the requirement applies only to fittings that have a pipe class.

The IDS checks what the handover needs to be there, not whether it's right: a valve with the wrong rating passes, because it has one. Correctness is Chapter 104's check. Run both: the IDS in Bonsai's *Quality and Coordination › Quality Control › IFC Tester* or with IfcTester, as in [Chapter 28](../../part-4-data/28-ids-validation.md), and the piping check from the command line.

## Exchange with plant design software

Plant design software is where most piping is modelled, and Bonsai's job on a plant project is usually to receive, review and pass on. What the main tools can exchange, from their vendors' documentation:

| Tool | Reads | Writes |
| --- | --- | --- |
| AutoCAD Plant 3D | PCF, into the 3D model (**PCF to Pipe**), mapping the PCF's spec to a project spec, or to a placeholder; PCF to isometric | PCF per line number |
| AVEVA E3D Design | IFC 2x3 and IFC4, for referencing and coordination; PCF pipe spools, from E3D 4.0 | IFC, optionally one entity per nozzle and piping component |
| Hexagon Smart 3D | IFC through Smart Interop Publisher, for reference | IFC for civil and structural objects; PCF, including for stress analysis |
| Pipe stress tools (Bentley AutoPIPE, CAESAR II) | PCF | |

Two things follow for this plant.

**Piping goes by PCF.** None of these tools' documentation describes importing IFC piping as native, editable pipes with specifications. They import IFC as a reference model: shapes to route around, with properties to look at. Native piping travels as PCF, one file per line, and the receiving tool rebuilds it in its own specifications. So the PCFs from `isometrics.py` are the piping exchange; write them for every line, not just three, when someone needs to take the piping over.

**IFC4X3 may need an IFC4 copy.** The tools that import IFC for reference read IFC 2x3 or IFC4. The plant is IFC4X3, and IfcPatch's **Migrate** recipe can't move it to IFC4 directly: IFC4 has no `IfcFacility`, `IfcFacilityPart` or `IfcPavement`, and Migrate stops at the first entity with no equivalent. [`ifc4_copy.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/deliverables/ifc4_copy.py) maps those first, then migrates:

| IFC4X3 | IFC4 copy |
| --- | --- |
| `IfcFacility` | `IfcBuilding`, `ObjectType` `PLANT` |
| `IfcFacilityPartCommon` | `IfcBuildingStorey` at ±0.00, `ObjectType` `AREA` |
| `IfcPavement` | `IfcSlab`, `PAVING` |

```bash
python ifc4_copy.py MBR-federated.ifc MBR-federated-IFC4.ifc
```

```text
MBR-federated-IFC4.ifc: IFC4, 830 elements, 10 areas as storeys, 533 port connections
```

The ten storeys are the nine areas, each made a storey, and the control room building's own storey. The copy validates against IFC4 with no errors, keeps every element's GlobalId, and keeps the port connections, so a reviewer in another tool can still follow a line. It loses meaning, an area isn't a storey, so the project's description says it's an exchange copy, and the IFC4X3 model stays the one that's issued. It hasn't been imported into E3D or Smart 3D for this book: make the copy, try it, and expect to adjust the mapping to what the receiving tool does with storeys.

### Coming the other way

When the piping arrives from a plant design tool as IFC, open it in Bonsai and check what came: whether each component is its own element or the whole branch is one, whether the ports are there, which property sets carry the line number and the specification. Then write the receiving side's version of Chapter 104's check, reading those property sets. An IfcPatch recipe can rename them to your own (Chapter 89), so one set of checks works on every supplier's model, as Part 10 did for the Rheinhafen Quarter's consultants ([Chapter 67](../../part-10-coordination-in-practice/67-patching-consultants-models/index.md)).

## Common problems

**The isometric stops halfway along a line.**
: A joint in the line isn't connected: the script follows ports. The line list shows it too, as an *open at* end. Connect the ports and rerun.

**The line list shows a line ending at another line's pipe, not a tee.**
: A branch was connected straight to a pipe. Lines join at tees; put one in, or the header's lengths and fittings are wrong.

**The federated model has four sites.**
: It was merged with MergeProjects alone. Run `federate.py`, which merges the spatial structure too.

**Migrate fails with "no direct equivalent exists".**
: The model has IFC4X3-only classes. Use `ifc4_copy.py`, or extend its mapping for any other class it reports.

**Another tool imports the PCF with placeholder components.**
: Its specification mapping didn't find the PCF's `PIPING-SPEC`. Map `A1`, `B1`, `C1` and `G1` to the tool's own specifications before importing.

## Checkpoint

New in `project/gasplant/deliverables/`: `lists.py` with `MBR-line-list.csv` and `MBR-equipment-list.csv`; `isometrics.py` with three isometric sketches and their PCF files; `plot_plan.py` with `MBR-plot-plan.svg`; `block_flow.py` with `MBR-block-flow.svg`; `federate.py` with `MBR-federated.ifc`; `ifc4_copy.py`; and `views.py` with `views.json` for the renders. New in `project/gasplant/ids/`: `MBR-handover.ids`.

## Next

[Chapter 105.1](1-construction-issue.md) takes the plant to its construction issue: the four faults fixed, supports and instruments added, and the drawings a contractor builds from. [Chapter 105.2](2-construction-drawings.md) finishes those drawings.

# Model history

Use the **Made from** column to find the preceding model and **Taught in** to find the exercise. Follow the [project sequence](../v1-5-part-07/index.md#project-sequence) when rebuilding the full Quarter. Checkpoints keep their original identifiers across editions.

Find the matching issue in the [examples repository](https://github.com/chadjosewski/bonsai-book-development). Verify the revision against the chapter before opening a copy. Keep the supplied checkpoint intact for the next exercise.

## Architecture: `harbour/`

| Checkpoint | Made from | Taught in | Notes |
| --- | --- | --- | --- |
| `ARC-01-setup` | Nothing | [55](../v1-5-part-07/055.md) | Set up both buildings. Check the grid against SIT-01 before modelling. |
| `ARC-02-basement` | ARC-01 | [56](../v1-5-part-07/056.md) | Build the basement and ramps. Keep a copy for the structural bay. |
| `ARC-03-frame` | ARC-02 | [57](../v1-5-part-07/057.md) | Practise one bay. Open the complete supplied frame for Chapter 58. |
| `ARC-04-cores` | ARC-03 | [58](../v1-5-part-07/058.md) | Add both cores. Keep a separate copy for the façade trial. |
| `ARC-05-envelope` | ARC-04 | [59](../v1-5-part-07/059.md) | Compare the trial corner with the complete supplied envelope. |
| `ARC-06-openings` | ARC-05 | [59](../v1-5-part-07/059.md) | Inspect the supplied openings. Use the full file for Chapter 60. |
| `ARC-07-interiors` | ARC-06 | [60](../v1-5-part-07/060.md) | Finish Building A, including partitions, spaces and balconies. |
| `ARC-08-warehouse-existing` | ARC-07 | [61](../v1-5-part-07/061.md) | Link SIT-01 and model the warehouse. Test clipping on a copy. |
| `ARC-09-warehouse-phases` | ARC-08 | [62](../v1-5-part-07/062.md) | Reopen the unaltered ARC-08 before phasing and adding the bridge. |
| `ARC-10-numbered` | ARC-09 | [63](../v1-5-part-08/063.md) | Number the doors and windows. |
| `ARC-11-library` | ARC-10 | [64](../v1-5-part-08/064.md) | Add the cycle stands. Practise on a copy of `KMU-Library.ifc` in Chapter 65. |
| `ARC-12-psets` | ARC-11 | [66](../v1-5-part-08/066.md) | Set the type and space properties. |
| `ARC-13-classified` | ARC-12 | [67](../v1-5-part-08/067.md) | Classify types and spaces. |
| `ARC-14-tenancies` | ARC-13 | [68](../v1-5-part-08/068.md) | Import the tenancy schedule. |
| `ARC-15-requirements` | ARC-14 | [69](../v1-5-part-08/069.md) | Repair the missing fire ratings and rerun the requirements check. |
| `ARC-16-areas` | ARC-15 | [70](../v1-5-part-08/070.md) | Measure the spaces and reconcile the accommodation brief. |
| `ARC-17-issue` | ARC-16 | [71](../v1-5-part-08/071.md) | Check and record the design issue before starting drawings. |
| `ARC-18-views` to `ARC-24-schedules` | ARC-17, in turn | [72](../v1-5-part-09/072.md)–[78](../v1-5-part-09/078.md) | The design set's drawings |
| `ARC-25-linked` | ARC-24 | [79](../v1-5-part-09/079.md) | The design and tender model: Part 10's federation uses it |
| `ARC-26-costs` | ARC-25 | [89](../v1-5-part-11/089.md) | The tender branch: cost plan and programme |
| `ARC-27-programme` | ARC-26 | [90](../v1-5-part-11/090.md) | |
| `ARC-28-sustainability` | ARC-27 | [91](../v1-5-part-11/091.md)–[92](../v1-5-part-11/092.md) | Chapters 133 and 140 use this checkpoint as a large example. |
| `ARC-29-fitout` | ARC-28 | [95](../v1-5-part-11/095.md) | Levels 4 and 5's apartments split into rooms, each apartment an `IfcZone` |
| `ARC-30-furniture` | ARC-29 | [95](../v1-5-part-11/095.md) | The apartments' furniture and kitchens |
| `ARC-31-basement-and-hall` | ARC-30 | [95](../v1-5-part-11/095.md) | The rooms, parking and hall spaces provide the basis for the services models. |
| `ARC-32-riser-shaft` | ARC-31 | [103](../v1-5-part-12/103.md) | The shaft for the office risers; the refuse store and meeting rooms lose area to it |
| `ARC-33-construction-issue` | ARC-32 | [112](../v1-5-part-14/112.md) | The construction issue, C01; schedules written again from this model, every sheet's views at the largest standard scale that fits, centred |

The tender exercises start from ARC-25. ARC-28 still has whole apartments. Their rooms appear in ARC-29 and the new riser shaft in ARC-32. Keep the tender files for comparisons when you reach the construction issue.

## Services, structure and site

| Checkpoint | Made from | Taught in | Uses |
| --- | --- | --- | --- |
| `STR-01-structure` | Nothing (as received) | [80](../v1-5-part-10/080.md) | Includes the bridge's steel |
| `STR-02-analysis` | STR-01 | [93](../v1-5-part-11/093.md)–[94](../v1-5-part-11/094.md) | |
| `STR-03-drawings` | STR-02 | [112](../v1-5-part-14/112.md) | ARC-33 |
| `MEC-01-mechanical` | Nothing (as received) | [80](../v1-5-part-10/080.md) | |
| `MEC-02-systems` | MEC-01 | [96](../v1-5-part-12/096.md)–[99](../v1-5-part-12/099.md) | |
| `MEC-03-handover` | MEC-02 | [100](../v1-5-part-12/100.md) | Keep the asset data with the supplied model when you move to the construction rooms in Chapter 101. |
| `MEC-04-complete` | MEC-03 | [101](../v1-5-part-12/101.md) | ARC-31's rooms |
| `MEC-05-coordinated` | MEC-04 | [103](../v1-5-part-12/103.md) | PLU-05 |
| `MEC-06-riser-shaft` | MEC-05 | [103](../v1-5-part-12/103.md) | ARC-32 |
| `MEC-07-drawings` | MEC-06 | [112](../v1-5-part-14/112.md) | ARC-33, linked |
| `MEC-08-annotation` | MEC-07 | [113](../v1-5-part-14/113.md) | ARC-33, linked |
| `PLU-01-plumbing` | Nothing (as received) | [80](../v1-5-part-10/080.md) | |
| `PLU-02-plumbing` | PLU-01 (the consultant's reissue) | [80](../v1-5-part-10/080.md) | |
| `PLU-03-systems` | PLU-02 | [105](../v1-5-part-13/105.md)–[107](../v1-5-part-13/107.md) | |
| `PLU-04-complete` to `PLU-06-car-park-sprinklers` | PLU-03, in turn | [107](../v1-5-part-13/107.md) | ARC-31, then ARC-32 |
| `PLU-07-drawings`, `PLU-08-annotation` | PLU-06, PLU-07 | [112](../v1-5-part-14/112.md)–[113](../v1-5-part-14/113.md) | ARC-33, linked |
| `ELE-01-electrical` | Nothing (as received) | [80](../v1-5-part-10/080.md) | |
| `ELE-01-patched` | ELE-01 | [81](../v1-5-part-10/081.md) | |
| `ELE-02-circuits` | ELE-01-patched | [108](../v1-5-part-13/108.md)–[109](../v1-5-part-13/109.md) | |
| `ELE-03-construction` to `ELE-05-riser-shaft` | ELE-02, in turn | [110](../v1-5-part-13/110.md) | ARC-31; ELE-05 also ARC-32, MEC-06, PLU-06 and STR-02 |
| `ELE-06-drawings`, `ELE-07-annotation` | ELE-05, ELE-06 | [112](../v1-5-part-14/112.md)–[113](../v1-5-part-14/113.md) | ARC-33, linked |
| `SIT-01-survey` | Nothing (as received) | [55](../v1-5-part-07/055.md) | |
| `SIT-02-scan` | SIT-01 | [117](../v1-5-part-15/117.md) | Read ARC-08 with the scan. The yard exercise in Chapter 106 can use the supplied SIT-02. |
| `SIT-03-external-works` | SIT-02 | [106](../v1-5-part-13/106.md) | ARC-31, linked |
| `SIT-04-drawings` | SIT-03 | [112](../v1-5-part-14/112.md) | |

The "Uses" column is what a step reads or links. When a chapter coordinates two models, it names both files and their revisions; the coordinated pair is the one to open, not the latest of each.

## Renders and the twin

Chapters [146](../v1-5-part-18/146.md)–[151](../v1-5-part-18/151.md) use ARC-33 with MEC-06, PLU-06, ELE-05 and SIT-03 for the construction render. Use the same models for [USD](../v1-5-part-19/154.md). The cameras, sheets, tags and symbols from Chapters 112 and 113 belong to the drawing set. For the plant, render `MBR-PIP-C01`. Its drawings issue adds annotations and sheets.

## The KMU building

The KMU filenames keep their original numbers. For example, [Chapter 16](../v1-5-part-03/016.md) works with `14-walls.ifc`. The repair and merge exercises use the following sequence.

1. Chapter 82 validates and repairs a working copy of `validation/42-validation-exercise.ifc` and saves the architectural model alone as `58-validated.ifc`. It has no ductwork.
2. It then merges `58-validated.ifc` with `disciplines/kmu-mep.ifc` into `patches/kmu-merged.ifc`, a file of its own, which isn't in the repository.

Four different files are involved, and they're easy to confuse:

| File | What it is |
| --- | --- |
| `validation/42-validation-exercise.ifc` | The planted fixture: the model from Chapter 50 with two faults added on purpose. Leave it untouched |
| `project/kmu/42-validation-exercise.ifc` | Your working copy, which you repair |
| `58-validated.ifc` | The published answer. You can start the merge from it instead of your own repair: both give the same result |
| `patches/kmu-merged.ifc` | The merged output, made by you; not in the repository |

The scripting exercises in Part 17 return to KMU. Check the filename given in each exercise.

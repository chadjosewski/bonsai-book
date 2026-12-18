# Model history

The Rheinhafen Quarter's models are built in a fixed order, by the build steps in each project's `build/` folder, but the chapters teach them in a different order. Part 11 takes the design forward to construction. Part 12 then returns to ARC-25 through ARC-28 for the tender exercises: keep the later files, as you'll need them again for the finished views and drawings. This page lists every checkpoint once, in build order, with the file it's made from, what else it uses, and the chapter that teaches it. Use it when a chapter opens a file you didn't make, or when a screen shows an older building than the one you last saw.

Every file is in the example files' [`project`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project) folder. Open the supplied file at a chapter's start rather than carrying on with your own: a file you've changed by hand may differ in ways a later step doesn't expect, and saving over a newer checkpoint loses its work.

## Architecture: `harbour/`

| Checkpoint | Made from | Taught in | Notes |
| --- | --- | --- | --- |
| `ARC-01-setup` | Nothing | 44 | Buildings, storeys, grid and types; no geometry yet |
| `ARC-02-basement` | ARC-01 | 48 | |
| `ARC-03-frame` | ARC-02 | Build step only | Supplied: Chapter 49 starts from it |
| `ARC-04-cores` | ARC-03 | 49 | |
| `ARC-05-envelope` | ARC-04 | Build step only | |
| `ARC-06-openings` | ARC-05 | Build step only | Supplied: Chapter 47 starts from it |
| `ARC-07-interiors` | ARC-06 | 47 | |
| `ARC-08-warehouse-existing` | ARC-07 | 45 | Checked against `SIT-01-survey` in the chapter |
| `ARC-09-warehouse-phases` | ARC-08 | 46 | The warehouse's phases and the bridge between the buildings; Part 8 starts here |
| `ARC-10-numbered` to `ARC-17-issue` | ARC-09, in turn | 50 to 57 | The design issue |
| `ARC-18-views` to `ARC-24-schedules` | ARC-17, in turn | 58 to 64 | The design set's drawings |
| `ARC-25-linked` | ARC-24 | 65 | The design and tender model: Part 10's federation uses it |
| `ARC-26-costs` | ARC-25 | 78 | The tender branch: cost plan and programme |
| `ARC-27-programme` | ARC-26 | 79 | |
| `ARC-28-sustainability` | ARC-27 | 81 | Chapters 90 and 95 use it as a large example |
| `ARC-29-fitout` | ARC-28 | Build step only | Levels 4 and 5's apartments split into rooms, each apartment an `IfcZone` |
| `ARC-30-furniture` | ARC-29 | Build step only | The apartments' furniture and kitchens |
| `ARC-31-basement-and-hall` | ARC-30 | Build step only | The basement's rooms and parking, Building B's spaces: the architecture the services lay out from in 75.1 to 77.1 |
| `ARC-32-riser-shaft` | ARC-31 | 75.1 | The shaft for the office risers; the refuse store and meeting rooms lose area to it |
| `ARC-33-construction-issue` | ARC-32 | 77.2 | The construction issue, C01; schedules written again from this model, every sheet's views at the largest standard scale that fits, centred |

So the chain is one line, but the chapters visit it twice. Part 12 (Chapters 78 to 81) works on the tender branch, ARC-25 to ARC-28, after Part 11 has taught the construction issue, ARC-31 to ARC-33. That's why the building on screen in Chapter 78 has no riser shaft and no apartment rooms: it's the earlier stage, reopened.

## Services, structure and site

| Checkpoint | Made from | Taught in | Uses |
| --- | --- | --- | --- |
| `STR-01-structure` | Nothing (as received) | 66 | Includes the bridge's steel |
| `STR-02-analysis` | STR-01 | 74 | |
| `STR-03-drawings` | STR-02 | 77.2 | ARC-33 |
| `MEC-01-mechanical` | Nothing (as received) | 66 | |
| `MEC-02-systems` | MEC-01 | 75 | |
| `MEC-03-handover` | MEC-02 | 80 | Asset data added for handover. Chapter 75.1 opens the supplied file: it's built before the construction stage, though Chapter 80 teaches it later |
| `MEC-04-complete` | MEC-03 | 75.1 | ARC-31's rooms |
| `MEC-05-coordinated` | MEC-04 | 75.1 | PLU-05 |
| `MEC-06-riser-shaft` | MEC-05 | 75.1 | ARC-32 |
| `MEC-07-drawings` | MEC-06 | 77.2 | ARC-33, linked |
| `MEC-08-annotation` | MEC-07 | 77.3 | ARC-33, linked |
| `PLU-01-plumbing` | Nothing (as received) | 66 | |
| `PLU-02-plumbing` | PLU-01 (the consultant's reissue) | 66 | |
| `PLU-03-systems` | PLU-02 | 76 | |
| `PLU-04-complete` to `PLU-06-car-park-sprinklers` | PLU-03, in turn | 76.2 | ARC-31, then ARC-32 |
| `PLU-07-drawings`, `PLU-08-annotation` | PLU-06, PLU-07 | 77.2, 77.3 | ARC-33, linked |
| `ELE-01-electrical` | Nothing (as received) | 66 | |
| `ELE-01-patched` | ELE-01 | 67 | |
| `ELE-02-circuits` | ELE-01-patched | 77 | |
| `ELE-03-construction` to `ELE-05-riser-shaft` | ELE-02, in turn | 77.1 | ARC-31; ELE-05 also ARC-32, MEC-06, PLU-06 and STR-02 |
| `ELE-06-drawings`, `ELE-07-annotation` | ELE-05, ELE-06 | 77.2, 77.3 | ARC-33, linked |
| `SIT-01-survey` | Nothing (as received) | 45 | |
| `SIT-02-scan` | SIT-01 | 96 | ARC-08. The scan is one annotation; 76.1 doesn't need it |
| `SIT-03-external-works` | SIT-02 | 76.1 | ARC-31, linked |
| `SIT-04-drawings` | SIT-03 | 77.2 | |

The "Uses" column is what a step reads or links. When a chapter coordinates two models, it names both files and their revisions; the coordinated pair is the one to open, not the latest of each.

## Renders and the twin

Chapter 109 renders the construction issue: ARC-33 with MEC-06, PLU-06, ELE-05 and SIT-03, the models as coordinated, without the drawing-only changes of 77.2 and 77.3 (cameras, sheets, tags, symbols), which change no element. Part 18's USD is exported from the same set. The gas plant's render and twin use `MBR-PIP-C01`; `MBR-PIP-C01-drawings` adds only drawings and annotations to it.

## The KMU building

The Foundations tier's checkpoints are numbered by chapter, `14-walls.ifc` and so on, and are the same files the chapter packages contain. Two later files go back to the KMU building, in this order:

1. Chapter 67.1 validates and repairs a working copy of `validation/42-validation-exercise.ifc` and saves the architectural model alone as `58-validated.ifc`. It has no ductwork.
2. It then merges `58-validated.ifc` with `disciplines/kmu-mep.ifc` into `patches/kmu-merged.ifc`, a file of its own, which isn't in the repository.

Four different files are involved, and they're easy to confuse:

| File | What it is |
| --- | --- |
| `validation/42-validation-exercise.ifc` | The planted fixture: Chapter 42's model with two faults added on purpose. Leave it untouched |
| `project/kmu/42-validation-exercise.ifc` | Your working copy, which you repair |
| `58-validated.ifc` | The published answer. You can start the merge from it instead of your own repair: both give the same result |
| `patches/kmu-merged.ifc` | The merged output, made by you; not in the repository |

Part 13's scripting chapters go back to the KMU model too. The numbers in the file names are file names, not the chapters that make them: each chapter says which file it opens.

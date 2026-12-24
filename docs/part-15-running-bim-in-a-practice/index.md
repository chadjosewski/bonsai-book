---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 15 · Running BIM in a practice

Run BIM across an office and across a project team: the execution plan everyone works to, the common data environment their files pass through, training the people, and using AI image models in design without letting them change it.

The chapters work on the Rheinhafen Quarter, except Chapter 100, whose exercises use the KMU building so that a trainee starts from the Foundations tier's checkpoints.

## Chapters

- [98. A BIM execution plan built on open standards](98-bim-execution-plan.md)
- [99. Common data environments and openCDE](99-cde-and-opencde.md)
- [100. Training a team on Bonsai](100-training-a-team.md)
- [101. From concept images to matched renders: an AI-assisted design loop](101-concept-images-to-renders.md)

## Checkpoints

| After chapter | Checkpoint |
| --- | --- |
| 98 | No model changes. New: `project/harbour/bep/` (the BEP, its deliverables register and its check), `ids/RHQ-EIR-tender.ids` and the proposed `ids/RHQ-EIR-services.ids` |
| 99 | No model changes. New: `project/harbour/cde/cde.py` and `transmittal.py` |
| 100 | No model changes. New: `project/harbour/standard/training/` |
| 101 | Build step 9 corrected (the warehouse's internal insulation cut at its windows and the bridge's doorway); `ARC-09` to `ARC-28` rebuilt. New: `project/visual/render/` |

## What you need

- Parts 7 to 12: the Rheinhafen Quarter's models, standards and IDS.
- Part 13's way of working: Python with IfcOpenShell and IfcTester outside Blender.
- For Chapter 101, access to an image model, if you want to run the loop yourself, and a background Blender with Bonsai for the render.

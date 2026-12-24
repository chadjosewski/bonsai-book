---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 9 · Documentation at scale

Produce a full drawing set from a large model and keep it consistent: views set up once and copied, interior elevations, details and a site plan, annotation across many drawings, the office's styles per scale and per phase, its own title block and drawing register, a whole set created and issued in one go, schedules that carry data both ways, and linked models drawn in.

Every chapter continues the Rheinhafen Quarter's architecture model from Part 8. The drawings build on the Foundations tier's Part 5, which explains each panel; this part is about doing it for twenty-four drawings at once.

## Chapters

- [58. View templates, underlays and shading](58-view-setup.md)
- [59. Interior elevations, details and site plans](59-interior-elevations-details-site.md)
- [60. Annotation presets, revision clouds and spot levels](60-annotation-at-scale.md)
- [61. Office drawing styles per scale; demolition and new](61-drawing-styles-per-scale.md)
- [62. Building a title block; revision registers](62-title-blocks-and-revisions.md)
- [63. Sheet sets and batch issue: PDF and DWG](63-sheet-sets-and-batch-issue.md)
- [64. Schedules that round-trip](64-schedules-that-round-trip.md)
- [65. Drawing linked models](65-drawing-linked-models.md)

## Checkpoints

| After chapter | Checkpoint | Also in the repository |
| --- | --- | --- |
| 58 | `ARC-18-views.ifc` | |
| 59 | `ARC-19-more-views.ifc` | |
| 60 | `ARC-20-annotation.ifc` | |
| 61 | `ARC-21-styles.ifc` | `drawings/assets/kmu.css` |
| 62 | `ARC-22-titleblock.ifc` | `layouts/titleblocks/KMU-A1.svg`, `schedules/RHQ-drawing-register.ods` |
| 63 | `ARC-23-sheet-set.ifc` | `layouts/` |
| 64 | `ARC-24-schedules.ifc` | `schedules/`, `exchange/RHQ-hardware-from-ironmonger.ods` |
| 65 | `ARC-25-linked.ifc` | `../harbour-site/SIT-01-survey.ifc` |

All are in the repository's [`project/harbour`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project/harbour) folder. The drawings and sheets themselves (`drawings/`, `sheets/`) aren't: Bonsai creates them from the checkpoint in a few minutes.

## What you need

- Part 8 finished, or its last checkpoint, `ARC-17-issue.ifc`.
- The Foundations tier's Part 5, or the same knowledge: this part doesn't explain each panel again.
- A graphics card with a few gigabytes of memory, for the elevations' underlays.
- Optionally, Inkscape, for PDFs from Bonsai, and for editing title blocks.

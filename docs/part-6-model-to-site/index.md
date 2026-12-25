---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 6 · From model to site

Use the model beyond the drawings: quantities, cost, time, structure, services and handover, then coordination with the rest of the team, exchange with other software, and renders. Several of these areas are where Bonsai is youngest: some panels are rough at this version, and the chapters say plainly where you'll need a workaround or a few lines of Python.

This is the last part of the Foundations tier. Each chapter starts from the previous chapter's checkpoint and ends with its own, so you can join at any point.

## Chapters

- [34. Quantity take-off](34-quantity-takeoff.md)
- [35. Cost schedules](35-cost-schedules.md)
- [36. Work schedules and 4D](36-work-schedules-4d/index.md)
- [37. Structural analysis models](37-structural-analysis.md)
- [38. Services and systems (MEP)](38-services-and-systems/index.md)
- [39. Facility management](39-facility-management/index.md)
- [40. Linking and coordinating models](40-linking-and-coordinating/index.md)
- [41. Interoperability](41-interoperability/index.md)
- [42. Visualisation in Cycles](42-visualization-in-cycles/index.md)

## Checkpoints

| After chapter | Checkpoint |
| --- | --- |
| 34 | [`34-quantities.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/34-quantities.ifc), with the [quantities by type](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/schedules/quantities-by-type.ods) |
| 35 | [`35-costs.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/35-costs.ifc), with the [cost CSV and export](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/kmu/costs) |
| 36 | [`36-work-schedule.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/36-work-schedule.ifc), with the [Microsoft Project export](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/schedules/construction-programme.xml) |
| 37 | [`37-structural.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/37-structural.ifc), with the script [`frame_b.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/scripts/frame_b.py) |
| 38 | [`38-services.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/38-services.ifc) |
| 39 | [`39-handover.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/39-handover.ifc), with the [COBie export](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/fm/kmu-cobie.xlsx) |
| 40 | [`40-federated.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/40-federated.ifc), linking the consultant's [`disciplines/kmu-mep.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/disciplines/kmu-mep.ifc) (download both and keep the folder structure), with the [clash sets](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/clash/kmu-clash-sets.json) and the [BCF file](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/bcf/kmu-coordination.bcf) |
| 41 | No model changes |
| 42 | [`42-render.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/42-render.ifc), with [`render/kmu-materials.blend`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/render/kmu-materials.blend) beside it |

## What you need

- Part 5 finished, or [`33-schedules.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/33-schedules.ifc).
- A spreadsheet program such as LibreOffice Calc or Excel, for the cost, quantity and COBie exports.
- A web browser, for the Gantt chart in Chapter 36 and buildingSMART's sample files in Chapter 41.
- Some comfort with Blender's Python Console and Text Editor: Chapters 37 and 39 use short scripts, given in full.
- About eight hours for the whole part, plus render time.

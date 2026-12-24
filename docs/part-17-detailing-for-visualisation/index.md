---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 17 · Detailing for visualisation

Make models that render well without making them worse as models. The chapters separate the detail that is information, which goes into the IFC, from the detail that is only for the picture, which is added at render time and kept out; and they model construction details close up, draw them as sheets and render them.

Chapters 106 and 108 work on three detail models of the Rheinhafen Quarter, in `project/harbour-detail/`: the curtain wall at a slab edge, the roof edge above it, and a new steel rafter's bearing on the warehouse's 1928 brick. Chapter 107 dresses the Moorbrück gas plant of Part 16, and Chapter 109 renders both projects at their construction issues.

## Chapters

- [106. Render-ready detail on IFC elements](106-render-ready-detail.md)
- [107. A render-only detail layer: swapping stand-ins at render time](107-render-only-detail.md)
- [108. Construction details: façade, roof edge and steel junctions](108-construction-details.md)
- [109. Rendering the finished projects, and handing the scenes on](109-rendering-the-finished-projects.md)

## Checkpoints

| After chapter | Checkpoint |
| --- | --- |
| 106 | New: `project/harbour-detail/` with `DET-01-curtain-wall`, `DET-02-roof-edge`, `DET-03-eaves-bearing`, the brick texture and the render script |
| 107 | No model changes. New: `project/gasplant/deliverables/detail_layer.py` and `swaps.json` |
| 108 | No model changes. New: `project/harbour-detail/drawings/` with the detail sheets |
| 109 | No model changes. New: `scripts/render/render_views.py`, the C01 looks and views, and the render scenes |

## What you need

- Chapter 42's styles and Chapter 101's render scripts.
- Part 16's gas plant, for Chapter 107.
- A background Blender with Bonsai for the renders; Python with IfcOpenShell and Shapely for the sheets.

---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 11 · Building disciplines

Model each building discipline the way its engineer does: the structure with its analysis model, connections and reinforcement; heating, ventilation and air conditioning; plumbing, drainage and sprinklers; and electrical distribution, lighting and photovoltaics. Each chapter takes one of the Rheinhafen Quarter's consultant models from Part 10, develops it, and ends with the trade's deliverables and its exchange with the trade's own software.

Part 10 treated the consultants' models as something that arrives: federated, patched, clashed and commented on. This part works on the other side of the exchange, as the engineer would, so an architect knows what's in a discipline model and why, and an engineer using Bonsai has a worked example of their own trade.

## Chapters

- [74. Structural: physical and analysis models, connections, reinforcement](74-structural.md)
- [75. HVAC: equipment, ductwork, systems, ports and sizing](75-hvac/index.md)
    - [75.1 The mechanical construction issue](75-hvac/1-construction-issue.md)
- [76. Plumbing, drainage and sprinklers](76-plumbing-drainage-sprinklers/index.md)
    - [76.1 External works and the yard's surface water](76-plumbing-drainage-sprinklers/1-external-works.md)
    - [76.2 The plumbing construction issue](76-plumbing-drainage-sprinklers/2-construction-issue.md)
- [77. Electrical: distribution, circuits, containment, lighting and PV](77-electrical/index.md)
    - [77.1 The electrical construction issue](77-electrical/1-construction-issue.md)
    - [77.2 The construction drawing sets](77-electrical/2-drawing-sets.md)
    - [77.3 Tags, symbols and sections](77-electrical/3-tags-symbols-sections.md)

## The models

| Chapter | Starts from | Checkpoint |
| --- | --- | --- |
| 74 | `harbour-str/STR-01-structure.ifc` | `harbour-str/STR-02-analysis.ifc` |
| 75 | `harbour-mec/MEC-01-mechanical.ifc` | `harbour-mec/MEC-02-systems.ifc` |
| 75.1 | `harbour-mec/MEC-03-handover.ifc` | `harbour-mec/MEC-06-riser-shaft.ifc` |
| 76 | `harbour-plu/PLU-02-plumbing.ifc` | `harbour-plu/PLU-03-systems.ifc` |
| 76.1 | `harbour-site/SIT-02-scan.ifc` | `harbour-site/SIT-03-external-works.ifc` |
| 76.2 | `harbour-plu/PLU-03-systems.ifc` | `harbour-plu/PLU-06-car-park-sprinklers.ifc` |
| 77 | `harbour-ele/ELE-01-patched.ifc` | `harbour-ele/ELE-02-circuits.ifc` |
| 77.1 | `harbour-ele/ELE-02-circuits.ifc` | `harbour-ele/ELE-05-riser-shaft.ifc` |
| 77.2 | The construction issues of 75.1 to 77.1 | `ARC-33`, `STR-03`, `MEC-07`, `PLU-07`, `ELE-06`, `SIT-04` |
| 77.3 | `MEC-07`, `PLU-07`, `ELE-06` and the sets of 77.2 | `MEC-08-annotation`, `PLU-08-annotation`, `ELE-07-annotation` |

The [model history](../appendices/model-history.md) lists every checkpoint in build order, with what each is made from. All are in the repository's [`project`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project) folder, each with the build step that makes its checkpoint, so every chapter can be checked against a script.

## What you need

- Part 10 finished, or its models: the consultants' files above.
- A Python 3 outside Blender with IfcOpenShell, for the scripts: `pip install ifcopenshell trimesh manifold3d`.

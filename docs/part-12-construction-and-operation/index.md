---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 12 · Construction and operation

Take the model past design: costs linked to the construction programme, programmes exchanged with the planners' scheduling tools, handover data for the client's facilities team and a digital twin, the building's energy and embodied carbon, and visualisation for the people who'll use it.

The Foundations tier introduced each of these on the small KMU building ([Part 6](../part-6-model-to-site/index.md)). This part does them at the scale of the Rheinhafen Quarter, with the tools and the exchanges a real project needs.

## Chapters

- [78. 5D: costs linked to the programme](78-5d-costs-and-programme.md)
- [79. Construction programmes from P6 and Microsoft Project](79-programmes-p6-msproject.md)
- [80. Handover data, Brick and digital twins](80-handover-brick-digital-twins.md)
- [81. Sustainability: energy model exchange and embodied carbon](81-sustainability-energy-carbon.md)
- [82. Visualisation in practice: site context and batch rendering](82-visualisation-in-practice.md)

## What you need

- Part 11 finished, or its checkpoints: the architecture `ARC-25-linked.ifc` and the four discipline models. This part goes back to the design and tender stage: `ARC-25` comes before Part 11's construction issue, so it has no riser shaft and no apartment rooms. The [model history](../appendices/model-history.md) shows where each file sits.
- A Python 3 outside Blender with IfcOpenShell, for the scripts: `pip install ifcopenshell ifc5d ifc4d pandas odfpy`.

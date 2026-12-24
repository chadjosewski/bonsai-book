---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 16 · Process piping

Model a facility that isn't a building: a small gas processing plant, where nearly everything is equipment, steel and pipe. The chapters set up the plant from its brief, place its equipment and build its pipe rack, route and check its piping, and write the documents a plant project issues, with what can be exchanged with plant design software.

The chapters work on the Moorbrück gas plant, a fictional plant in `project/gasplant/`, in IFC4X3, built by scripts from its brief, its line table and its pipe classes. Its four models carry four planted faults on purpose, for the checks to find.

## Chapters

- [102. The gas plant brief: process, equipment, pipe classes and line numbers](102-gas-plant-brief.md)
- [103. Equipment, steel structures and pipe racks](103-equipment-steel-racks.md)
- [104. Piping: specifications, routing, fittings, valves and instrument connections](104-piping.md)
- [105. Deliverables and exchange: line lists, isometrics, and plant design software](105-deliverables-and-exchange/index.md)
    - [105.1 The construction issue: faults fixed, supports, instruments and drawings](105-deliverables-and-exchange/1-construction-issue.md)
    - [105.2 Finishing the gas plant's drawings: grid, sections, support details and spools](105-deliverables-and-exchange/2-construction-drawings.md)

## Checkpoints

| After chapter | Checkpoint |
| --- | --- |
| 102 | New: `project/gasplant/` with the brief, `lines.csv`, `pipe-classes.csv`, the build and the four models |
| 103 | `MBR-EQP`, `MBR-STR`, `MBR-CIV`; new: `checks/check_spacing.py`, `deliverables/plot_plan.py` |
| 104 | `MBR-PIP`; new: `checks/check_piping.py` and its tests |
| 105 | No model changes. New: the deliverables in `deliverables/` and `ids/MBR-handover.ids` |
| 105.1 | `MBR-EQP-C01`, `MBR-STR-C01`, `MBR-PIP-C01`, `MBR-PIP-C01-layouts`: the construction issue, and its drawings |
| 105.2 | `MBR-PIP-C01-drawings`: the plant grid, sections, support details; spooled isometrics |

## What you need

- Part 6's services and systems (Chapter 38) and Part 10's federation and clash detection.
- Part 13's way of working: Python with IfcOpenShell, IfcPatch and IfcTester outside Blender, plus Shapely for the plan checks.
- No knowledge of process engineering: the chapters explain what they use. If you do have it, read the brief critically; its values are illustrative, and it says where.

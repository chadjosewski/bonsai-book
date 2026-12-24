---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 8 · Data that works

Keep a project's information consistent as it grows: an office standard and its type library, property sets beyond single values, classification in several systems, data that goes out to a spreadsheet and comes back, the client's information requirements as IDS, areas measured to a standard, and the checks that catch problems before a model is issued.

Every chapter works on the Rheinhafen Quarter's architecture model, continuing from Part 7, and adds to the office's standard in its own Git repository, `kmu-standard`.

## Chapters

- [50. An office standard: naming, numbering and templates in version control](50-office-standard.md)
- [51. Type libraries and manufacturer content](51-type-libraries/index.md)
    - [51.1 Converting Revit families into IFC types](51-type-libraries/1-revit-families.md)
    - [51.2 Building your own procedural assets](51-type-libraries/2-procedural-assets.md)
- [52. Advanced property sets: enumerations, lists, tables, complex properties](52-advanced-property-sets.md)
- [53. Classification systems in practice](53-classification-systems.md)
- [54. Spreadsheet round trips with IfcCSV](54-ifccsv-round-trips.md)
- [55. Information requirements: writing IDS for a client's EIR](55-ids-for-an-eir.md)
- [56. Area measurement standards and space data for briefs](56-area-measurement.md)
- [57. Model quality checking before every issue](57-model-quality.md)

## Checkpoints

| After chapter | Checkpoint | Also in the repository |
| --- | --- | --- |
| 50 | `ARC-10-numbered.ifc` | `standard/KMU-office-standard.md` |
| 51 | `ARC-11-library.ifc` | `library/KMU-Library.ifc`, `library/manufacturer/` |
| 52 | `ARC-12-psets.ifc` | `standard/psets/KMU-psets.ifc` |
| 53 | `ARC-13-classified.ifc` | `standard/classification/KMU-DIN276.ifc`, `KMU-classification.csv` |
| 54 | `ARC-14-tenancies.ifc` | `exchange/RHQ-tenancies-from-agent.xlsx` |
| 55 | `ARC-15-requirements.ifc` | `ids/RHQ-EIR-design.ids` |
| 56 | `ARC-16-areas.ifc` | `standard/classification/KMU-DIN277.ifc` |
| 57 | `ARC-17-issue.ifc` | `standard/check_issue.py`, `issue-checks.json` |

All are in the repository's [`project/harbour`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project/harbour) folder.

## What you need

- Part 7 finished, or its last checkpoint, `ARC-09-warehouse-phases.ifc`.
- Git, as in [Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md), for the office standard.
- A spreadsheet program, such as LibreOffice Calc or Excel, for Chapter 54.
- For Chapter 57, a Python 3 outside Blender with IfcOpenShell and IfcTester: `pip install ifcopenshell ifctester`.

---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 10 · Coordination in practice

Run coordination on a multi-discipline project: federating the consultants' models, patching what they export, clash rules that scale, an issue log in BCF, exchanges with the tools other firms use, version control for a team, comparing issues, and studying design options.

The main tool here is **Bonsai Viewer** ([Chapter 3](../part-1-foundations/03-bonsai-viewer.md)), the Bonsai application made for coordination: one Viewer project holds every firm's current model, positioned by its georeferencing, and is where each review starts. Studio is where problems are fixed, and, in Bonsai 0.9.0post1, still where clash checks run and BCF issues are written ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md)) until the Viewer's own Clash and Issues panels arrive.

The consultants' models arrive with this part: structure from Statik Rhein, mechanical and plumbing from Haustechnik Süd, electrical from Elektroplan KA. Each has something wrong with it, on purpose, for these chapters to find.

## Chapters

- [66. Federating five discipline models in Bonsai Viewer](66-federating-in-the-viewer.md)
- [67. Patching consultants' models: the Fix recipes in practice](67-patching-consultants-models/index.md)
    - [67.1 Merging, extracting and optimising](67-patching-consultants-models/1-merging-extracting-optimising.md)
- [68. Clash detection rules and matrices](68-clash-detection-rules.md)
- [69. BCF 3.0 and BCF servers](69-bcf-and-bcf-servers.md)
- [70. Round trips with Revit, Archicad, Tekla and Vectorworks](70-round-trips-with-other-tools.md)
- [71. Version control for a team: Git and revision tracking](71-git-and-revisions.md)
- [72. Comparing issues with IfcDiff](72-comparing-issues-with-ifcdiff.md)
- [73. Design options and studies](73-design-options-and-studies.md)

## The models

| Model | Firm | File | Its problem | Found in |
| --- | --- | --- | --- | --- |
| Architecture | KMU Architekten | `harbour/ARC-25-linked.ifc` | | |
| Structure | Statik Rhein GmbH | `harbour-str/STR-01-structure.ifc` | | |
| Mechanical | Haustechnik Süd | `harbour-mec/MEC-01-mechanical.ifc` | A shop supply duct through a transfer beam | Chapter 68 |
| Plumbing | Haustechnik Süd | `harbour-plu/PLU-01-plumbing.ifc`, reissued as `PLU-02` | 0.5 m off in height; then sprinkler mains below the car park's clear height | Chapters 66 and 68 |
| Electrical | Elektroplan KA | `harbour-ele/ELE-01-electrical.ifc`, patched as `ELE-01-patched` | Proxies, duplicated types, shared property sets | Chapter 67 |
| Site | Vermessung Weber | `harbour-site/SIT-01-survey.ifc` | | |

All are in the repository's [`project`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project) folder, each firm's in its own. Chapter 67.1 still uses the Foundations tier's KMU building and its checkpoint [`58-validated.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/58-validated.ifc).

## What you need

- Part 9 finished, or its last checkpoint, `ARC-25-linked.ifc`.
- Bonsai Viewer, from the same release as Bonsai ([Chapter 3](../part-1-foundations/03-bonsai-viewer.md#install-it)).
- Git, from [git-scm.com](https://git-scm.com/downloads).
- For the command-line checks, a Python 3 outside Blender with IfcOpenShell, IfcTester and IfcDiff: `pip install ifcopenshell ifctester ifcdiff`.

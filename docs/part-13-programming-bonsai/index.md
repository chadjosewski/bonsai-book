---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 13 · Programming Bonsai

Automate and extend Bonsai with code: IfcOpenShell in depth, a tool of your own taken from a script to a packaged extension and an AI agent's tool, patch recipes and CI for a practice, the model's data outside Blender, and contributing upstream.

Part 13 has a running example. Building A's curtain wall turns its corners in glass, and Bonsai 0.9 has no tool for that. Chapters 84 to 88 follow that one problem from the manual workaround to a tested function, a Bonsai tool with a panel, an extension anyone in the office can install, and a tool an AI agent can use with guardrails; Chapter 90 tests it on every change, and Chapter 92 looks at offering it to Bonsai itself.

## Chapters

- [83. IfcOpenShell in depth](83-ifcopenshell-python.md)
- [84. The missing tool: a curtain wall that turns a corner](84-corner-curtain-wall.md)
- [85. Creating geometry from code](85-geometry-from-code.md)
- [86. Writing undoable operators, panels and properties](86-operators-panels-properties.md)
- [87. Packaging a Blender extension that depends on Bonsai](87-packaging-an-extension.md)
- [88. An MCP server for Bonsai: giving your tool to AI agents](88-mcp-server.md)
- [89. IfcPatch recipes for a practice](89-ifcpatch-recipes.md)
- [90. Validation and checking in CI](90-validation-in-ci.md)
- [91. Working with IFC data outside Blender: SQL, pandas and notebooks](91-ifc-data-outside-blender.md)
- [92. Contributing to Bonsai and IfcOpenShell](92-contributing-upstream.md)

## Checkpoints and code

| Chapter | What it adds |
| --- | --- |
| 83 | The KMU building's [`82-scripted.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/82-scripted.ifc) and [scripts](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/kmu/scripts); no changes to the Rheinhafen Quarter |
| 85–88 | The corner curtain wall tool, [`project/tools/corner_curtain_wall`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/tools/corner_curtain_wall), with its tests |
| 89 | The office's recipe [`ApplyMaterialData`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/standard/recipes/ApplyMaterialData.py) and its table; the KMU building's `DaylightCheck` recipe |
| 90 | `ARC-28-sustainability.ifc` with its roof covering classified; the [tools workflow](https://github.com/chadjosewski/bonsai-book-development/blob/main/ci/tools.yml) |

## What you need

- Part 12 finished, or its checkpoints: `ARC-27-programme.ifc`, `ARC-28-sustainability.ifc` and `MEC-03-handover.ifc`. Chapter 83's first half and Chapter 89's first recipe use the KMU building's [`58-validated.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/58-validated.ifc).
- Some Python: variables, loops, functions, classes and imports. The chapters explain the IFC and Blender parts, not the language.
- A Python 3 outside Blender, with the book's pinned packages: `pip install ifcopenshell==0.9.0.post1 ifctester==0.9.0 ifcpatch==0.9.0 pytest trimesh manifold3d pandas`.

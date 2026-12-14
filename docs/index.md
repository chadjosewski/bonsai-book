---
hide:
  - navigation
---

# Bonsai BIM: The Living Book

**A complete, practical guide to native IFC authoring with Bonsai for Blender, kept up to date with the software.**

Bonsai turns Blender into a free and open-source BIM authoring tool (strictly, that's **Bonsai Studio**; see [Three applications](#three-applications) below). It doesn't model in a private format and export to IFC at the end. It reads and writes IFC, the international open standard for building data, directly. That makes it unusual and powerful, and it also means a lot of Bonsai only makes sense once you understand IFC.

The material that exists today is spread out. The official documentation is broad, but its own pages flag more than forty sections as incomplete. Community guides cover the first few hours well and then stop. Excellent video courses exist, but videos are hard to search and hard to keep current. This book tries to be the single place where the whole workflow is written down, tested, and versioned:

- **Complete.** It runs from your first opened model to drawings, cost schedules, clash detection and Python scripting.
- **Versioned.** Every chapter states the exact Bonsai and Blender versions it was tested on. When Bonsai changes, the book changes with it, and older editions stay readable.
- **Open.** The text is licensed CC BY-SA 4.0 and the source lives in a [public repository](https://github.com/cjosewski/bonsai-book). Corrections and new chapters are welcome.

## Three applications

Bonsai is three free, open-source applications from the IfcOpenShell project:

- **Bonsai Studio** turns Blender into a native IFC authoring tool. Most of this book is about it, and "Bonsai" on its own means Studio.
- **Bonsai Viewer** is a fast desktop viewer for opening, federating and reviewing large IFC models without Blender: the tool for coordination ([Chapter 2.1](part-1-foundations/02-installation/1-bonsai-viewer.md)).
- **Bonsai Web** will show and share models in a browser. It's announced but not released ([Chapter 2.2](part-1-foundations/02-installation/2-bonsai-web.md)).

## Where to start

| If you are… | Start with |
| --- | --- |
| New to BIM and IFC | [Part 1 · Foundations](part-1-foundations/index.md), from the first chapter |
| A Revit, Archicad or AutoCAD user | [BIM and IFC](part-1-foundations/01-bim-and-ifc.md), then [Blender essentials for CAD users](part-1-foundations/04-blender-for-cad-users.md) |
| A Blender user new to BIM | [BIM and IFC](part-1-foundations/01-bim-and-ifc.md), then [Exploring an IFC model](part-1-foundations/05-exploring-a-model/index.md) |
| A coordinator who receives models from others | [Bonsai Viewer](part-1-foundations/02-installation/1-bonsai-viewer.md), then [Exploring an IFC model](part-1-foundations/05-exploring-a-model/index.md) and Part 7 · Coordination |
| A developer | Part 8 · Extending Bonsai |
| Looking up a panel, button or menu you don't recognise | The [Reference](reference/index.md): every panel, tool and menu, with screenshots and the full list of its buttons and settings |

## Status of this edition

This is the **first edition, in progress**, at **release 1.4**, written for **Bonsai 0.9.0post1 on Blender 5.2**. All eight parts are written and tested ([what that means](about/edition.md#what-tested-means)), the [Reference](reference/index.md) shows every panel, tool, menu and preference with screenshots and lists every button and setting, eighteen numbered sub-chapters add introductions to Bonsai Viewer and Bonsai Web and sixteen deep dives into topics the chapters touch on only briefly, from wall connections to Radiance; the book now moves to review. [This edition](about/edition.md) tracks what's done.

---
hide:
  - navigation
---

# Bonsai for Blender: In Practice

**A complete, practical guide to native IFC authoring with Bonsai for Blender, kept up to date with the software.**

Bonsai turns Blender into a free and open-source BIM authoring tool (strictly, that's **Bonsai Studio**; see [Three applications](#three-applications) below). It doesn't model in a private format and export to IFC at the end. It reads and writes IFC, the international open standard for building data, directly. That makes it unusual and powerful, and it also means a lot of Bonsai only makes sense once you understand IFC.

The material that exists today is spread out. The official documentation is broad, but its own pages flag more than forty sections as incomplete. Community guides cover the first few hours well and then stop. Excellent video courses exist, but videos are hard to search and hard to keep current. This book tries to be the single place where the whole workflow is written down, tested, and versioned:

- **Complete.** It runs from your first opened model to drawings, cost schedules, clash detection and Python scripting.
- **Versioned.** Every chapter states the exact Bonsai and Blender versions it was tested on. When Bonsai changes, the book changes with it, and older editions stay readable.
- **Open.** The text is licensed CC BY-NC-SA 4.0 and the source lives in a [public repository](https://github.com/cjosewski/bonsai-book). Corrections and new chapters are welcome.

## Three applications

Bonsai is three free, open-source applications from the IfcOpenShell project:

- **Bonsai Studio** turns Blender into a native IFC authoring tool. Most of this book is about it, and "Bonsai" on its own means Studio.
- **Bonsai Viewer** is a fast desktop viewer for opening, federating and reviewing large IFC models without Blender: the tool for coordination ([Chapter 3](part-1-foundations/03-bonsai-viewer.md)).
- **Bonsai Web** will show and share models in a browser. It's announced but not released ([Chapter 4](part-1-foundations/04-bonsai-web.md)).

## Where to start

The [Contents](contents.md) lists every chapter in order. Or pick a starting point:

| If you are… | Start with |
| --- | --- |
| New to BIM and IFC | [Part 1 · Intro to Bonsai](part-1-foundations/index.md), from the first chapter |
| A Revit, Archicad or AutoCAD user | [BIM and IFC](part-1-foundations/01-bim-and-ifc.md), then [Blender essentials for CAD users](part-1-foundations/06-blender-for-cad-users.md) |
| A Blender user new to BIM | [BIM and IFC](part-1-foundations/01-bim-and-ifc.md), then [Exploring an IFC model](part-1-foundations/07-exploring-a-model/index.md) |
| A coordinator who receives models from others | [Bonsai Viewer](part-1-foundations/03-bonsai-viewer.md), then [Exploring an IFC model](part-1-foundations/07-exploring-a-model/index.md) and [Linking and coordinating models](part-6-model-to-site/40-linking-and-coordinating/index.md) |
| A developer | [Part 13 · Programming Bonsai](part-13-programming-bonsai/index.md) |

## How the book is organised

Eighteen parts in three tiers, with chapters numbered continuously through the whole book. Each tier is one printed volume of about the same length, has its own tab in the header, and each chapter carries its tier on a badge under its title.

| Tier | Parts | Chapters | Project |
| --- | --- | --- | --- |
| **Foundations** | 1–6 | 1–42 | The small KMU office building, from the first model to handover |
| **Intermediate** | 7–11 | 43–77 | The Rheinhafen Quarter: a mixed-use block and a refurbished warehouse, with several consultants, and each building discipline in depth |
| **Advanced** | 12–18 | 78–112 | Construction and operation, programming Bonsai, specialist domains, BIM in a practice, process piping on a gas plant, detailing for visualization, and digital twins |

## Status of this edition

This is the **second edition, in progress**, written for **Bonsai 0.9.0post1 on Blender 5.2**. The Foundations tier is published; the Intermediate and Advanced tiers are being written and will be published as they're finished. The first edition stays readable, as it was, at [/v1/](/v1/). [This edition](about/edition.md) tracks what's done.

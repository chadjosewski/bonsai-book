---
hide:
  - navigation
---

# Bonsai for Blender: In Practice

**Version 1.5.0 · 165 chapters · 20 parts · Four volumes**

Bonsai turns Blender into a free and open-source BIM authoring tool (strictly, that's **Bonsai Studio**; see [Three applications](#three-applications) below). It doesn't model in a private format and export to IFC at the end. It reads and writes IFC, the international open standard for building data, directly. That makes it unusual and powerful, and it also means a lot of Bonsai only makes sense once you understand IFC.

The material that exists today is spread out. The official documentation is broad, but its own pages flag more than forty sections as incomplete. Community guides cover the first few hours well and then stop. Excellent video courses exist, but videos are hard to search and hard to keep current. This book tries to be the single place where the whole workflow is written down, tested, and versioned:

- **Complete.** It runs from your first opened model to drawings, cost schedules, clash detection and Python scripting.
- **Versioned.** Check [the software versions and verification notes](about/edition.md). New workshops identify where independent replay is still pending.
- **Open.** The text uses CC BY-NC-SA 4.0. The [source](https://github.com/chadjosewski/bonsai-book) is public, and corrections are welcome as issues.

## Three applications

Bonsai is three free, open-source applications from the IfcOpenShell project:

- **Bonsai Studio** turns Blender into a native IFC authoring tool. Most of this book is about it, and "Bonsai" on its own means Studio.
- **Bonsai Viewer** is a fast desktop viewer for opening, federating and reviewing large IFC models without Blender: the tool for coordination ([Chapter 7](v1-5-part-01/007.md)).
- **Bonsai Web** will show and share models in a browser. It's announced but not released ([Chapter 7](v1-5-part-01/007.md)).

## Where to start

| Your first task | Start here | Finish with |
| --- | --- | --- |
| Inspect a model | [Explore in plan and section](v1-5-part-01/004.md) | A located element and a saved view |
| Move from CAD | [Navigation and snapping](v1-5-part-01/008.md) | A measured span and two checked endpoints |
| Author a project | [First IFC](v1-5-part-01/005.md) | A model that reopens with its identity intact |
| Test a design | [The Quarter brief](v1-5-part-07/052.md) | A marked alternative and a decision record |
| Coordinate an exchange | [Federation](v1-5-part-10/080.md) | An independently checked placement |
| Write a tool | [IfcOpenShell](v1-5-part-17/131.md) | A repeatable query and a checked change |
| Prepare a render | [The market hall](v1-5-part-18/146.md) | A manual control and a reviewable proof |
| Accept an asset | [Handover](v1-5-part-19/152.md) | A traceable identity and an exception log |

## How the book is organised

| Volume | Parts | Chapters | Project |
| --- | --- | --- | --- |
| 1 · Foundations | 1–6 | 1–51 | Follow the KMU office from its first IFC to a checked issue. |
| 2 · Intermediate | 7–14 | 52–115 | Compare proposals, coordinate disciplines and issue the Rheinhafen Quarter. |
| 3 · Advanced | 15–20 | 116–165 | Carry the survey, Moorbrück plant and Quarter into automation, rendering, operations and team practice. |
| 4 · Drawing atlas | A–C | Sheet IDs | Read the Quarter and plant sets beside [six teaching plates](appendices/teaching-plates.md). |

Use the [contents](contents.md) for the new order or [find an earlier chapter number](about/previous-numbers.md). The original files keep their identifiers. The rendering workshop still uses shot `109-04` in [Chapter 146](v1-5-part-18/146.md). The [assisted route](v1-5-part-18/151.md) uses the same scene.

## Status of this edition

This edition uses Bonsai 0.9.0post1 and Blender 5.2. Read [the verification notes](about/edition.md) before starting a project. The first edition remains available at [/v1/](/v1/).

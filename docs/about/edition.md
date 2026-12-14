# This edition

## Versions

| Component | Version |
| --- | --- |
| This book | Release 1.4 (2026-12-13) |
| Bonsai | 0.9.0post1 (current stable at the time of writing; 0.9.1 exists only as daily alpha builds) |
| Blender | 5.2 (Bonsai 0.9.0post1 supports Blender 5.1 or 5.2 with Python 3.13) |
| Upstream documentation checked against | IfcOpenShell tag `bonsai-0.9.0post1`, commit `2744f842` |
| Last full check of the software | 2026-12-04 (the date the steps were checked against Bonsai, which a new release of the book doesn't change) |

Bonsai publishes a stable release roughly every two months, and each one carries hundreds of changes. The book tracks stable releases only, never the daily builds. When a new stable release ships, every written chapter is re-tested and its "Tested on" banner updated.

## Progress

| Part | Status |
| --- | --- |
| 1 · Foundations | Written, first draft |
| 2 · Project setup | Written, first draft |
| 3 · Building elements | Written, first draft |
| 4 · Data | Written, first draft |
| 5 · Documentation | Written, first draft |
| 6 · Analysis and management | Written, first draft |
| 7 · Coordination | Written, first draft |
| 8 · Extending Bonsai | Written, first draft |
| Reference | Written, first draft: 14 pages, 313 screenshots |

"First draft" means the steps match the upstream documentation and source at the pinned version. It does **not** yet mean every step has been clicked through by a second person on all three operating systems. Chapters move to "Reviewed" when that has happened.

### What "tested" means

The *Tested on* banner at the top of a chapter names the Bonsai and Blender versions and the date the chapter was last checked. Within a chapter, a procedure is one of these:

| Kind | What was done |
| --- | --- |
| **Carried out** | The steps were done in Bonsai, at the pinned version, and the result saved as the chapter's checkpoint or captured in its screenshots. Most procedures in the book |
| **Checked against the source** | The behaviour was read from Bonsai's code at the pinned version, or reproduced with IfcOpenShell outside Blender, but not clicked through. Warnings such as the spreadsheet import in Chapter 30 and the 4D reset in Chapter 33 come from reading the code |
| **Preview** | Described from a release that's still in development, such as Bonsai Web ([2.2](../part-1-foundations/02-installation/2-bonsai-web.md)), and marked as a preview |
| **Not tested here** | Couldn't be run on the test machine, and says so, like the scikit-learn install in [39.1](../part-7-coordination/39-clash-detection/1-smart-clash-grouping.md) |

The banner's *Windows, macOS and Linux* are the systems the steps are written for. The steps were carried out on Windows; macOS and Linux differences, such as where Blender's console output goes, come from Blender's and Bonsai's documentation and source. Independent reproduction on all three systems is what the review stage adds.

## Releases

The first edition is published in stages:

| Release | Adds |
| --- | --- |
| 1.1 | *Studio in full*: every Properties tab, the toolbar tools, the Viewport's panels and menus, and the preferences, with screenshots |
| 1.2 | Sub-chapters on snapping, clip boxes and section cutaways, assemblies and nesting, arrays, and booleans and representation items |
| 1.3 | Eleven more sub-chapters: project metadata, wall connections, space boundaries, groups, presentation layers, resources and crews, solar access, Brick, smart clash grouping, CityJSON and Radiance |
| 1.4 | *Studio in full* and the Reference combined into one Reference |

## Privacy

The site counts visits with Cloudflare Web Analytics, which is anonymous and sets no cookies.

## Changelog

What changed in each update is on the [Changelog](changelog.md) page.

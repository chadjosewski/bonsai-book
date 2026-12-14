---
hide:
  - toc
---

# Changelog

What changed in each update of this edition, newest first.

## 2026-12-14: Screenshots in page order, OpenGost, and two stair settings

- **Screenshots and figures run in page order.** In 15 chapters, shots added or moved in the release 1.4 review had left the numbers out of order. They're renumbered, and their image files renamed to match.
- **Drawings, sheets and schedules in OpenGost.** The fifteen rendered drawings, sheets and schedules were rendered with a fallback font, because the capture machine didn't have the title blocks' font. They're rendered again with *OpenGost Type B TT*, as you'll see them with the font installed; the title block tip still shows the fallback beside it.
- **The stair settings** in [Chapter 16](../part-3-building-elements/16-stairs-and-railings.md#the-stair-panel-in-full) add **Total Length Target**, with its padlock, and the calculated **Pitch**.

## 2026-12-14: The rest of the release 1.4 review

All 59 findings of the review are addressed. The larger changes:

- **The reference model.** The stair now rises between the finished floors, +0.080 to +4.080, and its top step meets the stairwell edge ([Chapter 16](../part-3-building-elements/16-stairs-and-railings.md)); its `TreadLength` is the 0.28 m going, and Bonsai's export of the tread thickness there is upstream erratum E-31. The stair arrow runs west down the flight ([Chapter 27](../part-5-documentation/27-annotation.md)). The duct bend was mirrored, its ports 0.8 m apart; it now fits, and the ducts are galvanised steel ([Chapter 35](../part-6-analysis/35-services-and-systems/index.md)). The checkpoints were corrected in place, so GlobalIds and entity numbers are unchanged. `06-first-project.ifc` is now in the repository.
- **Steps that could lose work or data:** recovering an IFC ([Chapter 6](../part-1-foundations/06-first-project.md#dont-lose-your-work)), moving a populated storey ([Chapter 8](../part-2-project-setup/08-spatial-structure/index.md#what-a-storeys-elevation-means)), Unjoin ([12.1](../part-3-building-elements/12-walls/1-wall-connections.md)), spreadsheet import and *Preserve Existing* ([Chapter 30](../part-5-documentation/30-schedules.md)), refreshing a CSV cost schedule ([Chapter 32](../part-6-analysis/32-cost-schedules.md)), reimporting a programme and resetting 4D ([Chapter 33](../part-6-analysis/33-work-schedules-4d/index.md)), and saving Brick relations ([36.1](../part-6-analysis/36-facility-management/1-brick.md)).
- **Results that looked better than they were:** IDS specifications that pass with nothing to check ([Chapter 25](../part-4-data/25-ids-validation.md)), unticked booleans that aren't *false* ([Chapter 22](../part-4-data/22-property-sets/index.md)), a COBie export with references that don't resolve ([Chapter 36](../part-6-analysis/36-facility-management/index.md)), a noon shadow taken for all-day shade ([35.1](../part-6-analysis/35-services-and-systems/1-solar-access.md)), and a Radiance run taken for a measurement ([46.1](../part-8-extending/46-visualization-in-cycles/1-radiance.md)).
- **Ten new diagrams**, among them a section through the stair, what Unjoin disconnects, and the Git history of [Chapter 45](../part-8-extending/45-git-and-revisions.md).
- **Twenty-one new screenshots** of the states the review asked to see, such as the plan before and after excluding coverings ([Chapter 26](../part-5-documentation/26-drawings-and-views/index.md)), a schedule refreshed after deleting elements ([Chapter 30](../part-5-documentation/30-schedules.md)) and the Brick graph after reopening ([36.1](../part-6-analysis/36-facility-management/1-brick.md)). Capturing that last one showed the Brick script looking up the supply air system by a label it doesn't have; it now uses the full label, *SA-01 Supply air*. The title block is also shown with the OpenGost font installed, beside the fallback.
- **Checks:** the site build now checks every link to the reference files and pins it to the published commit, and checks the version banners; `check_checkpoints.py` fails on a missing checkpoint and compares known issues by signature ([Chapter 47](../part-8-extending/47-automating-the-book.md)). [This edition](edition.md#what-tested-means) now says what *tested* means.

## 2026-12-13: Fixes from the release 1.4 review

- [7.1 Project metadata](../part-2-project-setup/07-schemas-units-templates/1-project-metadata.md) no longer suggests removing users to fix the recorded author: that deletes the owner history of everything they made. The actor exercise now finishes by assigning the actor to an element.
- [Bulk editing](../part-4-data/24-bulk-editing.md) fixes a wrong data type by rewriting the one property, instead of removing the whole set, which also lost **Warranty**. The exercise wall is identified by its position and GlobalId, not by Blender's `.003` suffix, here and in [Chapter 22](../part-4-data/22-property-sets/index.md).
- [Merging and patching](../part-7-coordination/38-merging-and-patching.md): PurgeData doesn't make a model confidential, and an empty patch output overwrites the input; both now have warnings, also in [Chapter 44](../part-8-extending/44-ifcpatch-recipes.md) and the [Reference](../reference/quality-and-coordination.md#patch). **Validate IFC File** checks the open model only, the console differs on macOS and Linux, and the merged model drops its redundant link to the services model.

## 2026-12-13: Release 1.4, one Reference

- *Studio in full* and the generated *Reference* covered the same panels twice. They're now one [Reference](../reference/index.md): for each panel, its path and the chapters that teach it, then the screenshots with numbered callouts, then a folded **Buttons and settings** box with every tooltip, choice and operator from Bonsai's source. Panels Studio in full didn't describe have entries of their own. Bonsai's preferences and the operator index are in the Reference too.
- The old *Studio in full* addresses redirect to the matching Reference pages.

## 2026-12-10: Release 1.3, eleven sub-chapters

- [7.1 Project metadata](../part-2-project-setup/07-schemas-units-templates/1-project-metadata.md): organisations, people, users and owner history, actors and applications.
- [12.1 Wall connections](../part-3-building-elements/12-walls/1-wall-connections.md): what a join is, L and T junctions, the icons on two selected walls, the Connections panel, and rounded corners.
- [18.1 Space boundaries](../part-3-building-elements/18-spaces-and-zones/1-space-boundaries.md): generating 2nd level boundaries for the shop, showing and editing them.
- [22.1 Groups](../part-4-data/22-property-sets/1-groups.md): groups and subgroups, and using them to isolate and filter.
- [26.1 Presentation layers](../part-5-documentation/26-drawings-and-views/1-presentation-layers.md): CAD-style layers in IFC, and what Bonsai does and doesn't do with them.
- [33.1 Resources and crews](../part-6-analysis/33-work-schedules-4d/1-resources-and-crews.md): a task's duration worked out from a crew's productivity.
- [35.1 Solar access](../part-6-analysis/35-services-and-systems/1-solar-access.md): the sun for Karlsruhe on any date and time, shadows, and the view from the sun.
- [36.1 Brick](../part-6-analysis/36-facility-management/1-brick.md): a Brick model of the building's equipment, sensors and systems, linked to the IFC model.
- [39.1 Smart clash grouping](../part-7-coordination/39-clash-detection/1-smart-clash-grouping.md): how grouping works, installing scikit-learn, and the clearance clashes in five groups.
- [41.1 CityJSON](../part-7-coordination/41-interoperability/1-cityjson.md): converting a city model to IFC and linking the neighbours. The example files are in `project/city`.
- [46.1 Radiance](../part-8-extending/46-visualization-in-cycles/1-radiance.md): mapping materials and rendering with physically measured light.
- 39 new screenshots and a Radiance render.
- Chapters 7, 12, 18, 22, 26, 33, 35, 36, 39, 41 and 46 are now folders; their addresses don't change.
- Seven new upstream errata, E-24 to E-30, each with a workaround that was tested: smart grouping and one-clash sets, Radiance and pyradiance 1.3, two CityJSON conversion bugs, two owner history bugs, and Brick relation types.
- Fixed: every sub-chapter's browser tab now shows its real title.
- Fixed in *Studio in full*: what Schedule Work (Derived) shows, what the CityJSON Identifier field is, and which user Owner History records.

## 2026-12-10: Release numbers

- The releases are renumbered 1.1, 1.2, 1.3, … : 1.25 is now 1.1 and 1.5 is now 1.2, with the same content. The GitHub releases and tags were renamed to match.

## 2026-12-10: Release 1.2, five sub-chapters

- New sub-chapter [3.1, *Snapping and viewport aids*](../part-1-foundations/03-interface/1-snapping-and-viewport-aids.md): Bonsai's snapping, the Measure tool and its readouts, polyline measurements, the wall axis, bounding-box dimensions and Item Mode.
- New sub-chapter [5.1, *Clip boxes and section cutaways*](../part-1-foundations/05-exploring-a-model/1-clip-boxes-and-section-cutaways.md): clip boxes from a storey or a selection, their panel, clipping planes, and temporary section cutaways.
- New sub-chapter [8.1, *Assemblies and nesting*](../part-2-project-setup/08-spatial-structure/1-assemblies-and-nesting.md): aggregates and nests, aggregate mode, and the Aggregate Decorator.
- New sub-chapter [19.1, *Arrays*](../part-3-building-elements/19-custom-elements/1-arrays.md): parametric arrays, their layers, Count and Distribute, and what happens when you delete copies.
- New sub-chapter [19.2, *Booleans and representation items*](../part-3-building-elements/19-custom-elements/2-booleans-and-representation-items.md): Item Mode, half-space cuts for sloped tops, and the Booleans panel.
- 18 new screenshots, taken by script in the same way as *Studio in full*.
- Chapters 3, 5, 8 and 19 are now folders with these sub-pages; their addresses don't change.
- Fixed in *Studio in full*: an array's **Count** includes the original, and the Aggregate Decorator draws a box, a cross and a line rather than lines to each part.

## 2026-12-10: Release 1.1, Studio in full

- New part, [*Studio in full*](../reference/index.md): every tab of the Properties editor panel by panel, in Bonsai's own order, then the toolbar tools, what Bonsai adds to the Viewport and to Blender's menus, and Bonsai's preferences. 12 pages and 313 screenshots, every panel shown in each of its states with its buttons, fields and lists numbered and explained, all checked against the Bonsai 0.9.0post1 source.
- The screenshots are taken by script from the KMU reference building as the book's second edition builds it. Two places differ from this edition's model, and the Studio pages say where: the stair arrow from Chapter 27 and the members of Chapter 34's analysis model.
- Bugs found along the way are noted on the pages, among them **Add Ceiling From Cursor** failing when anything is selected, and Brick relation types missing from their list.
- Each [Reference](../reference/index.md) page now links to its *Studio in full* page.
- This book now has release numbers. 1.1 is the first; [This edition](edition.md#releases) lists what 1.2 and 1.3 add.
- Fixed: two Part 2 screenshots, 07-04 and 08-03, were missing since the chapters were reworked.

## 2026-12-09: Bonsai Viewer and Bonsai Web

- Bonsai is three applications: **Studio** (the Blender add-on), **Viewer** and **Web**. The home page and Chapters 1 and 2 now say so, and "Bonsai" on its own means Studio.
- New sub-chapter 2.1, *Bonsai Viewer*: installing it, projects and federation (`.ifcfed`), the Add Model dialog and caches, Model Settings, navigation, fly mode, selection, hiding, section planes, measuring, the Spatial and Properties panels, every setting, large models and the Autodesk cloud connector. Written from the Viewer 0.9.0post1 source; its two screenshots are still to come.
- New sub-chapter 2.2, *Bonsai Web*: a short preview of the browser viewer, which is announced but not released.
- Chapter 2 is now a folder with these sub-pages; its address doesn't change. Chapter numbers stay as they are.
- Chapter 6 checks the first project in Bonsai Viewer; Chapter 37 ends with a review of the federated models in the Viewer; Part 7 and Chapter 42 point to it. The hotkeys appendix lists the Viewer's keys.
- Chapter 5: where the **Spatial Container** panel is, and why it isn't there for storeys and spaces.

## 2026-12-07: Screenshot 02-05, moving stairs, OSArch Wiki

- Screenshot 02-05, Bonsai's **Update** button, captured. 0.9.0post1 is still the newest stable release, so it shows Get Extensions offering the update from an older one (0.8.5), installed in a throwaway profile. Part 1 now has 32 of its 33 screenshots; 06-05 is still to come.
- Chapter 16: a tip on moving a parametric stair with Blender's ++g++ and ++r++ ++z++ and snapping, and why editing its vertices doesn't last.
- Further resources: the OSArch Wiki and its Bonsai pages. The link to the AEC Open Data directory, broken when the wiki moved, is fixed.

## 2026-12-04: Part 8 · Extending Bonsai

- Chapters 43–47 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 5 screenshots, a Cycles render and two reference-project checkpoints, `43-scripted.ifc` and `46-render.ifc`. All eight parts are now written.
- New files in `project/`: the Chapter 43 scripts (a CSV report, a geometry check, the daylight script), the `DaylightCheck` IfcPatch recipe, and the render material library and scene script.
- New book tools in `scripts/`: `check_checkpoints.py`, which validates every checkpoint and checks what each chapter promises, and the screenshot capture helpers.
- New [errata](../appendices/upstream-errata.md) E-21 to E-23: SplitByBuildingStorey failing on Windows, window materials assigned to an occurrence instead of its type, and hidden spaces and types appearing in renders.
- Noted along the way: script changes bypass Bonsai's undo and panel caches; IfcPatch's command line overwrites the input without `-o`, and `IFCPATCH_RECIPE_DIR` hides the built-in recipes; IFC4 has no *PHYSICAL* reflectance method; External styles apply only in Material Preview and Rendered shading. The chapters cover them.
- The new checkpoint tests show that checkpoints 13 to 16 aren't schema-valid, because types exist there before their materials are complete; the counts are recorded as known.

## 2026-12-04: Part 7 · Coordination

- Chapters 37–42 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 9 screenshots and two reference-project checkpoints, `37-federated.ifc` and `38-validated.ifc`.
- New files in `project/`: the services consultant's model `disciplines/kmu-mep.ifc` and the script that made it, the clash sets, a BCF file with two coordination topics, and the tower generator `scripts/make_tower.py` for Chapter 42.
- New [errata](../appendices/upstream-errata.md) E-15 to E-20: the link georeferencing indicator with relative paths, **Load from Memory** changing the open model, Optimise producing invalid files, smart clash grouping needing scikit-learn, BCF viewpoints failing on grid axes and links, and **IFC (Geometry Only)** import stripping the open project.
- Fixed: checkpoints `34-structural.ifc` to `36-handover.ifc` defined the linear moment unit incorrectly (25 validation errors). They now use N·m/m. Chapter 38 starts from a model that validates without errors.
- Noted along the way: clash BCF export writes one file per clash set and leaves a clash camera and a reduced render resolution behind; migrating the reference model to IFC2X3 fails on 87 entities; turning off **Load Geometry** barely speeds up loading. The chapters cover them.

## 2026-12-04: Part 6 · Analysis and management

- Chapters 31–36 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 12 screenshots, a structural diagram and six reference-project checkpoints, from `31-quantities.ifc` to `36-handover.ifc`.
- New files in `project/`: the quantity summary, the cost CSV and XLSX export, the construction programme as Microsoft Project XML, the structural frame script `scripts/frame_b.py`, and the COBie export.
- New [errata](../appendices/upstream-errata.md) E-10 to E-14: the ODS cost export's summary formula, three faults in the structural tools, and the COBie 2.4 engine failing on models with spaces.
- Noted along the way: cost quantities assigned while a drawing is active miss the hidden elements; structural members can't be edited in Edit Mode, so Chapter 34 places them by script; Bonsai links no load case to an analysis model; Reset Animation leaves its date counter behind; COBie keys components by name. The chapters cover all of them.

## 2026-12-04: Part 5 · Documentation

- Chapters 26–30 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 21 screenshots and five reference-project checkpoints, from `26-drawings.ifc` to `30-schedules.ifc`. Drawing and sheet screenshots are the generated SVGs, rendered in Chrome.
- New files in `project/`: the office stylesheet `drawings/assets/kmu.css`, sheet layouts, and the schedule spreadsheets with their export settings.
- New [erratum](../appendices/upstream-errata.md) E-9: **Bulk Tag** with a stair arrow stops with an error.
- Noted along the way: floor coverings hide door swings in plans, so the reference plans exclude coverings; a white `.cut` fill in a stylesheet covers cut spaces unless they're styled separately; DXF export contains linework only. Chapters 26, 28 and 29 cover them.

## 2026-12-04: Part 4 · Data

- Chapters 20–25 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 20 screenshots and six reference-project checkpoints, from `20-types.ifc` to `25-validated.ifc`.
- New files in `project/`: a property set template, `templates/kmu-psets.ifc`, and the reference project's IDS, `ids/kmu-requirements.ids`, with the script that generates it. The final checkpoint passes every specification in it.
- Chapter 23 adds DIN 277-2 room-use codes live from the bSDD, so that section needs an internet connection.
- Noted along the way: the Bulk Property Editor defaults each new row's measure type to `IfcAbsorbedDoseMeasure` and includes the active element even when it isn't selected; a bSDD search with the IFC class filter on finds nothing in dictionaries that don't link their classes to IFC. Chapters 23–25 cover all three.

## 2026-12-04: Part 3 · Building elements

- Chapters 12–19 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 25 screenshots and eight reference-project checkpoints, from `12-walls.ifc` to `19-custom-elements.ifc`.
- Checkpoints 13–15 were rebuilt after testing found the Level 2 walls flipped outside the grid. The cause was editing a slab's materials while the traced walls were still selected: **Object Materials** applies edits to every selected element. Chapter 13 now warns about this.
- New [errata](../appendices/upstream-errata.md) E-7 and E-8: moving doors and the Door tool's placement differ from the official guide.
- A `V2-CANDIDATES.md` list in the repository collects material held back for a second, longer edition.

## 2026-12-04: Part 2 · Project setup

- Chapters 7–11 written and every step clicked through on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 8 screenshots.
- Five reference-project checkpoints added to `project/`, from `07-project-setup.ifc` to `11-libraries.ifc`, each checked with IfcOpenShell.
- Noted along the way: typing a storey elevation in Spatial Decomposition moves the storey but leaves the `Elevation` attribute empty, and the georeferencing panel starts with `EPSG:3857`. Chapters 8 and 10 cover both.

## 2026-12-04: Part 1 screenshots

- 31 of 33 Part 1 screenshots captured on Blender 5.2.5 and Bonsai 0.9.0post1 in a clean profile. Still to come: the Bonsai update button (02-05, needs a newer release to exist) and the first project in a web viewer (06-05).
- Capturing exposed places where the text, following the official docs, no longer matched the UI. Chapters 2–6 now describe what's actually on screen: the Object panel and its sub-panels, the `IfcTypeProduct` collection, the grouped toolbar, the Bookmark tab, the error panel, the `Products` default, and Bonsai's own handling of ++g++. See errata E-5 and E-6.

## 2026-12-04: screenshot placeholders

- 33 screenshot placeholders added across Part 1, each with a setup and framing brief. They show as dashed boxes until the images are captured.

## 2026-12-04: first edition begins

- Book structure, style guide and the full eight-part outline.
- Part 1 · Foundations written.
- [Upstream errata](../appendices/upstream-errata.md) started. These are places where the official documentation contradicts itself or is out of date.

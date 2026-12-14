# Reference

Every panel, button, setting and tool Bonsai 0.9.0post1 has, in the order you meet them on screen. The chapters teach Bonsai by doing, each using the panels its task needs; the Reference is where you look something up.

| Page | Covers |
| --- | --- |
| [Project Overview](project-overview.md) | The project as a whole: the file and its header, advanced loading, Git, the New Project Wizard; the spatial structure and grids; search, filters, colouring by property, select similar and groups; the project library, links, bSDD, the Explorer, classification systems, libraries, objectives, documents and property set templates; units, georeferencing and representation contexts; people, organisations, users, actors and applications |
| [Object Information](object-information.md) | The selected element: class, attributes, type, container, aggregates, nesting, property and quantity sets, classification, text and product assignments; groups, actors, library references, constraints, documents, the bulk property tools and the structural analysis panels |
| [Geometry and Materials](geometry-and-materials.md) | The selected element's placement, representations, representation items and utilities; vendor workarounds, presentation layers, openings, booleans, connections and space boundaries; arrays and the parametric stair, wall, window, door, railing and roof; its material; and the project's materials, styles and profiles |
| [Drawings and Documents](drawings-and-documents.md) | Sheets and what's on them; the drawing list, the active drawing's settings, element filters and drawing styles; schedules; and references |
| [Services and Systems](services-and-systems.md) | Distribution systems, ports and flow controls; zones and the zones an element is in; sun position and shadows; and the Radiance lighting exporter |
| [Structural Analysis](structural-analysis.md) | Analysis models; showing loads; load cases, load groups and activities; the load library; and the boundary condition library |
| [Costing and Scheduling](costing-and-scheduling.md) | The status filter; quantity take-off; resources; cost schedules and cost items, their quantities, rates, classifications and types, and the 5D tools; work plans, work schedules and tasks, task inputs and outputs, 4D animation and snapshots, work calendars, the animation colour scheme and the 4D tools |
| [Facility Management](facility-management.md) | Exporting asset spreadsheets such as COBie, and merging them; Brick projects for building automation: project info, namespaces, creating entities, browsing and relating them, and linking them to IFC elements |
| [Quality and Coordination](quality-and-coordination.md) | Purging and merging data, IDS checks, comparing versions, IfcPatch recipes and the debug tools; clash sets, results and smart grouping; BCF topics, metadata and comments; spreadsheet export and import, CityJSON and the web UI; and the Sandbox: section cutaways, clip boxes, quick favourites and the rest |
| [Toolbar tools](toolbar-tools.md) | Bonsai's tools in the Viewport's toolbar, each with nothing selected and with elements selected: the element tools for walls, slabs, beams, doors and ducts, profile and axis editing, coverings and their header commands, annotation, Explore, spaces and structure |
| [Viewport panels and menus](viewport-panels-and-menus.md) | What Bonsai adds to Blender's File, Import, Add and Object menus; the IFC mode drop-down and Add Item; Bonsai Decorators and Bonsai Snap Target; the Type Manager and type menu; and the version in the status bar |
| [Preferences](preferences.md) | Bonsai's add-on preferences: the interface, command paths, model, colour, folder and drawing settings, autosave and bSDD, and the extras |
| [Operator index](operator-index.md) | Every command Bonsai has, grouped by module, with the identifier scripts use, such as `bim.validate_ifc_file` |

## Reading an entry

Each panel has its own heading, in Bonsai's order: tab, sub-tab, panel, then any panels nested inside it.

1. **Where it is.** Under the heading, the panel's path, as in *Project Overview › Spatial › Spatial Decomposition*, and whether it starts closed. *Described in* links to the chapters that teach it.
2. **What it does.** A screenshot of the panel, taken from the KMU reference building, with numbered callouts and a table saying what each numbered control does. A panel that changes with what's selected or open gets a screenshot for each state.
3. **Buttons and settings.** A folded box at the end of the entry. Open it for every command the panel can show, with Bonsai's tooltip and the operator behind it; every field, tick box and drop-down, with its choices or default; and the labels and messages the panel shows in different states. A … stands for a value filled in at run time.

A panel shows only the controls that apply at the moment, so the folded lists hold more than any one screenshot shows. The screenshots show each panel in one typical state, usually with the reference model open; they don't show every state a panel can be in. Some states that need a live connection or a particular selection, such as a loaded bSDD dictionary or the Clip Box's settings, are described in the lists and the chapters rather than pictured.

The toolbar tools, Bonsai's additions to the Viewport and Blender's menus, and Bonsai's preferences have pages of their own, in the same form.

## Where it comes from

The text and screenshots are written for this book and checked against the Bonsai 0.9.0post1 source. Every screenshot is taken by script ([Chapter 47](../part-8-extending/47-automating-the-book.md)), so they can be retaken whenever Bonsai changes.

The paths, chapter links and folded lists are generated from Bonsai's source by `scripts/reference/inventory.py` and `scripts/reference/build_reference.py`, so they can't drift from the software, and they're rebuilt for each release. If a new release adds a panel, the build reports it until the panel has an entry here. Labels and tooltips in the lists are Bonsai's own, in Bonsai's spelling. Because they're quoted from Bonsai's source, the generated lists and the [Operator index](operator-index.md) are licensed GPL-3.0-or-later, like Bonsai; the rest of these pages is under the book's own licence.

A static reading of the source can't see everything: a few controls are built at run time from data, and a few tooltips are written by code rather than as text. Their lists say less, and the screenshot and the chapters say more.

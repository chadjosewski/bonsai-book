---
shots:
- id: 05-01
  file: ../images/05-01-the-five-areas-of-the-bonsai-interface.png
  kind: ui
  size: [1920, 1027]
  status: recipe
  checkpoint: 09-project-setup
  crop: [0, 0, 3840, 2054]
  wait: 5
  annotate:
    items:
    - box: [0, 0, 1919, 18]
      width: 3
    - box: [1, 19, 340, 1008]
      width: 3
    - box: [343, 19, 1611, 1008]
      width: 3
    - box: [1614, 19, 1919, 1008]
      width: 3
    - box: [0, 1010, 1919, 1026]
      width: 3
    - badge: '1'
      at: [192, 10]
      r: 15
    - badge: '2'
      at: [170, 790]
      r: 20
    - badge: '3'
      at: [975, 900]
      r: 20
    - badge: '4'
      at: [1765, 915]
      r: 20
    - badge: '5'
      at: [975, 1018]
      r: 15
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        C.restore_panels()
        C.tab("PROJECT")
        C.properties_width(610)
        C.pscroll(-3000)
        C.view((6, 5, 2), azimuth=33, elevation=35, distance=21, overlays=True)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 05-02
  file: ../images/05-02-file-new-ifc-project-submenu.png
  kind: ui
  size: [1136, 520]
  status: recipe
  checkpoint: 09-project-setup
  crop: [272, 290, 840, 550]
  wait: 2
  teardown: C.close_popups()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    C.popup("TOPBAR_MT_file", 500, 1700)   # File menu, with New IFC Project's submenu open
- id: 05-04
  file: ../images/05-04-properties-tab-bar.png
  kind: ui
  size: [655, 156]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3296, 92, 3767, 160]
  annotate:
    pad: [0, 0, 0, 62]
    items:
    - badge: '1'
      at: [40, 125]
      r: 19
    - badge: '2'
      at: [97, 125]
      r: 19
    - badge: '3'
      at: [154, 125]
      r: 19
    - badge: '4'
      at: [211, 125]
      r: 19
    - badge: '5'
      at: [268, 125]
      r: 19
    - badge: '6'
      at: [325, 125]
      r: 19
    - badge: '7'
      at: [382, 125]
      r: 19
    - badge: '8'
      at: [439, 125]
      r: 19
    - badge: '9'
      at: [496, 125]
      r: 19
    - badge: '10'
      at: [553, 125]
      r: 19
    - badge: '11'
      at: [610, 125]
      r: 19
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
- id: 05-05
  file: ../images/05-05-outliner-after-opening-an-ifc.png
  kind: ui
  size: [1170, 760]
  status: recipe
  checkpoint: 09-project-setup
  crop: [0, 39, 585, 419]
  wait: 5
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        C.restore_panels()
        C.properties_width(610)
        win, screen = C._ws()
        outliner = C._area("OUTLINER")
        with bpy.context.temp_override(window=win, area=outliner, region=C._region(outliner)):
            for _ in range(4):
                bpy.ops.outliner.show_one_level(open=False)
            bpy.ops.outliner.show_one_level()
            bpy.ops.outliner.show_one_level()
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 05-06
  file: ../images/05-06-bonsai-tools-in-the-viewport-toolbar.png
  kind: ui
  size: [929, 2291]
  status: recipe
  checkpoint: 09-project-setup
  crop: [683, 86, 764, 1182]
  annotate:
    pad: [0, 0, 760, 0]
    items:
    - line: [185, 81, 185, 725]
      colour: [150, 155, 165]
      width: 3
    - text: 'Blender: select, cursor,

        move, rotate, scale, transform'
      at: [212, 368]
      size: 28
    - note: Explore
      sub: ''
      at: [212, 783]
      line: [150, 805, 200, 805]
      size: 34
      sub_size: 28
    - note: Wall
      sub: Railing, Covering
      at: [212, 906]
      line: [150, 928, 200, 928]
      size: 34
      sub_size: 28
    - note: Slab
      sub: Roof, Stair Flight, Ramp Flight
      at: [212, 1011]
      line: [150, 1033, 200, 1033]
      size: 34
      sub_size: 28
    - note: Door
      sub: Window
      at: [212, 1115]
      line: [150, 1137, 200, 1137]
      size: 34
      sub_size: 28
    - note: Column
      sub: Beam, Member, Plate, Footing, Pile
      at: [212, 1220]
      line: [150, 1242, 200, 1242]
      size: 34
      sub_size: 28
    - note: Furniture
      sub: Sanitary, Light, Appliance, Geographic
      at: [212, 1324]
      line: [150, 1346, 200, 1346]
      size: 34
      sub_size: 28
    - note: Duct
      sub: Pipe, Cable Carrier, Cable
      at: [212, 1429]
      line: [150, 1451, 200, 1451]
      size: 34
      sub_size: 28
    - note: Multi Object
      sub: any IFC class
      at: [212, 1532]
      line: [150, 1554, 200, 1554]
      size: 34
      sub_size: 28
    - note: Annotation
      sub: ''
      at: [212, 1649]
      line: [150, 1671, 200, 1671]
      size: 34
      sub_size: 28
    - note: Spatial
      sub: ''
      at: [212, 1753]
      line: [150, 1775, 200, 1775]
      size: 34
      sub_size: 28
    - note: Structural
      sub: ''
      at: [212, 1858]
      line: [150, 1880, 200, 1880]
      size: 34
      sub_size: 28
    - note: Measure
      sub: ''
      at: [212, 2067]
      line: [150, 2089, 200, 2089]
      size: 34
      sub_size: 28
  setup: |
    C.restore_panels()
- id: 05-08c
  file: ../images/05-08c-status-bar-with-scene-statistics.png
  kind: ui
  size: [2280, 74]
  status: recipe
  checkpoint: 09-project-setup
  crop: [2700, 2017, 3840, 2054]
  wait: 5
  teardown: 'bpy.context.preferences.view.show_statusbar_stats = False   # a preference: don''t let it be saved'
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        bpy.context.preferences.view.show_statusbar_stats = True
        door = by_name("IfcDoor", "Haustuer")
        for name in ("EG-Fenster-1", "EG-Fenster-2", "EG-Fenster-3", "EG-Fenster-4"):
            by_name("IfcWindow", name).select_set(True)
        door.select_set(True)
        bpy.context.view_layer.objects.active = door
        C.restore_panels()
        C.properties_width(610)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 05-03
  file: ../images/05-03-open-ifc-project-file-browser.png
  kind: ui
  size: [1228, 902]
  status: manual
- id: 05-07
  file: ../images/05-08-ifc-mode-menu.png
  kind: ui
  size: [780, 292]
  status: manual
- id: 05-08a
  file: ../images/05-08-bonsai-decorators.png
  kind: ui
  size: [878, 684]
  status: manual
- id: 05-08b
  file: ../images/05-08-bonsai-snap-target.png
  kind: ui
  size: [642, 626]
  status: manual
- id: 05-09
  file: ../images/05-09-right-click-ifc-description.png
  kind: ui
  size: [752, 614]
  status: manual
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [3 · Your first ten minutes in Blender and Bonsai](../../v1-5-part-01/003.md) · [8 · The workspace, snapping and CAD navigation](../../v1-5-part-01/008.md).

# 5. The Bonsai interface

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

This chapter is a map of the screen. It names every part of the interface that Bonsai adds or changes, says where to find it and what it's for, and points to the chapter that uses it in depth. Later instructions like *Properties › Object Information › Property Sets* will then make sense straight away.

You don't need to memorise it. Read it once, then come back when you're lost.

!!! tip "Every tool and button"
    This chapter is the overview. For every panel, tool, button and setting in the interface, with a screenshot of each, see the [Reference](../../reference/index.md) at the back of the book.

## Five areas

With Bonsai installed, Blender's screen has five main areas:

| # | Area | What it's for |
| --- | --- | --- |
| 1 | **Topbar** (very top) | Menus for opening, saving and importing IFC files, and the workspace tabs |
| 2 | **Outliner** | A list of the objects loaded into the scene, grouped into collections |
| 3 | **3D Viewport** (centre) | The model in 3D. You select, view and edit here |
| 4 | **Properties** | All the IFC data: about the project, and about whatever is selected |
| 5 | **Status Bar** (very bottom) | Hints for the active tool, scene statistics and version numbers |

![Screenshot 05-01 · The five areas of the Bonsai interface, numbered as in the table](../images/05-01-the-five-areas-of-the-bonsai-interface.png)

The rest of this chapter takes the areas in that order, then covers the menus Bonsai adds elsewhere, the warnings it can show, and how to change the layout.

## Workspaces

The tabs in the middle of the Topbar are **workspaces**: saved arrangements of the five areas. Bonsai's layout is stored in the **BIM** workspace. Blender's own workspaces, such as Layout, Modeling and Shading, are still there and still work, but they weren't designed with IFC in mind.

If your panels ever end up in a mess, click **BIM** to get the standard arrangement back.

!!! tip
    If your screen is narrow, the workspace tabs may not all fit. Scroll the mouse wheel over them, or drag with the middle mouse button, to see the rest.

## The Topbar's File menu

Bonsai adds a block of IFC items to the top of **File**, and more items to **File › Import** and **File › Export**. The same block appears when you right-click the File menu's title.

![Screenshot 05-02 · File › New IFC Project submenu](../images/05-02-file-new-ifc-project-submenu.png){ width="550" }

### The IFC items at the top of File

| Item | What it does |
| --- | --- |
| **New IFC Project** ▸ | A submenu of ways to start a new project, described below |
| **Open IFC Project** | Opens a `.ifc`, `.ifczip` or `.ifcxml` file for viewing and editing. It clears the current Blender session first |
| **Open Recent IFC Project** ▸ | The IFC files you opened most recently. A file that no longer exists at its saved location is greyed out. **Clear Recent IFC Projects List**, at the bottom, empties the list. If you haven't opened anything yet, it says *No Recent IFC Projects* |
| **Save IFC Project** | Writes your changes to the open `.ifc` file. If the project has never been saved, it asks for a file name first |
| **Save IFC Project As…** | Asks for a file name and writes the project there |
| **Revert IFC Project** | Throws away all unsaved changes and reloads the file from disk in a fresh session |

The **New IFC Project** submenu has five entries:

| Entry | What you get |
| --- | --- |
| **New Metric (m) Project** | An empty IFC4 project with metres as the length unit, and one site, building and storey |
| **New Metric (mm) Project** | The same, with millimetres |
| **New Imperial (ft) Project** | The same, with feet |
| **New Demo Project** | An IFC4 project in millimetres, started from Bonsai's demo template, which comes with ready-made types to model with |
| **New Project Wizard** | Starts a fresh session and opens *Project Overview › New Project Wizard*, where you choose the schema, units and template yourself |

[Chapter 8](../08-first-project.md) starts a project from the metric preset, and [Chapter 9](../../part-2-project-setup/09-schemas-units-templates/index.md) explains when to use the wizard instead.

### The Open IFC Project file browser

When you choose **Open IFC Project**, Blender's file browser has Bonsai's options in its right-hand sidebar. Three load options come first: **Enable Advanced Mode**, **Should Start Fresh Session** and **Import Without IFC Data**. [Chapter 7](../07-exploring-a-model/index.md#options-in-the-open-dialog) describes them. Below them are three extras:

- **IFC Header Specifications.** Click an IFC file once and Bonsai reads its header without opening it: the schema, the file's description (which names the model view), the name it was saved under and the date it was written. It's a quick way to check a file before committing to load it.
- **Upgrade to IFC4** or **Upgrade to IFC4X3.** If the highlighted `.ifc` file is in an older schema (IFC2X3 or IFC4), a button offers to upgrade it. It writes a *new* file next to the original, with `-IFC4` or `-IFC4X3` added to the name. The original isn't touched.
- **Use Relative Path.** Stores the path to the IFC relative to the `.blend` file, so you can move both together. It's only offered once the `.blend` file has been saved. Otherwise the sidebar says *Save the .blend file first to use relative paths for .ifc.*

![Screenshot 05-03 · The Open IFC Project file browser with an IFC2X3 file highlighted: its header, and Upgrade to IFC4](../images/05-03-open-ifc-project-file-browser.png){ width="614" }

### File › Import and File › Export

| Menu | Entry | What it brings in or writes out |
| --- | --- | --- |
| Import | **IFC (Geometry Only) (.ifc/.ifczip/.ifcxml)** | Shapes only, as plain Blender objects, with no IFC data behind them. See the warning below |
| Import | **Cost Schedule (.csv)** | A cost schedule from a spreadsheet. [Chapter 35](../../part-6-model-to-site/35-cost-schedules.md) |
| Import | **Work Schedule (.csv)** | A work schedule from a spreadsheet. [Chapter 36](../../part-6-model-to-site/36-work-schedules-4d/index.md) |
| Import | **P6 (.xml)** and **P6 (.xer)** | A schedule from Oracle Primavera P6 |
| Import | **Powerproject (.pp)** | A schedule from Elecosoft Powerproject |
| Import | **Microsoft Project (.xml)** | A schedule from Microsoft Project |
| Import | **Alignment (.csv)** | A horizontal and vertical alignment for roads and rail |
| Export | **P6 (.xml)** | The active work schedule, for Primavera P6 |
| Export | **Microsoft Project (.xml)** | The active work schedule, for Microsoft Project |

!!! warning "IFC (Geometry Only) isn't for modelling"
    **File › Import › IFC (Geometry Only)** loads shapes without the IFC data behind them, and adds them to whatever is already open. It's meant for visualisation artists. You can't edit the result as BIM, and saving won't write it back to IFC. To work on a model, use **Open IFC Project**.

### Blender's own File items

The rest of the File menu is Blender's: **New**, **Open…**, **Save**, **Save As…**, **Append**, **Link** and so on. They work on `.blend` files, not on your IFC model.

!!! warning "Use the items with IFC in their name"
    Blender's **Save** writes a `.blend` file, not your `.ifc`. Using Blender's **New** or **Open…** in the middle of IFC work can leave Blender out of step with the IFC. For IFC work, stick to the items with **IFC** in their name. [Chapter 8](../08-first-project.md#saving-ifc-vs-blend) explains why.

Two Blender hotkeys are taken over so they do the IFC thing:

| Hotkey | With Bonsai |
| --- | --- |
| ++ctrl+n++ | Opens a **New Project** menu: Open IFC Project, Open Recent IFC Project, the five New IFC Project entries, and Blender's own new-file templates (General, 2D Animation, Sculpting, VFX and Video Editing) |
| ++ctrl+s++ | **Save IFC Project** instead of Blender's Save |

## The Properties panel

The Properties panel is where Bonsai keeps nearly all BIM data. It has three levels:

1. **Tabs**, chosen by the row of icons along the top.
2. **Sub-tabs** within each tab, such as *Project Info* or *Spatial*. These are the large headers that run across the panel.
3. **Panels** within each sub-tab, such as *Spatial Decomposition* or *Grids*. Each can be expanded or collapsed by clicking its header, and some have panels of their own inside them.

Paths in this book read from the tab inwards. *Project Overview › Spatial › Grids* means: open the *Project Overview* tab, find the *Spatial* sub-tab, then the *Grids* panel. Where the sub-tab is obvious, the book leaves it out.

### The tab bar

![Screenshot 05-04 · The Properties tab icons, numbered left to right in table order](../images/05-04-properties-tab-bar.png){ width="327" }

| # | Tab | Holds |
| --- | --- | --- |
| 1 | **Project Overview** | Everything that applies to the whole project: the file, spatial structure, searching and grouping, libraries and classification, units and georeferencing, and the people involved |
| 2 | **Object Information** | The selected element: class, attributes, type, container, property sets, quantity sets, classification |
| 3 | **Geometry and Materials** | The selected element's placement and shape, its parametric settings, openings and connections, and the project's materials, styles and profiles |
| 4 | **Drawings and Documents** | Drawings, sheets, schedules and references |
| 5 | **Services and Systems** | Distribution systems and ports, zones, sun studies and lighting export |
| 6 | **Structural Analysis** | Structural analysis models, loads and boundary conditions |
| 7 | **Costing and Scheduling** | Status and phasing, quantity take-off, resources, cost schedules, work schedules and 4D animation |
| 8 | **Facility Management** | Handover data and Brickschema building-systems data |
| 9 | **Quality and Coordination** | Model checking and clean-up, clash detection, BCF issues, data exchange and experimental tools |
| 10 | **Bookmark** (star) | Panels you've bookmarked, gathered on one tab. See [Choosing which panels you see](#choosing-which-panels-you-see) |
| 11 | **Switch Tab** (arrows) | Not a tab: jumps back to the tab you used before |

Under the icons is a **drop-down list** with the same tabs by name, which is easier to read when you're learning. It has one extra entry at the bottom, **Blender Properties**, which hides Bonsai's tabs and shows Blender's standard Properties panels (render, output, scene, world, object, modifiers, materials and so on). You'll rarely need it. Pick a Bonsai tab to come back.

Without a project open, only *Project Overview*, *Facility Management*, *Quality and Coordination* and *Blender Properties* can be chosen. The others need IFC data to show, and Bonsai says so if you try.

!!! tip
    ++ctrl+tab++ with the pointer over the Properties panel does the same as **Switch Tab**: it flips between the two tabs you used last. It saves a lot of clicking when you move between *Object Information* and *Geometry and Materials*.

The sections below list every sub-tab and panel in the order Bonsai shows them. Panels in brackets sit inside the one before them. Some panels only appear when they have something to show: the *Window* panel, for example, only appears when a window is selected.

### Project Overview

| Sub-tab | Panels | What it's for |
| --- | --- | --- |
| **New Project Wizard** | New Project Wizard | Setting up a new project step by step. Only shown when no project is open |
| **Project Info** | Current Project; Git (Git History) | The open file: its name, schema, model view, author, organisation and save date, and the button to load a different file. Git tracks versions of the file. [Chapter 71](../../part-10-coordination-in-practice/71-git-and-revisions.md) |
| **Spatial** | Spatial Decomposition; Grids | The spatial tree (site, building, storeys, spaces) and the elements in each, and the project's grids. Chapters [8](../../part-2-project-setup/10-spatial-structure/index.md) and [9](../../part-2-project-setup/11-grids-and-levels.md) |
| **Grouping and Filtering** | Search; Filter Selection; Colour By Property; Select Similar; Groups (Group Property Sets, Group Quantity Sets) | Finding and selecting elements by their data, colouring the model by a property, and keeping named groups. [Chapter 27](../../part-4-data/27-bulk-editing.md) |
| **Project Setup** | Project Library; Links; buildingSMART Data Dictionary; Explorer; Classifications; Libraries; Constraints; Documents; Property Set Templates | Things the project draws on: type libraries, linked models, classification systems, external libraries and documents, and custom property set definitions |
| **Geometry** | Units; Georeferencing (Blender Coordinates, World Coordinate System, True North, Georeferencing Calculator); Geometric Representation Contexts; Space Boundaries | Units, where the model sits on Earth, and the contexts that geometry is stored in. Chapters [7](../../part-2-project-setup/09-schemas-units-templates/index.md) and [10](../../part-2-project-setup/12-georeferencing.md) |
| **Stakeholders** | People; Organisations; Owner History; Actors; Applications | Who made the model and who is responsible for what |

### Object Information

These panels describe the **active object**: the one you clicked last, shown with a lighter outline in the Viewport.

| Sub-tab | Panels | What it's for |
| --- | --- | --- |
| **Object** | Class; Text; Object Attributes; Type (Type Attributes); Spatial Container; Aggregates (Linked Aggregates); Nest; Property Sets; Quantity Sets; Classification References; Product Assignments | The element's IFC class, its attributes, its type, the storey or space it's in, the parts it's made of or belongs to, and its data. [Chapter 7](../07-exploring-a-model/index.md) tours these |
| **Misc** | Bulk Property Editor (Bulk Rename Properties, Bulk Add / Edit Custom Properties, Bulk Remove Psets); Groups; Structural Member; Structural Connection; Structural Boundary Conditions; Connected Structural Members; Actor; Library References; Constraints; Documents | Editing data across many selected elements, and the element's links to groups, structural analysis, actors, libraries, constraints and documents |

### Geometry and Materials

| Sub-tab | Panels | What it's for |
| --- | --- | --- |
| **Placement** | Placement; Derived Coordinates | Where the element is and how it's oriented, and its coordinates worked out in other systems |
| **Representations** | Representations; Representation Items; Representation Utilities | The shapes stored for the element (body, axis, footprint and so on) and the pieces each is built from |
| **Geometric Relationships** | Vendor Workarounds; Space Boundary; Presentation Layers; Voids; Booleans; Connections; Space Boundaries | Openings, Boolean cuts, how elements join, the layers they're drawn on, and space boundaries |
| **Parametric Geometry** | Array; Stair; Wall; Sverchok; Window; Door; Railing; Roof; External Parametric Geometry | The settings that Bonsai's parametric elements are built from. Each panel shows only for its kind of element |
| **Object Materials** | Object Material (Material Set Item Property Sets) | The material, layer set, profile set or constituent set assigned to the element. [Chapter 24](../../part-4-data/24-materials-layers-profiles.md) |
| **Materials** | Materials (Material Property Sets, Material Classifications) | Every material in the project |
| **Styles** | Styles | Surface styles: colours and textures, and how they show in the Viewport |
| **Profiles** | Profiles (Profile Property Sets) | Every cross-section profile in the project, for beams, columns and the like |

### Drawings and Documents

| Sub-tab | Panels | What it's for |
| --- | --- | --- |
| **Sheets** | Sheets | Drawing sheets with title blocks. [Chapter 32](../../part-5-documentation/32-sheets-and-titleblocks.md) |
| **Drawings** | Drawings; Active Drawing (Element Filters, Drawing Underlay) | Plans, sections and elevations, and the settings of the one you're working on. [Chapter 29](../../part-5-documentation/29-drawings-and-views/index.md) |
| **Schedules** | Schedules | Tables such as door schedules, placed on sheets. [Chapter 33](../../part-5-documentation/33-schedules.md) |
| **References** | References | External documents placed on sheets |

### Services and Systems

| Sub-tab | Panels | What it's for |
| --- | --- | --- |
| **Services** | Systems; Ports; Port; Flow Controls | Distribution systems such as ducts and pipes, and the ports that connect their parts. [Chapter 38](../../part-6-model-to-site/38-services-and-systems/index.md) |
| **Zones** | Zones (Zone Property Sets, Zone Classifications); Active Object Zones | Groups of spaces, such as fire compartments or apartments. [Chapter 21](../../part-3-building-elements/21-spaces-and-zones/index.md) |
| **Solar Analysis** | Solar Access / Shadow | Sun position and shadow studies |
| **Lighting** | Radiance Exporter | Exporting the model for lighting simulation in Radiance |

### Structural Analysis

| Sub-tab | Panels | What it's for |
| --- | --- | --- |
| **Structural** | Structural Analysis Models; Show Loads; Structural Load Cases; Structural Loads; Boundary Conditions | Analytical models, load cases and combinations, and supports. [Chapter 37](../../part-6-model-to-site/37-structural-analysis.md) |

### Costing and Scheduling

| Sub-tab | Panels | What it's for |
| --- | --- | --- |
| **Status** | Status | Marking elements as new, existing, to be demolished and so on, and showing or hiding them by status |
| **Quantity Take-off** | Quantity Take-off; Manual Quantification; Simple Quantity Calculator; Parametric Cost Relationships | Calculating lengths, areas and volumes. [Chapter 34](../../part-6-model-to-site/34-quantity-takeoff.md) |
| **Resources** | Resources (Resource Quantity Sets, Resource Property Sets) | Labour, equipment and materials used to build |
| **Cost** | Cost Schedules (Cost Item Quantities, Cost Item Types, Cost Item Rates, Cost Item Classifications); 5D Tools | Cost plans and estimates. [Chapter 35](../../part-6-model-to-site/35-cost-schedules.md) |
| **Construction Scheduling** | Work Plans; Work Schedules (Task ICOM, Task Quantity Sets, Work Schedule Property Sets, Animation Tools); Work Calendars; Animation Color Scheme; 4D Tools | Construction programmes and 4D animation. [Chapter 36](../../part-6-model-to-site/36-work-schedules-4d/index.md) |

### Facility Management

| Sub-tab | Panels | What it's for |
| --- | --- | --- |
| **Handover** | Facility Management | Producing handover data, such as COBie, for the building's operators. [Chapter 39](../../part-6-model-to-site/39-facility-management/index.md) |
| **Operations** | Brickschema Project (Project Info, Namespaces, Create Entity, Viewport, Brickschema References) | Linking the model to Brickschema data about building systems and sensors |

### Quality and Coordination

| Sub-tab | Panels | What it's for |
| --- | --- | --- |
| **Quality Control** | Purge Data; IFC Tester; Diff; Patch; Debug | Removing unused data, checking the model against requirements (IDS), comparing two versions, running patch recipes, and low-level inspection. Chapters [26](../../part-4-data/28-ids-validation.md) and [67.1](../../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md) |
| **Clash Detection** | Clash Sets; Clash Manager (Smart Clash Manager) | Finding where elements collide. [Chapter 40](../../part-6-model-to-site/40-linking-and-coordinating/index.md) |
| **Collaboration** | BCF Project (BCF Metadata, BCF Comments); Spreadsheet Import/Export; CityJSON; Web UI | Issues exchanged as BCF, data round-tripped through spreadsheets, city models, and Bonsai's browser interface |
| **Sandbox** | Temporary Section Cutaways; Section Cutaways With Cappings; Miscellaneous; Quick Favorites Manager; cove.tool; Augin; Clip Box | Experimental and occasional tools: quick section cuts, clip boxes, and links to outside services |

## The Outliner

The Outliner lists the objects in Blender's scene as a tree of collections. When you open an IFC, Bonsai organises it by the spatial structure: under the project, each site, building, storey and the spaces get a collection of their own, holding the elements contained there. The collections sit side by side under the project rather than nested the way the spatial tree is, and the number beside each one counts its objects. A collection called **`IfcTypeProduct`** holds the construction types, and it's hidden in the Viewport by default.

Use the Outliner to:

- click an object to select it,
- toggle visibility with the eye icon,
- expand and collapse parts of the tree. ++alt++-click a triangle to expand or collapse all its children at once.

![Screenshot 05-05 · The Outliner after opening FZK-Haus](../images/05-05-outliner-after-opening-an-ifc.png){ width="584" }

Right-click an object in the Outliner and Bonsai adds two items to the bottom of the menu:

| Item | What it does |
| --- | --- |
| **IFC Delete** | Deletes the selected objects and removes their elements from the IFC properly. ++x++ and ++delete++ over the Outliner use it too |
| **IFC Paste BIM Objects** | Pastes objects copied with ++ctrl+c++. Pasted objects lose their IFC data (property sets, materials and so on), so to copy an element *with* its data, use **IFC Duplicate Objects** in the Viewport instead |

The Outliner shows Blender's view of the model. For the authoritative IFC hierarchy, with search and isolate tools, use *Project Overview › Spatial › Spatial Decomposition* (see [Chapter 7](../07-exploring-a-model/index.md)).

## The 3D Viewport

### The toolbar

Along the Viewport's left edge is a vertical **toolbar** (++t++ shows or hides it). With Bonsai installed, it holds BIM tools below Blender's own. Hover over any tool for a moment to see its name and description.

![Screenshot 05-06 · Bonsai's tools in the Viewport toolbar](../images/05-06-bonsai-tools-in-the-viewport-toolbar.png){ width="464" }

From the top, the toolbar holds:

**Blender's tools.** Select, Cursor, Move, Rotate, Scale and Transform. They still work on IFC elements, and Bonsai keeps the IFC placement in step when you move or rotate something. Don't use Scale on IFC elements: Bonsai warns that *Object scaling will be lost* (see [Warnings at the top of Properties](#warnings-at-the-top-of-properties)).

**Explore.** Select and inspect elements without the risk of moving them. Its header lists its hotkeys:

| Key | In the Explore tool |
| --- | --- |
| Right-click | **Query Object**: show the data of an element in a linked model |
| ++h++ | Hide the queried linked element. ++shift+h++ hides everything else, ++alt+h++ shows everything again |
| ++shift+w++ | **Walk Mode**: move through the model like a first-person game |
| ++shift+c++ | **Add Clipping Plane**: a temporary section cut |
| ++shift+f++ | **Flip Clipping Plane** |
| ++alt++ + middle mouse | **Set Orbit Center** |
| ++alt+c++ | **Enable Culling** or **Disable Culling** for linked models, which skips drawing small or distant objects so large models stay fast |
| ++shift+m++ | **Measure Tool**, with four types beside it: single distance, polyline, polyline area and face area. The **X** clears the measurement |
| ++shift+s++ | **Image Scaling Tool**: scale a reference image by picking two points and typing the real distance between them |

The header also has **Generate UV Map**, which adds texture coordinates to the selected mesh.

**Element tools.** These create elements from types. Most are groups: a small triangle in the icon's corner means you can hold the mouse button on it (or drag) to pick a related tool.

| Tool | Also in the group | Creates and edits |
| --- | --- | --- |
| **Wall** | **Railing**, **Covering** | Walls; handrails, guardrails and balustrades; ceilings, flooring, cladding, skirting and other coverings |
| **Slab** | **Roof**, **Stair Flight**, **Ramp Flight** | Floors, landings and base slabs; roofs; stairs; ramps |
| **Door** | **Window** | Doors, gates and trapdoors; windows, skylights and light domes |
| **Column** | **Beam**, **Member**, **Plate**, **Footing**, **Pile** | Columns and pilasters; beams, joists and lintels; braces, mullions, rafters, studs and other members; plates and curtain panels; footings and pile caps; piles |
| **Furniture** | **Sanitary Terminal**, **Light Fixture**, **Electric Appliance**, **Geographic Element** | Furniture; baths, sinks, toilets and other sanitary fittings; light fittings; appliances; terrain and vegetation |
| **Duct** | **Pipe**, **Cable Carrier**, **Cable** | Duct, pipe, cable tray and cable runs |

**Multi Object.** Create and edit an element of any IFC class, including classes that don't have a tool of their own.

**Annotation, Spatial and Structural.** Drawing annotation such as dimensions and text ([Chapter 30](../../part-5-documentation/30-annotation.md)); spaces and other spatial elements ([Chapter 21](../../part-3-building-elements/21-spaces-and-zones/index.md)); and structural analysis elements ([Chapter 37](../../part-6-model-to-site/37-structural-analysis.md)).

**Blender's tools again.** At the bottom are Blender's **Annotate** and **Measure** tools and the **Add** primitives. At UI scales above 1.0 the toolbar can be taller than the Viewport: scroll it with the mouse wheel to reach the bottom.

In Edit Mode, the toolbar changes to Blender's mesh-editing tools, and Bonsai adds a **CAD** tool for drawing-board operations such as fillet, mitre, offset, and trim or extend.

When a tool is active, its options appear in the **tool header**, the strip across the top of the Viewport, and its hotkeys appear in the Status Bar. Parts 2 and 3 cover the creation tools one by one.

### The Viewport header

The strip across the top of the Viewport also holds Blender's view controls, and Bonsai adds three things to it.

**IFC mode.** When a project is open, a drop-down with Bonsai's logo appears in the header. It sets how you interact with the active element:

| Mode | What it's for |
| --- | --- |
| **IFC Object Mode** | View and move elements as whole objects. Always available, and where you'll spend most of your time |
| **IFC Item Mode** | Split the element's shape into the pieces (representation items) it's built from, so you can view and change them one by one. Offered for most elements |
| **IFC Edit Mode** | Edit the shape directly. Offered instead of Item Mode for elements whose shape can be edited as a whole: profile-based elements such as extruded slabs, parametric roofs and railings, and space boundaries. In Item Mode, it's offered for the item you've selected |

While you're in IFC Edit Mode, a **Discard Changes** button sits beside it. It leaves Edit Mode without keeping your edits. ++tab++ steps from one mode to the next, and ++esc++ steps back out without saving ([Chapter 6](../06-blender-for-cad-users.md#where-bonsai-changes-blenders-keys)).

**Bonsai Decorators.** Click the **Overlays** drop-down (the two overlapping circles) and Bonsai adds a *Bonsai Decorators* section at the bottom. These are extra drawing aids, shown only in Object Mode:

| Toggle | What it draws |
| --- | --- |
| **Georeference** (with **Size**) | The project's coordinate systems and north arrow at the origin |
| **Aggregate** | Lines showing which parts make up an assembly |
| **Nest** | Lines showing which parts are nested in a host, such as a fitting's ports |
| **Wall Axis** | The reference line each wall is drawn along |
| **Slab Direction** | An arrow on the active slab or roof showing which way its local Y axis points |
| **Element Paths** | The chain of connected walls, or of connected duct and pipe segments, from the selected element |
| **System Decorations** | The flow through distribution systems |
| **Bounding Box Dimensions** | The X, Y and Z size of the selected element |
| **Cut Decorator** and **Fill Cut Decorator** | While a drawing is open, the line where its cutting plane slices through elements, and optionally a fill |
| **Enable Clipping** and **Show Caps** | Turns clip boxes on, and fills their cut faces. Greyed out until you've made a clip box |

**Bonsai Snap Target.** Click the **Snapping** drop-down (the magnet) and Bonsai adds its own snap settings. These apply to Bonsai's drawing tools, such as drawing a wall or slab, not to Blender's Move and Rotate:

| Setting | What it does |
| --- | --- |
| **Vertex**, **Edge**, **Edge Center**, **Edge Intersection**, **Face** | What the pointer snaps to |
| **Object**, **Polyline**, **Measure** (under *Bonsai Target Selection*) | What it snaps against: other objects, the line you're drawing, and measurements |
| **Use GPU Snapping** | Works out snaps to objects on the graphics card instead of the processor |

![Screenshot 05-07 · The IFC mode drop-down in the Viewport header, with a slab selected](../images/05-08-ifc-mode-menu.png){ width="390" }
![Screenshot 05-08a · Bonsai Decorators at the bottom of the Overlays drop-down](../images/05-08-bonsai-decorators.png){ width="439" }
![Screenshot 05-08b · Bonsai Snap Target at the bottom of the Snapping drop-down](../images/05-08-bonsai-snap-target.png){ width="321" }

At the top right of the Viewport are the **navigation gizmo**, the viewport shading buttons (wireframe, solid, material preview, rendered) and the **X-Ray** toggle. [Chapter 6](../06-blender-for-cad-users.md) covers navigation.

### The sidebar

Press ++n++ over the Viewport to open the **sidebar** on its right. Bonsai adds a **Bonsai** tab to it with one panel, *Architectural*, holding three space tools:

| Button | What it does |
| --- | --- |
| **Generate Space from Cursor** | Makes a space from the walls around the 3D cursor, cut at the height set in the Spatial tool. If an element is active, its position is used instead of the cursor, and if that element is a space, the space is reshaped rather than a new one made |
| **Generate Spaces From Walls** | Makes spaces from the selected walls. The active object must be a wall |
| **Toggle Space Visibility** | Switches spaces between wireframe and textured display |

[Chapter 21](../../part-3-building-elements/21-spaces-and-zones/index.md) uses them.

### Bonsai's additions to Blender's menus

Several Blender menus get IFC-aware versions of their commands. Use these instead of Blender's own on IFC elements, so that the IFC data stays correct.

| Where | Item | What it does |
| --- | --- | --- |
| **Object** menu and the Viewport right-click menu | **IFC Duplicate Objects** | Duplicates elements with all their IFC data. Also ++shift+d++ |
| | **IFC Delete** | Deletes elements and removes them from the IFC. Also ++x++ and ++delete++ |
| | **IFC Paste BIM Objects** | Pastes copied objects, without their IFC data. Also ++ctrl+v++ |
| | **IFC Set Origin** ▸ | Blender's Set Origin options, keeping the IFC placement in step |
| | **IFC Separate** ▸ | Blender's Separate options, keeping the IFC data in step |
| | **IFC Create Instance** | Places a new occurrence of the active element's type |
| **Mesh** menu in Edit Mode | **IFC Separate** ▸ | As above, from inside Edit Mode |
| **Add** menu (++shift+a++) | **IFC Element** | Adds a new element, type or other IFC object from a dialog |
| **Add › Image** | **IFC Reference Image** | Places an image, such as a scanned plan, in the IFC project |
| Viewport right-click menu, on a section or elevation symbol | **Go to Drawing** | Opens the drawing that the symbol stands for |

The [hotkeys appendix](../../appendices/hotkeys.md) lists every hotkey Bonsai changes, and [Chapter 6](../06-blender-for-cad-users.md) explains why it matters.

## The Status Bar

The Status Bar along the bottom shows:

- **On the left:** what the mouse buttons and keys will do right now, which changes with the active tool. Glance at it whenever you're unsure.
- **On the right:** Blender's version and, if enabled, **Scene Statistics** (right-click the bar to turn it on). Statistics such as *Objects 4/120* tell you how many objects are selected out of how many visible, which is a quick way to count doors or toilets.
- **Bonsai v…**: Bonsai's version. Click it to open **System Info**, which shows the version and system details that bug reports need and copies them to the clipboard.

![Screenshot 05-08c · Scene Statistics showing 5 of 96 objects selected](../images/05-08c-status-bar-with-scene-statistics.png){ width="1140" }

## Right-clicking a field

Right-click almost any field in Bonsai's panels and you get Blender's usual menu (copy, paste, reset to default and so on). For IFC attributes and properties, Bonsai adds:

| Item | What it does |
| --- | --- |
| **IFC Description** | Shows the IFC specification's description of that attribute or property, with a link to the online documentation where there is one. Only offered when a description exists, so custom properties usually don't have it |
| **Copy Attribute Name** | Copies the attribute's or property's IFC name, such as `LoadBearing`, to the clipboard |

Right-click a material name button and Bonsai adds **Rename Material**.

It's the quickest way to find out what a field means. Try it on any property in *Object Information › Property Sets*.

The values in the Property Sets panel are plain text until you click a set's pencil to edit it; the menu appears on the fields in edit mode.

![Screenshot 05-09 · Right-click on LoadBearing in Pset_WallCommon, being edited: IFC Description and Copy Attribute Name at the bottom](../images/05-09-right-click-ifc-description.png){ width="376" }

## Warnings at the top of Properties

Bonsai shows a red box at the top of the Properties panel, under the tab bar, when something needs your attention. You'll meet these sooner or later:

| Warning | What it means | What to do |
| --- | --- | --- |
| **Bonsai experienced an error :(** | A Bonsai command failed. | **Copy Error Message To Clipboard** for a bug report, **How Can I Fix This?** for the troubleshooting guide, and on Windows **View the console for full logs**. The **X** closes the box. [Chapter 2](../02-installation.md) covers reporting bugs |
| **Bonsai requires Blender to restart** | Bonsai was reinstalled or updated while Blender was running. | Save your work, then click **Restart Blender** |
| **Your model may be outdated** | You opened a saved `.blend` file with an IFC project in it. The `.blend` keeps its own copy of the model, which may not match the `.ifc` on disk. | The **?** explains. Reload the `.ifc` if in doubt. **X** dismisses it |
| **Geometry changes will be lost** | You entered or left Edit Mode with Blender's own controls rather than Bonsai's IFC mode, so Blender and the IFC disagree. | Switch modes with ++tab++ or the IFC mode drop-down |
| **Object scaling will be lost** | The active element has been scaled. IFC placements can't store scale, so it won't be saved. | Undo the scale, and change the element's size through its parameters or by editing its shape instead |
| **Opening Cuts Skipped** | When loading, some elements had too many openings to cut quickly, so they were left solid. | **Select Elements** to find them, **Apply Openings** to cut them now, or **X** to leave them solid |
| **Arrays With Missing Children** | An array in the file refers to copies that don't exist. | **Select Elements** to inspect them, or **X** to dismiss |

## Choosing which panels you see

Bonsai has far more panels than most projects need. You can hide the ones you don't use, and bookmark the ones you use most so they gather on the **Bookmark** tab.

The controls are in Bonsai's preferences: **Edit › Preferences › Add-ons › Bonsai** ([Chapter 2](../02-installation.md#extras) lists the rest). Bonsai 0.9.0post1 only shows them after you've ticked **Save non ifc data to metadata blend File** in the *Extras* section:

- The left list has one row per tab, with an eye icon to hide or show the whole tab.
- The right list has one row per panel in the selected tab, with an eye icon to hide or show it, and a star to bookmark it.
- **Reset UI Layout** shows everything again and clears the bookmarks. The lists stay empty until you click **Manage Tab Visibility** again.
- If the lists are empty, click **Manage Tab Visibility** to fill them.

!!! note
    Tying these lists to *Save non ifc data to metadata blend File* looks like a mistake in Bonsai 0.9.0post1 rather than a design choice. If a later release moves them, this section will be updated.

## Customising the layout

Every area can be resized, split or changed:

- Drag the border between two areas to resize them.
- Right-click a border for options to split or join areas.
- Click the editor-type icon at the top left of any area to turn it into a different kind of editor. For example, you can turn the Outliner into a second Properties panel, so you can see two tabs at once. Each Properties panel remembers its own tab.

The Topbar and Status Bar can't be customised. If a layout works well for you, keep it in a workspace tab of its own.

## Hotkeys depend on where the pointer is

!!! warning
    Blender's hotkeys are **context-sensitive**. A key does different things depending on which area the mouse pointer is over. ++numpad-7++ over the 3D Viewport switches to top view. Over a text field it types 7. Over the Outliner it does something else entirely. Before pressing a hotkey, check where your pointer is. Unless this book says otherwise, hotkeys assume the pointer is over the 3D Viewport.

Bonsai replaces several of Blender's standard hotkeys with IFC-aware versions, so that duplicating or deleting an element also updates the IFC data properly. The full list is in the [hotkeys appendix](../../appendices/hotkeys.md), and [Chapter 6](../06-blender-for-cad-users.md) explains why it matters.

For a guide to every tool and button in the interface, see the [Reference](../../reference/index.md) at the back of the book.

Next: [5.1 Snapping and viewport aids](1-snapping-and-viewport-aids.md), then [Blender essentials for CAD users](../06-blender-for-cad-users.md).

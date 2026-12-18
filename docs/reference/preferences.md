---
shots:
- id: pr-01
  file: images/pr-01-bonsai-add-on.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop:
  - 3227
  - 140
  - 3837
  - 2015
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.properties_width(760)
    import addon_utils
    win, screen = C._ws()
    area = max((a for a in screen.areas if a.type == "PROPERTIES"), key=lambda a: a.x)
    area.type = "PREFERENCES"
    bpy.context.preferences.active_section = "ADDONS"
    bpy.context.window_manager.addon_search = "Bonsai"
    addon_utils.modules(refresh=False)
    _pkg = tool.Blender.get_blender_addon_package_name()
    addon_utils.module_bl_info(addon_utils.addons_fake_modules[_pkg])["show_expanded"] = True
    import bonsai.bim.helper as H
    H._book_original = getattr(H, "_book_original", H.draw_expandable_panel)
    _n = bpy.app.driver_namespace.get("prefs_count", 0) + 1
    bpy.app.driver_namespace["prefs_count"] = _n
    def _panel(layout, context, label, ui_func, default_closed=True, *, panel_id="", _n=_n):
        H._book_original(layout, context, label, ui_func, default_closed=label != '',
                         panel_id=f"{panel_id or label}_book{_n}")
    H.draw_expandable_panel = _panel
  teardown: |
    import bonsai.bim.helper as H
    H.draw_expandable_panel = getattr(H, "_book_original", H.draw_expandable_panel)
    win, screen = C._ws()
    area = next(a for a in screen.areas if a.type == "PREFERENCES")
    area.type = "PROPERTIES"
    area.spaces[0].context = "SCENE"
    bpy.context.window_manager.addon_search = ""
- id: pr-02
  file: images/pr-02-interface.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop:
  - 3227
  - 430
  - 3837
  - 2015
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.properties_width(760)
    import addon_utils
    win, screen = C._ws()
    area = max((a for a in screen.areas if a.type == "PROPERTIES"), key=lambda a: a.x)
    area.type = "PREFERENCES"
    bpy.context.preferences.active_section = "ADDONS"
    bpy.context.window_manager.addon_search = "Bonsai"
    addon_utils.modules(refresh=False)
    _pkg = tool.Blender.get_blender_addon_package_name()
    addon_utils.module_bl_info(addon_utils.addons_fake_modules[_pkg])["show_expanded"] = True
    import bonsai.bim.helper as H
    H._book_original = getattr(H, "_book_original", H.draw_expandable_panel)
    _n = bpy.app.driver_namespace.get("prefs_count", 0) + 1
    bpy.app.driver_namespace["prefs_count"] = _n
    def _panel(layout, context, label, ui_func, default_closed=True, *, panel_id="", _n=_n):
        H._book_original(layout, context, label, ui_func, default_closed=label != 'Interface',
                         panel_id=f"{panel_id or label}_book{_n}")
    H.draw_expandable_panel = _panel
  teardown: |
    import bonsai.bim.helper as H
    H.draw_expandable_panel = getattr(H, "_book_original", H.draw_expandable_panel)
    win, screen = C._ws()
    area = next(a for a in screen.areas if a.type == "PREFERENCES")
    area.type = "PROPERTIES"
    area.spaces[0].context = "SCENE"
    bpy.context.window_manager.addon_search = ""
- id: pr-03
  file: images/pr-03-command-paths.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop:
  - 3227
  - 430
  - 3837
  - 2015
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.properties_width(760)
    import addon_utils
    win, screen = C._ws()
    area = max((a for a in screen.areas if a.type == "PROPERTIES"), key=lambda a: a.x)
    area.type = "PREFERENCES"
    bpy.context.preferences.active_section = "ADDONS"
    bpy.context.window_manager.addon_search = "Bonsai"
    addon_utils.modules(refresh=False)
    _pkg = tool.Blender.get_blender_addon_package_name()
    addon_utils.module_bl_info(addon_utils.addons_fake_modules[_pkg])["show_expanded"] = True
    import bonsai.bim.helper as H
    H._book_original = getattr(H, "_book_original", H.draw_expandable_panel)
    _n = bpy.app.driver_namespace.get("prefs_count", 0) + 1
    bpy.app.driver_namespace["prefs_count"] = _n
    def _panel(layout, context, label, ui_func, default_closed=True, *, panel_id="", _n=_n):
        H._book_original(layout, context, label, ui_func, default_closed=label != 'Command Paths',
                         panel_id=f"{panel_id or label}_book{_n}")
    H.draw_expandable_panel = _panel
  teardown: |
    import bonsai.bim.helper as H
    H.draw_expandable_panel = getattr(H, "_book_original", H.draw_expandable_panel)
    win, screen = C._ws()
    area = next(a for a in screen.areas if a.type == "PREFERENCES")
    area.type = "PROPERTIES"
    area.spaces[0].context = "SCENE"
    bpy.context.window_manager.addon_search = ""
- id: pr-04
  file: images/pr-04-model.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop:
  - 3227
  - 430
  - 3837
  - 2015
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.properties_width(760)
    import addon_utils
    win, screen = C._ws()
    area = max((a for a in screen.areas if a.type == "PROPERTIES"), key=lambda a: a.x)
    area.type = "PREFERENCES"
    bpy.context.preferences.active_section = "ADDONS"
    bpy.context.window_manager.addon_search = "Bonsai"
    addon_utils.modules(refresh=False)
    _pkg = tool.Blender.get_blender_addon_package_name()
    addon_utils.module_bl_info(addon_utils.addons_fake_modules[_pkg])["show_expanded"] = True
    import bonsai.bim.helper as H
    H._book_original = getattr(H, "_book_original", H.draw_expandable_panel)
    _n = bpy.app.driver_namespace.get("prefs_count", 0) + 1
    bpy.app.driver_namespace["prefs_count"] = _n
    def _panel(layout, context, label, ui_func, default_closed=True, *, panel_id="", _n=_n):
        H._book_original(layout, context, label, ui_func, default_closed=label != 'Model',
                         panel_id=f"{panel_id or label}_book{_n}")
    H.draw_expandable_panel = _panel
  teardown: |
    import bonsai.bim.helper as H
    H.draw_expandable_panel = getattr(H, "_book_original", H.draw_expandable_panel)
    win, screen = C._ws()
    area = next(a for a in screen.areas if a.type == "PREFERENCES")
    area.type = "PROPERTIES"
    area.spaces[0].context = "SCENE"
    bpy.context.window_manager.addon_search = ""
- id: pr-05
  file: images/pr-05-colors.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop:
  - 3227
  - 430
  - 3837
  - 2015
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.properties_width(760)
    import addon_utils
    win, screen = C._ws()
    area = max((a for a in screen.areas if a.type == "PROPERTIES"), key=lambda a: a.x)
    area.type = "PREFERENCES"
    bpy.context.preferences.active_section = "ADDONS"
    bpy.context.window_manager.addon_search = "Bonsai"
    addon_utils.modules(refresh=False)
    _pkg = tool.Blender.get_blender_addon_package_name()
    addon_utils.module_bl_info(addon_utils.addons_fake_modules[_pkg])["show_expanded"] = True
    import bonsai.bim.helper as H
    H._book_original = getattr(H, "_book_original", H.draw_expandable_panel)
    _n = bpy.app.driver_namespace.get("prefs_count", 0) + 1
    bpy.app.driver_namespace["prefs_count"] = _n
    def _panel(layout, context, label, ui_func, default_closed=True, *, panel_id="", _n=_n):
        H._book_original(layout, context, label, ui_func, default_closed=label != 'Colors',
                         panel_id=f"{panel_id or label}_book{_n}")
    H.draw_expandable_panel = _panel
  teardown: |
    import bonsai.bim.helper as H
    H.draw_expandable_panel = getattr(H, "_book_original", H.draw_expandable_panel)
    win, screen = C._ws()
    area = next(a for a in screen.areas if a.type == "PREFERENCES")
    area.type = "PROPERTIES"
    area.spaces[0].context = "SCENE"
    bpy.context.window_manager.addon_search = ""
- id: pr-06
  file: images/pr-06-directories.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop:
  - 3227
  - 430
  - 3837
  - 2015
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.properties_width(760)
    import addon_utils
    win, screen = C._ws()
    area = max((a for a in screen.areas if a.type == "PROPERTIES"), key=lambda a: a.x)
    area.type = "PREFERENCES"
    bpy.context.preferences.active_section = "ADDONS"
    bpy.context.window_manager.addon_search = "Bonsai"
    addon_utils.modules(refresh=False)
    _pkg = tool.Blender.get_blender_addon_package_name()
    addon_utils.module_bl_info(addon_utils.addons_fake_modules[_pkg])["show_expanded"] = True
    import bonsai.bim.helper as H
    H._book_original = getattr(H, "_book_original", H.draw_expandable_panel)
    _n = bpy.app.driver_namespace.get("prefs_count", 0) + 1
    bpy.app.driver_namespace["prefs_count"] = _n
    def _panel(layout, context, label, ui_func, default_closed=True, *, panel_id="", _n=_n):
        H._book_original(layout, context, label, ui_func, default_closed=label != 'Directories',
                         panel_id=f"{panel_id or label}_book{_n}")
    H.draw_expandable_panel = _panel
    import re
    _p = tool.Blender.get_addon_preferences()
    bpy.app.driver_namespace["prefs_dirs"] = {k: getattr(_p, k) for k in ("data_dir", "cache_dir")}
    for _k in ("data_dir", "cache_dir"):
        setattr(_p, _k, re.sub(r"(?i)^([a-z]:\\Users\\)[^\\]+", lambda m: m.group(1) + "you", getattr(_p, _k)))
  teardown: |
    _p = tool.Blender.get_addon_preferences()
    for _k, _v in bpy.app.driver_namespace.pop("prefs_dirs", {}).items():
        setattr(_p, _k, _v)
    import bonsai.bim.helper as H
    H.draw_expandable_panel = getattr(H, "_book_original", H.draw_expandable_panel)
    win, screen = C._ws()
    area = next(a for a in screen.areas if a.type == "PREFERENCES")
    area.type = "PROPERTIES"
    area.spaces[0].context = "SCENE"
    bpy.context.window_manager.addon_search = ""
- id: pr-07
  file: images/pr-07-drawing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop:
  - 3227
  - 430
  - 3837
  - 2015
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.properties_width(760)
    import addon_utils
    win, screen = C._ws()
    area = max((a for a in screen.areas if a.type == "PROPERTIES"), key=lambda a: a.x)
    area.type = "PREFERENCES"
    bpy.context.preferences.active_section = "ADDONS"
    bpy.context.window_manager.addon_search = "Bonsai"
    addon_utils.modules(refresh=False)
    _pkg = tool.Blender.get_blender_addon_package_name()
    addon_utils.module_bl_info(addon_utils.addons_fake_modules[_pkg])["show_expanded"] = True
    import bonsai.bim.helper as H
    H._book_original = getattr(H, "_book_original", H.draw_expandable_panel)
    _n = bpy.app.driver_namespace.get("prefs_count", 0) + 1
    bpy.app.driver_namespace["prefs_count"] = _n
    def _panel(layout, context, label, ui_func, default_closed=True, *, panel_id="", _n=_n):
        H._book_original(layout, context, label, ui_func, default_closed=label != 'Drawing',
                         panel_id=f"{panel_id or label}_book{_n}")
    H.draw_expandable_panel = _panel
  teardown: |
    import bonsai.bim.helper as H
    H.draw_expandable_panel = getattr(H, "_book_original", H.draw_expandable_panel)
    win, screen = C._ws()
    area = next(a for a in screen.areas if a.type == "PREFERENCES")
    area.type = "PROPERTIES"
    area.spaces[0].context = "SCENE"
    bpy.context.window_manager.addon_search = ""
- id: pr-08
  file: images/pr-08-other.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop:
  - 3227
  - 430
  - 3837
  - 2015
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.properties_width(760)
    import addon_utils
    win, screen = C._ws()
    area = max((a for a in screen.areas if a.type == "PROPERTIES"), key=lambda a: a.x)
    area.type = "PREFERENCES"
    bpy.context.preferences.active_section = "ADDONS"
    bpy.context.window_manager.addon_search = "Bonsai"
    addon_utils.modules(refresh=False)
    _pkg = tool.Blender.get_blender_addon_package_name()
    addon_utils.module_bl_info(addon_utils.addons_fake_modules[_pkg])["show_expanded"] = True
    import bonsai.bim.helper as H
    H._book_original = getattr(H, "_book_original", H.draw_expandable_panel)
    _n = bpy.app.driver_namespace.get("prefs_count", 0) + 1
    bpy.app.driver_namespace["prefs_count"] = _n
    def _panel(layout, context, label, ui_func, default_closed=True, *, panel_id="", _n=_n):
        H._book_original(layout, context, label, ui_func, default_closed=label != 'Other',
                         panel_id=f"{panel_id or label}_book{_n}")
    H.draw_expandable_panel = _panel
  teardown: |
    import bonsai.bim.helper as H
    H.draw_expandable_panel = getattr(H, "_book_original", H.draw_expandable_panel)
    win, screen = C._ws()
    area = next(a for a in screen.areas if a.type == "PREFERENCES")
    area.type = "PROPERTIES"
    area.spaces[0].context = "SCENE"
    bpy.context.window_manager.addon_search = ""
- id: pr-09
  file: images/pr-09-extras.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop:
  - 3227
  - 430
  - 3837
  - 2015
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.properties_width(760)
    import addon_utils
    win, screen = C._ws()
    area = max((a for a in screen.areas if a.type == "PROPERTIES"), key=lambda a: a.x)
    area.type = "PREFERENCES"
    bpy.context.preferences.active_section = "ADDONS"
    bpy.context.window_manager.addon_search = "Bonsai"
    addon_utils.modules(refresh=False)
    _pkg = tool.Blender.get_blender_addon_package_name()
    addon_utils.module_bl_info(addon_utils.addons_fake_modules[_pkg])["show_expanded"] = True
    import bonsai.bim.helper as H
    H._book_original = getattr(H, "_book_original", H.draw_expandable_panel)
    _n = bpy.app.driver_namespace.get("prefs_count", 0) + 1
    bpy.app.driver_namespace["prefs_count"] = _n
    def _panel(layout, context, label, ui_func, default_closed=True, *, panel_id="", _n=_n):
        H._book_original(layout, context, label, ui_func, default_closed=label != 'Extras',
                         panel_id=f"{panel_id or label}_book{_n}")
    H.draw_expandable_panel = _panel
  teardown: |
    import bonsai.bim.helper as H
    H.draw_expandable_panel = getattr(H, "_book_original", H.draw_expandable_panel)
    win, screen = C._ws()
    area = next(a for a in screen.areas if a.type == "PREFERENCES")
    area.type = "PROPERTIES"
    area.spaces[0].context = "SCENE"
    bpy.context.window_manager.addon_search = ""
---

# Preferences

Bonsai's own settings are in Blender's Preferences (**Edit › Preferences**), under **Add-ons**: search for *Bonsai* and open its entry. They're saved with Blender's preferences, so they apply to every project, unlike the settings in the Properties editor, which are saved with a project or a session. Below the links, the settings come in eight sections that open one at a time; each is shown open here.

![Screenshot pr-01 · Bonsai's entry in Preferences › Add-ons](images/pr-01-bonsai-add-on.png){ width="610" }

| Item | What it does |
| --- | --- |
| **Version** | The Bonsai you have installed, here 0.9.0-post1 |
| **Visit Homepage**, **Visit Documentation**, **Visit Wiki**, **Visit Community** | Open bonsaibim.org, docs.bonsaibim.org, the OSArch wiki and the OSArch community forum in your web browser |
| **Associate Bonsai with \*.ifc files** | Makes double-clicking an `.ifc` file open it in Blender with Bonsai (Windows and Linux; on a Mac the button is **Create Bonsai App to Open .ifc Files.**) |
| **Remove Bonsai \*.ifc association** | Undoes it |

## Interface

![Screenshot pr-02 · Interface](images/pr-02-interface.png){ width="610" }

| Setting | What it does |
| --- | --- |
| **Hide Empty Properties** | Leaves properties with no value out of property set panels. On by default |
| **Setup Workspace Layout for BIM** | Adds Bonsai's BIM workspace, with the layout this book uses. On by default |
| **Activate BIM Workspace on Startup** | Switches to that workspace when you open a project. On by default |
| **Always Show Toolbar In 3D Viewport** | Loads Bonsai's tools in the toolbar even before a project is open; off, they appear once one is. On by default |
| **Enable Snapping on Startup** | Starts each session with snapping on. On by default |
| **Play A Cha-Ching Sound When Project Costs Updates** | What it says: a till sound when a cost schedule's totals change. Off by default |
| **Draw Gizmos In 3D Viewport** | Shows the handles for dragging a door's, window's, stair's, railing's or roof's sizes while you edit it. **Gizmos Parameters** turns them on or off for each kind of element |

## Command Paths

The programs Bonsai runs for drawings, sheets and spreadsheets ([Chapter 32](../part-5-documentation/32-sheets-and-titleblocks.md)). Leave a field blank to use your system's default program for the file type.

![Screenshot pr-03 · Command Paths](images/pr-03-command-paths.png){ width="610" }

| Setting | What it does |
| --- | --- |
| **SVG to PDF Command** | A command that turns a sheet's SVG into a PDF when the sheet is created, such as Inkscape's. Blank: only the SVG is made |
| **SVG to DXF Command** | The same for DXF, usually through Inkscape and pstoedit |
| **SVG Command** | The program that opens drawings and sheets |
| **Layout SVG Command** | The program that opens a sheet's layout, before the sheet is created |
| **PDF Command** | The program that opens PDFs |
| **Spreadsheet Command** | The program that opens spreadsheets Bonsai makes, such as schedules |

Each command is written as a list of programs and their arguments, in which words such as `"svg"`, `"pdf"` or `"path"` stand for the files; hover over a field for an example.

## Model

![Screenshot pr-04 · Model](images/pr-04-model.png){ width="610" }

| Setting | What it does |
| --- | --- |
| **Occurrence Name Style** | How new elements are named: **By Class** (`IfcWall`), **By Type** (the type's name, such as `EW-340`), or **Custom**, which adds a field for a Python expression that makes the name |
| **Default Parameters** | The sizes a new door, window, stair, railing or roof starts with, one closed panel each |

## Colors

The colours of Bonsai's decorations in the Viewport: the lines and points drawn while you edit a profile or a path, and the [decorators](viewport-panels-and-menus.md#bonsai-decorators).

![Screenshot pr-05 · Colors](images/pr-05-colors.png){ width="610" }

| Setting | What it does |
| --- | --- |
| **Decorations Color** | General decorations, such as dimensions |
| **Selected Elements Color**, **Not Selected Elements Color** | Selected and unselected points and lines while editing |
| **Special Elements Color** | Geometry that's derived, parametric or invisible |
| **Warning Elements Color** | Warnings and problems |
| **Background Elements Color** | Overlays drawn behind |
| **Clip Box** | **Clip Box Caps Color**: the fill of a [clip box](quality-and-coordination.md#clip-box)'s cut faces |

## Directories

![Screenshot pr-06 · Directories, with the Windows user name shown as "you"](images/pr-06-directories.png){ width="610" }

| Setting | What it does |
| --- | --- |
| **Data Directory** | Where Bonsai keeps its own data, such as templates and libraries. In your user folder by default |
| **Cache Directory** | Where it keeps files it can make again |
| **Temporary Directory** | Where it writes temporary files. Blank: the system's |

## Drawing

Where drawing files go and how drawings look, for projects that don't set their own ([Chapter 29](../part-5-documentation/29-drawings-and-views/index.md)). The folders and files are relative to the IFC file's folder.

![Screenshot pr-07 · Drawing](images/pr-07-drawing.png){ width="610" }

| Setting | What it does |
| --- | --- |
| **Default Psets Directory** | Property set templates ([Chapter 25](../part-4-data/25-property-sets/index.md)) |
| **Default Sheets Directory**, **Layouts**, **Titleblocks**, **Drawings** | Where sheets, their layouts, title blocks and drawings are saved |
| **Default Stylesheet**, **Default Stylesheet for Schedules** | The CSS files that style drawings and schedules |
| **Default Markers**, **Symbols**, **Patterns** | The SVG files of arrowheads, symbols and hatch patterns |
| **Default Shading Styles**, **Default Shading Style** | The file of shading styles, and the one used unless a drawing picks another |
| **Drawing Font**, **Font Scale Factor** | The font of text in drawings, and how its size relates to the text's size in the model |
| **Imperial Precision** | The smallest fraction of an inch shown in imperial dimensions |
| Tolerance | How close a point must be to count when selecting objects |
| **Classes to Wireframe** | Classes drawn as wireframe when a model is loaded |
| **Classes that are not cut** | Classes the cut decorator ignores |

## Other

![Screenshot pr-08 · Other](images/pr-08-other.png){ width="610" }

| Setting | What it does |
| --- | --- |
| **Non-Openings Opacity** | While you edit an opening, how visible everything else is: 0 hides it, 100 leaves it as it is |
| **Disable Undo When Saving** | Faster saving, at the cost of the undo history |
| **Enable IFC Autosave Timer** | Every so many minutes either asks you to save or saves a backup copy, `filename_autosaved.ifc`. Turned on, it shows **Autosave Interval (Minutes)**, 10 by default, and **Autosave Mode** |
| **Stream Data From IFC-SPF** | Reads large files without loading them all into memory. For advanced users |
| **Load Preview / Inactive / Test Dictionaries** | Which bSDD dictionaries besides the active ones to offer ([Chapter 26](../part-4-data/26-classification-and-bsdd.md)) |
| **bSDD API Base URL** | The bSDD service to use |

## Extras

Features still being tried out.

![Screenshot pr-09 · Extras](images/pr-09-extras.png){ width="610" }

| Setting | What it does |
| --- | --- |
| **Container hide/show/isolate** | Adds buttons to hide, show and isolate a storey or other container in the Spatial Decomposition list |
| **NEW Filter mode** | Lets search filters be chained with set operations: add, subtract and intersect. The **?** button opens the forum discussion about it |
| **Save non ifc data to metadata blend File** | Saves the window layout and settings in a `.blend` file next to the IFC file, opened with it. Turned on, it shows the file's suffix, and lets you choose which Bonsai tabs and panels to show |
| **Decorator Font Scale** | The size of text in Viewport decorations |

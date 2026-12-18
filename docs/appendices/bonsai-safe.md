# Bonsai Safe: a Blender layout for IFC work

--8<-- "tested-on.md"

[Chapter 6](../part-1-foundations/06-blender-for-cad-users.md#blender-features-to-avoid-in-a-bonsai-model) lists the Blender features that don't belong in a Bonsai model, and Bonsai replaces some of their hotkeys. Blender's menus and toolbar still offer the rest. **Bonsai Safe** is a Blender *application template*, written by the author of this book, that hides or guards those tools while you work on an IFC model.

An application template is a separate start-up setup for Blender. Your normal Blender setup isn't touched: you choose Bonsai Safe when you want it, and **File › New › General** takes you back to ordinary Blender.

[Download bonsai_safe.zip](../downloads/bonsai_safe.zip){ .md-button }

Needs Blender 5.2 LTS (also tested on 5.1) with Bonsai 0.9.x installed and enabled.

## Install it

### From inside Blender

1. Download `bonsai_safe.zip`. Don't unzip it.
2. In Blender, click the **Blender logo** at the left end of the Topbar and choose **Install Application Template…**.
3. Pick `bonsai_safe.zip` and click **Install Application Template**.
4. Start it with **File › New › Bonsai Safe**, or pick **Bonsai Safe** on the splash screen.

The template has no preferences of its own. It uses your normal Blender preferences, so Bonsai stays installed and enabled.

### By hand

Unzip `bonsai_safe.zip` and copy the `bonsai_safe` folder into Blender's folder for your own application templates, creating `bl_app_templates_user` if it isn't there:

| System | Folder |
| --- | --- |
| Windows | `%APPDATA%\Blender Foundation\Blender\5.2\scripts\startup\bl_app_templates_user\` |
| macOS | `~/Library/Application Support/Blender/5.2/scripts/startup/bl_app_templates_user/` |
| Linux | `~/.config/blender/5.2/scripts/startup/bl_app_templates_user/` |

The result should be:

```text
bl_app_templates_user/
└── bonsai_safe/
    ├── __init__.py
    ├── startup.blend
    ├── README.md
    └── tools/
        └── build_and_test.py
```

Restart Blender, then choose **File › New › Bonsai Safe**.

### Start Blender straight into it

From a command line:

```bash
# Windows
"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --app-template bonsai_safe

# macOS
/Applications/Blender.app/Contents/MacOS/Blender --app-template bonsai_safe

# Linux
blender --app-template bonsai_safe
```

On Windows, put the same command in the **Target** box of a desktop shortcut for a one-click *Blender (Bonsai Safe)* launcher. To have Blender open in the template every time, switch to it and save your preferences (**Edit › Preferences › ☰ › Save Preferences**).

### Check that it works

Open or create a Bonsai project, select an IFC element such as a wall, and go through this list:

- [ ] **Object menu:** Apply, Mirror, Parent and Modifiers are gone, and **IFC Join** and **IFC Duplicate Linked** are where Join and Duplicate Linked were.
- [ ] **Toolbar, Object Mode:** no Scale, Scale Cage or Transform tool. Press ++tab++, and Scale is there in Edit Mode.
- [ ] **Hotkeys:** ++s++ and ++ctrl+a++ show a warning in the status bar instead of running.
- [ ] **Plain objects:** with a non-IFC object selected, ++s++, ++ctrl+a++ and the full Object menu work as normal.
- [ ] **Edit Mode warning:** entering Edit Mode on the wall from the mode drop-down (not ++tab++) shows a red warning in the Viewport header.
- [ ] **IFC Item mode:** switching to Bonsai's IFC Item mode doesn't show that warning.
- [ ] **Modifier warning:** after adding a modifier to an IFC element, the header shows *1 IFC object(s) with modifiers*. Clicking it selects the element.
- [ ] **Workspaces:** the tabs are Layout, Modeling, Shading, Rendering, Compositing and Scripting only.

If an item fails, note which one, with your exact Blender version (**Help › About**) and Bonsai version (**Edit › Preferences › Add-ons › Bonsai**), and report it.

## What it changes

The menu and hotkey guards act only when an **IFC element** is selected or active; with a plain Blender object, such as a context model or a render prop, menus and keys behave exactly as usual. The toolbar is different: while you're in Bonsai Safe, its Object Mode tools are removed whatever is selected ([below](#hidden-tools-and-guarded-keys)).

### Replaced menu items

| Blender's item | Becomes |
| --- | --- |
| *Object › Join*, and Join in the right-click menu | **IFC Join**, the same as ++ctrl+j++ |
| *Object › Duplicate Linked* | **IFC Duplicate Linked**, the same as ++alt+d++: it makes the linked copy and starts moving it, so move the mouse (or type a distance) and click to place it. Right-click or ++esc++ leaves the copy exactly on top of the original, where it would be counted twice; move it or delete it |

### Hidden menu items

| Menu | Items hidden | Why |
| --- | --- | --- |
| **Object** | Set Origin, Mirror, Apply, Duplicate, Paste, Parent, Modifiers, Link/Transfer Data, Animation, Rigid Body, Quick Effects, Convert, Delete | Bonsai already adds IFC versions of Duplicate, Delete, Paste and Set Origin at the bottom of the menu. The rest have no IFC equivalent |
| Right-click menu in the Viewport | Convert, Set Origin, Paste, Duplicate, Mirror, Parent, Insert Keyframe, Delete | As above |
| **Mesh** menu in Edit Mode | Blender's Separate | **IFC Separate** stays |

### Hidden tools and guarded keys

- **Toolbar:** in Object Mode, **Scale**, **Scale Cage** and **Transform** are removed, for every object, IFC or not, as long as you're in the Bonsai Safe template. They're still there in Edit Mode, where scaling a shape is safe. For a plain object, scale it with ++s++, which still works.
- **Hotkeys:** in Object Mode, ++s++ (scale), ++ctrl+a++ (apply), ++ctrl+p++ (parent) and ++ctrl+0++ to ++ctrl+5++ (add a Subdivision modifier) show a message explaining why, instead of running. With no IFC element selected, they work as normal.

### A trimmed layout

- **Workspaces:** Sculpting, UV Editing, Texture Paint, Animation and Geometry Nodes are left out. Layout, Modeling, Shading, Rendering, Compositing and Scripting stay.
- **Properties:** the Modifiers, Particles, Physics, Constraints and Effects tabs of Blender's own properties are hidden. Right-click the column of tab icons to bring one back.
- **Viewport clipping:** the view draws from 1 cm to 2 km, which suits buildings better than Blender's default.

### Warnings in the Viewport header

Some things are too deep in Blender to remove, so Bonsai Safe warns about them in red in the 3D Viewport header:

| Warning | What it means | What to do |
| --- | --- | --- |
| **Native Edit Mode on IFC: changes may be lost. Use Tab.** | You went into Edit Mode with Blender's mode drop-down rather than Bonsai's IFC mode | Leave Edit Mode, and use ++tab++ or the IFC mode drop-down instead ([Chapter 5](../part-1-foundations/05-interface/index.md#the-viewport-header)) |
| ***N* IFC object(s) with modifiers** | Some IFC elements have Blender modifiers, which aren't saved to IFC | Click the warning to select them, then remove the modifiers |

## Changing it

All the behaviour is driven by four tables at the top of the template's `__init__.py`:

| Table | Holds |
| --- | --- |
| `MENU_HIDE` | The menu items hidden, per menu |
| `MENU_SUBSTITUTE` | The items swapped for Bonsai's versions |
| `TOOLBAR_REMOVE` | The toolbar tools removed |
| `GUARDED_KEYS` | The hotkeys guarded, and the message each one shows |

Restart Blender after editing the tables.

The workspaces and hidden tabs are stored in the template's `startup.blend`. There are two ways to change them:

- Set the layout up in Blender while the template is active, and choose **File › Defaults › Save Startup File**.
- Rebuild the file from the script, which also checks the template against Blender without opening a window and ends with `RESULT: ALL PASS`. It needs Blender's Python module, installed with `pip install bpy==5.2.5`:

    ```bash
    python tools/build_and_test.py path/to/bonsai_safe
    ```

The template doesn't rewrite Blender's menus. It runs Blender's own menu code and leaves out or swaps the named items as they're drawn, so anything it doesn't name still appears. That keeps it working across Blender releases, as long as the names of the hidden items don't change.

## Update or remove it

**Update:** install the new zip the same way, over the old one. If you saved your own startup file while using the template, choose **File › Defaults › Load Factory Settings** with the template active, to pick up the new `startup.blend`.

**Remove:** switch back with **File › New › General**, delete the `bonsai_safe` folder from `bl_app_templates_user` (see the table under [By hand](#by-hand)), and restart Blender. Your normal startup file and preferences were never changed.

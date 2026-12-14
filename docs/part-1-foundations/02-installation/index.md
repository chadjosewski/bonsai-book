# 2. Installing and maintaining Bonsai

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · Windows, macOS and Linux · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

In this chapter you'll install Blender and Bonsai Studio, check that they work, set a few preferences, and learn how to update and what to do when installation fails.

Studio is the Bonsai application that runs inside Blender, so it's the one this chapter installs; "Bonsai" on its own means Studio. The other two applications have their own sub-chapters: [2.1 Bonsai Viewer](1-bonsai-viewer.md), a separate download, and [2.2 Bonsai Web](2-bonsai-web.md).

## Install Blender

1. Download Blender **5.2** from [blender.org/download](https://www.blender.org/download/). Bonsai 0.9.0post1 supports Blender 5.1 and 5.2 only.
2. Install it the usual way for your operating system.

!!! tip "No administrator rights?"
    On Windows, choose the **Portable (.zip)** download. Unzip it anywhere you can write to and run `blender.exe` from there. Bonsai installs the same way.

!!! warning "Get Blender from blender.org"
    Builds from Linux package managers, Snap or third-party app stores sometimes leave out Python modules that Bonsai needs, and fail with errors like `No module named 'numpy'`. If you have problems, try the official download first.

## Install Bonsai

Bonsai is distributed through Blender's official extensions platform, so installing it happens inside Blender.

1. Start Blender and open **Edit › Preferences**.
2. Select **Get Extensions** in the left column.
3. If Blender asks, click **Allow Online Access**. Blender needs this to browse the extensions platform.
4. Type **Bonsai** in the search box at the top.
5. Click **Install** next to Bonsai. The download is large (over 100 MB), so give it a minute.
6. When it finishes, Bonsai appears in your list of installed add-ons with its checkbox ticked.

![Screenshot 02-08 · Before installing: the online access prompt in a fresh Blender, then the Bonsai entry with its version, size and Install button](../images/02-08-before-install.png){ width="700" }

![Screenshot 02-01 · Get Extensions with Bonsai searched and installed, and the Allow Online Access prompt](../images/02-01-bonsai-in-get-extensions.png)

Close Preferences. Open the **File** menu: you should see new items such as **New IFC Project** and **Open IFC Project**. If they're there, Bonsai is installed.

![Screenshot 02-02 · The File menu with Bonsai's IFC items and the New IFC Project submenu](../images/02-02-file-menu-with-bonsai-s-ifc-items.png){ width="550" }

### Installing without internet access in Blender

Some company networks block Blender from going online. You can install from a downloaded file instead:

1. On a machine with internet access, download Bonsai for your operating system from [extensions.blender.org/add-ons/bonsai](https://extensions.blender.org/add-ons/bonsai/). There are separate files for Windows, macOS Intel, macOS Apple Silicon and Linux, so pick the right one.
2. Copy the `.zip` to your work machine. Don't unzip it.
3. In Blender, open **Edit › Preferences › Get Extensions**, click the drop-down arrow at the top right, and choose **Install from Disk…**.
4. Select the `.zip` file.

![Screenshot 02-03 · The menu under the top-right arrow, with Install from Disk](../images/02-03-install-from-disk.png){ width="535" }

You can also drag the `.zip` straight onto the Blender window.

## Check your versions

Before you report a problem or follow a version-specific step, check what you're running:

- **Blender version:** shown at the right-hand end of the status bar at the bottom of the window. If it's missing, right-click the status bar and enable it.
- **Bonsai version:** shown in the same place, just right of the Blender version, once Bonsai is installed. You can also find it in **Edit › Preferences › Add-ons** by expanding **Bonsai**.

![Screenshot 02-04 · The Status Bar showing Blender 5.2.5 and Bonsai v0.9.0-post1](../images/02-04-where-to-read-the-versions.png){ width="1140" }

This edition of the book is tested on Bonsai 0.9.0post1 and Blender 5.2.

!!! tip "Matching the book's version"
    If Get Extensions offers a newer Bonsai than 0.9.0post1, most of the book still applies, but some panels and steps may differ. To follow along exactly, download 0.9.0post1 for your operating system from the [version history](https://extensions.blender.org/add-ons/bonsai/versions/) on the extensions platform and install it with **Install from Disk…**, as in [Installing without internet access in Blender](#installing-without-internet-access-in-blender). Install it in a separate Blender (a portable copy works well) if you also want the newest release.

## Recommended preferences

These settings make day-to-day work safer. Find them in **Edit › Preferences** and save with **Save Preferences** at the bottom left (or turn on auto-save preferences in the same menu).

| Setting | Where | Recommendation | Why |
| --- | --- | --- | --- |
| Undo Steps | System › Memory & Limits | Raise from the default to 100 or more | More room to back out of mistakes. Uses more memory on large models. |
| Interface language | Interface › Translation | English | Almost all Bonsai documentation, forum answers and tutorials use English names. Bonsai's own translations may be incomplete, and mixed-language labels make instructions harder to follow. |
| Resolution scale | Interface › Display | Adjust until text is comfortable | Bonsai's panels are dense, and a slightly larger scale is easier on the eyes. |

!!! warning "Auto Save doesn't protect your IFC"
    Blender's **Save & Load › Auto Save** writes `.blend` files to a temporary folder. Your model lives in the `.ifc` file, and the `.blend` doesn't contain your IFC data (see [Chapter 6](../06-first-project.md#saving-ifc-vs-blend)). Leave Auto Save on if you like, but don't rely on it. Save your IFC often with ++ctrl+s++, turn on Bonsai's own [IFC autosave timer](#other), and once you work with others, keep it in Git ([Chapter 45](../../part-8-extending/45-git-and-revisions.md)).

GPU settings, such as enabling OptiX or CUDA under **System › Cycles Render Devices**, only affect rendering. They make no difference to modelling or IFC data, so they're covered in [Visualisation in Cycles](../../part-8-extending/46-visualization-in-cycles/index.md), not here.

## Bonsai's own preferences

Bonsai has its own preferences page as well. Open **Edit › Preferences › Add-ons**, find **Bonsai** in the list and click the arrow beside it to expand it. Most settings can stay at their defaults while you learn. This section lists them all, so you know what's there when a later chapter sends you back.

![Screenshot 02-07 · Bonsai's preferences: the four Visit buttons, the file-association buttons and the section headers](../images/02-07-bonsai-preferences.png){ width="610" }

At the top are four buttons that open Bonsai's websites in your browser: **Visit Homepage**, **Visit Documentation**, **Visit Wiki** and **Visit Community**.

Below them, one row depends on your operating system:

- On Windows and Linux, **Associate Bonsai with \*.ifc files** makes double-clicking an `.ifc` file open it in Blender with Bonsai, and adds a desktop launcher. **Remove Bonsai \*.ifc association** undoes it.
- On macOS, **Create Bonsai App to Open .ifc Files** does the same job by making a small app that you can set as the default for `.ifc` files.

The rest of the settings are grouped into collapsible sections.

### Interface

| Setting | Default | What it does |
| --- | --- | --- |
| **Hide Empty Properties** | On | When you view a property set, leaves out properties that have no value. Turn it off to see every property the set could have |
| **Setup Workspace Layout for BIM** | On | Adds the **BIM** workspace described in [Chapter 3](../03-interface/index.md#workspaces). Leave it on |
| **Activate BIM Workspace on Startup** | On | Switches to the BIM workspace when you open a project. Leave it on |
| **Always Show Toolbar In 3D Viewport** | On | Shows Bonsai's tools in the toolbar even when no IFC is open. Off, they only load once a model is open |
| **Enable Snapping on Startup** | On | Turns snapping on in each new session. Leave it on |
| **Play A Cha-Ching Sound When Project Costs Updates** | Off | Exactly what it says, when you work with cost schedules |
| **Draw Gizmos In 3D Viewport** | On | Shows the interactive handles (gizmos) you can drag to change a parametric element's dimensions while editing it |
| **Gizmos Parameters** | All on | Appears while gizmos are on. One checkbox per kind of parametric element (door, window, stair, railing, roof, array, pipe segment, duct segment, wall and slab) to turn its handles on or off |

### Command Paths

These tell Bonsai which programs to run for drawings and spreadsheets. They do two different jobs, and a blank field means something different for each:

- **Opening files** (*SVG*, *Layout SVG*, *PDF* and *Spreadsheet Command*): left blank, Bonsai opens the file with your system's default program for that file type, which is usually what you want.
- **Converting files** (*SVG to PDF* and *SVG to DXF Command*): these run when Bonsai creates a sheet, and there's no system default for a conversion. Left blank, sheets are made as SVG only, and Bonsai makes no PDF until you set a converter such as Inkscape. (The **Convert SVG to DXF** button on a drawing has a converter of its own and doesn't need the DXF command.) [Chapter 29](../../part-5-documentation/29-sheets-and-titleblocks.md#export-pdf-and-dxf) shows how to set one up and test it.

[Part 5](../../part-5-documentation/index.md) explains when you'd fill them in.

| Setting | Used for |
| --- | --- |
| **SVG to PDF Command** | Turning sheets into PDFs |
| **SVG to DXF Command** | Turning drawings into DXF for CAD users |
| **SVG Command** | Opening generated drawings and sheets |
| **Layout SVG Command** | Opening sheet layouts before they're generated |
| **PDF Command** | Opening generated PDFs |
| **Spreadsheet Command** | Opening generated spreadsheets |

Each takes a list of commands in a particular format. The tooltip on each field shows an example.

### Model

| Setting | Default | What it does |
| --- | --- | --- |
| **Occurrence Name Style** | By Class | How a new element is named when you place it from a type. **By Class** names it after its class (a wall is called *Wall*). **By Type** gives it the type's name. **Custom** runs a line of Python that you write in **Occurrence Name Function** |
| **Default Parameters** | | The starting dimensions for new doors, windows, stairs, railings and roofs. Each has its own sub-section with the same fields you'd see when editing one in *Geometry and Materials › Parametric Geometry*. Change them if your office's standard door isn't Bonsai's |

### Colors

The colours of Bonsai's drawing aids in the Viewport:

| Setting | Used for |
| --- | --- |
| **Decorations Color** | Bonsai's general Viewport decorations, such as annotation handles |
| **Selected Elements Color** | Selected points and edges while you edit a profile |
| **Not Selected Elements Color** | Unselected points and edges while you edit a profile |
| **Special Elements Color** | Derived, parametric or invisible geometry |
| **Warning Elements Color** | Warnings and problems |
| **Background Elements Color** | Background overlays |
| **Clip Box Caps Color** (under *Clip Box*) | The fill on faces cut by a clip box |

### Directories

| Setting | What it's for |
| --- | --- |
| **Data Directory** | A folder for your own copies of Bonsai's data files, such as property set templates. A file here is used in place of Bonsai's built-in one of the same name |
| **Cache Directory** | A folder for files Bonsai caches |
| **Temporary Directory** | Where temporary files go. Blank uses your system's default |

### Drawing

Defaults for drawings and sheets. Folder paths here are relative to the folder your `.ifc` is saved in, and a project can override them for itself. [Part 5](../../part-5-documentation/index.md) covers them.

| Setting | Default | What it's for |
| --- | --- | --- |
| **Default Psets Directory** | `psets/` | A folder of property set templates loaded with every project |
| **Default Sheets Directory** | `sheets/` | Where sheets are written |
| **Default Layouts Directory** | `layouts/` | Where sheet layouts are kept |
| **Default Titleblocks Directory** | `layouts/titleblocks/` | Where title blocks are kept |
| **Default Drawings Directory** | `drawings/` | Where drawings are written |
| **Default Stylesheet** | `drawings/assets/default.css` | How drawings look: line weights, fills and text |
| **Default Stylesheet for Schedules** | `drawings/assets/schedule.css` | How schedules look |
| **Default Markers**, **Default Symbols**, **Default Patterns** | `markers.svg`, `symbols.svg`, `patterns.svg` in `drawings/assets/` | Arrowheads, drawing symbols and hatch patterns |
| **Default Shading Styles** and **Default Shading Style** | `shading_styles.json`, *Blender Default* | Saved Viewport shading setups that drawings can use |
| **Drawing Font** and **Font Scale Factor** | *OpenGost Type B TT* | The font used for text in drawings, and a factor to size it |
| **Imperial Precision** | 1/32 | How finely imperial dimensions are rounded |
| **A tolerance used when selecting objects** | 0.00001 | The small difference Bonsai ignores when it selects elements by matching values |
| **Classes to Wireframe** | `IfcVirtualElement` | Classes shown as wireframe when a model is opened |
| **Classes that are not cut** | `IfcVirtualElement, IfcSpace` | Classes that drawing section cuts leave alone |

### Other

| Setting | Default | What it does |
| --- | --- | --- |
| **Non-Openings Opacity** | 100 | While you edit openings, how see-through everything else is. 0 is invisible, 100 is solid |
| **Disable Undo When Saving** | Off | Makes saving faster on large models, at the cost of not being able to undo across a save |
| **Enable IFC Autosave Timer** | Off | Turns on a timer for saving your IFC. See below |
| **Autosave Interval (Minutes)** | 10 | How often the timer runs. It restarts whenever you open or save |
| **Autosave Mode** | Prompt to Save | **Prompt to Save** asks whether to save. **Automatic Backup** saves a copy called `<name>_autosaved.ifc` beside your file without asking |
| **Stream Data From IFC-SPF** | Off | For advanced users only: opens files in streaming mode, an experimental way of reading them |
| **Load Preview Dictionaries**, **Load Inactive Dictionaries**, **Load Test Dictionaries** | Off | Which extra classification dictionaries to offer from the buildingSMART Data Dictionary ([Chapter 23](../../part-4-data/23-classification-and-bsdd.md)) |
| **bSDD API Base URL** | buildingSMART's | Where the Data Dictionary is fetched from. Leave it alone |

!!! tip "Turn on the IFC autosave timer"
    Unlike Blender's Auto Save, this one protects your `.ifc`. Set **Enable IFC Autosave Timer** on and **Autosave Mode** to **Prompt to Save** while you learn, so you're reminded to save every ten minutes.

### Extras

| Setting | Default | What it does |
| --- | --- | --- |
| **Container hide/show/isolate** | Off | Adds buttons to hide, show and isolate a storey or space in *Spatial Decomposition* |
| **NEW Filter mode: Enable chained filters with set operations** | Off | Lets you combine searches by adding, subtracting or intersecting their results. The **?** links to the forum thread that explains it |
| **Save non ifc data to metadata blend File** | Off | Saves your window layout and session settings in a `.blend` file beside the `.ifc`, and loads it again when you open the project. While it's on, **Metadata File Suffix** sets the file's ending (`.ifc.metadata.blend` by default), and the panel visibility lists from [Chapter 3](../03-interface/index.md#choosing-which-panels-you-see) appear |
| **Decorator Font Scale** | 1.0 | The size of text Bonsai draws in the Viewport, such as dimensions |

## Updating

Bonsai ships a new stable release roughly every two months. To update:

1. Open **Edit › Preferences › Get Extensions**.
2. If an update is available, an **Update** button appears next to Bonsai. Click it.
3. Restart Blender.

![Screenshot 02-05 · Get Extensions offering an update for Bonsai](../images/02-05-update-button-for-bonsai.png){ width="760" }

!!! tip
    Read the release notes on the [OSArch forum](https://community.osarch.org/) before updating in the middle of a project, and save a copy of your IFC first. Bonsai is still pre-1.0 software, and behavior does change between releases.

### Unstable (daily) builds

The Bonsai developers publish a daily build for people who want the newest fixes and are willing to hit new bugs. Installation is described in the official [developer installation guide](https://docs.bonsaibim.org/studio/guides/development/installation.html). This book doesn't follow the daily builds. If you use one, expect some steps to differ.

## When installation goes wrong

1. **Restart Blender.** It sounds trivial, but it fixes a surprising number of first-run problems.
2. **Check the Blender version.** Bonsai 0.9.0post1 needs Blender 5.1 or 5.2. A newer or older Blender may refuse to install it or install it and then fail.
3. **Try a clean environment.** Other add-ons can conflict with Bonsai. Find your Blender configuration folder, rename the folder for your version (for example `5.2` to `5.2_backup`), restart Blender, and install Bonsai again. If that works, re-enable your other add-ons one at a time to find the conflict. Rename the folder back to restore your old setup.
4. **"Bonsai installed for wrong Python version."** Your download doesn't match the Python inside your Blender. Uninstall Bonsai and install the build that matches. The extensions platform normally picks the right one automatically, and builds for other Python versions are on the [IfcOpenShell GitHub releases page](https://github.com/IfcOpenShell/IfcOpenShell/releases).
5. **Ask for help.** The [OSArch live chat](https://osarch.org/chat) and [forum](https://community.osarch.org/) are where Bonsai developers and experienced users answer questions.

## When Bonsai shows an error

Bonsai is still alpha-quality software, and sometimes an operation fails. When it does, a red **Bonsai experienced an error :(** panel appears at the top of the Properties panel, with buttons to **View the console for full logs**, **Copy Error Message To Clipboard** and **How Can I Fix This?**. The × at its top right dismisses it. When that happens:

1. Click **Copy Error Message To Clipboard**.
2. Save your work under a *new* file name if you can, so you don't overwrite a good file with a damaged one.
3. Report the bug at [github.com/IfcOpenShell/IfcOpenShell/issues](https://github.com/IfcOpenShell/IfcOpenShell/issues/new). Paste the error, say what you were doing, and attach the IFC or screenshots if you can share them.

![Screenshot 02-06 · Bonsai's error panel](../images/02-06-bonsai-error-dialog.png){ width="607" }

Reporting bugs is how Bonsai gets better. The developers are responsive, and a clear report with a sample file usually gets fixed quickly.

Next: [Bonsai Viewer](1-bonsai-viewer.md), Bonsai's second application, or straight on to [The Bonsai interface](../03-interface/index.md).

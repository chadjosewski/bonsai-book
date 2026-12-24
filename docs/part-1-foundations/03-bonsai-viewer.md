---
shots:
- id: 03-01
  file: images/03-01-bonsai-viewer-window.png
  kind: ui
  size: [1920, 1127]
  status: manual
- id: 03-02
  file: images/03-02-add-model-dialog.png
  kind: ui
  size: [1044, 327]
  status: manual
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [7 · Bonsai Viewer and browser-based review](../v1-5-part-01/007.md).

<div class="tested-on" markdown>
**Tested on** Bonsai Viewer 0.9.0post1 · built for Windows, macOS and Linux, not run on each · checked against the `bonsaiviewer-0.9.0post1` source, 2026-12-09.
Using a newer release? The Viewer is moving fast; see [This edition](../about/edition.md).
</div>

# 3. Bonsai Viewer

Bonsai is three applications, not one. This chapter introduces all three and then covers the one most people meet second: **Bonsai Viewer**, a desktop program for opening, combining and reviewing IFC models without Blender. By the end you'll be able to install it, open several models as one project, find your way around them, and measure, section and inspect what you see.

## Three applications

| | What it is | Runs on | Use it to |
| --- | --- | --- | --- |
| **Bonsai Studio** | The Blender add-on this book is mostly about. Native IFC authoring | Blender, on Windows, macOS and Linux | Model, document, schedule and hand over |
| **Bonsai Viewer** | A standalone desktop viewer, built for large, federated models | Windows, macOS and Linux, no Blender needed | Open, combine and review models from everyone on a project |
| **Bonsai Web** | A viewer in the browser ([Chapter 4](04-bonsai-web.md)) | Desktop, tablet and phone browsers | Look at a model and share it with a link. Not released yet |

All three are made by the IfcOpenShell project, are free and open source, and read the same IFC files with the same IfcOpenShell engine. The Viewer and Web share a viewport too, so a model looks and navigates the same in both.

When the book says "Bonsai" on its own, it means **Studio**, because that's what most chapters are about. The website ([bonsaibim.org](https://bonsaibim.org)) and the documentation ([docs.bonsaibim.org](https://docs.bonsaibim.org)) now have a section for each application.

## Why a separate viewer

Studio is an authoring tool. To show you a model it turns every element into a Blender object, which is what lets you edit it, and that costs memory and time. On a typical project that's fine for your own model. It's not fine for opening the architect's, the structural engineer's and three services consultants' models together, every week, just to look at them.

Coordination is mostly looking. A coordinator opens everyone's latest models, checks that they line up, walks through the problem areas, measures a gap, reads a property and raises an issue. Most of the people who do this never author anything in Bonsai, and plenty of them don't use Blender at all. The Viewer is for them, and for you on the days you're coordinating rather than modelling:

- **It opens models fast.** The first time it opens an IFC file it writes a compact cache beside it (a `.ifcview` file). Every later open reads the cache instead, and geometry streams in as you look around.
- **It handles size.** It draws from the GPU in chunks, keeps the visible parts loaded and streams the rest, and simplifies elements that are small on screen. Models too big for Studio are the point.
- **It federates.** One Viewer project holds any number of models, grouped, positioned by their georeferencing, and saved as a small project file you can hand to someone else.
- **It's read-only.** It never changes an IFC file. You can't break a consultant's model by looking at it.

Use Studio to change a model and the Viewer to review the set. [Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md) links models inside Studio, which you still need when you're modelling against someone else's work. The Viewer is where you look at the whole project.

!!! note "What 0.9.0post1 does, and what's coming"
    The Viewer's own website lists saved views, search and filtering, colour coding by property, bulk editing in a spreadsheet, IDS auditing, clash detection and BCF issues. In 0.9.0post1 the panels for these exist but only say *Coming soon*: **Layers**, **Views**, **Search**, **Sheets**, **Audit**, **Clash** and **Issues**. What works today is everything in this chapter: projects, federation, cloud connectors, navigation, selection, visibility, sections, measuring and the property panels. Until the rest arrives, run IDS checks ([Chapter 28](../part-4-data/28-ids-validation.md)), clash detection and BCF ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md)) in Studio. This chapter is updated as each panel ships.

## Install it

The Viewer is a zip file, not an installer. Each release is on the IfcOpenShell releases page on GitHub under a tag named `bonsaiviewer-` and the version, and the [installation page](https://docs.bonsaibim.org/viewer/installation.html) links the current one.

1. Download the zip for your computer:

    | Computer | File |
    | --- | --- |
    | Windows, Intel or AMD | `bonsaiviewer-0.9.0post1-win64.zip` |
    | Windows on Arm | `bonsaiviewer-0.9.0post1-win-arm64.zip` |
    | Mac with Apple silicon | `bonsaiviewer-0.9.0post1-macosm164.zip` |
    | Linux, Intel or AMD | `bonsaiviewer-0.9.0post1-linux64.zip` |
    | Linux on Arm | `bonsaiviewer-0.9.0post1-linuxarm64.zip` |

2. Extract the zip to any folder you like. Your own programs folder is fine; you don't need administrator rights.
3. Start **BonsaiViewer.exe** (Windows), **BonsaiViewer.app** (macOS) or **BonsaiViewer** (Linux) from that folder.

To update, extract the new zip and use that folder instead. To remove the Viewer, delete the folder. Your projects and IFC files are elsewhere and aren't touched.

The Viewer draws with your graphics card (through WebGPU's native library, `wgpu`: Direct3D 12 or Vulkan on Windows, Metal on macOS, Vulkan on Linux). A recent graphics driver matters more than a fast processor. If the window opens but the viewport stays black, update the driver first.

!!! tip "Daily builds"
    Like Studio, the Viewer has unstable daily builds with their own documentation at [docs.bonsaibim.org/viewer-unstable](https://docs.bonsaibim.org/viewer-unstable/). Use them only to try a fix you're waiting for.

## The window

![Screenshot 03-01 · Bonsai Viewer with the reference building and the MEP model loaded and one wall selected: ribbon, Models and Spatial panels, Properties and status bar](images/03-01-bonsai-viewer-window.png)

The window has four parts:

- **The ribbon** across the top, with four tabs: **Home**, **Navigate**, **Inspect** and **Panels**. Each tab is a row of buttons in labelled groups.
- **The viewport** in the middle.
- **Panels** docked at the sides. **Models** and **Spatial** start on the left, **Properties** on the right. Drag a panel's title bar to move it, float it or stack it with others as a tab. Close a panel with the button on its title bar; the **Panels** tab of the ribbon brings it back.
- **The status bar** at the bottom: what the Viewer is doing on the left, what's selected next to it, and a progress bar while models load.

The title bar shows the project's file name, with an asterisk when there are unsaved changes.

### The ribbon

| Tab | Group | Buttons |
| --- | --- | --- |
| **Home** | PROJECT | **New Project**, **Open Project**, **Open Cloud**, **Open Recent**, **Save Project** |
| | MODELS | **Add Model**, **Sync From Cloud** |
| | SETTINGS | **Settings** |
| **Navigate** | CAMERA | **Set Home**, **Go Home**, **View All**, **View Selected** |
| | ORIENTATION | **Plan**, **Front**, **Side**, **Align Object**, **Perspective** / **Ortho** |
| | MODE | **Fly**, **Section** |
| **Inspect** | SELECTION | **Hide**, **Isolate**, **Show All**, **Invert** |
| | MEASURE | **Distance**, **Area**, **Volume** |
| **Panels** | DATA | **Models**, **Spatial**, **Layers**, **Properties** |
| | QUERY | **Views**, **Search**, **Sheets**, **Audit** |
| | COLLABORATE | **Clash**, **Issues** |

**Align Object** isn't working yet in 0.9.0post1; it only shows a *coming soon* message. On the **Panels** tab each button shows or hides a panel; as the note above says, Layers and everything under QUERY and COLLABORATE are placeholders in this release.

## Projects and models

A Viewer **project** is a list of models and how to show them. It's saved as an **IFC Federation** file, `.ifcfed`: a small text file that records each model's location, the groups you've sorted them into, which are visible, any position corrections, the federation's units and origin, and the home view. It doesn't contain the models, so it stays small and you can send it to a colleague who has the same files. Models in the project file's folder, or below it, are stored by relative path, so keep the project file at the top of the job folder and the whole folder can move or be copied.

### Start a project

1. On the **Home** tab, click **New Project**. If the current project has unsaved changes, the Viewer asks whether to save them first.
2. Click **Add Model**.
3. In the *Add Model* dialog, click **Add IFC File** and choose one or more `.ifc` files.

![Screenshot 03-02 · The Add Model dialog with its LOCAL, CLOUD and TOOLS groups](images/03-02-add-model-dialog.png){ width="520" }

The models load one after another, with progress in the status bar. The first time a file opens, the Viewer processes its geometry and writes `name.ifcview` beside `name.ifc`. The next time, the cache is read instead and the model appears in a fraction of the time. The folder has to be writable for that; on a read-only network share the Viewer still opens the model, just slowly every time.

!!! tip "Don't commit the caches"
    `.ifcview` files are rebuilt whenever they're missing, so leave them out of Git ([Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md)) and out of anything you send. Add `*.ifcview` to the project's `.gitignore`.

### The Add Model dialog

| Group | Button | Adds |
| --- | --- | --- |
| LOCAL | **Add IFC File** | `.ifc` files, with their geometry and all their data |
| | **Add IFC Database** | IFC databases (`.rdb` folders, made with the tool below), which load with less memory and faster access to the data |
| | **Add Geometry** | A cache (`.ifcview`) or a geometry database (`.rdbview`) on its own. Fastest of all, but there's little or no data behind the shapes |
| CLOUD | **Add From Cloud** | Models from a cloud platform, through a connector (see [Cloud connectors](#cloud-connectors)) |
| TOOLS | **Convert IFC File to Database** | Converts an `.ifc` to an `.rdb` database. Nothing is lost; it's smaller and quicker to open |
| | **Export Geometry Database** | Converts an `.ifc` to a read-only `.rdbview` file: the database and the cache zipped together. Smaller and faster again, but the shapes can no longer be edited parametrically if you take them back to an authoring tool. Meant for read-only coordination, especially through the cloud |

For everyday work, **Add IFC File** is all you need. The databases pay off on very large models that are opened often by many people: convert once, and everyone opens the faster file.

### Save and open

- **Save Project** opens a small dialog. **Save Local** saves to the project's current file (asking for a name the first time), **Save As Local** to a new file. **Save To Cloud** and **Save As To Cloud** do the same through a connector.
- **Open Project** opens an `.ifcfed` file. If a model can't be found where the project expects it, the project opens anyway, keeps the entry and lists what's missing.
- **Open Recent** lists projects you've opened or saved. A project that no longer exists is dropped from the list when you click it. **Clear Recent Projects** empties the list.

### The Models panel

The **Models** panel lists every model in the project, in groups you make yourself, such as one group per discipline or per building.

- **Click** a model to make it the **active model**. The Spatial and Properties panels show the active model's data.
- **Click the eye** to hide or show a model or a whole group.
- The column beside the eye shows how much graphics memory each model is using.
- **Drag** models and groups to reorder or regroup them.

Right-click for everything else:

| Right-click on | Commands |
| --- | --- |
| Empty space | **Add Group** |
| A group | **Toggle Visibility**, **New Subgroup**, **Rename Group**, **Move to Parent**, **Remove Group** |
| A model | **Toggle Visibility**, **View Selected Model** (or **Models**), **Rename**, **New Group**, **Move to Group**, **Save To Cloud**, **Save As To Cloud**, **Load Model** / **Unload Model**, **Remove Model** |

**Unload Model** frees the model's graphics memory but keeps it in the project, and **Load Model** streams it back. **Rename** changes the name shown in the project, not the file.

### Model Settings: units, origin and position

The gear button in the Models panel's header opens **Model Settings**, with two tabs.

**Federation** sets how the whole project is shown:

- **Unit**: the unit every measurement, origin and transformation in the project is read and shown in, from millimetres to miles.
- **Federated False Origin**: a point (**XYZ**) and a **Z rotation (°)** that become the origin and north of the view. Georeferenced models are placed in map coordinates, hundreds of kilometres from zero, and graphics cards lose precision that far out. So when you add the first model to an empty project, the Viewer fills this in for you: a point of that model, in map coordinates, and the rotation of grid north. Change it to the project's agreed origin if you have one.

**Model** describes the model selected in the Models panel:

- **Selected Model Georeferencing** shows what the file says about its own position: whether it's georeferenced, the coordinate operation (an `IfcMapConversion` in IFC4), the project and map units, the **Easting**, **Northing** and **OrthogonalHeight**, the direction of the X axis (**XAxisAbscissa**, **XAxisOrdinate**, and the same as a rotation in decimal degrees and in degrees, minutes and seconds) and the scale factors. It's read-only: the Viewer reports the file; it doesn't change it.
- **Model Transformations** is a table with a row per model, for correcting a model that's in the wrong place without touching its file. Give a **From Point** in the model (in its **Local** or **Global** coordinates, chosen in **From**), the **To Point** it should land on, and optionally a **Rotate** angle about a **Pivot Point**. The correction is saved in the project.

Georeferenced models line up on their own, because the Viewer places each one by its map conversion. That's why the KMU models share coordinates ([Chapter 12](../part-2-project-setup/12-georeferencing.md)). Use a transformation only to work around a model that's wrong, and tell its author: the fix belongs in their file.

## Find your way around

### Navigate

The mouse works the way you choose in **Settings › Interface › Navigation › Preset**:

| Preset | Orbit | Pan | Select |
| --- | --- | --- | --- |
| **Blender** (the default) | Middle button | ++shift++ + middle button | Left button |
| **Rhino** | Right button | ++shift++ + right button | Left button |
| **Revit** | ++shift++ + middle button | Middle button | Left button |
| **Web** | Left button | Middle button | Right button |

The scroll wheel zooms in all of them. Pick the one your hands already know.

| Key | Does | Ribbon |
| --- | --- | --- |
| ++f++ | Frame the selection | Navigate › **View Selected** |
| ++home++ | Frame everything | Navigate › **View All** |
| ++p++ | Switch between perspective and orthographic | Navigate › **Perspective** / **Ortho** |
| ++z++ / ++shift+z++ | Look from the top / bottom | Navigate › **Plan** is the top view |
| ++x++ / ++shift+x++ | Look from the front / back | Navigate › **Front** |
| ++y++ / ++shift+y++ | Look from the right / left | Navigate › **Side** |

**Set Home** stores the current view in the project, and **Go Home** returns to it. Set one that shows the whole site from a familiar corner, save the project, and everyone who opens it starts from the same view.

### Fly

To walk through a building rather than orbit around it, press ++shift+f++ or click Navigate › **Fly**.

| Key | Moves |
| --- | --- |
| ++w++ / ++s++ | Forward / back |
| ++a++ / ++d++ | Left / right |
| ++e++ / ++q++ | Up / down |
| Hold ++shift++ | Faster |
| Scroll wheel | Changes the flying speed: up for faster, down for slower |
| ++esc++ | Leaves fly mode |

Move the mouse to look around; the pointer disappears until you leave fly mode.

### Select

Selection follows the same rules as most design software:

- **Click** an element to select it. Click empty space to clear the selection.
- ++shift++-click adds to the selection; ++ctrl++-click removes from it.
- **Drag** a box over empty space to select everything in it. Hold ++shift++ to add the box to the selection, or ++ctrl++ to remove it.

The status bar shows what's selected.

### Hide and isolate

| Key | Does | Ribbon |
| --- | --- | --- |
| ++h++ | Hide the selection | Inspect › **Hide** |
| ++shift+h++ | Isolate the selection: hide everything else | Inspect › **Isolate** |
| ++alt+h++ | Show everything again | Inspect › **Show All** |
| | Swap what's hidden and what's shown | Inspect › **Invert** |
| ++alt+x++ | X-ray: see through everything to what's selected | |

To hide a whole model or group, use its eye in the Models panel instead.

### The Spatial panel

The **Spatial** panel shows the active model's spatial tree: site, buildings, storeys and spaces, sorted by name so *Level 2* comes before *Level 10*. It lists only the containers, not the elements in them. The second column shows each storey's elevation, or another container's long name. Right-click for **Expand Subtree**, **Collapse Subtree**, **Expand All** and **Collapse All**.

It's a map of the model rather than a selection tool in this release: clicking a storey doesn't select or isolate its elements, and its eye column changes only the icon, not the viewport. To look at one storey, select its elements in the viewport and press ++shift+h++. Click another model in the Models panel to see its tree.

### The Properties panel

Select an element and the **Properties** panel describes it: its IFC class at the top, then four sections you can fold away with the arrow on their headers:

| Section | Shows |
| --- | --- |
| **Attributes** | The element's attributes: `GlobalId`, `Name` and the rest |
| **Relationships** | Its **Type** and its spatial **Container** |
| **Properties** | Its property sets, each with its properties. The filter button on the header opens a box: type in it to show only matching sets or properties |
| **Quantities** | Its quantity sets, with the same filter |

This is the same data you read in Studio's *Object Information* tab ([Chapter 7](07-exploring-a-model/index.md)), in a quicker form. A model added with **Add Geometry** has no IFC data behind it, so the panel shows only its class, `GlobalId` and `Name`.

## Cut and measure

### Section planes

Press ++k++, or click Navigate › **Section**, to switch on the section tool. Then:

1. **Click a surface** in the model to add a section plane there, facing along the surface. Everything in front of it is cut away.
2. **Drag the plane's handle** to move it through the model.
3. Add more planes the same way; together they cut out a box or a corner.
4. Press ++delete++ to remove the selected plane, or the last one added if none is selected. ++shift+k++ removes them all.
5. Press ++esc++ or ++k++ to leave the tool. The planes stay until you clear them.

Click a floor to cut a plan; click a wall to cut a section through the building.

### Distance, angle and area

Press ++l++ or click Inspect › **Distance**. Each click places a point on the surface under the mouse, and the readout changes with the number of points:

| Points | Shows |
| --- | --- |
| 1 | A **laser measure**: rays from the point along the surface and across it. Click a wall once to get its thickness, its height floor to ceiling and its length |
| 2 | The straight distance, and its X, Y and Z components |
| 3 | The angle at the middle point, and the area of the triangle |
| 4 or more | The area of the outline, flat or not |

++backspace++ removes the last point. ++esc++ ends the measurement. The one-click laser measure is the quickest way to check a wall build-up or a clear height in someone else's model.

### Surface area

Press ++a++ or click Inspect › **Area**, then click faces. Each click adds the whole flat face under the mouse (every connected triangle in the same plane), and clicking a face again takes it away. ++alt++-click adds a single triangle instead. The total area shows as you go.

### Volume

Select one or more elements, then press ++v++ or click Inspect › **Volume**. The Viewer shows each element's volume and the total, worked out from the drawn geometry. It's exact for closed solids and meaningless for open surfaces, and it's the shape's volume, not a quantity from the file: for the model's own figures, read **Quantities** in the Properties panel.

++ctrl+shift+l++, ++ctrl+shift+a++ and ++ctrl+shift+v++ do the same as ++l++, ++a++ and ++v++ from anywhere in the window, not just the viewport. Press the key again or ++esc++ to leave a measuring tool.

## Large models

The Viewer keeps as much of the visible model in graphics memory as fits and streams the rest as you move. If what's on screen needs more memory than the card has, a message in the status bar says how much isn't loaded, and parts of the model fill in late or not at all. To fix it:

1. Hide or **Unload** models you're not looking at, from the Models panel. Unloading frees their memory for the rest.
2. Lower the detail in **Settings › Graphics** (below).
3. For models you open often, convert them to a database or a geometry database (see [The Add Model dialog](#the-add-model-dialog)).

**Settings › Graphics › General › Show Performance Stats** adds a line to the status bar with the frame rate, objects and triangles drawn, draw calls and graphics memory used. It's the quickest way to see where the time goes.

## Settings

**Home › Settings** opens the Viewer's preferences. They apply to the Viewer, not to a project.

| Tab | Setting | Default | What it does |
| --- | --- | --- | --- |
| **Interface** | Navigation › **Preset** | Blender | The mouse buttons for orbit, pan and select (see [Navigate](#navigate)) |
| | Theme › **Preset** | Dark | **Dark**, **Light** or **Custom**. Custom lets you set each interface colour by hex value or with **Pick** |
| **Keybindings** | | | Not available yet; for now the keys are fixed |
| **Graphics** | General › **Geometry Library** | `hybrid-cgal-simple-opencascade` | The geometry engine used to read IFC files, as in Studio ([Chapter 7](07-exploring-a-model/index.md)) |
| | General › **Show Performance Stats** | Off | The statistics line in the status bar |
| | General › **Backface Culling** | On | Skips the back faces of surfaces. Much faster on solid elements; turn it off if you see holes in open geometry such as a single-sided roof |
| | Loading › **Void Limit** | 30 | The most openings cut into one element before the Viewer stops cutting and shows it uncut. Keeps a wall with hundreds of openings from stalling the load |
| | Loading › **Deflection Tolerance** | 0.001 | How closely curves are followed when they're turned into triangles, as a distance. Smaller is smoother and heavier |
| | Loading › **Angular Tolerance** | 0.5 | The same, as an angle in radians |
| | Loading › **Min Pixel Radius** | 2.0 | Elements smaller than this on screen, in pixels, aren't drawn. Higher is faster, with more small detail popping in as you zoom |
| | Loading › **Motion Min Pixel Radius** | 10.0 | The same while the camera moves, so navigation stays smooth. 0 uses the still value |
| | Loading › **LOD1 Pixel Threshold** | 30.0 | Below this size on screen, elements switch to a simplified version. 0 turns simplification off |
| | Loading › **HiZ Occlusion** | On | Skips elements hidden behind others |
| | Loading › **HiZ Resolution** | 256 | The detail of that test. Takes effect the next time the viewport starts |
| **Connectors** | **Installed Connectors** | | The cloud connectors the Viewer found, each with a button to open its own settings |
| **About** | | | The version, the licence (GPL-3.0-or-later) and third-party licences |

The tolerances only apply to models processed after you change them. To reprocess a model, delete its `.ifcview` file and open it again.

## Cloud connectors

A **connector** is a small separate program that lets the Viewer open and save projects and models on a cloud platform. The Viewer only ever works with local files, so a connector downloads what you pick into a local cache and remembers where each file came from. **Open Cloud**, **Add From Cloud** and **Sync From Cloud** use connectors, as do the cloud saves.

0.9.0post1 comes with one: the **Autodesk connector**, for Autodesk Docs, Forma and Autodesk Platform Services. It's already in the `connectors` folder beside the Viewer; there's nothing to install. To use it:

1. Create an application on the Autodesk developer portal and note its **Client ID**. Your company's Autodesk administrator may need to do this, and to enable the Docs or Forma access the application needs.
2. In the Viewer, open **Settings › Connectors** and click **Settings…** beside the Autodesk connector. Enter the **Client ID**. The **OAuth callback port** is 8080 unless that port is taken on your computer.
3. Click **Open Cloud** on the Home tab and pick the connector. It opens your browser to sign in to Autodesk. Approve, and pick a project or model.

Downloaded files go into the connector's cache folder, one folder per file version, with the Viewer's caches beside them. Sign-in tokens are kept in the operating system's own password store. **Sync From Cloud** fetches the latest version of every cloud model in the project. The [connector documentation](https://docs.bonsaibim.org/viewer/connectors/autodesk.html) has the folder locations, proxy settings and troubleshooting.

Other platforms can be added by anyone: the connector protocol is published, so a connector for another common data environment is a separate program anyone can write.

## The Viewer in coordination

The Viewer is the coordinator's daily tool; Studio is where problems get fixed. In this book:

- [Chapter 8](08-first-project.md) uses it to check that your first IFC file reads correctly outside Bonsai.
- [Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md) federates the reference building with the consultant's services model, and opens the same set in the Viewer to review it.
- [Part 10](../part-10-coordination-in-practice/index.md) builds a weekly coordination routine around it: everyone's latest models in one Viewer project, reviewed together, with clashes and BCF issues run in Studio until the Viewer's own panels arrive.

A useful habit from the start: keep a Viewer project file for each job, in the job folder, holding every discipline's current model. Opening it should be the first thing you do in a coordination meeting.

## Common problems

**The viewport is black or the Viewer closes when it starts.** The graphics driver is too old or the card doesn't support Vulkan, Metal or Direct3D 12. Update the driver. On a virtual machine or remote desktop without GPU acceleration, the Viewer may not run at all.

**A model takes as long to open the second time as the first.** The Viewer couldn't write its cache, usually because the folder is read-only. Copy the model somewhere writable, or convert it to a geometry database once and share that.

**Models from different consultants don't line up.** Check each one under **Model Settings › Model › Selected Model Georeferencing**. A model that says it isn't georeferenced, or has a different easting and northing, is the one that's out. Ask its author to fix it; meanwhile, a **Model Transformation** moves it into place in your project.

**Everything shakes or flickers when you zoom in.** The models are far from the origin. Set the **Federated False Origin** near the site.

**Parts of the model never appear.** Graphics memory is full; the status bar says so. Unload models you don't need, or lower the detail settings.

**The Spatial panel shows the wrong building.** It shows the active model. Click the model you want in the Models panel.

**A panel says *Coming soon*.** It's a placeholder in this release (see the note at the top). Use Studio for that task.

Next: [Bonsai Web](04-bonsai-web.md).

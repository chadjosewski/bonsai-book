# Viewport panels and menus

Most of Bonsai lives in the Properties editor and the toolbar, but it also adds commands to Blender's own menus and pop-overs, puts a mode switch in the Viewport header and its version in the status bar, and opens a few menus and a dialog of its own from buttons elsewhere. This page shows each of them. Bonsai's items in Blender's menus come first or last, and those that replace a Blender command start with *IFC*.

Bonsai 0.9.0post1 adds no panel of its own to the Viewport's sidebar (++n++): its tools' settings appear in the sidebar's **Tool** tab, shown on the [Toolbar tools](toolbar-tools.md) page.

## The File menu

![Screenshot vp-01 · The top of the File menu, with New IFC Project open](images/vp-01-file-menu.png){ width="575" }

| Item | What it does |
| --- | --- |
| **New IFC Project** | Starts a new project from a template: metric in metres or millimetres, imperial in feet, a small demo building, or the **New Project Wizard**, which asks for the schema, the units and a template first. The demo project is a small sample model; the templates supply types, not walls or slabs ([Chapter 7](../part-2-project-setup/07-schemas-units-templates/index.md)) |
| **Open IFC Project** | Opens an IFC file, starting a fresh session |
| **Open Recent IFC Project** | The IFC files opened lately, below |
| **Save IFC Project** | Saves the IFC file (++ctrl+s++ does the same while a project is open) |
| **Save IFC Project As…** | Saves it under a new name |
| **Revert IFC Project** | Reloads the file as last saved, throwing away unsaved changes |

Blender's own **New**, **Open** and **Save** below them deal with `.blend` files, which hold none of the IFC data unless you save the IFC file too ([Chapter 3](../part-1-foundations/03-interface/index.md)).

![Screenshot vp-02 · Open Recent IFC Project](images/vp-02-open-recent.png){ width="309" }

| Item | What it does |
| --- | --- |
| Files | Each opens that file in a fresh session; one that has moved or been deleted is greyed out. Hover over one for its full path |
| **Clear Recent IFC Projects List** | Empties the list |

![Screenshot vp-03 · File › Import, with Bonsai's items from IFC (Geometry Only) down](images/vp-03-file-import.png){ width="387" }

| Item | What it does |
| --- | --- |
| **IFC (Geometry Only)** | Brings an IFC file's shapes in as plain Blender objects, with no IFC data: for using a model as a backdrop or for rendering, not for editing as BIM |
| **Cost Schedule (.csv)** | Imports a cost schedule from a spreadsheet ([Chapter 32](../part-6-analysis/32-cost-schedules.md)) |
| **Work Schedule (.csv)**, **P6 (.xml)**, **P6 (.xer)**, **Powerproject (.pp)**, **Microsoft Project (.xml)** | Import a work schedule from those programs ([Chapter 33](../part-6-analysis/33-work-schedules-4d/index.md)). File › Export has **P6 (.xml)** and **Microsoft Project (.xml)** too |
| **Alignment (.csv)** | Imports a road or rail alignment. Greyed out here: it needs an IFC4X3 project |

??? info "New IFC Project: buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-new-ifc-project-about"

    --8<-- "reference/viewport-panels-and-menus.md:menu-new-ifc-project"

??? info "Open Recent IFC Project: buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-open-recent-ifc-project-about"

    --8<-- "reference/viewport-panels-and-menus.md:menu-open-recent-ifc-project"

??? info "New Project: buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-new-project-about"

    --8<-- "reference/viewport-panels-and-menus.md:menu-new-project"

## The Add menu

![Screenshot vp-04 · Add (Shift+A), with IFC Element at the top](images/vp-04-add-menu.png){ width="268" }

| Item | What it does |
| --- | --- |
| **IFC Element** | Opens Bonsai's **Add Element** dialog: any IFC element, type, spatial element and more, with its representation ([Chapter 19](../part-3-building-elements/19-custom-elements/index.md)) |

![Screenshot vp-05 · Add › Image](images/vp-05-add-image.png){ width="257" }

| Item | What it does |
| --- | --- |
| **IFC Reference Image** | Adds an image, such as a scanned plan, to the IFC project as a reference you can trace over, saved in the IFC file rather than only in Blender |

## The Object menus

With an element selected, right-click in the Viewport, or open the **Object** menu in the header. Bonsai's commands are at the bottom. Use them rather than Blender's own **Duplicate**, **Delete** and **Paste**, which don't update the IFC file.

![Screenshot vp-06 · Right-click on a wall](images/vp-06-object-context-menu.png){ width="357" }

| Item | What it does |
| --- | --- |
| **IFC Duplicate Objects** | Copies the selected elements with their IFC data: type, materials, properties. ++shift+d++ does this in Bonsai |
| **IFC Delete** | Deletes the selected elements from the IFC file as well as the Viewport. ++x++ and ++delete++ do this in Bonsai |
| **IFC Paste BIM Objects** | Pastes objects copied with ++ctrl+c++, as ++ctrl+v++ does in Bonsai. They arrive without their IFC data: use **IFC Duplicate Objects** to keep it |
| **IFC Set Origin** | Moves the object's origin, keeping the IFC placement in step, below |
| **IFC Separate** | Splits a mesh into separate elements, below |
| **IFC Create Instance** | Makes the active element's type the one the element tool places, and adds an occurrence of it, as ++shift+a++ would. An element tool must be active |

![Screenshot vp-07 · IFC Set Origin](images/vp-07-set-origin.png){ width="347" }

The same five choices as Blender's **Set Origin**, for IFC elements only: move the geometry to the origin, the origin to the geometry, to the 3D cursor, or to the centre of mass of the surface or of the volume.

![Screenshot vp-08 · IFC Separate](images/vp-08-separate.png){ width="262" }

Blender's **Separate**, for IFC elements: the part selected in Edit Mode, each material, or each unconnected part becomes its own element. In Edit Mode it's at the bottom of the **Mesh** menu.

??? info "IFC Separate: buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-ifc-separate-about"

    --8<-- "reference/viewport-panels-and-menus.md:menu-ifc-separate"

??? info "Separate: buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-separate-about"

    --8<-- "reference/viewport-panels-and-menus.md:menu-separate"

??? info "IFC Set Origin: buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-ifc-set-origin-about"

    --8<-- "reference/viewport-panels-and-menus.md:menu-ifc-set-origin"

## The Viewport header

### IFC interaction mode

On the right of the header, next to the shading buttons, is a drop-down for how you work with the selected element.

![Screenshot vp-11 · The mode drop-down, with a slab selected](images/vp-11-header-mode.png){ width="390" }

| Mode | What it does |
| --- | --- |
| **IFC Object Mode** | The normal mode: select elements and move them by their placements |
| **IFC Item Mode** | Shows the element's representation items as separate objects, to select, move, add or remove one at a time ([Chapter 19](../part-3-building-elements/19-custom-elements/index.md)). Offered for any IFC element |
| **IFC Edit Mode** | Edits the mesh of a representation item, a profile or axis being edited, a grid axis, a space boundary, a roof or a railing. Appears in place of Item Mode for those |

In Edit Mode a **Discard Changes** button appears to the left of the drop-down, to go back to Object Mode without keeping the edit.

In Item Mode, ++shift+a++ in the Viewport opens **Add Item**, which lists what the representation can take. For the shop counter, whose body is a set of faces:

![Screenshot vp-14 · Add Item for a tessellated body](images/vp-14-add-item.png){ width="261" }

| Item | What it does |
| --- | --- |
| **Mesh Plane** … **Mesh Cylinder** | Adds that shape as another item of the body |
| **Half Space Solid** | Adds a plane that cuts the body, as a boolean |

An extruded body offers an extruded cube and cylinder instead, and a wall or slab built from layers takes only a **Half Space Solid**, since its shape comes from its layers.

??? info "Add Item: buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-add-item-about"

    --8<-- "reference/viewport-panels-and-menus.md:menu-add-item"

### Bonsai Decorators

--8<-- "reference/viewport-panels-and-menus.md:the-3d-viewport-header-bonsai-decorators-about"

At the bottom of the **Overlays** pop-over (the arrow beside the overlay button), in Object Mode. Each draws extra information in the Viewport; all are off by default except the cut decorators.

![Screenshot vp-09 · Bonsai Decorators in the Overlays pop-over](images/vp-09-overlays.png){ width="439" }

| Item | What it does |
| --- | --- |
| **Georeference**, **Size** | Draws the project's coordinate axes and north directions at the origin, at the given size ([Chapter 10](../part-2-project-setup/10-georeferencing.md)) |
| **Aggregate** | Outlines the aggregate the selected element belongs to |
| **Nest** | The same for the element a selected one is nested in |
| **Wall Axis** | Draws the axis line of the selected walls, with their ends |
| **Slab Direction** | Draws an arrow at the active slab or roof showing which way its local Y axis runs |
| **Element Paths** | From the selected element, follows its connections, wall to wall or duct to fitting, and draws them |
| **System Decorations** | Draws the flow direction and connections of distribution systems ([Chapter 35](../part-6-analysis/35-services-and-systems/index.md)) |
| **Bounding Box Dimensions** | Labels the width, depth and height of the selected elements |
| **Cut Decorator**, **Fill Cut Decorator** | While a drawing is active, draws, and fills, where its cut plane passes through elements |
| **Enable Clipping**, **Show Caps** | The [clip box](quality-and-coordination.md#clip-box) switches, greyed out until there's a clip box |

??? info "Buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:the-3d-viewport-header-bonsai-decorators"

### Bonsai Snap Target

--8<-- "reference/viewport-panels-and-menus.md:the-3d-viewport-header-bonsai-snap-target-about"

At the bottom of the **Snapping** pop-over (the arrow beside the magnet). These settings are for Bonsai's own tools, such as drawing walls and polylines, measuring and editing profiles; Blender's snapping above them is for moving objects ([Chapter 4](../part-1-foundations/04-blender-for-cad-users.md)).

![Screenshot vp-10 · Bonsai Snap Target in the Snapping pop-over](images/vp-10-snapping.png){ width="321" }

| Item | What it does |
| --- | --- |
| **Vertex**, **Edge**, **Edge Center**, **Edge Intersection**, **Face** | What to snap to. All on by default |
| **Bonsai Target Selection**: **Object**, **Polyline**, **Measure** | Whether to snap to objects, to the polyline being drawn, and to measurements |
| **Use GPU Snapping** | Finds snap points on the graphics card: faster in a large model. Off by default |

??? info "Buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:the-3d-viewport-header-bonsai-snap-target"

## The Type Manager

**Launch Type Manager** on an element tool, or the grid button beside a type, opens a dialog listing the types of that tool's class ([Chapter 20](../part-4-data/20-types-and-occurrences.md)).

![Screenshot vp-12 · The Type Manager for the Wall Tool](images/vp-12-type-manager.png){ width="848" }

| Item | What it does |
| --- | --- |
| Count | How many types of the class the project has. The gear beside it has **Purge Unused Types**, which deletes types with no occurrences |
| **Create New IfcWallType** | Adds a type of the class |
| Filter | Narrows the list by name |
| **Page** | The types come nine to a page |
| Type | Each type with its description and thumbnail; **Set Active Type** makes it the one the tool places. The gear opens the type menu, below |
| **Close** | Closes the dialog |

![Screenshot vp-13 · A type's menu](images/vp-13-type-menu.png){ width="257" }

| Item | What it does |
| --- | --- |
| **Rename Type** | Renames it |
| **Select Type** | Selects the type's own object, unhiding it if need be |
| **Duplicate Type** | Copies it under a new name |
| **Delete Type** | Deletes the type; its occurrences stay, untyped. ++shift++-click to delete the occurrences too |

??? info "Type Manager Menu: buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-type-manager-menu-about"

    --8<-- "reference/viewport-panels-and-menus.md:menu-type-manager-menu"

??? info "Type Menu: buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-type-menu-about"

    --8<-- "reference/viewport-panels-and-menus.md:menu-type-menu"

## The status bar

![Screenshot vp-15 · The right end of the status bar](images/vp-15-status-bar.png){ width="340" }

The Bonsai version, beside Blender's: here 0.9.0-post1. Click it to show your system information and copy it to the clipboard, ready for a bug report.

## Other panels and menus

Panels and menus not shown above, with what the source says about them.

### Architectural

--8<-- "reference/viewport-panels-and-menus.md:the-3d-viewport-sidebar-bonsai-architectural-about"

??? info "Buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:the-3d-viewport-sidebar-bonsai-architectural"

### Add Clip Box From Source

--8<-- "reference/viewport-panels-and-menus.md:menu-add-clip-box-from-source-about"

??? info "Buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-add-clip-box-from-source"

### Clip Box Settings

--8<-- "reference/viewport-panels-and-menus.md:menu-clip-box-settings-about"

![Screenshot vp-16 · Clip Box Settings open, with the clip box active and the face under the pointer highlighted as a handle](images/vp-16-clip-box-settings.png){ width="560" }

??? info "Buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-clip-box-settings"

### Clip Box Face Handles

--8<-- "reference/viewport-panels-and-menus.md:menu-clip-box-face-handles-about"

??? info "Buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-clip-box-face-handles"

### IFC Patch Presets

--8<-- "reference/viewport-panels-and-menus.md:menu-ifc-patch-presets-about"

??? info "Buttons and settings"

    --8<-- "reference/viewport-panels-and-menus.md:menu-ifc-patch-presets"


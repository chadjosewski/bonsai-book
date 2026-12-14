# 12. Walls

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · Windows, macOS and Linux · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Walls are where most models start, and where Bonsai's way of working shows most clearly: you don't draw a wall's thickness, you choose a wall *type* that carries it. In this chapter you'll create the reference building's exterior wall type with real material layers, draw the ground-floor walls around the grid, and copy them up to the two office floors.

## Concepts

### Layered walls

An ordinary wall in IFC is a *layered* element. Its type holds an `IfcMaterialLayerSet`: an ordered list of layers, each with a material and a thickness. Each wall then holds an `IfcMaterialLayerSetUsage`, which says how that set sits against the wall's reference line:

- **LayerSetDirection**: the direction the layers stack in. For walls it's `AXIS2`, across the wall's thickness.
- **DirectionSense**: whether the layers stack to the left (`POSITIVE`) or right (`NEGATIVE`) of the reference line, looking along the wall.
- **OffsetFromReferenceLine**: how far the first layer starts from the reference line.

Bonsai builds the wall's 3D shape from these values. You never set the thickness on a wall itself. Change the layers in the type, and every wall of that type regenerates.

### The reference line and offsets

Each wall has a reference line, the line you draw. When you draw, Bonsai's **Offset** setting decides which face of the wall lies on that line:

| Offset | Line runs along |
| --- | --- |
| **Exterior** | The face of the first layer |
| **Centreline** | The middle of the wall |
| **Interior** | The face of the last layer |

The reference building's grid marks the outside face of the building, so we'll draw with **Exterior**, the default.

## Create the exterior wall type

If you're starting here, open [`11-libraries.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/11-libraries.ifc).

The reference building's exterior walls are a typical central European build-up: calcium silicate masonry with external insulation and render.

| Layer (outside to inside) | Material | Thickness |
| --- | --- | --- |
| 1 | Render | 10 mm |
| 2 | Mineral wool | 140 mm |
| 3 | Calcium silicate masonry | 175 mm |
| 4 | Gypsum plaster | 15 mm |
| | **Total** | **340 mm** |

### Add the materials

1. Open *Properties › Geometry and Materials*, and scroll to the **Materials** panel.
2. Click the **load** icon on the right to show the project's materials, grouped by category.
3. Click **+** and enter the **Name** and, optionally, a **Category**. Add the four materials in the table. The reference project gives *Calcium silicate masonry* the category `block` and *Gypsum plaster* the category `gypsum`. These are among the category names IFC recommends, which other software can recognise. It leaves the other two uncategorised.

![Screenshot 12-01 · The Materials panel, grouped by category](../images/12-01-materials-panel.png){ width="612" }

### Duplicate a type

The quickest way to a new wall type is to copy one you already have. WAL200, from [Chapter 11](../../part-2-project-setup/11-libraries.md), is a single 200 mm layer: a good blank to start from.

1. In the toolbar on the left of the 3D Viewport, click the **Wall Tool** (the green wall icon).
2. Press ++n++ to open the Viewport sidebar, and click its **Tool** tab. The **Active Tool** panel shows the wall type drop-down, the wall height, and **Launch Type Manager**.
3. Click **Launch Type Manager**. It shows one card per wall type.
4. Click the **gear** on the WAL200 card, and choose **Duplicate Type**.

![Screenshot 12-02 · The Type Manager, with the gear on the WAL200 card highlighted](../images/12-02-type-manager.png){ width="848" }

![Screenshot 12-03 · The type menu](../images/12-03-type-menu.png){ width="510" }

Bonsai adds a copy called *Unnamed* and makes it the active type. Click the gear on the new card, choose **Rename Type**, and name it `EW-340` (exterior wall, 340 mm). Click **Close**.

### The Type Manager in full

The Type Manager lists every type of the tool's class, a page at a time.

| Control | What it does |
| --- | --- |
| *N Wall Types*, with a gear | How many types there are. The gear has one item, **Purge Unused Types**, which deletes every type with no occurrences. Check before you use it |
| **Create New Wall Type** | Makes a new, empty type and asks for its name and other settings |
| Search field | Filters the cards by name |
| **Page** and the arrows | Moves between pages of cards |
| A card's name, description, picture or predefined type | Makes that type the active one for drawing. The active card says **Active** |
| A card's gear | **Rename Type**, **Select Type** (selects the type object), **Duplicate Type** and **Remove Type** |
| Refresh, under a missing picture | Redraws the type's thumbnail |

**Close** closes the manager.

The copy has its own material layer set, so you can change it without touching WAL200. You'll give it its real layers once you've drawn some walls, so you can watch them change.

## The Wall Tool's settings

With the Wall Tool active, its settings show in the **tool header** across the top of the Viewport, in short form, and in full in the sidebar's **Tool** tab. With nothing selected, they are:

| Setting | What it does |
| --- | --- |
| Container line | The storey new walls go into, the same as **Default** in Spatial Decomposition |
| Type picture, name and drop-down | The active wall type. Click the picture or name to open the Type Manager. The arrow beside the name opens a quick list |
| **Add** | Starts drawing, the same as ++shift+a++ |
| **Relative Level** (RL) | How far above the storey the walls start. Use it for a wall that sits on a plinth, for example |
| **Height** (H) | The height of new walls |
| **Slope** (A) | Tilts new walls, for a leaning façade. Leave it at 0 for vertical walls |

### Keys while drawing

The status bar shows the keys while you draw, with the current **Direction**, **Offset Type** and **Offset Value** on the right.

| Key | What it does |
| --- | --- |
| Click | Places a point |
| Typing a number | Enters it in the active field: **Distance** first |
| ++tab++ | Moves to the next field: **Distance**, then **Angle** |
| ++d++ | Starts typing a distance |
| ++a++ | Locks the angle |
| ++shift++ + mouse wheel | Steps the angle up or down |
| ++x++, ++y++ | Locks the direction to the X or Y axis. Press again to unlock |
| ++m++ | Switches between snap points when several are close together |
| ++o++ | Cycles the offset: **Exterior**, **Centreline**, **Interior** |
| ++f++ | Flips which side of the line the layers go |
| ++c++ | Closes the outline back to the first point |
| ++backspace++ | Removes the last point |
| ++enter++ or right-click | Finishes and creates the walls |
| ++esc++ | Cancels |

## Draw the ground-floor walls

The walls go round the outside of the grid, from A/01 to A/04, C/04, C/01 and back.

1. In *Project Overview › Spatial Decomposition*, check that it reads **Default: Ground Floor**.
2. Press ++7++ on the numeric keypad for the top view.
3. With the **Wall Tool** active, check that **EW-340** is selected in the type drop-down. Set **Height** to `4` m, the ground floor's floor-to-floor height. Leave **Relative Level** at 0.
4. Move the mouse over the Viewport and press ++shift+a++. Bonsai starts drawing a polyline. The status bar at the bottom of the window lists the keys you can use.
5. Hover over grid intersection A/01 until the snap marker appears there, and click. That's the first point.
6. Type `18`. The number goes into the **Distance** field. Press ++tab++ to move to **Angle**, type `0`, and press ++enter++. The first wall runs 18 m along grid line A.
7. Type `12`, press ++tab++, type `270`, and press ++enter++.
8. Type `18`, press ++tab++, type `270`, and press ++enter++.
9. Press ++c++ to close the polyline back to the first point.
10. Press ++enter++ to create the walls.

![Screenshot 12-04 · The closed polyline before the walls are created](../images/12-04-drawing-the-polyline.png){ width="850" }

![Screenshot 12-05 · The polyline tool's status bar, in three rows: its keys, then the current settings, ending with the offset type and value](../images/12-05-polyline-status-bar.png){ width="780" }

!!! note "How the angle works"
    For the first segment, the angle is measured from the X axis. For every segment after that, it's measured from the previous one. In this edition, `270` turns left and `90` turns right. Bonsai then labels a left turn as −90° on screen. Watch the preview before you press ++enter++: if the line points the wrong way, press ++backspace++ to remove the last point and type it again.

Bonsai creates four walls on the Ground Floor and joins them at the corners. Because you drew the outline counter-clockwise with the **Exterior** offset, each wall's outside face lies on its grid line and the layers build inward.

!!! tip "Drawing with the mouse"
    You don't have to type. Moving the mouse shows the distance and angle live, and clicking places a point. The status bar lists the extra controls: ++x++ and ++y++ lock the direction to an axis, ++o++ cycles the offset, ++f++ flips which side the layers go, and ++backspace++ removes the last point.

## Give the type its real layers

1. Click any one of the new walls.
2. In *Properties › Geometry and Materials › Object Materials*, the panel starts with **Inherited Material**: the wall gets its layers from its type. It shows the name of the type's layer set, which is empty for now, so it reads *Unnamed*. Click the **edit** icon (pencil).
3. Under **Material Layers**, the existing 200 mm layer is listed between **Interior** at the top and **Exterior** at the bottom. Click its **edit** icon, set its material to *Render*, its **LayerThickness** to `0.01` and its **Name** to `Render`, and click the tick to save the layer.
4. In the drop-down above the list, choose *Mineral wool* and click **+**. A new layer is added on the inside. Edit it as before: `0.14` m, name *Mineral wool*.
5. Add *Calcium silicate masonry* (`0.175` m) and *Gypsum plaster* (`0.015` m) the same way.
6. In **LayerSetName**, type `EW-340`.
7. Click the **tick** at the top of the panel to save.

![Screenshot 12-06 · EW-340's four layers, from exterior to interior](../images/12-06-material-layers.png){ width="612" }

All four walls grow from 200 mm to 340 mm at once, and the corners still meet, because they're all occurrences of EW-340.

The arrows on each layer row move it up or down. The copy icon duplicates a layer, and the **×** removes it.

![Screenshot 12-07 · The ground-floor walls](../images/12-07-ground-floor-walls.png){ width="700" }

## Copy the walls to the upper floors

Levels 1 and 2 have the same outline, so copy the walls instead of drawing them again.

1. Select the four ground-floor walls: click one, then ++shift++-click the others.
2. In *Project Overview › Spatial Decomposition*, click **Level 1** in the list to highlight it.
3. In the row of buttons under the **Class › Type › Occurrence** drop-down, click **Copy to Container**. Hover over the buttons to find it.
4. Highlight **Level 2** and click **Copy to Container** again.

Bonsai places each copy at the same position relative to its new storey, so the Level 1 walls start at +4.000 and the Level 2 walls at +7.200.

### Set the height

The copies are still 4 m high, but the office floors are 3.2 m floor-to-floor.

1. Select the eight upper walls.
2. With the **Wall Tool** active, the sidebar shows **Wall Edit Tools**. Set **Height** to `3.2` m and click the **refresh** icon next to it.

![Screenshot 12-08 · Wall Edit Tools for the selected walls, in the starting state: Height still reads 4 m, before you set 3.2](../images/12-08-wall-edit-tools.png){ width="365" }

### Join the copied corners

**Copy to Container** copies the walls but not the joins between them (checked on Bonsai 0.9.0post1). The corners look right, but if you later lengthen one wall, its neighbour won't follow.

To join them again, select two walls that meet at a corner and press ++shift+t++ (**Trim** in the Wall Edit Tools panel). Do this for each of the four corners on both floors.

![Screenshot 12-09 · Exterior walls on all three storeys](../images/12-09-walls-on-three-storeys.png){ width="480" }

## Wall Edit Tools in full

Select a wall and the Wall Tool's settings change to **Wall Edit Tools**. The same tools work in the tool header, and each has a shortcut that works with the pointer over the Viewport.

**Parameter Adjustments.** Change a value and click the refresh button beside it to apply it to the selected walls:

| Setting | What it changes |
| --- | --- |
| **Height** | The walls' height |
| **Length** | The walls' length, measured from their start |
| **Slope** | How far the walls lean |
| **Offset** | Which face lies on the reference line: **Exterior**, **Centreline** or **Interior** |

**Operations:**

| Operation | Shortcut | What it does |
| --- | --- | --- |
| **Extend** | ++shift+e++ | Extends or shortens the wall to the 3D cursor |
| **Extend Height** | ++ctrl+e++ | Extends the wall's height to the 3D cursor's height |
| **Trim** | ++shift+t++ | Joins two selected walls at a corner |
| **Unjoin Walls** | ++shift+u++ | Removes the joins from the selected walls |
| **Merge** | ++shift+m++ | Merges two walls in line into one. Select exactly two |
| **Split** | ++shift+k++ | Splits the wall in two at the 3D cursor |
| **Rotate 90** | ++shift+r++ | Rotates the wall 90° |
| **Add From Closed Loop** | ++shift+a++ | Only when a slab type is active: makes a slab from a closed ring of selected walls |
| **Flip** | ++shift+f++ | Flips the wall so its layers face the other way |
| **Regen** | ++shift+g++ | Rebuilds the wall's geometry from its type and joins |
| **Add Void** | ++shift+o++ | Adds an opening to the wall. With a second object selected, **Apply Void** cuts that object's shape out of the wall instead ([Chapter 15](../15-openings-doors-windows.md)) |

**Align.** Moves the selected walls so the chosen face lines up with the active wall:

| Operation | Shortcut |
| --- | --- |
| **Exterior** | ++shift+x++ |
| **Centreline** | ++shift+c++ |
| **Interior** | ++shift+v++ |
| **Mirror** | ++shift+m++, when **Merge** doesn't apply |

**Aggregation.** **Assign** (++ctrl+p++) makes the active element the whole that the other selected elements are part of. **Unassign** (++alt+p++) takes them out again. [Chapter 8](../../part-2-project-setup/08-spatial-structure/index.md#fixing-a-spatial-tree-youve-received) describes the same thing in the Aggregates panel.

**Quantity Take-off.** **Perform Quantity Take-off** (++shift+q++) calculates the selected walls' quantities ([Chapter 31](../../part-6-analysis/31-quantity-takeoff.md)).

**Mode.** **Toggle Openings** (++alt+o++) shows or hides the walls' openings for editing. **Decomposition** (++alt+d++) selects everything the wall is made of or contains.

Part 3 uses more of these as the model grows. Interior walls follow the same process: make a type, then draw.

## Common problems

**++shift+a++ does nothing, or adds a Blender object.**
: The Wall Tool isn't active, or the mouse wasn't over the Viewport. Click the Wall Tool in the toolbar first.

**"You need to select a wall type."**
: The type drop-down is empty. Choose a wall type, or create one in the Type Manager.

**The walls are outside the grid.**
: You drew clockwise, so the layers built outward. Undo with ++ctrl+z++ and draw counter-clockwise, or press ++f++ while drawing to flip the side.

**A layer thickness reads 0.009999999776 in the file.**
: The layer editor stores single precision, as the storey elevation did in [Chapter 8](../../part-2-project-setup/08-spatial-structure/index.md#common-problems). You can ignore the difference.

## Checkpoint

[`12-walls.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/12-walls.ifc): the EW-340 wall type with four material layers, and twelve exterior walls: four on each of the Ground Floor (4.0 m high), Level 1 and Level 2 (3.2 m high), joined at every corner.

## Next

[12.1 Wall connections](1-wall-connections.md) looks closer at joins: L and T junctions, the icons on selected walls, and rounded corners. Then [Chapter 13](../13-slabs-and-roofs.md) adds the floor slabs and the roof.

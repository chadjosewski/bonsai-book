---
shots:
- id: 15-01
  file: images/15-01-slab-direction-sense.png
  kind: ui
  size: [1225, 750]
  status: recipe
  checkpoint: 15-slabs
  crop: [3228, 955, 3840, 1330]
  setup: |
    slab = tool.Ifc.get().by_type("IfcSlab")[0]
    obj = tool.Ifc.get_object(slab)
    C.select(obj)
    bpy.ops.bim.enable_editing_assigned_material(obj=obj.name)
    C.tab("GEOMETRY")
    C.properties_width(610)
- id: 15-02
  file: images/15-02-slab-edit-tools.png
  kind: ui
  size: [1224, 1360]
  status: recipe
  checkpoint: 15-slabs
  crop: [3228, 40, 3840, 720]
  teardown: C.tool_panel_off()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.select(tool.Ifc.get_object(tool.Ifc.get().by_type("IfcSlab")[0]))
    C.properties_width(610)
    C.tool_panel("bim.slab_tool")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [18 · Slabs and floors](../v1-5-part-03/018.md).

# 15. Slabs and floors

--8<-- "tested-on.md"

Slabs work like walls that are horizontal instead of vertical: a type with material layers, and occurrences that take their thickness from it. In this chapter you'll make a concrete slab type, add the ground-floor slab and the two upper floors by tracing the walls, and stop the walls at the underside of the slab above. [Chapter 16](16-roofs.md) adds the roof slab the same way.

## Concepts

### Slabs are layered too

An `IfcSlab` has a material layer set just like a wall, but its layers stack vertically. In the slab's `IfcMaterialLayerSetUsage`:

- **LayerSetDirection** is `AXIS3`, the slab's thickness.
- **DirectionSense** decides whether the layers build *up* from the slab's reference plane (`POSITIVE`) or *down* from it (`NEGATIVE`).

For floor slabs, the usual convention is that the top of the structural slab sits at the storey elevation and the slab hangs below it. In Bonsai that means `NEGATIVE`.

### Predefined types

`IfcSlab` has a predefined type that says what kind of slab it is. The ones the reference building uses:

| Predefined type | Use |
| --- | --- |
| `BASESLAB` | A slab on the ground, at the lowest level |
| `FLOOR` | A suspended floor slab |
| `ROOF` | A slab that forms all or part of a roof ([Chapter 16](16-roofs.md)) |

Software downstream uses the predefined type to sort slabs in schedules, to apply different rules (a roof slab needs a different thermal check from a floor), and to filter views. Set it.

## Make the slab type

If you're starting here, open [`14-walls.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/14-walls.ifc).

1. In *Geometry and Materials › Materials*, add a material called `Reinforced concrete`, with the category `concrete`.
2. In the Viewport toolbar, click the **Slab Tool** (the flat green slab icon).
3. In the sidebar's **Tool** tab, click **Launch Type Manager**. Use the gear on the **FLR200** card to **Duplicate Type**, then rename the copy `SL-220`. This is the same procedure as for walls in [Chapter 14](14-walls/index.md#duplicate-a-type).
4. Close the Type Manager. Check that **SL-220** is the active type.

## The Slab Tool's settings

With nothing selected, the Slab Tool's settings in the tool header and the sidebar's **Tool** tab are the same as the Wall Tool's ([Chapter 14](14-walls/index.md#the-wall-tools-settings)), with one setting of its own:

| Setting | What it does |
| --- | --- |
| **Slope** (A) | Tilts new slabs about their X axis, for a ramped floor or a pitched roof. Leave it at 0 for flat slabs |

Drawing an outline with ++shift+a++ uses the same keys as walls, with two differences:

| Key | For slabs |
| --- | --- |
| ++f++ | Flips the layers between building up (**POSITIVE**) and hanging down (**NEGATIVE**) from the outline. Press it once while drawing to get a floor slab that hangs below the storey, instead of fixing it afterwards |
| ++o++ | Cycles which face lies on the outline's level: **Top**, **Center** or **Bottom** |

The status bar shows the current **Direction**, **Offset Type** and **Offset Value** while you draw.

## Add the ground-floor slab

You can draw a slab outline with ++shift+a++ and the same polyline keys as walls. When the outline follows walls you've already drawn, there's a quicker way: select the walls first, and Bonsai traces them.

1. In *Spatial Decomposition*, check that it reads **Default: Ground Floor**.
2. Select the four ground-floor walls.
3. With the **Slab Tool** active and the mouse over the Viewport, press ++shift+a++.

Bonsai adds a slab under the walls, contained in the Ground Floor. It follows the walls' reference lines, which are the outside faces, so the slab is the full 18 m × 12 m footprint.

### Give the type its layer

1. Click the new slab.
2. In *Geometry and Materials › Object Materials*, click the **edit** icon (pencil).
3. Edit the single layer: material *Reinforced concrete*, **LayerThickness** `0.22`, **Name** `Reinforced concrete`.
4. Set **LayerSetName** to `SL-220`.

### Hang the slab below the level

The slab traced from walls builds upwards from the storey elevation, so its top is at +0.220. While the panel is still in edit mode:

1. Set **DirectionSense** to `NEGATIVE`.
2. Click the **tick** at the top of the panel.

!!! warning "Select only the slab"
    Edits in **Object Materials** apply to *every selected element*, not just the one shown in the panel. After you trace a slab, the walls you traced are still selected. If you change DirectionSense then, the walls flip too and jump outside the grid. This was checked on Bonsai 0.9.0post1. Click the slab on its own before you edit it.

    The same behaviour is useful on purpose: once all the slabs exist, you can select all of them and set DirectionSense once.

![Screenshot 15-01 · The slab's layer set usage, with DirectionSense set to NEGATIVE](images/15-01-slab-direction-sense.png){ width="612" }

The slab flips to run from −0.220 to ±0.000. DirectionSense belongs to each slab (the usage), not to the type, so you'll set it on every slab you trace.

## Add the upper slabs

Each slab goes in the storey whose floor it forms.

| Slab | Default container | Walls to select |
| --- | --- | --- |
| Level 1 floor | Level 1 | Level 1 walls |
| Level 2 floor | Level 2 | Level 2 walls |

For each row:

1. In *Spatial Decomposition*, highlight the storey and click **Set Default**.
2. Select the walls in the last column.
3. Press ++shift+a++ with the **Slab Tool** active.
4. Click the new slab on its own, and in **Object Materials** set its **DirectionSense** to `NEGATIVE`.

When you've finished, set the default container back to **Ground Floor**.

The new slabs are occurrences of SL-220, so they already have the 220 mm concrete layer. The three slabs now sit with their tops at ±0.000, +4.000 and +7.200.

## Stop the walls under the slabs

The walls were drawn floor-to-floor, so each storey's walls run 220 mm into the slab above. That double-counts concrete and masonry in quantities, and shows up as a clash. Trim them.

1. Select the four ground-floor walls.
2. ++shift++-click the Level 1 slab last, so it's the active object.
3. Press ++shift+e++, or click **Extend To Underside** in the sidebar.

The walls now stop at +3.780, the underside of the slab. Repeat for the Level 1 walls with the Level 2 slab. The Level 2 walls wait for the roof slab in [Chapter 16](16-roofs.md).


!!! note "Where the slab edge goes"
    The slabs in this chapter run to the outside face of the walls, so the slab edge shows on the facade between floors. In a real building with external insulation, the insulation and render would run continuously past the slab edge. You can model that by making the slabs stop at the masonry and running the insulation as a separate layer or covering. Part 3 keeps the simpler version.

## Set the predefined types

1. Click the ground-floor slab.
2. In *Object Information › Object Attributes*, click the **edit** icon (pencil).
3. Set **PredefinedType** to `BASESLAB`, and click **Save Attributes**.
4. Repeat for the other slabs: `FLOOR` for Level 1 and Level 2.

## Slab Edit Tools

With a slab selected and the **Slab Tool** active, the sidebar shows **Slab Edit Tools**:

![Screenshot 15-02 · Slab Edit Tools](images/15-02-slab-edit-tools.png){ width="365" }

| Tool | Shortcut | What it does |
| --- | --- | --- |
| **Angle**, with refresh | | Tilts the selected slabs to this angle |
| **Extend To Underside** | ++shift+e++ | Only with walls selected too: stops the walls at the underside of the active slab |
| **Add From Perimeter** | ++shift+a++ | Only when a wall type is active: adds walls along the slab's edges |
| **Add Void** | ++shift+o++ | Cuts an opening through the slab. [Chapter 19](19-stairs-and-railings.md) uses it for the stair |
| **Regen** | ++shift+g++ | Rebuilds the slab's geometry |
| **Exterior**, **Centreline**, **Interior**, **Mirror** | ++shift+x++, ++shift+c++, ++shift+v++, ++shift+m++ | Lines up the selected elements with the active one, or mirrors them |
| **Assign**, **Unassign** | ++ctrl+p++, ++alt+p++ | Adds the selected elements to, or removes them from, the active element as parts of it |
| **Perform Quantity Take-off** | ++shift+q++ | Calculates the slab's area and volume. Part 4 covers quantities |
| **Edit Profile** | ++shift+e++, with only the slab selected | Edits the slab outline in 2D, for example to add a notch. ++tab++ saves |
| **Toggle Openings** | ++alt+o++ | Shows or hides the slab's openings for editing |
| **Decomposition** | ++alt+d++ | Selects everything the slab is made of or contains |

## Common problems

**++shift+a++ starts a polyline instead of tracing the walls.**
: No walls were selected, or the selection wasn't a closed loop of joined walls. Bonsai warns: "Please select a closed loop of walls". Check the corners are joined: see [Chapter 14](14-walls/index.md#join-the-copied-corners).

**The slab is in the wrong storey.**
: The slab goes into the default container, not the storey of the walls you selected. Set the default container first.

**Extend To Underside did nothing.**
: The slab must be the *active* object (selected last), and the walls must be selected too.

## Checkpoint

[`15-slabs.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/15-slabs.ifc): everything from Chapter 14 plus the SL-220 slab type and three slabs (`BASESLAB` and two `FLOOR`) with tops at the storey elevations, and the ground-floor and Level 1 walls trimmed to the underside of the slab above.

## Next

[Chapter 16](16-roofs.md) puts the roof on: a roof slab, and the Level 2 walls stopped under it.

---
shots:
- id: 11-03
  file: images/11-03-adjust-last-operation.png
  kind: ui
  status: manual
- id: 11-01
  file: images/11-01-grid-top-view.png
  kind: ui
  size: [1390, 1120]
  status: recipe
  checkpoint: 11-grids
  crop: [1160, 403, 2681, 1629]
  annotate:
    items:
    - badge: '01'
      at: [240, 60]
    - badge: '02'
      at: [565, 60]
    - badge: '03'
      at: [885, 60]
    - badge: '04'
      at: [1207, 60]
    - badge: C
      at: [60, 250]
    - badge: B
      at: [60, 570]
    - badge: A
      at: [60, 892]
    - label: 6 m centres both ways
      at: [572, 1070]
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    C.view((9, 6, 0), azimuth=0, elevation=90, distance=30, overlays=True)
    win, area, region = C.v3()
    area.spaces[0].region_3d.view_perspective = "ORTHO"
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [12 · Grids, levels and reference geometry](../v1-5-part-02/012.md).

# 11. Grids and levels

--8<-- "tested-on.md"

A structural grid is the frame everyone on a project refers to: "the column at B/03", "the wall between grids 01 and 02". In IFC the grid is a real object, `IfcGrid`, that travels with the model, so a structural engineer opening your file sees the same lines and labels you do. In this chapter you'll add the reference building's grid.

## Concepts

An `IfcGrid` is made of axes (`IfcGridAxis`). Each axis is a line with a tag, such as `A` or `03`. The axes are grouped in two directions:

- **U axes** run parallel to X and are spaced along Y. Bonsai tags them with letters: A, B, C…
- **V axes** run parallel to Y and are spaced along X. Bonsai tags them with zero-padded numbers: 01, 02, 03…

Like any other element, the grid is contained in a storey. Bonsai puts it in the default container, which for the reference building is the Ground Floor.

!!! note "Levels"
    Many CAD tools have a separate "level" object for horizontal datums. In IFC, the storeys you set up in [Chapter 10](10-spatial-structure/index.md) *are* the levels. There's nothing more to add for the reference building.

## Add the grid

The reference building is 18 m × 12 m: four grid lines at 6 m along X (01–04) and three at 6 m along Y (A–C). Carry on in your file from Chapter 10, or open [`10-spatial-structure.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/10-spatial-structure.ifc) if you're starting here. Either way, use **Save IFC Project As** now to save it as `11-grids.ifc` (or a name of your own), so the Chapter 10 file stays as it was.

1. Check that *Project Overview › Spatial Decomposition* reads **Default: Ground Floor**.
2. Make sure you're in Object Mode, with nothing selected.
3. Below the spatial tree, open **Grids** and click **Add Grids**.
4. Bonsai adds a 3 × 3 grid at 10 m. Open the **Adjust Last Operation** panel in the bottom-left corner of the 3D Viewport (or press ++f9++) and set:
    - **U Spacing**: 6 m
    - **Number of U Grids**: 3
    - **V Spacing**: 6 m
    - **Number of V Grids**: 4

    ![Adjust Last Operation after Add Grids (here opened with F9): 3 U grids become axes A–C, 4 V grids become axes 01–04, all 6 m apart](images/11-03-adjust-last-operation.png){ width="760" }

Each axis line runs 2 m past the outermost grid on each side, so the tags at both ends sit clear of the building.

Press ++7++ on the numeric keypad for a top view, then hover over the Viewport and press ++home++ to fit the grid on screen.

![Screenshot 11-01 · The reference grid from above, with axis tags labelled](images/11-01-grid-top-view.png){ width="695" }

The Outliner now has an **IfcGrid/Grid** object and seven **IfcGridAxis** objects, tagged A–C and 01–04.

!!! warning "Adjust it now"
    The **Adjust Last Operation** panel only works for the operation you just did. Once you do something else, the panel changes, and you'd have to delete the grid and add it again.

## The Grids panel

The **Grids** panel, in *Project Overview › Spatial*, has just three controls:

| Control | What it does |
| --- | --- |
| **Add Grids** | Adds a new grid in the default container, with the spacing and number of axes you set in **Adjust Last Operation**: **U Spacing**, **Number of U Grids**, **V Spacing** and **Number of V Grids** |
| Eye, in the header | Shows or hides every grid in the model |
| Padlock, in the header | Stops grid axes from being selected by accident |

## Change an axis

Each axis is an object of its own, so you can change one without touching the others. Unlock the grid first (the padlock in the **Grids** header), then click the axis.

- **Rename it:** in *Object Information › Object Attributes*, click **Edit** and change **AxisTag**. **SameSense** says whether the axis runs in the same direction as its line was drawn. Leave it alone.
- **Move or lengthen it:** press ++tab++ to enter IFC Edit Mode, move the end points, and press ++tab++ again to save. Bonsai writes the new line back to the grid.
- **Delete it:** press ++x++. Bonsai won't delete the last U or last V axis of a grid. Delete the whole grid instead.

Lock the grid again when you've finished.

## Naming conventions

The reference building uses Bonsai's defaults: letters for one direction, numbers for the other. That convention is common but not universal, and some offices swap the two or skip letters that look like numbers, such as I and O. Follow the project's standard if it has one, and keep the tags short. People read them off drawings and say them aloud on site.

## Common problems

**Add Grids is greyed out.**
: You're in Edit Mode. Press ++tab++ to go back to Object Mode.

**The Adjust Last Operation panel is missing.**
: You did something after adding the grid, or the panel is collapsed. If it's collapsed, click its header. If it's gone, delete **IfcGrid/Grid** and its axes, and add the grid again.

## Checkpoint

[`11-grids.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/11-grids.ifc): everything from Chapter 10 plus a grid with axes A–C and 01–04 at 6 m centres, contained in the Ground Floor.

## Next

[Chapter 12](12-georeferencing.md) places the building at its real-world location.

---
shots:
- id: 20-01
  file: images/20-01-covering-tool.png
  kind: ui
  size: [730, 780]
  status: manual
- id: 20-02
  file: images/20-02-finishes-cutaway.png
  kind: ui
  size: [1470, 980]
  status: recipe
  checkpoint: 20-coverings
  crop: [803, 407, 3222, 2019]
  annotate:
    items:
    - label: Roof build-up RF-260
      at: [650, 115]
    - label: Level 2 floor finish FL-80
      at: [900, 470]
  setup: |
    import bonsai.tool as tool
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    C.restore_panels()
    C.properties_width(610)
    # Hide the south walls, and the doors and windows in them, (those whose bounding box sits on y ~ 0) so the floor finish and roof show.
    from mathutils import Vector
    for o in bpy.context.view_layer.objects:
        e = tool.Ifc.get_entity(o)
        if e is None or not e.is_a("IfcElement") or e.is_a("IfcSlab") or e.is_a("IfcCovering"):
            continue
        ys = [(o.matrix_world @ Vector(c)).y for c in o.bound_box]
        o.hide_set(max(ys) < 1.0)
    C.view((4, 5, 8.2), azimuth=20, elevation=12, distance=13, overlays=True)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [23 · Coverings and finishes](../v1-5-part-03/023.md).

# 20. Coverings and finishes

--8<-- "tested-on.md"

Structure isn't what people walk on. In this chapter you'll add the floor finishes on all three storeys and the roof build-up on top of the roof slab, as `IfcCovering` elements with their own material layers.

## Concepts

### Composite element or separate covering?

There are two ways to model a finish:

| Approach | How | Good for |
| --- | --- | --- |
| **In the element** | Add the finish as a layer in the wall or slab type, as you did with render and plaster in [Chapter 14](14-walls/index.md) | Finishes that always go with that element, are built by the same trade, and that you won't count separately |
| **Separate covering** | Model an `IfcCovering` over the element, with its own type and layers | Finishes that vary from room to room, are installed by a different trade or at a different time, or that you need to quantify on their own |

The reference building uses both: wall render and plaster are layers of EW-340, and the floor finishes and roof build-up are coverings. The tiles in the shop and the offices are laid by a fit-out contractor after the shell is finished, and they're priced per square metre. As separate coverings, they come out of the model as their own line in a quantity take-off.

### Covering types

`IfcCovering` has a predefined type for each kind of finish. The ones you'll meet most:

| Predefined type | Use |
| --- | --- |
| `FLOORING` | Floor finishes, screeds |
| `CEILING` | Suspended or applied ceilings |
| `CLADDING` | External cladding |
| `ROOFING` | Roof build-ups and coverings |
| `INSULATION` | Insulation modelled on its own |

### Levels and finishes

The storey elevations in this book are the tops of the *structural* slabs. Floor finishes sit on top, so the finished floor level of the ground floor is +0.080. Many offices define storey elevations at the finished floor level instead. Either works, as long as the whole team uses the same convention and writes it down.

## Make the covering types

If you're starting here, open [`19-stair.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/19-stair.ifc).

1. Add these materials in *Geometry and Materials › Materials*: `Cement screed` (category `concrete`), `Ceramic tiles`, `EPS insulation` (category `plastic`), `Bituminous membrane` and `Gravel` (category `stone`).
2. Click the **Covering Tool** in the toolbar, and launch the Type Manager.
3. Click **Create New IfcCoveringType** and make two types. Set **Representation** to **Horizontal Layers**, so they're layered like slabs:

| Name | Description | Predefined Type |
| --- | --- | --- |
| `FL-80` | Floor finish: screed and tiles | `FLOORING` |
| `RF-260` | Roof build-up: insulation, membrane, gravel | `ROOFING` |

Each starts with a single 100 mm placeholder layer.

## The Covering Tool in full

The Covering Tool doesn't use the polyline drawing you've used for walls and slabs. Its settings, in the tool header and the sidebar's **Tool** tab, are:

| Setting or button | What it does |
| --- | --- |
| Type picture, name and Type Manager | The active covering type, as for the other tools |
| **RL** | The height above the storey at which Bonsai cuts through the walls to find the room outlines. Default 1 m |
| **Ceiling Height** | How far above the storey ceilings go. Default 2.7 m |
| **Add** (++shift+a++) | Adds a covering of the active type. With walls selected, it traces them, as for slabs |
| **Add Flooring From Cursor** | Finds the room around the 3D cursor and fills it with flooring. Put the cursor inside the room first |
| **Add Ceiling From Cursor** | The same for a ceiling, at **Ceiling Height** |
| **Add Flooring From Walls** | Fills the area enclosed by the selected walls with flooring, inside their inner faces |
| **Add Ceiling From Walls** | The same for a ceiling |
| **Regen** (++shift+g++) | Rebuilds the selected coverings' outlines, after the walls around them have moved |

All the buttons are always shown. Those that don't suit the active type or the selection are greyed out: the flooring buttons need a `FLOORING` type, for example, and the ones that work from walls need a wall to be the active object. The panel shows ++shift+a++ beside each button, but the key itself runs **Add**.

## Add the floor finishes

The floor finish should cover the inside of the building, up to the inner face of the walls, not run underneath them. Bonsai has a tool for exactly that.

1. Check that the default container is **Ground Floor**.
2. Select the four ground-floor walls.
3. With the **Covering Tool** active and **FL-80** selected, click **Add Flooring From Walls** in the sidebar.

![Screenshot 20-01 · The Covering Tool, with Add Flooring From Walls highlighted](images/20-01-covering-tool.png){ width="365" }

Bonsai finds the area enclosed by the selected walls and fills it with a flooring covering, 0.34 m in from the grid on every side. It looks for the walls at a height of **RL** (1 m by default) above the default container, so the cut passes through the walls, not the slab.

Now give FL-80 its layers. Click the new covering on its own, and in **Object Materials** set two layers, as for walls and slabs:

| Layer | Material | Thickness |
| --- | --- | --- |
| 1 | Cement screed | 70 mm |
| 2 | Ceramic tiles | 10 mm |

Set **LayerSetName** to `FL-80`. The covering builds upwards from the slab, so the floor finish runs from ±0.000 to +0.080.

Repeat **Add Flooring From Walls** for Level 1 and Level 2, with the matching storey as the default container and that storey's walls selected.

### Cut the stairwell out of the Level 1 finish

The Level 1 covering doesn't know about the stairwell, so it covers the hole. Cut it the same way as the slab in [Chapter 19](19-stairs-and-railings.md#cut-the-stairwell): a cube at the stairwell (location `14.33`, `11.06`, `4.04`; dimensions `6.66`, `1.2`, `0.3`), then select the Level 1 covering and the cube and press ++shift+o++.

Now the stair and the finishes meet. In section, along the flight:

| Where | Structure | Finish | Stair |
| --- | --- | --- | --- |
| Foot of the stair | Ground slab top ±0.000 | Floor finish top +0.080 | Bottom of the first riser +0.080 |
| Head of the stair | Level 1 slab top +4.000, edge at x = 11.0 | Floor finish top +4.080, cut back to x = 11.0 | Top step +4.080, ending at x = 11.0 |

So you step off the stair onto the finish at the same level at both ends, with no gap at the stairwell's edge. The concrete flight's sloping underside starts below the foot, about 0.17 m down into the ground slab: that's deliberate, the flight bearing on the slab, and the two overlap only in the model. If you changed the stair in [Chapter 19](19-stairs-and-railings.md), check both ends again: the first and last risers should be the same height as the others.

## Add the roof build-up

The roof build-up covers the whole roof, edge to edge. Trace it like a slab:

1. Set the default container to **Roof**.
2. Select the four Level 2 walls.
3. With the **Covering Tool** active and **RF-260** selected, press ++shift+a++ over the Viewport.
4. Click the new covering on its own, and set its layers: `EPS insulation` 200 mm, `Bituminous membrane` 10 mm, `Gravel` 50 mm. Set **LayerSetName** to `RF-260`.

The build-up runs from +10.400 to +10.660, on top of the roof slab.

Set the default container back to **Ground Floor**.

![Screenshot 20-02 · Floor finish and roof build-up, with the south walls hidden](images/20-02-finishes-cutaway.png){ width="735" }

!!! note "This roof is simplified"
    A real flat roof also has a vapour control layer, falls to drain the water, upstands at the edges, and outlets. Those are details for the construction drawings, and some (falls in particular) are better shown in 2D than modelled. Part 5 covers drawings.

## Ceilings

**Add Ceiling From Walls** works the same way as flooring, placing a `CEILING` covering at **Ceiling Height** above the storey. The reference building's offices use exposed concrete soffits, so there are no ceilings to add.

## Common problems

**Add Flooring From Walls is greyed out.**
: The active object must be a wall, and the active covering type must be a `FLOORING` type.

**The flooring covers the whole footprint, including under the walls.**
: Bonsai couldn't find an enclosed area at the cut height. Check that the walls are joined at every corner, and that **RL** cuts through the walls (not through a window opening or above the walls).

**The finish is inside the slab.**
: Check the covering's DirectionSense in **Object Materials**: `POSITIVE` builds upwards from the storey.

## Checkpoint

[`20-coverings.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/20-coverings.ifc): everything from Chapter 19 plus covering types FL-80 (screed and tiles, 80 mm) and RF-260 (roof build-up, 260 mm), a floor finish on each of the three storeys (with the stairwell cut out on Level 1), and the roof build-up.

## Next

[Chapter 21](21-spaces-and-zones/index.md) divides the floors into spaces.

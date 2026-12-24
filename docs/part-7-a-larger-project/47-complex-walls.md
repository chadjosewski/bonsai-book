---
shots:
- id: 47-01
  file: images/47-01-junctions.svg
  kind: diagram
  status: manual
  note: script project/harbour/checks/junction_figure.py on ARC-07-interiors.ifc
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [60 · Partitions, junctions and apartment layouts](../v1-5-part-07/060.md) · [61 · Surveying the existing warehouse](../v1-5-part-07/061.md).

# 47. Complex walls: partitions, sloped and clipped tops, junctions

--8<-- "tested-on.md"

!!! abstract "Open this file now"
    **Start:** `ARC-06-openings.ifc`: Building A's frame, envelope and openings, without interiors. This goes back before Chapters 45 and 46. The warehouse's sloped tops are tried on a throwaway copy of `ARC-08-warehouse-existing.ifc`: open it, try the shed wall below, and close it without saving.

    **At the end:** `ARC-07-interiors.ifc`, with Building A's partitions. It doesn't include the warehouse test.

    Part 7's files are in build order, not chapter order: [Chapter 43's table](43-rheinhafen-quarter-brief.md#how-the-models-are-made) shows the order.

The Foundations tier's walls were simple: an outline, a height, corners that meet. Building A's interiors and the warehouse are less tidy. Partitions run between columns and stop against them, meet each other in T-junctions, and stop under slabs; the warehouse's gables follow its roof; the shed's walls slope down under its lean-to. In this chapter you'll build Building A's partitions and the doors in them, and see how Bonsai joins walls, stops them at columns and clips their tops. By the end you'll have the checkpoint `ARC-07-interiors.ifc`, with the balconies and spaces too.

## Concepts

### Partitions are built last and stop at what's there

A partition carries no load. It's built after the frame, the cores and the façades, and it fills the gaps between them: from the floor to the underside of the slab above, and from one column, wall or partition to the next. So model each length of partition between two fixed things as one wall, not one wall through everything. That's how it's built, how it's priced, and how it stays right when a column moves.

Building A's partitions are `IW-100`: metal studs with two layers of gypsum board each side, 100 mm overall, centred on a grid line or, along grid C, 50 mm north of it, so they're flush with the corridor side of the columns.

### Through walls and butting walls

Where two partitions meet in a T, one runs through and the other stops against it. Decide which runs through before you draw: the longer, or the one that separates more (a tenancy wall before a room wall). Draw the through walls first, then the butting walls up to them.

IFC records how walls meet as `IfcRelConnectsPathElements`, with each wall's end or path named: `ATSTART`, `ATEND` or `ATPATH` for the middle of the through wall. Bonsai writes it when you join walls, and uses it to cut their ends cleanly.

| Join | Hotkey (Wall Tool, walls selected) | What it does |
| --- | --- | --- |
| **Mitre** | ++shift+y++ | Two walls meet at an angle, each cut on the bisector: an L corner |
| **Butt** | ++shift+t++ | The active wall runs through; the other stops at its face: an L or a T |
| **Extend To Wall** | ++shift+e++ (the target wall active) | Extends or trims the selected walls to the active wall's face |
| **Extend To Underside** | ++shift+e++ (a slab or roof active) | Stretches the selected walls up to the slab or roof's underside and clips them to it |
| **Split** | ++shift+k++ | Cuts a wall in two at the 3D cursor |
| **Align** | ++shift+x++, ++shift+v++ | Lines walls up on their outside or inside faces |

### Sloped and clipped tops

A wall's top is flat unless something clips it. **Extend To Underside** takes the walls and a slab or roof: it raises each wall to reach the underside, and clips it there with a half-space, an infinite plane that cuts away everything above it. In IFC the wall's body becomes an `IfcBooleanClippingResult`: its extrusion minus the half-spaces. Bonsai also records the slab or roof the wall is clipped to, as a connection named `TOP`, so if the roof moves, **Regen** (++shift+g++) clips the wall again.

The warehouse's gables ([Chapter 45](45-survey-site-levels-existing-warehouse.md#the-gables-under-the-roof)) are clipped by two roof planes each, which gives the pointed top; the shed's side walls by one, which gives the slope. A partition under a flat slab gets a flat top; under a pitched ceiling, a sloped one.

A *leaning* wall, whose faces aren't vertical, is something else: the Wall Tool's **Slope** setting tilts the wall itself. Nothing in this project leans.

### Where a partition meets the façade

On Levels 1 to 3, a partition along a grid line reaches the façade at a column, which stands inside the curtain wall. Between the column and the glass is 185 mm, too little to build a partition in. The façade contractor closes that gap with a *partition closer*, a strip of the curtain wall's frame, so the partition stops at the column. Don't model the sliver.

## The ground floor's partitions

If you're starting here, open the checkpoint `ARC-06-openings.ifc`: Building A with its windows and doors.

1. Set the default container to **Ground floor**. Click the **Wall Tool**, choose **IW-100** and set **Height** to `4.25`.
2. Draw each length in the table as a wall of its own: press ++shift+a++, click anywhere, type the length at `0`, ++enter++, ++enter++, then set **X**, **Y** and **Rotation Z** in *Placement*. **Direction** `POSITIVE`.

Each wall's origin is the corner on its right-hand face, and it builds to the left, so the ones running north stand 50 mm each side of their grid line.

| Partition | X | Y | Rotation Z | Length |
| --- | --- | --- | --- | --- |
| partition 2, south | 8.05 | 0.785 | 90 | 5.015 |
| partition 2, north | 8.05 | 6.2 | 90 | 4.6 |
| partition 3, south and north | 16.05 | 0.785 and 6.2 | 90 | 5.015 and 4.6 |
| partition 5, south and north | 32.05 | 0.785 and 6.2 | 90 | 5.015 and 4.6 |
| partition 6, south and north | 40.05 | 0.785 and 6.2 | 90 | 5.015 and 4.6 |
| partition C west | 0.785 | 10.8 | 0 | 7.215 |
| partition C centre, west and east | 16 and 24.2 | 10.8 | 0 | 7.8 |
| partition C east | 40 | 10.8 | 0 | 7.215 |
| partition 4 north | 24.05 | 11.0 | 90 | 5.015 |

The partitions on grids 2, 3, 5 and 6 run from the columns on grid A to grid C in two lengths, stopping at the columns on grid B. Along grid C they stop at the columns and at the cores. `partition 4 north` divides the back-of-house rooms, from the partition on grid C to the north façade.

Then the three doors, **DP-100-210**, with the **Door Tool**, centred at x = 4.0, 28.0 and 44.0 in the partitions along grid C. Each leads from a shop into its back-of-house room.

## The offices, Levels 1 to 3

Build Level 1 with **Height** `3.15`, then copy its partitions and doors to Levels 2 and 3, which are the same.

| Partition | X | Y | Rotation Z | Length |
| --- | --- | --- | --- | --- |
| partition 4, three lengths | 24.05 | 0.785, 6.2 and 11.0 | 90 | 5.015, 4.4 and 5.015 |
| partition B, two lengths | 8.2 and 16.2 | 5.95 | 0 | 7.6 |
| partition C | 16 | 10.8 | 0 | 7.8 |
| partition 2 | 8.05 | 6.2 | 90 | 4.6 |

`partition 4` is the tenancy wall between the two offices, so it runs from the columns on grid A to the north façade, stopping only at the columns on its line. The others stop at those columns too, so on these floors no partition meets another. The doors are at x = 8.0, y = 8.4 and x = 24.0, y = 8.4 (from the office lobby into each office), and x = 20.0 along grid C (into the meeting room).

## The apartments, Levels 4 and 5

Build Level 4 with **Height** `3.15`, copy to Level 5, and set the copies' **Height** to `3.12`, under the thicker roof slab.

| Partition | X | Y | Rotation Z | Length |
| --- | --- | --- | --- | --- |
| partition 2, two lengths | 8.05 | 0.785 and 6.2 | 90 | 5.015 and 10.215 |
| partition 6, two lengths | 40.05 | 0.785 and 6.2 | 90 | 5.015 and 4.6 |
| partition 4 | 24.05 | 0.785 | 90 | 5.015 |
| partition B, four lengths | 8.2, 16.2, 24.2, 32.2 | 5.95 | 0 | 7.6 |
| partition C, two lengths | 8.05 and 24.2 | 10.8 | 0 | 15.75 and 7.8 |
| partition 2-room | 20.05 | 10.9 | 90 | 5.515 |

Above Level 3 the west core has ended, so `partition 2` runs past grid C to the façade. The doors are into the four large apartments from the corridor (x = 8.0 and 40.0 at y = 8.4; x = 18.0 and 30.0 on grid B) and into the two small ones (x = 14.0 and 26.0 on grid C).

## Junctions, checked

The tables give every partition its final length, so the junctions are already right in plan. Most partitions end at a column, a core or the façade, and Bonsai doesn't join walls to those. Where two partitions meet, record the junction as a join, so a later change keeps it.

Which are they? Rather than read them off the plans, find them. [`checks/find_junctions.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/checks/find_junctions.py) takes each storey's `IW-100` partitions, finds the pairs whose plan outlines touch, works out from which ends touch whether it's a T (one wall's end on the other's side) or a corner (two ends), and says whether a join records it. On your model, with the partitions drawn and no joins recorded yet:

```text
$ python find_junctions.py my-interiors.ifc
  Ground floor  Ground floor partition 2 1 and Ground floor partition C west 1 meet at a corner  <- not recorded
  Ground floor  Ground floor partition 3 1 and Ground floor partition C centre 2 meet at a corner  <- not recorded
  Ground floor  Ground floor partition 5 1 and Ground floor partition C centre 1 meet at a corner  <- not recorded
  Ground floor  Ground floor partition 6 1 and Ground floor partition C east 1 meet at a corner  <- not recorded
Ground floor: 13 partitions, 4 junctions, 0 recorded
Level 1: 7 partitions, 0 junctions, 0 recorded
…
  Level 4       Level 4 partition C 2 butts Level 4 partition 2 2  <- not recorded
  Level 4       Level 4 partition 2-room 1 butts Level 4 partition C 2  <- not recorded
Level 4: 12 partitions, 2 junctions, 0 recorded
…
8 junctions, 8 not recorded
```

![Figure 47-01 · Ground floor and Level 4 in plan, the IW-100 partitions dark: squares mark the ground floor's four corners, circles Level 4's two Ts. Level 5 is laid out as Level 4 and has the same two](images/47-01-junctions.svg)

So there are eight: four corners on the ground floor, where each back-of-house room's side partition meets the partition along grid C, and two Ts on each of Levels 4 and 5, where the corridor wall meets `partition 2` and the 2-room apartments' dividing wall meets the corridor wall. The office floors have none: everything there stops at a column.

Cutting each partition to length against what's already built gets the geometry right, but records nothing: a join is a relationship, not a shape. Record them:

1. **A T.** Select the butting partition, then ++shift++-click the one it meets, so that one is active. With the **Wall Tool** active, press ++shift+e++ (**Extend**). The active wall runs through; the other is trimmed or extended to its face, and the join records it as the wall running through.
2. **A corner.** Select both partitions and press ++shift+t++ (**Butt**), the L join of [Chapter 14.1](../part-3-building-elements/14-walls/1-wall-connections.md#three-ways-two-walls-meet).

Use the right one. ++shift+t++ on a T makes it a corner: tested with IfcOpenShell's `connect_wall`, which **Butt** uses, the two Ts on Level 4 were recorded as ends meeting, `ATSTART` to `ATSTART`: a corner, which isn't what's built. Check what a join recorded in the wall's *Connections* panel.

[`checks/junction_figure.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/checks/junction_figure.py) draws Figure 47-01 from the same test; change its `STOREYS` to draw others.

Then run the script again: it should end with `8 junctions, 0 not recorded`. A partition added later that touches another shows up as a new line, not recorded, which is the reminder to join it.

## Tops under slabs and roofs

Every partition here stops at a flat slab, at the storey's height. If a slab above were sloped, or you weren't sure of its thickness, you'd use **Extend To Underside**: select the partitions, then the slab last, and press ++shift+e++. Try it on the warehouse:

1. Select `Shed wall east` and look at its body in *Geometry and Materials › Representations*: its type is *Clipping*, not *SweptSolid*.
2. Move the shed's roof up 0.5 m (**Z** `4.5`). With the **Slab Tool** active and the roof selected, press ++shift+g++ (**Regen**). Bonsai rebuilds the roof and clips the walls connected to it again: their tops follow.
3. Undo both.

## The rest of the checkpoint

`ARC-07-interiors.ifc` also has the apartments' balconies and railings and every room as a space. They use tools you know:

| Element | How |
| --- | --- |
| Balconies, Levels 4 and 5 | **Slab Tool**, `BS-200`, **Direction** `NEGATIVE`, with their tops 0.1 m below the floor (**Z** 14.6 and 18.0). Six per floor, one per apartment, 1.8 m deep, each in front of its living room and spanning the room's two openings, a French window and a balcony door. No two touch: neighbours stand 1.0 m apart. On the south, the two middle ones run from x 16.5 to 23.5 and 24.5 to 31.5, and the two end ones stop at x 7.5 and start again at 40.5, wrapping the corners back to grid B. On the north, over the yard, the 2-room apartments' run from x 12.5 to 19.5 and 20.5 to 27.5 |
| Balcony balustrades | Upright steel bars, 1.1 m high, along each balcony's free edges, its two ends included, 40 mm in. See [Make a railing of upright bars](#make-a-railing-of-upright-bars) |
| Guard rails | The same, 1.33 m wide, in each French window that opens onto no balcony, from the sill to 1.10 m above the floor: 14 per floor, all of them bedrooms or side windows |
| Spaces | 45 `IfcSpace`: the shops, lobbies and back-of-house rooms, the offices and meeting rooms, the apartments and corridors, and each core on each storey. Chapter 56 generates and measures them |

### Make a railing of upright bars

Bonsai's **Railing Tool** makes frameless glass panels and wall-mounted handrails ([Chapter 19](../part-3-building-elements/19-stairs-and-railings.md)). It has no railing of upright bars, which is what this design uses on the balconies and in the French windows. Model one as you would any other shape Bonsai has no tool for:

1. Draw the parts as Blender meshes, standing on the balcony's top: a 40 mm square post at each end and corner, a top rail and a bottom rail of 40 × 20 mm, and 12 mm square bars between the rails. The top rail's upper face is at 1.10 m. The bottom rail starts 80 mm above the slab.
2. Space the bars with an **Array** modifier. Divide each run into equal spaces of at most 110 mm, centre to centre. The gap between bars is then under 100 mm, inside the 120 mm that German practice allows where children may climb.
3. Apply the modifiers and join the parts into one object. Assign it the class `IfcRailing` with the predefined type `BALUSTRADE`, or `GUARDRAIL` for one in a window.
4. Give it the material *Steel, hot-dip galvanised* and a dark grey style. Put it in the storey and set **Height** and **IsExternal** in `Pset_RailingCommon`.

There are 40 of these railings, so the project makes them by script. [`build/bar_railings.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/build/bar_railings.py) takes a path and a height, and works out the posts and the bars' spacing. It writes each part as an extrusion, so the file holds exact sections, not triangles. A mesh made by hand looks the same but holds triangles.

## Check your model

| Check | Expected |
| --- | --- |
| Partitions | 58 `IW-100`: 13 on the ground floor, 7 on each of Levels 1 to 3, 12 on each of Levels 4 and 5 |
| Heights | 4.25 m on the ground floor, 3.15 m on Levels 1 to 4, 3.12 m on Level 5 |
| No slivers | No partition shorter than 0.3 m; none touches the curtain wall's glass |
| Doors | 24 `DP-100-210`: 3 on each of the ground floor and Levels 1 to 3, 6 on each of Levels 4 and 5 |
| Joins | The 8 junctions recorded: `find_junctions.py` ends `8 junctions, 0 not recorded`, as it does on the checkpoint |
| Clipped walls | The warehouse's gables and the shed's side walls have *Clipping* bodies and a `TOP` connection to their roof |

## Common problems

**A partition runs through a column.**
: It was drawn through, not stopped at the column. Shorten it to the column's face, and add the length beyond as a wall of its own.

**Butt trimmed the wrong wall.**
: The active wall runs through. Select the butting wall first and the through wall last, and try again.

**Extend To Underside made the wall taller than the room.**
: The slab you chose is the one above the next storey, or the wall's base is below the floor. Check the wall's **Z** and pick the slab immediately above.

**A clipped wall lost its slope after you changed its height.**
: Changing the height rebuilds the extrusion. Select the wall and press ++shift+g++ (**Regen**) with the **Wall Tool** active: a wall with a `TOP` connection is clipped again.

## Checkpoint

`ARC-07-interiors.ifc`: Building A's partitions and their doors on every floor, their 8 junctions recorded as joins, the balconies and railings on Levels 4 and 5, and every room as a space. The build script records the joins as the steps above do: a T as the through wall's `ATPATH` and the butting wall's end, a corner end to end, without regenerating the walls, whose ends are already cut to suit.

## Next

[Chapter 48](48-basements-ramps-below-grade.md) goes below ground.

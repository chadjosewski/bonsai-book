---
shots:
- id: 48-01
  file: images/48-01-b1-plan.svg
  kind: diagram
  status: manual
- id: 48-02
  file: images/48-02-ramp-section.svg
  kind: diagram
  status: manual
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [56 · Basements, ramps and below-grade work](../v1-5-part-07/056.md).

# 48. Basements, ramps and below-grade work

--8<-- "tested-on.md"

!!! abstract "Open this file now"
    **Start:** `ARC-01-setup.ifc`: the basement is built before the frame.

    **At the end:** `ARC-02-basement.ifc`. Practise [one structural bay (57)](../v1-5-part-07/057.md) on a separate copy. Continue with the full supplied `ARC-03-frame.ifc` in [the cores lesson](49-cores-lifts-vertical-circulation.md).

    Follow the [Part 7 project sequence](../v1-5-part-07/index.md#project-sequence) or check the [model history](../appendices/model-history.md).

Building A stands on a basement: a concrete box under the building and under the yard behind it, with the car park, the plant rooms and the bike store. Cars reach it down two ramps, side by side, that start in the yard and pass under the edge of the yard's slab through an opening in the basement wall. In this chapter you'll build the box, its columns and the two ramps. By the end you'll have the checkpoint `ARC-02-basement.ifc`: a raft, eight walls, two slabs, 24 columns, two ramps made of six flights, and one opening.

The Foundations tier had no basement, and its ramp was one flight for a wheelchair ([Chapter 19](../part-3-building-elements/19-stairs-and-railings.md#ramps)). Here the same tools carry cars, so this chapter spends its time on what changes below ground: how the concrete keeps the water out, what the garage rules ask of a ramp, and how a ramp with transitions is put together from several flights.

## Concepts

### A white tank

The basement stands in the ground water beside the Rhine. Its walls and raft are *waterproof concrete*: dense concrete, with the cracks limited by its reinforcement and its joints sealed with water bars, so the concrete itself keeps the water out. In German it's a *Weiße Wanne*, a white tank. The other way, the *black tank*, wraps ordinary concrete in a bitumen membrane.

The difference shows in the model's types. `BW-300` and `RF-400` have one layer each, of the material *Waterproof concrete*, and nothing else. A black tank would have a second layer for the membrane, on the outside of the walls and under the raft. Don't model the water bars or the reinforcement: they belong in the structural engineer's model and its drawings.

### Elements that leave the building

The ramps start in the yard, 19 m east of the basement, and end inside it. They're still part of the car park, and they belong in **B1**, Building A's basement storey, from end to end. A storey in IFC is a level, not a footprint: an element contained in it can stand outside the building's walls.

The same goes for the walls that hold the earth back along the ramps' open part. The ground they stand in, and the hole dug for the basement, aren't modelled. IFC4, which the project uses, has no element for a cut in the ground; IFC4.3 adds `IfcEarthworksCut` for civil engineering.

### What the garage rules ask of a ramp

The Baden-Württemberg garage regulations (the *Garagenverordnung*, GaVO) set the ramps' shape. A ramp in a large garage may be at most 15 % steep, and where its gradient changes by more than 8 %, it needs a transition at half the change: at least 1.5 m at a crest, where cars would scrape their bellies, and 2.5 m in a sag, where they'd scrape their noses. Each ramp is three parts:

| Part | Length on plan | Gradient | Angle |
| --- | --- | --- | --- |
| Sag, at the foot | 2.500 m | 7.5 % | 4.289° |
| Main | 20.667 m | 15 % | 8.531° |
| Crest, at the top | 1.500 m | 7.5 % | 4.289° |

A garage of more than 1,000 m², like this one, also needs separate lanes in and out, which is why there are two ramps.

### A ramp is an aggregate of flights

A Bonsai ramp flight has one slope, so each part is a flight of its own, and the three flights become one ramp, as a stair's flights do in [Chapter 49](49-cores-lifts-vertical-circulation.md#a-dog-leg-stair-is-an-aggregate):

| Element | Class | Count per ramp |
| --- | --- | --- |
| The ramp, as a whole | `IfcRamp`, predefined type `STRAIGHT_RUN_RAMP` | 1 |
| The sag, the main flight and the crest | `IfcRampFlight`, predefined type `STRAIGHT` | 3 |

A flight is drawn flat and tilted with **Rotation Y**, as in [Chapter 19](../part-3-building-elements/19-stairs-and-railings.md#ramps). It tilts about its origin, the first point you draw, and its top passes through that point. So if each flight starts where the one before it ends, their tops meet.

## The numbers

![Figure 48-01 · The car park in B1: the two ramps along the north wall, the columns and the parking layout, with the driveway and the alley the cars come from](images/48-01-b1-plan.svg){ width="900" }

| | |
| --- | --- |
| Basement | 48.0 × 32.0 m outside, from grid A/1 |
| Raft | `RF-400`, its top at B1, −3.40 |
| Walls | `BW-300`, 3.15 m high, to the underside of the slabs above, their outside faces on the outline |
| Slabs above | `SL-250`, hanging below the Ground floor, ±0.00: one under Building A (to grid D, y = 16.8) and one under the yard, the *podium* |
| Columns | `CO-400`, 3.15 m high, on the grid outside the cores, and on a row at y = 26.5 under the yard as far as grid 4 |
| Ramps | Along the north wall, from x = 42.417 (foot, −3.40) to x = 67.083 (top, ±0.00). Inbound 5.0 m wide (y 26.7 to 31.7), outbound 5.5 m wide (y 20.9 to 26.4), with a wall between them |
| Headroom | 2.50 m at the podium's edge, where the ramps pass through the east wall at −2.75 |

![Figure 48-02 · Long section along the inbound ramp: 19.1 m open in the yard, 5.6 m under the podium](images/48-02-ramp-section.svg){ width="900" }

## Build the box

If you're starting here, open the checkpoint `ARC-01-setup.ifc`: the project, both buildings with their storeys, Grid A and the types.

### The raft

1. In *Spatial Decomposition*, set the default container to **B1**.
2. Click the **Slab Tool**, choose **RF-400**, and press ++7++ for the top view.
3. Press ++shift+a++ over the Viewport and click grid intersection A/1.
4. Type `48`, ++tab++, `0`, ++enter++, then `32`, ++tab++, `270`, ++enter++, then `48`, ++tab++, `270`, ++enter++, and press ++c++.
5. Check that **Direction** reads `NEGATIVE`, so the raft hangs below B1, and press ++enter++.
6. Name it `B1 raft`.

The angle you type is measured from the edge you've just drawn: `270` turns left, `90` turns right. This outline goes anticlockwise: east along grid A, north up grid 7, west, and closed back to A/1.

### The walls

1. Click the **Wall Tool**, choose **BW-300**, and set **Height** to `3.15` m.
2. Press ++shift+a++, click A/1 and draw the same outline: `48` at `0`, `32` at `270`, `48` at `270`, then ++c++.
3. **Direction** must read `POSITIVE`: going anticlockwise, the layers build to the left, inside the outline. Press ++f++ if it doesn't, then ++enter++.
4. Name the walls `B1 basement wall south`, `east`, `north` and `west`.

The walls stand on the raft and stop 250 mm below ±0.00, under the slabs you'll add next. Their corners are joined, as a closed outline always is.

### The slabs above

1. Set the default container to **Ground floor**, click the **Slab Tool** and choose **SL-250**.
2. Draw the slab under Building A from A/1: `48` at `0`, `16.8` at `270`, `48` at `270`, ++c++, **Direction** `NEGATIVE`, ++enter++. Name it `Ground floor slab`.
3. Draw the podium from D/1: `48` at `0`, `15.2` at `270`, `48` at `270`, ++c++, **Direction** `NEGATIVE`, ++enter++. Name it `Yard podium`.

Both hang below ±0.00, so their undersides are at −0.25, where the walls stop. They're two slabs because they're two things: a floor inside the building and a roof over the car park, under soil and paving. The structural engineer will make the podium thicker, or give it beams, once it's sized.

### The columns

Building A's columns stand on every grid intersection outside the cores, and the podium's on a row of their own, at y = 26.5, which has no grid line. Edge columns stand inside the walls, flush with their inside faces.

1. Set the default container to **B1**. Click the **Column Tool**, choose **CO-400**, set **Axis** to `mid-depth centre` and **Height** to `3.15` m.
2. Press ++shift+a++ and click each grid intersection on grids A, B, C and D, except the eight on the cores' corners (C and D on grids 2, 3, 5 and 6). That's 20 columns. Press ++esc++.
3. Select the columns on grid 1 and set **X** to `0.5` in *Geometry and Materials › Placement*, one at a time; those on grid 7 to `47.5`; and those on grid A to `0.5` for **Y**.
4. Click the **Column Tool** again and place four more anywhere, then set their **X** and **Y** to `0.5`, `26.5`; `8`, `26.5`; `16`, `26.5`; and `24`, `26.5`.
5. Name each column by where it stands, for example `B1 column 2/B` and `B1 column 3/26.5`.

There are no columns on that row east of grid 4. From x = 31.5 eastwards, the wall between the ramps carries the podium, so no column stands where a car drives.

!!! warning "Check where it snapped"
    As in [Chapter 17](../part-3-building-elements/17-columns-and-beams.md#place-the-columns), check each column's **X** and **Y** after you've placed it. With the walls and the raft under the grid, a click can snap to a face instead of the intersection.

## The ramps

### The ramp flight type

1. Click the **Ramp Flight Tool** (in the toolbar group with the **Slab Tool**), launch the Type Manager and click **Create New IfcRampFlightType**.
2. Set **Name** to `RP-250` and **Representation** to **Horizontal Layers**, and click **OK**.
3. Give its layer the material **Waterproof concrete** and a thickness of `0.25` m, and rename its layer set `RP-250`, as you did for SL-220 in [Chapter 15](../part-3-building-elements/15-slabs-and-floors.md#give-the-type-its-layer).
4. In the Outliner, click `RP-250` in the **IfcTypeProduct** collection. In *Object Attributes*, set **Description** to `Car park ramp` and **PredefinedType** to `STRAIGHT`.

### The inbound ramp

Draw each flight as a flat rectangle, then put it in place. Its origin is the north-west corner of its foot: draw east first, then south.

1. Check that the default container is **B1** and **RP-250** is the active type.
2. Press ++shift+a++ and click anywhere in an empty part of the Viewport. Type the sag's length on the slope, `2.507`, ++tab++, `0`, ++enter++, then `5`, ++tab++, `90`, ++enter++, then `2.507`, ++tab++, `90`, ++enter++, and press ++c++.
3. Check that **Direction** reads `NEGATIVE`, so the flight hangs below its top, and press ++enter++.
4. In *Placement*, set the values from the table's first row. Name it `Inbound ramp sag`.
5. Do the same for the main flight and the crest, with their lengths on the slope.

| Flight | Length on the slope | Width | X | Y | Z | Rotation Y |
| --- | --- | --- | --- | --- | --- | --- |
| Inbound ramp sag | 2.507 | 5 | 42.417 | 31.7 | −3.4 | −4.289 |
| Inbound ramp main | 20.898 | 5 | 44.917 | 31.7 | −3.2125 | −8.531 |
| Inbound ramp crest | 1.504 | 5 | 65.583 | 31.7 | −0.1125 | −4.289 |

Each flight starts at the end of the one before it, at its level, and the three tops meet in one line. The crest ends at x = 67.083 at ±0.00, the yard's level.

!!! note "Length on the slope, not on plan"
    A flight is drawn flat and tilted afterwards, so its length is measured along the slope: the length on plan divided by the cosine of the angle. 20.667 m on plan at 8.531° is 20.898 m on the slope.

Now make the three flights one ramp.

1. Select the sag on its own and choose **Object › Snap › Cursor to Selected** (++shift+s++). **Add Aggregate** puts the new ramp at the cursor, so this puts it at the ramp's foot.
2. Select the three flights.
3. In *Object Information › Aggregates*, click **+** (**Add Aggregate**). Set **IFC Class** to `IfcRamp` and **Name** to `Inbound ramp`, and click **OK**.
4. With the ramp selected, set its **PredefinedType** to `STRAIGHT_RUN_RAMP` in *Object Attributes*.

### The outbound ramp

Draw the outbound ramp's three flights the same way, 5.5 m wide, with **Y** `26.4` and the same **X**, **Z** and **Rotation Y**. Name them `Outbound ramp sag`, `main` and `crest`, and aggregate them into `Outbound ramp`.

Don't copy the inbound flights once they're aggregated. A copy joins the original's aggregate, as in [Chapter 49](49-cores-lifts-vertical-circulation.md#copy-to-container-and-what-it-doesnt-copy), and the copies would also be 5.0 m wide.

### The walls along the ramps

Four walls, all **BW-300**: one between the ramps inside the basement, and three along the open cut, which stand on footings below the ramps and rise 1.10 m above the yard as guards. For each, click the **Wall Tool**, set **Height**, draw a wall of the given length at `0`, ++enter++, with **Direction** `POSITIVE`, and set its *Placement*.

| Wall | Height | Length | X | Y | Z | Rotation Z |
| --- | --- | --- | --- | --- | --- | --- |
| B1 ramp wall | 3.15 | 16.5 | 31.5 | 26.4 | −3.4 | 0 |
| Ramp cut wall middle | 4.25 | 19.083 | 48 | 26.4 | −3.15 | 0 |
| Ramp cut wall north | 4.25 | 19.083 | 67.083 | 32 | −3.15 | 180 |
| Ramp cut wall south | 4.25 | 19.083 | 48 | 20.6 | −3.15 | 0 |

Each wall's layers build to the left of its direction: north of the line for the walls running east, south of it for the north wall, which runs west. The north and south walls carry on the basement's north wall and the south face of the opening; the middle wall carries on the wall between the ramps.

The cut's walls stand 4.25 m high from −3.15 along their whole length. A real one would step down with the ramp. Model the steps when the structural engineer has set the footings.

### The opening in the east wall

The ramps pass through the east wall. Cut an opening in it from the ramps' underside to the podium, between the cut's walls.

1. Choose **Add › Mesh › Cube** from the Viewport header and rename it `Ramp opening` (++f2++).
2. In the sidebar's **Item** tab, set **Location** `47.85`, `26.3`, `-1.62` and **Dimensions** `0.4`, `10.8`, `2.76`, then press ++ctrl+a++ and choose **Scale**.
3. Select the east basement wall, then ++shift++-click the cube.
4. With the **Wall Tool** active, press ++shift+o++ (**Apply Void**).

The opening runs from y = 20.9 to 31.7, and from −3.00, the ramps' underside at the wall, to the podium. Under the ramps the wall stays, 0.4 m high, on the raft.

## Check your model

| Check | Expected |
| --- | --- |
| Raft | 1 `RF-400`, `BASESLAB`, top at −3.40 |
| Walls | 8 `BW-300`: four round the basement, one between the ramps, three along the open cut |
| Slabs | 2 `SL-250` on the Ground floor, hanging below ±0.00 |
| Columns | 24 `CO-400` in B1: 20 on the grid, 4 on the row at y = 26.5 |
| Ramps | 2 `IfcRamp`, `STRAIGHT_RUN_RAMP`, contained in B1, each with three `RP-250` flights as parts |
| Ramp levels | Each ramp's foot at x = 42.417, −3.40; its top at x = 67.083, ±0.00 |
| Opening | 1, in the east basement wall, 10.8 m wide |
| Headroom | 2.50 m between the ramps and the podium's underside at the east wall |

## Common problems

**The flight slopes down to the east instead of up.**
: **Rotation Y** has the wrong sign. With the outline drawn east from its origin, a negative angle raises the far end.

**The flights don't meet, or one stands above the next.**
: Check **Z** against the table. Each flight's origin is the top of the one before it at its end, not the same level as that flight's origin.

**The flight is 5 m wide on the wrong side of its origin.**
: The second edge went north, not south. Draw it again with `90` after the first edge, or set **Y** to the lane's south edge instead.

**Apply Void didn't cut the wall.**
: Check that only the wall and the cube were selected, the wall first, and that a Bonsai tool was active when you pressed ++shift+o++.

**The ramp's copy joined the first ramp.**
: It was copied after the first ramp was aggregated. Remove the copies from it (*Aggregates*, **X**) and aggregate them into their own ramp, or draw them again.

## Checkpoint

`ARC-02-basement.ifc`: the basement box, its columns, the two ramps and the walls along them, with the opening in the east wall, and the `RP-250` ramp flight type, which the project template doesn't have. It's what you've just made, with every element named as in this chapter.

Keep ARC-02 for the [one-bay exercise](../v1-5-part-07/057.md). To continue directly, open the complete supplied ARC-03 for [the cores](49-cores-lifts-vertical-circulation.md).

## Next

The frame, columns, beams and slabs on every storey above, goes on top of the basement in `ARC-03-frame.ifc`. [Chapter 49](49-cores-lifts-vertical-circulation.md) starts from it and builds the cores.

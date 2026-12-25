---
shots:
- id: 49-04
  file: images/49-04-east-landing.jpg
  kind: render
  size: [1080, 810]
  status: manual
  note: scripts/render/render_views.py on RHQ-federated-C01.ifc, look-C01.json and details-C01.json, view east-landing
- id: 49-01
  file: images/49-01-west-core-plan.svg
  kind: diagram
  status: manual
- id: 49-02
  file: images/49-02-flight-parameters.png
  kind: ui
  size: [612, 695]
  status: manual
- id: 49-03
  file: images/49-03-west-core-stairs.png
  kind: ui
  size: [710, 1270]
  status: manual
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [58 · Cores, lifts and vertical circulation](../v1-5-part-07/058.md).

# 49. Cores, lifts and vertical circulation

--8<-- "tested-on.md"

!!! abstract "Open this file now"
    **Start:** `ARC-03-frame.ifc`: the basement and the frame, no cores.

    **At the end:** `ARC-04-cores.ifc`. Use a copy for [the façade bay (59)](../v1-5-part-07/059.md). Compare with the complete supplied `ARC-05-envelope.ifc` and `ARC-06-openings.ifc`. Start [the interiors](47-complex-walls.md) from that ARC-06.

    Follow the [Part 7 project sequence](../v1-5-part-07/index.md#project-sequence) or check the [model history](../appendices/model-history.md).

Building A has two cores: concrete boxes that hold the stairs and the lifts and keep the frame standing. In this chapter you'll build the west core on one storey, then copy it up and down the building, duplicate it for the east core, and cut the holes it needs in every floor. By the end you'll have the checkpoint `ARC-04-cores.ifc`: 67 core and shaft walls, 11 stairs made of 22 flights and 11 landings, two lifts, and 22 openings.

The Foundations tier's stair was one straight flight in a two-storey shop ([Chapter 19](../part-3-building-elements/19-stairs-and-railings.md)). A core is the same tools used many times, so this chapter spends its time on what changes at that scale: how a dog-leg stair is put together in IFC, how Bonsai's flights meet their landings, and how to copy a storey's worth of elements without losing track of what belongs where.

## Concepts

### A core in IFC

IFC has no entity for a core. A core is its walls, its stairs, its lift and the holes in the floors, each on the storey it belongs to. What makes it a core is where those elements are and what they're for, and the names say it: *West core wall south*, *West core stair Level 1*. If you need to treat a core as one thing, for a schedule or a selection set, put its elements in a group. Don't aggregate walls from several storeys into one element: each wall belongs on its own storey.

### A dog-leg stair is an aggregate

A stair with a landing isn't one element. Each of Building A's stairs is:

| Element | Class | Count per storey |
| --- | --- | --- |
| The stair, as a whole | `IfcStair`, predefined type `HALF_TURN_STAIR` | 1 |
| The flight up, and the flight back | `IfcStairFlight`, predefined type `STRAIGHT` | 2 |
| The half landing between them | `IfcSlab`, predefined type `LANDING` | 1 |

The flights and the landing are *parts* of the stair, which is contained in the storey where the stair starts. A schedule can then count stairs, a viewer can select one stair with one click, and the landing is recognised as a landing, not as a scrap of floor. [Chapter 10](../part-2-project-setup/10-spatial-structure/1-assemblies-and-nesting.md) explains aggregates.

The landing's predefined type comes from its own type, `LD-250`. IFC says that when a type has a predefined type, its occurrences take it from the type, so a landing can't be an occurrence of the floor slab type `SL-250` with its own type changed to `LANDING`. You'll make `LD-250` as a copy of `SL-250`.

### How Bonsai's flights meet their landings

A Bonsai flight with 9 treads has 10 risers, and 10 goings, not 9: after the last riser, there's one more going level with the landing or floor the flight arrives at. The **Length** the Stair panel shows includes it, which is why 9 treads at 280 mm make 2.80 m. Under that last going hangs a small nib, and at the foot the flight's waist runs 0.25 m into the slab it starts from.

So plan each flight to *end* where the landing starts, not one going before it. In the west core, the flight up ends at y = 14.9925, where the half landing starts. The flight back starts at the landing's edge and ends level with the next floor, 280 mm past its last riser, so the stairwell in that floor starts there.

A flight's origin is the right-hand corner of its foot, looking up the flight. It climbs along its own X axis, and its width runs to its left.

![Figure 49-01 · The west core on Level 1: the core and shaft walls, the two flights and the half landing, the lift car, and the openings in the slab above](images/49-01-west-core-plan.svg){ width="900" }

### Lifts belong to every storey they serve

A lift is an `IfcTransportElement` with predefined type `ELEVATOR`. Like any element, it's *contained* in one storey: Building A's lifts are contained in B1, where the car stands at its bottom stop. It's also *referenced* in every other storey it serves, so a schedule of Level 3 lists the lift, and a viewer filtering to Level 3 can show it. A reference doesn't move the element or copy it: it's one more relationship from the storey to the same lift.

The same goes for anything that runs through several storeys: a riser, a column cast in one pour, a double-height wall. Contain it where it starts, and reference it where it passes.

### Copy to Container, and what it doesn't copy

You'll copy most of the core from one storey to another with **Copy to Container** in *Spatial Decomposition*, as the Foundations tier did for walls ([Chapter 14](../part-3-building-elements/14-walls/index.md#copy-the-walls-to-the-upper-floors)). Three things to know, all checked on Bonsai 0.9.0post1:

- It keeps each element's position relative to its storey, so a flight on Level 1 lands at the same height above Level 2. A parametric flight stays parametric.
- It doesn't copy joins between walls. Join the corners again with ++shift+t++.
- A copy belongs to the same aggregate as the original. Copy a stair's flights after you've aggregated them, and the copies become parts of the *original* stair, on the wrong storey. **Copy the parts first, aggregate last.**
- The copies keep their names, so Level 2's flights are still called *… Level 1 1*. The names don't affect anything Bonsai does. The checkpoint names every element by its storey; rename yours if you want them to match.

## The numbers

Both cores fill a bay north of the corridor: the west core bays 2–3 (x 8–16 m), the east core bays 5–6 (x 32–40 m), from grid C (y = 10.8) to the inside face of the north façade (y = 16.415). Inside the 250 mm walls, each core is 7.5 m wide and 5.365 m deep.

| | Typical storey (B1, Levels 1–5) | Ground floor |
| --- | --- | --- |
| Floor to floor | 3.40 m | 4.50 m |
| Risers | 20 × 170 mm | 26 × 173 mm |
| Each flight | 9 treads, Height 1.7 m, Tread Run 0.28 m | 12 treads, Height 2.25 m, Tread Run 0.247 m |
| Flight length | 2.800 m | 3.211 m |
| Landings, floor and half | 1.4225 m deep, including the flight's last going at the floor | 1.2005 m deep |
| Core walls' height | 3.15 m (to the slab above) | 4.25 m |

The stair is 2.5 m wide: two 1.2 m flights and a 0.1 m gap. The west core's stair goes from B1 to Level 3. The east core's goes on to the roof, where the core ends in a housing 3.0 m high.

## Build the west core on Level 1

If you're starting here, open the checkpoint `ARC-03-frame.ifc`: Building A's basement, columns, beams and slabs. The slabs run straight through the core bays for now.

### The core walls

The three walls go up the west side of the bay, along grid C, and up the east side. The north side is the façade.

1. In *Spatial Decomposition*, set the default container to **Level 1**.
2. Click the **Wall Tool**, choose **CW-250**, and set **Height** to `3.15` m.
3. Press ++7++ for the top view, press ++shift+a++ over the Viewport, and click grid intersection C/2.
4. Type `5.615`, ++tab++, `90`, ++enter++: the west wall, north along grid 2.
5. Type `8`, ++tab++, `90`, ++enter++, then `5.615`, ++tab++, `90`, ++enter++: along the façade's inside face and back down grid 3.
6. Press ++c++ to close the outline back to C/2.
7. Look at **Direction** in the status bar. It must read `NEGATIVE`; if it reads `POSITIVE`, press ++f++. You drew clockwise, so the layers would otherwise build outwards from the grid lines.
8. Press ++enter++.
9. Select the wall along the north side and delete it (++x++). The façade takes its place.

Check one wall: its outside face is on its grid line, its inside face 250 mm in.

!!! note "++f++ is remembered"
    ++f++ changes the tool's **Direction** setting, not just this outline, and walls and slabs share it. The next outline you draw starts with whatever you left it on, so look at the status bar every time. This chapter says which direction each outline needs.

### The lift shaft walls

The shaft is 2.5 × 2.5 m inside, in the north-east corner of the core. Its two walls don't start on a grid point, so place them by their numbers.

1. With **CW-250** still active, press ++shift+a++ and click anywhere inside the core. Press ++f++ until **Direction** reads `POSITIVE`, then type `2.75`, ++tab++, `0`, ++enter++, and ++enter++ again. Then do the same with `2.5`.
2. Select the 2.75 m wall. In *Geometry and Materials › Placement*, set **X** `15.75`, **Y** `13.915`, **Z** `4.5` and **Rotation Z** `180`. It runs west along the shaft's south side, from the east core wall, with its layers to the south.
3. Select the 2.5 m wall and set **X** `13.25`, **Y** `13.915`, **Z** `4.5`, **Rotation Z** `90`. It runs north along the shaft's west side to the façade, with its layers to the west.

### The landing type

1. Click the **Slab Tool** and launch the Type Manager.
2. Use the gear on the **SL-250** card to **Duplicate Type**, and rename the copy `LD-250`.
3. In the Outliner, find `LD-250` in the **IfcTypeProduct** collection and click it. In *Object Information › Object Attributes*, click the pencil, set **Description** to `Stair landing` and **PredefinedType** to `LANDING`, and save.

The copy has its own layer set, still called `SL-250`. After you've placed the first landing, rename it `LD-250` in the landing's *Object Materials*, as in [Chapter 15](../part-3-building-elements/15-slabs-and-floors.md#give-the-type-its-layer).

### The two flights

Building A's flights have no type. Add them as IFC elements, and they're placed at the 3D cursor.

1. Choose **Add › IFC Element** from the Viewport header.
2. Set **Name** to `West core flight Level 1 1`, **Definition** to **IfcElement**, **Class** to **IfcStairFlight**, **Predefined Type** to **STRAIGHT** and **Representation** to **Stair**. Click **OK**.
3. In *Placement*, set **X** `9.45`, **Y** `12.1925`, **Z** `4.5` and **Rotation Z** `90`.
4. In *Parametric Geometry › Stair*, click the pencil. Leave **Stair Type** as **Concrete** and set **Width** `1.2` m, **Height** `1.7` m, **Number of Treads** `9` and **Tread Run** `0.28` m. Check **Number of Risers** 10, **Tread Rise** 0.170 m and **Length** 2.800 m, and click **Finish Editing**.

![Screenshot 49-02 · The first flight's parameters: 9 treads, 10 risers, 2.80 m long](images/49-02-flight-parameters.png){ width="612" }

The flight climbs north from y = 12.1925 against the west wall, and its last going ends at y = 14.9925, level with the half landing at +6.20.

Add the second flight the same way, named `West core flight Level 1 2`, with **X** `9.55`, **Y** `14.9925`, **Z** `6.2` and **Rotation Z** `-90`, and the same parameters. It starts at the landing's edge and climbs south, and its last going is level with Level 2 at +7.90.

!!! warning "Check TreadLength"
    As in the Foundations tier, Bonsai 0.9.0post1 writes the flights' `TreadLength` from **Tread Depth**, so it says 0.25 m, not 0.28 m ([upstream errata, E-31](../appendices/upstream-errata.md)). Correct it after the last edit, on every flight, or fix all 22 at once by script ([Chapter 83](../part-13-programming-bonsai/83-ifcopenshell-python.md)).

### The half landing

1. Click the **Slab Tool** and make **LD-250** the active type.
2. Press ++shift+a++ and click the north-west corner of the first flight's top going, against the west wall at y = 14.9925.
3. Type `2.5`, ++tab++, `0`, ++enter++, then `1.4225`, ++tab++, `270`, ++enter++, then `2.5`, ++tab++, `270`, ++enter++, and press ++c++.
4. Press ++f++ until **Direction** reads `NEGATIVE`, so the slab hangs below its outline, and press ++enter++.
5. In *Placement*, set **Z** to `6.2`, so the landing's top is level with the top of the first flight.
6. Name it `West core half landing Level 1`.

### The lift car

Stand at the apartment lift on Level 5. From here you should see the landing doors and call panel. The car itself is parked in B1. Model the car and landing equipment as one `IfcTransportElement` per core. Start with the envelope of the west car.

1. Set the default container to **B1**.
2. Choose **Add › Mesh › Cube** from the Viewport header. In the sidebar's **Item** tab, set **Location** `14.5`, `15.165`, `-2.25` and **Dimensions** `2.1`, `1.6`, `2.3`, then press ++ctrl+a++ and choose **Scale**.
3. With the cube selected, choose **Add › IFC Element**. Set **Name** to `West core lift`, **Class** to **IfcTransportElement** and **Predefined Type** to **ELEVATOR**. Because a mesh was selected, **Representation** is already **Tessellation From Object**, with the cube as its **Object**. Click **OK**.

Use the cube as a size check. Form a 50 mm floor and roof inside it. Make the back, sides and front returns 40 mm thick. Add the guides and face the entrance south. Keep the origin at the centre of the car in B1.

Measure between the inner faces. You should get **2,020 mm wide, 1,520 mm deep and 2,200 mm high**. Measure depth beside the doorway, where you can snap to the inside of a front return. The 2,500 × 2,500 mm dimension on plan is the clear shaft.

#### Set the load and passenger count

Select `West core lift` and open **Object Information › Property Sets**. Add `Pset_TransportElementCommon`, edit the two capacity fields and save with the tick. Add `Pset_TransportElementElevator` for the clear car dimensions. Repeat on `East core lift`. Enter these values on **each** lift.

| Property set | Field | Value |
| --- | --- | --- |
| `Pset_TransportElementCommon` | `CapacityPeople` | 18 |
| `Pset_TransportElementCommon` | `CapacityWeight` | 1,350 kg |
| `Pset_TransportElementElevator` | `ClearWidth`, `ClearDepth`, `ClearHeight` | 2.02, 1.52, 2.20 m |

Check the units when you reopen the file. The example gives `CapacityWeight` an explicit kilogram unit. In `KMU_Lift`, check the stop list against the plans. The west lift serves five stops from B1 to Level 3. The east lift has eight, including the two apartment levels and the roof.

**Inspect both shaft heads.** Cut a section along the north–south centreline of each car. From B1, trace the four suspension ropes up to the two sheaves above the highest stop. Find the gearless motor and brake on the supporting beams. Follow the ropes down the north side to the counterweight between its guides. Trace the governor loop separately to the lower tension pulley. Compare the weight position with the south side of the [glazed lift](46-phasing.md#fit-the-market-hall-lift).

Check `CounterweightSide` in `KMU_Lift` and count the transport elements again. You should still have one per core. These static sections show the parked cars. Send the travel, headroom and equipment clearances to the lift supplier for review.

The brief uses a design rating. For comparison, [TK Elevator's EOX planning tables](https://digital.brochure.tkelevator.com/wp-content/uploads/sites/14/pdf/EOX-elevator-product-brochure-de-DE.pdf) show an 18-person, 1,350 kg car with a 2,000 × 1,500 mm interior. Its doors and shaft differ from ours. Keep `DesignStage` at `Supplier review required` until a supplier confirms the load, door arrangement, shaft, pit and headroom.

#### Check the landing doors

After copying the core walls, cut a landing opening in the south shaft wall at each stop. The openings are 1.20 m wide by 2.20 m high, centred at x = 14.50 west and x = 38.50 east, through y = 13.665 to 13.915. Start each cut at the finished floor. Fit two 100 mm jambs, a 100 mm head, two sliding leaves and a call panel. Measure between the jambs and up to the underside of the head. The clear opening should be 1,000 × 2,100 mm. The leaves are part of the lift equipment, so the architectural door schedule excludes them. Inspect the individual solids in `core_lift` in `build/circulation.py`.

Do the same at **Level 4** and **Level 5** in the east core, then at **Roof**. Check the lobby approach at each stop in plan. Hide the landing leaves temporarily in a working copy and look through the opening into the shaft. A car inside four continuous walls fails this check.

Follow the same shaft on [A-105 and A-106](../appendices/drawing-sets.md#a-105-level-4-plan). Trace a line from the corridor through the centre of each 1.20 m wall opening. On [M-111](../appendices/drawing-sets.md#m-111-section-1-1-along-the-corridor), read the two apartment levels, +14.700 and +18.100 m. The shaft at the west core stops short of these floors. Which lift would a resident take from B1?

## Copy the core up and down

Now the west core's typical storey exists once. Copy it to the other storeys, parts first.

| Elements on Level 1 | Copy to | Then |
| --- | --- | --- |
| The three core walls and two shaft walls | **Level 2**, **Level 3**, **Ground floor**, and the shaft walls also to **B1** | On the Ground floor, set the five walls' **Height** to `4.25` m with **Wall Edit Tools**. Join the core walls' corners again with ++shift+t++ on every storey |
| The two flights and the landing | **Level 2** and **B1** | Nothing: B1 and Level 2 are 3.40 m storeys like Level 1 |

To copy, select the elements, highlight the target storey in *Spatial Decomposition*, and click **Copy to Container** in the row of buttons under the list.

### B1: a closed box

Below ground there's no façade, so the core is a box of four walls. Set the default container to **B1**, and draw it with **CW-250** at **Height** `3.15`, from C/2: `5.865` at `90`, `8` at `90`, `5.865` at `90`, then ++c++, **Direction** `NEGATIVE`, and ++enter++. The north wall's outside face is 250 mm north of the façade line, against the earth.

### The ground floor's own stair

The ground floor is 4.50 m high, so its stair is different: 26 risers, two flights of 12 treads.

| Element | X | Y | Z | Rotation Z | Parameters |
| --- | --- | --- | --- | --- | --- |
| `West core flight Ground floor 1` | 9.45 | 12.0035 | 0 | 90 | Height 2.25, 12 treads, Tread Run 0.247 |
| `West core flight Ground floor 2` | 9.55 | 15.2145 | 2.25 | −90 | the same |
| `West core half landing Ground floor` | LD-250, 2.5 × 1.2005 from the first flight's top corner at y = 15.2145 | | 2.25 | | |

Check the flights: **Tread Rise** 0.173 m and **Length** 3.211 m.

## The east core

The apartment lift belongs to Building A. For the two-stop, 630 kg glazed lift in Building B, use the [market hall dimensions](46-phasing.md#fit-the-market-hall-lift). The two buildings have different cars and shafts.

The east core is the west core moved 24 m east, plus three storeys.

1. Select every west core element you've made, on every storey, and the lift. Use the Outliner, or select one storey at a time with *Spatial Decomposition* and add to the selection with ++shift++.
2. Press ++shift+d++, ++x++, type `24` and press ++enter++. The copies stay on their storeys.
3. Check the core corners: select a wall and look at its Connections panel. Join any corner that isn't (++shift+t++).
4. Copy the east core's Level 3 walls and shaft walls to **Level 4**, **Level 5** and **Roof**, and its Level 2 flights and landing to **Level 3**, **Level 4** and **Level 5**. On the Roof, set the five walls' **Height** to `3.0` m.
5. Roof the housing: set the default container to **Roof**, and draw an **RS-280** slab from C/5: `8` at `0`, `6` at `270`, `8` at `270`, then ++c++, **Direction** `NEGATIVE`, and ++enter++. Set its **Z** to `24.78`, so it sits on the 3.0 m walls. Name it `East core housing roof`.

The duplicated names still say *West*. Rename them if you want to match the checkpoint.

![Level 4, east core. The landing doors and call panel face the apartment lobby. The car itself is parked at B1.](images/49-04-east-landing.jpg){ width="670" }

## Make the stairs

Each storey's two flights and landing become one stair. For each of the 11 stairs, B1 to Level 2 in the west core and B1 to Level 5 in the east:

1. Select the first flight on its own and choose **Object › Snap › Cursor to Selected** (++shift+s++). The cursor goes to the flight's origin. **Add Aggregate** puts the new stair at the cursor, so this puts it at the foot of the stair.
2. Select the two flights and the landing.
3. In *Object Information › Aggregates*, click **+** (**Add Aggregate**). Set **IFC Class** to `IfcStair` and **Name** to, for example, `West core stair Level 1`, and click **OK**.
4. With the new stair selected, set its **PredefinedType** to `HALF_TURN_STAIR` in *Object Attributes*.

The stair is contained in the storey, and the flights and landing are its parts.

![Screenshot 49-03 · The west core's stairs from B1 to Level 3, with the south and west walls hidden](images/49-03-west-core-stairs.png){ width="430" }

## Cut the floors

Each floor a stair arrives at needs a stairwell, and every floor the lift passes needs a shaft. That's 22 openings: 8 in the west core (Ground floor to Level 3) and 14 in the east (Ground floor to Roof). Make each from a cube and **Apply Void** (++shift+o++), as in [Chapter 19](../part-3-building-elements/19-stairs-and-railings.md#cut-the-stairwell). **Apply Void** cuts one host at a time, so each slab needs its own cube.

| Opening | Location X (west / east) | Location Y | Dimensions | Location Z |
| --- | --- | --- | --- | --- |
| Stairwell, typical (above a 3.40 m storey) | 9.5 / 33.5 | 14.30375 | 2.5 × 4.2225 × 0.6 | the storey's elevation − 0.2 |
| Stairwell in Level 1 (above the ground floor) | 9.5 / 33.5 | 14.20925 | 2.5 × 4.4115 × 0.6 | 4.3 |
| Lift shaft | 14.5 / 38.5 | 15.165 | 2.5 × 2.5 × 0.6 | the storey's elevation − 0.2 |

A stairwell runs from the end of the arriving flight's last going to the façade, so the half landing below stands in an open well, with the full storey height over it. It doesn't stop at the half landing's edge: there'd be 1.45 m of headroom under the floor above.

!!! tip "A spare cube for the next floor"
    **Apply Void** turns the cube into the opening. Before you apply it, press ++shift+d++, ++z++, `3.4`, ++enter++ to leave a copy one storey higher, then select the slab and the original cube and apply. The copy is a plain Blender cube, ready for the next floor.

## Reference the lifts

Select the west lift. In *Spatial Decomposition*, highlight each storey it serves above B1, **Ground floor** to **Level 3**, and click **Reference from Provided Structure** (the chain icon) for each. Do the same for the east lift, Ground floor to Roof.

The lift stays contained in B1, and is now referenced in four storeys (west) or seven (east). ++alt++-click the same button to remove a reference.

## Check your model

| Check | Expected |
| --- | --- |
| Core and shaft walls | 67: west 16 core and 10 shaft walls, east 25 and 16 |
| Stairs | 11 `IfcStair`, `HALF_TURN_STAIR`, each with two flights and one landing as parts |
| Flights | 22; typical **Length** 2.800 m, ground floor 3.211 m. Each flight's last going is level with the landing or floor it arrives at |
| Landings | 11, of type `LD-250`, whose predefined type is `LANDING` |
| Openings | 22 through slabs plus 13 through south shaft walls, one per lift stop |
| Lifts | Two `IfcTransportElement` occurrences contained in B1. Five west stops through Level 3. Eight east stops through the roof, including apartments at +14.70 and +18.10. |
| East core | Rises through the roof into a 3.0 m housing with an RS-280 roof |

## Common problems

**A flight runs into the landing by one step.**
: It was placed to end at its last riser, not its last going. Move it back 280 mm (247 mm on the ground floor), or check that its origin matches the table.

**The copied flights are parts of the Level 1 stair.**
: They were copied after the stair was aggregated, and a copy joins the original's aggregate. Undo, or select each copied flight and landing, remove it from the stair (*Aggregates*, **X**), and aggregate each storey's parts into its own stair.

**The flights came out 1.2 m to the side of where you put them.**
: The origin is the right-hand corner of the foot. A flight placed by its left-hand corner sits one width off. Check **Rotation Z** too: 90 climbs north, −90 climbs south.

**The landing is 0.25 m too high.**
: It builds up from its outline: **Direction** was `POSITIVE`. Select it and set **DirectionSense** to `NEGATIVE` in *Object Materials* ([Chapter 15](../part-3-building-elements/15-slabs-and-floors.md#hang-the-slab-below-the-level)).

**A wall's layers are on the outside of the core, or the shaft walls stand in the shaft.**
: **Direction** was the other way round when you drew them. Select the walls and flip them (++shift+f++).

## Checkpoint

`ARC-04-cores.ifc`: both cores on every storey they serve, with their walls, lift shafts, stairs, landings, lifts and slab openings, and the `LD-250` landing type, which the project template doesn't have. It's what you've just made, with every element named by its storey and core, and each flight's `TreadLength` corrected to its going.

Continue to [the façade practice bay](../v1-5-part-07/059.md) or open the supplied ARC-06 for [partitions](47-complex-walls.md).

## Next

That completes Part 7's building blocks for Building A. [Part 8](../part-8-data-that-works/index.md) turns to the data a project of this size runs on: an office standard, type libraries, property sets, classification and information requirements.

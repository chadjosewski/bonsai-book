---
shots:
- id: 46-p1
  file: ../downloads/edition/roof-path.svg
  kind: diagram
  status: manual
  note: Idealised load path, design intent only
- id: 46-08
  file: images/46-08-hall-hoist.jpg
  kind: render
  size: [1080, 810]
  status: manual
  note: scripts/render/render_views.py on RHQ-federated-C01.ifc, look-C01.json and details-C01.json, view hall-hoist
- id: 46-07
  file: images/46-07-hall-lift.jpg
  kind: render
  size: [1080, 810]
  status: manual
  note: scripts/render/render_views.py on RHQ-federated-C01.ifc, look-C01.json and details-C01.json, view hall-lift
- id: 46-06
  file: images/46-06-yard-entrance.jpg
  kind: render
  size: [1080, 810]
  status: manual
  note: scripts/render/render_views.py on RHQ-federated-C01.ifc, look-C01.json and details-C01.json, view yard-entrance
- id: 46-05
  file: images/46-05-west-gable.svg
  kind: diagram
  status: manual
- id: 46-03
  file: images/46-03-bridge-plan.svg
  kind: diagram
  status: manual
- id: 46-04
  file: images/46-04-apartment-bridge.jpg
  kind: render
  size: [1080, 810]
  status: manual
  note: scripts/render/render_views.py on RHQ-federated-C01.ifc, look-C01.json and details-C01.json, view apartment-bridge
- id: 46-01
  file: images/46-01-phases.svg
  kind: diagram
  status: manual
- id: 46-02
  file: images/46-02-status-panel.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-09-warehouse-phases
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    C.select(tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type("IfcWindow") if e.Name.startswith("Warehouse window"))))
    bpy.ops.bim.enable_status_filters()
    C.tab("SCHEDULING")
    C.open_panels(["BIM_PT_tab_status"], {"BIM_PT_tab_status"})
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_tab_status", "BIM_PT_status"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()
    bpy.ops.bim.disable_status_filters()
    C.restore_panels()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [62 · Existing fabric, demolition, new work and the bridge](../v1-5-part-07/062.md).

# 46. Phasing: existing, demolition and new

--8<-- "tested-on.md"

!!! abstract "Open this file now"
    **Start:** `ARC-08-warehouse-existing.ifc`. Reopen the intact survey model after the shed test. Use **Save IFC Project As** to create your own `ARC-09-warehouse-phases.ifc` before changing any openings.

    **At the end:** `ARC-09-warehouse-phases.ifc`, which Part 8 starts from.

    Follow the [Part 7 project sequence](../v1-5-part-07/index.md#project-sequence) or check the [model history](../appendices/model-history.md).

## What changes at the bridge?

Keep the brick visible inside the market hall. Mark 36 steel windows for removal. For 35 of them the brick arch and opening survive the work. Compare the [survey](../downloads/custom-parts/warehouse-1928.ifc) with the [reuse study](../downloads/custom-parts/warehouse-reuse.ifc). Check one pair by opening ID, then trace the west gable upstairs.

1. On the west elevation mark the old jambs at y = 6.20 and 7.80 m. Mark the spring at +7.20 and the crown at +8.00 m.
2. The bridge starts at y = 8.40 m in A and ends at y = 7.00 m in B. Mark the new jambs at y = 5.90 and 8.10 m. From the gallery at +4.20 m, take the head to +6.80 m.
3. Hatch the brick to remove under the sill and beside both jambs. Change hatch for the infill above the new head. It reaches 1.20 m at the crown. Record the need for a lintel, support during the works and a repair detail.
4. On a tracing, put a replacement window over the bridge and omit the first upper window on the south wall. The total still passes. Compare positions, correct both marks and trace the route onto the gallery.

Compare [A-401 and A-402](../appendices/drawing-sets.md#a-401-market-hall-north-wall) at full size. Follow the +7.900 m line to its label. It belongs to **Level 2 in A**. The warehouse arch rises another 100 mm to +8.000 m. At 1:50 the difference on the sheet is only 2 mm. Measure to the crown before deciding whether the upper window fits.

### What carries the brick above B01-D001?

![West gable from the bridge. Hatching distinguishes masonry removed beside and below the original window from the repair above the door head.](images/46-05-west-gable.svg)

Stand on the bridge looking east. North is on your left. The dashed line follows the original 1.60 m opening. Both new jambs lie beyond its spring points. How will the brick arch stand while the mason opens the sides?

Cut a section through the centre of `B01-D001`. The steel beam at x = 57.75 m carries the deck below your feet. Mark the door head at +6.80 m separately. ARC-09 shows the finished wall over the door. It leaves the support for the arch, the lintel bearings and the connection of the infill to the old brick undecided. Ask the structural designer for the support and sequence. On your drawing show where the weather seal returns at the head and jambs and where the repaired brick will be visible inside.

!!! tip "Keep the survey beside the refurbishment"
    Open ARC-08 for the original elevation and ARC-09 for the bridge portal. A status filter can bring back a demolished frame on screen. It cannot restore a wall cut that the new portal has replaced.

### From warehouse to market hall

Keep the brick walls and the first floor of the three west bays. Take out the roof, timber trusses, ground slab, cross walls, windows, loading doors, the rest of the first floor and the shed. The new steel roof and ground floor are insulated. Leave the brick exposed down to the inside of each reveal. The stair, lift and bridge lead to the new gallery.

## Concepts

### Three phases, one model

A refurbishment is drawn in phases. The *existing* drawings show the building as found, the *demolition* drawings what comes out, and the *new* drawings the result, with what's kept and what's added. German drawings colour them by convention: existing grey or black, demolition yellow, new red ([Chapter 61](../part-9-documentation-at-scale/61-drawing-styles-per-scale.md) sets that up as drawing styles).

You could keep a model per phase, but they'd drift apart. Keep one model with every element in it, the demolished ones too, and record each element's phase on the element. Each drawing then shows the elements whose phase it needs.

### Status in IFC

IFC records the phase in each element's common property set, `Pset_WallCommon`, `Pset_SlabCommon` and so on, as **Status**, an enumeration:

| Status | Meaning | The warehouse |
| --- | --- | --- |
| `EXISTING` | There now, and staying | The brick walls, the gallery's floor, its beams and columns |
| `DEMOLISH` | There now, to be removed | The roof, the trusses, the shed, the cross walls, the ground slab, the old windows and loading pairs, the first floor east of the gallery |
| `NEW` | To be built | The steel roof and its ties, the new floor, the new windows, both glazed entrances, the stair, the lift, the guard rail, and the bridge with its steel in the warehouse |
| `TEMPORARY` | Built for the works, removed after | Propping, a site hoarding |

Bonsai's **Status** panel, in the **Scheduling** tab, writes Status into the right common property set, or into its own `EPset_Status` for a class that has none, and it shows and hides elements by their Status. An element can carry more than one status, but give each one only one: a wall that's partly demolished is two walls.

### Split elements where the phase changes

The survey modelled the first floor as one slab. Now its west 12 m stay and the rest goes, so one slab can't have one status. Split it at the gallery's edge into two slabs, one `EXISTING` and one `DEMOLISH`. The same goes for anything that crosses the line: here only the floor does, because the beams and columns are separate elements on each bay line already.

### New in old openings

Think of the opening and the frame as two separate records. Mark all 36 original windows `DEMOLISH`. Detach each from its opening, keeping the window at the surveyed position with its original GlobalId. At 35 positions, keep the wall opening and its GlobalId. Attach one `NEW` steel window to each. The exception is the upper west gable, where the bridge needs a different cut.

![Figure 46-01 · The warehouse's ground floor in its three phases: existing, demolition, new](images/46-01-phases.svg){ width="900" }

## Split the first floor

Check that your active IFC is the working `ARC-09-warehouse-phases.ifc`. If you came straight to this step, make the copy described at the start of this chapter.

1. Select `Warehouse first floor` and duplicate it in place: ++shift+d++, then right-click to cancel the move. Rename the copy `Warehouse first floor, east`, and the original `Warehouse first floor, gallery`.
2. With the **Slab Tool** active and the original selected, press ++shift+e++ to edit its outline. Select the two vertices on its east edge, at x = 88.49, press ++g++, ++x++, type `-19.49`, ++enter++. Click the **tick** to finish. The gallery's floor now ends at x = 69.0, the third bay line.
3. Edit the copy's outline the same way, moving its two west vertices from x = 57.51 by `11.49`, so it starts at x = 69.0.

## Mark the demolition

Select what's demolished, then assign the status once.

| What | Elements |
| --- | --- |
| The roof | `Warehouse roof` and its two planes; the 21 members of the seven trusses |
| The shed | Its three walls and its roof. Its doorway goes with its wall |
| The ground floor | `Warehouse ground slab`, `Warehouse cross wall 1` and `2` |
| East of the gallery | `Warehouse first floor, east`; beams 4 to 7 (x = 73 to 85) and the columns at x = 73, 77 and 85 |
| The windows | All 36 `Warehouse window …` |
| The timber loading pairs | `Warehouse loading door south` and `Warehouse loading door north` |

1. Select them all (the Outliner's search, by name, helps).
2. In the **Scheduling** tab, open **Status**, click **Enable Status Filters** if it's off, and click the brush beside **DEMOLISH**.

![Screenshot 46-02 · The Status panel with a demolished window selected: the square marks DEMOLISH as the selected element's status, and the books icon each status that some element has: none, NEW, EXISTING and DEMOLISH. Each row has the eye, Select and the brush that assigns it](images/46-02-status-panel.png)

Hide them to check what's left: click the eye beside **DEMOLISH**, then the refresh icon. The walls, the gallery's floor and its structure remain: the building that stays.

## Model what's new

Keep **DEMOLISH** hidden while you work, so the new elements don't snap to old ones.

### The types

| Type | Make it from | Layers or profile |
| --- | --- | --- |
| `GN-350` | Duplicate `SL-250` | *Screed* 0.08, *XPS insulation* 0.12, *Concrete* 0.15. New ground slab |
| `RM-300` | Duplicate `RS-280` | *Steel* 0.03, *Mineral wool* 0.24, *Timber* 0.03. Dark brown standing-seam roof with its timber deck visible inside |
| `HEA-300` | Duplicate `TB-600x900` | Profile: an `IfcIShapeProfileDef` named `HEA 300`: width 0.30, depth 0.29, web 0.0085, flange 0.014. *Steel*. Ridge beam |
| `HEA-200` | Duplicate `TM-100x250` | `HEA 200`: 0.20, 0.19, 0.0065, 0.010. *Steel*, predefined type `RAFTER` |
| `SC-200` | Duplicate `CI-200` | Steel column, 0.20 × 0.20 |
| `TR-40`, `TN-72`, `TR-24` | Duplicate `HEA-200` | Profiles: `IfcCircleProfileDef`, radius 0.02, 0.036 and 0.012. *Steel*, predefined type `MEMBER`. The roof tie's bar, turnbuckle and hanger |
| `GP-20` | A new `IfcPlateType`, `SHEET` | *Steel* 0.02. The roof tie's gusset plate |
| `D-360-315` | Custom entrance from Chapter 18 | Fit two sets under the original loading arches. |
| `W-ST-160-280`, `W-ST-160-300` | Custom steel types from Chapter 18 | Map the new frame and glass to the surveyed spans, spring lines and crowns. |

Add the materials *Screed* and *XPS insulation* first. An I-section is a profile class of its own: in *Profiles*, choose `IfcIShapeProfileDef` before **+**.

### Floor and roof

| Element | Container | How |
| --- | --- | --- |
| `Market hall floor` | Market hall | **Slab Tool**, `GN-350`, the same outline as the old ground slab, **Direction** `NEGATIVE`, so its top is at ±0.00 |
| `Warehouse ridge beam` | Gallery | **Beam Tool**, `HEA-300`, **Axis** `mid-depth centre`: 31.24 long, **X** 57.38, **Y** 7, **Z** 11.048, **Rotation** 90, 0, 90, so the web stands upright |
| Rafters, 14 | Gallery | **Member Tool**, `HEA-200`, 7.616 long, as the old rafters in [Chapter 45](45-survey-site-levels-existing-warehouse.md#the-roof) but at **Z** 8.297: a south and a north one at x = 61, then an array of each, **Count** 7, **X** 4, **Use Local Space** off |
| Roof ties, 7 | Gallery | One under each rafter pair. See [The roof ties](#the-roof-ties) |
| `Market hall roof south` and `north` | Gallery | **Slab Tool**, `RM-300`, placed exactly as the old roof's planes, aggregated into an `IfcRoof` named `Market hall roof` |

Then clip the gables under the new roof: select both gables, then a new roof plane last, and press ++shift+e++; repeat for the other plane. The gables keep their shape, and now they're clipped to the roof that stays.

The roof is dark brown standing seam outside. Inside, the timber deck is left visible and the steel is black. Put the colour in each type's **Description**, where the drawings and the renders can read it.

### The roof ties

In this simplified gravity-load sketch the rafters transfer load towards the supports. A tie carries tension between the feet of a pair and limits outward spread. Leaving horizontal reactions out of the wall sketch assumes an effective tie. It does not establish the actual reactions or the capacity of the old masonry.

![Idealised section through a rafter pair with tension tie, ridge and wall reactions](../downloads/edition/roof-path.svg)

Ask the structural engineer to check the ridge and bearing reactions, wind and asymmetric load cases, tie forces, hanger, plates, connections, welds and existing supports. The diagram describes a proposal.

Each tie is six elements on the **Gallery**. Make the first at x = 61:

| Element | How |
| --- | --- |
| Two bars | **Member Tool**, `TR-40`, 5.72 long, **Rotation** −90, 0, 0, **X** 61, **Z** 8.36: the south one at **Y** 1.1, the north one at **Y** 7.18 |
| Turnbuckle | **Member Tool**, `TN-72`, 0.36 long, between the bars: the same rotation, at **Y** 6.82. It tightens the tie |
| Hanger | **Member Tool**, `TR-24`, 2.507 long, upright, from the turnbuckle at **Y** 7, **Z** 8.396 to the ridge beam. It stops the bar sagging |
| Two gusset plates | **Plate Tool**, `GP-20`, on the rafter's centreline from 0.60 to 1.10 m inside each wall's outer face. The bottom edge is at **Z** 8.30 and the top edge follows the rafter |

Select the six sources. In Bonsai’s **Array** use **Count 7**, **X** 4 m per step, **Y** and **Z** zero, **Use Local Space** off. In 0.9.0post1 Count includes the source. Six additional stations give **61, 65, 69, 73, 77, 81 and 85 m**. Check the preview for a last axis at 85 m before accepting. A station at 89 m means you made one too many.

Save a working IFC, close it and reopen. Compare with ARC-09. Filter names beginning `Warehouse roof tie `. Exclude the old truss ties. You should find seven sets of four members and two plates, **42 components**. Check plate centrelines, since their insertion faces are 10 mm off axis. The lowest steel is at 8.30 m.

The scheme includes seven ties. Sizes, connections and welds remain provisional pending structural review.

### Structure, brickwork and windows

1. **The gallery's edge.** The cross wall at x = 69 is going, and the beam above it needs a new support. Place a column of `SC-200`, **Height** 3.65, at x = 69, y = 7.
2. **The exposed brick.** Inspect the inner face of each wall. Check the curved reveals and record damaged brick for repair. Flag the wall, jambs and roof junction for a heat and moisture review.
3. **The windows.** Match the centres and sills in [Chapter 45](45-survey-site-levels-existing-warehouse.md). Fit `W-ST-160-280` in the 18 ground-floor window openings and `W-ST-160-300` in 17 upper openings. Hide `DEMOLISH` and check that each retained arch has exactly one filling.
4. **The bridge doorway.** Keep the survey as the record of the original cut. In the refurbishment remove the old west upper void. Place a `D-220-260` glazed pair at y = 7.00 m on the gallery, using the [custom door method](../part-3-building-elements/18-openings-doors-windows.md). Verify one void with one `IfcDoor` and two leaves.

### Open the hall from street to quay

In the survey, select **Warehouse loading door south**. Write down the GlobalId of the opening it fills. In the refurbishment, mark the timber pair `DEMOLISH` and detach the filling. Keep its geometry at the surveyed position for the demolition plan. Check that the opening still cuts the wall down to the floor.

Fit the [glazed entrance](../part-3-building-elements/18-openings-doors-windows.md#fit-a-glazed-pair-under-a-loading-arch) in that opening. Assign `NEW` to the door and keep `EXISTING` on the masonry. Repeat on the north wall. Turn the second occurrence through 180° so the leaves open towards the quay. Inspect the voids before and after. You should have the same two opening IDs and two new door IDs.

| Ground floor | Centre, m | Type | Mark on A-111 |
| --- | --- | --- | --- |
| South, street | (83, 0) | `D-360-315` | `B00-D001` |
| North, quay | (83, 14) | `D-360-315` | `B00-D002` |

![Looking in from the quay. The matching street entrance is visible through the centre pair, across the clear floor.](images/46-06-yard-entrance.jpg)

Compare A-121, A-122 and A-123. The boarded pairs appear in the survey and strip-out. Only the glazing and its steelwork should appear as new work in those two bays. Count one set per opening on A-601. The gallery door `B01-D001` is a third, separate entrance at +4.20 m.

### Stair, lift and guard rail

| Element | How |
| --- | --- |
| `Market hall stair` | In **Market hall**, create a straight steel `IfcStairFlight`, 1.20 m wide. Climb west from x = 75.72 to 69.00 between y = 12.29 and 13.49. Use two 15 mm plate stringers and 24 open treads, each 40 mm thick on a 280 mm going. The rise is 24 × 175 mm = 4.20 m. |
| Stair rails | Follow the nosings with a wall handrail at 0.90 m on the north side. Add a 1.10 m steel balustrade to the open side. Give each its own `IfcRailing`. |
| `Market hall lift` | Create one glazed `IfcTransportElement` of type `ELEVATOR` on **Market hall**. Reference it in **Gallery**. Place the south-west corner of its frame at (69.10, 0.56, 0.00) m. Both entrances face west. |
| `Gallery guard rail` | Run the 1.10 m steel guard along x = 68.95 from y = 2.685 to 12.29. Return its south end to the lift frame. Keep the stair and both lift approaches clear. |

Hide the roof and look straight down. Walk the route from the bridge to each landing. If the guard crosses the lift door or closes off the stair, move its endpoint. Check the separate steel treads and the three rails in ARC-09.

#### Fit the market hall lift

Stand under the gallery with your back to the west gable. The lift opens towards you, beside the south wall. Width runs along Y across the doorway. Depth runs east along X. If you draw a 1,100 × 1,400 mm shaft, you have already used all the available space for the inside of the car.

![The open lift at the foot of the gallery, with two glazed leaves parked beside the opening.](images/46-07-hall-lift.jpg){ width="670" }

*The car is on the market floor. The doors upstairs stay shut. Check the threshold, then look through the back of the car to the original brick and steel windows.*

1. **Set out the car.** Use the [Type 2 dimensions in the European Lift Association’s EN 81-70 guide](https://www.leia.co.uk/wp-content/uploads/2024/07/QTC-N2424-ELA_Information-Note-EN-81-70.pdf). In `Pset_TransportElementCommon`, set `CapacityPeople` to 8 and `CapacityWeight` to 630 kg. In `Pset_TransportElementElevator`, set `ClearWidth`, `ClearDepth` and `ClearHeight` to 1.10, 1.40 and 2.20 m. Model separate floor, roof and side panels. Measure between the finished faces.
2. **Allow for the shaft.** For this exercise use the single-entry, centre-opening 630 kg example in [KONE’s planning tables, pp. 3 and 5](https://www.kone.de/Images/download-kone-personenaufzug-monospace500-4dxpro-plan-DCH-2509_tcm26-130485.pdf). Leave 1.94 m clear across Y and 1.69 m along X. With 80 mm corner posts the glazed frame is 2.10 m wide and 1.85 m deep. Its west face clears the end of the retained beam by 25 mm.
3. **Make both landings.** Centre the openings on y = 1.61 m. Leave 900 mm clear between jambs and 2,100 mm to the head. Park the two 450 mm leaves to either side downstairs. Close the landing doors at +4.20 m and bridge the 100 mm setback with a flush sill. Keep the socket beside the lower approach on the south wall.
4. **Check the section.** Cut the new ground slab from (69.18, 0.64) to (70.87, 2.58) m with an `IfcOpeningElement` called `Market hall lift pit`. Reserve 1.05 m below the lower landing and 3.90 m clear above the upper one. The 80 mm cap reaches +8.18 m. Check it against the south rafter.
5. **Follow a rope.** In ARC-09, select `Market hall lift` and cut a north–south section through the car. Start at the crosshead on the car roof. Follow one of the four ropes up to the diverting sheave, across the top of the shaft, over the traction sheave and down to the counterweight on the south side. In this 1:1 arrangement, a metre of car travel corresponds to a metre of counterweight travel in the opposite direction.

![Four suspension ropes pass over the two sheaves. The teal motor sits behind the traction sheave. The orange governor wheel is in the foreground.](images/46-08-hall-hoist.jpg){ width="570" }

**Check the equipment.** Orbit behind the traction sheave to see the brake between it and the motor. Locate the supporting beams. Follow the separate rope from the orange governor wheel down to its tension pulley. In `KMU_Lift`, compare `Drive`, `Suspension` and `CounterweightSide` with the section. The equipment belongs to the lift’s `Body` representation. Selecting the assembly should still give you one lift in the schedule.

These are planning allowances for one arrangement. Have the supplier check the pit, headroom, refuge spaces, equipment and safety clearances against EN 81-20, and component design and tests against EN 81-50. The [European Commission describes the two standards’ roles](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=SWD%3A2026%3A22%3AFIN). Review accessibility, controls and the landing approaches for this conversion separately.

## The bridge

![Plan of the bridge with its staggered ends. Each pair of doors opens into the building and sits 400 mm from either deck edge.](images/46-03-bridge-plan.svg)

Follow [the brief](43-rheinhafen-quarter-brief.md#the-bridge) from the centre of the corridor to the centre of the gable. In section the deck falls 300 mm over the 9 m gap. In plan it shifts 1.40 m south. The walking line measures 9.108 m in plan, giving a gradient of 1 in 30.36. Keep the bridge in A's **Level 1**. Place the far door in **Gallery** and its bearing beam and columns in **Market hall**.

| Type | Make it from | Layers or profile |
| --- | --- | --- |
| `HEB-200` | Duplicate `HEA-300` | `HEB 200`: 0.20, 0.20, 0.009, 0.015. *Steel*. Truss chords and bearing beams |
| `SHS-120` | Duplicate `HEA-200` | Steel, 0.12 × 0.12, predefined type `MEMBER`. Truss diagonals and posts |
| `BF-200` | Duplicate `GN-350` | *Screed* 0.05, *Concrete* 0.15. The floor, concrete on a steel deck |
| `BR-200` | Duplicate `RM-300` | *Timber* 0.03, *Mineral wool* 0.14, *Steel* 0.03. The roof |

1. **Door pair at A.** Remove `Level 1 window east 1` and its opening. Use the same glazed pair as in the gable. At x = 48.00 the jambs fall at y = 7.30 and 9.50. Place the threshold at +4.50. The doors swing into the buildings.
2. **Floor and roof.** Draw the west end of `BF-200` from y = 6.90 to 9.90 at x = 48.00, +4.50. Draw the east end from y = 5.50 to 8.50 at x = 57.00, +4.20. Join corresponding corners. In the Slab Tool's local plane the length east is 9.005 m and the far edge shifts −1.40 m. Use **Rotation Y** 1.909° and **Direction** `NEGATIVE`. Put `BR-200` 2.90 m higher, layers upwards. Check that the ends are flush with both walls.
3. **Steel.** Measure 150 mm in from each side at the walls. Join those points for each truss axis. The axes turn 8.84° south of east. Place the bottom chords 300 mm below the deck surface and the top chords 100 mm below the roof soffit. Put the end posts at x = 48.10 and 56.90. Divide the distance between them into four panels and alternate the diagonals.
4. **Bearings.** Put the bracket at x = 48.10 on A. Extend the bottom chords through two pockets in the west wall to the beam at x = 57.75. Continue the skew through the pockets. Centre that beam at y = 6.883 and place its columns 1.70 m either side.
5. **Enclosure.** Fit four `GL-40` panels on each side. Each spans 2.277 m in plan, drops 75 mm and has vertical ends 2.90 m high. Check the 2.20 m door frames against the posts at both ends. Measure from the outside of each frame to the deck edge at the wall. You should get 400 mm at all four jambs. A 3.20 m opening would extend 100 mm beyond each side of the deck even before allowing for the truss.
6. **Space.** Trace the inside faces in plan for `01.07`, *Bridge*, on Level 1. In the electrical model check that the luminaires and detector follow its sloping centreline.

![Looking west from the bridge into Building A. Check the strips of wall outside both jambs and the position of the truss posts.](images/46-04-apartment-bridge.jpg){ width="670" }

[`build/s09_refurbishment.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/build/s09_refurbishment.py) does the same in its `_bridge` function, if you'd rather read the numbers than type them.

Select every new element, including the rafters' array copies, the openings' windows and the bridge, and click the brush beside **NEW** in the **Status** panel.

## Check your model

| Check | Expected |
| --- | --- |
| Statuses | Building B has 77 `DEMOLISH`, 14 `EXISTING` and 108 `NEW` elements plus seven truss assemblies. The bridge adds 28 `NEW` elements in A. |
| First floor | Two slabs, split at x = 69.0: the gallery `EXISTING`, the east part `DEMOLISH` |
| Show only EXISTING and NEW | The refurbished building: brick walls with new windows, the gallery on its beams and the new column, the steel roof with its ties, stair, lift and guard rail |
| Show only EXISTING and DEMOLISH | The retained elements and the outgoing assemblies. Use ARC-08 for the original upper west opening. |
| Gables | Clipped to both roofs, old and new |
| Doorways | 2.20 × 2.60 m at each end, centred on y = 8.40 in A and y = 7.00 in B |
| Bridge | 9.00 m gap, 9.108 m centreline in plan, 300 mm fall, two trusses, eight panes and space 01.07 |

### Check it by script, and total the phases

The table above is checked by eye. Phases are worth checking by script too, because a wrong status doesn't show until a drawing or a quantity is wrong. [`phases/check_phases.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/phases/check_phases.py) checks three rules for every element in a building, then totals what each phase has:

- every element has exactly one status, and every assembly's parts agree on theirs;
- no opening has more than one filling, the rule from [New in old openings](#new-in-old-openings);
- no new window or door is in a wall that's demolished.

```text
$ python check_phases.py ARC-09-warehouse-phases.ifc "Building B"
206 elements, 0 problems
DEMOLISH  IfcBeam                       4       2.3 m³
DEMOLISH  IfcColumn                     3       0.4 m³
DEMOLISH  IfcDoor                       2       1.5 m³
DEMOLISH  IfcMember                    21       5.0 m³
DEMOLISH  IfcSlab                       5     156.1 m³
DEMOLISH  IfcWall                       5      38.1 m³
DEMOLISH  IfcWindow                    36       2.9 m³
EXISTING  IfcBeam                       3       1.8 m³
EXISTING  IfcColumn                     2       0.3 m³
EXISTING  IfcSlab                       1      37.3 m³
EXISTING  IfcWall                       8     272.0 m³
NEW       IfcBeam                       2       0.4 m³
NEW       IfcColumn                     3       0.4 m³
NEW       IfcDoor                       3       0.9 m³
NEW       IfcMember                    42       0.7 m³
NEW       IfcPlate                     14       0.0 m³
NEW       IfcRailing                    3       0.2 m³
NEW       IfcSlab                       3     294.9 m³
NEW       IfcStairFlight                1       0.4 m³
NEW       IfcTransportElement           1       2.0 m³
NEW       IfcWindow                    35       2.9 m³
```

The check counts the 199 elements above and seven truss assemblies. The 21 truss members carry the status. Compare the outgoing and incoming quantities.

- **36 windows come out and 35 go in.** Two timber pairs also give way to two glazed entrances. The missing window is the west gable's first-floor window, whose place the bridge's doorway takes. A count that doesn't match is either that kind of decision or a window forgotten; here a script that pairs old and new windows by position found exactly that one.
- **156 m³ of slab is demolished**: the ground slab (60 m³), the first floor east of the gallery (63 m³), and the old roofs, the warehouse's two planes and the shed's (32 m³). And 38 m³ of wall: the two cross walls and the shed's three. That's what a demolition contractor prices, and it comes from the model, not from a separate take-off.
- **272.0 m³ of existing wall remains** after the portal and bearing pockets are cut. Compare the old west elevation in ARC-08 before measuring the infill.

The 14 gusset plates come to 0.04 m³ together, which rounds to nothing. The slab total allows for the lift pit. The lift volume includes the frame, glazing, car, hoisting machinery and rigging. For a material order, separate the steel, aluminium and glass. The 630 kg on the lift is its passenger load.

## Common problems

**The script reports an assembly whose parts disagree.**
: The status was assigned to some of a truss's members and not others. Select the assembly's parts together and assign it again.

**Assign Status changed some elements and not others.**
: It acts on selected elements, and array copies and parts of an aggregate are elements of their own. Select them too.

**An element shows in two phases' drawings.**
: It has two statuses. Alt-click the brush of the one it shouldn't have, to remove it.

**I see two cuts at the same window.**
: Inspect the opening relationships. Detach the outgoing frame and reuse the surveyed opening for the new frame. Confirm the original opening ID and a single filling. The west portal alone replaces the old cut.

**The duplicated floor moved.**
: The duplicate started a move. Undo, or set its **X**, **Y** and **Z** back to the original's.

## Checkpoint

The check is `project/harbour/phases/check_phases.py`. `ARC-09-warehouse-phases.ifc`: the warehouse in three phases, every element with a Status, the first floor split at the gallery's edge, and the steel roof, insulated floor, steel windows, column, stair, glazed lift and rails. Follow the exposed brick all the way into each reveal.

## Next

[Chapter 47](47-complex-walls.md) turns back to Building A and its walls.

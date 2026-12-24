---
shots:
- id: 18-06
  file: images/18-06-street-entrance.jpg
  kind: render
  size: [1080, 810]
  status: manual
  note: scripts/render/render_views.py on RHQ-federated-C01.ifc, look-C01.json and details-C01.json, view street-entrance
- id: 18-04
  file: images/18-arched-windows.svg
  kind: diagram
  status: manual
- id: 18-05
  file: images/18-bridge-overlay.svg
  kind: diagram
  status: manual
- id: 18-02
  file: images/18-02-door-parameters.png
  kind: ui
  size: [1225, 700]
  status: recipe
  checkpoint: 18-openings
  crop: [3228, 1345, 3840, 1695]
  teardown: C.restore_panels()
  setup: |
    door = tool.Ifc.get().by_type("IfcDoor")[0]
    obj = tool.Ifc.get_object(door)
    C.select(obj)
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, active_object=obj, object=obj):
        bpy.ops.bim.enable_editing_door()
    C.restore_panels()
    C.open_panels(["BIM_PT_tab_parametric_geometry"], {"BIM_PT_tab_parametric_geometry", "BIM_PT_door"})
    C.tab("GEOMETRY")
    C.properties_width(610)
- id: 18-03
  file: images/18-03-south-facade.png
  kind: ui
  size: [1250, 960]
  status: recipe
  checkpoint: 18-openings
  crop: [952, 261, 2952, 1797]
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)   # a previous shot may have hidden things
    bpy.context.view_layer.objects.active = None
    import mathutils
    import ifcopenshell.util.element as E


    def hide(test):
        """Hide spaces, and every element for which test(element, container name, max y) is true."""
        for e in tool.Ifc.get().by_type("IfcProduct"):
            o = tool.Ifc.get_object(e)
            if not o or not (e.is_a("IfcElement") or e.is_a("IfcSpace")):
                continue
            c = E.get_container(e)
            y = max((o.matrix_world @ mathutils.Vector(v)).y for v in o.bound_box)
            if e.is_a("IfcSpace") or test(e, c.Name if c else "", y):
                o.hide_set(True)


    hide(lambda e, c, y: False)
    C.properties_width(610)
    C.view((9, 6, 4.8), azimuth=-10, elevation=6, distance=23.5, overlays=True)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [21 · Openings, doors and windows](../v1-5-part-03/021.md).

# 18. Openings, doors and windows

--8<-- "tested-on.md"

A door in IFC is never just a door-shaped object in front of a wall. It's three things: a hole in the wall, the door that fills it, and the relationships that tie them together. Bonsai's Door and Window tools create all three at once. In this chapter you'll make parametric door and window types and put the shop entrance, two shop windows and six office windows into the south facade.

## Concepts

### Openings and fillings

| Entity | Role |
| --- | --- |
| `IfcOpeningElement` | The void. It's subtracted from the wall's geometry. |
| `IfcRelVoidsElement` | Links the opening to the wall it cuts |
| `IfcDoor`, `IfcWindow` | The filling |
| `IfcRelFillsElement` | Links the door or window to the opening it fills |

Keeping the opening separate from the door is what lets a model answer questions like "which wall is this door in?" and lets other software cut the wall correctly without guessing. It's also why an opening can exist with nothing in it, such as a service penetration or an empty arch.

### Parametric types

Bonsai can create door and window types whose geometry is generated from a few parameters: overall width and height, operation type, lining and frame sizes. The parameters live in a property set on the type (`BBIM_Door` or `BBIM_Window`), so every door of a type shares them. Change the width on one door, and all doors of that type change, together with their openings.

The doors and windows in the demo library (DT01, WT01) aren't parametric. They're fixed shapes. For the reference building, you'll make parametric ones.

## Make the door type

If you're starting here, open [`17-structure.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/17-structure.ifc).

1. Click the **Door Tool** in the Viewport toolbar.
2. In the sidebar's **Tool** tab, click **Launch Type Manager**.
3. Click **Create New IfcDoorType**. The **Add Element** dialog asks for:
    - **Name**: `D01`
    - **Description**: `Shop entrance door`
    - **Predefined Type**: leave as `DOOR`
    - **Representation**: choose **Door**, the parametric door. The default, **No Geometry**, makes a type with no shape.
4. Click **OK**, then **Close** the Type Manager.

D01 starts as a single-swing door, 0.9 m × 2.0 m. You'll change that once there's a door in the model to look at.

### The Add Element dialog

**Create New** in any tool's Type Manager opens the same dialog. Its fields:

| Field | What it sets |
| --- | --- |
| **Name** and **Description** | The new type's name and description |
| **Definition** and **Class** | Only when the dialog isn't opened from a specific tool: what kind of thing to make, and its IFC class |
| **Predefined Type** | The more specific kind, where the class has them. **USERDEFINED** adds a field to type your own |
| **Featured Object** | Only for openings and other features: the element the feature belongs to |
| **Representation** | The shape to start with, listed below |
| **Object** or **Profile** | For **Tessellation From Object**, the Blender object to copy the shape from. For **Extruded Profile**, the profile to use |
| **Contexts** | Which representation context the shape is stored in ([Chapter 9](../part-2-project-setup/09-schemas-units-templates/index.md#representation-contexts)) |

The **Representation** choices depend on the class:

| Representation | Offered for | What you get |
| --- | --- | --- |
| **No Geometry** | Everything | No shape |
| **Door**, **Window**, **Stair**, **Railing**, **Roof** | Doors, windows, stairs, railings, roofs (and slabs and coverings, for **Roof**) | Bonsai's parametric shape, generated from settings |
| **Rectangular**, **Circular** and hollow **Distribution Segment** | Duct, pipe and cable segments | A profile with connection ports. Cable carriers also get **U-Shape** |
| **Vertical Layers** | Types | A layer set, like a wall |
| **Horizontal Layers** | Types | A layer set, like a slab |
| **Extruded Profile** | Types | A profile set, like a column |
| **Tessellation From Object** | Everything | A copy of a Blender object's mesh |
| **Custom Tessellation** | Everything | A simple box made of faces, to edit |
| **Custom Extruded Solid** | Everything | An extrusion of a shape you draw |

## Place the shop door

The entrance is in the middle of the south wall, on grid A between 02 and 03.

1. Check that the default container is **Ground Floor**, and that **D01** is the active type. Leave **Relative Level** at 0: it's the height of the door's bottom above the storey.
2. Orbit so you can see the outside face of the south wall.
3. Hover over the Viewport and press ++shift+a++. A door outline follows the mouse.
4. Click on the face of the south wall, roughly between grids 02 and 03.

Bonsai adds the door with its corner at the point you clicked. It adds an opening and cuts it out of the wall it snapped to.

!!! warning "Check it cut the wall"
    Snapping picks whatever is nearest the mouse. In this edition's tests it sometimes picked the slab under the wall instead. If the wall has no hole, select the door, ++shift++-click the wall, and press ++shift+o++ (**Apply Void**). That creates the opening and the relationships.

### Set the size and operation

1. Select the door.
2. Open *Geometry and Materials › Parametric Geometry › Door*, and click the **edit** icon.
3. Set **Door Operation Type** to `DOUBLE_DOOR_SINGLE_SWING`, **Overall Width** to `1.8` m and **Overall Height** to `2.3` m.
4. Click **Finish Editing**.

![Screenshot 18-02 · D01's door parameters](images/18-02-door-parameters.png){ width="612" }

The door and its opening grow together. The other parameters (lining, casing, threshold, panel) set the frame details, and appear in drawings at larger scales.

### The Door panel in full

When the door isn't being edited, the panel shows its settings read-only in three boxes, general, lining and panel, with a pencil to edit them and an **X** (**Remove Door**) that removes the parametric settings and keeps the current shape. An `IfcDoor` with no settings shows **No Door Found** and a **+** to make it parametric.

While editing:

| Setting | Default | What it sets |
| --- | --- | --- |
| **Door Operation Type** | SINGLE_SWING_LEFT | How the door opens: **SINGLE_SWING_LEFT** or **_RIGHT**, **DOUBLE_SWING_LEFT** or **_RIGHT** (swings both ways), **DOUBLE_DOOR_SINGLE_SWING**, **SLIDING_TO_LEFT** or **_RIGHT**, or **DOUBLE_DOOR_SLIDING** |
| **Overall Width** and **Overall Height** | 0.9 m and 2.0 m | The size of the door, and so of its opening |
| **Lining Depth** and **Lining Thickness** | 50 mm and 50 mm | The frame's depth into the wall and its width |
| **Lining Offset** | 0 | Moves the lining in from the wall's outer face. A value above 0 means no casing |
| **Lining to Panel Offset X** and **Y** | 25 mm each | The gap between the frame and the leaf |
| **Transom Thickness** and **Transom Offset** | 0 and 1.525 m | Set a thickness above 0 to add a transom, at this height above the floor, with glazing above it |
| **Casing Thickness** and **Casing Depth** | 75 mm and 5 mm | The trim around the frame. Needs **Lining Offset** at 0 |
| **Threshold Thickness**, **Depth** and **Offset** | 25 mm, 100 mm and 0 | The threshold at the bottom. Set the thickness to 0 for none |
| **Panel Depth** | 35 mm | The leaf's thickness |
| **Panel Width Ratio** | 1.0 | The leaf's width as a share of the clear opening. Below 1 for an unequal pair |
| **Window Frame Thickness** and **Depth** | 35 mm each | The frame of the glazing above a transom |
| **Lining Material**, **Panel Framing Material**, **Glazing Material** | | Materials for the parts. Glazing is only offered when there's a transom |

**Finish Editing** saves, and the cross cancels. Changes apply to the type, so every door of the type changes.

### Move a door or window

The door should be centred on the wall at x = 9.0 m. A 1.8 m door therefore starts at x = 8.1 m.

1. Select the door.
2. In *Geometry and Materials › Placement*, set **X** to `8.1`. You can also press ++g++, ++x++, type the distance, and press ++enter++.
3. The door moves, but the opening stays where it was. Select the door, ++shift++-click the wall, and press ++shift+o++ (**Apply Void**). The opening moves to the door.

This was checked on Bonsai 0.9.0post1: selecting the wall and pressing ++shift+g++ (**Regen**), which the official guide suggests, didn't move the opening (see [errata](../appendices/upstream-errata.md) E-7).

## Make the window types

Make two window types the same way as the door: **Window Tool**, **Launch Type Manager**, **Create New IfcWindowType**, with **Representation** set to **Window**.

| Type | Description | Partitioning | Width × height | Used for |
| --- | --- | --- | --- | --- |
| W01 | Shop window | `DOUBLE_PANEL_VERTICAL` | 2.4 m × 2.4 m | Ground floor |
| W02 | Office window | `DOUBLE_PANEL_VERTICAL` | 1.5 m × 1.5 m | Levels 1 and 2 |

You'll set the partitioning and size after placing the first window of each type, under *Parametric Geometry › Window*, as for the door.

### The Window panel in full

The Window panel works like the Door panel. Its settings:

| Setting | Default | What it sets |
| --- | --- | --- |
| **Window Type** | SINGLE_PANEL | How the window is divided: **SINGLE_PANEL**; **DOUBLE_PANEL_HORIZONTAL** or **_VERTICAL**; **TRIPLE_PANEL_BOTTOM**, **_TOP**, **_LEFT**, **_RIGHT**, **_HORIZONTAL** or **_VERTICAL** |
| **Overall Width** and **Overall Height** | 0.6 m and 0.9 m | The size of the window and its opening |
| **Lining Depth**, **Lining Thickness**, **Lining Offset** | 50 mm each | The outer frame, and how far in from the wall's face it sits |
| **Lining to Panel Offset X** and **Y** | 25 mm each | The gap between the outer frame and the casements |
| **Mullion Thickness**, **First Mullion Offset**, **Second Mullion Offset** | 50 mm, 0.3 m, 0.45 m | Vertical divisions: their thickness and the distance of each centre from the frame. Used by the vertical and triple types |
| **Transom Thickness**, **First Transom Offset**, **Second Transom Offset** | 50 mm, 0.3 m, 0.6 m | The same for horizontal divisions |
| **Frame Depth** and **Frame Thickness** | 35 mm, for each panel | The casement frames, one value per panel |
| **Lining Material**, **Framing Material**, **Glazing Material** | | Materials for the parts |

## Place the windows

For windows, **Relative Level** is the sill height above the storey.

| Storey | Type | Relative Level | Left edge at x = |
| --- | --- | --- | --- |
| Ground Floor | W01 | 0.5 m | 2.0, 13.6 |
| Level 1 | W02 | 0.9 m | 2.25, 8.25, 14.25 |
| Level 2 | W02 | 0.9 m | 2.25, 8.25, 14.25 |

For each storey:

1. Set the storey as the default container. Windows are contained in the default container and their height is measured from it.
2. Choose the type and set **Relative Level**.
3. Press ++shift+a++ and click on the south wall of that storey, once per window.
4. Correct the X positions in *Placement* if needed, followed by ++shift+o++ with the window and the wall selected.

After the first W01 and the first W02, edit their parameters. The rest follow, because they're occurrences of the same types.

![Screenshot 18-03 · The south facade with its door and windows](images/18-03-south-facade.png){ width="625" }

## Check the types' attributes

The shapes are right now, but in Bonsai 0.9.0post1 the *types* aren't quite. Editing a door's or window's parameters updates the occurrence and the type's `BBIM_Door` or `BBIM_Window` property set, but not the type's own IFC attribute, which is what other software reads. Check and fix the three types before you go on:

| Type | Attribute | Should be |
| --- | --- | --- |
| D01 | `OperationType` | `DOUBLE_DOOR_SINGLE_SWING` |
| W01 | `PartitioningType` | `DOUBLE_PANEL_VERTICAL` |
| W02 | `PartitioningType` | `DOUBLE_PANEL_VERTICAL` |

1. Select an occurrence of the type, such as the shop door.
2. In *Object Information › Type*, look at **Type Attributes**. If the value is `NOTDEFINED` or empty, click **Edit**, choose the value from the table, and click the tick. ([Chapter 23](../part-4-data/23-types-and-occurrences.md#the-type-panel) explains this panel.)
3. Do the same for a W01 and a W02 window.
4. Save, close and reopen the file, and check the three values again.

The checkpoint file has these values set.

## Door and Window Edit Tools

The Door and Window Tools show the type, **Add** and **Relative Level**, as you've used them. With a door or window selected, their **Edit Tools** add:

| Tool | Shortcut | What it does |
| --- | --- | --- |
| **Relative Level**, with refresh | | Moves the selected doors (bottom) or windows (sill) to this height above the storey |
| **Flip** | ++shift+f++ | Flips the door or window so it opens the other way, keeping its position |
| **Apply Void** | ++shift+o++ | With a wall selected too: cuts the door's or window's opening into the wall, or moves the opening to match |
| **Toggle Openings** | ++alt+o++ | Shows the openings of the selected walls as objects you can move. **Edit** saves them and **Hide** puts them away |
| **Clone Opening** | ++shift+l++ | With an opening active: copies it into the other selected elements |

The other tools, such as Align and Aggregation, work as for walls.

### The Voids panel

*Geometry and Materials › Geometric Relationships › Voids* lists an element's openings and what fills them:

- For a **wall**, each opening by name, with the door or window that fills it (click to select it) and an **X** to remove the opening. If the wall has none, it says **No Openings**.
- For a **door or window**, the opening it fills and the wall that opening cuts.
- For an **opening**, its fillings, each with an **X** to remove the link, and **Remove Opening**.
- **Add Opening** at the top cuts an opening for the selected elements, the same as ++shift+o++.

## When a standard type is not enough

You need a balcony door with two glazed leaves. You also need a window for a 1928 warehouse whose opening has a semicircular head. The first has to read as a door in plan and as glass in the daylight study. The second has to cut a curved hole through the brick. A convincing front view could hide a mistake in either one.

Try the standard parameters first. A glazed transom still leaves the door leaf below it. A timber finish may need only a style. For a one-off shape you can [classify a custom element](22-custom-elements/index.md). When the part repeats, must change size, or needs separate materials and a plan symbol, make a reusable type.

Save your KMU work before opening a study. Each file below is a separate teaching model in metres. You can complete the inspection in Bonsai without running code. The generation and geometry checks use IfcOpenShell 0.9.0post1. An independent Bonsai walkthrough and plotted sheet check are still due.

### Make a glazed balcony door

Open [glazed-doors.ifc](../downloads/custom-parts/glazed-doors.ifc) with **File › Open IFC Project**. The wall contains two practice doors of one type. Use these two occurrences to test a change before you try it on a whole floor.

1. Select `DEMO-D001`. Confirm `IfcDoor`, the type `D-135-250-GL` and the operation `DOUBLE_DOOR_SINGLE_SWING`. Find the opening and host wall in [Voids](#the-voids-panel).
2. In [Representations](22-custom-elements/index.md#representations), inspect what the type supplies for a model view, a plan view and an elevation profile. The body has two glazed leaves. The plan needs two swings. The opening uses the full outline.
3. Inspect the body items. Match the *Lining* and *Framing* shape aspects to aluminium and *Glazing* to glass. In the material constituent set the names correspond to the aspects. A surface style controls appearance. The constituent records what the part is made of.
4. Read `Pset_DoorCommon.GlazingAreaFraction` on the type. Divide the two panes’ projected area by the whole door rectangle. The supplied study gives about 0.679. Use the measured value for each type. A glazed door belongs in the door schedule even when its panes enter a daylight calculation.
5. Repeat the inspection on `DEMO-D002`. Both doors use the same representation maps. Their marks, positions and opening relationships belong to the individual occurrences.

| Input to the study | Value |
| --- | --- |
| Width and height | 1.35 × 2.50 m |
| Lining depth and thickness | 70 and 60 mm |
| Leaf frame depth and thickness | 60 and 80 mm |
| Setback from the outside face | 170 mm |
| Operation | Two single-swing leaves |

The generator borrows a two-panel window body for the glazing, then uses a door representation for the swings. It assigns both to an `IfcDoorType`. Open `glazed_door_type` in the [source](../downloads/custom-parts/custom_parts.py) to see where the body items acquire their own names and materials. The `KMU_CustomPart` property set keeps the generator name and dimensions with the type.

On the Quarter, check the balcony doors on both residential floors. There are twelve of type `D-135-250`, one for each apartment. Count the door IDs from ARC-06 on and trace one through the swing, hardware schedule and drawing. The two practice marks above are local to this exercise.

### Build a window for a brick arch

The warehouse has had round-headed openings since 1928. The client wants to see the brick inside the market hall. Stand at a stall and look obliquely through a window. You should see a masonry reveal up the jamb and around the head. If the wall has a rectangular cut, daylight will show above the curved frame at both corners.

![Both openings span 1.60 m. The lower window is 2.80 m high and the upper one is 3.00 m high. Three uprights reach into the arch.](images/18-arched-windows.svg)

*The spring line is where the vertical jambs meet the curve. The sill dimensions start at the floor of each storey. The brick pattern is illustrative.*

Open [warehouse-1928.ifc](../downloads/custom-parts/warehouse-1928.ifc). The study isolates the perimeter walls up to the eaves. The roof, floor structure, gallery and bridge steel belong to the full project.

1. Select `EX-S0-01`, the first ground-floor window on the south side. Measure the opening at its widest point. Halve the 1.60 m span to get the **0.80 m radius**.
2. Measure from the sill to the crown. Subtract the radius to find the straight jamb. Downstairs, 2.80 − 0.80 = **2.00 m**. Try the calculation on `EX-S1-01` upstairs before looking at the table.
3. Start at (0, 0) on the sill. Draw to (1.60, 0) and then to (1.60, 2.00). Take a three-point arc through (0.80, 2.80) to (0, 2.00). Close the left jamb back to the sill.
4. Sweep the outline through the wall for the opening. For the frame, subtract a second outline inset 65 mm, keeping the arc centre fixed. The inside radius becomes 0.735 m. Glaze that profile. Set a 40 mm transom just below the spring and two 24 mm bars below it to form three rows. Divide the clear width in four. Carry the 36 mm centre bar and two 24 mm side bars into the arch. Trim the bars at the frame and butt them at the rails so the take-off counts each crossing once.
5. Place the window 170 mm behind the outside face in this study. Relate the opening to the brick wall with `IfcRelVoidsElement` and the window to the opening with `IfcRelFillsElement`. In the generator, follow `outline`, `arched_type` and `opening` in that order.
6. Check the elevation, a section through the crown and a plan just above the spring line. The opening must narrow above the spring. In a disposable copy, remove only the filling. The hole should still have its round head. Close the experiment without overwriting the study.

| Opening | Sill above floor | Jamb | Crown above floor | Wall thickness |
| --- | ---: | ---: | ---: | ---: |
| Market floor | 0.90 m | 2.00 m | 3.70 m | 510 mm |
| Upper floor | 0.80 m | 2.20 m | 3.80 m | 380 mm |

Check the lower opening independently. A rectangle plus a semicircle gives 1.60 × 2.00 + π × 0.80² / 2 ≈ **4.205 m²**. Upstairs the same calculation gives **4.525 m²**. These are the holes in the brick. The glass starts inside the frame, and the steel bars obscure part of it.

### Replace a window and keep its opening

Open [warehouse-reuse.ifc](../downloads/custom-parts/warehouse-reuse.ifc). Compare `ST-S0-01` with `EX-S0-01`. The masonry opening has the same `GlobalId`. The new steel window has its own ID. Compare the *Status* on the two window types. Eighteen ground-floor and eighteen upper windows become eighteen and seventeen. The west gable’s upper opening changes use.

Stand on the bridge facing the west gable. At the office end the centre is y = 8.40 m. Follow the diagonal route south by 1.40 m and you arrive on the original window centre at y = 7.00 m. Overlay the two cuts on the same elevation.

| West gable | South jamb | North jamb | Head above gallery |
| --- | ---: | ---: | ---: |
| Original window | y = 6.20 m | y = 7.80 m | 3.80 m at the crown |
| Glazed door pair | y = 5.90 m | y = 8.10 m | 2.60 m |

![Looking east, north is left. The door opening is centred on the old arch and wider by 300 mm on each side.](images/18-bridge-overlay.svg)

Widen the opening **300 mm on each side** and take out the 800 mm below the sill. Above the door, the old crown is **1.20 m higher**. Record the infill and support for review. In the reuse study select `B01-D001`. Check for a single wall cut, two door swings in plan and a glazed pair in the model. Both jambs sit 400 mm inside the sides of the 3.00 m deck.

Both studies show exposed brick. The window head is cut through the wall itself. There is no continuous internal board across the reveals. Any change to the wall build-up needs a new section, thermal and moisture review, quantities and daylight check.

### Fit a glazed pair under a loading arch

Look to the left in the [hall concept](../part-7-a-larger-project/43-rheinhafen-quarter-brief.md#where-does-the-bridge-land). Which of the four lower lights would you push to get out? The handles give it away. The middle pair moves. The narrow lights at the sides stay fixed.

![Street entrance seen from the hall. Two pull handles meet in the middle. A shallow brick arch spans the sidelights and the two leaves.](images/18-06-street-entrance.jpg)

Open the 1928 study again. Find `EX-S0-07` on the south wall. Its boarded timber leaves hang under a **segmental arch**. A semicircle over this 3.60 m opening would rise 1.80 m. Here the rise is only 530 mm. Take three points from the masonry before you draw the new frame.

1. In a copy, set the local origin at the left jamb on the floor. In elevation draw the sides up to 2.62 m. Pass a circular arc through the left spring, the crown at (1.80, 3.15) and the right spring at (3.60, 2.62). Close the profile along the floor. Use it for the void. Keep the threshold clear of frame members.
2. For the **Model / Body** of `D-360-315`, set the black steel lining 170 mm into the reveal. Offset the jambs and head inwards by 65 mm. Use a 90 mm deep section. Span the opening with a 100 mm rail whose underside is 2.35 m above the floor.
3. Mark the hinge lines at 0.80 and 2.80 m. Give each central leaf a nominal metre. Glaze both leaves and the two fixed sidelights. Add paired vertical pulls at the meeting stiles. Divide the curved glass above the rail into eight lights with seven vertical bars.
4. Give the type one **Elevation / Profile** for the full cut and one **Plan / Body** with two outward swings between the hinge lines. Set the operation to `DOUBLE_DOOR_SINGLE_SWING`. Assign **Framing** and **Glazing** to the corresponding items and material constituents.
5. Open the reuse study. Inspect `B00-D001` in plan, elevation and 3D. Follow the opening back to `S0-07` in the survey. Repeat on the opposite wall with `N0-02` and `B00-D002`. The two occurrences share a type. Each has its own mark and fills one opening.

The generator's `Study.hall_type` builds the boarded and glazed versions. Compare the leaves in plan. The original loading pair spans nearly the full bay. The new pair swings between the sidelights. The 2 m dimension sets out the pair. Measure the clear passage separately with the leaves open.

### Build one bay yourself

Save the [generator](../downloads/custom-parts/custom_parts.py) in a working folder. Use Python with NumPy and IfcOpenShell 0.9.0post1 installed. Save the following as `one_bay.py` beside the generator and run `python one_bay.py` in that folder. It builds a practice wall in a new file, separate from both projects. All dimensions here are in metres.

```python
from pathlib import Path
from custom_parts import Study

target = Path("one-bay.ifc")
if target.exists():
    raise FileExistsError(target)

study = Study("One bay")
floor = study.storey("Ground", 0.0)
wall = study.wall(floor, "Brick", (0.0, 0.0, 0.0), 6.0, 0.51, 4.20)

door = study.glazed_door_type(1.35, h=2.50, setback=0.17)
study.opening(floor, wall, "Door cut", (0.825, 0.0, 0.0), 0.0,
              0.51, 1.35, 2.50, door, arched=False, mark="D01")

window = study.arched_type("Round head", 2.80, "EXISTING")
study.opening(floor, wall, "Window cut", (3.70, 0.0, 0.90), 0.0,
              0.51, 1.60, 2.80, window, mark="W01")

study.model.write(str(target))
```

Open `one-bay.ifc`. From the left end of the wall, the door centre is at 1.50 m and the window centre at 4.50 m. The coordinates in the script locate the **left** jamb. Check the door threshold at zero, the window sill at 0.90 m and the head at 3.70 m. Take a horizontal section through both openings at 1.20 m. Move it up to 3.30 m, halfway between spring and crown. What is left of the door? How much of the window can you still see?

Follow the two calls to `opening` in the generator. Each cuts the host, assigns the type to one occurrence and relates that filling to its void. The door needs `arched=False`. Trace the two swings to `add_door_representation` and the two panes to `add_window_representation`. A single door can use both because each representation serves a different view.

### Regenerate the parts and check both sizes

Save the [checker](../downloads/custom-parts/test_custom_parts.py) beside the generator. Run these commands in the same folder. Choose unused output directory names.

```text
python custom_parts.py original
python custom_parts.py wider --door-width 1.50
python test_custom_parts.py original --wide wider
```

Open the two door files in turn. Check that the labels, occurrence IDs and centre lines stay put while both doors and both holes widen by 150 mm. The study regenerates the entire practice wall and its openings. Rebuilding a type alone in a live project can leave the old openings in place. If only one door changes, give it a separate type.

For an existing project, try this sequence on a copy. Read the generator and the JSON parameters on the type. Save each occurrence’s ID, mark, centre and properties. Build the revised body, plan and profile once. Point every affected door at the new representation maps before retiring unused maps. Recut the voids from the revised profile. To widen symmetrically by 150 mm, move each left jamb 75 mm towards the left. Reopen the copy and compare the saved records, glazing fraction, drawings and schedule. The practice generator writes fresh files and cannot preserve changes made by hand in another model.

!!! warning "Keep the generator with the model"
    These parts use `KMU_CustomPart`. Adding `BBIM_Door` or `BBIM_Window` parameters and regenerating with a standard tool can replace the custom shapes. Preserve the source IFC. Test a change on a separate copy before adopting it.

**One colour on the whole door?** Inspect the separate material assignments and the styles on the actual items. **A blank door after a rebuild?** Check that each occurrence points to the new maps before removing any old ones. **A schema error on a shape aspect?** Check `ProductDefinitional`. The IFC4 studies set it to false for the individual parts. **A scale error?** Check the project length unit before transferring any dimensions.

The canopy above the practice doors uses the same method. [Inspect its steel and glass](22-custom-elements/index.md#make-a-canopy-from-separate-parts) when you reach custom elements. Reopen your KMU project before continuing with its checkpoint.

## Common problems

**The door went into the wrong storey, or floats above the floor.**
: Doors and windows are placed relative to the *default container*, not the wall you click. Set the default container first.

**The door opens outward.**
: Select the door and press ++shift+f++ (with the Door Tool active) to flip it.

**The type's operation type doesn't match the door.**
: In Bonsai 0.9.0post1, editing the door parameters updates the door you edited (`IfcDoor.OperationType`) and the type's `BBIM_Door` property set, but not the type's own `OperationType` attribute. Windows have the same issue with `PartitioningType`. The geometry is right. Fix the types as in [Check the types' attributes](#check-the-types-attributes).

**A hole without a door, or a door without a hole.**
: Select the door, the wall, or the opening, and check *Object Information › Object* for the relationships. ++shift+o++ with both selected repairs most cases.

## Checkpoint

[`18-openings.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/18-openings.ifc): everything from Chapter 17 plus parametric types D01 (1.8 m × 2.3 m double door), W01 (2.4 m × 2.4 m) and W02 (1.5 m × 1.5 m), with the shop door and two shop windows on the ground floor and three office windows on each of Levels 1 and 2. Each has its own opening in the south wall.

## Next

[Chapter 19](19-stairs-and-railings.md) connects the floors with a stair.

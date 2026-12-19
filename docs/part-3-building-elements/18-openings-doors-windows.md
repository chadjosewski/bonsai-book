---
shots:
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
---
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

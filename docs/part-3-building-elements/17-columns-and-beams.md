---
shots:
- id: 17-00
  file: images/17-00-beam-end-overlap.svg
  kind: diagram
  status: manual
- id: 17-01
  file: images/17-01-profiles-panel.png
  kind: ui
  size: [1225, 1160]
  status: recipe
  checkpoint: 17-structure
  crop: [3228, 535, 3840, 1115]
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    bpy.ops.bim.load_profiles()
    props = bpy.context.scene.BIMProfileProperties
    props.active_profile_index = [i for i, p in enumerate(props.profiles) if p.name == "RC 300x300"][0]
    C.tab("GEOMETRY")
    C.properties_width(610)
- id: 17-02
  file: images/17-02-column-profile.png
  kind: ui
  size: [1225, 1270]
  status: recipe
  checkpoint: 17-structure
  crop: [3228, 1030, 3840, 1665]
  setup: |
    column = tool.Ifc.get().by_type("IfcColumn")[0]
    obj = tool.Ifc.get_object(column)
    C.select(obj)
    bpy.ops.bim.enable_editing_assigned_material(obj=obj.name)
    item = [p for p in tool.Ifc.get().by_type("IfcMaterialProfile") if p.Name == "RC 300x300"][0]
    bpy.ops.bim.enable_editing_material_set_item(obj=obj.name, material_set_item=item.id())
    C.tab("GEOMETRY")
    C.properties_width(610)
- id: 17-03
  file: images/17-03-shop-floor-frame.png
  kind: ui
  size: [1300, 820]
  status: recipe
  checkpoint: 17-structure
  crop: [952, 398, 2953, 1660]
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


    hide(lambda e, c, y: c != "Ground Floor" or (y < 1.0 and not e.is_a("IfcSlab")))
    C.properties_width(610)
    C.view((9, 6, 1.5), azimuth=-22, elevation=28, distance=18, overlays=True)
- id: 17-04
  file: images/17-04-column-edit-tools.png
  kind: ui
  size: [1224, 1080]
  status: recipe
  checkpoint: 17-structure
  crop: [3228, 40, 3840, 580]
  teardown: C.tool_panel_off()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.select(tool.Ifc.get_object(tool.Ifc.get().by_type("IfcColumn")[0]))
    C.properties_width(610)
    C.tool_panel("bim.column_tool")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [20 · Columns, beams and profiles](../v1-5-part-03/020.md).

# 17. Columns and beams

--8<-- "tested-on.md"

The shop floor is 12 m deep. That's too far for a 220 mm slab to span in one go, so it gets a downstand beam along grid B, carried by two columns. In this chapter you'll make the concrete profiles, a column type and a beam type, and place them without double-counting any concrete.

## Concepts

### Profiles instead of layers

Walls and slabs are layered. Columns and beams are *profiled*: a 2D cross-section swept along the element's axis. Their types hold an `IfcMaterialProfileSet`, in which each `IfcMaterialProfile` pairs a material with a profile definition, such as `IfcRectangleProfileDef` (a rectangle with an X and a Y dimension), `IfcIShapeProfileDef` for steel I-sections, and so on.

Profiles with a name, such as `RC 300x300`, are *named profiles*. They're shared: several types can use the same one, and changing it changes them all.

### The cardinal point

A profile is drawn around a point on the element's axis. The **cardinal point** says which point: IFC numbers them 1 to 19. The two you'll use most:

| Cardinal point | Bonsai's label | Use |
| --- | --- | --- |
| 5 | mid-depth centre | Columns, centred on the grid intersection |
| 8 | top centre | Beams, hung from the level you draw them at |

The **Axis** drop-down lists all nineteen:

| Point | Label | Point | Label |
| --- | --- | --- | --- |
| 1 | bottom left | 11 | bottom in line with the geometric centroid |
| 2 | bottom centre | 12 | left in line with the geometric centroid |
| 3 | bottom right | 13 | right in line with the geometric centroid |
| 4 | mid-depth left | 14 | top in line with the geometric centroid |
| 5 | mid-depth centre | 15 | shear centre |
| 6 | mid-depth right | 16 | bottom in line with the shear centre |
| 7 | top left | 17 | left in line with the shear centre |
| 8 | top centre | 18 | right in line with the shear centre |
| 9 | top right | 19 | top in line with the shear centre |
| 10 | geometric centroid | | |

Points 1 to 9 are a 3 × 3 grid over the profile's bounding box. The centroid and shear-centre points differ from the box centre only for unsymmetrical sections, such as angles and channels.

### Who gets the concrete

Where a beam meets a column, or a column meets a slab, the same block of concrete could belong to either element. IFC doesn't stop you modelling it twice, and if you do, quantities count it twice. The usual rule for concrete frames is that slabs are continuous, beams stop at the slab, and columns stop at the beam. The reference building follows it:

| Element | From | To |
| --- | --- | --- |
| Level 1 slab | +3.780 | +4.000 |
| Beam, 500 mm deep, hung from the slab's underside | +3.280 | +3.780 |
| Columns | ±0.000 | +3.280 |

## Make the profiles

If you're starting here, open [`16-roofs.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/16-roofs.ifc).

1. In *Geometry and Materials › Profiles*, click the **load** icon. The list shows the project's named profiles: *500x600*, which came with the C1 column type.
2. Click **500x600**, then the **duplicate** icon above the list. A copy called *500x600_copy* appears.
3. Click the copy, then the **edit** icon (pencil). Set **ProfileName** to `RC 300x300`, **XDim** to `0.3` and **YDim** to `0.3`, and save.
4. Repeat to make `RC 300x500`: **XDim** `0.3` (the width), **YDim** `0.5` (the depth).

![Screenshot 17-01 · The Profiles panel with the three named profiles](images/17-01-profiles-panel.png){ width="612" }

### The Profiles panel in full

| Control | What it does |
| --- | --- |
| *N Named Profiles*, with the load icon | Shows the list. The cross closes it again |
| Class drop-down and **+** | Adds a new profile of the chosen class, such as `IfcRectangleProfileDef`, `IfcCircleProfileDef`, `IfcIShapeProfileDef` or `IfcLShapeProfileDef`. For `IfcArbitraryClosedProfileDef`, a second field picks a Blender object whose outline becomes the profile |
| Duplicate | Copies the highlighted profile |
| Arrow (**Select by Profile**) | Selects every element that uses the profile |
| *I* icon | Only for drawn profiles (arbitrary, with voids, or composite): edits the outline in the Viewport. Tick to save |
| Pencil | Edits the profile's name and dimensions. Tick to save, cross to cancel |
| **X** | Removes the profile |
| The list | Each profile's name, which you can double-click to rename, and its class |
| **Filter Material Profiles** | Hides profiles used only inside material profile sets, leaving the named ones |
| *Profile has N inverse relationship(s)* | How many things use the highlighted profile. Check it before you change or remove one |

A picture of the highlighted profile is shown at the top of the panel.

## Make the types

**Column.** Click the **Column Tool** in the toolbar. In the sidebar's **Tool** tab, launch the Type Manager, duplicate **C1** and rename the copy `CO-300`.

**Beam.** The project has no beam type yet. Append **B1** from the IFC4 Demo Library, as in [Chapter 13](../part-2-project-setup/13-libraries.md#append-types-from-the-demo-library). Then click the **Beam Tool**, duplicate **B1** in the Type Manager, and rename the copy `BE-300x500`.

## The Column and Beam Tools' settings

With nothing selected, the **Column Tool** has:

| Setting | What it does |
| --- | --- |
| **Axis** | The cardinal point the column is placed by |
| **Height** (H) | The column's height |

The **Beam Tool** and **Member Tool** have **Axis** and **Length** (L), and the **Pile Tool** has **Axis** and **Height**. The **Plate Tool** and **Footing Tool** have **RL Mode** instead, which sets the new element's height: **Bottom** puts its lowest point at the storey's level, **Container** puts its origin there, and **Cursor** puts its origin at the 3D cursor's height. Other tools without their own settings, such as Furniture, use **RL Mode** too. Like the Wall Tool, each also shows the container, the type and **Add**.

## Place the columns

The columns go at grid intersections B/02 and B/03.

1. Check that the default container is **Ground Floor**.
2. Press ++7++ on the numeric keypad for the top view.
3. With the **Column Tool** active and **CO-300** selected, set **Axis** to `mid-depth centre` and **Height** to `3.28` m.
4. Hover over the Viewport and press ++shift+a++.
5. Hover over B/02. When the snap marker sits on the intersection, click. A column appears.
6. Hover over B/03 and click again.
7. Press ++esc++ to stop placing columns.

!!! warning "Check where it snapped"
    Snapping picks the nearest thing under the mouse, and with slabs and walls nearby that might be a face rather than the grid line. Select each column and check *Geometry and Materials › Placement*: **X** and **Y** should be exactly 6 and 6, or 12 and 6. If not, type the right values. Zooming in before you click also helps.

!!! note "Height shows as 3.3 m"
    Blender rounds lengths in the sidebar to a few significant figures, so 3.28 m is displayed as *3.3 m*. The value is still 3.28. Hover over the field, or click it, to see the exact number.

### Give the column type its profile and material

1. Select one of the columns.
2. In *Geometry and Materials › Object Materials*, click the **edit** icon (pencil). Set **Name** to `CO-300`.
3. Under **Material Profiles**, click the **edit** icon on the single profile. Set **Material** to *Reinforced concrete* and **Profile** to *RC 300x300*, and name it `RC 300x300`.
4. Click **Save Changes**, then the **tick** at the top of the panel.

![Screenshot 17-02 · Editing CO-300's material profile](images/17-02-column-profile.png){ width="612" }

Both columns become 300 × 300 mm, because they share the type.

## Place the beam

Bonsai draws beams with the same polyline tool as walls. Snapping can catch the walls and slabs of the storeys above, which would put the beam at the wrong height, so hide them first.

1. In *Spatial Decomposition*, highlight **Ground Floor**, then hold ++alt++ and click **Isolate**, the first button in the row of tools above the element list. Only the ground floor is shown ([Chapter 7](../part-1-foundations/07-exploring-a-model/index.md#the-element-list-and-its-tools)).
2. Click the **Beam Tool**, select **BE-300x500**, and set **Axis** to `top centre`.
3. Hover over the Viewport and press ++shift+a++.
4. Click on grid intersection B/01.
5. Type `18`, press ++tab++, type `0`, and press ++enter++.
6. Press ++enter++ again to create the beam.

The beam is drawn at the height of the point you clicked, ±0.000. Lift it:

1. With the beam selected, open *Geometry and Materials › Placement*.
2. Set **Z** to `3.78`.

Then give BE-300x500 its profile, as you did for the column: name `BE-300x500`, material *Reinforced concrete*, profile *RC 300x500*. The beam now runs from +3.280 to +3.780, along grid B from wall to wall, with its top against the underside of the Level 1 slab.

!!! note "A teaching simplification"
    The beam runs the full 18 m, from grid 01 to grid 04, so its ends pass through the 340 mm east and west walls, which aren't cut for it. Beam and walls both claim the same concrete at each end: 2 × 0.34 × 0.30 × 0.50 = 0.102 m³. That keeps the exercise short, and it's why the beam's take-off reports 2.70 m³ (18 × 0.30 × 0.50). In a real project you'd model the seat the beam bears on, or cut the walls for it, and you wouldn't add the gross beam and wall volumes together for costing without taking the overlap off once ([Chapter 34](../part-6-model-to-site/34-quantity-takeoff.md)). Chapter 74, in the Intermediate volume, does it properly on the Rheinhafen Quarter: beams seated in pockets cut into the walls, and a take-off that counts the shared concrete once.

    ![Section on grid line B at the west wall: the beam's end and the wall share 0.34 × 0.50 × 0.30 m of concrete](images/17-00-beam-end-overlap.svg){ width="620" }

Press ++alt+h++ over the Viewport to show the rest of the building.

![Screenshot 17-03 · The shop floor's frame, with the south and west walls hidden](images/17-03-shop-floor-frame.png){ width="650" }

## Column Edit Tools

With a column selected and the **Column Tool** active, the sidebar shows **Column Edit Tools**:

![Screenshot 17-04 · Column Edit Tools](images/17-04-column-edit-tools.png){ width="365" }

| Tool | Shortcut | What it does |
| --- | --- | --- |
| **Axis**, with refresh | | Moves the profile to another cardinal point on the selected elements |
| **Height** (**Length** for beams), with refresh | | Changes the selected elements' height or length |
| **Extend** | ++shift+e++ | Extends the element to the 3D cursor |
| **Butt** | ++shift+t++ | Joins two profiled elements at a corner, one stopping against the other |
| **Mitre** | ++shift+y++ | Joins two profiled elements with a mitred corner, as for a steel frame |
| **Rotate 90** | ++shift+r++ | Turns the profile 90° about the element's axis, for a rectangular column that should face the other way |
| **Extend To Underside** | ++shift+e++ | Only when a slab or wall is selected too: stops the element at its underside |
| **Regen** | ++shift+g++ | Rebuilds the element's geometry |
| **Add Void** | ++shift+o++ | Adds an opening |
| **Exterior**, **Centreline**, **Interior**, **Mirror** | ++shift+x++, ++shift+c++, ++shift+v++, ++shift+m++ | Lines up the selected elements with the active one, or mirrors them |
| **Assign**, **Unassign** | ++ctrl+p++, ++alt+p++ | Adds the selected elements to, or removes them from, the active element as parts |
| **Perform Quantity Take-off** | ++shift+q++ | Calculates quantities |
| **Edit Axis** | ++alt+e++ | Edits the element's axis line in the Viewport, to change its length or direction |
| **Toggle Openings**, **Decomposition** | ++alt+o++, ++alt+d++ | As for walls |

Beams, members and other profiled elements get the same set.

## Steel sections

The steel libraries that come with Bonsai (*IFC4 EU Steel*, *IFC4 US Steel* and *IFC4 AU Steel*) contain standard sections as named profiles. Load one in the Project Library and append the profile types you need. The reference building is concrete, so this edition stops there.

## Common problems

**The column is 500 × 600, not 300 × 300.**
: The type still uses the profile it was copied from. Edit the material profile as described above.

**The beam is at floor level, or at +7.200.**
: The beam takes its height from the point you click. Set **Z** in *Placement*. Isolating the storey before you draw prevents the +7.200 case.

**++shift+a++ starts a polyline when I wanted one column.**
: Check the tool. The Beam Tool draws polylines, the Column Tool places columns one click at a time.

## Checkpoint

[`17-structure.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/17-structure.ifc): everything from Chapter 16 plus named profiles RC 300x300 and RC 300x500, column type CO-300 with columns at B/02 and B/03 (±0.000 to +3.280), and beam type BE-300x500 with one beam along grid B (+3.280 to +3.780).

## Next

[Chapter 18](18-openings-doors-windows.md) puts doors and windows into the walls.

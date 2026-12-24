---
shots:
- id: 19-00
  file: images/19-00-stair-section.svg
  kind: diagram
  status: manual
- id: 19-01
  file: images/19-01-stair-parameters.png
  kind: ui
  size: [1225, 1300]
  status: recipe
  checkpoint: 19-stair
  crop: [3228, 1240, 3840, 1890]
  teardown: C.restore_panels()
  setup: |
    flight = tool.Ifc.get().by_type("IfcStairFlight")[0]
    obj = tool.Ifc.get_object(flight)
    C.select(obj)
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, active_object=obj, object=obj):
        bpy.ops.bim.enable_editing_stair()
    C.restore_panels()
    C.open_panels(["BIM_PT_tab_parametric_geometry"], {"BIM_PT_tab_parametric_geometry", "BIM_PT_stair"})
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.pscroll_end()
- id: 19-02
  file: images/19-02-stair-and-stairwell.png
  kind: ui
  size: [1410, 1120]
  status: recipe
  checkpoint: 19-stair
  crop: [952, 235, 2952, 1824]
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


    hide(lambda e, c, y: not ((e.is_a("IfcSlab") and c == "Level 1") or e.is_a("IfcStairFlight") or e.is_a("IfcRailing") or e.is_a("IfcBeam")))
    C.properties_width(610)
    C.view((14.5, 11, 3.5), azimuth=-165, elevation=38, distance=11, overlays=True)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [22 · Stairs, ramps and railings](../v1-5-part-03/022.md).

# 19. Stairs, ramps and railings

--8<-- "tested-on.md"

The shop needs a way up to the offices. In this chapter you'll add a parametric concrete stair from the ground floor to Level 1, cut a stairwell in the Level 1 slab, and guard its open edge with a railing.

## Concepts

### Stairs in IFC

A stair in IFC can be one element or several:

| Entity | What it is |
| --- | --- |
| `IfcStair` | The whole stair, as an assembly |
| `IfcStairFlight` | One straight run of steps between landings |
| `IfcSlab` with predefined type `LANDING` | A landing |
| `IfcRailing` | A handrail, balustrade or guardrail |
| `IfcRamp` and `IfcRampFlight` | The same for ramps: the whole ramp, and one sloping run between landings |

Bonsai's parametric stair tool makes an `IfcStairFlight`. The reference building's stair is a single straight flight, so that's all it needs. A stair with landings would be several flights and landing slabs, aggregated into an `IfcStair`.

### Risers, treads and goings

Bonsai describes a flight by:

- **Height**: the total rise, floor to floor.
- **Number of Treads**: the steps you stand on. A straight flight has one more riser than it has treads, because the last riser arrives at the upper floor.
- **Tread Run**: the going, which is the horizontal depth of each step, measured nosing to nosing.

From these it works out the **Number of Risers**, the **Tread Rise** and the total **Length**.

## Make the stair type

If you're starting here, open [`18-openings.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/18-openings.ifc).

1. Click the **Stair Flight Tool** in the toolbar.
2. Launch the Type Manager and click **Create New IfcStairFlightType**.
3. Set **Name** to `ST01`, **Description** to `Concrete stair, ground floor to Level 1`, and **Representation** to **Stair**. Click **OK**.

## Place the stair

The stair runs along the inside of the north wall, between grids 03 and 04. It starts at the east end and climbs westwards, so people arrive on Level 1 facing the open floor, not a wall.

1. Check that the default container is **Ground Floor**, and that **ST01** is the active type.
2. Press ++shift+a++ over the Viewport and click on the ground-floor slab, anywhere near grid C/04. Bonsai places a short default flight.
3. With the flight selected, open *Geometry and Materials › Placement* and set **X** `17.44`, **Y** `11.66`, **Z** `0.08`, and **Rotation Z** `180`. **Z** is 80 mm because the stair rises between *finished* floors: from the ground floor finish at +0.080 to the Level 1 finish at +4.080, both of which you'll add in [Chapter 20](20-coverings-and-finishes.md). Measured that way, every riser is the same height. **X** puts the top step exactly at the edge of the stairwell, at x = 11.0, and leaves 0.22 m between the foot of the stair and the east wall.

The flight's origin is at its bottom corner, and it runs along its own X axis. Rotating it 180° turns it to run westwards, with the inside of the north wall along its side.

### Set the parameters

1. Open *Parametric Geometry › Stair* and click the **edit** icon.
2. Leave **Stair Type** as **Concrete**. Set **Width** `1.2` m, **Height** `4` m, **Number of Treads** `22` and **Tread Run** `0.28` m.
3. Check the results at the bottom of the panel: **Number of Risers** 23, **Tread Rise** 0.174 m, **Length** 6.44 m. The **Length** here is calculated. The **Total Length Target** under **Height** rounds it, and may show 6.4 m.
4. Click **Finish Editing**.

![Screenshot 19-01 · ST01's parameters, with the calculated risers and length](images/19-01-stair-parameters.png){ width="612" }

The flight now runs from x = 17.44 m down to x = 11.0 m, the edge of the stairwell, with its top step at +4.080, level with the Level 1 finish. Its 23 risers are equal, 174 mm each, counting from finished floor to finished floor.

![Section along the stair: from the ground floor finish at +0.080 to the Level 1 finish at +4.080, the top step ending at the stairwell edge, 0.22 m left at the foot](images/19-00-stair-section.svg){ width="800" }

!!! warning "The exported tread length is wrong"
    The going you set, 0.28 m, is what the geometry uses. But Bonsai 0.9.0post1 writes the flight's IFC `TreadLength`, and the `TreadLength` in its `Pset_StairFlightCommon`, from **Tread Depth**, the tread's thickness, so they say 0.25 m ([upstream errata, E-31](../appendices/upstream-errata.md)). Other software and schedules that read those values will be wrong. Check it after any change to the stair: select the flight and compare **Tread Run** in the Stair panel with `TreadLength` in *Object Information › Attributes*. Until it's fixed upstream, correct `TreadLength` to `0.28` in both places by hand after the last edit to the stair, because editing the stair again rewrites them.

### The Stair panel in full

When the stair isn't being edited, the panel lists its settings read-only, with a pencil to edit them and an **X** (**Remove Stair**) that removes the parametric settings and keeps the shape. A stair flight with no settings shows a **+** to make it parametric.

Which settings appear depends on **Stair Type**:

| Setting | Concrete | Wood / Steel | Generic | What it sets |
| --- | --- | --- | --- | --- |
| **Stair Type** | ✓ | ✓ | ✓ | **Concrete** is a cast flight: steps on a sloping waist slab. **Wood / Steel** is a flight of separate treads. **Generic** is a plain stepped shape |
| **Width** | ✓ | ✓ | ✓ | The flight's width. Default 1.2 m |
| **Height** | ✓ | ✓ | ✓ | The total rise. Default 1.0 m |
| **Total Length Target**, with a padlock | ✓ | ✓ | ✓ | The flight's length. With the padlock open, it follows **Number of Treads** and **Tread Run**. Closed, it holds the length: changing **Number of Treads** changes **Tread Run** to fit, and changing **Tread Run** changes **Number of Treads** |
| **Number of Treads** | ✓ | ✓ | ✓ | Default 6. There's one more riser than treads |
| **Tread Run** | ✓ | ✓ | ✓ | The going of each step. Default 0.3 m |
| **Nosing Length** | ✓ | ✓ | ✓ | How far each tread overhangs the riser below, not counted in the going. Default 0 |
| **Nosing Depth** | ✓ | | ✓ | The thickness of the nosing |
| **Tread Depth** | ✓ | ✓ | | The tread's thickness. Default 0.25 m |
| **Base Slab Depth** and **Top Slab Depth** | ✓ | | | The thickness of the waist slab at the bottom and the top. Default 0.25 m |
| **Has Top Nib** | ✓ | | | Adds a nib at the top, where the flight meets the floor. On by default |
| **Lock First/Last Treads to Tread Run** and **Custom First / Last Treads Widths** | ✓ | ✓ | ✓ | Unlock to give the first and last treads a different going. 0 means "same as Tread Run" |

Under the settings, Bonsai shows what it worked out: **Number of Risers**, **Tread Rise**, **Length** and **Pitch**, the rise over the going as a percentage and an angle. **Finish Editing** saves, and the cross cancels.

!!! note "Checking against your code (a worked example, not a rule)"
    Stair rules vary by country and by building use. Check the stair against the code that applies to your project. As an example of the kind of check you'd do, many codes use some version of the *step formula*, which says that twice the riser plus the going should fall in a comfortable range of about 590–650 mm:

    2 × 174 mm + 280 mm = 628 mm

    Codes also set limits on the riser, the going, the clear width, the headroom and the number of risers in a single flight. Twenty-three risers in one flight is more than many codes allow for some building uses, which would mean adding a landing. Your code decides.

!!! tip "Moving the stair with Blender's own tools"
    The stair is still an ordinary Blender object. ++g++ moves it and ++r++ ++z++ turns it in plan, and with snapping on ([Chapter 6](../part-1-foundations/06-blender-for-cad-users.md#snapping)) you can put one of its corners exactly on a corner of the slab or a wall. Bonsai records the new position in the IFC, as it does when you type it into *Placement*. What doesn't last is editing its shape directly: if you press ++tab++ and move its vertices, the stair is rebuilt from its parameters the next time you click **Finish Editing**, and the change is lost. Change the parameters instead. The same goes for Bonsai's other parametric elements, such as doors and windows.

## Cut the stairwell

The Level 1 slab still covers the stair. Cut an opening through it with an ordinary Blender mesh.

1. In Object Mode, choose **Add › Mesh › Cube** from the Viewport header. Bonsai replaces ++shift+a++ in its own tools, so use the menu.
2. Press ++f2++ and rename the cube `Stairwell`. The opening takes its name from the mesh.
3. In the sidebar's **Item** tab, set **Location** to `14.33`, `11.06`, `3.89` and **Dimensions** to `6.66`, `1.2`, `0.6`. That's the stairwell from x = 11.0 m to the inside face of the east wall, the full width of the stair, and deeper than the slab.
4. Press ++ctrl+a++ and choose **Scale**, so the dimensions are stored in the mesh and not in the object's scale.
5. Select the Level 1 slab, then ++shift++-click the cube.
6. With the **Slab Tool** active, press ++shift+o++ (**Apply Void**).

The cube becomes an `IfcOpeningElement` that voids the slab. Unlike the door openings in [Chapter 18](18-openings-doors-windows.md), it has no filling.

## Add the railing

The stairwell's south edge is open on Level 1. Guard it.

1. Set the default container to **Level 1**.
2. Click the **Railing Tool**. In the Type Manager, create `RL01` (description `Stairwell balustrade`) with **Representation** set to **Railing**. It starts as a 1.0 m high frameless glass panel railing.
3. Press ++shift+a++ and click on the Level 1 slab next to the stairwell. Then set **Placement** to X `12.0`, Y `10.41`, Z `4.0`.
4. The default railing runs along a path 2 m long. To stretch it, open *Parametric Geometry › Railing* and click the **Edit Railing** path button. The railing goes into Edit Mode, showing the path's three points.
5. Click the right-hand point, press ++g++, ++x++, type `4.66` and press ++enter++. Then click **Finish Editing Railing Path**.

The railing now runs from x = 11.0 m to the east wall, 1.0 m high, just south of the stairwell.

### The Railing panel in full

When the railing isn't being edited, its panel has five buttons beside **Railing parameters**:

| Button | What it does |
| --- | --- |
| Pencil | Edits the settings below. **Finish Editing** saves, the cross cancels |
| Copy icon | Gives the other selected railings the same settings |
| Film icon (**Edit Railing**) | Edits the path the railing follows. **Finish Editing Railing Path** (tick) saves, the cross cancels |
| Arrows (**Flip Railing Path Order**) | Reverses the path's direction, which changes which way the supports face |
| **X** (**Remove Railing**) | Removes the parametric settings and keeps the shape |

The settings depend on **Railing Type**:

| Setting | Frameless panel | Wall-mounted handrail | What it sets |
| --- | --- | --- | --- |
| **Railing Type** | ✓ | ✓ | **FRAMELESS_PANEL**, a glass balustrade, or **WALL_MOUNTED_HANDRAIL**, a round rail on brackets |
| **Height** | ✓ | ✓ | Default 1.0 m |
| **Thickness** | ✓ | | The panel's thickness. Default 50 mm |
| **Spacing** | ✓ | | The gap between panels. Default 50 mm |
| **Railing Diameter** | | ✓ | Default 50 mm |
| **Clear Width** | | ✓ | The gap between the rail and the wall. Default 40 mm |
| **Use Manual Supports** | | ✓ | On: a bracket at every point of the path. Off: brackets every **Support Spacing** |
| **Support Spacing** | | ✓ | Default 1.0 m |
| **Terminal Type** | | ✓ | How the rail ends: **180** (returned back on itself), **TO_WALL**, **TO_FLOOR**, **TO_END_POST**, **TO_END_POST_AND_FLOOR** or **NONE** |

![Screenshot 19-02 · The stair seen through the stairwell, with the railing on Level 1 (north walls hidden)](images/19-02-stair-and-stairwell.png){ width="705" }

!!! tip "Handrails on the flight"
    The railing tool can also run along a stair: draw its path along the flight, and use the **Wall Mounted Handrail** type for the wall side. This edition doesn't cover it yet.

## Ramps

The reference building is level with the street, so it has no ramp. You'll need one wherever a floor changes level and people with wheelchairs, prams or trolleys have to get across. Try this section on a copy of the model, or in a new file, and don't save it into the reference building.

Bonsai has no ramp generator like the stair's. A ramp flight is a layered element like a slab, made with the **Ramp Flight Tool** (in the same toolbar group as the Slab Tool), drawn flat and then tilted. This one is 6 m long, 1.5 m wide and rises 0.5 m: a slope of 1 in 12, or 4.76°. Use the slope your local accessibility rules require.

1. Click the **Ramp Flight Tool**, launch the Type Manager and click **Create New IfcRampFlightType**. Set **Name** to `RP01` and **Representation** to **Horizontal Layers**, and click **OK**. Bonsai gives the type one 100 mm layer; give it real layers as you did for SL-220 in [Chapter 15](15-slabs-and-floors.md#give-the-type-its-layer).
2. Press ++shift+a++ over the Viewport and draw the outline as you drew the walls in [Chapter 14](14-walls/index.md): click the start point, type `6.02` ++tab++ `0` ++enter++, `1.5` ++tab++ `270` ++enter++, `6.02` ++tab++ `270` ++enter++, press ++c++ to close it, then ++enter++. The 6.02 m is the length along the slope, so the ramp covers 6.0 m on plan.
3. With the flight selected, open *Geometry and Materials › Placement* and set **Rotation Y** to `-4.76`. The flight tilts about its start point and rises along its length, ending 0.5 m higher.

Don't use the **Angle** field in the tool's settings (**A** in the tool header) for this. It sets the flight's *X angle*, which slants its edges through the thickness instead of tilting it, so the top stays level. A request to add a real slope option, entered as rise over run, is open upstream ([IfcOpenShell #10040](https://github.com/IfcOpenShell/IfcOpenShell/issues/10040)).

A ramp with landings is built like a stair with landings: several flights and `LANDING` slabs, aggregated into an `IfcRamp` with the **Aggregates** panel ([Chapter 10](../part-2-project-setup/10-spatial-structure/index.md#fixing-a-spatial-tree-youve-received) shows the panel).

## Common problems

**The ramp slopes down instead of up, or sideways.**
: Its rise follows the direction you drew the first edge in. With the outline drawn as above, **Rotation Y** `-4.76` raises the far end; `4.76` lowers it. If the ramp runs along Y instead, use **Rotation X**.

**The stair climbs the wrong way, or sits outside the building.**
: Check **Rotation Z** in *Placement*. The flight runs along its own X axis from its origin.

**The cube was added as a Bonsai element, not a mesh.**
: You used ++shift+a++ with a Bonsai tool active. Use **Add › Mesh** from the header, or switch to the **Select Box** tool first.

**Apply Void cut the wrong thing.**
: The opening is cut in the element that isn't a plain mesh. Make sure only the slab and the cube are selected.

## Checkpoint

[`19-stair.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/19-stair.ifc): everything from Chapter 18 plus stair flight ST01 (23 risers of 174 mm, 280 mm going, 1.2 m wide) from the ground floor finish to the Level 1 finish, placed at (17.44, 11.66, 0.08), with `TreadLength` corrected to 0.28, a stairwell opening in the Level 1 slab, and railing RL01 along its edge.

The stair from Level 1 to Level 2 is left for you to add the same way: its height is 3.2 m.

## Next

[Chapter 20](20-coverings-and-finishes.md) adds floor finishes and the roof build-up.

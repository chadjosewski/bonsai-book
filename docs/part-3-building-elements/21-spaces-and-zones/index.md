---
shots:
- id: 21-00
  file: ../images/21-00-space-and-finish-areas.svg
  kind: diagram
  status: manual
- id: 21-01
  file: ../images/21-01-generate-space.png
  kind: ui
  size: [1224, 810]
  status: recipe
  checkpoint: 21-spaces
  crop: [3228, 30, 3840, 435]
  teardown: C.tool_panel_off()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.properties_width(610)
    C.tool_panel("bim.bim_tool")
    props = bpy.context.scene.BIMModelProperties
    props.ifc_class = "IfcSpaceType"
    props.relating_type_id = str([t for t in tool.Ifc.get().by_type("IfcSpaceType") if t.Name == "SP01"][0].id())
- id: 21-02
  file: ../images/21-02-zones-panel.png
  kind: ui
  size: [1225, 780]
  status: recipe
  checkpoint: 21-spaces
  crop: [3228, 263, 3840, 653]
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    bpy.ops.bim.load_zones()
    props = bpy.context.scene.BIMZoneProperties
    props.active_zone_index = [i for i, z in enumerate(props.zones) if z.name == "Shop tenancy"][0]
    C.tab("SERVICES")
    C.properties_width(610)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [24 · Spaces, zones and room geometry](../../v1-5-part-03/024.md).

# 21. Spaces and zones

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Walls and slabs describe what's built. Spaces describe what it's *for*: the rooms, with their names, numbers, areas and volumes. Room schedules, area plans, energy models and facility management all start from spaces. In this chapter you'll generate a space on each floor, name and number them, measure them, and group them into tenancy zones.

## Concepts

### IfcSpace

An `IfcSpace` is a volume of air bounded by walls, floor and ceiling. It's a spatial element, like a storey, so it sits in the spatial tree: Bonsai aggregates each space under its storey. It has:

- a **Name**, usually the room number (`0.01`),
- a **LongName**, the room name (`Shop`),
- a body shape, from which areas and volumes are calculated,
- optionally a type (`IfcSpaceType`) for spaces that share properties, such as "office" or "WC".

### IfcZone

An `IfcZone` groups spaces for a purpose that cuts across the spatial tree: a fire compartment, a tenancy, a heating zone, a security zone. A space can belong to several zones at once. Zones don't contain anything physically. They're a grouping.

## Make a space type

Carry on in your file from the previous chapter, or open [`20-coverings.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/20-coverings.ifc) if you're starting here. Do it now, before you make anything: opening a file later throws away what you've added. Then use **Save IFC Project As** to save it as `21-spaces.ifc` (or a name of your own).

Bonsai's space tool needs a space type to work with.

1. In the Viewport header, choose **Add › IFC Element**.
2. In the dialog, set the product to `IfcSpatialElementType` and the class to `IfcSpaceType`. Set **Name** `SP01`, **Description** `Usable floor space`, **Predefined Type** `SPACE`, and **Representation** **No Geometry**.
3. Click **OK**.

## Generate the spaces

Bonsai can find a room's outline from the walls around it, the same way it found the floor finish in [Chapter 20](../20-coverings-and-finishes.md). It cuts through the walls at **RL** above the default container and takes the closed area around the 3D cursor.

1. Click the **Multi Object Tool** in the toolbar (the green cube). In the sidebar's **Tool** tab, set **Type Class** to `IfcSpaceType` and the type to **SP01**.
2. Set the default container to **Ground Floor**.
3. Place the 3D cursor inside the ground floor: ++shift+++right-click on the floor in a top view, or type **Location** in the sidebar's **View** tab (for example x 9, y 3).
4. With nothing selected, press ++shift+g++ (**Generate**).

![Screenshot 21-01 · The Multi Object Tool set to IfcSpaceType, with Generate](../images/21-01-generate-space.png){ width="365" }

Bonsai adds a space aggregated under the Ground Floor, following the inside faces of the walls: 17.32 m × 11.32 m. Repeat for Level 1 and Level 2, setting the default container and moving the cursor into that storey each time.

!!! note "Spaces are hidden by default"
    New spaces are added but not shown, so they don't hide everything else in the Viewport. To see and select them, click the **eye** toggle in the **Spatial Decomposition** header. That shows all spatial elements. Click it again to hide them.

The spaces are 3.0 m high, Bonsai's default, standing on the storey level. That's enough for floor areas, which are what this book uses spaces for. Their volumes are placeholders, not measurements: the real distance from finished floor to the slab soffit is about 3.70 m on the ground floor and 2.90 m on the upper floors, before any local deductions. Don't use the volumes in this book's files for anything, such as heating loads or a volume schedule, without setting each space to its real height first.

## The Spatial Tool

This chapter generates spaces with the Multi Object Tool, but the toolbar also has a **Spatial Tool**, just below Annotation, made for this work. Its settings, in the tool header and the sidebar's **Tool** tab:

| Tool | Shortcut | What it does |
| --- | --- | --- |
| **RL** | | The height at which Bonsai cuts through walls to find room outlines. Default 1 m |
| **Generate Space from Cursor** | ++shift+a++ | Makes a space from the walls around the 3D cursor. If a space type is active in the Multi Object Tool, the space gets that type |
| **Generate Spaces From Walls** | ++shift+a++, with walls selected and a wall active | Makes spaces from the rooms the selected walls enclose |
| **Toggle Space Visibility** | ++shift+t++ | Switches spaces between wireframe and textured display |
| **Toggle Hide Spaces** | ++shift+h++ | Hides or shows all spaces |
| **Regen** | ++shift+g++ | With a space selected: reshapes it to the walls around it, after they've moved |
| **Add Boundary**, with a class drop-down | ++shift+b++ | Adds a space boundary, of the class chosen in the drop-down, between the selected space and element, or all of the selected space's boundaries. [21.1](1-space-boundaries.md) covers space boundaries |
| **Boundaries** | ++alt+b++ | Shows or hides the boundaries of the selected spaces |
| **Toggle Boundaries Decorations** | ++alt+v++ | Draws or hides an outline over each loaded boundary |

The sidebar's **Bonsai** tab has the first three as buttons as well ([Chapter 5](../../part-1-foundations/05-interface/index.md#the-sidebar)).

## Name and number the spaces

Click each space, and in *Object Information › Object Attributes* set:

| Storey | Name | LongName |
| --- | --- | --- |
| Ground Floor | `0.01` | `Shop` |
| Level 1 | `1.01` | `Office` |
| Level 2 | `2.01` | `Office` |

The numbering convention here is *storey.room*. It's common, but not universal: follow your client's standard if they have one. The Outliner shows the new names as **IfcSpace/0.01** and so on.

## Measure the spaces

This take-off is for the three spaces only, so select them first.

1. Show the spaces, and select all three, and nothing else.
2. With the **Wall Tool** or **Slab Tool** active, click **Perform Quantity Take-off** (++shift+q++). You can also use the same button in *Object Information › Quantity Sets* (Part 4).

![Level 1: the space's floor area includes the stairwell, the floor finish's net area doesn't; in section, the space is Bonsai's default 3.0 m while finish to soffit is 2.90 m](../images/21-00-space-and-finish-areas.svg){ width="800" }

The space and the floor finish of [Chapter 20](../20-coverings-and-finishes.md) share an outline, but not an area. On Level 1 the space's **NetFloorArea**, 196.0624 m², includes the stairwell, because the space generator follows the walls; the finish's **NetArea**, 188.0704 m², leaves out the 7.992 m² hole. Which one you report depends on your measurement standard: many exclude voids like a stairwell from a room's area. Say which convention you used when you hand areas over.

Each space gets the standard `Qto_SpaceBaseQuantities` set: **NetFloorArea** 196.06 m², **GrossPerimeter** 57.28 m, and volumes based on the 3.0 m height, which are placeholders (see above).

!!! warning "Select something first"
    If nothing is selected, Bonsai calculates quantities for *every* element in the model. That's harmless, as it only adds base quantity sets, but it's probably not what you meant. Hidden objects can't be selected, so show the spaces first.

## Group the spaces into zones

The building has two tenancies: the shop on the ground floor and the offices above.

1. Open *Properties › Services and Systems › Zones* and click **+** twice to add two zones.
2. Click the first zone's **edit** icon (pencil) and set **Name** `Shop tenancy`, **LongName** `Ground floor shop`. Save.
3. Rename the second `Office tenancy`, with the long name `Levels 1 and 2 offices`.
4. Select space 0.01, highlight **Shop tenancy**, and click the **assign** icon (filled diamond).
5. Select spaces 1.01 and 2.01, highlight **Office tenancy**, and click **assign**.

![Screenshot 21-02 · The Zones panel with the two tenancies](../images/21-02-zones-panel.png){ width="612" }

### The Zones panel in full

| Control | What it does |
| --- | --- |
| *N Zones Found*, with the load icon | Shows the list. The cross closes it |
| **+** | Adds a zone |
| Arrow | Selects every space in the highlighted zone |
| Filled diamond | Assigns the selected spaces to the highlighted zone |
| Empty diamond | Removes the selected spaces from it |
| Pencil | Edits the zone's attributes. Tick to save |
| **X** | Removes the zone. The spaces stay |
| The list | Each zone's name. Double-click to rename it |

Under **Zones**, **Zone Property Sets** and **Zone Classifications** give the highlighted zone its own properties and classification, as for any element (Part 4).

**Active Object Zones**, the next panel, lists the zones the selected space belongs to, each with the same select, assign and unassign buttons, or says *Active Object Has No Zones*.

## Common problems

**++shift+g++ does nothing, or makes a space the size of the whole building.**
: The cursor isn't inside an enclosed area at the cut height, or the default container is the wrong storey. Check both. Walls must meet at every corner.

**The space includes the stair, or the columns aren't cut out.**
: Space generation uses walls, columns, members, plates and virtual elements as boundaries, at the RL height. The stair isn't a boundary. In this edition's test, the two columns weren't cut out of the shop either. Edit the space if your measurement rules require it.

**I can't find my spaces.**
: They're hidden. See the note above.

## Checkpoint

[`21-spaces.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/21-spaces.ifc): everything from Chapter 20 plus space type SP01, spaces 0.01 *Shop*, 1.01 *Office* and 2.01 *Office* with base quantities, and zones *Shop tenancy* and *Office tenancy*. Separately from the steps above, the checkpoint has also had one take-off run with nothing selected, which gave every element base quantities (46 quantity sets in all) for Part 4 to use. If you're carrying on with your own file, do that now as a deliberate second pass: click in empty space to clear the selection, then press ++shift+q++ once.

## Next

[21.1 Space boundaries](1-space-boundaries.md) records where each space meets its walls, windows and floor, for energy analysis. Then [Chapter 22](../22-custom-elements/index.md) covers elements that don't have a dedicated tool.

---
shots:
- id: 10-00
  file: ../images/10-00-storey-move.svg
  kind: diagram
  status: manual
- id: 10-01
  file: ../images/10-01-spatial-decomposition.png
  kind: ui
  size: [1225, 1365]
  status: recipe
  checkpoint: 10-spatial-structure
  crop: [3232, 505, 3837, 1180]
  setup: |
    props = bpy.context.scene.BIMSpatialDecompositionProperties
    props.active_container_index = [i for i, c in enumerate(props.containers) if c.name == "Building A"][0]
    props.subelement_class = "IfcBuildingStorey"
    C.tab("PROJECT")
    C.properties_width(610)
- id: 10-02
  file: ../images/10-02-storey-elevation-attribute.png
  kind: ui
  size: [1225, 885]
  status: recipe
  checkpoint: 10-spatial-structure
  crop: [3228, 198, 3840, 640]
  setup: |
    storey = [s for s in tool.Ifc.get().by_type("IfcBuildingStorey") if s.Name == "Level 1"][0]
    obj = tool.Ifc.get_object(storey)
    C.select(obj)
    bpy.ops.bim.enable_editing_attributes(obj=obj.name)
    C.tab("OBJECT")
    C.properties_width(610)
- id: 10-03
  file: ../images/10-03-a-second-building-and-a-yard.png
  kind: ui
  size: [1225, 921]
  status: recipe
  checkpoint: 10-spatial-structure
  crop: [3232, 585, 3837, 1040]
  teardown: bpy.ops.bim.revert_project()   # the extra building and yard are only for the screenshot
  setup: |
    site = tool.Ifc.get().by_type("IfcSite")[0]
    bpy.ops.bim.add_part_to_object(part_class="IfcBuilding", element=site.id(), part_name="Bike Shed")
    bpy.ops.bim.add_part_to_object(part_class="IfcExternalSpatialElement", element=site.id(), part_name="Yard")
    props = bpy.context.scene.BIMSpatialDecompositionProperties
    props.active_container_index = [i for i, c in enumerate(props.containers) if c.name == "Site"][0]
    props.subelement_class = "IfcExternalSpatialElement"
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [10 · Sites, buildings, storeys and containment](../../v1-5-part-02/010.md).

# 10. The spatial structure

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Every element in an IFC model lives somewhere: on a storey, in a building, on a site. In this chapter you'll turn the default *My Site / My Building / My Storey* into the reference building's real structure: one site, one building and four storeys at the right elevations.

## Concepts

### Site, building, storey, space

[Chapter 1](../../part-1-foundations/01-bim-and-ifc.md#the-spatial-structure) introduced the spatial tree. For a building it usually has four levels:

| Class | What it is | How many |
| --- | --- | --- |
| `IfcSite` | The plot of land | Usually one. More if the project covers separate plots. |
| `IfcBuilding` | A building on the site | One per building. A campus has several. |
| `IfcBuildingStorey` | A level of a building | One per level, including roof and basement levels. |
| `IfcSpace` | A room or zone | Many. Covered in Part 3. |

The tree is built by *aggregation*: the project aggregates the site, the site aggregates the building, and the building aggregates its storeys. Elements such as walls and doors don't join the tree that way. They're *contained* in one spatial element, normally a storey.

!!! note "Containment and reference"
    An element is contained in at most one place, and for walls, columns, doors and the like, the convention you'll follow in this book is exactly one storey. A column that runs through three storeys is still contained in one of them, usually the storey where it starts. IFC can additionally *reference* an element from other storeys, so that it shows up in their schedules without being moved. [Chapter 49](../../part-7-a-larger-project/49-cores-lifts-vertical-circulation.md#lifts-belong-to-every-storey-they-serve) uses that for the lifts in the Intermediate tier's project.

    Not every element needs a container of its own, though. Four relationships place things, and they're easy to confuse:

    - **Containment**: a wall in a storey. One at most.
    - **Aggregation**: a storey in a building, or a part in an assembly. The part takes its location from the whole.
    - **Voiding**: an opening in the wall it cuts. The opening has no container: its wall gives it one. A checker that flags every uncontained element will flag openings, and it's wrong to "fix" them.
    - **Reference**: an extra, secondary place, as for the column above.

### What a storey's elevation means

Bonsai shows each container's height in the **Spatial Decomposition** list. Change it there and Bonsai moves the storey's placement up or down. The storey moves; what's already on it doesn't. Bonsai keeps every element where it is in the world and adjusts its placement to suit, so a wall that stood at 0 m still stands at 0 m, now 1 m below a storey you raised by 1 m.

![Raising the Ground Floor by 1 m: the wall stays at world Z = 0.000, and its placement relative to the storey becomes −1.000](../images/10-00-storey-move.svg){ width="780" }

That's why this chapter sets the levels before anything is placed on them. If you must move a populated storey later, note one element's height first (*Object Properties › Transform*), change the elevation, then select everything on the storey and move it by the same amount. Check that element's height again afterwards, and after reopening the file.

IFC also has a separate `Elevation` attribute on `IfcBuildingStorey`, which other software reads in place of the placement. Typing a height into the list doesn't fill in that attribute (checked on Bonsai 0.9.0post1), so this chapter sets both.

## Rename the starting structure

Start from [`09-project-setup.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/09-project-setup.ifc), or from your own Chapter 9 project, not from the bike shed you may have migrated in Chapter 9. Open it, check that the Spatial Decomposition list shows *My Site*, *My Building* and *My Storey*, and use **Save IFC Project As** to save it under a new name, such as `10-spatial-structure.ifc`, before you change anything. That keeps the Chapter 9 file as it was.

Open *Properties › Project Overview › Spatial Decomposition*.

Names and long names in the list are editable in place: double-click one, type, and press ++enter++.

1. Double-click **My Site** and rename it `Site`.
2. Double-click **My Building** and rename it `Building A`.
3. Rename **My Storey** to `Ground Floor`.

Renaming in the list writes straight to the IFC. The Outliner updates to match, so the building becomes **IfcBuilding/Building A**.

To give the building a long name, select it in the Outliner and edit **LongName** in *Object Information › Object Attributes*, as you did for the project in [Chapter 9](../09-schemas-units-templates/index.md#name-the-project). The reference building uses `Karlsruhe mixed-use building`, the same as the project.

## Add three storeys

New containers are added *under* the one that's highlighted in the list.

1. Click **Building A** in the list to highlight it.
2. In the drop-down above the list, choose `IfcBuildingStorey`. It lists the classes allowed under the highlighted container. Under a building it starts on `IfcBuilding`, so check it every time.
3. Click **+** beside the drop-down. A new storey appears under Building A.
4. Click **+** twice more, so the building has four storeys.

Rename the three new storeys `Level 1`, `Level 2` and `Roof`.

## Set the elevations

Double-click each storey's elevation in the right-hand column and type the height:

| Storey | Elevation |
| --- | --- |
| Ground Floor | 0 |
| Level 1 | 4 |
| Level 2 | 7.2 |
| Roof | 10.4 |

You can type units, such as `4m` or `4000mm`. Bonsai converts them to the project's length unit.

![Screenshot 10-01 · Spatial Decomposition with the reference building's four storeys](../images/10-01-spatial-decomposition.png){ width="612" }

### Fill in the Elevation attribute

Repeat this for each storey:

1. Click the storey in the Outliner, for example **IfcBuildingStorey/Level 1**.
2. In *Object Information › Object Attributes*, click the **edit** icon (pencil).
3. Click the circle beside **Elevation** so the field takes a value, then type the same height as in the list.
4. Click **Save Attributes**.

![Screenshot 10-02 · Setting the Elevation attribute of Level 1](../images/10-02-storey-elevation-attribute.png){ width="612" }

!!! tip "Storey heights"
    The floor-to-floor heights follow from the elevations: 4.0 m for the shop floor, 3.2 m for each office floor. Write your storeys down as elevations, not heights. Elevations are what IFC stores and what other software reads.

## The default container

The line above the class drop-down reads **Default: Ground Floor**. New elements go into the default container, so when you draw a wall it lands on that storey.

To change it, highlight a storey in the list and click **Set Default**. Get into the habit of checking this line before you model: elements on the wrong storey are one of the most common errors in IFC models.

Two buttons sit at the right of the **Set Default** row, and both act on the highlighted container: the object icon (**Select Container**) selects the storey itself in the Viewport, and the **X** (**Delete Container**) deletes it. [Chapter 7](../../part-1-foundations/07-exploring-a-model/index.md#the-spatial-structure) describes every other control in this panel. If you turn on **Container hide/show/isolate** in Bonsai's preferences ([Chapter 2](../../part-1-foundations/02-installation.md#extras)), three more buttons appear on this row to isolate, show or hide the whole storey.

## Several buildings on one site

The reference building stands alone, but many projects don't: a school with a separate sports hall, a housing scheme of several blocks, or a building with a car park beside it. Each building gets its own `IfcBuilding` under the site, with its own storeys. Don't model a second building as extra storeys of the first: schedules, quantities and other software group by building, and a storey called *Block B Level 1* in Building A ends up in Building A's totals.

To add a building, highlight **Site** in the Spatial Decomposition list, choose `IfcBuilding` in the drop-down and click **+**. Add its storeys under it as you did for Building A. A storey's elevation is measured from its building, so two buildings on a sloping site can each have a *Ground Floor* at 0.

Outdoor areas that belong to the project, such as a yard, a car park or a garden, are spatial elements too. Under a site, the drop-down also offers `IfcExternalSpatialElement` for them. Paving, fences and planting can then be contained in the yard instead of in a storey, or directly in the site if you don't need the subdivision.

![Screenshot 10-03 · A second building and a yard added under the site, for illustration](../images/10-03-a-second-building-and-a-yard.png){ width="612" }

The screenshot shows a *Bike Shed* building and a *Yard* added to a copy of the reference model. Don't add them to yours. Chapter 44, in the Intermediate volume, sets up the Rheinhafen Quarter with two buildings and a bridge between them, and works through what that changes. Until you get there, try it only on a copy you throw away.

## Fixing a spatial tree you've received

Models from other people often arrive with elements on the wrong storey, or a storey under the wrong building. Both are fixed in *Object Information*, and neither moves anything: an element keeps its position and only its container changes.

**An element on the wrong storey.** Select it and open the **Spatial Container** panel, which shows its storey.

1. Click the **edit** icon (pencil).
2. Pick the right storey in the field that appears.
3. Click the **tick**.

To move several elements at once, select them all, with the one you edit last as the active object: the tick assigns every selected element. The **select similar** icon in the same panel selects everything in the element's current container, which is the quick way to move a whole misplaced floor.

**A storey under the wrong building.** Select the storey in the Outliner and open the **Aggregates** panel, which shows the building it belongs to.

1. Click the **edit** icon (pencil).
2. Set **Whole** to the right building.
3. Click **Assign Object To Aggregation**.

The **Aggregates** panel, from the top:

| Control | What it does |
| --- | --- |
| **Aggregate Decorator** (eye) | Draws lines in the Viewport from each part to its whole. The same switch as *Aggregate* in Bonsai Decorators ([Chapter 5](../../part-1-foundations/05-interface/index.md#the-viewport-header)) |
| The whole's name, with an up arrow | What this element is part of, such as *IfcBuilding/Building A*. It reads *No Whole Relationship Found* if it isn't part of anything |
| Object icon | Selects the whole |
| Arrow | Selects the whole and all its parts |
| Pencil | Changes the whole. Two fields appear: **Whole** sets what this element belongs to, and **Or Part** instead adds another element as a part of this one. The tick (**Assign Object To Aggregation**) saves, the cross cancels |
| **+** (**Add Aggregate**) | Makes a new whole, such as an `IfcElementAssembly`, around the selected elements. It asks for a class and a name |
| **X** (**Unassign Object From Aggregation**) | Takes the element out of its whole |
| *N Parts*, with a down arrow | How many parts this element has. The arrow beside it selects them all |

The panel works the same way for spatial elements and for assemblies such as a stair with its flights and railings (Part 3).

!!! tip "Fix it once, at the source"
    If a consultant's model keeps arriving with the same mistakes, fixing it in every issue is wasted work. Tell them, and use an IDS ([Chapter 28](../../part-4-data/28-ids-validation.md)) to check each new issue for it.

## Common problems

**The new storey appeared under the wrong container.**
: The **+** button adds under the *highlighted* row, not the selected object. Delete the stray storey with the **×** button on the **Set Default** row, highlight Building A and add it again.

**The drop-down doesn't offer `IfcBuildingStorey`.**
: The highlighted row isn't a building. Storeys can only go under buildings (or under other storeys).

**After moving elements to another storey, they're still drawn at the old height.**
: Changing the container doesn't move anything. If the elements should also go up or down, move them with ++g++ ++z++ and the height difference.

**Another tool shows a storey at 0 m, but Bonsai shows the right height.**
: That tool reads the `Elevation` attribute. Fill it in as described above.

**The Elevation attribute reads 7.199999809 in other tools.**
: The attribute field stores single precision, so 7.2 becomes 7.199999809 in the file. The difference is a fraction of a micrometre. You can ignore it.

## Checkpoint

[`10-spatial-structure.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/10-spatial-structure.ifc): site *Site*, building *Building A*, storeys *Ground Floor*, *Level 1*, *Level 2* and *Roof* at 0, 4.0, 7.2 and 10.4 m, with placements and `Elevation` attributes agreeing.

## Next

[Chapter 11](../11-grids-and-levels.md) adds the structural grid. [10.1 Assemblies and nesting](1-assemblies-and-nesting.md) shows how the same whole-and-part relationship groups elements, once there are some.

---
shots:
- id: 22-01
  file: ../images/22-01-shop-counter.png
  kind: ui
  size: [1570, 860]
  status: recipe
  checkpoint: 22-custom-elements
  crop: [952, 481, 2953, 1577]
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
    C.select(tool.Ifc.get_object(tool.Ifc.get().by_type("IfcFurniture")[0]))
    C.properties_width(610)
    C.view((8, 6.5, 1.5), azimuth=-30, elevation=38, distance=15, overlays=True)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [26 · Custom and freeform elements](../../v1-5-part-03/026.md).

# 22. Custom and freeform elements

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Bonsai has tools for walls, slabs, doors and the other elements of Part 3, but buildings contain plenty of things no tool knows about: a shop counter, a reception desk, a sculpture, a piece of plant. For those, you model the shape with ordinary Blender tools and tell IFC what it is. In this chapter you'll add the shop counter, and look at when to use a proxy and when not to.

## Concepts

### Class first, shape second

As [Chapter 8](../../part-1-foundations/08-first-project.md#make-an-ifc-element) showed, any Blender object becomes part of the IFC model once you assign it a class. The class is what matters downstream: other software sorts, filters, schedules and checks elements by class, not by shape. A counter modelled as a cube but classed as `IfcFurniture` is more useful than a beautifully detailed counter classed as nothing in particular.

### Predefined types and user-defined types

Each class has a list of predefined types. `IfcFurniture` offers `CHAIR`, `DESK`, `TABLE`, `SHELF` and others. When none fits, choose `USERDEFINED` and type your own in **ObjectType** (Bonsai labels it as the user-defined type). The counter is `USERDEFINED` with the object type `COUNTER`.

### Representation: what shape gets written

When you assign a class to a mesh, Bonsai writes the mesh as an IFC body representation:

| Representation | When Bonsai uses it | Good for |
| --- | --- | --- |
| **Tessellation** (`IfcPolygonalFaceSet`) | A mesh you modelled freely | Furniture, equipment, sculptural shapes |
| **Extrusion** (`IfcExtrudedAreaSolid`) | Elements made by Bonsai's tools, or a profile you extrude | Walls, slabs, columns, anything prismatic |

Tessellated shapes are exact copies of your mesh, faces and all. That's fine for furniture, but a 50,000-face mesh makes a heavy IFC file. Keep custom elements simple.

## Add the shop counter

If you're starting here, open [`21-spaces.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/21-spaces.ifc).

1. Check that the default container is **Ground Floor**.
2. Switch to the **Select Box** tool (top of the toolbar), so ++shift+a++ isn't taken over by a Bonsai tool. Then choose **Add › Mesh › Cube**.
3. Press ++f2++ and rename it `Shop counter`. The name carries over to the IFC element.
4. In the sidebar's **Item** tab, set **Location** to `4`, `8.5`, `0.58` and **Dimensions** to `2.4`, `0.6`, `1.0`. The counter sits on the floor finish (+0.080) and is 1.0 m high.
5. Press ++ctrl+a++ and choose **Scale**.
6. In *Object Information › Object*, set **Products** to `IfcElement`, **Class** to `IfcFurniture`, **Predefined Type** to `USERDEFINED`, and type `COUNTER` in the user-defined field.
7. Click **Assign IFC Class**.

The Outliner shows **IfcFurniture/Shop counter**, contained in the Ground Floor, with a tessellated body.

![Screenshot 22-01 · The shop counter on the ground floor, with the south wall hidden](../images/22-01-shop-counter.png){ width="785" }

!!! warning "Apply the scale before you assign the class"
    Bonsai writes the mesh as it is in the object's own coordinates. Scale left on the object isn't part of the IFC shape, so other software would see Blender's default 2 m cube, not a 2.4 × 0.6 × 1.0 m counter. Apply it first with ++ctrl+a++ › **Scale**.

    If you forgot, don't use the refresh icon on the **Body** row: that reloads the shape from the IFC and throws your correction away. Instead, save a copy of the file first, then select only the counter, apply the scale with ++ctrl+a++ › **Scale**, and click **Manually Save Representation** in *Geometry and Materials › Representation Utilities* ([below](#representation-utilities)). Save, close and reopen the file, and check that the counter's **Dimensions** read 2.4, 0.6 and 1.0 with its **Scale** at 1. This applies to freeform shapes like this counter; parametric elements, such as walls, are changed through their parameters, never by scaling.

## Furniture from a library

For standard items, don't model at all. Bonsai's *IFC4 Furniture Library* has beds, wardrobes, kitchen appliances, sanitaryware and more, as types with geometry. Load it in the Project Library ([Chapter 13](../../part-2-project-setup/13-libraries.md)), append what you need, and place it with the **Furniture Tool**, or the **Sanitary Terminal Tool** for WCs and basins.

## The Multi Object Tool

The **Multi Object Tool** (the green cube in the toolbar) places occurrences of *any* type, including classes with no tool of their own. Its settings:

| Setting | What it does |
| --- | --- |
| **Type Class** | Which class of type to work with, such as `IfcFurnitureType` or `IfcSpaceType`. The type list below follows it |
| Type picture, name and Type Manager | The active type, as for the other tools |
| **Add** (++shift+a++) | Places an occurrence of the active type |
| **RL Mode** | How the new element's height is set: **Bottom** puts its lowest point at the storey's level, **Container** puts its origin there, and **Cursor** puts its origin at the 3D cursor's height ([Chapter 17](../17-columns-and-beams.md#the-column-and-beam-tools-settings)) |

With an element selected, it shows the same Edit Tools as the other tools, for whatever kind of element is selected.

## Looking at and changing an element's shape

Three panels in *Geometry and Materials › Representations* show how an element's shape is stored. You'll rarely need them for ordinary elements, but they're how you check and fix custom ones.

### Representations

One row per shape the element has, with its **context** (such as *Model*), **identifier** (such as *Body*), **target view** (such as *MODEL_VIEW*) and **type** (such as *Tessellation* or *SweptSolid*). On each row:

| Button | What it does |
| --- | --- |
| Mesh or refresh icon (**Switch Representation**) | Shows this shape in the Viewport. The refresh icon marks the one shown now, and clicking it reloads it |
| **X** | Removes the shape |

A drop-down and **+** at the top add a new shape in another context, such as a 2D plan symbol, copied from what's shown now. Below the list, **Representation Presentation Layers** lists the layers the shown shape is on, with a pencil or **+** to assign one and an **X** to remove it.

### Representation Items

A shape can be made of several pieces, called items: an extrusion here, a tessellation there. This panel says how many there are. The load icon lists them, each with an arrow to select it in IFC Item Mode ([Chapter 5](../../part-1-foundations/05-interface/index.md#the-viewport-header)) and an **X** to remove it. For the item you select, it shows:

- its **surface style** (colour or texture), with a magnifier to find it in *Styles*, a pencil to change it and an **X** to remove it,
- its **presentation layer**, with the same buttons,
- whether it has texture coordinates or vertex colours,
- its **shape aspect**, a named part of the shape such as "frame" or "glazing", with buttons to assign or remove one.

### Representation Utilities

Marked *Advanced Users Only*. These rewrite the shape directly:

| Button | What it does |
| --- | --- |
| **Manually Save Representation** | Writes the Blender mesh to the IFC as the element's shape. A star means the two differ. ++alt++-click also bakes openings into the mesh |
| **Copy Mesh From Active To Selected** | Gives the selected elements the active element's shape |
| **Convert To Tessellation** | Stores the shape as faces. Layer and profile sets are removed, because a tessellation has no thickness or profile for them to drive |
| **Convert To Rectangle Extrusion**, **Circle Extrusion**, **Arbitrary Extrusion**, **Arbitrary Extrusion With Voids** | Rebuilds the shape as an extruded profile of that kind, worked out from the mesh |
| **Get Representation IFC Parameters** | Lists the numbers the shape is built from, such as an extrusion's depth, so you can change one and click refresh beside it |

## Make a canopy from separate parts

The [glazed-door study](../../downloads/custom-parts/glazed-doors.ifc) includes a small canopy above the practice wall. Save your working IFC before opening the study. This is a separate exercise. The Quarter brief does not call for a canopy.

1. Select *Entrance canopy*. Find the `IfcCovering` and its `IfcCoveringType`, `CN-3000`. This IFC4 example uses `USERDEFINED` with `AWNING` as its element type.
2. Find the back edge at 3.20 m above the ground floor. Mark out 3.00 m along the façade and 1.20 m out from it. Sketch a front and back member with four cross members forming three bays. Place a glass pane between each pair.
3. In **Representation Items**, distinguish six steel members from three panes. Look for *Frame* and *Glass* in the shape aspects and the material constituents. Inspect the per-item styles too. The plan cuts its body. It has no door swing.
4. In the [generator](../../downloads/custom-parts/custom_parts.py), follow `canopy` from the two lists of solids to the mapped body, then the type, storey and placement. Compare it with the [glazed door](../18-openings-doors-windows.md#make-a-glazed-balcony-door). Which parts of the method could you reuse for a louvred screen?

Return to your KMU file. Keep one custom type per repeatable design and retain its inputs and generator alongside the IFC.

## When to use IfcBuildingElementProxy

`IfcBuildingElementProxy` is IFC's catch-all for "a building element that doesn't fit any other class". Some programs export everything they don't understand as proxies, and models full of proxies are hard to check, schedule or cost.

Use a proxy only when:

- the element really has no matching class (check the [IFC class search](https://bonsaibim.org/search-ifc-class.html) first), and
- you give it a meaningful **Name** and **ObjectType**, so people can still tell what it is.

Don't use a proxy for something that has a class you just haven't found yet. Counters are furniture, kerbs are `IfcKerb` (IFC4X3) or `IfcCivilElement`, and a lift is an `IfcTransportElement`.

## Common problems

**The element is in the wrong storey.**
: Like every element, it goes in the default container. Move it with *Object Information › Spatial Container*, or set the default first.

**The Object panel shows a class instead of Assign IFC Class.**
: The object is already an IFC element. To change its class, use the edit icon on the **Object** panel.

**The IFC file got very large.**
: A detailed mesh became a large tessellation. Simplify the mesh (for example with Blender's **Decimate** modifier, applied) before assigning the class.

## Checkpoint

[`22-custom-elements.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/22-custom-elements.ifc): everything from Chapter 21 plus the shop counter, an `IfcFurniture` (`USERDEFINED`, `COUNTER`) on the ground floor.

That completes the building's elements for this edition: walls, slabs, columns and beams, doors and windows, a stair and railing, finishes, spaces and zones, and a piece of furniture. Part 4 puts data on them.

## Next

Two sub-chapters go further with shapes: [22.1 Arrays](1-arrays.md) and [22.2 Booleans and representation items](2-booleans-and-representation-items.md). Then [Part 4 · Data](../../part-4-data/index.md) starts with [Chapter 23](../../part-4-data/23-types-and-occurrences.md): types and occurrences.

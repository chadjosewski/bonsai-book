---
shots:
- id: 16-01
  file: images/16-01-slabs-cutaway.png
  kind: ui
  size: [1240, 830]
  status: recipe
  checkpoint: 16-roofs
  crop: [952, 360, 2952, 1699]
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


    hide(lambda e, c, y: e.is_a("IfcWall") and y < 1.0)
    C.properties_width(610)
    C.view((9, 6, 4.5), azimuth=-8, elevation=13, distance=24, overlays=True)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [19 · Roofs and their supporting walls](../v1-5-part-03/019.md).

# 16. Roofs

--8<-- "tested-on.md"

The reference building has a flat roof: a concrete slab like the floors below it, with its own predefined type. In this chapter you'll add the roof slab in the Roof storey, hang it below the roof level, mark it as a roof, and stop the Level 2 walls under it. [Chapter 20](20-coverings-and-finishes.md) adds the roof build-up on top.

## Concepts

### A flat roof is a slab

IFC has two ways to model a roof:

- **An `IfcSlab` with PredefinedType `ROOF`**, for a roof that is one flat or sloping plate. This is what most flat roofs are, and what the reference building uses.
- **An `IfcRoof`** that aggregates the slabs, beams and other parts of a more complex roof. Use it when the roof is an assembly you want to schedule, select or hand over as one thing.

Either way, the PredefinedType is what tells other software it's a roof: energy tools apply the roof's thermal requirements, quantity take-off counts its area as roof area, and drawings and schedules can filter it.

## Add the roof slab

If you're starting here, open [`15-slabs.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/15-slabs.ifc).

The roof slab goes in the Roof storey and follows the Level 2 walls, as the Level 2 floor followed its own walls in [Chapter 15](15-slabs-and-floors.md#add-the-upper-slabs).

1. In *Spatial Decomposition*, highlight **Roof** and click **Set Default**.
2. Select the four Level 2 walls.
3. With the **Slab Tool** active and **SL-220** as the type, press ++shift+a++ with the mouse over the Viewport.
4. Click the new slab on its own, and in *Geometry and Materials › Object Materials* set its **DirectionSense** to `NEGATIVE`, then click the **tick**.

The slab's top is now at +10.400, the roof level, and it hangs 220 mm below it.

!!! warning "Select only the slab"
    As in [Chapter 15](15-slabs-and-floors.md#hang-the-slab-below-the-level), edits in **Object Materials** apply to every selected element. Click the slab on its own before you change DirectionSense, or the Level 2 walls flip too.

## Mark it as a roof

1. With the roof slab selected, open *Object Information › Object Attributes* and click the **edit** icon (pencil).
2. Set **PredefinedType** to `ROOF`, and click **Save Attributes**.

## Stop the Level 2 walls under the roof

1. Select the four Level 2 walls.
2. ++shift++-click the roof slab last, so it's the active object.
3. Press ++shift+e++, or click **Extend To Underside** in the sidebar.

The walls now stop at +10.180, the underside of the roof slab. Set the default container back to **Ground Floor**.

![Screenshot 16-01 · The three floor slabs and the roof slab, with the south walls hidden](images/16-01-slabs-cutaway.png){ width="620" }

## Pitched roofs: the Roof Tool (overview)

The reference building's roof is flat, so it doesn't use the **Roof Tool**, the second tool in the Slab Tool's group. This section describes the tool from Bonsai 0.9.0post1's own code, so you know what it does when a project needs a pitched roof. It's an overview, not an exercise: this edition doesn't build a pitched roof step by step, and the reference building keeps its flat roof. If you try the tool, do it on a copy and go back to your own file afterwards.

The Roof Tool makes an `IfcRoof` whose shape Bonsai generates from a footprint, the outline of the roof seen from above. Its tooltip lists the shapes it can produce: flat, shed, gable, hip, hipped gable, gambrel, mansard, barrel, rainbox, butterfly, pavilion, dome and freeform.

### The Roof panel

Select a roof made with the tool, and *Geometry and Materials › Parametric Geometry › Roof* shows its settings. If an `IfcRoof` has no settings yet, the panel says **No Roof Found** with a **+** (**Add Roof**) to make it parametric.

| Control | What it does |
| --- | --- |
| Pencil | Edits the settings below. **Finish Editing** saves, the cross cancels |
| Copy icon (**Copy Roof Parameters from Active to Selected**) | Gives the other selected roofs the same settings |
| Film icon (**Edit Roof**) | Edits the footprint. A tick and a cross save or cancel |
| **X** (**Remove Roof**) | Removes the parametric settings. The roof keeps its current shape |

The settings:

| Setting | Default | What it sets |
| --- | --- | --- |
| **Roof Type** | HIP/GABLE ROOF | The only type in this release. Hips and gables come from the footprint's edges, below |
| **Roof Generation Method** | ANGLE | Whether the pitch is set by **Slope Angle** (or **Slope %**, the same thing as a percentage) or by **Height** |
| **Slope Angle** and **Slope %** | 10° | The pitch of the roof planes |
| **Height** | 1 m | The height of the ridge, when the method is HEIGHT |
| **Roof Thickness** | 0.1 m | The thickness of the roof planes |
| **Rafter Edge Angle** | 90° | The angle at which the eaves are cut. 90° gives a vertical cut |

### Gables

By default every edge of the footprint slopes, which gives a hipped roof. To make an edge a gable, edit the footprint with **Edit Roof**, select the edge, and with the **CAD** tool active press ++shift+r++. Its setting, **Gable Roof Edge Angle**, sets that edge's slope: 90° makes it a vertical gable end. Save with the tick.

When parametric handles are on ([Chapter 2](../part-1-foundations/02-installation.md#interface)), you can also change a roof's dimensions by dragging them in the Viewport.

## Common problems

**The roof slab is in Level 2.**
: The slab goes into the default container, not the storey of the walls you traced. Set **Roof** as the default container first, or move the slab: select it and use *Spatial Container* in *Object Information*.

**The roof slab sits on top of the walls instead of capping them.**
: Its DirectionSense is still `POSITIVE`, so it builds up from +10.400. Set it to `NEGATIVE` with only the slab selected.

## Checkpoint

[`16-roofs.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/16-roofs.ifc): everything from Chapter 15 plus the roof slab (SL-220, `ROOF`) with its top at +10.400, and the Level 2 walls trimmed to its underside.

## Next

[Chapter 17](17-columns-and-beams.md) adds the structural frame inside the shop floor.

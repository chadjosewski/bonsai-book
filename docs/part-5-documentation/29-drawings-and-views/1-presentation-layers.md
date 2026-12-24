---
shots:
- id: 29-1-01
  file: ../images/29-1-01-layers-panel.png
  kind: ui
  status: recipe
  checkpoint: 29-drawings
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.layer as L, ifcopenshell.util.representation as R
    f = tool.Ifc.get()
    LAYERS = [("A-WALL", "IfcWall", "Walls"), ("A-GLAZ", "IfcWindow", "Windows and glazing"),
              ("A-DOOR", "IfcDoor", "Doors"), ("A-FLOR", "IfcSlab", "Floors and roofs")]
    layers = {}
    for name, cls, desc in LAYERS:
        layer = L.add_layer(f, name=name)
        layer.Description = desc
        layers[name] = layer
        items = []
        for e in f.by_type(cls):
            if (body := R.get_representation(e, "Model", "Body", "MODEL_VIEW")):
                items.append(body)
        if items:
            L.assign_layer(f, items=items, layer=layer)
    wall = tool.Ifc.get_object(f.by_type("IfcWall")[0])
    C.select(wall)
    bpy.ops.bim.load_layers()
    C.tab("GEOMETRY")
    C.open_panels(["BIM_PT_tab_geometric_relationships"], ["BIM_PT_tab_geometric_relationships", "BIM_PT_layers"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_layers"])
    C.pscroll(-3000)
  teardown: |
    try:
        bpy.ops.bim.disable_layer_editing_ui()
    except Exception:
        pass
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 29-1-02
  file: ../images/29-1-02-wall-representation-layer.png
  kind: ui
  status: recipe
  checkpoint: 29-drawings
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.layer as L, ifcopenshell.util.representation as R
    f = tool.Ifc.get()
    LAYERS = [("A-WALL", "IfcWall", "Walls"), ("A-GLAZ", "IfcWindow", "Windows and glazing"),
              ("A-DOOR", "IfcDoor", "Doors"), ("A-FLOR", "IfcSlab", "Floors and roofs")]
    layers = {}
    for name, cls, desc in LAYERS:
        layer = L.add_layer(f, name=name)
        layer.Description = desc
        layers[name] = layer
        items = []
        for e in f.by_type(cls):
            if (body := R.get_representation(e, "Model", "Body", "MODEL_VIEW")):
                items.append(body)
        if items:
            L.assign_layer(f, items=items, layer=layer)
    wall = tool.Ifc.get_object(f.by_type("IfcWall")[0])
    C.select(wall)
    bpy.ops.bim.load_layers()
    C.tab("GEOMETRY")
    C.open_panels(["BIM_PT_tab_representations"], ["BIM_PT_tab_representations", "BIM_PT_representations"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_representations"])
    C.pscroll(-3000)
  teardown: |
    try:
        bpy.ops.bim.disable_layer_editing_ui()
    except Exception:
        pass
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 29-1-03
  file: ../images/29-1-03-layer-editing.png
  kind: ui
  status: recipe
  checkpoint: 29-drawings
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.layer as L, ifcopenshell.util.representation as R
    f = tool.Ifc.get()
    LAYERS = [("A-WALL", "IfcWall", "Walls"), ("A-GLAZ", "IfcWindow", "Windows and glazing"),
              ("A-DOOR", "IfcDoor", "Doors"), ("A-FLOR", "IfcSlab", "Floors and roofs")]
    layers = {}
    for name, cls, desc in LAYERS:
        layer = L.add_layer(f, name=name)
        layer.Description = desc
        layers[name] = layer
        items = []
        for e in f.by_type(cls):
            if (body := R.get_representation(e, "Model", "Body", "MODEL_VIEW")):
                items.append(body)
        if items:
            L.assign_layer(f, items=items, layer=layer)
    wall = tool.Ifc.get_object(f.by_type("IfcWall")[0])
    C.select(wall)
    bpy.ops.bim.load_layers()
    bpy.ops.bim.enable_editing_layer(layer=layers['A-GLAZ'].id())
    tool.Layer.get_layer_props().active_layer_index = 1
    C.tab("GEOMETRY")
    C.open_panels(["BIM_PT_tab_geometric_relationships"], ["BIM_PT_tab_geometric_relationships", "BIM_PT_layers"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_layers"])
    C.pscroll(-3000)
  teardown: |
    try:
        bpy.ops.bim.disable_layer_editing_ui()
    except Exception:
        pass
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 29-1-04
  file: ../images/29-1-04-layer-products.png
  kind: ui
  status: recipe
  checkpoint: 29-drawings
  crop:
  - 683
  - 77
  - 3171
  - 2015
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.layer as L, ifcopenshell.util.representation as R
    f = tool.Ifc.get()
    LAYERS = [("A-WALL", "IfcWall", "Walls"), ("A-GLAZ", "IfcWindow", "Windows and glazing"),
              ("A-DOOR", "IfcDoor", "Doors"), ("A-FLOR", "IfcSlab", "Floors and roofs")]
    layers = {}
    for name, cls, desc in LAYERS:
        layer = L.add_layer(f, name=name)
        layer.Description = desc
        layers[name] = layer
        items = []
        for e in f.by_type(cls):
            if (body := R.get_representation(e, "Model", "Body", "MODEL_VIEW")):
                items.append(body)
        if items:
            L.assign_layer(f, items=items, layer=layer)
    wall = tool.Ifc.get_object(f.by_type("IfcWall")[0])
    C.select(wall)
    bpy.ops.bim.load_layers()
    bpy.ops.bim.select_layer_products(layer=layers["A-GLAZ"].id())
    for e in f.by_type("IfcSpace") + f.by_type("IfcAnnotation"):
        if (o := tool.Ifc.get_object(e)):
            o.hide_set(True)
    C.view((9, 6, 5), azimuth=-30, elevation=25, distance=42, overlays=True)
  teardown: |
    try:
        bpy.ops.bim.disable_layer_editing_ui()
    except Exception:
        pass
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [35 · Drawing cameras, views and presentation layers](../../v1-5-part-05/035.md).


# 29.1 Presentation layers

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Anyone who has drawn in CAD knows layers: *A-WALL*, *A-GLAZ*, *S-COLS*, each switched on, off or frozen as the drawing needs. IFC has them too, as **presentation layers** (`IfcPresentationLayerAssignment`). This sub-chapter explains what they are for in an IFC model, sets up four of them, and says plainly what Bonsai does and doesn't do with them.

Open [`29-drawings.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/29-drawings.ifc). Save under another name if you want to keep the layers.

## What a presentation layer is

A presentation layer is a named list of **shapes**, not of elements: it holds representations (a wall's *Body*, say) or single representation items. So a wall's 3D body can be on *A-WALL* while its plan axis is on no layer at all, or on another one.

Layers matter when the model goes to software that works in layers:

- CAD programs that open IFC, or that receive drawings converted from it, sort the shapes into their own layers by these names.
- Some clients and public authorities prescribe a layer standard, such as ISO 13567, the AIA CAD Layer Guidelines or a national one, and check that models follow it.
- Other BIM tools (Archicad, Revit, Vectorworks) can map IFC layers to their own layers or worksets on import.

They don't replace the things that carry meaning in IFC: the class says it's a wall, the type says which wall, the properties say what it's made of. A layer is a label for display.

!!! note "What Bonsai does with layers"
    Bonsai stores and edits layers, and selects by them. It doesn't use them to show, hide or style anything, either in the Viewport or in drawings: Bonsai's drawings are styled by class and by query ([Chapter 31](../31-drawing-styles.md)). The **On**, **Frozen** and **Blocked** switches of a styled layer are saved in the file for other software, and have no effect in Bonsai (checked on Bonsai 0.9.0post1).

## Make the layers

1. Open *Geometry and Materials › Geometric Relationships › Presentation Layers* and click the pencil (**Load Layers**).
2. Leave the class drop-down at **IfcPresentationLayerAssignment** and click **+**. A new layer appears, ready to edit.
3. Set **Name** to *A-WALL* and **Description** to *Walls*, and click the tick. The third attribute, **Identifier**, is for a code if your layer standard has one separate from the name. The pencil in a layer's row edits it again later.
4. Repeat for *A-GLAZ* (windows and glazing), *A-DOOR* (doors) and *A-FLOR* (floors and roofs).

![Screenshot 29-1-03 · Editing A-GLAZ, the second layer: the pencil turns into a tick and a cancel button, and its attributes appear below the list](../images/29-1-03-layer-editing.png){ width="610" }


The other class, **IfcPresentationLayerWithStyle**, adds the on, frozen and blocked switches and can carry a style. Use it only when the receiving software asks for them.

## Put shapes on a layer

The diamond in each row of the layer list shows whether the **active object's current shape** is on that layer: filled if it is, hollow if not. Click it to put the shape on the layer, or take it off.

1. Select a wall.
2. Click the diamond in the *A-WALL* row.

![Screenshot 29-1-01 · The four layers. The selected wall's body is on A-WALL (filled diamond)](../images/29-1-01-layers-panel.png){ width="610" }

The same assignment shows in *Geometry and Materials › Representations*, under the shape that's on the layer. The **+** there picks a layer to add the shape to; the magnifying glass opens that layer in the Presentation Layers panel, and the X takes the shape off it.

![Screenshot 29-1-02 · The wall's Body representation is on A-WALL; its Axis representation isn't on any layer](../images/29-1-02-wall-representation-layer.png){ width="610" }

The diamond and **+** work on one object at a time: the active one. To put every window's body on *A-GLAZ* at once, run this in Blender's Python Console ([Chapter 83](../../part-13-programming-bonsai/83-ifcopenshell-python.md) introduces scripting):

```python
import bonsai.tool as tool
import ifcopenshell.api.layer
import ifcopenshell.util.representation as R

f = tool.Ifc.get()
layer = next(l for l in f.by_type("IfcPresentationLayerAssignment") if l.Name == "A-GLAZ")
bodies = [R.get_representation(e, "Model", "Body", "MODEL_VIEW") for e in f.by_type("IfcWindow")]
ifcopenshell.api.layer.assign_layer(f, items=[b for b in bodies if b], layer=layer)
```

Change the layer name and the class for the other layers. The layer list updates when you next load it.

## Check a layer

Click the arrow in a layer's row (**Select Layer Products**) to select every visible element with a shape on it.

![Screenshot 29-1-04 · A-GLAZ's elements selected: the eight windows](../images/29-1-04-layer-products.png){ width="925" }

The X in a row deletes the layer; the shapes on it stay, on no layer.

## Common problems

**The diamonds are missing.** They only appear when the active object has a shape. Select an element, not an empty or a spatial element.

**I put a window on a layer, but the other windows of its type aren't on it.** Each occurrence has its own body representation, which is what goes on the layer. Assign each, or use the script above.

**Hiding a layer does nothing.** Bonsai doesn't hide by layer. Select the layer's elements with the arrow and hide them with ++h++, or hide by class.

**Another program shows every element on layer 0.** Their shapes aren't on any layer. Check the Representations panel of an element, and assign the layers before exporting.

Next: [Chapter 30](../30-annotation.md) adds what a drawing needs beyond linework: dimensions, room labels, door and window tags, and tidy grid and level marks.

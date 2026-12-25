---
shots:
- id: 107-01
  file: images/107-01-stand-ins-and-detail.jpg
  kind: render
  size: [1930, 540]
  status: manual
  note: project/gasplant/deliverables/detail_layer.py, view 05-compressor-a-valves, with --plain (left) and without (right), joined side by side
- id: 107-02
  file: images/107-02-compression-detailed.jpg
  kind: render
  size: [1920, 1080]
  status: manual
  note: project/gasplant/deliverables/detail_layer.py, view 02-compression-and-the-rack
- id: 107-03
  file: images/107-03-detail-by-size.jpg
  kind: render
  size: [2040, 490]
  status: manual
  note: project/gasplant/deliverables/lod_figure.py on detail_layer.py's renders of view 02, full and --lod 40
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [145 · Replacing stand-ins and dressing a scene](../v1-5-part-18/145.md).


# 107. A render-only detail layer: swapping stand-ins at render time

--8<-- "tested-on.md"

Chapter 106 put into the IFC the detail that is information. This chapter handles the rest: the flanges and bolts at every joint, a valve's handwheel, the cage round a ladder, the produce on a market stall. A render needs them; the IFC doesn't, and is worse for having them: heavier to open, slower to check, and full of geometry nobody schedules. The answer is a **render-only detail layer**: built in Blender at render time, placed by the IFC's own elements, kept in a collection of its own, and never written back. By the end you'll have a script that dresses the gas plant's piping with 60 detailed valves, 66 flange pairs and four ladder cages, and a render of the plant with and without them, from one unchanged IFC.

## Concepts

### Stand-ins carry the decision

The rule from [Chapter 101](../part-15-running-bim-in-a-practice/101-concept-images-to-renders.md#props-what-goes-in-the-model-and-what-doesnt): where a thing is a design decision, the IFC holds a simple **stand-in** for it, with the right class, type, position and size, and the render swaps in the detailed version at the stand-in's placement. The gas plant's valves are the example. Each is an `IfcValve` with its type, `BALL-CL600-DN250`, its rating, its two ports and a short cylinder for a body ([Chapter 104](../part-16-process-piping/104-piping.md)). That's enough for the line list, the isometric and the rating check. A render wants flanges, a body, a bonnet and a handwheel. The stand-in says where they go and what size; the layer draws them.

### Placed by the model, never stored in it

Every piece of the layer is placed from the IFC: a valve's asset along the line between its two ports, a flange pair at a pipe's open end, a cage on a ladder's bounding box. So moving a valve in Bonsai and re-rendering moves its rendered valve. The layer's objects go in a collection named *Render-only detail (not IFC)*, have no IFC entity, and aren't saved: the script builds them, renders, and exits. The IFC's hash is checked at the end.

| | In the IFC | In the render layer |
| --- | --- | --- |
| Valve | `IfcValve`, type, rating, ports, a body cylinder | Flanges with bolts, body, bonnet, handwheel, lever or actuator |
| Joint at a nozzle | Two ports at the same point | A pair of weld-neck flanges and their bolts |
| Ladder | `IfcStairFlight`, stiles and rungs | A safety cage on ladders over 3 m |
| Market stall (Chapter 101) | `IfcFurniture` with a type and a footprint | The stall, its awning, its produce |
| People, crates, clutter | Nothing | Scattered by the render, from a seed |

## The detail layer for the gas plant

[`detail_layer.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/deliverables/detail_layer.py) runs in a background Blender with Bonsai, on the federated model ([Chapter 105](../part-16-process-piping/105-deliverables-and-exchange/index.md#the-federated-model)):

```bash
cd project/gasplant/deliverables
blender -b --python detail_layer.py -- MBR-federated.ifc swaps.json views.json renders/
blender -b --python detail_layer.py -- MBR-federated.ifc swaps.json views.json renders/ --plain
```

It first runs `views.py`, the render script of Chapters 103 and 104, with `--no-render`, so the plant looks the same as in those chapters: loaded by Bonsai, every element in a plain look by kind, pipes coloured by service. Then it builds the layer:

1. **Valves.** For each `IfcValve`, its inlet and outlet ports give the axis and the length; its line's `MBR_Line` gives its size; its type's name and predefined type give its kind. The asset is built along the axis: a weld-neck flange at each end, the body between, a stem up from the body, and on top a handwheel for a gate or check valve, a lever for a ball valve, an actuator for a control valve, a spring bonnet for a relief valve. The asset is turned about its axis so the stem points as near to up as the valve's orientation allows. The IFC valve's object is hidden from the render.
2. **Flanges at nozzles.** Every pipe end that isn't connected to another element in the piping model meets a nozzle in the equipment model. There, a pair of flanges.
3. **Cages.** On every ladder taller than 3 m, hoops every 0.9 m from 2.2 m up and five flat bars.

```text
DETAIL {'valves': 60, 'flanges': 66, 'cages': 4}
DONE, model unchanged
```

The dimensions come from [`swaps.json`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/deliverables/swaps.json): for each size, a flange's outside diameter, thickness, number of bolts and bolt size, in the proportions of ASME B16.5's Class 300 flanges, rounded. They're render dimensions, near enough to look right, not a catalogue: the file says so. The colours for painted parts are there too: control valves yellow, relief valves red, cages safety yellow.

![Compressor A's suction and discharge under the shelter, the same view from the same IFC: on the left the stand-ins as modelled, on the right with the render-only detail layer, flanged valve bodies, bolts and handwheels](images/107-01-stand-ins-and-detail.jpg)

Each kind and size of asset is one mesh, shared by every instance of it: two valves of the same type, size and length share their mesh, and every flange pair of a size is one mesh. That keeps the scene light, and it's how you'd use assets from a library too.

### What the layer costs

Detail costs geometry, and geometry can cost render time. Run with `--stats`, the script builds the layer, counts it against the model, and renders nothing:

```text
$ blender -b --python detail_layer.py -- MBR-federated.ifc swaps.json views.json renders/ --stats
STATS {'layer objects': 130, 'layer meshes': 29, 'layer triangles': 149392, 'model objects': 655, 'model triangles': 69716}
```

The layer is 130 objects sharing 29 meshes, and twice as many triangles as the whole plant: 149,392 against 69,716. Most of them are bolts and handwheels. Yet rendering the two views took 29.6 s with the stand-ins and 31.4 s with the layer, both including the 10 s it takes to load the model and build the scene. Cycles is quick with shared meshes, so the detail costs about 6 % here.

That's the case for detail at render time, measured: it doubles the geometry for a few percent of the time, and none of it is in the model, whose 655 objects and 70,000 triangles are what Bonsai and every consultant open. The same detail modelled as IFC would be in every one of those copies.

### Where the assets come from

Here every asset is built by the script, from a few dimensions, because valves and flanges are simple shapes and a script keeps them in step with `swaps.json`. For anything with more character, use an asset made by someone else:

- **Blender's asset libraries.** Mark the asset in a `.blend` file, and link it in the script with `bpy.data.libraries.load()` by name. Linking, not appending, keeps one copy of the asset however many times it's placed.
- **Manufacturers' models.** Many valve and equipment makers publish 3D models, often as STEP. Convert them once to a mesh in a `.blend` library. Read the terms: some allow use in renders, some only in design models.
- **CC0 libraries** such as Poly Haven, for the props round a building: trees, people, crates, as Chapter 101 used.

Record each asset's source and licence next to `swaps.json`, as the quarter's concept images record their prompts, before a render goes anywhere public.

![The compression area with the detail layer: every valve flanged and handwheeled, the scrubbers' relief valves red, the ladders caged](images/107-02-compression-detailed.jpg)

### Detail by size on screen

Most of those 149,392 triangles are bolts nobody can see: a DN50 flange 60 m from the camera is a few pixels across, and its eight bolts are less than one. The usual answer is a *level of detail*: a light version of each asset for when it's small, the full one when it's close. `detail_layer.py` builds both when given `--lod`: the light version has half the segments, no bolts and no handwheel spokes, and for each view the script measures each asset and gives it the version it needs.

The test is the asset's size **on screen**, not its distance. The first version of this section used distance, with a threshold of 30 m, and the foreground valve of view 05 came out light: a grey cylinder with no bolts or handwheel. Part of that was a bug, described below, but distance is the wrong question anyway. It doesn't know the lens, the resolution or how big the asset is: a DN250 valve at 30 m can be larger on screen than a DN50 one at 10 m. A size test asks the question you care about:

```python
def on_screen(o):
    """The asset's size in pixels: the larger side of its bounding box, projected and cut to the frame."""
    corners = [world_to_camera_view(scene, scene.camera, o.matrix_world @ Vector(c)) for c in o.bound_box]
    corners = [c for c in corners if c.z > 0]                   # in front of the camera
    if not corners:
        return 0.0
    xs = [min(max(c.x, 0.0), 1.0) for c in corners]
    ys = [min(max(c.y, 0.0), 1.0) for c in corners]
    return max(max(xs) - min(xs), max(ys) - min(ys)) * wide
```

`world_to_camera_view` gives each corner of the bounding box in the camera's frame, 0 to 1 across, with its depth in `z`. Corners behind the camera are dropped and the rest are cut to the frame, so an asset out of view measures 0. Two details cost a run each to find:

- **Refresh the camera first.** `setup_view` sets the camera's location and rotation, but its `matrix_world` isn't recalculated until the scene updates. Measure before `bpy.context.view_layer.update()` and you measure from the previous view, or from the origin: every asset came out 0 px in view 02 the first time.
- **The material belongs to the mesh.** `place` puts the material on the mesh, so swapping an object's mesh for the light one loses it, and the asset renders in Blender's default grey. Carry it across when you swap.

Run at 20 and 40 px, and compare each render with the full one, pixel by pixel:

```text
$ blender -b --python detail_layer.py -- MBR-federated.ifc swaps.json views.json renders/ --lod 40
LOD 02-compression-and-the-rack: 48 of 126 full at 40 px or more, layer triangles 86,276; assets 21 to 86 m away, 0 to 161 px
VIEW 02-compression-and-the-rack rendered in 11.6 s
LOD 05-compressor-a-valves: 40 of 126 full at 40 px or more, layer triangles 73,220; assets 6 to 52 m away, 0 to 687 px
VIEW 05-compressor-a-valves rendered in 20.7 s
```

At 1920 × 1080:

| View | Below | Assets full | Layer triangles | Render | Pixels changed by more than 16 levels |
| --- | --- | --- | --- | --- | --- |
| 02, the compression area | none | 126 | 149,392 | 11.6 s | |
| | 20 px | 92 | 125,736 | 11.7 s | 16 of 2,073,600 |
| | 40 px | 48 | 86,276 | 11.6 s | 46 |
| 05, Compressor A's valves | none | 126 | 149,392 | 20.6 s | |
| | 20 px | 47 | 77,620 | 20.5 s | 0 |
| | 40 px | 40 | 73,220 | 20.7 s | 0 |

The pixel counts come from comparing the PNGs: the same scene rendered twice gives identical files here, since Cycles' seed is fixed, so every changed pixel is the light assets' doing. At 40 px, 46 pixels in view 02 change, ringed in red below, on the far vessel's top and the valves along the rack; enlarged nearly four times, you can just find the difference. In view 05 nothing changes at all.

![Render 107-03 · View 02 with the light assets below 40 px on screen: the 46 pixels that differ from the full render ringed in red; the blue box enlarged from both renders, nearly identical](images/107-03-detail-by-size.jpg)

The render time doesn't change either. Cycles traces rays through a hierarchy of bounding boxes, and with the meshes shared, the bolts cost memory and set-up, not samples: halving the triangles saves nothing a stopwatch can see on a scene this size. So here the level of detail buys nothing you can measure, and that's worth knowing before building one. It pays where the triangles stop being cheap: a scene that no longer fits the GPU's memory, a viewport that has to stay interactive, a real-time engine or a web viewer, or an export where every triangle is sent ([Chapter 106](106-render-ready-detail.md)). For those, measure in pixels, start at 20, and compare the renders as here before you trust the threshold.

## Keeping the layer honest

A render-only layer can drift from the model it dresses, or creep into it. Four rules keep it in place:

1. **Place by the model, every time.** The layer is rebuilt on every render from the IFC's current state. Never save a `.blend` with the layer in it and render that next month: the model will have moved on.
2. **Hide, don't delete.** The stand-in's object is hidden from the render, not removed. If the script fails halfway, the plant still renders, with stand-ins.
3. **Add, don't move.** The layer may add geometry around a design element; it may not move, resize or reorient one. A valve's asset is built from its ports; if it looks wrong, the ports are wrong, and that's a model fix.
4. **Check the model is unchanged.** Both render scripts hash the IFC before and after, and fail if it changed.

The layer can also show modelling mistakes, because detail makes geometry legible: a flange pair is placed by a pipe's port, so if a nozzle were in the wrong place, as the turned frames of [Chapter 103](../part-16-process-piping/103-equipment-steel-racks.md#a-frame-that-faces-the-wrong-way) put the nozzle stubs, the flanges would float clear of the vessel where the eye catches them at once.

## Other ways to do it

**Bonsai's external styles.** A surface style can point to a material in a `.blend` file ([Chapter 42](../part-6-model-to-site/42-visualization-in-cycles/index.md#external-styles)), so an element renders with a detailed material. That swaps appearance, not geometry: right for a stone texture, not for a handwheel.

**Geometry Nodes.** A Geometry Nodes modifier on an IFC object can instance detail on it at render time, for example bolts round every flange face. It's live in the Viewport, which a script isn't, but it's attached to the IFC object, so it's easy to save into a `.blend` and forget. If you use it, add it in the render script, as here, rather than by hand.

**Higher-detail IFC types.** For a few hero items, a detailed type in a project library ([Chapter 51](../part-8-data-that-works/51-type-libraries/index.md)) with a body representation at the detail you want is legitimate, and every viewer shows it. It's a model decision, with model costs: take it for what the client will inspect, not for every valve.

## Common problems

**A valve asset points the wrong way.**
: Its ports' flow directions are reversed, or one port is missing. Check the valve in Bonsai's *Ports* panel: one `SINK`, one `SOURCE`.

**Flanges appear where there's no nozzle.**
: A pipe end isn't connected to the next element in the piping model. It's a modelling fault, and Chapter 104's check reports it as an open end.

**`--stats` still renders.**
: An older copy of the script read the flag after `views.py` had replaced the arguments. Read every flag at the top, before `views.py` runs, as the script now does.

**The render takes much longer with the layer.**
: Each asset is a separate mesh. Share meshes by kind and size, as the script does, and keep bolts to the counts a viewer can see.

**The detail shows up when the model is opened in Bonsai.**
: Someone saved a `.blend` with the layer in it. Open the IFC, not the `.blend`, and keep render scenes out of the project's files.

## Checkpoint

No model changes. New: `project/gasplant/deliverables/detail_layer.py` (with `--lod`), `swaps.json` and `lod_figure.py`; `views.py` now renders only when run on its own.

## Next

[Chapter 108](108-construction-details.md) models construction details close up, draws them as detail sheets, and renders them.

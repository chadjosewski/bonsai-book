---
shots:
- id: 106-01
  file: images/106-01-mullion-section.jpg
  kind: render
  size: [1920, 1200]
  status: manual
  note: project/harbour-detail/render/details.py, view 02-mullion-section, on DET-01-curtain-wall.ifc
- id: 106-02
  file: images/106-02-brick-outside.jpg
  kind: render
  size: [1920, 1200]
  status: manual
  note: project/harbour-detail/render/details.py, view 05-brick-outside, on DET-03-eaves-bearing.ifc
- id: 106-03
  file: images/106-03-eaves-section.jpg
  kind: render
  size: [1920, 1200]
  status: manual
  note: project/harbour-detail/render/details.py, view 06-eaves-section, on DET-03-eaves-bearing.ifc
- id: 106-04
  file: images/106-04-cycles-and-eevee.jpg
  kind: render
  size: [1930, 2022]
  status: manual
  note: project/harbour-detail/render/engines_figure.py on details.py's renders, with and without --eevee
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [144 · Materials, surface detail and render-ready IFC](../v1-5-part-18/144.md).


# 106. Render-ready detail on IFC elements

--8<-- "tested-on.md"

A model built for drawings and schedules renders as boxes: a mullion is a rectangle, a coping a slab, a brick wall a flat red plane. Some of that detail belongs in the IFC anyway, because it's real information: the section of an aluminium extrusion, the fall of a coping, the size of a brick. Put it there, and the render gets it for free, in every tool that opens the model. This chapter models three pieces of the Rheinhafen Quarter close up and shows what IFC can carry for a render: real profiles with voids, rounded and filleted sections, colours and reflectance that Bonsai turns into Blender materials, and an image texture with coordinates that make the brick its real size. By the end you'll have three detail models that render well with nothing added in Blender, and know which settings decide whether they do.

## Concepts

### Detail that is information, and detail that is decoration

The test for whether detail goes in the IFC: would someone other than the renderer use it? A mullion's section is used by the façade engineer, the thermal model and the fabricator. A coping's fall decides where water goes. The brick's format matters to the conservation officer. They're design, and they belong in the model, at the level of detail of the model they're in. A chamfer on every edge so highlights catch, scratches on the steel, the stain under a window sill: they're for the picture, and they stay out (Chapter 107).

### Detail models

Return to [the permanent construction details](108-construction-details.md) in Chapter 108. Render from a copy. Keep the issue IFC and its dimensions unchanged, and record which extras exist only in the render scene.

Putting a mullion's real section into the 1:100 architecture model would make it heavy for no gain at that scale. So the detail lives in **detail models**: small IFC files that hold one piece of a building close up, in the project's own coordinates, with the same georeference ([Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md)). They land exactly where their piece of the building is, so they can be linked into the building model and checked against it. The quarter has three, in [`project/harbour-detail/`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/harbour-detail):

| Model | What | Where |
| --- | --- | --- |
| `DET-01-curtain-wall` | One curtain wall module at the Level 1 slab edge | Building A, south façade, x 9.15 to 10.50 |
| `DET-02-roof-edge` | The parapet, coping and green roof edge above it | Building A, roof, same strip |
| `DET-03-eaves-bearing` | A new steel rafter's bearing on the 1928 brick wall | The warehouse, south eaves, rafter 1 |

They're built like the other models, by scripts ([`build/`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/harbour-detail/build)), with `python scripts/build_project.py harbour-detail`, and Chapter 108 draws and renders them as construction details. This chapter is about what makes them render.

## Real profiles

The curtain wall's mullion, `MU-60x200` in the brief's type list, is an extruded aluminium section. In the architecture model it's a 60 × 200 rectangle. In the detail model it's four profiles swept together, in the order the light meets them:

| Part | Profile | IFC |
| --- | --- | --- |
| Cover cap, 60 × 15 | Rounded rectangle, r 4 mm | `IfcRoundedRectangleProfileDef` |
| Pressure plate, 50 × 8 | Rectangle | `IfcRectangleProfileDef` |
| Mullion, 60 × 135 | Box with two chambers, 2.5 mm walls, a 3 mm web | `IfcArbitraryProfileDefWithVoids` |
| Glazing gaskets, 10 × 6 | Rectangles either side of the glass | `IfcRectangleProfileDef` |

```python
MULLION_OUTER = [(-0.030, 0.065), (0.030, 0.065), (0.030, 0.200), (-0.030, 0.200)]
MULLION_VOIDS = [
    [(-0.0275, 0.0675), (0.0275, 0.0675), (0.0275, 0.1315), (-0.0275, 0.1315)],
    [(-0.0275, 0.1345), (0.0275, 0.1345), (0.0275, 0.1975), (-0.0275, 0.1975)],
]
mullion = d.profile("MU-60x200 mullion", MULLION_OUTER, MULLION_VOIDS)
```

The profile is a closed outline and a list of voids, in metres, in the profile's own plane; [`detail.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-detail/build/detail.py) turns it into an `IfcArbitraryProfileDefWithVoids` and sweeps it up the façade. The transoms use the same profiles, swept along x. In Bonsai, a profile like this is an arbitrary profile in the project's *Profiles* panel, used by a material profile set as in [Chapter 24](../part-4-data/24-materials-layers-profiles.md); for a one-off section, scripting it as here is quicker than drawing it point by point.

![The top of the curtain wall module, cut where the detail model stops: the mullion's two chambers, the pressure plate and the rounded cover cap outside, the gaskets, and the triple glazing in its line. Everything here is in the IFC](images/106-01-mullion-section.jpg)

### Bevels are profiles too

Renders look wrong with knife-sharp edges, and Blender's answer is the **Bevel** modifier. It doesn't survive the trip to IFC: Bonsai stores an element's geometry from its IFC representation, and a modifier on the Blender object isn't part of that. The IFC answer is a profile that has its rounding in it:

- `IfcRoundedRectangleProfileDef`, a rectangle with a corner radius, for caps, copings seen end-on, handrails;
- the fillet radii of the standard sections: `IfcIShapeProfileDef`'s `FilletRadius` is the root radius of an I-section, 18 mm for an `HEA 200`, and it's in the warehouse rafter's profile in `DET-03`;
- an arbitrary profile with as many points on a curve as the radius needs.

These are real dimensions, so they're information as well as appearance. A chamfer whose only purpose is a highlight isn't, and belongs in Chapter 107's render layer.

## Colours that render

Every material in the detail models has a surface style with two parts ([Chapter 24](../part-4-data/24-materials-layers-profiles.md#the-styles-panel-in-full) describes the **Styles** panel):

| Part | IFC | Holds |
| --- | --- | --- |
| **Shade** | `IfcSurfaceStyleShading` | The colour and transparency every viewer shows |
| **Render** | `IfcSurfaceStyleRendering` | The same colour, plus diffuse colour, specular, transparency, for rendering |

The two look redundant, and the first render showed they aren't. With only the surface colour set on the rendering style, every element rendered pale grey: Bonsai showed the right colours in the Viewport, from the shading style, but built each Blender material's Principled BSDF with its default base colour. Bonsai 0.9 takes the BSDF's **Base Color** from the rendering style's `DiffuseColour`. Set it, and the same model renders in its own colours with nothing restyled in Blender. In `detail.py`:

```python
ifcopenshell.api.style.add_surface_style(m, style=style, ifc_class="IfcSurfaceStyleRendering", attributes={
    "SurfaceColour": rgb, "Transparency": transparency, "ReflectanceMethod": "NOTDEFINED",
    "SpecularColour": specular, "DiffuseColour": rgb})
```

The glass is the same style with a transparency of 0.85: Bonsai turns that into a transmissive material, and the render sees through the glazing to the spandrel behind it.

## A texture with real coordinates

The warehouse is brick, and a red plane doesn't look like brick. IFC can carry an image texture, and the coordinates that say how it lies on the surface:

1. **The image.** [`save_texture()`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-detail/build/detail.py) draws the 1928 brick: Reichsformat, 250 × 120 × 65 mm, English bond, 10 mm joints, one tile 2.08 × 0.60 m (eight stretchers by eight courses), so the repeat doesn't show. It's the book's own image, under the book's licence, in `textures/brick-1928.png` beside the IFC.
2. **The style.** An `IfcImageTexture` with the image's relative path, `Mode` `DIFFUSE`, repeating, in an `IfcSurfaceStyleWithTextures` added to the brick's style.
3. **The coordinates.** The wall's body is an `IfcTriangulatedFaceSet`, and an `IfcIndexedTriangleTextureMap` gives each corner of each triangle its texture coordinate: the face's position in metres divided by the tile's size. So 1 in the texture's width is 2.08 m on the wall, wherever the wall is and however big.

```python
uvs.append([p[u_axis] / tile[0], p[v_axis] / tile[1]])
...
m.createIfcIndexedTriangleTextureMap([image], faceset, m.createIfcTextureVertexList(uvs), tris)
```

![The warehouse's south wall at the eaves, from outside: the brick texture at its true size, from the coordinates stored in the IFC, with the new rafter's end in its pocket under the roof's overhang](images/106-02-brick-outside.jpg)

IFC has two other ways to place a texture: `IfcTextureCoordinateGenerator`, which asks the viewer to make coordinates (`COORD`, from the geometry; `COORD-EYE`, from the camera), and Bonsai's **UV Mode** on a style offers them as *Generated* and *Camera*. They're easier, but the scale is left to the viewer. Explicit coordinates fix it in the file, which is what a texture with a real-world size needs.

### Two things Bonsai needs

Getting the brick to render took two findings, both worth knowing before you texture a model:

- **Load Indexed Maps.** Bonsai doesn't read texture coordinates from the IFC unless the **Load Indexed Maps** option is on. It's one of the loading options you get by ticking **Advanced Mode** in **File › Open IFC Project** ([reference](../reference/project-overview.md)), and it's off by default. With it off, the wall loads with no UV map and the texture renders as a flat average colour. The render script turns it on before loading: `bpy.context.scene.BIMProjectProperties.load_indexed_maps = True`.
- **One map per texture.** Bonsai 0.9 reads the first `IfcIndexedTriangleTextureMap` that maps a texture. The wall is several boxes around the rafter's pocket, and the first build gave each box its own face set and map: only the first box was mapped. So [`textured_boxes()`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-detail/build/detail.py) builds all of an element's boxes as one face set, with one map.

To texture something by hand in Bonsai: give the element a tessellated body, unwrap it in Blender's UV editor so its coordinates are at the scale you want, and click **Save UV To Style** in the *Styles* panel ([Chapter 24](../part-4-data/24-materials-layers-profiles.md#the-styles-panel-in-full)). That writes the same `IfcIndexedTriangleTextureMap` from the object's UV map.

![Earlier eaves study with an internal lining, showing the section cut and roof layers](images/106-03-eaves-section.jpg)

The current DET-03 section leaves the brick exposed. Use this earlier view to compare the cut faces and surface textures.

## Render it

[`details.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-detail/render/details.py) renders the detail models in a background Blender with Bonsai:

```bash
blender -b --python project/harbour-detail/render/details.py -- \
    project/harbour-detail/DET-03-eaves-bearing.ifc project/harbour-detail/render/views.json renders/
```

Unlike the market hall's render ([Chapter 101](../part-15-running-bim-in-a-practice/101-concept-images-to-renders.md)), it restyles nothing: it adds a sky, a sun and a camera, and every element renders with the style its material has in the IFC. That's the measure of this chapter: anyone who opens `DET-03` in Bonsai with **Load Indexed Maps** ticked, or in any viewer that reads IFC textures, sees brick. It prints each textured element as it loads, which is the quickest check that the texture was found:

```text
TEXTURE Warehouse south wall, first floor (1928): Brick, 1928 uses ['brick-1928.png']
```

It checks the IFC's hash before and after, so a render can't change the model.

## Cycles or EEVEE

Every render in this part is Cycles: a path tracer, which follows light as it bounces. Blender's other engine, EEVEE, rasterises like a game engine and traces only what it must. It's far quicker, and a detail model is small enough to try both. `details.py --eevee` renders the same views with EEVEE, ray tracing on, at the same 64 samples, and times each:

```text
$ blender -b --python details.py -- DET-03-eaves-bearing.ifc views.json renders/ --eevee
TEXTURE Warehouse south wall, first floor (1928): Brick, 1928 uses ['brick-1928.png']
VIEW 04-eaves-bearing-inside EEVEE 1.8 s
VIEW 05-brick-outside EEVEE 0.4 s
VIEW 06-eaves-section EEVEE 0.4 s
DONE, model unchanged
```

| View | Cycles, 24 CPU cores | EEVEE, the GPU |
| --- | --- | --- |
| 01, curtain wall at the slab | 9.0 to 9.5 s | 1.7 to 3.6 s |
| 02, mullion section | 10.2 to 10.7 s | 0.4 to 0.5 s |
| 04, eaves bearing inside | 10.7 to 16.3 s | 1.8 to 13.4 s |
| 05, brick outside | 9.0 to 13.8 s | 0.4 to 0.5 s |
| 06, eaves section | 8.5 to 13.1 s | 0.4 s |

The ranges are three runs on the capture machine, which was doing other work. EEVEE's first view in each run is slow because it compiles its shaders then; every view after it takes under half a second. So EEVEE is twenty times quicker once warm: fast enough to try twenty camera positions in the time Cycles renders one.

The pictures are close. [`engines_figure.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-detail/render/engines_figure.py) compares them pixel by pixel: the curtain wall differs by 2.3 levels on average, out of 255; the eaves by 7.7 to 9.0, where 2 % of the pixels differ by more than 48. Both read the same IFC styles, the brick texture and its coordinates the same way, and the glass is transparent in both. Where they differ is worth knowing:

![Render 106-04 · Cycles on the left, EEVEE on the right. Top: the curtain wall bracket's foot, when it overlapped the slab, black in Cycles and invisible in EEVEE. Middle: the same with the pocket cut from the slab, the two alike. Bottom: under the eaves, the rafter's pocket dark in Cycles and lit in EEVEE](images/106-04-cycles-and-eevee.jpg)

- **Cycles found a modelling fault; EEVEE hid it.** The first comparison had a black rectangle on the slab in Cycles round each bracket's foot. The foot sat in its "pocket" only by overlapping the slab: its top face was exactly on the slab's top face. Cycles shades a point by tracing a ray towards the sun, and from two coincident faces that ray starts inside the other one and is blocked: black. EEVEE draws whichever face wins the depth test, and the slab won, so the bracket's foot simply vanished. The fix is in the model, not the render: `detail.py` gained a `recess()` that cuts an `IfcOpeningElement` of type `RECESS` from an element, and each pocket is now cut from the slab and the fire stop's top. The foot is in a real hole, both engines agree, and Chapter 108's self-clash check lost the four bracket pairs it had been told were intended.
- **Light in small spaces.** The rafter's pocket under the eaves is roofed by the eaves and walled by brick on three sides. Cycles traces the little light that gets in, and the pocket is dark. EEVEE lights it from its approximation of the surroundings, and the steel reads clearly, as if a lamp were in there. For a picture to show what a detail is, EEVEE's version may be the more useful one; for whether a corner will be dark, only Cycles can be trusted.
- **Glass and metal.** Through the glazing, both see the spandrel; reflections on the mullions are a little softer in EEVEE. At this scale nobody would notice.

Use EEVEE to choose views, check that styles and textures arrived, and make quick images of a detail. Render with Cycles for anything that shows light, for anything published, and once on every model: coincident faces are a modelling fault that only Cycles, or a clash check, will show you.

## Common problems

**Every element renders pale grey, though the Viewport shows colours.**
: The rendering style has no `DiffuseColour`. Set it to the material's colour, in the style's **Render** part, or in a script.

**The texture renders as one flat colour.**
: The element has no UV map: open the model again in **Advanced Mode** with **Load Indexed Maps** ticked. If it's on, check that the element's body is tessellated and that its texture map refers to the texture in its style.

**Only part of a textured element is textured.**
: It has several face sets, each with its own map, and only the first is read. Build the element as one face set.

**The texture is in the IFC but missing on another computer.**
: The image's path is relative to the IFC file. Keep the `textures/` folder beside it, and ship them together.

**A black patch where two elements meet, in Cycles only.**
: Two faces coincide, usually where one element sits in another by overlapping it. Cut the recess the element sits in, with an opening element, so its faces go round it.

**The brick is the wrong size.**
: The coordinates don't match the image. Coordinates are in tiles: position in metres divided by the tile's size in metres.

## Checkpoint

New: `project/harbour-detail/`, with the build in `build/` (`detail.py` and three steps), the three detail models `DET-01-curtain-wall.ifc`, `DET-02-roof-edge.ifc` and `DET-03-eaves-bearing.ifc`, the texture in `textures/`, and the render in `render/`, with `--eevee` and `engines_figure.py`. `DET-01`'s bracket pockets are recesses cut from the slab. CI rebuilds the models and compares them.

## Next

[Chapter 107](107-render-only-detail.md) adds the detail that doesn't belong in the IFC, at render time, and keeps it out.

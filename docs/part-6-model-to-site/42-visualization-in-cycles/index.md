---
shots:
- id: 42-01
  file: ../images/42-01-render.jpg
  kind: render
  size: [1920, 1200]
  status: recipe
  checkpoint: 42-render
  image: true
  wait: 900
  teardown: 'bpy.context.scene.render.engine = "BLENDER_EEVEE"   # the next shots are screenshots'
  setup: |
    import os, runpy
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    # The chapter's render scene: sky, sun, ground, camera and Cycles settings. It also switches the
    # Viewport to Material Preview, which loads the External styles' materials.
    runpy.run_path(os.path.join(C._project_dir(), "render", "render_scene.py"))


    def render():
        # Rendered once the External materials are in; saved where the runner waits for it.
        scene = bpy.context.scene
        scene.render.filepath = os.path.join(C.OUT, "shot-42-01.png")
        scene.render.image_settings.file_format = "PNG"
        bpy.ops.render.render(write_still=True)
        return None


    bpy.app.timers.register(render, first_interval=3.0)
- id: 42-02
  file: ../images/42-02-external-style.png
  kind: ui
  size: [654, 788]
  status: recipe
  checkpoint: 42-render
  crop: [3228, 448, 3840, 1185]
  wait: 3
  teardown: 'bpy.ops.bim.disable_editing_style()

    win, area, region = C.v3()

    area.spaces[0].shading.type = "SOLID"'
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    win, area, region = C.v3()
    area.spaces[0].shading.type = "MATERIAL"   # the status box reports the Viewport's mode
    bpy.ops.bim.load_styles(style_type="IfcSurfaceStyle")
    props = bpy.context.scene.BIMStylesProperties
    render = next(s for s in tool.Ifc.get().by_type("IfcSurfaceStyle") if s.Name == "Render")
    props.active_style_index = next(i for i, s in enumerate(props.styles) if s.ifc_definition_id == render.id())
    bpy.ops.bim.enable_editing_surface_style(style=render.id(), ifc_class="IfcExternallyDefinedSurfaceStyle")
    C.pscroll(-3000)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [50 · A first architectural image in Cycles](../../v1-5-part-06/050.md).

# 42. Visualisation in Cycles

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Bonsai runs inside Blender, and Blender renders. This chapter turns the reference model into a daylight render with Cycles, Blender's path-tracing renderer, while the IFC model stays the single source of truth: the render materials are recorded in the IFC styles, and the lights and camera stay out of it.

![Render 42-01 · The reference building in Cycles: 128 samples, 1920 × 1200](../images/42-01-render.jpg)

## Concepts

### Three levels of style

An IFC surface style ([Chapter 24](../../part-4-data/24-materials-layers-profiles.md#add-surface-styles)) can hold several descriptions of the same surface. Bonsai uses the richest one the Viewport's shading mode can show:

| Style element | What it records | Used in |
| --- | --- | --- |
| **Shade** (`IfcSurfaceStyleShading`) | One colour and a transparency | Solid shading, drawings, other IFC tools |
| **Render** (`IfcSurfaceStyleRendering`) | Diffuse colour, transparency, roughness, metallic | Material Preview and Rendered; other tools that read it |
| **External** (`IfcExternallyDefinedSurfaceStyle`) | A reference to a material in a `.blend` file | Material Preview and Rendered, in Bonsai |

The External style is what makes a convincing render possible without abandoning IFC. The full Blender material, with its textures and shader nodes, lives in a `.blend` library. The IFC style keeps a reference to it (*`render/kmu-materials.blend`, `materials/KMU Render`*) alongside the plain colour that every other tool reads. A consultant opening the IFC in another program sees the Shade colour; you see the render material.

### What goes in the IFC, and what doesn't

Materials and styles belong to the building, so they're IFC data. Lights, cameras, the sky and a ground plane belong to the picture, so they're plain Blender objects: Bonsai ignores them and they're never written to the IFC. Keep them in a `.blend` file, or better, in a script that rebuilds them ([below](#keep-the-render-scene)).

## Glass and frames for the windows

The parametric windows from [Chapter 18](../../part-3-building-elements/18-openings-doors-windows.md) have no materials yet, so they render as plain grey. If you're starting here, open [`40-federated.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/40-federated.ifc).

1. Create two materials with styles, as in [Chapter 24](../../part-4-data/24-materials-layers-profiles.md): **Glass** (category *glass*, colour 0.55, 0.70, 0.75; edit its **Shade** to transparency 0.8) and **Aluminium** (category *aluminium*, colour 0.35, 0.36, 0.38).
2. Select window **W01-01**. In *Geometry and Materials › Parametric Geometry › Window*, click the **edit** icon (the pencil).
3. Set **Lining Material** and **Framing Material** to *Aluminium* and **Glazing Material** to *Glass*, and click **Finish Editing**.
4. Repeat for **W02-01**.

Every W01 and W02 window now shows aluminium frames and glass panes, because occurrences of a type share its geometry. But Bonsai records the new material set on the occurrence you edited, not the type: the other windows look right but have no material in the IFC data. Listed as [E-22](../../appendices/upstream-errata.md). Move the material set to the type in the Python Console:

```python
import bonsai.tool as tool
import ifcopenshell.api.material
import ifcopenshell.util.element as E

model = tool.Ifc.get()
for name in ("W01-01", "W02-01"):
    window = next(w for w in model.by_type("IfcWindow") if w.Name == name)
    material_set = E.get_material(window, should_skip_usage=True)
    ifcopenshell.api.material.unassign_material(model, products=[window])
    ifcopenshell.api.material.assign_material(model, products=[E.get_type(window)], material=material_set)
```

## Render styles

A Shade colour is enough for Solid shading. For a render, give a style a **Render** element too. Every button of the *Styles* panel is described in [Chapter 24](../../part-4-data/24-materials-layers-profiles.md#the-styles-panel-in-full).

1. *Geometry and Materials › Styles*, load the surface styles, and select **Glass**.
2. Under *Surface Style Element*, click **Render**.
3. Set **Diffuse** to the glass colour (R 0.55, G 0.7, B 0.75), **Transparency** to 0.8 and **Roughness** to 0.05. Leave **Reflectance Method** as *NOTDEFINED*.
4. Click **Save Rendering Style**.
5. Do the same for **Aluminium**, the window frames: **Diffuse** R 0.35, G 0.36, B 0.38, **Transparency** 0, **Roughness** 0.35, and **Save Rendering Style**.
6. Check both: select a window and look in *Styles* that its frames show **Aluminium** and its glass **Glass**, each with a **Render** element. The next sub-chapter, [Radiance](1-radiance.md), lists only the styles that have one.

Two things to know:

- **The render colour is Diffuse, not Colour.** Bonsai uses the *Diffuse* value as the render material's base colour. Leave it empty and the material renders white-grey whatever the *Colour* field says.
- **IFC4 has no *PHYSICAL* method.** Bonsai supports *PHYSICAL*, *NOTDEFINED* and *FLAT*, but *PHYSICAL* exists only in IFC4X3. In an IFC4 model, *NOTDEFINED* gives the same metallic-and-roughness result.

Render styles are portable: other IFC tools can read them. But IFC's transparency is a simple see-through value: Cycles renders it without the reflection and refraction of real glass. For real glass, use an External style.

## External styles

[`kmu-materials.blend`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/render/kmu-materials.blend) holds three Cycles materials: **KMU Render**, an off-white render with a fine bump; **KMU Concrete**, mottled grey; and **KMU Glass**, a true glass shader with transmission. Put it in a `render` folder beside your IFC file.

For each pair (Render → KMU Render, Concrete → KMU Concrete, Glass → KMU Glass):

1. In *Styles*, select the IFC style.
2. Click **External**, then **Append From Blend File**.
3. Choose `kmu-materials.blend`. In the file browser's side panel, set **Data Block Type** to *materials* and **Data Block** to the material, keep **Use Relative Path** ticked, and click **Browse External Style**.
4. Click **Save External Style**.

![Screenshot 42-02 · The Render style with its External element: a material in a .blend library, stored as a relative path](../images/42-02-external-style.png){ width="480" }

The status box above the buttons shows which element is in use. In Material Preview or Rendered shading it reads *Pretty — External → Render+Texture → Render → Shade*: Bonsai uses the first of those the style has. The brush icon below the status box goes the other way, suggesting a Shade colour from the external material.

The IFC records only the path and the name:

```
#9140=IFCEXTERNALLYDEFINEDSURFACESTYLE('render/kmu-materials.blend','materials/KMU Render','KMU Render');
```

So the `.blend` library travels with the project. Keep it in the same folder structure, and in Git ([Chapter 71](../../part-10-coordination-in-practice/71-git-and-revisions.md)). When Bonsai opens the IFC, it loads the external materials again.

!!! warning "External materials need Material Preview or Rendered"
    Bonsai switches the materials to their External versions when you change the Viewport to **Material Preview** or **Rendered**, and back to the flat colours in **Solid**. A render started from Solid shading (++f12++) uses the flat colours. Switch to Material Preview before you render. If the materials still look flat, switch to Solid and back.

## Set up the render scene

The scene needs a sky, a sun, a ground plane and a camera. [`render_scene.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/render/render_scene.py) creates them all; run it from the Text Editor as in [Chapter 83](../../part-13-programming-bonsai/83-ifcopenshell-python.md#changing-a-model-inside-bonsai). What it does, and why:

| Setting | Value | Why |
| --- | --- | --- |
| Sky | *World* › Sky Texture, Multiple Scattering, strength 0.04 | Blue sky and soft fill light; dim, so the sun leads |
| Sun | Sun lamp, strength 3.5, 0.6° angle, from the south-east at 35° | Lights the south façade and leaves the west in shade, so the form reads |
| Ground | A 200 m plane, dark grey-green | Something for the shadow to fall on |
| Camera | Eye height 1.6 m, level, 22 mm lens, **Shift Y** 0.2 | A level camera keeps verticals vertical; shift lifts the frame instead of tilting it |
| Render engine | Cycles, 128 samples, denoising on | Path-traced light and glass |
| Colour management | AgX, exposure −0.5 | AgX handles bright white façades without clipping |
| Hidden collections | *IfcSpace*, *IfcTypeProduct*, *IfcStructuralItem* disabled in renders | See below |

### Hide what shouldn't render

Bonsai hides spaces, element types and the structural analysis model in the Viewport, but they still render. Spaces fill the rooms with solid boxes, so the windows render as white panes; the types sit at the origin and appear outside the building. Listed as [E-23](../../appendices/upstream-errata.md).

In the Outliner, click the filter icon, tick the camera icon under *Restriction Toggles*, and click the camera icon of the *IfcSpace*, *IfcTypeProduct* and *IfcStructuralItem* collections. The script does the same with `collection.hide_render = True`.

### Render

Switch the Viewport to Material Preview, then **Render › Render Image** (++f12++). On the test machine's CPU the image takes under half a minute. **Image › Save As** in the render window saves it.

## Keep the render scene

The IFC file is the model; the render scene is presentation. Two ways to keep the scene between sessions:

- **A `.blend` file.** Save the IFC first, then **File › Save As** a `.blend` next to it. Opening the `.blend` reopens the IFC from its saved path and keeps the camera, sun and settings. Treat it as disposable: if the IFC changes, save it again, and if something looks out of step, open the IFC instead and rebuild the scene.
- **A script**, as here. Open the IFC, run the script, render. It always matches the current model, it diffs cleanly in Git, and it's how this book makes its renders.

## Common problems

**The render shows flat colours, not the external materials.**
: The Viewport was in Solid shading. Switch to Material Preview, check the materials changed, and render again.

**Windows render white or milky.**
: Spaces are rendering inside the building. Disable the *IfcSpace* collection in renders.

**Strange shapes near the origin.**
: Element types are rendering. Disable the *IfcTypeProduct* collection in renders.

**The external material is missing after opening the IFC.**
: The `.blend` library isn't where the IFC says. Check the *Location* in the External style: it's relative to the IFC file.

**The glass colour doesn't change.**
: Set *Diffuse*, not *Colour*, in the Render style, or use the External glass material.

## Checkpoint

[`42-render.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/42-render.ifc): Glass and Aluminium materials with Render styles, window frames and glazing, and External styles for render, concrete and glass. It needs [`render/kmu-materials.blend`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/render/kmu-materials.blend) beside it.

## Next

[42.1 Radiance](1-radiance.md) renders the model with physically measured light and materials. That completes Part 6 and the Foundations tier: you can now model, document, coordinate and hand over a small building. The Intermediate tier moves to the larger Rheinhafen Quarter, starting with its brief in [Chapter 43](../../part-7-a-larger-project/43-rheinhafen-quarter-brief.md).

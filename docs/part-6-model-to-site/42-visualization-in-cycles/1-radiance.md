---
shots:
- id: 42-1-01
  file: ../images/42-1-01-radiance-exporter.png
  kind: ui
  status: recipe
  checkpoint: 42-render
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    from pathlib import Path
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    rp = tool.Blender.get_radiance_exporter_props()
    rp.should_load_from_memory = True
    rp.output_dir = str(Path("scratch/radiance").resolve())
    bpy.ops.bim.refresh_ifc_materials()
    for i, (cat, sub) in enumerate([("Glass", "Clear Glass"), ("Window Mullion", "Light Mullion")]):
        rp.active_material_index = i
        rp.category = cat
        rp.subcategory = sub
    rp.active_material_index = 0
    rp.radiance_resolution_x, rp.radiance_resolution_y = 1200, 800
    rp.output_file_name = "kmu-march"
    C.tab("SERVICES")
    C.open_panels(["BIM_PT_tab_lighting"], ["BIM_PT_tab_lighting", "BIM_PT_radiance_exporter"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_radiance_exporter"])
    C.pscroll(-3000)
  teardown: 'rp = tool.Blender.get_radiance_exporter_props()

    rp.materials.clear()

    rp.output_dir = ""

    C.unsolo()          # before the new project: loading a file loses solo()''s record of what it hid

    C.restore_panels()

    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.

    bpy.ops.bim.new_project(preset="metric_m")'
- id: 42-1-02-radiance-render
  file: ../images/42-1-02-radiance-render.png
  kind: ui
  size: [1200, 800]
  status: manual
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [51 · Radiance and the limits of a rendered image](../../v1-5-part-06/051.md).


# 42.1 Radiance

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Cycles, in Chapter 42, makes pictures that look right. [Radiance](https://www.radiance-online.org/) makes pictures that are right: it traces light with measured material properties and a physically correct sky, so with the right inputs the brightness in its images is a real quantity. Lighting designers and daylighting consultants use it to check glare and daylight levels.

The run in this sub-chapter is an illustration, not a measurement. Only the two styles you map, Glass and Aluminium, have chosen material properties; every other surface falls back to the exporter's default, a white plastic that reflects 80% of the light, which is far brighter than real render, concrete or carpet. And the exporter lets light bounce only once between surfaces (Radiance's `ambbounce` is fixed at 1 in this release, with no setting in the panel), which leaves interiors far too dark. Before you read numbers off a Radiance image, map every surface the light falls on, and run Radiance yourself with more bounces, increasing them until the result stops changing. This is also different from the window-to-floor ratio of [Chapter 83](../../part-13-programming-bonsai/83-ifcopenshell-python.md#changing-a-model-inside-bonsai): that ratio counts frame area; Radiance simulates the light. Bonsai's **Radiance Exporter** sends the model to Radiance and renders a view, from the open IFC model.

This sub-chapter renders the reference building on a March morning. Open [`42-render.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/42-render.ifc).

## Before you start

- **pyradiance.** Bonsai drives Radiance through the Python package *pyradiance*, which installs with Bonsai and brings its own Radiance programs. Nothing else to install.
- **A fix for this version.** With the current pyradiance (1.3.0), **Radiance Render** fails with `TypeError: __init__(): incompatible function arguments` ([E-25](../../appendices/upstream-errata.md)): pyradiance changed how a view is made, and Bonsai doesn't pin the version. Until it's fixed, run this in Blender's Python Console once per session, before rendering:

    ```python
    import pyradiance as pr

    def compatible_view(vtype="v", position=(0, 0, 0), direction=(0, 1, 0), vup=(0, 0, 1), horiz=45.0, vert=45.0):
        return pr.parse_view("-vt{} -vp {} {} {} -vd {} {} {} -vu {} {} {} -vh {} -vv {}".format(
            vtype, *position, *direction, *vup, horiz, vert))

    pr.View = compatible_view
    ```

    It gives Bonsai a `View` that accepts the old arguments and builds the view the new way.

- **The sun.** The sky is made for the place, date and time set in *Solar Analysis*, so set those first, as in [38.1](../38-services-and-systems/1-solar-access.md): `49.0079, 8.4052`, 21 March 2026, 10:00. That panel needs Blender's **Sun Position** add-on, and so does the render.
- **A camera.** Radiance renders from a camera. Add one (*Add › Camera*), aim it at the building, and make it the scene camera (++ctrl+numpad-0++ with the camera selected). This sub-chapter's camera stands about 35 m south-east of the building, at eye height, 1.7 m.

## Map the materials

Radiance needs to know what each surface is made of: how much light it reflects, and how. The exporter maps the model's styles to measured materials from SpectralDB, a database of surfaces measured with a spectrometer.

1. Open *Services and Systems › Lighting › Radiance Exporter*.
2. Tick **Load from Memory**, to use the open model, and set **Output Directory** to an empty folder.
3. Click **Refresh IFC Materials**. The list fills with the model's styles.
4. Highlight **Glass**, set **Category** to *Glass* and **Subcategory** to *Clear Glass*.
5. Highlight **Aluminium**, set **Category** to *Window Mullion* and **Subcategory** to *Light Mullion*.

![Screenshot 42-1-01 · Glass and Aluminium mapped; the render set to 1200 × 800 at medium quality](../images/42-1-01-radiance-exporter.png){ width="610" }

Only two styles are listed: the exporter lists only styles with render settings (`IfcSurfaceStyleRendering`), and in this model only Glass and Aluminium have them ([Chapter 42](index.md#render-styles)). Everything else is rendered as plain white, as the panel warns. To map the walls, give their style render settings first.

The **Category** and **Subcategory** fields show your last choice, not the highlighted style's mapping. The list, and the *Mapped* line under the fields, show what each style is really mapped to; the X in a row clears it. **Export Mappings** saves them to a JSON file and **Import Mappings** reads them back, so a project's mappings can be reused. The globe opens SpectralDB in your browser.

## Render

1. Click **Export Geometry for Simulation**. Bonsai writes `model.obj` and `model.mtl` to the output folder.
2. Keep **Use Active Camera** ticked. Set **Resolution** to 1200 × 800, and **Quality**, **Detail** and **Variability** to *Medium*.
3. Set **Output File Name** to `kmu-march`. Leave **Use HDR** on with **Noon**: the background is then a photographed sky and lawn, and the sky's light comes from the date and place.
4. Click **Radiance Render**.

On this edition's test machine, a 1200 × 800 render at medium quality took 12 seconds. Bonsai writes `kmu-march.hdr`, the high dynamic range result whose pixel values are physical radiance, and `kmu-march.tiff`, a copy toned for the screen the way a human eye would see it.

![The Radiance render, kmu-march.tiff, at 10:00 on 21 March. The walls are white because their style has no render settings; the windows are clear glass](../images/42-1-02-radiance-render.png){ width="925" }

Export again after changing the model or a mapping: the render reads the exported files, and the list of materials comes from the last export in this Blender session. Restart Blender, and you must export before you can render.

## What to do with the result

The TIFF is for looking at. The HDR file is for analysis: Radiance's own programs, outside Bonsai, can read luminance values from it, make false-colour images and evaluate glare. pyradiance has them as Python functions, among them `falsecolor`, `evalglare` and `pvalue`. Bonsai's exporter stops at the picture.

## Common problems

**`TypeError: __init__(): incompatible function arguments`.** The pyradiance version problem above. Run the fix, then render again.

**`No active camera found in the scene`.** Make a camera the scene camera, or untick **Use Active Camera** and pick one.

**Everything is white.** Only styles with render settings can be mapped. Add them ([Chapter 42](index.md#render-styles)), click **Refresh IFC Materials**, and map again.

**The render fails after restarting Blender.** Click **Export Geometry for Simulation** first.

**The light looks wrong for the time.** The sky follows *Solar Analysis*. Check the place, date and time there.

Next: That completes Part 6 and the Foundations tier: you can now model, document, coordinate and hand over a small building. The Intermediate tier moves to the larger Rheinhafen Quarter, starting with its brief in [Chapter 43](../../part-7-a-larger-project/43-rheinhafen-quarter-brief.md).

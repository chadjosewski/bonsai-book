---
shots:
- id: 38-1-01
  file: ../images/38-1-01-solar-panel.png
  kind: ui
  status: recipe
  checkpoint: 38-services
  crop: properties
  wait: 5
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    for e in f.by_type("IfcSpace") + f.by_type("IfcAnnotation") + f.by_type("IfcGridAxis"):
        if (o := tool.Ifc.get_object(e)):
            o.hide_set(True)
    bpy.ops.mesh.primitive_plane_add(size=90, location=(9, 6, -0.01))
    ground = bpy.context.active_object
    ground.name = "Ground"
    ground.select_set(False)
    bpy.context.view_layer.objects.active = None
    sp = tool.Blender.get_solar_props()
    sp.coordinates = "49.0079, 8.4052"
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, space_data=area.spaces[0]):
        sp.year, sp.month, sp.day, sp.hour, sp.minute = 2026, 12, 21, 12, 0
        sp.shadow_mode = "SHADING"
        sp.display_sun_path = True
    C.tab("SERVICES")
    C.open_panels(["BIM_PT_tab_solar_analysis"], ["BIM_PT_tab_solar_analysis", "BIM_PT_solar"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_solar"])
    C.pscroll(-3000)
  teardown: |
    sp = tool.Blender.get_solar_props()
    sp["shadow_mode"] = 0
    sp["display_sun_path"] = False
    from bonsai.bim.module.light.decorator import SolarDecorator
    SolarDecorator.uninstall()
    s = bpy.context.scene
    s.render.engine = "BLENDER_EEVEE"
    s.display.shading.light = "STUDIO"
    s.display.shading.show_shadows = False
    s.display.shading.show_object_outline = False
    s.display.shadow_focus = 0.0
    s.view_settings.view_transform = "AgX"
    s.display.light_direction = (0.5773502588272095, 0.5773502588272095, 0.5773502588272095)
    for n in ("Ground", "SunPathCamera"):
        if (o := bpy.data.objects.get(n)):
            bpy.data.objects.remove(o)
    s.camera = None
    win, area, region = C.v3()
    area.spaces[0].shading.type = "SOLID"
    area.spaces[0].region_3d.view_perspective = "PERSP"
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 38-1-02
  file: ../images/38-1-02-winter-noon.png
  kind: ui
  status: recipe
  checkpoint: 38-services
  crop: &id001
  - 683
  - 77
  - 3171
  - 2015
  wait: 5
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    for e in f.by_type("IfcSpace") + f.by_type("IfcAnnotation") + f.by_type("IfcGridAxis"):
        if (o := tool.Ifc.get_object(e)):
            o.hide_set(True)
    bpy.ops.mesh.primitive_plane_add(size=90, location=(9, 6, -0.01))
    ground = bpy.context.active_object
    ground.name = "Ground"
    ground.select_set(False)
    bpy.context.view_layer.objects.active = None
    sp = tool.Blender.get_solar_props()
    sp.coordinates = "49.0079, 8.4052"
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, space_data=area.spaces[0]):
        sp.year, sp.month, sp.day, sp.hour, sp.minute = 2026, 12, 21, 12, 0
        sp.shadow_mode = "SHADING"
        sp.display_sun_path = True
    C.view((9, 4, 3), azimuth=200, elevation=35, distance=70, overlays=True)
    area.spaces[0].shading.type = "RENDERED"
  teardown: |
    sp = tool.Blender.get_solar_props()
    sp["shadow_mode"] = 0
    sp["display_sun_path"] = False
    from bonsai.bim.module.light.decorator import SolarDecorator
    SolarDecorator.uninstall()
    s = bpy.context.scene
    s.render.engine = "BLENDER_EEVEE"
    s.display.shading.light = "STUDIO"
    s.display.shading.show_shadows = False
    s.display.shading.show_object_outline = False
    s.display.shadow_focus = 0.0
    s.view_settings.view_transform = "AgX"
    s.display.light_direction = (0.5773502588272095, 0.5773502588272095, 0.5773502588272095)
    for n in ("Ground", "SunPathCamera"):
        if (o := bpy.data.objects.get(n)):
            bpy.data.objects.remove(o)
    s.camera = None
    win, area, region = C.v3()
    area.spaces[0].shading.type = "SOLID"
    area.spaces[0].region_3d.view_perspective = "PERSP"
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 38-1-03
  file: ../images/38-1-03-summer-noon.png
  kind: ui
  status: recipe
  checkpoint: 38-services
  crop: *id001
  wait: 5
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    for e in f.by_type("IfcSpace") + f.by_type("IfcAnnotation") + f.by_type("IfcGridAxis"):
        if (o := tool.Ifc.get_object(e)):
            o.hide_set(True)
    bpy.ops.mesh.primitive_plane_add(size=90, location=(9, 6, -0.01))
    ground = bpy.context.active_object
    ground.name = "Ground"
    ground.select_set(False)
    bpy.context.view_layer.objects.active = None
    sp = tool.Blender.get_solar_props()
    sp.coordinates = "49.0079, 8.4052"
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, space_data=area.spaces[0]):
        sp.year, sp.month, sp.day, sp.hour, sp.minute = 2026, 6, 21, 12, 0
        sp.shadow_mode = "SHADING"
        sp.display_sun_path = True
    C.view((9, 4, 3), azimuth=200, elevation=35, distance=70, overlays=True)
    area.spaces[0].shading.type = "RENDERED"
  teardown: |
    sp = tool.Blender.get_solar_props()
    sp["shadow_mode"] = 0
    sp["display_sun_path"] = False
    from bonsai.bim.module.light.decorator import SolarDecorator
    SolarDecorator.uninstall()
    s = bpy.context.scene
    s.render.engine = "BLENDER_EEVEE"
    s.display.shading.light = "STUDIO"
    s.display.shading.show_shadows = False
    s.display.shading.show_object_outline = False
    s.display.shadow_focus = 0.0
    s.view_settings.view_transform = "AgX"
    s.display.light_direction = (0.5773502588272095, 0.5773502588272095, 0.5773502588272095)
    for n in ("Ground", "SunPathCamera"):
        if (o := bpy.data.objects.get(n)):
            bpy.data.objects.remove(o)
    s.camera = None
    win, area, region = C.v3()
    area.spaces[0].shading.type = "SOLID"
    area.spaces[0].region_3d.view_perspective = "PERSP"
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 38-1-04
  file: ../images/38-1-04-view-from-sun.png
  kind: ui
  status: recipe
  checkpoint: 38-services
  crop: *id001
  wait: 5
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    for e in f.by_type("IfcSpace") + f.by_type("IfcAnnotation") + f.by_type("IfcGridAxis"):
        if (o := tool.Ifc.get_object(e)):
            o.hide_set(True)
    bpy.ops.mesh.primitive_plane_add(size=90, location=(9, 6, -0.01))
    ground = bpy.context.active_object
    ground.name = "Ground"
    ground.select_set(False)
    bpy.context.view_layer.objects.active = None
    sp = tool.Blender.get_solar_props()
    sp.coordinates = "49.0079, 8.4052"
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, space_data=area.spaces[0]):
        sp.year, sp.month, sp.day, sp.hour, sp.minute = 2026, 12, 21, 10, 0
        sp.shadow_mode = "SHADING"
        sp.display_sun_path = False
    with bpy.context.temp_override(window=win, area=area, region=region, space_data=area.spaces[0]):
        bpy.ops.bim.view_from_sun()
        area.spaces[0].region_3d.view_perspective = "CAMERA"
    area.spaces[0].shading.type = "RENDERED"
  teardown: |
    sp = tool.Blender.get_solar_props()
    sp["shadow_mode"] = 0
    sp["display_sun_path"] = False
    from bonsai.bim.module.light.decorator import SolarDecorator
    SolarDecorator.uninstall()
    s = bpy.context.scene
    s.render.engine = "BLENDER_EEVEE"
    s.display.shading.light = "STUDIO"
    s.display.shading.show_shadows = False
    s.display.shading.show_object_outline = False
    s.display.shadow_focus = 0.0
    s.view_settings.view_transform = "AgX"
    s.display.light_direction = (0.5773502588272095, 0.5773502588272095, 0.5773502588272095)
    for n in ("Ground", "SunPathCamera"):
        if (o := bpy.data.objects.get(n)):
            bpy.data.objects.remove(o)
    s.camera = None
    win, area, region = C.v3()
    area.spaces[0].shading.type = "SOLID"
    area.spaces[0].region_3d.view_perspective = "PERSP"
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [46 · Solar access and shadow studies](../../v1-5-part-06/046.md).


# 38.1 Solar access

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Where does the building's shadow fall at noon in midwinter? Which windows get sun on a March morning? A planning authority may ask the first; the services engineer sizing the shading and cooling wants the second. Bonsai's **Solar Analysis** panel places the sun correctly for any place, date and time, and shows the shadows in the Viewport.

This sub-chapter sets the sun for the reference building in Karlsruhe and compares a winter and a summer noon. Open [`38-services.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/38-services.ifc).

## Before you start: the Sun Position add-on

The panel works through Blender's **Sun Position** add-on, which isn't installed with Blender. In *Edit › Preferences › Get Extensions*, search for *Sun Position* and install it. Until it's enabled, the panel shows only *Enable 'Sun Position' Add-on To Continue*.

Shadows need something to fall on. The reference building has no terrain, so for a study add a plane as ground: *Add › Mesh › Plane*, scaled to 90 m, just under the ground floor. It's a Blender object, not part of the IFC model, and isn't saved in the IFC file.

## Set the place and time

Open *Services and Systems › Solar Analysis › Solar Access / Shadow*.

1. **The place.** If the project's site has a latitude and longitude, Bonsai lists it under **Sites**; the import arrow copies them in. The reference building's site has none, so type its position in **Coordinates**: `49.0079, 8.4052`, the point Chapter 12's map conversion places the building at. **Pick** opens Google Maps in your browser, if you'd rather find the place there and paste its coordinates.
2. **North.** **True North** is the angle from the model's Y axis to true north. The reference building's model has north straight up, so it stays at 0°. A project with a true north in its geometric context gets an import arrow here.
3. **The time.** Set **Year** 2026, month 12, **Date** 21, **Hour** 12, **Minute** 0: noon on the winter solstice. Bonsai works out the time zone from the place, *Europe/Berlin*, with the sunrise and sunset for the day.
4. **Shadows.** Click **Shaded**, and tick **Display Sun Path**.

![Screenshot 38-1-01 · Karlsruhe at noon on 21 December: sunrise at 08:17, sunset at 16:31](../images/38-1-01-solar-panel.png){ width="610" }

**Shaded** switches the Viewport to *Rendered* shading in Blender's Workbench engine, with the sun as the only light. It's quick and enough for an outdoor shadow study. **Rendered** uses Eevee and a real sun lamp, so glass lets light through, at the cost of speed.

## Winter and summer noon

![Screenshot 38-1-02 · Noon, 21 December: a shadow about 33 m long falls to the north](../images/38-1-02-winter-noon.png){ width="925" }

The blue lines are the sun path: each figure-of-eight loop (an analemma) shows where the sun is at one hour of the day through the year. The line from the building points at the sun now.

At noon in midwinter the sun is only about 17.5° above the horizon in Karlsruhe (90° − 49° latitude − 23.4° tilt of the Earth), so the 10 m building throws a shadow about 33 m long, due north. That describes noon on that day only. Earlier and later the sun is lower but also further east or west, so the shadow is longer but points north-west in the morning and north-east in the afternoon, and the building is only 18 m wide: a point north of it can see past its corners for part of the day. Whether a point is in shade *all day* needs the same check at several times, at least 09:00, 12:00 and 15:00 (local time, with north shown), and a real answer needs a sunlight-hours study ([below](#what-it-doesnt-do)).

Change the month to 6:

![Screenshot 38-1-03 · Noon, 21 June: the sun is 64° high, and the shadow about 5 m](../images/38-1-03-summer-noon.png){ width="925" }

Drag **Hour** to watch the shadow sweep round through the day. Each change moves the sun at once.

## Look from the sun

**View From Sun** puts a camera where the sun is and looks along its rays. Whatever you can see from there is in sunlight; whatever is hidden is in shade. It's the quickest way to answer "does this window get sun at 10 o'clock?"

![Screenshot 38-1-04 · From the sun at 10:00 on 21 December: the south and east faces are lit](../images/38-1-04-view-from-sun.png){ width="925" }

The camera is called *SunPathCamera*. It follows the sun as you change the time, as long as the Viewport is looking through it. Press ++numpad-0++ to leave and return to it.

## What it doesn't do

The panel shows shadows; it doesn't measure them. There's no figure for hours of sunlight on a window or square metres in shade, and nothing is written to the IFC model. For a sunlight-hours or daylight-factor study that a planning authority will rely on, export the model to an analysis tool, or run a Radiance simulation ([42.1](../42-visualization-in-cycles/1-radiance.md)). The date, time and place are Blender settings, saved in a `.blend` file only.

## Common problems

**The panel only says to enable Sun Position.** Install and enable the add-on, as above.

**No shadows on the ground.** There's no ground. Add a plane, or load the site's terrain.

**The shadows point the wrong way.** True north is wrong. Check the project's true north in *Project Overview › Geometry › Georeferencing* ([Chapter 12](../../part-2-project-setup/12-georeferencing.md)) and import it, or type it.

**The times are an hour out.** The time zone comes from the coordinates, with summer time applied for the date. Check that latitude and longitude aren't swapped: the panel reads them as typed.

**The Viewport stays rendered after the study.** Click **No Shadows**: it switches the Viewport back to *Solid*.

Next: [Chapter 39](../39-facility-management/index.md) hands the building over to its operators: asset data, COBie, and maintenance.

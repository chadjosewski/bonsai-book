---
shots:
- id: 05-1-01
  file: ../images/05-1-01-measuring.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop: &id001
  - 1100
  - 560
  - 2950
  - 1760
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import mathutils
    import ifcopenshell.util.element as E


    def hide(test):
        """Hide spaces, and every element for which test(element, container name) is true."""
        for e in tool.Ifc.get().by_type("IfcProduct"):
            o = tool.Ifc.get_object(e)
            if not o or not (e.is_a("IfcElement") or e.is_a("IfcSpace")):
                continue
            c = E.get_container(e)
            if e.is_a("IfcSpace") or test(e, c.Name if c else ""):
                o.hide_set(True)


    C.restore_panels()
    C.properties_width(610)
    hide(lambda e, c: c != "Ground Floor")
    C.view((9, 4, 3.78), azimuth=-15, elevation=55, distance=22, overlays=True)
    from bpy_extras.view3d_utils import location_3d_to_region_2d
    tool.Project.get_measure_tool_settings().measurement_type = "SINGLE"
    sp = tool.Snap.get_snap_props()   # corners only, as the text suggests for measuring corner to corner
    sp.edge = sp.edge_center = sp.edge_intersection = sp.face = False
    sp.vertex = True
    bpy.context.preferences.view.show_tooltips = False
    POINTS = [(0, 0, 3.78), (18, 0, 3.78)]
    STOP = 1


    def screen(p):
        win, area, region = C.v3()
        v = location_3d_to_region_2d(region, area.spaces[0].region_3d, mathutils.Vector(p))
        return int(region.x + v.x), int(region.y + v.y)


    def hover(p):
        # End a few pixels inside the corner, off its edges: on an edge, Bonsai can prefer the edge to the
        # corner's vertex, as it does for a real pointer (press M to cycle).
        win = C._ws()[0]
        x, y = screen(p)
        cx, cy = screen((9, 6, 3.78))   # toward the middle of the building, onto the wall top
        n = max(1.0, ((cx - x) ** 2 + (cy - y) ** 2) ** 0.5)
        dx, dy = round(3 * (cx - x) / n), round(3 * (cy - y) / n)
        for i in range(8, -1, -1):
            win.event_simulate(type="MOUSEMOVE", value="NOTHING", x=x + dx + 4 * i, y=y + dy + 4 * i)
        return x + dx, y + dy


    def click(p):
        win = C._ws()[0]
        x, y = hover(p)
        win.event_simulate(type="LEFTMOUSE", value="PRESS", x=x, y=y)
        win.event_simulate(type="LEFTMOUSE", value="RELEASE", x=x, y=y)


    def start():
        win, area, region = C.v3()
        x, y = screen(POINTS[0])
        win.event_simulate(type="MOUSEMOVE", value="NOTHING", x=x + 60, y=y + 60)
        with bpy.context.temp_override(window=win, area=area, region=region):
            bpy.ops.bim.measure_tool("INVOKE_DEFAULT", measure_type="SINGLE")


    steps = [start] + [lambda p=p: click(p) for p in POINTS[:STOP]]
    if STOP < len(POINTS):
        steps.append(lambda: hover(POINTS[STOP]))
    elif "SINGLE" != "SINGLE":
        def finish():
            win = C._ws()[0]
            win.event_simulate(type="RET", value="PRESS")
            win.event_simulate(type="RET", value="RELEASE")
        steps.append(finish)
    for n, step in enumerate(steps):
        bpy.app.timers.register(lambda s=step: (s(), None)[1], first_interval=0.4 + 0.5 * n)
  teardown: |
    win = C._ws()[0]
    win.event_simulate(type="ESC", value="PRESS")
    win.event_simulate(type="ESC", value="RELEASE")
    tool.Model.get_polyline_props().measurement_polyline.clear()
    from bonsai.bim.module.project.decorator import MeasureDecorator
    MeasureDecorator.uninstall()
    sp = tool.Snap.get_snap_props()
    sp.vertex = sp.edge = sp.edge_center = sp.edge_intersection = sp.face = True
    C.close_popups()
- id: 05-1-02
  file: ../images/05-1-02-measure-status-bar.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop:
  - 0
  - 2016
  - 2420
  - 2054
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import mathutils
    import ifcopenshell.util.element as E


    def hide(test):
        """Hide spaces, and every element for which test(element, container name) is true."""
        for e in tool.Ifc.get().by_type("IfcProduct"):
            o = tool.Ifc.get_object(e)
            if not o or not (e.is_a("IfcElement") or e.is_a("IfcSpace")):
                continue
            c = E.get_container(e)
            if e.is_a("IfcSpace") or test(e, c.Name if c else ""):
                o.hide_set(True)


    C.restore_panels()
    C.properties_width(610)
    hide(lambda e, c: c != "Ground Floor")
    C.view((9, 4, 3.78), azimuth=-15, elevation=55, distance=22, overlays=True)
    from bpy_extras.view3d_utils import location_3d_to_region_2d
    tool.Project.get_measure_tool_settings().measurement_type = "SINGLE"
    sp = tool.Snap.get_snap_props()   # corners only, as the text suggests for measuring corner to corner
    sp.edge = sp.edge_center = sp.edge_intersection = sp.face = False
    sp.vertex = True
    bpy.context.preferences.view.show_tooltips = False
    POINTS = [(0, 0, 3.78), (18, 0, 3.78)]
    STOP = 1


    def screen(p):
        win, area, region = C.v3()
        v = location_3d_to_region_2d(region, area.spaces[0].region_3d, mathutils.Vector(p))
        return int(region.x + v.x), int(region.y + v.y)


    def hover(p):
        # End a few pixels inside the corner, off its edges: on an edge, Bonsai can prefer the edge to the
        # corner's vertex, as it does for a real pointer (press M to cycle).
        win = C._ws()[0]
        x, y = screen(p)
        cx, cy = screen((9, 6, 3.78))   # toward the middle of the building, onto the wall top
        n = max(1.0, ((cx - x) ** 2 + (cy - y) ** 2) ** 0.5)
        dx, dy = round(3 * (cx - x) / n), round(3 * (cy - y) / n)
        for i in range(8, -1, -1):
            win.event_simulate(type="MOUSEMOVE", value="NOTHING", x=x + dx + 4 * i, y=y + dy + 4 * i)
        return x + dx, y + dy


    def click(p):
        win = C._ws()[0]
        x, y = hover(p)
        win.event_simulate(type="LEFTMOUSE", value="PRESS", x=x, y=y)
        win.event_simulate(type="LEFTMOUSE", value="RELEASE", x=x, y=y)


    def start():
        win, area, region = C.v3()
        x, y = screen(POINTS[0])
        win.event_simulate(type="MOUSEMOVE", value="NOTHING", x=x + 60, y=y + 60)
        with bpy.context.temp_override(window=win, area=area, region=region):
            bpy.ops.bim.measure_tool("INVOKE_DEFAULT", measure_type="SINGLE")


    steps = [start] + [lambda p=p: click(p) for p in POINTS[:STOP]]
    if STOP < len(POINTS):
        steps.append(lambda: hover(POINTS[STOP]))
    elif "SINGLE" != "SINGLE":
        def finish():
            win = C._ws()[0]
            win.event_simulate(type="RET", value="PRESS")
            win.event_simulate(type="RET", value="RELEASE")
        steps.append(finish)
    for n, step in enumerate(steps):
        bpy.app.timers.register(lambda s=step: (s(), None)[1], first_interval=0.4 + 0.5 * n)
  teardown: |
    win = C._ws()[0]
    win.event_simulate(type="ESC", value="PRESS")
    win.event_simulate(type="ESC", value="RELEASE")
    tool.Model.get_polyline_props().measurement_polyline.clear()
    from bonsai.bim.module.project.decorator import MeasureDecorator
    MeasureDecorator.uninstall()
    sp = tool.Snap.get_snap_props()
    sp.vertex = sp.edge = sp.edge_center = sp.edge_intersection = sp.face = True
    C.close_popups()
- id: 05-1-03
  file: ../images/05-1-03-polyline-measurement.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop: *id001
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import mathutils
    import ifcopenshell.util.element as E


    def hide(test):
        """Hide spaces, and every element for which test(element, container name) is true."""
        for e in tool.Ifc.get().by_type("IfcProduct"):
            o = tool.Ifc.get_object(e)
            if not o or not (e.is_a("IfcElement") or e.is_a("IfcSpace")):
                continue
            c = E.get_container(e)
            if e.is_a("IfcSpace") or test(e, c.Name if c else ""):
                o.hide_set(True)


    C.restore_panels()
    C.properties_width(610)
    hide(lambda e, c: c != "Ground Floor")
    C.view((9, 4, 3.78), azimuth=-15, elevation=55, distance=22, overlays=True)
    from bpy_extras.view3d_utils import location_3d_to_region_2d
    tool.Project.get_measure_tool_settings().measurement_type = "POLYLINE"
    sp = tool.Snap.get_snap_props()   # corners only, as the text suggests for measuring corner to corner
    sp.edge = sp.edge_center = sp.edge_intersection = sp.face = False
    sp.vertex = True
    bpy.context.preferences.view.show_tooltips = False
    POINTS = [(0, 0, 3.78), (18, 0, 3.78), (18, 12, 3.78)]
    STOP = 3


    def screen(p):
        win, area, region = C.v3()
        v = location_3d_to_region_2d(region, area.spaces[0].region_3d, mathutils.Vector(p))
        return int(region.x + v.x), int(region.y + v.y)


    def hover(p):
        # End a few pixels inside the corner, off its edges: on an edge, Bonsai can prefer the edge to the
        # corner's vertex, as it does for a real pointer (press M to cycle).
        win = C._ws()[0]
        x, y = screen(p)
        cx, cy = screen((9, 6, 3.78))   # toward the middle of the building, onto the wall top
        n = max(1.0, ((cx - x) ** 2 + (cy - y) ** 2) ** 0.5)
        dx, dy = round(3 * (cx - x) / n), round(3 * (cy - y) / n)
        for i in range(8, -1, -1):
            win.event_simulate(type="MOUSEMOVE", value="NOTHING", x=x + dx + 4 * i, y=y + dy + 4 * i)
        return x + dx, y + dy


    def click(p):
        win = C._ws()[0]
        x, y = hover(p)
        win.event_simulate(type="LEFTMOUSE", value="PRESS", x=x, y=y)
        win.event_simulate(type="LEFTMOUSE", value="RELEASE", x=x, y=y)


    def start():
        win, area, region = C.v3()
        x, y = screen(POINTS[0])
        win.event_simulate(type="MOUSEMOVE", value="NOTHING", x=x + 60, y=y + 60)
        with bpy.context.temp_override(window=win, area=area, region=region):
            bpy.ops.bim.measure_tool("INVOKE_DEFAULT", measure_type="POLYLINE")


    steps = [start] + [lambda p=p: click(p) for p in POINTS[:STOP]]
    if STOP < len(POINTS):
        steps.append(lambda: hover(POINTS[STOP]))
    elif "POLYLINE" != "SINGLE":
        def finish():
            win = C._ws()[0]
            win.event_simulate(type="RET", value="PRESS")
            win.event_simulate(type="RET", value="RELEASE")
        steps.append(finish)
    for n, step in enumerate(steps):
        bpy.app.timers.register(lambda s=step: (s(), None)[1], first_interval=0.4 + 0.5 * n)
  teardown: |
    win = C._ws()[0]
    win.event_simulate(type="ESC", value="PRESS")
    win.event_simulate(type="ESC", value="RELEASE")
    tool.Model.get_polyline_props().measurement_polyline.clear()
    from bonsai.bim.module.project.decorator import MeasureDecorator
    MeasureDecorator.uninstall()
    sp = tool.Snap.get_snap_props()
    sp.vertex = sp.edge = sp.edge_center = sp.edge_intersection = sp.face = True
    C.close_popups()
- id: 05-1-04
  file: ../images/05-1-04-wall-axis.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop:
  - 1100
  - 340
  - 2950
  - 1720
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import mathutils
    import ifcopenshell.util.element as E


    def hide(test):
        """Hide spaces, and every element for which test(element, container name) is true."""
        for e in tool.Ifc.get().by_type("IfcProduct"):
            o = tool.Ifc.get_object(e)
            if not o or not (e.is_a("IfcElement") or e.is_a("IfcSpace")):
                continue
            c = E.get_container(e)
            if e.is_a("IfcSpace") or test(e, c.Name if c else ""):
                o.hide_set(True)


    C.restore_panels()
    C.properties_width(610)
    hide(lambda e, c: c != "Ground Floor")
    walls = [tool.Ifc.get_object(e) for e in tool.Ifc.get().by_type("IfcWall")
             if (c := E.get_container(e)) and c.Name == "Ground Floor"]
    slab = next(tool.Ifc.get_object(e) for e in tool.Ifc.get().by_type("IfcSlab")
                if (c := E.get_container(e)) and c.Name == "Ground Floor")
    for o in walls:
        o.select_set(True)
    bpy.context.view_layer.objects.active = walls[0]
    p = tool.Model.get_model_props()
    p.show_wall_axis = True
    C.view((9, 6, 0), azimuth=-15, elevation=62, distance=24, overlays=True)
  teardown: |
    p = tool.Model.get_model_props()
    p.show_wall_axis = False
    p.show_slab_direction = False
- id: 05-1-05
  file: ../images/05-1-05-bounding-box-dimensions.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop:
  - 1200
  - 480
  - 2650
  - 1620
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import mathutils
    import ifcopenshell.util.element as E


    def hide(test):
        """Hide spaces, and every element for which test(element, container name) is true."""
        for e in tool.Ifc.get().by_type("IfcProduct"):
            o = tool.Ifc.get_object(e)
            if not o or not (e.is_a("IfcElement") or e.is_a("IfcSpace")):
                continue
            c = E.get_container(e)
            if e.is_a("IfcSpace") or test(e, c.Name if c else ""):
                o.hide_set(True)


    C.restore_panels()
    C.properties_width(610)
    hide(lambda e, c: c != "Ground Floor")
    hide(lambda e, c: e.is_a("IfcBeam") or e.is_a("IfcColumn"))
    o = tool.Ifc.get_object(tool.Ifc.get().by_type("IfcStairFlight")[0])
    C.select(o)
    tool.Model.get_model_props().show_bounding_box = True
    C.view((14.3, 11, 1.8), azimuth=-25, elevation=25, distance=10, overlays=True)
  teardown: |
    tool.Model.get_model_props().show_bounding_box = False
- id: 05-1-06
  file: ../images/05-1-06-item-mode.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop:
  - 1200
  - 480
  - 2650
  - 1620
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import mathutils
    import ifcopenshell.util.element as E


    def hide(test):
        """Hide spaces, and every element for which test(element, container name) is true."""
        for e in tool.Ifc.get().by_type("IfcProduct"):
            o = tool.Ifc.get_object(e)
            if not o or not (e.is_a("IfcElement") or e.is_a("IfcSpace")):
                continue
            c = E.get_container(e)
            if e.is_a("IfcSpace") or test(e, c.Name if c else ""):
                o.hide_set(True)


    C.restore_panels()
    C.properties_width(610)
    hide(lambda e, c: c != "Ground Floor")
    hide(lambda e, c: e.is_a("IfcBeam") or e.is_a("IfcColumn"))
    o = C.obj("IfcStairFlight"); C.select(o)
    vs = [o.matrix_world @ mathutils.Vector(v) for v in o.bound_box]
    centre = sum(vs, mathutils.Vector()) / 8
    from bonsai.bim.module.geometry.data import ViewportData
    ViewportData.is_loaded = False
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, active_object=o, object=o, selected_objects=[o]):
        bpy.ops.bim.import_representation_items()
    gp = tool.Geometry.get_geometry_props()
    items = [i.obj for i in gp.item_objs if i.obj]
    for i in items[:1]:
        C.select(i)
    print("items", len(items))
    C.view(tuple(centre), azimuth=-25, elevation=25, distance=10, overlays=True)
  teardown: |
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        tool.Geometry.get_geometry_props().mode = "OBJECT"
    from bonsai.bim.module.geometry.data import ViewportData
    ViewportData.is_loaded = False
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [8 · The workspace, snapping and CAD navigation](../../v1-5-part-01/008.md).


# 5.1 Snapping and viewport aids

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Chapter 5 named the snap settings, decorators and modes that Bonsai adds to the Viewport. This sub-chapter shows how to use them. You'll measure the reference building corner to corner, see how Bonsai picks what to snap to and how to steer it, switch on the decorators that draw extra information over the model, and look at an element in IFC Item Mode.

Nothing here changes the model. Open the reference building at any checkpoint from Chapter 19 on, for example [`21-spaces.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/21-spaces.ifc) from Chapter 21, and close it without saving when you're done. The screenshots show only the ground floor: hide the upper storeys in the Outliner if you want the same view.

## Two kinds of snapping

Blender and Bonsai each have their own snapping, and they don't affect each other:

| | Blender's snapping | Bonsai's snapping |
| --- | --- | --- |
| Used by | Moving, rotating and scaling with ++g++, ++r++ and the gizmos ([Chapter 6](../06-blender-for-cad-users.md#snapping)) | Bonsai's drawing tools: walls, slabs and profiles drawn as polylines, the Measure tool, and placing elements |
| Turned on with | The magnet in the Viewport header, or ++shift+tab++ | Always on while one of those tools runs |
| Set in | The **Snapping** drop-down: *Snap Base*, *Snap Target* and the rest | The same drop-down, in the **Bonsai Snap Target** section at the bottom |

So the magnet doesn't switch Bonsai's snapping off, and Blender's snap targets don't change what Bonsai's tools snap to.

## What Bonsai snaps to

Open the **Snapping** drop-down beside the magnet and scroll to **Bonsai Snap Target** ([Chapter 5](index.md#the-viewport-header)):

- **Vertex**, **Edge**, **Edge Center** (the middle of an edge), **Edge Intersection** (where two edges cross, even if they don't meet at a vertex) and **Face**. All are on by default.
- **Bonsai Target Selection** says what to snap against: **Object** (the model), **Polyline** (the line you're drawing, so you can close back onto it) and **Measure** (the lines of a measurement). All are on by default.
- **Use GPU Snapping** works out the snap points on the graphics card. Try it if snapping feels slow in a large model.

As you move the pointer, Bonsai looks for every kind of point near it and takes the closest, with a bias: a vertex wins over an edge midpoint, which wins over an edge intersection, which wins over an edge or a face, unless the pointer is clearly closer to the other. How strong the bias is depends on how far you're zoomed out. A small square marks the point it has chosen, and the status bar names its type after *Snap:*.

Two habits make snapping predictable:

- **Turn off what you don't want.** To measure corner to corner, leave only **Vertex** on. Turn the others back on afterwards, because the drawing tools need them.
- **Press ++m++ to cycle.** When the pointer is over several candidates, ++m++ (**Modify Snap Point**) steps through them without moving the pointer.

## Measure a distance

The **Measure** tool belongs to the **Explore** tool in the toolbar ([Chapter 5](index.md#the-toolbar)). It uses Bonsai's snapping, and it never changes the model.

1. In the **Bonsai Snap Target** section, turn off everything except **Vertex**.
2. Choose the **Explore** tool from the toolbar. Its header shows **Measure Tool** with four buttons beside it. Click the first, **Single**: one distance between two points.
3. Move the pointer over the Viewport and press ++shift+m++.
4. Move to the top outside corner where the south and west walls meet, at the front left of the building. A square appears on the corner. Click.
5. Move along the top of the south wall to its other end. The line follows the pointer, with its length and angle beside it, and the coordinates of the snapped point.

![Screenshot 05-1-01 · Measuring along the top of the south wall: 18.000 m from corner to corner](../images/05-1-01-measuring.png){ width="925" }

The status bar lists the keys you can use while measuring, and on the right, the axis, plane and snap in use:

![Screenshot 05-1-02 · The Measure tool's keys in the status bar](../images/05-1-02-measure-status-bar.png)

6. Click on the corner. In **Single** mode the measurement ends at the second point. It stays on screen, labelled, until you clear it.

To clear a measurement, click the **X** beside the four buttons, or press ++e++ while measuring.

### Measure a path, or an area

The other three buttons:

| Button | Measures | How it ends |
| --- | --- | --- |
| **Polyline** | A chain of points, with each segment's length and the angle between them | ++enter++ or right-click |
| **Polyline Area** | The area inside a chain of points, closed back to the first | ++enter++ or right-click; ++c++ closes the chain first |
| **Face Area** | The area of the face under the pointer | Click the face |

Try **Polyline**: click the same two corners, then the top of the north-east corner, and press ++enter++. Each segment keeps its label, and the angle at the corner is shown:

![Screenshot 05-1-03 · A polyline measurement: 18 m along the south wall, then 12 m along the east wall](../images/05-1-03-polyline-measurement.png){ width="925" }

### Steer the line while you measure or draw

These keys work in the Measure tool and in every tool that draws a polyline: walls, slabs and profiles ([Chapter 14](../../part-3-building-elements/14-walls/index.md)).

| Key | What it does |
| --- | --- |
| ++x++, ++y++, ++z++ | Locks the next segment to that axis. Press the key again to unlock. The Wall and Slab tools have ++x++ and ++y++ only |
| ++shift+x++, ++shift+y++, ++shift+z++ | Draws on the plane at right angles to that axis, through the last point: ++shift+z++ for a horizontal plane at that height, ++shift+x++ or ++shift+y++ for a vertical one. In the Measure tool and when drawing a profile only |
| ++a++ | **Angle Lock**: locks the segment to its current direction, rounded to Blender's rotation snap increment (5° unless you've changed it under *Snapping › Rotation Increment*) |
| ++shift++ + mouse wheel | Turns the locked direction by one increment |
| ++d++, then a number | Types the distance. ++tab++ moves to the angle, and on to **X** and **Y** |
| ++m++ | Cycles between the snap candidates |
| ++backspace++ | Removes the last point |
| ++c++ | Closes the polyline back to its first point |
| ++esc++ | Cancels |

While you're typing a value, the pointer doesn't move the line. ++enter++ accepts the value.

## Decorators

Decorators are drawings Bonsai puts over the model to show things that aren't geometry: where a wall's axis is, which way a slab is set out, how big something is. Turn them on in the **Overlays** drop-down (the arrow beside the overlay button in the header), in the **Bonsai Decorators** section at the bottom. The section is there in Object Mode only, and the decorators draw only while overlays are on.

### Wall axis

1. In **Bonsai Decorators**, tick **Wall Axis**.
2. Select the ground-floor walls: click one in the Viewport, then ++shift++-click the others.

Each selected wall now shows its axis, the line the wall is drawn from, as a line at its base with a dot at each end. A wall's layers are set out from this line, so it tells you which way a wall would grow if you made it thicker, and where its ends meet the next wall's.

![Screenshot 05-1-04 · Wall Axis on, with the four ground-floor walls selected](../images/05-1-04-wall-axis.png){ width="925" }

### The others

| Decorator | Draws | Select |
| --- | --- | --- |
| **Georeference**, with **Size** | The project's coordinate axes and north at the origin ([Chapter 12](../../part-2-project-setup/12-georeferencing.md)) | Nothing |
| **Aggregate** | An outline around the assembly the selected element belongs to ([Chapter 10.1](../../part-2-project-setup/10-spatial-structure/1-assemblies-and-nesting.md)) | A part of an assembly |
| **Nest** | The same for the element a selected one is nested in | A nested element |
| **Slab Direction** | An arrow at the slab's or roof's origin, along its local Y axis | One slab or roof, as the active object |
| **Element Paths** | Starting from the selection, the walls joined to it, wall to wall, or the duct and pipe segments connected through their fittings | A wall, or a segment |
| **System Decorations** | The flow direction and connections of distribution systems ([Chapter 38](../../part-6-model-to-site/38-services-and-systems/index.md)) | Nothing |
| **Bounding Box Dimensions** | The width, depth and height of the box around the selection, below | Any elements |
| **Cut Decorator**, **Fill Cut Decorator** | While a drawing is active, where its cut plane passes through elements, outlined and filled ([Chapter 29](../../part-5-documentation/29-drawings-and-views/index.md)). On by default | Nothing |
| **Enable Clipping**, **Show Caps** | The clip box switches ([Chapter 7.1](../07-exploring-a-model/1-clip-boxes-and-section-cutaways.md)), greyed out until there's a clip box | Nothing |

### How big is it?

1. Tick **Bounding Box Dimensions**.
2. Select the stair flight.

Bonsai draws the box around it and labels its length, width and height along the X, Y and Z axes: **Dx** 6.511 m, **Dy** 1.200 m and **Dz** 4.250 m for the KMU flight. With several elements selected, it measures the box around all of them. It's the quickest way to check an overall size without measuring.

![Screenshot 05-1-05 · Bounding Box Dimensions on the stair flight](../images/05-1-05-bounding-box-dimensions.png){ width="725" }

Turn the decorators off again when you're done: they're drawn on every redraw, and in a large model several at once slow the Viewport down.

## A first look at IFC Item Mode

An element's shape in IFC is made of one or more *representation items*: an extrusion, a set of faces, a boolean cut. IFC Item Mode shows them as separate objects, so you can see what an element is built from.

1. Select the stair flight.
2. Press ++tab++ with the pointer over the Viewport, or choose **IFC Item Mode** in the drop-down on the right of the header.

The flight is hidden and its items appear in its place. The KMU flight is a single item, a set of faces (`IfcPolygonalFaceSet`), shown selected here:

![Screenshot 05-1-06 · The stair flight in IFC Item Mode: one item, a polygonal face set](../images/05-1-06-item-mode.png){ width="725" }

3. Press ++tab++ again to edit the selected item, or ++esc++ to go back to IFC Object Mode.

Item Mode is where you add a boolean cut or another piece to an element's shape. [Chapter 22.2](../../part-3-building-elements/22-custom-elements/2-booleans-and-representation-items.md) does that.

## Common problems

**The line jumps to the wrong point.** Several candidates are close together. Press ++m++ to cycle, zoom in, or turn off the snap types you don't need.

**Nothing snaps.** The thing you're aiming at is hidden, or **Object** is off under *Bonsai Target Selection*.

**A measurement is a few millimetres off a round number.** It snapped to an edge or a face near the corner, not to the corner itself. Turn off **Edge** and **Face**, or press ++m++ until *Snap:* in the status bar says *Vertex*.

**A decorator draws nothing.** It needs the right selection (see the table), Object Mode, and overlays on.

**++tab++ does nothing.** The pointer isn't over the Viewport, or nothing IFC is selected.

Next: [Blender essentials for CAD users](../06-blender-for-cad-users.md).

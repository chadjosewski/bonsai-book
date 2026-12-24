---
shots:
- id: 14-1-00
  file: ../images/14-1-00-what-unjoin-disconnects.svg
  kind: diagram
  status: manual
- id: 14-1-01
  file: ../images/14-1-01-joined-corner.png
  kind: ui
  status: recipe
  checkpoint: 14-walls
  crop: &id001
  - 683
  - 77
  - 3171
  - 2015
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E, ifcopenshell.util.placement as P
    import bonsai.core.spatial
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    ground = next(s for s in f.by_type("IfcBuildingStorey") if s.Name == "Ground Floor")
    bonsai.core.spatial.set_default_container(tool.Spatial, container=ground)
    for e in f.by_type("IfcElement"):
        o = tool.Ifc.get_object(e)
        if o and E.get_container(e) != ground:
            o.hide_set(True)
    def wall_at(x, y):
        for e in f.by_type("IfcWall"):
            m = P.get_local_placement(e.ObjectPlacement)
            if E.get_container(e) == ground and abs(m[0][3] - x) < 0.01 and abs(m[1][3] - y) < 0.01:
                return tool.Ifc.get_object(e)
    south, east, west = wall_at(0, 0), wall_at(18, 0), wall_at(0, 12)
    def pick(*objs):
        for o in bpy.context.selected_objects:
            o.select_set(False)
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[-1] if objs else None
    pick(south, east)
    C.view((17.3, 0.7, 2.5), azimuth=40, elevation=50, distance=9, overlays=True)
  teardown: |
    from bonsai.bim.module.model import wall as W
    p = W._wall_fillet_props(bpy.context)
    if p is not None and p.is_active:
        bpy.ops.bim.cancel_wall_fillet_preview()
    for o in bpy.context.view_layer.objects:
        if (e := tool.Ifc.get_entity(o)) and e.is_a("IfcWall") and tool.Model.get_wall_props(o).is_editing:
            C.select(o)
            bpy.ops.bim.cancel_editing_wall()
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 14-1-02
  file: ../images/14-1-02-unjoined-corner.png
  kind: ui
  status: recipe
  checkpoint: 14-walls
  crop: *id001
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E, ifcopenshell.util.placement as P
    import bonsai.core.spatial
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    ground = next(s for s in f.by_type("IfcBuildingStorey") if s.Name == "Ground Floor")
    bonsai.core.spatial.set_default_container(tool.Spatial, container=ground)
    for e in f.by_type("IfcElement"):
        o = tool.Ifc.get_object(e)
        if o and E.get_container(e) != ground:
            o.hide_set(True)
    def wall_at(x, y):
        for e in f.by_type("IfcWall"):
            m = P.get_local_placement(e.ObjectPlacement)
            if E.get_container(e) == ground and abs(m[0][3] - x) < 0.01 and abs(m[1][3] - y) < 0.01:
                return tool.Ifc.get_object(e)
    south, east, west = wall_at(0, 0), wall_at(18, 0), wall_at(0, 12)
    def pick(*objs):
        for o in bpy.context.selected_objects:
            o.select_set(False)
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[-1] if objs else None
    pick(south, east)
    bpy.ops.bim.unjoin_walls()
    C.view((17.3, 0.7, 2.5), azimuth=40, elevation=50, distance=9, overlays=True)
  teardown: |
    from bonsai.bim.module.model import wall as W
    p = W._wall_fillet_props(bpy.context)
    if p is not None and p.is_active:
        bpy.ops.bim.cancel_wall_fillet_preview()
    for o in bpy.context.view_layer.objects:
        if (e := tool.Ifc.get_entity(o)) and e.is_a("IfcWall") and tool.Model.get_wall_props(o).is_editing:
            C.select(o)
            bpy.ops.bim.cancel_editing_wall()
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 14-1-03
  file: ../images/14-1-03-tee-before.png
  kind: ui
  status: recipe
  checkpoint: 14-walls
  crop: *id001
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E, ifcopenshell.util.placement as P
    import bonsai.core.spatial
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    ground = next(s for s in f.by_type("IfcBuildingStorey") if s.Name == "Ground Floor")
    bonsai.core.spatial.set_default_container(tool.Spatial, container=ground)
    for e in f.by_type("IfcElement"):
        o = tool.Ifc.get_object(e)
        if o and E.get_container(e) != ground:
            o.hide_set(True)
    def wall_at(x, y):
        for e in f.by_type("IfcWall"):
            m = P.get_local_placement(e.ObjectPlacement)
            if E.get_container(e) == ground and abs(m[0][3] - x) < 0.01 and abs(m[1][3] - y) < 0.01:
                return tool.Ifc.get_object(e)
    south, east, west = wall_at(0, 0), wall_at(18, 0), wall_at(0, 12)
    def pick(*objs):
        for o in bpy.context.selected_objects:
            o.select_set(False)
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[-1] if objs else None
    from mathutils import Vector
    import ifcopenshell.util.representation as R
    from bonsai.bim.module.model.wall import DumbWallGenerator
    wt = next(t for t in f.by_type("IfcWallType") if t.Name == "WAL200")
    g = DumbWallGenerator(wt)
    g.file, g.layers = f, tool.Model.get_material_layer_parameters(wt)
    g.body_context = R.get_context(f, "Model", "Body", "MODEL_VIEW")
    g.axis_context = R.get_context(f, "Plan", "Axis", "GRAPH_VIEW")
    g.container, g.container_obj = ground, tool.Ifc.get_object(ground)
    g.width, g.height, g.x_angle = g.layers["thickness"], 4.0, 0
    inner = g.create_wall_from_2_points((Vector((9, 1.5, 0)), Vector((9, 8, 0))))["obj"]
    pick(inner, south)
    C.view((9, 1.5, 1.0), azimuth=200, elevation=50, distance=15, overlays=True)
  teardown: |
    from bonsai.bim.module.model import wall as W
    p = W._wall_fillet_props(bpy.context)
    if p is not None and p.is_active:
        bpy.ops.bim.cancel_wall_fillet_preview()
    for o in bpy.context.view_layer.objects:
        if (e := tool.Ifc.get_entity(o)) and e.is_a("IfcWall") and tool.Model.get_wall_props(o).is_editing:
            C.select(o)
            bpy.ops.bim.cancel_editing_wall()
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 14-1-04
  file: ../images/14-1-04-tee-after.png
  kind: ui
  status: recipe
  checkpoint: 14-walls
  crop: *id001
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E, ifcopenshell.util.placement as P
    import bonsai.core.spatial
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    ground = next(s for s in f.by_type("IfcBuildingStorey") if s.Name == "Ground Floor")
    bonsai.core.spatial.set_default_container(tool.Spatial, container=ground)
    for e in f.by_type("IfcElement"):
        o = tool.Ifc.get_object(e)
        if o and E.get_container(e) != ground:
            o.hide_set(True)
    def wall_at(x, y):
        for e in f.by_type("IfcWall"):
            m = P.get_local_placement(e.ObjectPlacement)
            if E.get_container(e) == ground and abs(m[0][3] - x) < 0.01 and abs(m[1][3] - y) < 0.01:
                return tool.Ifc.get_object(e)
    south, east, west = wall_at(0, 0), wall_at(18, 0), wall_at(0, 12)
    def pick(*objs):
        for o in bpy.context.selected_objects:
            o.select_set(False)
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[-1] if objs else None
    from mathutils import Vector
    import ifcopenshell.util.representation as R
    from bonsai.bim.module.model.wall import DumbWallGenerator
    wt = next(t for t in f.by_type("IfcWallType") if t.Name == "WAL200")
    g = DumbWallGenerator(wt)
    g.file, g.layers = f, tool.Model.get_material_layer_parameters(wt)
    g.body_context = R.get_context(f, "Model", "Body", "MODEL_VIEW")
    g.axis_context = R.get_context(f, "Plan", "Axis", "GRAPH_VIEW")
    g.container, g.container_obj = ground, tool.Ifc.get_object(ground)
    g.width, g.height, g.x_angle = g.layers["thickness"], 4.0, 0
    inner = g.create_wall_from_2_points((Vector((9, 1.5, 0)), Vector((9, 8, 0))))["obj"]
    pick(inner, south)
    bpy.ops.bim.extend_walls_to_wall()
    pick(inner)
    C.view((9, 1.5, 1.0), azimuth=200, elevation=50, distance=15, overlays=True)
  teardown: |
    from bonsai.bim.module.model import wall as W
    p = W._wall_fillet_props(bpy.context)
    if p is not None and p.is_active:
        bpy.ops.bim.cancel_wall_fillet_preview()
    for o in bpy.context.view_layer.objects:
        if (e := tool.Ifc.get_entity(o)) and e.is_a("IfcWall") and tool.Model.get_wall_props(o).is_editing:
            C.select(o)
            bpy.ops.bim.cancel_editing_wall()
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 14-1-05
  file: ../images/14-1-05-connections-panel.png
  kind: ui
  status: recipe
  checkpoint: 14-walls
  crop: properties
  wait: 3
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E, ifcopenshell.util.placement as P
    import bonsai.core.spatial
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    ground = next(s for s in f.by_type("IfcBuildingStorey") if s.Name == "Ground Floor")
    bonsai.core.spatial.set_default_container(tool.Spatial, container=ground)
    for e in f.by_type("IfcElement"):
        o = tool.Ifc.get_object(e)
        if o and E.get_container(e) != ground:
            o.hide_set(True)
    def wall_at(x, y):
        for e in f.by_type("IfcWall"):
            m = P.get_local_placement(e.ObjectPlacement)
            if E.get_container(e) == ground and abs(m[0][3] - x) < 0.01 and abs(m[1][3] - y) < 0.01:
                return tool.Ifc.get_object(e)
    south, east, west = wall_at(0, 0), wall_at(18, 0), wall_at(0, 12)
    def pick(*objs):
        for o in bpy.context.selected_objects:
            o.select_set(False)
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[-1] if objs else None
    from mathutils import Vector
    import ifcopenshell.util.representation as R
    from bonsai.bim.module.model.wall import DumbWallGenerator
    wt = next(t for t in f.by_type("IfcWallType") if t.Name == "WAL200")
    g = DumbWallGenerator(wt)
    g.file, g.layers = f, tool.Model.get_material_layer_parameters(wt)
    g.body_context = R.get_context(f, "Model", "Body", "MODEL_VIEW")
    g.axis_context = R.get_context(f, "Plan", "Axis", "GRAPH_VIEW")
    g.container, g.container_obj = ground, tool.Ifc.get_object(ground)
    g.width, g.height, g.x_angle = g.layers["thickness"], 4.0, 0
    inner = g.create_wall_from_2_points((Vector((9, 1.5, 0)), Vector((9, 8, 0))))["obj"]
    pick(inner, south)
    bpy.ops.bim.extend_walls_to_wall()
    pick(inner)
    C.tab("GEOMETRY")
    C.open_panels(["BIM_PT_tab_geometric_relationships"], ["BIM_PT_tab_geometric_relationships", "BIM_PT_connections"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_connections"])
    C.pscroll(-3000)
  teardown: |
    from bonsai.bim.module.model import wall as W
    p = W._wall_fillet_props(bpy.context)
    if p is not None and p.is_active:
        bpy.ops.bim.cancel_wall_fillet_preview()
    for o in bpy.context.view_layer.objects:
        if (e := tool.Ifc.get_entity(o)) and e.is_a("IfcWall") and tool.Model.get_wall_props(o).is_editing:
            C.select(o)
            bpy.ops.bim.cancel_editing_wall()
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 14-1-06
  file: ../images/14-1-06-link-toggles.png
  kind: ui
  status: recipe
  checkpoint: 14-walls
  crop: *id001
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E, ifcopenshell.util.placement as P
    import bonsai.core.spatial
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    ground = next(s for s in f.by_type("IfcBuildingStorey") if s.Name == "Ground Floor")
    bonsai.core.spatial.set_default_container(tool.Spatial, container=ground)
    for e in f.by_type("IfcElement"):
        o = tool.Ifc.get_object(e)
        if o and E.get_container(e) != ground:
            o.hide_set(True)
    def wall_at(x, y):
        for e in f.by_type("IfcWall"):
            m = P.get_local_placement(e.ObjectPlacement)
            if E.get_container(e) == ground and abs(m[0][3] - x) < 0.01 and abs(m[1][3] - y) < 0.01:
                return tool.Ifc.get_object(e)
    south, east, west = wall_at(0, 0), wall_at(18, 0), wall_at(0, 12)
    def pick(*objs):
        for o in bpy.context.selected_objects:
            o.select_set(False)
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[-1] if objs else None
    from mathutils import Vector
    import ifcopenshell.util.representation as R
    from bonsai.bim.module.model.wall import DumbWallGenerator
    wt = next(t for t in f.by_type("IfcWallType") if t.Name == "WAL200")
    g = DumbWallGenerator(wt)
    g.file, g.layers = f, tool.Model.get_material_layer_parameters(wt)
    g.body_context = R.get_context(f, "Model", "Body", "MODEL_VIEW")
    g.axis_context = R.get_context(f, "Plan", "Axis", "GRAPH_VIEW")
    g.container, g.container_obj = ground, tool.Ifc.get_object(ground)
    g.width, g.height, g.x_angle = g.layers["thickness"], 4.0, 0
    inner = g.create_wall_from_2_points((Vector((9, 1.5, 0)), Vector((9, 8, 0))))["obj"]
    pick(inner, south)
    bpy.ops.bim.extend_walls_to_wall()
    pick(south)
    bpy.ops.bim.enable_editing_wall()
    C.view((9, 1.5, 1.0), azimuth=200, elevation=50, distance=15, overlays=True)
  teardown: |
    from bonsai.bim.module.model import wall as W
    p = W._wall_fillet_props(bpy.context)
    if p is not None and p.is_active:
        bpy.ops.bim.cancel_wall_fillet_preview()
    for o in bpy.context.view_layer.objects:
        if (e := tool.Ifc.get_entity(o)) and e.is_a("IfcWall") and tool.Model.get_wall_props(o).is_editing:
            C.select(o)
            bpy.ops.bim.cancel_editing_wall()
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 14-1-07
  file: ../images/14-1-07-fillet-preview.png
  kind: ui
  status: recipe
  checkpoint: 14-walls
  crop: *id001
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E, ifcopenshell.util.placement as P
    import bonsai.core.spatial
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    ground = next(s for s in f.by_type("IfcBuildingStorey") if s.Name == "Ground Floor")
    bonsai.core.spatial.set_default_container(tool.Spatial, container=ground)
    for e in f.by_type("IfcElement"):
        o = tool.Ifc.get_object(e)
        if o and E.get_container(e) != ground:
            o.hide_set(True)
    def wall_at(x, y):
        for e in f.by_type("IfcWall"):
            m = P.get_local_placement(e.ObjectPlacement)
            if E.get_container(e) == ground and abs(m[0][3] - x) < 0.01 and abs(m[1][3] - y) < 0.01:
                return tool.Ifc.get_object(e)
    south, east, west = wall_at(0, 0), wall_at(18, 0), wall_at(0, 12)
    def pick(*objs):
        for o in bpy.context.selected_objects:
            o.select_set(False)
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[-1] if objs else None
    pick(west, south)
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.enable_wall_fillet_preview()
    from bonsai.bim.module.model import wall as W
    W._wall_fillet_props(bpy.context).radius = 1.5
    C.view((0.8, 0.8, 1.5), azimuth=-45, elevation=55, distance=9, overlays=True)
  teardown: |
    from bonsai.bim.module.model import wall as W
    p = W._wall_fillet_props(bpy.context)
    if p is not None and p.is_active:
        bpy.ops.bim.cancel_wall_fillet_preview()
    for o in bpy.context.view_layer.objects:
        if (e := tool.Ifc.get_entity(o)) and e.is_a("IfcWall") and tool.Model.get_wall_props(o).is_editing:
            C.select(o)
            bpy.ops.bim.cancel_editing_wall()
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 14-1-08
  file: ../images/14-1-08-fillet.png
  kind: ui
  status: recipe
  checkpoint: 14-walls
  crop: *id001
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E, ifcopenshell.util.placement as P
    import bonsai.core.spatial
    C.restore_panels()
    C.properties_width(610)
    f = tool.Ifc.get()
    ground = next(s for s in f.by_type("IfcBuildingStorey") if s.Name == "Ground Floor")
    bonsai.core.spatial.set_default_container(tool.Spatial, container=ground)
    for e in f.by_type("IfcElement"):
        o = tool.Ifc.get_object(e)
        if o and E.get_container(e) != ground:
            o.hide_set(True)
    def wall_at(x, y):
        for e in f.by_type("IfcWall"):
            m = P.get_local_placement(e.ObjectPlacement)
            if E.get_container(e) == ground and abs(m[0][3] - x) < 0.01 and abs(m[1][3] - y) < 0.01:
                return tool.Ifc.get_object(e)
    south, east, west = wall_at(0, 0), wall_at(18, 0), wall_at(0, 12)
    def pick(*objs):
        for o in bpy.context.selected_objects:
            o.select_set(False)
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[-1] if objs else None
    bpy.ops.bim.create_wall_fillet(wall_a_id=tool.Ifc.get_entity(south).id(),
                                    wall_b_id=tool.Ifc.get_entity(west).id(), radius=1.5)
    pick()
    C.view((0.8, 0.8, 1.5), azimuth=-45, elevation=55, distance=9, overlays=True)
  teardown: |
    from bonsai.bim.module.model import wall as W
    p = W._wall_fillet_props(bpy.context)
    if p is not None and p.is_active:
        bpy.ops.bim.cancel_wall_fillet_preview()
    for o in bpy.context.view_layer.objects:
        if (e := tool.Ifc.get_entity(o)) and e.is_a("IfcWall") and tool.Model.get_wall_props(o).is_editing:
            C.select(o)
            bpy.ops.bim.cancel_editing_wall()
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [17 · Joining, extending and repairing walls](../../v1-5-part-03/017.md).


# 14.1 Wall connections

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Chapter 14 joined the corners of the exterior walls with ++shift+t++ and left it there. This sub-chapter looks at what a join is, the three ways two walls can meet, the icons Bonsai shows in the Viewport when you select walls, and how to round a corner.

Open [`14-walls.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/14-walls.ifc). The exercises add a wall and change corners that the later chapters don't expect, so don't save over the checkpoint: save under another name, or close without saving.

## What a join is

A Bonsai wall is a **parametric** wall: its shape is worked out from its reference line, its type's layers and its height. Where it meets another wall, the shape also depends on the other wall. IFC stores that meeting as a relationship between the two walls, `IfcRelConnectsPathElements`, which records which part of each wall takes part:

| Connection type | Means |
| --- | --- |
| `ATSTART` | The start of the wall's reference line |
| `ATEND` | The end of the wall's reference line |
| `ATPATH` | Somewhere along the wall, not at either end |

So a corner where two walls meet end to end is `ATEND` on one and `ATSTART` on the other, and a wall that runs into the side of another is `ATSTART` or `ATEND` on the first and `ATPATH` on the second.

Bonsai rebuilds a wall's shape from its connections whenever the wall or one of its partners changes. That's why joins matter: a joined wall follows when you lengthen or move its neighbour, and an unjoined one doesn't. It's also why Chapter 14 had to re-join the corners after **Copy to Container**, which copies walls but not their connections.

Other software reads the connections too. A structural or energy tool can tell which walls form a room's boundary, and a quantity take-off can avoid counting a corner twice.

## Three ways two walls meet

| Join | Looks like | Made with |
| --- | --- | --- |
| **L** (corner) | Two walls meet at their ends. Bonsai mitres the corner: each wall is cut on the diagonal, so the layers turn the corner | ++shift+t++, or the L icon |
| **T** | One wall runs into the side of another and stops at its face. The other wall isn't cut | ++shift+e++ with two or more walls selected, or the T icon |
| **Merge** | Two walls in line become one wall | ++shift+m++, or the merge icon |

Each needs walls with **layered** materials (the material usage Bonsai calls `LAYER2`): the wall tool's walls, and walls from other software that carry a layer set usage. A wall made of a plain mesh can't be joined.

## The icons on two selected walls

Select two walls and Bonsai shows a small stack of icons above where they meet. Which icons appear depends on how the walls stand to each other.

**Already joined.** Select the south and east walls of the Ground Floor, which Chapter 14 joined at their corner. Two icons appear above the corner: **Unjoin** (the double arrow) and **Fillet** (the curve).

![Screenshot 14-1-01 · The south and east walls, joined at the corner: Unjoin and Fillet](../images/14-1-01-joined-corner.png){ width="925" }

**Not joined, and not parallel.** Click **Unjoin** (or press ++shift+u++).

!!! warning "Unjoin disconnects more than this corner"
    Unjoin isn't a pairwise command. It removes the start *and* end connections of every selected wall, so with the south and east walls selected, three corners come apart: south-east, south-west and north-east. Only the north-west corner keeps its join. To disconnect just one corner, use the link icon in **Edit Wall** instead ([below](#see-and-remove-a-walls-connections)).

    ![Unjoin with the south and east walls selected removes the joins at SE, SW and NE; the link icon at SE removes only that one](../images/14-1-00-what-unjoin-disconnects.svg){ width="780" }

At the south-east corner, the walls lose their connection and go back to square ends at the ends of their reference lines, so at this outside corner they now overlap: the flickering block at the corner is the two walls occupying the same space. The icons change to three: **Extend to Wall** (the T), **Join** (the L) and **Fillet**.

![Screenshot 14-1-02 · After Unjoin: the walls overlap at the corner, and the icons offer T, L and Fillet](../images/14-1-02-unjoined-corner.png){ width="925" }

Click the L to join them again. The order you selected them in doesn't matter for an L: Bonsai connects the nearer end of each wall.

That restores one corner. Restore the other two the same way before you go on: select the south and west walls and click the L, then the east and north walls and click the L. To check, select each of the four outer walls in turn and look at *Geometric Relationships › Connections*: each should list two connections, one at each end.

**In line.** If the two walls are parallel and on the same line, a single **Merge** icon appears at the boundary between them. Merge needs exactly two walls.

**Nearly parallel.** Walls within about 2° of parallel show no icons: their lines meet so far away that a join would make a very long, thin point.

The icons appear only when **Draw Gizmos In 3D Viewport** is on in Bonsai's preferences (it is by default), and not on the copies of an array ([22.1](../22-custom-elements/1-arrays.md)), which the array rebuilds.

## Make a T junction

An interior wall should stop at the inside face of the exterior wall, not run through it, and Bonsai should know that it does.

1. Draw an interior wall on the Ground Floor that stops short of the south wall: for example with the type **WAL200**, from about 1.5 m north of grid line A, heading north. ([Chapter 14](index.md#draw-the-ground-floor-walls) has the steps for drawing walls.)
2. Select the interior wall, then ++shift++-click the south wall so it is **active**: the active wall is the one the others run into.

    ![Screenshot 14-1-03 · The interior wall stops short of the south wall. With both selected, the icons offer T, L and Fillet; the white line previews the join](../images/14-1-03-tee-before.png){ width="925" }

3. Click the T icon, or press ++shift+e++.

The interior wall extends to the inside face of the south wall and stops there. The south wall keeps its shape.

![Screenshot 14-1-04 · The T junction: the interior wall now ends at the south wall's inside face](../images/14-1-04-tee-after.png){ width="925" }

++shift+e++ works with several walls at once: select all the walls that should run into one wall, make that wall active, and press it once. If the interior wall had been too long and run through the south wall, the same command trims it back.

!!! note "The L icon on a T"
    The L icon joins the two walls' *ends*. Used on a wall that should meet the side of another, it treats the crossing as a corner of both walls, so the side wall is cut back to it too. That's rarely what you want for an interior wall. Use the T.

## See and remove a wall's connections

Select the interior wall and open *Geometry and Materials › Geometric Relationships › Connections*.

![Screenshot 14-1-05 · The interior wall's one connection: to a wall, at that wall's path](../images/14-1-05-connections-panel.png){ width="610" }

Each row is one connection:

| Part | Shows |
| --- | --- |
| Icon | The magnet is on when this element is the *relating* (first) element of the connection, and off when the other element is |
| Name | The other element's name. All the walls in the reference building are called *Wall*, so the arrow is the quicker way to tell which it is |
| Type | Where the connection sits on the **other** element: here `ATPATH`, along the south wall |
| Arrow | Selects the other element |
| X | Removes the connection. The walls keep their current shape until Bonsai next rebuilds them |

The same panel lists other kinds of connection, such as a wall standing on a slab, and any element that realises a connection, such as a bracket.

To remove one connection of a wall and keep the others, there's also a way in the Viewport. Select the wall alone and click **Edit Wall** in the Wall Edit Tools (or *Geometry and Materials › Parametric Geometry › Wall*). Besides the handles for the wall's length and height, a small link icon appears at each of its connections: at both corners, and where the interior wall meets it. Hover over one and Bonsai outlines the partner; click it to disconnect only that pair.

![Screenshot 14-1-06 · Editing the south wall: its height (4.000 m) and length (18.000 m), and a link icon at each connection, including the T junction in the middle](../images/14-1-06-link-toggles.png){ width="925" }

**Unjoin Walls** (++shift+u++) is the blunt version: it removes the start and end connections of every selected wall.

## Round a corner: Fillet

A fillet replaces a corner with a curved piece of wall. Both walls must be straight, vertical (no slope) and either joined or crossing; parallel walls have no corner to round.

1. Select the two walls, the one whose type the curve should take last, so it's active. Here: the west wall, then the south wall.
2. Click the **Fillet** icon. Bonsai shows a preview: a green arc, the radius measured along both walls, and a tick and a cross.

    ![Screenshot 14-1-07 · The fillet preview on the south-west corner, at a radius of 1.5 m](../images/14-1-07-fillet-preview.png){ width="925" }

3. Drag the arrows to change the radius. Bonsai suggests a radius from the length of the shorter wall, and refuses one too big for the walls.
4. Click the tick to make the corner, or the cross to leave it as it was.

![Screenshot 14-1-08 · The rounded corner: a third wall, curved, between the shortened south and west walls](../images/14-1-08-fillet.png){ width="925" }

The curve is a new `IfcWall` of the active wall's type, layers and height, joined to both walls. The two walls are shortened to meet it. To change the radius later, select the curved wall and click the pencil icon that appears on it. A negative radius turns the curve inward, into a concave corner.

A fillet's joins can't be undone with **Unjoin** or the link icons. To go back to a square corner, delete the curved wall, then join the two walls again with the L if they need it.

## Common problems

**No icons appear when I select two walls.** Check that both walls have a layered material (*Geometry and Materials › Object Materials* shows a layer set), that they aren't nearly parallel, that neither is a copy in an array, and that the Viewport's gizmos are on (the arrow icon in the Viewport header).

**++shift+t++ says two walls must be selected.** Exactly two layered walls must be selected for an L join. For a T, use ++shift+e++.

**The interior wall went through the exterior wall.** It was joined with the L, or it was the active wall. Undo, make the exterior wall active, and use the T.

**I moved a wall and its neighbour didn't follow.** They aren't joined: the Connections panel shows nothing between them. Join them again.

**Fillet says the walls must intersect or be joined.** The walls are parallel, or one isn't straight. Fillet only rounds a corner between two straight walls.

**The corner flickers.** Two walls occupy the same space, usually because a corner was unjoined. Join it.

Next: [Chapter 15](../15-slabs-and-floors.md) adds the floor slabs, and [Chapter 16](../16-roofs.md) the roof.

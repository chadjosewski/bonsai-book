---
shots:
- id: gm-01
  file: images/gm-01-geometry-and-materials-tab.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_placement', 'BIM_PT_tab_representations', 'BIM_PT_tab_geometric_relationships', 'BIM_PT_tab_parametric_geometry', 'BIM_PT_tab_object_materials', 'BIM_PT_tab_materials', 'BIM_PT_tab_styles', 'BIM_PT_tab_profiles'], ['BIM_PT_tab_geometric_relationships', 'BIM_PT_tab_materials', 'BIM_PT_tab_object_materials', 'BIM_PT_tab_parametric_geometry', 'BIM_PT_tab_placement', 'BIM_PT_tab_profiles', 'BIM_PT_tab_representations', 'BIM_PT_tab_styles'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.pscroll(-3000)
- id: gm-02
  file: images/gm-02-placement.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_placement'], ['BIM_PT_placement', 'BIM_PT_tab_placement'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_placement'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 135
      r: 20
    - badge: '2'
      at:
      - 20
      - 423
      r: 20
- id: gm-03
  file: images/gm-03-derived-coordinates.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_placement'], ['BIM_PT_derived_coordinates', 'BIM_PT_tab_placement'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_derived_coordinates'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 20
      - 279
      r: 20
    - badge: '3'
      at:
      - 20
      - 460
      r: 20
    - badge: '4'
      at:
      - 20
      - 603
      r: 20
- id: gm-04
  file: images/gm-04-representations.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_representations'], ['BIM_PT_representations', 'BIM_PT_tab_representations'], [])
    o = C.obj("IfcWall"); C.select(o)
    import ifcopenshell.api, ifcopenshell.util.representation as R
    f = tool.Ifc.get()
    if not f.by_type("IfcPresentationLayerAssignment"):
        layer = ifcopenshell.api.run("layer.add_layer", f, name="A-WALL")
        body = R.get_representation(tool.Ifc.get_entity(o), "Model", "Body", "MODEL_VIEW")
        ifcopenshell.api.run("layer.assign_layer", f, items=[body], layer=layer)
        ifcopenshell.api.run("layer.add_layer", f, name="A-GLAZ")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_representations'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 135
      r: 20
    - badge: '2'
      at:
      - 1200
      - 135
      r: 20
    - badge: '3'
      at:
      - 20
      - 244
      r: 20
    - badge: '4'
      at:
      - 1077
      - 323
      r: 20
    - badge: '5'
      at:
      - 1137
      - 323
      r: 20
    - badge: '6'
      at:
      - 20
      - 384
      r: 20
    - badge: '7'
      at:
      - 20
      - 456
      r: 20
- id: gm-05
  file: images/gm-05-representation-items.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_representations'], ['BIM_PT_representation_items', 'BIM_PT_tab_representations'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_representation_items'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 1200
      - 208
      r: 20
- id: gm-06
  file: images/gm-06-representation-items-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_representations'], ['BIM_PT_representation_items', 'BIM_PT_tab_representations'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_editing_representation_items")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_representation_items'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_representation_items")
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 208
      r: 20
    - badge: '2'
      at:
      - 1000
      - 279
      r: 20
    - badge: '3'
      at:
      - 20
      - 366
      r: 20
    - badge: '4'
      at:
      - 20
      - 712
      r: 20
    - badge: '5'
      at:
      - 20
      - 784
      r: 20
    - badge: '6'
      at:
      - 20
      - 856
      r: 20
- id: gm-07
  file: images/gm-07-representation-utilities.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_representations'], ['BIM_PT_mesh', 'BIM_PT_tab_representations'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_mesh'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 279
      r: 20
    - badge: '2'
      at:
      - 20
      - 352
      r: 20
    - badge: '3'
      at:
      - 20
      - 424
      r: 20
    - badge: '4'
      at:
      - 20
      - 603
      r: 20
    - badge: '5'
      at:
      - 20
      - 784
      r: 20
- id: gm-08
  file: images/gm-08-vendor-workarounds.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometric_relationships'], ['BIM_PT_tab_geometric_relationships', 'BIM_PT_workarounds'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_workarounds'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 20
      - 279
      r: 20
    - badge: '3'
      at:
      - 20
      - 352
      r: 20
- id: gm-09
  file: images/gm-09-presentation-layers.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometric_relationships'], ['BIM_PT_layers', 'BIM_PT_tab_geometric_relationships'], [])
    o = C.obj("IfcWall"); C.select(o)
    import ifcopenshell.api, ifcopenshell.util.representation as R
    f = tool.Ifc.get()
    if not f.by_type("IfcPresentationLayerAssignment"):
        layer = ifcopenshell.api.run("layer.add_layer", f, name="A-WALL")
        body = R.get_representation(tool.Ifc.get_entity(o), "Model", "Body", "MODEL_VIEW")
        ifcopenshell.api.run("layer.assign_layer", f, items=[body], layer=layer)
        ifcopenshell.api.run("layer.add_layer", f, name="A-GLAZ")
    C.op("load_layers")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_layers'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_layer_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 1200
      - 208
      r: 20
    - badge: '3'
      at:
      - 20
      - 279
      r: 20
    - badge: '4'
      at:
      - 1200
      - 279
      r: 20
    - badge: '5'
      at:
      - 20
      - 366
      r: 20
    - badge: '6'
      at:
      - 991
      - 467
      r: 20
    - badge: '7'
      at:
      - 1050
      - 467
      r: 20
    - badge: '8'
      at:
      - 1110
      - 467
      r: 20
- id: gm-10
  file: images/gm-10-presentation-layers-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometric_relationships'], ['BIM_PT_layers', 'BIM_PT_tab_geometric_relationships'], [])
    o = C.obj("IfcWall"); C.select(o)
    import ifcopenshell.api, ifcopenshell.util.representation as R
    f = tool.Ifc.get()
    if not f.by_type("IfcPresentationLayerAssignment"):
        layer = ifcopenshell.api.run("layer.add_layer", f, name="A-WALL")
        body = R.get_representation(tool.Ifc.get_entity(o), "Model", "Body", "MODEL_VIEW")
        ifcopenshell.api.run("layer.assign_layer", f, items=[body], layer=layer)
        ifcopenshell.api.run("layer.add_layer", f, name="A-GLAZ")
    C.op("load_layers")
    C.op("enable_editing_layer", layer=f.by_type("IfcPresentationLayerAssignment")[0].id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_layers'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_layer")
    C.op("disable_layer_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 1051
      - 322
      r: 20
    - badge: '2'
      at:
      - 1110
      - 322
      r: 20
    - badge: '3'
      at:
      - 20
      - 712
      r: 20
- id: gm-11
  file: images/gm-11-voids.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometric_relationships'], ['BIM_PT_tab_geometric_relationships', 'BIM_PT_voids'], [])
    o = next(bpy.data.objects[n] for n in sorted(x.name for x in bpy.data.objects) if (e := tool.Ifc.get_entity(bpy.data.objects[n])) and e.is_a("IfcWall") and e.HasOpenings); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_voids'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 20
      - 279
      r: 20
    - badge: '3'
      at:
      - 578
      - 235
      r: 20
    - badge: '4'
      at:
      - 1200
      - 279
      r: 20
    - badge: '5'
      at:
      - 20
      - 495
      r: 20
- id: gm-12
  file: images/gm-12-voids-window.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometric_relationships'], ['BIM_PT_tab_geometric_relationships', 'BIM_PT_voids'], [])
    o = C.obj("IfcWindow", "W01-01"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_voids'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 279
      r: 20
    - badge: '2'
      at:
      - 20
      - 351
      r: 20
- id: gm-13
  file: images/gm-13-booleans.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometric_relationships'], ['BIM_PT_booleans', 'BIM_PT_tab_geometric_relationships'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_booleans'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 1078
      - 164
      r: 20
    - badge: '3'
      at:
      - 1200
      - 208
      r: 20
- id: gm-14
  file: images/gm-14-connections.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometric_relationships'], ['BIM_PT_connections', 'BIM_PT_tab_geometric_relationships'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_connections'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 607
      - 164
      r: 20
    - badge: '3'
      at:
      - 1083
      - 164
      r: 20
    - badge: '4'
      at:
      - 1200
      - 208
      r: 20
- id: gm-15
  file: images/gm-15-space-boundaries.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometric_relationships'], ['BIM_PT_SpaceBoundaries', 'BIM_PT_tab_geometric_relationships'], [])
    o = C.obj("IfcSpace", "0.01"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_SpaceBoundaries'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 1200
      - 208
      r: 20
- id: gm-16
  file: images/gm-16-array.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_array', 'BIM_PT_tab_parametric_geometry'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_array'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 1200
      - 208
      r: 20
- id: gm-17
  file: images/gm-17-stair.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_stair', 'BIM_PT_tab_parametric_geometry'], [])
    o = C.obj("IfcStairFlight"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_stair'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 1081
      - 164
      r: 20
    - badge: '2'
      at:
      - 1200
      - 208
      r: 20
    - badge: '3'
      at:
      - 20
      - 567
      r: 20
    - badge: '4'
      at:
      - 20
      - 1300
      r: 20
- id: gm-18
  file: images/gm-18-stair-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_stair', 'BIM_PT_tab_parametric_geometry'], [])
    o = C.obj("IfcStairFlight"); C.select(o)
    C.op("enable_editing_stair")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_stair'])
    C.pscroll(-3000)
  teardown: |
    C.op("cancel_editing_stair")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 279
      r: 20
    - badge: '2'
      at:
      - 1200
      - 279
      r: 20
    - badge: '3'
      at:
      - 20
      - 366
      r: 20
    - badge: '4'
      at:
      - 20
      - 474
      r: 20
    - badge: '5'
      at:
      - 20
      - 582
      r: 20
    - badge: '6'
      at:
      - 20
      - 690
      r: 20
    - badge: '7'
      at:
      - 20
      - 834
      r: 20
    - badge: '8'
      at:
      - 20
      - 1050
      r: 20
    - badge: '9'
      at:
      - 20
      - 1230
      r: 20
- id: gm-19
  file: images/gm-19-wall.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_tab_parametric_geometry', 'BIM_PT_wall'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_wall'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
- id: gm-20
  file: images/gm-20-wall-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_tab_parametric_geometry', 'BIM_PT_wall'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_editing_wall")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_wall'])
    C.pscroll(-3000)
  teardown: |
    C.op("cancel_editing_wall")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 1200
      - 208
      r: 20
- id: gm-21
  file: images/gm-21-sverchok.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_sverchok', 'BIM_PT_tab_parametric_geometry'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_sverchok'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
- id: gm-22
  file: images/gm-22-window.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_tab_parametric_geometry', 'BIM_PT_window'], [])
    o = C.obj("IfcWindow", "W01-01"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_window'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 1078
      - 164
      r: 20
    - badge: '2'
      at:
      - 1200
      - 208
      r: 20
    - badge: '3'
      at:
      - 20
      - 375
      r: 20
    - badge: '4'
      at:
      - 20
      - 543
      r: 20
    - badge: '5'
      at:
      - 20
      - 1207
      r: 20
- id: gm-23
  file: images/gm-23-window-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_tab_parametric_geometry', 'BIM_PT_window'], [])
    o = C.obj("IfcWindow", "W01-01"); C.select(o)
    C.op("enable_editing_window")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_window'])
    C.pscroll(-3000)
  teardown: |
    C.op("cancel_editing_window")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 279
      r: 20
    - badge: '2'
      at:
      - 20
      - 351
      r: 20
    - badge: '3'
      at:
      - 20
      - 459
      r: 20
    - badge: '4'
      at:
      - 20
      - 711
      r: 20
    - badge: '5'
      at:
      - 20
      - 891
      r: 20
    - badge: '6'
      at:
      - 20
      - 1035
      r: 20
    - badge: '7'
      at:
      - 20
      - 1316
      r: 20
    - badge: '8'
      at:
      - 20
      - 1575
      r: 20
- id: gm-24
  file: images/gm-24-door.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_door', 'BIM_PT_tab_parametric_geometry'], [])
    o = C.obj("IfcDoor"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_door'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 1078
      - 164
      r: 20
    - badge: '2'
      at:
      - 1200
      - 208
      r: 20
    - badge: '3'
      at:
      - 20
      - 375
      r: 20
    - badge: '4'
      at:
      - 20
      - 543
      r: 20
    - badge: '5'
      at:
      - 20
      - 1534
      r: 20
- id: gm-25
  file: images/gm-25-door-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_door', 'BIM_PT_tab_parametric_geometry'], [])
    o = C.obj("IfcDoor"); C.select(o)
    C.op("enable_editing_door")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_door'])
    C.pscroll(-3000)
  teardown: |
    C.op("cancel_editing_door")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 279
      r: 20
    - badge: '2'
      at:
      - 20
      - 351
      r: 20
    - badge: '3'
      at:
      - 20
      - 459
      r: 20
    - badge: '4'
      at:
      - 20
      - 783
      r: 20
    - badge: '5'
      at:
      - 20
      - 999
      r: 20
    - badge: '6'
      at:
      - 20
      - 1107
      r: 20
    - badge: '7'
      at:
      - 20
      - 1287
      r: 20
    - badge: '8'
      at:
      - 20
      - 1539
      r: 20
    - badge: '9'
      at:
      - 20
      - 1755
      r: 20
- id: gm-26
  file: images/gm-26-railing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_railing', 'BIM_PT_tab_parametric_geometry'], [])
    o = C.obj("IfcRailing"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_railing'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 907
      - 164
      r: 20
    - badge: '2'
      at:
      - 967
      - 164
      r: 20
    - badge: '3'
      at:
      - 1026
      - 164
      r: 20
    - badge: '4'
      at:
      - 1083
      - 164
      r: 20
    - badge: '5'
      at:
      - 1200
      - 208
      r: 20
    - badge: '6'
      at:
      - 20
      - 375
      r: 20
- id: gm-27
  file: images/gm-27-railing-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_railing', 'BIM_PT_tab_parametric_geometry'], [])
    o = C.obj("IfcRailing"); C.select(o)
    C.op("enable_editing_railing")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_railing'])
    C.pscroll(-3000)
  teardown: |
    C.op("cancel_editing_railing")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 279
      r: 20
    - badge: '2'
      at:
      - 20
      - 351
      r: 20
    - badge: '3'
      at:
      - 20
      - 495
      r: 20
- id: gm-28
  file: images/gm-28-roof.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_roof', 'BIM_PT_tab_parametric_geometry'], [])
    import ifcopenshell.util.element as U
    roofs = [x for x in bpy.data.objects if (e := tool.Ifc.get_entity(x)) and e.is_a("IfcRoof")]
    if not roofs:
        mesh = bpy.data.meshes.new("Roof")
        o = bpy.data.objects.new("Roof", mesh)
        bpy.context.scene.collection.objects.link(o)
        o.location = (0, 0, 10.4)
        C.select(o)
        bpy.ops.bim.assign_class(ifc_class="IfcRoof", predefined_type="GABLE_ROOF", userdefined_type="")
    o = next(x for x in bpy.data.objects if (e := tool.Ifc.get_entity(x)) and e.is_a("IfcRoof")); C.select(o)
    if not U.get_pset(tool.Ifc.get_entity(o), "BBIM_Roof"):
        bpy.ops.bim.add_roof()
    o = next(x for x in bpy.data.objects if (e := tool.Ifc.get_entity(x)) and e.is_a("IfcRoof")); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_roof'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 961
      - 164
      r: 20
    - badge: '2'
      at:
      - 1021
      - 164
      r: 20
    - badge: '3'
      at:
      - 1077
      - 164
      r: 20
    - badge: '4'
      at:
      - 1200
      - 208
      r: 20
    - badge: '5'
      at:
      - 20
      - 375
      r: 20
- id: gm-29
  file: images/gm-29-roof-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_roof', 'BIM_PT_tab_parametric_geometry'], [])
    import ifcopenshell.util.element as U
    roofs = [x for x in bpy.data.objects if (e := tool.Ifc.get_entity(x)) and e.is_a("IfcRoof")]
    if not roofs:
        mesh = bpy.data.meshes.new("Roof")
        o = bpy.data.objects.new("Roof", mesh)
        bpy.context.scene.collection.objects.link(o)
        o.location = (0, 0, 10.4)
        C.select(o)
        bpy.ops.bim.assign_class(ifc_class="IfcRoof", predefined_type="GABLE_ROOF", userdefined_type="")
    o = next(x for x in bpy.data.objects if (e := tool.Ifc.get_entity(x)) and e.is_a("IfcRoof")); C.select(o)
    if not U.get_pset(tool.Ifc.get_entity(o), "BBIM_Roof"):
        bpy.ops.bim.add_roof()
    o = next(x for x in bpy.data.objects if (e := tool.Ifc.get_entity(x)) and e.is_a("IfcRoof")); C.select(o)
    C.op("enable_editing_roof")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_roof'])
    C.pscroll(-3000)
  teardown: |
    C.op("cancel_editing_roof")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 279
      r: 20
    - badge: '2'
      at:
      - 20
      - 351
      r: 20
    - badge: '3'
      at:
      - 20
      - 423
      r: 20
    - badge: '4'
      at:
      - 20
      - 531
      r: 20
    - badge: '5'
      at:
      - 20
      - 675
      r: 20
- id: gm-30
  file: images/gm-30-external-parametric-geometry.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_parametric_geometry'], ['BIM_PT_external_parametric_geometry', 'BIM_PT_tab_parametric_geometry'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_external_parametric_geometry'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 208
      r: 20
- id: gm-31
  file: images/gm-31-object-material.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_object_materials'], ['BIM_PT_object_material', 'BIM_PT_tab_object_materials'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_object_material'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 135
      r: 20
    - badge: '2'
      at:
      - 20
      - 208
      r: 20
    - badge: '3'
      at:
      - 1018
      - 164
      r: 20
    - badge: '4'
      at:
      - 1077
      - 164
      r: 20
    - badge: '5'
      at:
      - 1200
      - 208
      r: 20
    - badge: '6'
      at:
      - 20
      - 375
      r: 20
    - badge: '7'
      at:
      - 20
      - 543
      r: 20
    - badge: '8'
      at:
      - 20
      - 1146
      r: 20
- id: gm-32
  file: images/gm-32-object-material-type.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_object_materials'], ['BIM_PT_material_set_item_psets', 'BIM_PT_object_material', 'BIM_PT_tab_object_materials'], [])
    o = C.obj("IfcWallType"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_object_material'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 135
      r: 20
    - badge: '2'
      at:
      - 1083
      - 91
      r: 20
    - badge: '3'
      at:
      - 20
      - 262
      r: 20
    - badge: '4'
      at:
      - 20
      - 388
      r: 20
    - badge: '5'
      at:
      - 20
      - 826
      r: 20
- id: gm-33
  file: images/gm-33-object-material-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_object_materials'], ['BIM_PT_object_material', 'BIM_PT_tab_object_materials'], [])
    o = C.obj("IfcWallType"); C.select(o)
    C.op("enable_editing_assigned_material", obj=o.name)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_object_material'])
    C.pscroll(-3000)
  teardown: |
    o = C.obj("IfcWallType")
    C.op("disable_editing_assigned_material", obj=o.name)
  annotate:
    items:
    - badge: '1'
      at:
      - 1078
      - 91
      r: 20
    - badge: '2'
      at:
      - 1200
      - 135
      r: 20
    - badge: '3'
      at:
      - 20
      - 262
      r: 20
    - badge: '4'
      at:
      - 20
      - 475
      r: 20
    - badge: '5'
      at:
      - 920
      - 848
      r: 20
    - badge: '6'
      at:
      - 1007
      - 848
      r: 20
    - badge: '7'
      at:
      - 1065
      - 848
      r: 20
    - badge: '8'
      at:
      - 1124
      - 848
      r: 20
- id: gm-34
  file: images/gm-34-object-material-profile-set.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_object_materials'], ['BIM_PT_object_material', 'BIM_PT_tab_object_materials'], [])
    o = C.obj("IfcColumn"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_object_material'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 20
      - 376
      r: 20
    - badge: '3'
      at:
      - 20
      - 548
      r: 20
- id: gm-35
  file: images/gm-35-object-material-none.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_object_materials'], ['BIM_PT_object_material', 'BIM_PT_tab_object_materials'], [])
    o = C.obj("IfcFurniture"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_object_material'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 135
      r: 20
    - badge: '2'
      at:
      - 773
      - 91
      r: 20
    - badge: '3'
      at:
      - 1200
      - 135
      r: 20
- id: gm-36
  file: images/gm-36-materials.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_materials'], ['BIM_PT_materials', 'BIM_PT_tab_materials'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_materials'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 135
      r: 20
    - badge: '2'
      at:
      - 681
      - 91
      r: 20
    - badge: '3'
      at:
      - 1200
      - 135
      r: 20
- id: gm-37
  file: images/gm-37-materials-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_materials'], ['BIM_PT_materials', 'BIM_PT_tab_materials'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_materials")
    C.op("expand_material_category", category="Uncategorised", expand_all=True)
    mp = tool.Material.get_material_props()
    mp.active_material_index = next(i for i, x in enumerate(mp.materials) if not x.is_category and x.name == "Render")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_materials'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_materials")
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 135
      r: 20
    - badge: '2'
      at:
      - 789
      - 250
      r: 20
    - badge: '3'
      at:
      - 847
      - 250
      r: 20
    - badge: '4'
      at:
      - 906
      - 250
      r: 20
    - badge: '5'
      at:
      - 962
      - 250
      r: 20
    - badge: '6'
      at:
      - 1021
      - 250
      r: 20
    - badge: '7'
      at:
      - 1077
      - 250
      r: 20
    - badge: '8'
      at:
      - 1137
      - 250
      r: 20
    - badge: '9'
      at:
      - 20
      - 410
      r: 20
    - badge: '10'
      at:
      - 20
      - 639
      r: 20
    - badge: '11'
      at:
      - 20
      - 732
      r: 20
    - badge: '12'
      at:
      - 20
      - 1250
      r: 20
- id: gm-38
  file: images/gm-38-materials-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_materials'], ['BIM_PT_material_classifications', 'BIM_PT_material_psets', 'BIM_PT_materials', 'BIM_PT_tab_materials'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_materials")
    C.op("expand_material_category", category="Uncategorised", expand_all=True)
    mp = tool.Material.get_material_props()
    mp.active_material_index = next(i for i, x in enumerate(mp.materials) if not x.is_category and x.name == "Render")
    m = next(x for x in tool.Ifc.get().by_type("IfcMaterial") if x.Name == "Render")
    C.op("enable_editing_material", material=m.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_materials'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_material")
    C.op("disable_editing_materials")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 352
      r: 20
    - badge: '2'
      at:
      - 20
      - 495
      r: 20
    - badge: '3'
      at:
      - 1200
      - 495
      r: 20
- id: gm-39
  file: images/gm-39-styles.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_styles'], ['BIM_PT_styles', 'BIM_PT_tab_styles'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_styles'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 135
      r: 20
    - badge: '2'
      at:
      - 718
      - 91
      r: 20
    - badge: '3'
      at:
      - 1200
      - 135
      r: 20
- id: gm-40
  file: images/gm-40-styles-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_styles'], ['BIM_PT_styles', 'BIM_PT_tab_styles'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_styles", style_type="IfcSurfaceStyle")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_styles'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_styles")
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 135
      r: 20
    - badge: '2'
      at:
      - 789
      - 250
      r: 20
    - badge: '3'
      at:
      - 847
      - 250
      r: 20
    - badge: '4'
      at:
      - 906
      - 250
      r: 20
    - badge: '5'
      at:
      - 962
      - 250
      r: 20
    - badge: '6'
      at:
      - 1021
      - 250
      r: 20
    - badge: '7'
      at:
      - 1077
      - 250
      r: 20
    - badge: '8'
      at:
      - 1137
      - 250
      r: 20
    - badge: '9'
      at:
      - 20
      - 410
      r: 20
    - badge: '10'
      at:
      - 20
      - 639
      r: 20
    - badge: '11'
      at:
      - 20
      - 725
      r: 20
    - badge: '12'
      at:
      - 1200
      - 888
      r: 20
    - badge: '13'
      at:
      - 20
      - 1076
      r: 20
- id: gm-41
  file: images/gm-41-styles-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_styles'], ['BIM_PT_styles', 'BIM_PT_tab_styles'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_styles", style_type="IfcSurfaceStyle")
    C.op("enable_editing_style", style=next(x for x in tool.Ifc.get().by_type("IfcSurfaceStyle") if x.Name == "Concrete").id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_styles'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_style")
    C.op("disable_editing_styles")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 1177
      r: 20
    - badge: '2'
      at:
      - 20
      - 1250
      r: 20
    - badge: '3'
      at:
      - 20
      - 1321
      r: 20
- id: gm-42
  file: images/gm-42-profiles.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_profiles'], ['BIM_PT_profiles', 'BIM_PT_tab_profiles'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_profiles'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 135
      r: 20
    - badge: '2'
      at:
      - 1200
      - 135
      r: 20
- id: gm-43
  file: images/gm-43-profiles-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_profiles'], ['BIM_PT_profiles', 'BIM_PT_tab_profiles'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_profiles")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_profiles'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_profile_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 270
      r: 20
    - badge: '2'
      at:
      - 1200
      - 468
      r: 20
    - badge: '3'
      at:
      - 20
      - 540
      r: 20
    - badge: '4'
      at:
      - 711
      - 496
      r: 20
    - badge: '5'
      at:
      - 1200
      - 540
      r: 20
    - badge: '6'
      at:
      - 990
      - 655
      r: 20
    - badge: '7'
      at:
      - 1077
      - 655
      r: 20
    - badge: '8'
      at:
      - 1137
      - 655
      r: 20
    - badge: '9'
      at:
      - 20
      - 800
      r: 20
    - badge: '10'
      at:
      - 20
      - 1043
      r: 20
    - badge: '11'
      at:
      - 20
      - 1116
      r: 20
    - badge: '12'
      at:
      - 20
      - 1207
      r: 20
- id: gm-44
  file: images/gm-44-profiles-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_profiles'], ['BIM_PT_profile_psets', 'BIM_PT_profiles', 'BIM_PT_tab_profiles'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_profiles")
    pp = tool.Profile.get_profile_props()
    pp.active_profile_index = next(i for i, x in enumerate(pp.profiles) if x.name == "RC 300x500")
    C.op("enable_editing_profile", profile=next(p for p in tool.Ifc.get().by_type("IfcProfileDef") if p.ProfileName == "RC 300x500").id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_profiles'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_profile")
    C.op("disable_profile_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 613
      r: 20
    - badge: '2'
      at:
      - 20
      - 1188
      r: 20
    - badge: '3'
      at:
      - 20
      - 1260
      r: 20
    - badge: '4'
      at:
      - 20
      - 1368
      r: 20
    - badge: '5'
      at:
      - 20
      - 1495
      r: 20
- id: gm-45
  file: images/gm-45-styles-shading.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_styles'], ['BIM_PT_styles', 'BIM_PT_tab_styles'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_styles", style_type="IfcSurfaceStyle")
    s = next(x for x in tool.Ifc.get().by_type("IfcSurfaceStyle") if x.Name == "Concrete")
    C.op("enable_editing_surface_style", style=s.id(), ifc_class="IfcSurfaceStyleShading")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_styles'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_style")
    C.op("disable_editing_styles")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 1177
      r: 20
    - badge: '2'
      at:
      - 20
      - 1250
      r: 20
    - badge: '3'
      at:
      - 20
      - 1321
      r: 20
    - badge: '4'
      at:
      - 1200
      - 1321
      r: 20
---

<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-09.
Using a newer release? Panels move between versions; see [This edition](../about/edition.md).
</div>

# Geometry and Materials

The **Geometry and Materials** tab holds the shape side of an element: where it is, the representations that give it a shape, the openings and connections that change that shape, the parametric tools that generate it, and what it's made of. The second half of the tab manages the project's materials, styles and profiles. This page covers every panel on the tab, in every state each panel can be in, with every button, field and list.

To open the tab, click its icon (a sphere with a material swatch, third in the row) at the top of the Properties editor, or pick **Geometry and Materials** from the drop-down under the icons.

![Screenshot gm-01 · The tab for a wall, with the first panels of each group open](images/gm-01-geometry-and-materials-tab.png){ width="610" }

The tab has eight groups of panels:

- **Placement**: where the selected element is.
- **Representations**: its shapes, the items they're built from, and tools for advanced users.
- **Geometric Relationships**: workarounds for other software, presentation layers, openings, booleans, connections and space boundaries. Closed by default.
- **Parametric Geometry**: arrays and the parametric stairs, walls, windows, doors, railings and roofs. Closed by default.
- **Object Materials**: the material of the selected element.
- **Materials**, **Styles** and **Profiles**: the project's materials, the styles that colour them, and the named profiles of beams and columns.

Most panels in the first five groups appear only when an IFC element is selected, and some only for particular classes: **Stair** for stair flights, **Window** for windows, and so on. Each section below says when its panel appears.

## Placement

### Placement

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-placement-placement-about"

![Screenshot gm-02 · A wall's placement](images/gm-02-placement.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Location** | The element's position along X, Y and Z, in project units. These are the Blender object's own location fields, so typing here moves the object just as the **Transform** panel does |
| 2 | **Rotation** | Its rotation about X, Y and Z, in degrees |

An element with no placement in the IFC file shows *No Object Placement Found*. When Bonsai has moved the model near Blender's origin because its coordinates are large (the false origin), a **Blender Offset** row shows the kind of offset and the element's original coordinates.

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-placement-placement"

### Derived Coordinates

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-placement-derived-coordinates-about"

Values worked out from the element's shape, and the button that writes a moved element's placement back to the IFC file. Closed by default.

![Screenshot gm-03 · Derived coordinates of a wall](images/gm-03-derived-coordinates.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Object Placement** | Writes the selected objects' positions to the IFC file. A star in the name, *Edit Object Placement\**, means the active object has moved in Blender since its placement was last written: click it to write the new position |
| 2 | **XYZ Dimensions** | The size of the element's bounding box along each axis. Typing a value scales the object, which only changes the IFC shape once it's written back, so use the parametric tools to resize elements instead |
| 3 | **Min Global Z**, **Max Global Z** | The lowest and highest points of the element, in project coordinates |
| 4 | **Min Decomposed Z**, **Max Decomposed Z** | The same for the element together with its parts, when it's an aggregate. A storey also shows its **Storey Height** |

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-placement-derived-coordinates"

## Representations

### Representations

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-representations-representations-about"

An element can have several representations: its 3D **Body**, a 2D **Axis** line, a **Box**, plan symbols and so on. Each belongs to a [representation context](project-overview.md#geometric-representation-contexts).

![Screenshot gm-04 · A wall's two representations and its presentation layer](images/gm-04-representations.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Context | A context, for a new representation |
| 2 | **Add Representation** (+) | Adds a representation in that context. A dialog asks how to make it: **Trace Outline** (the outline seen from above, or from the side for a profile), **Bounding Box**, **Full Representation** (a copy of the current one) or **From Object** (another object's shape) |
| 3 | Representations | Each one: its context, identifier (such as `Body` or `Axis`), target view, and type (such as `SweptSolid` for an extrusion or `Curve2D` for a line) |
| 4 | **Switch Representation** | Shows that representation in the Viewport. The active one has a refresh icon instead, which reloads it from the IFC file |
| 5 | **Remove Representation** (X) | Removes the representation |
| 6 | Presentation layers | The layers the active representation is on. **+** picks a layer to add it to; with none, the row says *Representation Has No Presentation Layers* with a pencil to add one |
| 7 | Layer | Each layer, with **Select Layer In Layers UI** (magnifying glass, which opens it in the [Presentation Layers](geometry-and-materials.md#presentation-layers) panel) and X to take the representation off it |

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-representations-representations"

### Representation Items

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-representations-representation-items-about"

A representation is made of items: an extrusion, a mesh, a curve. This panel shows them one by one.

![Screenshot gm-05 · The item count, before loading](images/gm-05-representation-items.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Items Found* | How many items the active representation has |
| 2 | **Enable Editing Representation Items** (import arrow) | Lists them (below) |

![Screenshot gm-06 · A wall's single item](images/gm-06-representation-items-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Close (X) | Closes the list |
| 2 | **Select Representation Item** (arrow), **Remove Representation Item** (X) | Selects the highlighted item in the Viewport, or removes it. Greyed out for a representation with only one item |
| 3 | Item list | Each item, by class, such as `IfcExtrudedAreaSolid` |
| 4 | Surface style | The style on the highlighted item, or *No Surface Style*. The pencil picks one; a magnifying glass opens the style in the [Styles](geometry-and-materials.md#styles) panel and X removes it |
| 5 | Presentation layer | The layer the item is on, or *No Presentation Layer*, with the same buttons |
| 6 | Shape aspect | The shape aspect the item belongs to, or *No Shape Aspect*. Shape aspects name the parts of a shape, such as the frame and the glazing of a window, so each can have its own material. The pencil assigns one, or a **NEW** one with a name and description |

For a mesh made of faces (a face set), the panel also says whether the item has UV and colour maps.

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-representations-representation-items"

### Representation Utilities

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-representations-representation-utilities-about"

Tools for advanced users, for rebuilding a representation in a different form. Closed by default, and only shown for an object whose mesh is an IFC representation.

![Screenshot gm-07 · Representation Utilities](images/gm-07-representation-utilities.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Manually Save Representation** | Writes the object's current mesh to the IFC file as its representation. Bonsai does this when you leave Edit Mode; this is for when it didn't |
| 2 | **Copy Mesh From Active To Selected** | Gives the selected objects the active object's representation |
| 3 | **Convert To Tessellation** | Rewrites the shape as a mesh of faces. This unassigns material layer and profile sets, which need an extrusion |
| 4 | **Convert To Rectangle Extrusion**, **Circle Extrusion**, **Arbitrary Extrusion**, **Arbitrary Extrusion With Voids** | Rewrites the shape as an extrusion of that kind of profile, if the mesh can be read as one |
| 5 | **Get Representation IFC Parameters** | Lists the numbers in the representation (an extrusion's depth, a profile's dimensions) with a field and a refresh button for each, to change them directly |

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-representations-representation-utilities"

## Geometric Relationships

### Vendor Workarounds

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-vendor-workarounds-about"

Options for how Bonsai writes meshes into the IFC file, for software that can't read some kinds of geometry. They're settings for the whole session, not the selected object: each applies to every mesh Bonsai writes while it's ticked.

![Screenshot gm-08 · Vendor Workarounds](images/gm-08-vendor-workarounds.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Force Faceted Breps** | Writes the shape as a faceted boundary representation instead of a lighter mesh type |
| 2 | **Force Triangulation** | Writes it as triangles only |
| 3 | **Force Presentation Style Assignment** | Writes styles the IFC2X3 way, for software that needs it |

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-vendor-workarounds"

### Space Boundary

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-space-boundary-about"

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-space-boundary"

### Presentation Layers

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-presentation-layers-about"

Presentation layers group shapes, as CAD layers do, so they can be shown or hidden together in software that uses them. They belong to the project; representations are put on them in the [Representations](geometry-and-materials.md#representations) panel.

![Screenshot gm-09 · The project's layers](images/gm-09-presentation-layers.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Layers Found* | How many layers the project has. The pencil (**Load Layers**) opens the list |
| 2 | Close (X) | Closes the list |
| 3 | Layer class | `IfcPresentationLayerAssignment`, or `IfcPresentationLayerWithStyle` for a layer that also sets visibility and styles |
| 4 | **Add Presentation Layer** (+) | Adds a layer |
| 5 | Layer list | Each layer. The diamond shows whether the active object's shape is on it (filled) or not; click it to put the shape on the layer or take it off. A layer with style also has toggles for **On**, **Frozen** and **Blocked** |
| 6 | **Select Layer Products** (arrow) | Selects every element with a shape on the highlighted layer |
| 7 | Edit (pencil) | Edits the layer's attributes (below) |
| 8 | Remove (X) | Deletes the layer |

![Screenshot gm-10 · Editing a layer](images/gm-10-presentation-layers-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Presentation Layer** (tick) | Saves the layer |
| 2 | Cancel (X) | Discards the changes |
| 3 | **Name**, **Description**, **Identifier** | The layer's attributes |

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-presentation-layers"

### Voids

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-voids-about"

Openings: the holes that doors and windows sit in, and any other cut through a wall, slab or roof. In IFC an opening is its own element that *voids* the wall, and the door that fills it is linked to the opening, not to the wall.

**For a wall** (or anything with openings):

![Screenshot gm-11 · A wall's openings and what fills them](images/gm-11-voids.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Opening** | Cuts openings in the selected wall, slab or roof, using the other selected objects as the shapes: doors, windows, existing openings or plain meshes. Greyed out until two objects are selected |
| 2 | Opening | Each opening in the element |
| 3 | Filling | What fills it, such as window `W01-01`, with a button to select it |
| 4 | **Remove Opening** (X) | Removes the opening, so the wall is whole again. A door or window in it stays where it is |
| 5 | *No Voids Filled* | Whether the element itself fills an opening. A wall doesn't |

**For a door or window:**

![Screenshot gm-12 · A window: the opening it fills, in which wall](images/gm-12-voids-window.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *No Openings* | A window has no openings of its own |
| 2 | **Voided Element** | The opening the window fills, and the wall that opening is in, each with a button to select it |

Select the opening itself (openings are hidden until you show them) and the panel shows **Remove Opening**, the elements that fill it with **Remove Filling** (X) for each, and the element it voids.

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-voids"

### Booleans

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-booleans-about"

Booleans are cuts made into a shape by another shape, as part of the representation, such as a wall clipped under a sloping roof. Unlike an opening, a boolean isn't an element of its own.

![Screenshot gm-13 · A wall with no booleans](images/gm-13-booleans.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Booleans Found* | How many booleans the shape has, and how many of them are manual |
| 2 | **Enable Editing Booleans** (import arrow) | Opens the boolean tools (below) |
| 3 | **Mark Booleans as Manual** (pin) | Marks every boolean in the shape as manual. Bonsai recalculates some booleans itself, such as a wall cut by a roof; a manual one is kept until you remove it |

**Enable Editing Booleans** works in item mode, where the parts of the shape can be selected one by one (switch to it from the Viewport header). It adds an operation (**Difference** to cut away, **Union** to add, **Intersection** to keep only the overlap), **Add Boolean** (+) to apply it to the selected IFC element using the other selected object as the cutting shape, **Select Boolean** (++shift++-click selects every level of nested booleans) and **Remove Boolean**.

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-booleans"

### Connections

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-connections-about"

How the element connects to others: a wall joined to another wall at its end, a wall resting on a slab. Walls get their connections when you join them; Bonsai uses them to trim and extend walls as they move.

![Screenshot gm-14 · A wall's connections](images/gm-14-connections.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Connection | The other element. The icon shows which side of the connection this element is on: a filled magnet when it's the one connecting (relating), an empty one when another element connects to it |
| 2 | Connection type | Where the connection is on this element: `ATSTART`, `ATEND`, `ATPATH` (somewhere along it) or none |
| 3 | **Select Connection** (arrow) | Selects the other element |
| 4 | **Remove Connection** (X) | Removes the connection. The walls stay where they are but no longer follow each other |

A connection that has a realising element (a weld, a bolt, a bracket) lists it under the connection, and the realising element itself shows which elements it connects. With none, the panel says *No connections found*.

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-connections"

### Space Boundaries

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-space-boundaries-about"

Space boundaries are the surfaces where a space meets a wall, slab or window: what energy analysis needs. This panel appears for a space, and a similar **Space Boundary** panel for a boundary itself.

![Screenshot gm-15 · Space Boundaries for a space](images/gm-15-space-boundaries.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Load Selected Space Boundaries** | Loads the boundaries of the selected spaces, as objects you can see in the Viewport |
| 2 | **Select All Space Boundaries** (arrow) | Selects them |

Once loaded, each boundary is listed with a button to load and select it. Selecting a boundary object shows its own **Space Boundary** panel: its relating space and related element (each with buttons to select it, its other boundaries, and the boundaries of elements of the same type), whether it's physical or virtual and internal or external (**Edit** changes these two), any inner boundaries, and **Update Boundary Geometry** to write a reshaped boundary back.

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-geometric-relationships-space-boundaries"

## Parametric Geometry

Bonsai's parametric tools build an element's shape from a few numbers and rebuild it whenever they change. The numbers are kept in the element's `BBIM_…` property set, so the element stays parametric when you save and reopen the file. Each panel appears only for the classes it suits.

The panels share a pattern: in their normal state they list the parameters, with a pencil to edit them and an X to remove the parametric behaviour (the shape stays, but no longer updates). While editing, the parameters become fields, the shape updates in the Viewport as you change them, and **Finish Editing** (tick) keeps the change or X discards it. An element of a suitable class that isn't parametric yet shows *No … Found* with a **+** to make it parametric.

### Array

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-array-about"

Copies the element in a row, a grid or along a line, and keeps the copies in step with the original. For any IFC element.

![Screenshot gm-16 · Array, for an element without one](images/gm-16-array.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *No Array Found* | The element isn't arrayed |
| 2 | **Add Array** (+) | Adds an array layer, and opens it for editing |

For an arrayed element, the panel shows the original (with **Regenerate Array**, **Select Array Parent** and **Select All Array Objects**), and each array layer with its count and its X, Y and Z offsets. Layers can be nested, so a row of copies can itself be copied into a grid. Editing a layer gives:

- **Count**: how many in all, the original included, so 3 makes two copies.
- **Method**: **Offset** (each copy is the given distance from the last) or **Distribute** (the copies are spread evenly up to the given distance).
- **Use Local Space**: measure the offsets along the element's own axes rather than the project's.
- **X**, **Y**, **Z**: the offsets, each with a button that takes the value from the 3D cursor.
- **Copy Array Properties**: another array to copy the settings from.

**Apply Array** turns the copies into independent elements; **Remove Array** removes the layer, optionally keeping its copies.

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-array"

### Stair

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-stair-about"

For stair flights. [Chapter 22](../v1-5-part-03/022.md) builds one.

![Screenshot gm-17 · A concrete stair flight's parameters](images/gm-17-stair.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Enable Editing Stair** (pencil) | Edits the parameters (below) |
| 2 | **Remove Stair** (X) | Removes the parametric stair. The flight keeps its last shape |
| 3 | Parameters | **Stair Type**, **Width**, **Height**, **Number of Treads**, **Tread Run**, nosing, slab and tread depths, and the first and last tread widths |
| 4 | Calculated values | Worked out from the parameters: **Number of Risers**, **Tread Rise**, **Length** and **Pitch** (as a percentage and in degrees). Check the rise and pitch against your building regulations |

![Screenshot gm-18 · Editing a stair](images/gm-18-stair-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Finish Editing** (tick) | Keeps the changes |
| 2 | Cancel (X) | Discards them |
| 3 | **Stair Type** | **Concrete** (a waist slab under the steps), **Wood / Steel** (separate treads) or **Generic** (a simple stepped solid) |
| 4 | **Width**, **Height** | The flight's width, and the height it climbs |
| 5 | **Total Length Target** | The length you'd like the flight to be. With the padlock closed, changing the number of treads or the tread run keeps the length near this; it can't always be met exactly |
| 6 | **Number of Treads**, **Tread Run** | How many treads, and how deep each is |
| 7 | **Nosing Length**, **Nosing Depth** | How far each tread overhangs the one below, and how thick the overhang is |
| 8 | **Base Slab Depth**, **Top Slab Depth**, **Has Top Nib**, **Tread Depth** | For concrete stairs, the thickness of the slab at the bottom and top, whether the top has a nib (a downstand at the landing), and the thickness of each tread |
| 9 | **Unlock First/Last Treads** | Normally the first and last treads use the tread run. Unlock to give them widths of their own |

Which fields appear depends on the stair type.

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-stair"

### Wall

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-wall-about"

For walls. Most wall editing happens in the Viewport, with the wall tool and its gizmos; this panel turns those gizmos on.

![Screenshot gm-19 · The Wall panel](images/gm-19-wall.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Wall** (pencil) | Shows gizmos in the Viewport for dragging the wall's ends, length and height |

![Screenshot gm-20 · While editing a wall](images/gm-20-wall-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Finish Editing** (tick) | Applies the edits |
| 2 | Cancel (X) | Discards them |

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-wall"

### Sverchok

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-sverchok-about"

For any IFC element. Sverchok is a free add-on for Blender that builds geometry from node graphs; with it, an element's shape can come from a graph.

![Screenshot gm-21 · Sverchok, with the add-on not installed](images/gm-21-sverchok.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Requires Sverchok Add-on* | Shown until Sverchok is installed |

With Sverchok installed, the panel offers **Create New Sverchok Graph** for the element, **Update Data From Sverchok** to rebuild the shape from the graph, **Delete Selected Sverchok Graph**, and **Import JSON** and **Export to JSON** to share graphs.

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-sverchok"

### Window

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-window-about"

For windows and window types. [Chapter 21](../v1-5-part-03/021.md) builds them.

![Screenshot gm-22 · A window's parameters](images/gm-22-window.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Enable Editing Window** (pencil) | Edits the parameters (below) |
| 2 | **Remove Window** (X) | Removes the parametric window |
| 3 | **Window Type**, **Overall Height**, **Overall Width** | The arrangement of panels and the window's outside size |
| 4 | Lining properties | The lining (the frame set into the wall opening) and the mullions and transoms between panels |
| 5 | Panel properties | The frame of each panel, one column per panel (`#0`, `#1` and so on) |

![Screenshot gm-23 · Editing a window](images/gm-23-window-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Finish Editing** (tick), Cancel (X) | Keep or discard the changes |
| 2 | **Window Type** | `SINGLE_PANEL`; `DOUBLE_PANEL_HORIZONTAL` or `DOUBLE_PANEL_VERTICAL`; or a three-panel layout: `TRIPLE_PANEL_BOTTOM`, `_TOP`, `_LEFT`, `_RIGHT`, `_HORIZONTAL` or `_VERTICAL` |
| 3 | **Overall Height**, **Overall Width** | The window's outside size |
| 4 | **Lining Depth**, **Lining Thickness**, **Lining Offset** | The lining's depth into the wall, its thickness, and how far it's set back from the outside face of the wall |
| 5 | **Lining to Panel Offset X**, **Y** | Where the panels sit within the lining |
| 6 | **Mullion Thickness**, **First Mullion Offset** (and second); **Transom Thickness**, **First Transom Offset** (and second) | The bars between panels, and their distance from the lining. Only those the window type needs are shown |
| 7 | **Frame Depth**, **Frame Thickness** | For each panel's own frame |
| 8 | **Lining Material**, **Panel Material**, **Glazing Material** | Materials for the parts of the window. The window's shape aspects carry them, so a single window can have several materials |

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-window"

### Door

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-door-about"

For doors and door types. The panel works like the window's.

![Screenshot gm-24 · A door's parameters](images/gm-24-door.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Enable Editing Door** (pencil) | Edits the parameters (below) |
| 2 | **Remove Door** (X) | Removes the parametric door |
| 3 | **Door Operation Type**, **Overall Height**, **Overall Width** | How the door opens, and its outside size |
| 4 | Lining properties | The lining, transom, casing (the architrave around the opening) and threshold |
| 5 | Panel properties | The door leaf |

![Screenshot gm-25 · Editing a door](images/gm-25-door-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Finish Editing** (tick), Cancel (X) | Keep or discard the changes |
| 2 | **Door Operation Type** | `SINGLE_SWING_LEFT` or `_RIGHT`; `DOUBLE_SWING_LEFT` or `_RIGHT` (swings both ways); `DOUBLE_DOOR_SINGLE_SWING` (two leaves); `SLIDING_TO_LEFT` or `_RIGHT`; `DOUBLE_DOOR_SLIDING` |
| 3 | **Overall Height**, **Overall Width** | The door's outside size |
| 4 | **Lining Depth**, **Lining Thickness**, **Lining Offset**, **Lining to Panel Offset X**, **Y** | As for a window |
| 5 | **Transom Thickness** | Above 0, adds a transom, with a **Transom Offset** from the bottom of the opening. A window frame thickness and depth then appear for the light above |
| 6 | **Casing Thickness**, **Casing Depth** | Above 0, with the lining offset at 0, adds a casing |
| 7 | **Threshold Thickness**, **Threshold Depth**, **Threshold Offset** | Above 0, adds a threshold |
| 8 | **Panel Depth**, **Panel Width Ratio** | The leaf's thickness, and its width as a share of the clear opening (for two leaves of different widths) |
| 9 | **Lining Material**, **Panel Framing Material** | Materials for the parts. A door with glazing also has a glazing material |

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-door"

### Railing

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-railing-about"

For railings and railing types. A railing follows a path you draw in the Viewport.

![Screenshot gm-26 · A railing's parameters](images/gm-26-railing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Enable Editing Railing** (pencil) | Edits the parameters (below) |
| 2 | **Copy Railing Parameters from Active to Selected** | Gives the other selected railings these parameters |
| 3 | **Edit Railing** (path) | Edits the path in the Viewport. A tick and an X then keep or discard it |
| 4 | **Flip Railing Path Order** | Reverses the path, which changes which side the supports are on |
| 5 | **Remove Railing** (X) | Removes the parametric railing |
| 6 | Parameters | The railing type and its sizes |

![Screenshot gm-27 · Editing a railing](images/gm-27-railing-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Finish Editing** (tick), Cancel (X) | Keep or discard the changes |
| 2 | **Railing Type** | `FRAMELESS_PANEL` (a glass panel) or `WALL_MOUNTED_HANDRAIL` |
| 3 | **Height**, **Thickness**, **Spacing** | For a frameless panel: its height, its thickness, and the gap between panels |

A wall-mounted handrail has other fields: **Railing Diameter**; **Clear Width** (from the wall); **Terminal Type**, how the ends finish: `180` (turned back), `TO_WALL`, `TO_FLOOR`, `TO_END_POST`, `TO_END_POST_AND_FLOOR` or `NONE`; and **Use Manual Supports** with **Support Spacing**, for supports at every corner of the path or evenly spaced.

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-railing"

### Roof

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-roof-about"

For roofs and roof types. A roof is generated from a footprint path, with every edge sloping. [Chapter 19](../v1-5-part-03/019.md) builds one.

![Screenshot gm-28 · A roof's parameters](images/gm-28-roof.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Enable Editing Roof** (pencil) | Edits the parameters (below) |
| 2 | **Copy Roof Parameters from Active to Selected** | Gives the other selected roofs these parameters. Greyed out with only one selected |
| 3 | **Edit Roof** (path) | Edits the footprint in the Viewport |
| 4 | **Remove Roof** (X) | Removes the parametric roof |
| 5 | Parameters | The roof type and its sizes |

![Screenshot gm-29 · Editing a roof](images/gm-29-roof-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Finish Editing** (tick), Cancel (X) | Keep or discard the changes |
| 2 | **Roof Type** | `HIP/GABLE ROOF`, the only type so far. Every edge of the footprint slopes, making hips; [Chapter 19](../v1-5-part-03/019.md#gables) shows how to turn an edge into a gable |
| 3 | **Roof Generation Method** | **ANGLE**: the slope is set and the height follows. **HEIGHT**: the height is set (a **Height** field replaces the angle) and the slope follows |
| 4 | **Roof Thickness**, **Rafter Edge Angle** | The roof's thickness, and the angle of its edges at the eaves (90° cuts them vertical) |
| 5 | **Slope Angle**, **Slope %** | The slope, in degrees or as a percentage; change either |

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-roof"

### External Parametric Geometry

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-external-parametric-geometry-about"

For any mesh object. The shape can come from Blender's own Geometry Nodes, or from an IFC Sverchok graph, with the node group's inputs as parameters.

![Screenshot gm-30 · External Parametric Geometry](images/gm-30-external-parametric-geometry.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Edit (pencil) | Opens the options: **Geometry Source** (**Geometry Nodes** or **IFC Sverchok**), the node group to use, and its inputs. The tick (**Apply External Parametric Geometry**) applies the result to the element; X closes the options |

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-parametric-geometry-external-parametric-geometry"

## Object Materials

### Object Material

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-object-materials-object-material-about"

The material of the selected element or type. A material can be a single material, or a set: **layers** (for walls and slabs, each with a thickness), **profiles** (for beams and columns, each with a cross-section), **constituents** (named parts, such as a window's frame and glazing) or a **list**. An element usually inherits its material from its type; the element then holds a *usage* that says how the type's set is applied, such as which side of the wall the layers start from.

**An element with a material from its type:**

![Screenshot gm-31 · A wall's material layers, inherited from its type](images/gm-31-object-material.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Inherited Material* | The type's material set the element inherits. If the element has its own material instead, this says the type's material is overridden |
| 2 | Material class | What the element holds: here `IfcMaterialLayerSetUsage`, the usage of the type's layer set |
| 3 | **Select Material In Materials UI** (magnifying glass) | Opens the material in the [Materials](geometry-and-materials.md#materials) panel |
| 4 | **Enable Editing Assigned Material** (pencil) | Edits the material. For a usage, that's the usage's own settings; edit the type to change the layers |
| 5 | **Unassign Material** (X) | Removes the material. For an element that inherits it, this unassigns it from the type, which affects every element of the type |
| 6 | Set details | The set's **Name**, its **Total Thickness\*** (the sum of the layers, worked out by Bonsai), and the **Offset From Reference Line**: where the layers start relative to the wall's axis |
| 7 | **Material Layers** | The layers in order, from the *Interior* side to the *Exterior*, each with its thickness, name and material. Click a material to select every element that uses it |
| 8 | **Material Set Item Property Sets** | Property sets of one layer (or profile, or constituent) of the set, such as a layer's thermal properties. Edit a layer to see them |

**The type itself**, where the set is defined:

![Screenshot gm-32 · The wall type's layer set](images/gm-32-object-material-type.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Material class | `IfcMaterialLayerSet`: the set itself, not a usage |
| 2 | Buttons | Select in Materials UI, edit (below) and unassign, as above |
| 3 | Set details | Name and total thickness |
| 4 | **Material Layers** | The layers, in their stored order |
| 5 | **Material Set Item Property Sets** | Open here, with *No Material Set Item Edited* until a layer is being edited |

**Editing the set:**

![Screenshot gm-33 · Editing the wall type's layers](images/gm-33-object-material-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Assigned Material** (tick) | Saves the set's attributes |
| 2 | Cancel (X) | Stops editing |
| 3 | **LayerSetName**, **Description** | The set's attributes |
| 4 | Material, **Add Layer** (+) | Adds a layer of the material picked. Layers are listed from the origin side, so a new layer goes at the end |
| 5 | Up and down arrows | **Reorder Material Set Item**: move a layer up or down |
| 6 | **Enable Editing Material Set Item** (pencil) | Edits the layer: its material, thickness, name and whether it's ventilated. **Save Changes** (tick) keeps it |
| 7 | **Duplicate Layer** | Adds a copy of the layer next to it |
| 8 | Remove (X) | Removes the layer |

For a profile set, the editing row picks a profile and a material for each new profile, and each item has a button to change its profile. With no profiles in the project, the panel offers **Add Profile** instead.

**A column, with a profile set:**

![Screenshot gm-34 · A column's material profile set, inherited from its type](images/gm-34-object-material-profile-set.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Material class | `IfcMaterialProfileSetUsage` |
| 2 | **Cardinal Point** | Which point of the profile lies on the column's axis, such as *mid-depth centre* |
| 3 | **Material Profiles** | Each profile in the set, with its material |

**An element with no material:**

![Screenshot gm-35 · Assigning a material](images/gm-35-object-material-none.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Material type | What to assign: `IfcMaterial`, `IfcMaterialLayerSet`, `IfcMaterialProfileSet`, `IfcMaterialConstituentSet` or `IfcMaterialList` |
| 2 | Material | Which one. For a set, a new set is made with this material as its first item |
| 3 | **Assign Material** (+) | Assigns it to the selected elements |

With no materials in the project at all, the panel says *No Materials Available* and offers **Add Material** (+).

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-object-materials-object-material"

#### Material Set Item Property Sets

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-object-materials-object-material-material-set-item-property-sets-about"

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-object-materials-object-material-material-set-item-property-sets"

## Materials

The project's materials and material sets.

![Screenshot gm-36 · Before loading](images/gm-36-materials.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Materials* | How many there are of the kind picked |
| 2 | Kind | `IfcMaterial`, or one of the set classes |
| 3 | **Load Materials** (import arrow) | Opens the list (below) |

![Screenshot gm-37 · The materials, with one highlighted](images/gm-37-materials-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Close (X) | Closes the list |
| 2 | **Add Material** (+) | Adds a material. For a set class, **Add Material Set** adds a set, with a default material as a placeholder |
| 3 | **Duplicate Material** | Copies the highlighted material |
| 4 | **Select By Material** (arrow) | Selects every element that uses it |
| 5 | **Assign Material To Selected** (brush) | Assigns it to the selected elements. For a set, elements get a usage automatically |
| 6 | **Enable Editing Material** (pencil) | Edits its attributes (below) |
| 7 | **Enable Editing Material Style** (sphere) | Picks a style to show the material with, for a context: **Assign Style** (tick) to save |
| 8 | **Remove Material** (X) | Deletes it |
| 9 | Material list | The materials, grouped by **Category** (click a category to open it; ++shift++-click opens them all). A sphere on the right means the material has a style; the number is how many elements use it. Double-click a name to rename it |
| 10 | Material styles | The styles the highlighted material uses, by context, with a button to open each in the [Styles](geometry-and-materials.md#styles) panel and X to unassign it |
| 11 | **Material Property Sets** | Property sets of the highlighted material, such as `Pset_MaterialCommon` with its density. Pick a set and click **+**, as for an element |
| 12 | **Material Classifications** | Classification references for the material, as for an element |

![Screenshot gm-38 · Editing a material](images/gm-38-materials-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Name**, **Description**, **Category** | The material's attributes. The category groups it in the list |
| 2 | **Save Material** (tick) | Saves them |
| 3 | Cancel (X) | Discards the changes |

### Materials

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-materials-materials-about"

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-materials-materials"

#### Material Property Sets

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-materials-materials-material-property-sets-about"

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-materials-materials-material-property-sets"

#### Material Classifications

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-materials-materials-material-classifications-about"

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-materials-materials-material-classifications"

## Styles

Styles give shapes their colour and appearance: in IFC, a surface style says how a surface looks, and is assigned to representation items or to materials. This panel manages the project's styles.

![Screenshot gm-39 · Before loading](images/gm-39-styles.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Styles* | How many styles of the kind picked |
| 2 | Kind | `IfcCurveStyle` (lines), `IfcFillAreaStyle` (hatches), `IfcSurfaceStyle` (surfaces) or `IfcTextStyle` (text) |
| 3 | **Load Styles** (import arrow) | Opens the list (below) |

![Screenshot gm-40 · The surface styles](images/gm-40-styles-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Close (X) | Closes the list |
| 2 | **Enable Add Presentation Style** (+) | Adds a style: give a **Name**, and for a surface style its **Class** and **Colour**, then **Save New Style** |
| 3 | **Duplicate Style** | Copies the highlighted style |
| 4 | **Select By Style** (arrow) | Selects every element that uses it |
| 5 | **Assign Style To Selected** (brush) | Gives the selected elements' active representations this style |
| 6 | **Save UV To Style** | Saves the active object's UV map to the style's texture, so a texture lines up |
| 7 | Edit (pencil) | Edits the style's own attributes (below) |
| 8 | **Remove Style** (X) | Deletes the style |
| 9 | Style list | Each style with its colour, how many elements use it, and an icon for each style element it has: the same icons as on the **Surface Style Element** buttons below. Double-click a name to rename it |
| 10 | Viewport style | **Shading** (the IFC colours) or **External** (a Blender material linked from a .blend file), for every object in the scene. The refresh button updates the current material to match |
| 11 | Status | What the Viewport is showing: its shading mode, the selected object and whether it has UVs, and which style element is in use |
| 12 | **Suggest Shade from External Style**, **Toggle Flat/Pretty** | Make a plain colour from an external style (++alt++-click: for every style); switch between the IFC colours (Flat) and the external .blend look (Pretty) for every style (++shift++-click: this one only) |
| 13 | **Surface Style Element** | The parts of the surface style, each edited on its own: **Shade** (a plain colour), **Render** (colours for rendering), **Texture**, **Lighting**, **Refract** and **External** (a link to a .blend material) |

![Screenshot gm-41 · Editing a style's attributes](images/gm-41-styles-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Name** | The style's name |
| 2 | **Side** | Which side of a surface it applies to: **POSITIVE**, **NEGATIVE** or **BOTH** |
| 3 | **Save Attributes** (tick), Cancel (X) | Keep or discard the changes |

**Editing a style element:** click one of the **Surface Style Element** buttons. Shade, for example:

![Screenshot gm-45 · Editing the shading of a style](images/gm-45-styles-shading.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Surface Colour** | The colour. Click it for Blender's colour picker |
| 2 | **Transparency** | From 0 (opaque) to 1 (invisible) |
| 3 | **Save Shading Style** (tick) | Saves it |
| 4 | **Remove** (X), Cancel (X) | Remove this element from the style, or stop editing |

**Render** adds a reflectance method and its colours (diffuse, specular and so on), **Texture** the image files and how they map, **Lighting** and **Refract** the values those elements hold, and **External** a .blend file and the material in it, with **Browse External Style** to pick them.

### Styles

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-styles-styles-about"

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-styles-styles"

## Profiles

Named profiles: the cross-sections that beams, columns and members are extruded from, and that material profile sets use.

![Screenshot gm-42 · Before loading](images/gm-42-profiles.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Named Profiles* | How many named profiles the project has |
| 2 | **Load Profiles** (import arrow) | Opens the list (below) |

![Screenshot gm-43 · The project's profiles](images/gm-43-profiles-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Preview | The highlighted profile's shape |
| 2 | Close (X) | Closes the list |
| 3 | Profile class | The kind of profile to add: a parametric one such as `IfcIShapeProfileDef` or `IfcRectangleProfileDef`, or `IfcArbitraryClosedProfileDef` for any outline |
| 4 | Object | For an arbitrary profile, a flat mesh object to take the outline from |
| 5 | **Add Profile** (+) | Adds the profile |
| 6 | **Duplicate Profile**, **Select by Profile** (arrow) | Copy the highlighted profile; select every element that uses it |
| 7 | Edit (pencil) | Edits its parameters (below). An arbitrary profile also has a button to edit its outline in the Viewport |
| 8 | **Remove Profile Definition** (X) | Deletes it |
| 9 | Profile list | Each profile, by name and class |
| 10 | **Filter Material Profiles** | Shows only the profiles used in material profile sets |
| 11 | Users | How many things in the project refer to the highlighted profile |
| 12 | **Profile Property Sets** | Property sets of the profile, as for an element. Edit a profile to use them |

![Screenshot gm-44 · Editing a rectangle profile](images/gm-44-profiles-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Profile** (tick), Cancel (X) | Keep or discard the changes |
| 2 | **ProfileType** | `AREA` for a solid section, `CURVE` for an outline only |
| 3 | **ProfileName** | Its name |
| 4 | Dimensions | The parameters of the profile class: **XDim** and **YDim** for a rectangle; depth, width and thicknesses for an I-section, and so on. Every element using the profile updates when you save |
| 5 | **Profile Property Sets** | Open while editing: pick a set and click **+** |

### Profiles

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-profiles-profiles-about"

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-profiles-profiles"

#### Profile Property Sets

--8<-- "reference/geometry-and-materials.md:geometry-and-materials-profiles-profiles-profile-property-sets-about"

??? info "Buttons and settings"

    --8<-- "reference/geometry-and-materials.md:geometry-and-materials-profiles-profiles-profile-property-sets"

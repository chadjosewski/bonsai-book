---
shots:
- id: ss-01
  file: images/ss-01-services-and-systems-tab.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_services', 'BIM_PT_tab_zones', 'BIM_PT_tab_solar_analysis', 'BIM_PT_tab_lighting'], ['BIM_PT_flow_controls', 'BIM_PT_ports', 'BIM_PT_systems', 'BIM_PT_tab_lighting', 'BIM_PT_tab_services', 'BIM_PT_tab_solar_analysis', 'BIM_PT_tab_zones'], [])
    o = bpy.data.objects["IfcDuctSegment/DuctSegment"]; C.select(o)
    C.pscroll(-3000)
- id: ss-02
  file: images/ss-02-systems.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_services'], ['BIM_PT_systems', 'BIM_PT_tab_services'], [])
    o = bpy.data.objects["IfcDuctSegment/DuctSegment"]; C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_systems'])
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
      - 280
      r: 20
    - badge: '3'
      at:
      - 20
      - 425
      r: 20
    - badge: '4'
      at:
      - 1082
      - 381
      r: 20
    - badge: '5'
      at:
      - 1142
      - 381
      r: 20
    - badge: '6'
      at:
      - 20
      - 497
      r: 20
    - badge: '7'
      at:
      - 1200
      - 497
      r: 20
- id: ss-03
  file: images/ss-03-systems-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_services'], ['BIM_PT_systems', 'BIM_PT_tab_services'], [])
    o = bpy.data.objects["IfcDuctSegment/DuctSegment"]; C.select(o)
    C.op("load_systems")
    sp = tool.System.get_system_props()
    s = next(x for x in tool.Ifc.get().by_type("IfcDistributionSystem") if x.Name.startswith("SA-01"))
    sp.active_group_index = next(i for i, x in enumerate(sp.systems) if x.ifc_definition_id == s.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_systems'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_system_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 1040
      - 497
      r: 20
    - badge: '2'
      at:
      - 1200
      - 497
      r: 20
    - badge: '3'
      at:
      - 20
      - 569
      r: 20
    - badge: '4'
      at:
      - 852
      - 611
      r: 20
    - badge: '5'
      at:
      - 909
      - 611
      r: 20
    - badge: '6'
      at:
      - 968
      - 611
      r: 20
    - badge: '7'
      at:
      - 1026
      - 611
      r: 20
    - badge: '8'
      at:
      - 1083
      - 611
      r: 20
    - badge: '9'
      at:
      - 1142
      - 611
      r: 20
    - badge: '10'
      at:
      - 20
      - 740
      r: 20
- id: ss-04
  file: images/ss-04-systems-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_services'], ['BIM_PT_systems', 'BIM_PT_tab_services'], [])
    o = bpy.data.objects["IfcDuctSegment/DuctSegment"]; C.select(o)
    C.op("load_systems")
    sp = tool.System.get_system_props()
    s = next(x for x in tool.Ifc.get().by_type("IfcDistributionSystem") if x.Name.startswith("SA-01"))
    sp.active_group_index = next(i for i, x in enumerate(sp.systems) if x.ifc_definition_id == s.id())
    C.op("enable_editing_system", system=s.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_systems'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_system")
    C.op("disable_system_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 999
      r: 20
    - badge: '2'
      at:
      - 20
      - 1360
      r: 20
    - badge: '3'
      at:
      - 1083
      - 611
      r: 20
    - badge: '4'
      at:
      - 1142
      - 611
      r: 20
- id: ss-05
  file: images/ss-05-ports.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_services'], ['BIM_PT_ports', 'BIM_PT_tab_services'], [])
    o = bpy.data.objects["IfcDuctSegment/DuctSegment"]; C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_ports'])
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
      - 960
      - 164
      r: 20
    - badge: '3'
      at:
      - 1020
      - 164
      r: 20
    - badge: '4'
      at:
      - 1078
      - 164
      r: 20
    - badge: '5'
      at:
      - 1137
      - 164
      r: 20
    - badge: '6'
      at:
      - 20
      - 280
      r: 20
    - badge: '7'
      at:
      - 20
      - 381
      r: 20
- id: ss-06
  file: images/ss-06-ports-shown.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_services'], ['BIM_PT_ports', 'BIM_PT_tab_services'], [])
    o = bpy.data.objects["IfcDuctSegment/DuctSegment"]; C.select(o)
    C.op("show_ports")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_ports'])
    C.pscroll(-3000)
  teardown: |
    for o in list(bpy.data.objects):
        e = tool.Ifc.get_entity(o)
        if e and e.is_a("IfcDistributionElement"):
            C.select(o)
            try:
                C.op("hide_ports")
            except Exception:
                pass
  annotate:
    items:
    - badge: '1'
      at:
      - 66
      - 314
      r: 20
    - badge: '2'
      at:
      - 126
      - 314
      r: 20
    - badge: '3'
      at:
      - 182
      - 314
      r: 20
    - badge: '4'
      at:
      - 316
      - 314
      r: 20
    - badge: '5'
      at:
      - 449
      - 314
      r: 20
    - badge: '6'
      at:
      - 509
      - 314
      r: 20
    - badge: '7'
      at:
      - 639
      - 314
      r: 20
    - badge: '8'
      at:
      - 771
      - 314
      r: 20
    - badge: '9'
      at:
      - 977
      - 314
      r: 20
- id: ss-07
  file: images/ss-07-port.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_services'], ['BIM_PT_port', 'BIM_PT_tab_services'], [])
    o = bpy.data.objects["IfcDuctSegment/DuctSegment"]; C.select(o)
    C.op("show_ports")
    import ifcopenshell.util.system as S
    duct = tool.Ifc.get_entity(o)
    port = next(p for p in S.get_ports(duct) if S.get_connected_port(p))
    C.select(tool.Ifc.get_object(port))
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_port'])
    C.pscroll(-3000)
  teardown: |
    for o in list(bpy.data.objects):
        e = tool.Ifc.get_entity(o)
        if e and e.is_a("IfcDistributionElement"):
            C.select(o)
            try:
                C.op("hide_ports")
            except Exception:
                pass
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
      - 75
      - 322
      r: 20
    - badge: '4'
      at:
      - 132
      - 322
      r: 20
    - badge: '5'
      at:
      - 188
      - 322
      r: 20
    - badge: '6'
      at:
      - 440
      - 322
      r: 20
    - badge: '7'
      at:
      - 495
      - 322
      r: 20
    - badge: '8'
      at:
      - 745
      - 322
      r: 20
    - badge: '9'
      at:
      - 1143
      - 322
      r: 20
- id: ss-08
  file: images/ss-08-flow-controls.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_services'], ['BIM_PT_flow_controls', 'BIM_PT_tab_services'], [])
    o = bpy.data.objects["IfcDuctSegment/DuctSegment"]; C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_flow_controls'])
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
- id: ss-09
  file: images/ss-09-zones.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_zones'], ['BIM_PT_tab_zones', 'BIM_PT_zones'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_zones'])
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
- id: ss-10
  file: images/ss-10-zones-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_zones'], ['BIM_PT_tab_zones', 'BIM_PT_zones'], ['BIM_PT_zone_classifications', 'BIM_PT_zone_psets'])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_zones")
    zp = tool.System.get_zone_props()
    z = next(x for x in tool.Ifc.get().by_type("IfcZone") if x.Name == "Office tenancy")
    zp.active_zone_index = next(i for i, x in enumerate(zp.zones) if x.ifc_definition_id == z.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_zones'])
    C.pscroll(-3000)
  teardown: |
    C.op("unload_zones")
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 135
      r: 20
    - badge: '2'
      at:
      - 852
      - 250
      r: 20
    - badge: '3'
      at:
      - 909
      - 250
      r: 20
    - badge: '4'
      at:
      - 968
      - 250
      r: 20
    - badge: '5'
      at:
      - 1026
      - 250
      r: 20
    - badge: '6'
      at:
      - 1083
      - 250
      r: 20
    - badge: '7'
      at:
      - 1142
      - 250
      r: 20
    - badge: '8'
      at:
      - 20
      - 380
      r: 20
    - badge: '9'
      at:
      - 20
      - 660
      r: 20
    - badge: '10'
      at:
      - 20
      - 732
      r: 20
- id: ss-11
  file: images/ss-11-zones-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_zones'], ['BIM_PT_tab_zones', 'BIM_PT_zones'], ['BIM_PT_zone_classifications', 'BIM_PT_zone_psets'])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_zones")
    zp = tool.System.get_zone_props()
    z = next(x for x in tool.Ifc.get().by_type("IfcZone") if x.Name == "Office tenancy")
    zp.active_zone_index = next(i for i, x in enumerate(zp.zones) if x.ifc_definition_id == z.id())
    C.op("enable_editing_zone", zone=z.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_zones'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_zone")
    C.op("unload_zones")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 639
      r: 20
    - badge: '2'
      at:
      - 20
      - 1000
      r: 20
    - badge: '3'
      at:
      - 1200
      - 1000
      r: 20
- id: ss-12
  file: images/ss-12-active-object-zones.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_zones'], ['BIM_PT_active_object_zones', 'BIM_PT_tab_zones'], [])
    o = C.obj("IfcSpace", "1.01"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_active_object_zones'])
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
      - 1076
      - 164
      r: 20
    - badge: '3'
      at:
      - 1136
      - 164
      r: 20
- id: ss-13
  file: images/ss-13-active-object-zones-none.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_zones'], ['BIM_PT_active_object_zones', 'BIM_PT_tab_zones'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_active_object_zones'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
- id: ss-14
  file: images/ss-14-solar-access.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_solar_analysis'], ['BIM_PT_solar', 'BIM_PT_tab_solar_analysis'], [])
    o = C.obj("IfcWall"); C.select(o)
    sp = tool.Blender.get_solar_props()
    sp.coordinates = "49.0079, 8.4052"
    sp.year, sp.month, sp.day, sp.hour, sp.minute = 2026, 6, 21, 12, 0
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_solar'])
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
      - 208
      r: 20
    - badge: '3'
      at:
      - 20
      - 280
      r: 20
    - badge: '4'
      at:
      - 20
      - 352
      r: 20
    - badge: '5'
      at:
      - 20
      - 424
      r: 20
    - badge: '6'
      at:
      - 1200
      - 496
      r: 20
    - badge: '7'
      at:
      - 20
      - 568
      r: 20
    - badge: '8'
      at:
      - 20
      - 640
      r: 20
    - badge: '9'
      at:
      - 20
      - 712
      r: 20
    - badge: '10'
      at:
      - 20
      - 798
      r: 20
    - badge: '11'
      at:
      - 20
      - 883
      r: 20
    - badge: '12'
      at:
      - 1200
      - 883
      r: 20
    - badge: '13'
      at:
      - 20
      - 1051
      r: 20
    - badge: '14'
      at:
      - 1200
      - 1051
      r: 20
    - badge: '15'
      at:
      - 20
      - 1123
      r: 20
    - badge: '16'
      at:
      - 20
      - 1195
      r: 20
- id: ss-15
  file: images/ss-15-radiance-exporter.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_lighting'], ['BIM_PT_radiance_exporter', 'BIM_PT_tab_lighting'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_radiance_exporter'])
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
      - 351
      r: 20
    - badge: '4'
      at:
      - 20
      - 645
      r: 20
    - badge: '5'
      at:
      - 1200
      - 510
      r: 20
    - badge: '6'
      at:
      - 20
      - 868
      r: 20
    - badge: '7'
      at:
      - 1200
      - 868
      r: 20
    - badge: '8'
      at:
      - 20
      - 939
      r: 20
    - badge: '9'
      at:
      - 20
      - 1129
      r: 20
    - badge: '10'
      at:
      - 20
      - 1329
      r: 20
    - badge: '11'
      at:
      - 20
      - 1411
      r: 20
    - badge: '12'
      at:
      - 20
      - 1497
      r: 20
    - badge: '13'
      at:
      - 20
      - 1569
      r: 20
    - badge: '14'
      at:
      - 20
      - 1640
      r: 20
    - badge: '15'
      at:
      - 20
      - 1744
      r: 20
    - badge: '16'
      at:
      - 20
      - 1816
      r: 20
    - badge: '17'
      at:
      - 20
      - 1920
      r: 20
    - badge: '18'
      at:
      - 20
      - 1992
      r: 20
    - badge: '19'
      at:
      - 20
      - 2149
      r: 20
- id: ss-16
  file: images/ss-16-radiance-exporter-materials.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_lighting'], ['BIM_PT_radiance_exporter', 'BIM_PT_tab_lighting'], [])
    o = C.obj("IfcWall"); C.select(o)
    import ifcopenshell.api
    f = tool.Ifc.get()
    for s in f.by_type("IfcSurfaceStyle"):
        if s.Name in ("Concrete", "Masonry", "Plaster") and not any(x.is_a("IfcSurfaceStyleRendering") for x in s.Styles):
            c = next(x for x in s.Styles if x.is_a("IfcSurfaceStyleShading")).SurfaceColour
            ifcopenshell.api.run("style.add_surface_style", f, style=s, ifc_class="IfcSurfaceStyleRendering", attributes={
                "SurfaceColour": {"Name": None, "Red": c.Red, "Green": c.Green, "Blue": c.Blue}, "ReflectanceMethod": "NOTDEFINED"})
    rp = tool.Blender.get_radiance_exporter_props()
    rp.should_load_from_memory = True
    C.op("refresh_ifc_materials")
    rp.active_material_index = 0
    rp.category = "Wall"
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_radiance_exporter'])
    C.pscroll(-3000)
  teardown: |
    rp = tool.Blender.get_radiance_exporter_props()
    rp.materials.clear()
    rp.should_load_from_memory = False
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 453
      r: 20
    - badge: '2'
      at:
      - 1027
      - 409
      r: 20
    - badge: '3'
      at:
      - 20
      - 798
      r: 20
    - badge: '4'
      at:
      - 20
      - 856
      r: 20
    - badge: '5'
      at:
      - 20
      - 928
      r: 20
- id: ss-17
  file: images/ss-17-solar-access-shadows.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SERVICES")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_solar_analysis'], ['BIM_PT_solar', 'BIM_PT_tab_solar_analysis'], [])
    o = C.obj("IfcWall"); C.select(o)
    sp = tool.Blender.get_solar_props()
    sp.coordinates = "49.0079, 8.4052"
    sp.year, sp.month, sp.day, sp.hour, sp.minute = 2026, 6, 21, 12, 0
    sp["shadow_mode"] = 1
    sp["display_sun_path"] = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_solar'])
    C.pscroll(-3000)
  teardown: |
    sp = tool.Blender.get_solar_props()
    sp["shadow_mode"] = 0
    sp["display_sun_path"] = False
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 1110
      r: 20
    - badge: '2'
      at:
      - 20
      - 1254
      r: 20
---

<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-09.
Using a newer release? Panels move between versions; see [This edition](../about/edition.md).
</div>

# Services and Systems

The **Services and Systems** tab is for what runs through the building and what groups it: distribution systems such as ductwork, with the ports that connect their elements; zones of spaces; sun and shadow studies; and the export to the Radiance lighting simulator. This page covers every panel on the tab, in every state each panel can be in, with every button, field and list.

To open the tab, click its icon (a fan, fifth in the row) at the top of the Properties editor, or pick **Services and Systems** from the drop-down under the icons.

![Screenshot ss-01 · The tab for a duct, with the Services panels open](images/ss-01-services-and-systems-tab.png){ width="610" }

The tab has four groups of panels:

- **Services**: systems, and the ports and flow controls of the selected element. All four panels start closed.
- **Zones**: the project's zones, and the zones the selected element is in.
- **Solar Analysis**: the sun's position, sun paths and shadows.
- **Lighting**: the Radiance exporter. Starts closed.

[Chapter 38](../part-6-model-to-site/38-services-and-systems/index.md) draws the supply-air run shown on this page and puts it in a system; [Chapter 21](../part-3-building-elements/21-spaces-and-zones/index.md) makes the two tenancy zones.

## Services

### Systems

--8<-- "reference/services-and-systems.md:services-and-systems-services-systems-about"

A system groups the elements that work together to carry something: air, water, power, data.

![Screenshot ss-02 · For a duct in the SA-01 system, before loading](images/ss-02-systems.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Should Draw Decorations** | Draws a line through each element of a system in the Viewport, from port to port, marking the flow direction where it's set, so you can follow the run. It draws the systems of the selected element, or else the active system, or else just what the selected element is connected to |
| 2 | *Active system* | The system last picked with a select arrow, with its own select arrow and X. *No active system is selected* until then |
| 3 | *Active object systems* | The systems the selected element is in. *No System associated with active object* if none |
| 4 | **Select System Products** (arrow) | Selects every element in that system and makes it the active system |
| 5 | **Unassign System** (X) | Takes the selected elements out of that system |
| 6 | *Systems Found in Project* | How many systems the project has. Zones are counted too: an `IfcZone` is a kind of system |
| 7 | **Load Systems** (import arrow) | Opens the list (below) |

![Screenshot ss-03 · The systems, with SA-01 highlighted](images/ss-03-systems-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add System** (+) | Adds a system of the class picked below |
| 2 | Close (X) | Closes the list |
| 3 | Class | The kind of system **Add System** makes: `IfcDistributionSystem` (the usual one), `IfcDistributionCircuit` (an electrical circuit), `IfcBuildingSystem` (such as a façade or a frame), `IfcZone`, and in IFC4X3 `IfcBuiltSystem` |
| 4 | **Add System** (+), on the row | Adds a system inside the highlighted one, as a sub-system |
| 5 | **Select System Products** (arrow) | Selects every element in the highlighted system and makes it the active system |
| 6 | **Assign System** (filled diamond) | Adds the selected elements to it. Elements that can't belong to that kind of system are skipped |
| 7 | **Unassign System** (hollow diamond) | Takes the selected elements out of it |
| 8 | **Enable Editing System** (pencil) | Edits its attributes (below) |
| 9 | **Remove System** (X) | Deletes the system. Its elements stay |
| 10 | System list | Every system and zone, with sub-systems under their parent (click the triangle to open one). Double-click a name to rename it |

![Screenshot ss-04 · Editing SA-01](images/ss-04-systems-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Attributes | The system's **GlobalId**, **Name**, **Description**, **ObjectType** and **LongName** |
| 2 | **PredefinedType** | What the system carries, such as `VENTILATION`, `DOMESTICCOLDWATER`, `ELECTRICAL` or `DRAINAGE` |
| 3 | **Edit System** (tick) | Saves the attributes. It takes the place of the pencil while you edit |
| 4 | Cancel (X) | Discards the changes |

??? info "Buttons and settings"

    --8<-- "reference/services-and-systems.md:services-and-systems-services-systems"

### Ports

--8<-- "reference/services-and-systems.md:services-and-systems-services-ports-about"

A port is a connection point on a distribution element, such as each end of a duct. Elements are connected through their ports, and each port has a flow direction. The panel appears when a distribution element is selected, such as a duct, pipe, fitting or terminal, or its type. Starts closed.

![Screenshot ss-05 · A duct's two ports, hidden](images/ss-05-ports.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Ports Found* | How many ports the element has |
| 2 | **Connect MEP Elements** (plug) | With two elements selected, joins them at their closest ports, moving them to meet |
| 3 | **Show Ports** (eye) | Shows the element's ports, and those of what it's connected to, as small objects you can select |
| 4 | **Hide Ports** | Hides them again |
| 5 | **Add Port** (+) | Adds a port at the 3D cursor |
| 6 | *Ports located in* | The element whose ports are listed, then a row for each port |
| 7 | Port rows | Each port: *Port is hidden* while the ports aren't shown, *Port is disconnected* if nothing's attached |

![Screenshot ss-06 · The same ports, shown](images/ss-06-ports-shown.png){ width="610" }

Each row reads from left to right: this port, the port it's connected to, and that port's element.

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Connect Port** (plug) or **Disconnect Ports** (broken link) | For a disconnected port, connects it to another port you pick from a list. For a connected one, breaks the connection |
| 2 | Flow direction | The port's direction: out (**SOURCE**), in (**SINK**), both (**SOURCEANDSINK**) or a question mark (**NOTDEFINED**). Click to go to the next |
| 3 | Select (arrow) | Selects the port |
| 4 | Port name | |
| 5 | Connected port's flow direction | As 2, for the port at the other end. It's usually the opposite of this one |
| 6 | Select (arrow) | Selects the connected port |
| 7 | Connected port's name | |
| 8 | Select (arrow) | Selects the element the connected port belongs to |
| 9 | That element's name | |

??? info "Buttons and settings"

    --8<-- "reference/services-and-systems.md:services-and-systems-services-ports"

### Port

--8<-- "reference/services-and-systems.md:services-and-systems-services-port-about"

Appears when a port is selected, after **Show Ports**. Starts closed.

![Screenshot ss-07 · A duct's port, connected to the bend](images/ss-07-port.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *IfcDistributionPort located in* | The element the port belongs to |
| 2 | **Remove Port** (X) | Deletes the port |
| 3 | **Connect Port** (plug) or **Disconnect Ports** | As in the Ports panel |
| 4 | Flow direction | This port's direction. Click to go to the next |
| 5 | Select (arrow), name | This port |
| 6 | Connected port's flow direction | Click to change it |
| 7 | Select (arrow), name | The connected port |
| 8 | Select (arrow), name | The element at the other end |
| 9 | **Establish Path Direction** | Sets the flow direction along the run from here on: through every connected segment with two ports, each port's direction follows from the one before |

??? info "Buttons and settings"

    --8<-- "reference/services-and-systems.md:services-and-systems-services-port"

### Flow Controls

--8<-- "reference/services-and-systems.md:services-and-systems-services-flow-controls-about"

Links a control element, such as a sensor or an actuator, to the flow element it controls, such as a damper. Appears for any distribution flow or control element. Starts closed.

![Screenshot ss-08 · A duct with no controls](images/ss-08-flow-controls.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Controls assigned to the element* | For a flow element: the controls assigned to it, each with a select arrow and an X to unassign it. *No controls assigned to the flow element* if none. For a control element the panel shows the flow element it controls instead, or *No flow element controlled by the flow control* |
| 2 | **Assign Flow Control** (+) | Select the controls and the flow element, then click: the controls are assigned to it |

??? info "Buttons and settings"

    --8<-- "reference/services-and-systems.md:services-and-systems-services-flow-controls"

## Zones

### Zones

--8<-- "reference/services-and-systems.md:services-and-systems-zones-zones-about"

A zone groups spaces for a purpose other than the building's storeys: a tenancy, a fire compartment, a heating zone. A space can be in several zones.

![Screenshot ss-09 · Before loading](images/ss-09-zones.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Zones Found* | How many zones the project has |
| 2 | **Load Zones** (import arrow) | Opens the list (below) |

![Screenshot ss-10 · The zones, with the office tenancy highlighted](images/ss-10-zones-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Close (X) | Closes the list |
| 2 | **Add Zone** (+) | Adds a zone |
| 3 | **Select System Products** (arrow) | Selects the spaces in the highlighted zone |
| 4 | **Assign System** (filled diamond) | Adds the selected spaces to it |
| 5 | **Unassign System** (hollow diamond) | Takes the selected spaces out of it |
| 6 | **Enable Editing Zone** (pencil) | Edits its attributes (below) |
| 7 | **Remove Zone** (X) | Deletes the zone. Its spaces stay |
| 8 | Zone list | The zones. Double-click a name to rename it |
| 9 | **Zone Property Sets** | The highlighted zone's property sets, such as `Pset_ZoneCommon`, added and edited as an element's are on the [Object Information](object-information.md) tab |
| 10 | **Zone Classifications** | Classification references for the zone, as for an element |

![Screenshot ss-11 · Editing the office tenancy](images/ss-11-zones-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Attributes | The zone's **GlobalId**, **Name**, **Description**, **ObjectType** and **LongName**: here *Levels 1 and 2 offices* |
| 2 | **Edit Zone** | Saves them |
| 3 | Cancel (X) | Discards the changes |

??? info "Buttons and settings"

    --8<-- "reference/services-and-systems.md:services-and-systems-zones-zones"

#### Zone Property Sets

--8<-- "reference/services-and-systems.md:services-and-systems-zones-zones-zone-property-sets-about"

??? info "Buttons and settings"

    --8<-- "reference/services-and-systems.md:services-and-systems-zones-zones-zone-property-sets"

#### Zone Classifications

--8<-- "reference/services-and-systems.md:services-and-systems-zones-zones-zone-classifications-about"

??? info "Buttons and settings"

    --8<-- "reference/services-and-systems.md:services-and-systems-zones-zones-zone-classifications"

### Active Object Zones

--8<-- "reference/services-and-systems.md:services-and-systems-zones-active-object-zones-about"

The zones the selected element is in. Appears for any IFC element.

![Screenshot ss-12 · Space 1.01, in the office tenancy](images/ss-12-active-object-zones.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Zone | Each zone the element is in |
| 2 | **Select System Products** (arrow) | Selects everything in that zone |
| 3 | **Unassign System** (X) | Takes the selected elements out of it |

![Screenshot ss-13 · A wall, in no zone](images/ss-13-active-object-zones-none.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Active Object Has No Zones* | The selected element isn't in any zone |

??? info "Buttons and settings"

    --8<-- "reference/services-and-systems.md:services-and-systems-zones-active-object-zones"

## Solar Analysis

### Solar Access / Shadow

--8<-- "reference/services-and-systems.md:services-and-systems-solar-analysis-solar-access-shadow-about"

Sets the sun for a place, date and time, so you can see the shadows the building casts and receives. It works through Blender's **Sun Position** add-on, which isn't installed with Blender: get it from **Edit › Preferences › Get Extensions**. Until it's enabled, the panel shows only *Enable 'Sun Position' Add-on To Continue*.

![Screenshot ss-14 · The KMU building's location, at noon on 21 June](images/ss-14-solar-access.png){ width="610" }

The KMU site has no latitude and longitude, so here they were typed in, from the map conversion set in [Chapter 12](../part-2-project-setup/12-georeferencing.md): the building is in Karlsruhe.

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Sites* | When a site has a latitude and longitude, a **Sites** list with **Import Latitude / Longitude** (import arrow) to copy them in. *No Sites With Lat/Longs Found* if none has |
| 2 | **Pick Coordinates** | Opens Google Maps in your browser. Right-click a spot to copy its coordinates, then paste them in **Coordinates**. ++alt++-click uses your current location instead |
| 3 | **Coordinates** | The place, typed or pasted in almost any common form. Shown in degrees, minutes and seconds |
| 4 | **Latitude**, **Longitude** | The same place, in decimal degrees |
| 5 | **True North** | The angle from the model's Y axis to true north. When the project has a true north, **Import True North** (import arrow) copies it from the geometric context |
| 6 | **Now** | Sets the date and time to now |
| 7 | **Year** | |
| 8 | Month, **Date** | The month (named on the left) and day |
| 9 | **Hour**, **Minute** | Local time |
| 10 | Time zone | Worked out from the coordinates |
| 11 | *Local Time*, *UTC Time* | The moment shown, in local time and in UTC |
| 12 | *Sunrise*, *Sunset* | For that place and date |
| 13 | **Display Sun Path** | Draws the sun's path through the day and its analemmas (the figure-of-eight it traces at each hour through the year), with the sun's position now |
| 14 | **Sun Path Size** | How big the drawing is, in model units |
| 15 | **Shadow Mode** | **No Shadows**; **Shaded**, fast shadows in the Workbench engine, enough for an outside shadow study; or **Rendered**, Eevee shadows that take account of transparent elements. Choosing either switches the Viewport to *Rendered* shading |
| 16 | **View From Sun** | Looks at the model from the sun. Whatever you can see is in sunlight; whatever is hidden is in shadow |

![Screenshot ss-17 · With the sun path and shaded shadows on](images/ss-17-solar-access-shadows.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Move Sun Path To 3D Cursor** | With **Display Sun Path** on: centres the drawing on the 3D cursor |
| 2 | **Shadow Intensity** | With **Shaded**: how dark the shadows are. With **Rendered** it's **Sun Intensity** instead, the strength of the sun lamp |

??? info "Buttons and settings"

    --8<-- "reference/services-and-systems.md:services-and-systems-solar-analysis-solar-access-shadow"

## Lighting

### Radiance Exporter

--8<-- "reference/services-and-systems.md:services-and-systems-lighting-radiance-exporter-about"

Exports the model to [Radiance](https://www.radiance-online.org/), a lighting simulation program, and renders a physically based image of the light in a view. Starts closed.

![Screenshot ss-15 · The exporter, before the materials are loaded](images/ss-15-radiance-exporter.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Load from Memory** | Uses the model open in Bonsai. Off, it reads the file given below |
| 2 | **IFC File** | The IFC file to export, when **Load from Memory** is off |
| 3 | **Output Directory** | Where the exported geometry and the render go |
| 4 | Material list | Each surface style in the model, to map to a Radiance material (below). *Unmapped materials default to white* |
| 5 | **Open SpectralDB** (globe) | Opens [spectraldb.com](https://spectraldb.com), the database of measured materials the mappings come from |
| 6 | **Import Mappings** | Reads mappings saved earlier, from a JSON file |
| 7 | **Export Mappings** | Saves the mappings to a JSON file, to reuse in another project |
| 8 | **Refresh IFC Materials** | Fills the list from the model's surface styles |
| 9 | **Export Geometry for Simulation** | Step 1: writes the model's geometry to `model.obj` and `model.mtl` in the output directory. Needs **Load from Memory** or an IFC file |
| 10 | **Use Active Camera** | Renders the view from the scene's camera. Off, pick a **Camera**, or select one in the Viewport and click the eyedropper |
| 11 | **Resolution** | The size of the image, in pixels |
| 12 | **Quality** | **Low**, **Medium** or **High**: how accurately Radiance traces the light. Higher is slower |
| 13 | **Detail** | **Low**, **Medium** or **High**: how much small geometry Radiance resolves |
| 14 | **Variability** | **Low**, **Medium** or **High**: how much the light varies across the scene, which tells Radiance how much to sample |
| 15 | **Output File Name** | The image's name, without extension |
| 16 | **Output File Format** | **HDR + Tiff**: a high dynamic range image with a TIFF copy |
| 17 | **Use HDR** | Lights the scene with a sky image |
| 18 | **HDR Image** | The sky: **Noon** |
| 19 | **Radiance Render** | Step 2: runs the simulation on the exported geometry, with the mapped materials, and writes the image |

![Screenshot ss-16 · Three styles listed, with Masonry mapped](images/ss-16-radiance-exporter-materials.png){ width="610" }

The list has only styles with rendering settings (`IfcSurfaceStyleRendering`). A style with just a shading colour isn't listed, and that's every style in the KMU model as built, so for this picture three of them were given rendering settings first. With **Load from Memory** on, the **IFC File** field goes.

| # | Control | What it does |
| --- | --- | --- |
| 1 | Material list | Each style, with its colour and what it's mapped to, or *Not Mapped (White)* |
| 2 | Clear (X) | Removes the mapping from a mapped style |
| 3 | **Category** | For the highlighted style: the kind of surface, such as *Wall*, *Floor* or *Ceiling* |
| 4 | **Subcategory** | A measured material of that kind, such as *White Painted Room Walls*. Picking one maps the style to it |
| 5 | *Mapped* | What the highlighted style is mapped to, or *Select category and subcategory for* the style if it isn't yet |

??? info "Buttons and settings"

    --8<-- "reference/services-and-systems.md:services-and-systems-lighting-radiance-exporter"


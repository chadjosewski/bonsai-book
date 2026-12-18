---
shots:
- id: cs-01
  file: images/cs-01-costing-and-scheduling-tab.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_status', 'BIM_PT_tab_qto', 'BIM_PT_tab_resources', 'BIM_PT_tab_cost', 'BIM_PT_tab_sequence'], ['BIM_PT_tab_cost', 'BIM_PT_tab_qto', 'BIM_PT_tab_resources', 'BIM_PT_tab_sequence', 'BIM_PT_tab_status'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.pscroll(-3000)
- id: cs-02
  file: images/cs-02-status.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_status'], ['BIM_PT_status', 'BIM_PT_tab_status'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_status'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 135
      r: 20
- id: cs-03
  file: images/cs-03-status-enabled.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_status'], ['BIM_PT_status', 'BIM_PT_tab_status'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_status_filters")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_status'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_status_filters")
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
      - 400
      r: 20
    - badge: '4'
      at:
      - 951
      - 180
      r: 20
    - badge: '5'
      at:
      - 1007
      - 180
      r: 20
    - badge: '6'
      at:
      - 1063
      - 180
      r: 20
    - badge: '7'
      at:
      - 1123
      - 180
      r: 20
- id: cs-04
  file: images/cs-04-quantity-take-off.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_qto'], ['BIM_PT_qto', 'BIM_PT_tab_qto'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_qto'])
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
      - 1200
      - 208
      r: 20
    - badge: '4'
      at:
      - 20
      - 500
      r: 20
    - badge: '5'
      at:
      - 20
      - 789
      r: 20
- id: cs-05
  file: images/cs-05-manual-quantification.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_qto'], ['BIM_PT_qto_manual', 'BIM_PT_tab_qto'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_qto_manual'])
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
      - 352
      r: 20
    - badge: '4'
      at:
      - 20
      - 424
      r: 20
    - badge: '5'
      at:
      - 20
      - 496
      r: 20
- id: cs-06
  file: images/cs-06-simple-quantity-calculator.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_qto'], ['BIM_PT_qto_simple', 'BIM_PT_tab_qto'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_qto_simple'])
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
      - 352
      r: 20
    - badge: '4'
      at:
      - 20
      - 424
      r: 20
    - badge: '5'
      at:
      - 20
      - 496
      r: 20
    - badge: '6'
      at:
      - 20
      - 568
      r: 20
    - badge: '7'
      at:
      - 20
      - 640
      r: 20
- id: cs-07
  file: images/cs-07-parametric-cost-relationships.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_qto'], ['BIM_PT_qto_cost', 'BIM_PT_tab_qto'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_qto_cost'])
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
      - 352
      r: 20
    - badge: '4'
      at:
      - 20
      - 424
      r: 20
    - badge: '5'
      at:
      - 20
      - 496
      r: 20
- id: cs-08
  file: images/cs-08-resources.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_resources'], ['BIM_PT_resources', 'BIM_PT_tab_resources'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_resources'])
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
      - 1025
      - 91
      r: 20
    - badge: '3'
      at:
      - 1083
      - 91
      r: 20
    - badge: '4'
      at:
      - 1142
      - 91
      r: 20
- id: cs-09
  file: images/cs-09-resources-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_resources'], ['BIM_PT_resources', 'BIM_PT_tab_resources'], ['BIM_PT_resource_psets', 'BIM_PT_resource_qtos'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcConstructionResource"):
        crew = ifcopenshell.api.run("resource.add_resource", f, ifc_class="IfcCrewResource", name="Shell crew")
        for cls, name in (("IfcLaborResource", "Bricklayers"), ("IfcConstructionEquipmentResource", "Tower crane"),
                          ("IfcConstructionMaterialResource", "Masonry blocks")):
            ifcopenshell.api.run("resource.add_resource", f, parent_resource=crew, ifc_class=cls, name=name)
    C.op("load_resources")
    rp = tool.Resource.get_resource_props()
    r = next(x for x in f.by_type("IfcLaborResource") if x.Name == "Bricklayers")
    rp.active_resource_index = next(i for i, x in enumerate(rp.tree.resources) if x.ifc_definition_id == r.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_resources'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_resource")
    C.op("disable_resource_editing_ui")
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
      - 208
      r: 20
    - badge: '4'
      at:
      - 1200
      - 208
      r: 20
    - badge: '5'
      at:
      - 20
      - 280
      r: 20
    - badge: '6'
      at:
      - 903
      - 317
      r: 20
    - badge: '7'
      at:
      - 962
      - 317
      r: 20
    - badge: '8'
      at:
      - 1020
      - 317
      r: 20
    - badge: '9'
      at:
      - 1078
      - 317
      r: 20
    - badge: '10'
      at:
      - 1137
      - 317
      r: 20
    - badge: '11'
      at:
      - 20
      - 424
      r: 20
    - badge: '12'
      at:
      - 20
      - 540
      r: 20
    - badge: '13'
      at:
      - 1200
      - 568
      r: 20
    - badge: '14'
      at:
      - 1200
      - 856
      r: 20
    - badge: '15'
      at:
      - 20
      - 948
      r: 20
    - badge: '16'
      at:
      - 20
      - 1020
      r: 20
- id: cs-10
  file: images/cs-10-resources-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_resources'], ['BIM_PT_resources', 'BIM_PT_tab_resources'], ['BIM_PT_resource_psets', 'BIM_PT_resource_qtos'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcConstructionResource"):
        crew = ifcopenshell.api.run("resource.add_resource", f, ifc_class="IfcCrewResource", name="Shell crew")
        for cls, name in (("IfcLaborResource", "Bricklayers"), ("IfcConstructionEquipmentResource", "Tower crane"),
                          ("IfcConstructionMaterialResource", "Masonry blocks")):
            ifcopenshell.api.run("resource.add_resource", f, parent_resource=crew, ifc_class=cls, name=name)
    C.op("load_resources")
    rp = tool.Resource.get_resource_props()
    r = next(x for x in f.by_type("IfcLaborResource") if x.Name == "Bricklayers")
    rp.active_resource_index = next(i for i, x in enumerate(rp.tree.resources) if x.ifc_definition_id == r.id())
    C.op("enable_editing_resource", resource=r.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_resources'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_resource")
    C.op("disable_resource_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 1077
      - 317
      r: 20
    - badge: '2'
      at:
      - 1137
      - 317
      r: 20
    - badge: '3'
      at:
      - 20
      - 856
      r: 20
    - badge: '4'
      at:
      - 20
      - 1287
      r: 20
- id: cs-11
  file: images/cs-11-resources-time.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_resources'], ['BIM_PT_resources', 'BIM_PT_tab_resources'], ['BIM_PT_resource_psets', 'BIM_PT_resource_qtos'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcConstructionResource"):
        crew = ifcopenshell.api.run("resource.add_resource", f, ifc_class="IfcCrewResource", name="Shell crew")
        for cls, name in (("IfcLaborResource", "Bricklayers"), ("IfcConstructionEquipmentResource", "Tower crane"),
                          ("IfcConstructionMaterialResource", "Masonry blocks")):
            ifcopenshell.api.run("resource.add_resource", f, parent_resource=crew, ifc_class=cls, name=name)
    C.op("load_resources")
    rp = tool.Resource.get_resource_props()
    r = next(x for x in f.by_type("IfcLaborResource") if x.Name == "Bricklayers")
    rp.active_resource_index = next(i for i, x in enumerate(rp.tree.resources) if x.ifc_definition_id == r.id())
    C.op("enable_editing_resource_time", resource=r.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_resources'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_resource")
    C.op("disable_resource_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 1084
      - 310
      r: 20
    - badge: '2'
      at:
      - 1142
      - 310
      r: 20
    - badge: '3'
      at:
      - 20
      - 857
      r: 20
    - badge: '4'
      at:
      - 20
      - 927
      r: 20
    - badge: '5'
      at:
      - 20
      - 1072
      r: 20
    - badge: '6'
      at:
      - 20
      - 1144
      r: 20
    - badge: '7'
      at:
      - 20
      - 1250
      r: 20
    - badge: '8'
      at:
      - 20
      - 1360
      r: 20
    - badge: '9'
      at:
      - 20
      - 1432
      r: 20
    - badge: '10'
      at:
      - 20
      - 1503
      r: 20
    - badge: '11'
      at:
      - 20
      - 1575
      r: 20
    - badge: '12'
      at:
      - 20
      - 1756
      r: 20
    - badge: '13'
      at:
      - 20
      - 1973
      r: 20
    - badge: '14'
      at:
      - 20
      - 2081
      r: 20
- id: cs-12
  file: images/cs-12-resources-quantity.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_resources'], ['BIM_PT_resources', 'BIM_PT_tab_resources'], ['BIM_PT_resource_psets', 'BIM_PT_resource_qtos'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcConstructionResource"):
        crew = ifcopenshell.api.run("resource.add_resource", f, ifc_class="IfcCrewResource", name="Shell crew")
        for cls, name in (("IfcLaborResource", "Bricklayers"), ("IfcConstructionEquipmentResource", "Tower crane"),
                          ("IfcConstructionMaterialResource", "Masonry blocks")):
            ifcopenshell.api.run("resource.add_resource", f, parent_resource=crew, ifc_class=cls, name=name)
    C.op("load_resources")
    rp = tool.Resource.get_resource_props()
    r = next(x for x in f.by_type("IfcLaborResource") if x.Name == "Bricklayers")
    rp.active_resource_index = next(i for i, x in enumerate(rp.tree.resources) if x.ifc_definition_id == r.id())
    C.op("enable_editing_resource_base_quantity", resource=r.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_resources'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_resource")
    C.op("disable_resource_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 857
      r: 20
    - badge: '2'
      at:
      - 1200
      - 857
      r: 20
- id: cs-13
  file: images/cs-13-resources-costs.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_resources'], ['BIM_PT_resources', 'BIM_PT_tab_resources'], ['BIM_PT_resource_psets', 'BIM_PT_resource_qtos'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcConstructionResource"):
        crew = ifcopenshell.api.run("resource.add_resource", f, ifc_class="IfcCrewResource", name="Shell crew")
        for cls, name in (("IfcLaborResource", "Bricklayers"), ("IfcConstructionEquipmentResource", "Tower crane"),
                          ("IfcConstructionMaterialResource", "Masonry blocks")):
            ifcopenshell.api.run("resource.add_resource", f, parent_resource=crew, ifc_class=cls, name=name)
    C.op("load_resources")
    rp = tool.Resource.get_resource_props()
    r = next(x for x in f.by_type("IfcLaborResource") if x.Name == "Bricklayers")
    rp.active_resource_index = next(i for i, x in enumerate(rp.tree.resources) if x.ifc_definition_id == r.id())
    C.op("enable_editing_resource_costs", resource=r.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_resources'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_resource")
    C.op("disable_resource_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 857
      r: 20
    - badge: '2'
      at:
      - 1200
      - 857
      r: 20
- id: cs-14
  file: images/cs-14-resources-tools.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_resources'], ['BIM_PT_resources', 'BIM_PT_tab_resources'], ['BIM_PT_resource_psets', 'BIM_PT_resource_qtos'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcConstructionResource"):
        crew = ifcopenshell.api.run("resource.add_resource", f, ifc_class="IfcCrewResource", name="Shell crew")
        for cls, name in (("IfcLaborResource", "Bricklayers"), ("IfcConstructionEquipmentResource", "Tower crane"),
                          ("IfcConstructionMaterialResource", "Masonry blocks")):
            ifcopenshell.api.run("resource.add_resource", f, parent_resource=crew, ifc_class=cls, name=name)
    C.op("load_resources")
    rp = tool.Resource.get_resource_props()
    r = next(x for x in f.by_type("IfcLaborResource") if x.Name == "Bricklayers")
    rp.active_resource_index = next(i for i, x in enumerate(rp.tree.resources) if x.ifc_definition_id == r.id())
    rp.should_show_resource_tools = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_resources'])
    C.pscroll(-3000)
  teardown: |
    tool.Resource.get_resource_props().should_show_resource_tools = False
    C.op("disable_editing_resource")
    C.op("disable_resource_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 857
      r: 20
    - badge: '2'
      at:
      - 20
      - 927
      r: 20
    - badge: '3'
      at:
      - 20
      - 985
      r: 20
    - badge: '4'
      at:
      - 656
      - 1030
      r: 20
    - badge: '5'
      at:
      - 740
      - 1030
      r: 20
    - badge: '6'
      at:
      - 20
      - 1078
      r: 20
    - badge: '7'
      at:
      - 630
      - 1078
      r: 20
- id: cs-15
  file: images/cs-15-cost-schedules.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_schedules', 'BIM_PT_tab_cost'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_schedules'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 665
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
      - 208
      r: 20
    - badge: '4'
      at:
      - 1083
      - 164
      r: 20
    - badge: '5'
      at:
      - 1142
      - 164
      r: 20
    - badge: '6'
      at:
      - 20
      - 280
      r: 20
    - badge: '7'
      at:
      - 968
      - 400
      r: 20
    - badge: '8'
      at:
      - 1025
      - 400
      r: 20
    - badge: '9'
      at:
      - 1082
      - 400
      r: 20
    - badge: '10'
      at:
      - 1142
      - 400
      r: 20
- id: cs-16
  file: images/cs-16-cost-schedule-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_schedules', 'BIM_PT_tab_cost'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cs = next(x for x in f.by_type("IfcCostSchedule") if x.Name == "Design-stage estimate")
    C.op("enable_editing_cost_schedule_attributes", cost_schedule=cs.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_schedules'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_cost_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 1077
      - 91
      r: 20
    - badge: '2'
      at:
      - 1137
      - 91
      r: 20
    - badge: '3'
      at:
      - 20
      - 272
      r: 20
    - badge: '4'
      at:
      - 1200
      - 272
      r: 20
    - badge: '5'
      at:
      - 20
      - 408
      r: 20
    - badge: '6'
      at:
      - 420
      - 370
      r: 20
    - badge: '7'
      at:
      - 751
      - 370
      r: 20
    - badge: '8'
      at:
      - 1036
      - 370
      r: 20
    - badge: '9'
      at:
      - 20
      - 472
      r: 20
    - badge: '10'
      at:
      - 690
      - 472
      r: 20
    - badge: '11'
      at:
      - 20
      - 545
      r: 20
    - badge: '12'
      at:
      - 20
      - 903
      r: 20
    - badge: '13'
      at:
      - 20
      - 975
      r: 20
    - badge: '14'
      at:
      - 20
      - 1083
      r: 20
- id: cs-17
  file: images/cs-17-cost-items.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_schedules', 'BIM_PT_tab_cost'], ['BIM_PT_cost_classifications', 'BIM_PT_cost_item_quantities', 'BIM_PT_cost_item_rates', 'BIM_PT_cost_item_types'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cs = next(x for x in f.by_type("IfcCostSchedule") if x.Name == "Design-stage estimate")
    C.op("enable_editing_cost_items", cost_schedule=cs.id())
    C.op("expand_cost_items")
    cp = tool.Cost.get_cost_props()
    ci = next(x for x in f.by_type("IfcCostItem") if x.Name == "External walls" and x.id() < 3690)
    cp.active_cost_item_index = next(i for i, x in enumerate(cp.cost_items) if x.ifc_definition_id == ci.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_schedules'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_cost_item")
    C.op("disable_editing_cost_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 135
      r: 20
    - badge: '2'
      at:
      - 20
      - 272
      r: 20
    - badge: '3'
      at:
      - 1200
      - 272
      r: 20
    - badge: '4'
      at:
      - 20
      - 408
      r: 20
    - badge: '5'
      at:
      - 435
      - 370
      r: 20
    - badge: '6'
      at:
      - 750
      - 370
      r: 20
    - badge: '7'
      at:
      - 1035
      - 370
      r: 20
    - badge: '8'
      at:
      - 20
      - 472
      r: 20
    - badge: '9'
      at:
      - 640
      - 472
      r: 20
    - badge: '10'
      at:
      - 20
      - 558
      r: 20
    - badge: '11'
      at:
      - 225
      - 630
      r: 20
    - badge: '12'
      at:
      - 774
      - 590
      r: 20
    - badge: '13'
      at:
      - 1035
      - 590
      r: 20
    - badge: '14'
      at:
      - 420
      - 702
      r: 20
    - badge: '15'
      at:
      - 705
      - 666
      r: 20
    - badge: '16'
      at:
      - 870
      - 666
      r: 20
    - badge: '17'
      at:
      - 1068
      - 666
      r: 20
    - badge: '18'
      at:
      - 20
      - 774
      r: 20
    - badge: '19'
      at:
      - 20
      - 920
      r: 20
    - badge: '20'
      at:
      - 20
      - 1225
      r: 20
    - badge: '21'
      at:
      - 20
      - 1297
      r: 20
    - badge: '22'
      at:
      - 20
      - 1369
      r: 20
- id: cs-18
  file: images/cs-18-cost-items-settings.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_schedules', 'BIM_PT_tab_cost'], ['BIM_PT_cost_classifications', 'BIM_PT_cost_item_quantities', 'BIM_PT_cost_item_rates', 'BIM_PT_cost_item_types'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cs = next(x for x in f.by_type("IfcCostSchedule") if x.Name == "Design-stage estimate")
    C.op("enable_editing_cost_items", cost_schedule=cs.id())
    C.op("expand_cost_items")
    cp = tool.Cost.get_cost_props()
    ci = next(x for x in f.by_type("IfcCostItem") if x.Name == "External walls" and x.id() < 3690)
    cp.active_cost_item_index = next(i for i, x in enumerate(cp.cost_items) if x.ifc_definition_id == ci.id())
    cp.should_show_column_ui = True
    cp.should_show_currency_ui = True
    cp.show_cost_item_operators = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_schedules'])
    C.pscroll(-3000)
  teardown: |
    cp = tool.Cost.get_cost_props()
    cp.should_show_column_ui = cp.should_show_currency_ui = cp.show_cost_item_operators = False
    C.op("disable_editing_cost_item")
    C.op("disable_editing_cost_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 540
      r: 20
    - badge: '2'
      at:
      - 1200
      - 540
      r: 20
    - badge: '3'
      at:
      - 20
      - 700
      r: 20
    - badge: '4'
      at:
      - 20
      - 976
      r: 20
    - badge: '5'
      at:
      - 1200
      - 976
      r: 20
    - badge: '6'
      at:
      - 903
      - 1243
      r: 20
    - badge: '7'
      at:
      - 962
      - 1243
      r: 20
    - badge: '8'
      at:
      - 1020
      - 1243
      r: 20
    - badge: '9'
      at:
      - 1078
      - 1243
      r: 20
    - badge: '10'
      at:
      - 1137
      - 1243
      r: 20
    - badge: '11'
      at:
      - 420
      - 1207
      r: 20
- id: cs-19
  file: images/cs-19-cost-item-attributes.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_schedules', 'BIM_PT_tab_cost'], ['BIM_PT_cost_classifications', 'BIM_PT_cost_item_quantities', 'BIM_PT_cost_item_rates', 'BIM_PT_cost_item_types'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cs = next(x for x in f.by_type("IfcCostSchedule") if x.Name == "Design-stage estimate")
    C.op("enable_editing_cost_items", cost_schedule=cs.id())
    C.op("expand_cost_items")
    cp = tool.Cost.get_cost_props()
    ci = next(x for x in f.by_type("IfcCostItem") if x.Name == "External walls" and x.id() < 3690)
    cp.active_cost_item_index = next(i for i, x in enumerate(cp.cost_items) if x.ifc_definition_id == ci.id())
    cp.show_cost_item_operators = True
    C.op("enable_editing_cost_item_attributes", cost_item=ci.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_schedules'])
    C.pscroll(-3000)
  teardown: |
    tool.Cost.get_cost_props().show_cost_item_operators = False
    C.op("disable_editing_cost_item")
    C.op("disable_editing_cost_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 1278
      r: 20
    - badge: '2'
      at:
      - 20
      - 1638
      r: 20
    - badge: '3'
      at:
      - 1083
      - 738
      r: 20
    - badge: '4'
      at:
      - 1142
      - 738
      r: 20
- id: cs-20
  file: images/cs-20-cost-item-quantities-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_schedules', 'BIM_PT_tab_cost'], ['BIM_PT_cost_classifications', 'BIM_PT_cost_item_quantities', 'BIM_PT_cost_item_rates', 'BIM_PT_cost_item_types'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cs = next(x for x in f.by_type("IfcCostSchedule") if x.Name == "Design-stage estimate")
    C.op("enable_editing_cost_items", cost_schedule=cs.id())
    C.op("expand_cost_items")
    cp = tool.Cost.get_cost_props()
    ci = next(x for x in f.by_type("IfcCostItem") if x.Name == "External walls" and x.id() < 3690)
    cp.active_cost_item_index = next(i for i, x in enumerate(cp.cost_items) if x.ifc_definition_id == ci.id())
    cp.show_cost_item_operators = True
    C.op("enable_editing_cost_item_quantities", cost_item=ci.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_schedules'])
    C.pscroll(-3000)
  teardown: |
    tool.Cost.get_cost_props().show_cost_item_operators = False
    C.op("disable_editing_cost_item")
    C.op("disable_editing_cost_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 1278
      r: 20
    - badge: '2'
      at:
      - 1200
      - 1278
      r: 20
    - badge: '3'
      at:
      - 20
      - 1500
      r: 20
    - badge: '4'
      at:
      - 1078
      - 1314
      r: 20
    - badge: '5'
      at:
      - 1137
      - 1314
      r: 20
- id: cs-21
  file: images/cs-21-cost-item-values.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_schedules', 'BIM_PT_tab_cost'], ['BIM_PT_cost_classifications', 'BIM_PT_cost_item_quantities', 'BIM_PT_cost_item_rates', 'BIM_PT_cost_item_types'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cs = next(x for x in f.by_type("IfcCostSchedule") if x.Name == "Design-stage estimate")
    C.op("enable_editing_cost_items", cost_schedule=cs.id())
    C.op("expand_cost_items")
    cp = tool.Cost.get_cost_props()
    ci = next(x for x in f.by_type("IfcCostItem") if x.Name == "External walls" and x.id() < 3690)
    cp.active_cost_item_index = next(i for i, x in enumerate(cp.cost_items) if x.ifc_definition_id == ci.id())
    cp.show_cost_item_operators = True
    C.op("enable_editing_cost_item_values", cost_item=ci.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_schedules'])
    C.pscroll(-3000)
  teardown: |
    tool.Cost.get_cost_props().show_cost_item_operators = False
    C.op("disable_editing_cost_item")
    C.op("disable_editing_cost_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 1278
      r: 20
    - badge: '2'
      at:
      - 600
      - 1236
      r: 20
    - badge: '3'
      at:
      - 1200
      - 1278
      r: 20
    - badge: '4'
      at:
      - 20
      - 1350
      r: 20
    - badge: '5'
      at:
      - 1025
      - 1395
      r: 20
    - badge: '6'
      at:
      - 1082
      - 1395
      r: 20
    - badge: '7'
      at:
      - 1142
      - 1395
      r: 20
- id: cs-22
  file: images/cs-22-cost-item-quantities.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_item_quantities', 'BIM_PT_tab_cost'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cs = next(x for x in f.by_type("IfcCostSchedule") if x.Name == "Design-stage estimate")
    C.op("enable_editing_cost_items", cost_schedule=cs.id())
    C.op("expand_cost_items")
    cp = tool.Cost.get_cost_props()
    ci = next(x for x in f.by_type("IfcCostItem") if x.Name == "External walls" and x.id() < 3690)
    cp.active_cost_item_index = next(i for i, x in enumerate(cp.cost_items) if x.ifc_definition_id == ci.id())
    from bonsai.bim.module.cost.data import CostSchedulesData
    def _draw(self, context):
        if not CostSchedulesData.is_loaded:
            CostSchedulesData.load()
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_cost_schedules_cap"):
            c.draw = _draw
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_item_quantities'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_cost_item")
    C.op("disable_editing_cost_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 200
      - 164
      r: 20
    - badge: '3'
      at:
      - 258
      - 164
      r: 20
    - badge: '4'
      at:
      - 317
      - 164
      r: 20
    - badge: '5'
      at:
      - 375
      - 164
      r: 20
    - badge: '6'
      at:
      - 20
      - 272
      r: 20
    - badge: '7'
      at:
      - 20
      - 500
      r: 20
    - badge: '8'
      at:
      - 500
      - 164
      r: 20
    - badge: '9'
      at:
      - 1200
      - 208
      r: 20
    - badge: '10'
      at:
      - 20
      - 687
      r: 20
    - badge: '11'
      at:
      - 20
      - 752
      r: 20
- id: cs-23
  file: images/cs-23-cost-item-rates.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_item_rates', 'BIM_PT_tab_cost'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cs = next(x for x in f.by_type("IfcCostSchedule") if x.Name == "Design-stage estimate")
    C.op("enable_editing_cost_items", cost_schedule=cs.id())
    C.op("expand_cost_items")
    cp = tool.Cost.get_cost_props()
    ci = next(x for x in f.by_type("IfcCostItem") if x.Name == "External walls" and x.id() < 3690)
    cp.active_cost_item_index = next(i for i, x in enumerate(cp.cost_items) if x.ifc_definition_id == ci.id())
    from bonsai.bim.module.cost.data import CostSchedulesData
    def _draw(self, context):
        if not CostSchedulesData.is_loaded:
            CostSchedulesData.load()
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_cost_schedules_cap"):
            c.draw = _draw
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_item_rates'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_cost_item")
    C.op("disable_editing_cost_schedule")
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
      - 294
      r: 20
- id: cs-24
  file: images/cs-24-cost-item-classifications.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_classifications', 'BIM_PT_tab_cost'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cs = next(x for x in f.by_type("IfcCostSchedule") if x.Name == "Design-stage estimate")
    C.op("enable_editing_cost_items", cost_schedule=cs.id())
    C.op("expand_cost_items")
    cp = tool.Cost.get_cost_props()
    ci = next(x for x in f.by_type("IfcCostItem") if x.Name == "External walls" and x.id() < 3690)
    cp.active_cost_item_index = next(i for i, x in enumerate(cp.cost_items) if x.ifc_definition_id == ci.id())
    from bonsai.bim.module.cost.data import CostSchedulesData
    def _draw(self, context):
        if not CostSchedulesData.is_loaded:
            CostSchedulesData.load()
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_cost_schedules_cap"):
            c.draw = _draw
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_classifications'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_cost_item")
    C.op("disable_editing_cost_schedule")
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
      - 1200
      - 280
      r: 20
    - badge: '4'
      at:
      - 20
      - 352
      r: 20
- id: cs-25
  file: images/cs-25-cost-item-types.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_item_types', 'BIM_PT_tab_cost'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    import ifcopenshell.api
    rs = next((x for x in f.by_type("IfcCostSchedule") if x.Name == "Schedule of rates"), None)
    if not rs:
        rs = ifcopenshell.api.run("cost.add_cost_schedule", f, name="Schedule of rates", predefined_type="SCHEDULEOFRATES")
        item = ifcopenshell.api.run("cost.add_cost_item", f, cost_schedule=rs)
        item.Name = "Masonry wall, per m2"
        value = ifcopenshell.api.run("cost.add_cost_value", f, parent=item)
        ifcopenshell.api.run("cost.edit_cost_value", f, cost_value=value, attributes={"AppliedValue": 95.0})
    C.op("enable_editing_cost_items", cost_schedule=rs.id())
    cp = tool.Cost.get_cost_props()
    cp.active_cost_item_index = 0
    from bonsai.bim.module.cost.data import CostSchedulesData
    def _draw(self, context):
        if not CostSchedulesData.is_loaded:
            CostSchedulesData.load()
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_cost_schedules_cap"):
            c.draw = _draw
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_item_types'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_cost_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 258
      - 164
      r: 20
    - badge: '3'
      at:
      - 317
      - 164
      r: 20
    - badge: '4'
      at:
      - 374
      - 164
      r: 20
    - badge: '5'
      at:
      - 410
      - 164
      r: 20
    - badge: '6'
      at:
      - 1200
      - 208
      r: 20
    - badge: '7'
      at:
      - 20
      - 450
      r: 20
- id: cs-26
  file: images/cs-26-5d-tools.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_Costing_Tools', 'BIM_PT_tab_cost'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_product_cost_items")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_Costing_Tools'])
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
      - 294
      r: 20
    - badge: '3'
      at:
      - 102
      - 252
      r: 20
    - badge: '4'
      at:
      - 780
      - 252
      r: 20
- id: cs-27
  file: images/cs-27-work-plans.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_plans'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_plans'])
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
- id: cs-28
  file: images/cs-28-work-plans-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_plans'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcWorkPlan"):
        wpl = ifcopenshell.api.run("sequence.add_work_plan", f, name="Construction stage")
    wpl = f.by_type("IfcWorkPlan")[0]
    C.op("enable_editing_work_plan_schedules", work_plan=wpl.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_plans'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_work_plan")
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
      - 280
      r: 20
    - badge: '4'
      at:
      - 1200
      - 280
      r: 20
    - badge: '5'
      at:
      - 20
      - 352
      r: 20
    - badge: '6'
      at:
      - 1200
      - 352
      r: 20
- id: cs-29
  file: images/cs-29-work-schedules.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_schedules'], ['BIM_PT_animation_tools', 'BIM_PT_task_icom', 'BIM_PT_task_qtos', 'BIM_PT_work_schedule_psets'])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_schedules'])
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
      - 1137
      - 164
      r: 20
    - badge: '4'
      at:
      - 20
      - 294
      r: 20
    - badge: '5'
      at:
      - 962
      - 340
      r: 20
    - badge: '6'
      at:
      - 1020
      - 340
      r: 20
    - badge: '7'
      at:
      - 1078
      - 340
      r: 20
    - badge: '8'
      at:
      - 1137
      - 340
      r: 20
- id: cs-30
  file: images/cs-30-work-schedule-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_schedules'], ['BIM_PT_animation_tools', 'BIM_PT_task_icom', 'BIM_PT_task_qtos', 'BIM_PT_work_schedule_psets'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule", work_schedule=ws.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_schedules'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 1077
      - 164
      r: 20
    - badge: '2'
      at:
      - 1137
      - 164
      r: 20
    - badge: '3'
      at:
      - 20
      - 280
      r: 20
    - badge: '4'
      at:
      - 20
      - 640
      r: 20
    - badge: '5'
      at:
      - 20
      - 712
      r: 20
    - badge: '6'
      at:
      - 20
      - 820
      r: 20
    - badge: '7'
      at:
      - 20
      - 964
      r: 20
    - badge: '8'
      at:
      - 20
      - 1072
      r: 20
    - badge: '9'
      at:
      - 20
      - 1164
      r: 20
    - badge: '10'
      at:
      - 20
      - 1236
      r: 20
- id: cs-31
  file: images/cs-31-tasks.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_schedules'], ['BIM_PT_animation_tools', 'BIM_PT_task_icom', 'BIM_PT_task_qtos', 'BIM_PT_work_schedule_psets'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_schedules'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 208
      r: 20
    - badge: '2'
      at:
      - 20
      - 345
      r: 20
    - badge: '3'
      at:
      - 430
      - 312
      r: 20
    - badge: '4'
      at:
      - 1200
      - 345
      r: 20
    - badge: '5'
      at:
      - 20
      - 408
      r: 20
    - badge: '6'
      at:
      - 620
      - 408
      r: 20
    - badge: '7'
      at:
      - 305
      - 472
      r: 20
    - badge: '8'
      at:
      - 20
      - 544
      r: 20
    - badge: '9'
      at:
      - 225
      - 616
      r: 20
    - badge: '10'
      at:
      - 774
      - 580
      r: 20
    - badge: '11'
      at:
      - 1035
      - 580
      r: 20
    - badge: '12'
      at:
      - 420
      - 702
      r: 20
    - badge: '13'
      at:
      - 705
      - 666
      r: 20
    - badge: '14'
      at:
      - 870
      - 666
      r: 20
    - badge: '15'
      at:
      - 1068
      - 666
      r: 20
    - badge: '16'
      at:
      - 225
      - 774
      r: 20
    - badge: '17'
      at:
      - 849
      - 738
      r: 20
    - badge: '18'
      at:
      - 910
      - 738
      r: 20
    - badge: '19'
      at:
      - 968
      - 738
      r: 20
    - badge: '20'
      at:
      - 1025
      - 738
      r: 20
    - badge: '21'
      at:
      - 1082
      - 738
      r: 20
    - badge: '22'
      at:
      - 1142
      - 738
      r: 20
    - badge: '23'
      at:
      - 20
      - 846
      r: 20
    - badge: '24'
      at:
      - 20
      - 1020
      r: 20
    - badge: '25'
      at:
      - 20
      - 1297
      r: 20
    - badge: '26'
      at:
      - 20
      - 1370
      r: 20
    - badge: '27'
      at:
      - 20
      - 1441
      r: 20
    - badge: '28'
      at:
      - 20
      - 1513
      r: 20
- id: cs-32
  file: images/cs-32-tasks-columns.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_schedules'], ['BIM_PT_animation_tools', 'BIM_PT_task_icom', 'BIM_PT_task_qtos', 'BIM_PT_work_schedule_psets'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    wp.should_show_column_ui = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_schedules'])
    C.pscroll(-3000)
  teardown: |
    tool.Sequence.get_work_schedule_props().should_show_column_ui = False
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 570
      - 544
      r: 20
    - badge: '2'
      at:
      - 20
      - 616
      r: 20
    - badge: '3'
      at:
      - 750
      - 580
      r: 20
    - badge: '4'
      at:
      - 1025
      - 580
      r: 20
    - badge: '5'
      at:
      - 1083
      - 580
      r: 20
    - badge: '6'
      at:
      - 1142
      - 580
      r: 20
    - badge: '7'
      at:
      - 20
      - 780
      r: 20
- id: cs-33
  file: images/cs-33-task-attributes.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_schedules'], ['BIM_PT_animation_tools', 'BIM_PT_task_icom', 'BIM_PT_task_qtos', 'BIM_PT_work_schedule_psets'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    C.op("enable_editing_task_attributes", task=t.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_schedules'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 923
      - 666
      r: 20
    - badge: '2'
      at:
      - 1034
      - 666
      r: 20
    - badge: '3'
      at:
      - 1055
      - 774
      r: 20
    - badge: '4'
      at:
      - 20
      - 1206
      r: 20
    - badge: '5'
      at:
      - 20
      - 1638
      r: 20
    - badge: '6'
      at:
      - 20
      - 1710
      r: 20
    - badge: '7'
      at:
      - 20
      - 1782
      r: 20
    - badge: '8'
      at:
      - 20
      - 1854
      r: 20
    - badge: '9'
      at:
      - 20
      - 1926
      r: 20
    - badge: '10'
      at:
      - 1200
      - 1278
      r: 20
- id: cs-34
  file: images/cs-34-task-time.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_schedules'], ['BIM_PT_animation_tools', 'BIM_PT_task_icom', 'BIM_PT_task_qtos', 'BIM_PT_work_schedule_psets'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    C.op("enable_editing_task_time", task=t.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_schedules'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 923
      - 666
      r: 20
    - badge: '2'
      at:
      - 1034
      - 666
      r: 20
    - badge: '3'
      at:
      - 20
      - 1206
      r: 20
    - badge: '4'
      at:
      - 20
      - 1278
      r: 20
    - badge: '5'
      at:
      - 20
      - 1422
      r: 20
    - badge: '6'
      at:
      - 20
      - 1494
      r: 20
    - badge: '7'
      at:
      - 20
      - 1602
      r: 20
    - badge: '8'
      at:
      - 20
      - 1746
      r: 20
    - badge: '9'
      at:
      - 20
      - 1890
      r: 20
    - badge: '10'
      at:
      - 20
      - 2034
      r: 20
    - badge: '11'
      at:
      - 20
      - 2142
      r: 20
    - badge: '12'
      at:
      - 20
      - 2214
      r: 20
    - badge: '13'
      at:
      - 20
      - 2358
      r: 20
    - badge: '14'
      at:
      - 20
      - 2502
      r: 20
    - badge: '15'
      at:
      - 20
      - 2574
      r: 20
- id: cs-35
  file: images/cs-35-task-sequence.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_schedules'], ['BIM_PT_animation_tools', 'BIM_PT_task_icom', 'BIM_PT_task_qtos', 'BIM_PT_work_schedule_psets'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    C.op("enable_editing_task_sequence", task=t.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_schedules'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 930
      - 702
      r: 20
    - badge: '2'
      at:
      - 996
      - 817
      r: 20
    - badge: '3'
      at:
      - 1056
      - 817
      r: 20
    - badge: '4'
      at:
      - 20
      - 1206
      r: 20
    - badge: '5'
      at:
      - 20
      - 1278
      r: 20
    - badge: '6'
      at:
      - 809
      - 1242
      r: 20
    - badge: '7'
      at:
      - 1003
      - 1242
      r: 20
    - badge: '8'
      at:
      - 1137
      - 1242
      r: 20
    - badge: '9'
      at:
      - 20
      - 1350
      r: 20
    - badge: '10'
      at:
      - 20
      - 1422
      r: 20
- id: cs-36
  file: images/cs-36-task-calendar.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_schedules'], ['BIM_PT_animation_tools', 'BIM_PT_task_icom', 'BIM_PT_task_qtos', 'BIM_PT_work_schedule_psets'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    C.op("enable_editing_task_calendar", task=t.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_schedules'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 1206
      r: 20
    - badge: '2'
      at:
      - 1200
      - 1206
      r: 20
    - badge: '3'
      at:
      - 930
      - 702
      r: 20
- id: cs-37
  file: images/cs-37-task-icom.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_task_icom'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    from bonsai.bim.module.cost.data import CostSchedulesData
    def _draw(self, context):
        if not CostSchedulesData.is_loaded:
            CostSchedulesData.load()
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_work_schedules_cap"):
            c.draw = _draw
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_task_icom'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 280
      r: 20
    - badge: '2'
      at:
      - 252
      - 244
      r: 20
    - badge: '3'
      at:
      - 310
      - 244
      r: 20
    - badge: '4'
      at:
      - 369
      - 244
      r: 20
    - badge: '5'
      at:
      - 426
      - 244
      r: 20
    - badge: '6'
      at:
      - 694
      - 244
      r: 20
    - badge: '7'
      at:
      - 753
      - 244
      r: 20
    - badge: '8'
      at:
      - 963
      - 244
      r: 20
    - badge: '9'
      at:
      - 1021
      - 244
      r: 20
    - badge: '10'
      at:
      - 1078
      - 244
      r: 20
    - badge: '11'
      at:
      - 1137
      - 244
      r: 20
    - badge: '12'
      at:
      - 1200
      - 450
      r: 20
    - badge: '13'
      at:
      - 20
      - 450
      r: 20
- id: cs-38
  file: images/cs-38-task-quantity-sets.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_task_qtos'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    from bonsai.bim.module.cost.data import CostSchedulesData
    def _draw(self, context):
        if not CostSchedulesData.is_loaded:
            CostSchedulesData.load()
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_work_schedules_cap"):
            c.draw = _draw
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_task_qtos'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 280
      r: 20
    - badge: '2'
      at:
      - 1200
      - 280
      r: 20
    - badge: '3'
      at:
      - 20
      - 366
      r: 20
    - badge: '4'
      at:
      - 954
      - 322
      r: 20
    - badge: '5'
      at:
      - 1013
      - 322
      r: 20
    - badge: '6'
      at:
      - 1068
      - 322
      r: 20
    - badge: '7'
      at:
      - 1128
      - 322
      r: 20
    - badge: '8'
      at:
      - 20
      - 441
      r: 20
- id: cs-39
  file: images/cs-39-work-schedule-property-sets.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_schedule_psets'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    from bonsai.bim.module.cost.data import CostSchedulesData
    def _draw(self, context):
        if not CostSchedulesData.is_loaded:
            CostSchedulesData.load()
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_work_schedules_cap"):
            c.draw = _draw
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_schedule_psets'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 280
      r: 20
    - badge: '2'
      at:
      - 1200
      - 280
      r: 20
- id: cs-40
  file: images/cs-40-animation-tools.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_animation_tools', 'BIM_PT_tab_sequence'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    from bonsai.bim.module.cost.data import CostSchedulesData
    def _draw(self, context):
        if not CostSchedulesData.is_loaded:
            CostSchedulesData.load()
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_work_schedules_cap"):
            c.draw = _draw
    wp.should_show_visualisation_ui = True
    tool.Sequence.get_animation_props().should_show_task_bar_options = False
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_animation_tools'])
    C.pscroll(-3000)
  teardown: |
    tool.Sequence.get_work_schedule_props().should_show_visualisation_ui = False
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 360
      - 280
      r: 20
    - badge: '2'
      at:
      - 1200
      - 280
      r: 20
    - badge: '3'
      at:
      - 420
      - 424
      r: 20
    - badge: '4'
      at:
      - 694
      - 424
      r: 20
    - badge: '5'
      at:
      - 975
      - 424
      r: 20
    - badge: '6'
      at:
      - 240
      - 568
      r: 20
    - badge: '7'
      at:
      - 605
      - 568
      r: 20
    - badge: '8'
      at:
      - 840
      - 568
      r: 20
    - badge: '9'
      at:
      - 890
      - 712
      r: 20
    - badge: '10'
      at:
      - 320
      - 784
      r: 20
    - badge: '11'
      at:
      - 1200
      - 784
      r: 20
    - badge: '12'
      at:
      - 495
      - 928
      r: 20
    - badge: '13'
      at:
      - 1200
      - 928
      r: 20
- id: cs-41
  file: images/cs-41-work-calendars.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_calendars'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_calendars'])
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
    - badge: '3'
      at:
      - 20
      - 280
      r: 20
    - badge: '4'
      at:
      - 1025
      - 322
      r: 20
    - badge: '5'
      at:
      - 1083
      - 322
      r: 20
    - badge: '6'
      at:
      - 1142
      - 322
      r: 20
- id: cs-42
  file: images/cs-42-work-calendar-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_calendars'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cal = f.by_type("IfcWorkCalendar")[0]
    C.op("enable_editing_work_calendar", work_calendar=cal.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_calendars'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_work_calendar")
  annotate:
    items:
    - badge: '1'
      at:
      - 560
      - 280
      r: 20
    - badge: '2'
      at:
      - 1200
      - 280
      r: 20
    - badge: '3'
      at:
      - 20
      - 352
      r: 20
    - badge: '4'
      at:
      - 20
      - 712
      r: 20
- id: cs-43
  file: images/cs-43-work-calendar-times.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_calendars'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cal = f.by_type("IfcWorkCalendar")[0]
    C.op("enable_editing_work_calendar_times", work_calendar=cal.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_calendars'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_work_calendar")
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 280
      r: 20
    - badge: '2'
      at:
      - 20
      - 352
      r: 20
    - badge: '3'
      at:
      - 1200
      - 352
      r: 20
    - badge: '4'
      at:
      - 20
      - 424
      r: 20
    - badge: '5'
      at:
      - 1077
      - 466
      r: 20
    - badge: '6'
      at:
      - 1137
      - 466
      r: 20
- id: cs-44
  file: images/cs-44-animation-color-scheme.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_animation_Color_Scheme', 'BIM_PT_tab_sequence'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_default_animation_color_scheme")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_animation_Color_Scheme'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 540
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
      - 280
      r: 20
    - badge: '4'
      at:
      - 20
      - 470
      r: 20
    - badge: '5'
      at:
      - 600
      - 280
      r: 20
    - badge: '6'
      at:
      - 600
      - 470
      r: 20
- id: cs-45
  file: images/cs-45-4d-tools.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_4D_Tools', 'BIM_PT_tab_sequence'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_product_related_tasks")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_4D_Tools'])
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
      - 470
      r: 20
    - badge: '5'
      at:
      - 600
      - 280
      r: 20
    - badge: '6'
      at:
      - 669
      - 318
      r: 20
- id: cs-46
  file: images/cs-46-animation-settings.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_animation_tools', 'BIM_PT_tab_sequence'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    from bonsai.bim.module.cost.data import CostSchedulesData
    def _draw(self, context):
        if not CostSchedulesData.is_loaded:
            CostSchedulesData.load()
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_work_schedules_cap"):
            c.draw = _draw
    wp.should_show_visualisation_ui = True
    tool.Sequence.get_animation_props().should_show_task_bar_options = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_animation_tools'])
    C.pscroll(-3000)
  teardown: |
    tool.Sequence.get_work_schedule_props().should_show_visualisation_ui = False
    tool.Sequence.get_animation_props().should_show_task_bar_options = False
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 890
      - 712
      r: 20
    - badge: '2'
      at:
      - 20
      - 856
      r: 20
    - badge: '3'
      at:
      - 615
      - 856
      r: 20
    - badge: '4'
      at:
      - 1200
      - 927
      r: 20
    - badge: '5'
      at:
      - 1200
      - 990
      r: 20
- id: cs-47
  file: images/cs-47-snapshot-settings.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_animation_tools', 'BIM_PT_tab_sequence'], [])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = f.by_type("IfcWorkSchedule")[0]
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        C.op("expand_task", task=shell.id())
    t = next(x for x in f.by_type("IfcTask") if x.Name == "Ground floor walls and frame")
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == t.id())
    from bonsai.bim.module.cost.data import CostSchedulesData
    def _draw(self, context):
        if not CostSchedulesData.is_loaded:
            CostSchedulesData.load()
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_work_schedules_cap"):
            c.draw = _draw
    wp.should_show_snapshot_ui = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_animation_tools'])
    C.pscroll(-3000)
  teardown: |
    tool.Sequence.get_work_schedule_props().should_show_snapshot_ui = False
    C.op("disable_editing_task")
    C.op("disable_editing_work_schedule")
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 280
      r: 20
    - badge: '2'
      at:
      - 1200
      - 424
      r: 20
    - badge: '3'
      at:
      - 1200
      - 497
      r: 20
    - badge: '4'
      at:
      - 490
      - 640
      r: 20
    - badge: '5'
      at:
      - 1200
      - 640
      r: 20
---

<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-10.
Using a newer release? Panels move between versions; see [This edition](../about/edition.md).
</div>

# Costing and Scheduling

The **Costing and Scheduling** tab is the construction side of the model: what's new and what's existing, how much there is of everything, the resources that build it, what it costs, and when it's built. This page covers every panel on the tab, in every state each panel can be in, with every button, field and list.

To open the tab, click its icon (a calendar, seventh in the row) at the top of the Properties editor, or pick **Costing and Scheduling** from the drop-down under the icons.

![Screenshot cs-01 · The tab, with its first panels](images/cs-01-costing-and-scheduling-tab.png){ width="610" }

The tab has five groups of panels:

- **Status**: construction status for renovation work: new, existing, to be demolished.
- **Quantity Take-off**: measuring the model and writing its base quantities.
- **Resources**: crews, labour, equipment and materials.
- **Cost**: cost schedules, their items, quantities and rates.
- **Construction Scheduling**: work plans, work schedules and their tasks, calendars, and 4D animation.

Apart from **Status** and **Quantity Take-off**, the panels don't appear in an IFC2X3 project. [Chapter 34](../part-6-model-to-site/34-quantity-takeoff.md), [Chapter 35](../part-6-model-to-site/35-cost-schedules.md) and [Chapter 36](../part-6-model-to-site/36-work-schedules-4d/index.md) build the quantities, cost plan and programme shown on this page.

## Status

Filters the Viewport by construction status, for renovation work. A status is written to the element's `Pset_…Common` set, as its **Status** property, or to `EPset_Status` if its class has no common set.

![Screenshot cs-02 · Before the filters are on](images/cs-02-status.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Enable Status Filters** | Reads the statuses in the model and lists them (below) |

![Screenshot cs-03 · The statuses](images/cs-03-status-enabled.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Activate Status Filters** (refresh) | Shows and hides elements by the eyes below |
| 2 | **Disable Status Filters** (X) | Turns the filter off and shows everything. Turn it on again to re-read the statuses |
| 3 | Status | *No Status*, then the IFC statuses: **NEW**, **EXISTING**, **DEMOLISH**, **TEMPORARY**, **OTHER**, **NOTKNOWN** and **UNSET**, then any user-defined ones in the model |
| 4 | In use | Icons beside a status: a set of boxes when some element in the model has that status, an object when the active element has it. KMU is a new building with no statuses set, so only *No Status* is in use |
| 5 | Eye | Shows or hides the elements with that status |
| 6 | **Select Status Filter** (arrow) | Selects them |
| 7 | **Assign Status** (brush) | Gives the selected elements that status. ++alt++-click takes it away |

### Status

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-status-status-about"

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-status-status"

## Quantity Take-off

### Quantity Take-off

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-quantity-take-off-quantity-take-off-about"

Measures the model and writes its *base quantities*: the standard quantity sets, such as `Qto_WallBaseQuantities` with a wall's length, height, areas and volumes.

![Screenshot cs-04 · Ready to measure the selected wall](images/cs-04-quantity-take-off.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Quantifying N Selected Objects* | What will be measured: the selected objects, or *Quantifying All Objects* with nothing selected |
| 2 | Rule set | **IFC4 Base Quantities - IfcOpenShell** or **IFC4 Base Quantities - Blender**: every standard base quantity, measured by IfcOpenShell's geometry or by Blender's. An IFC4X3 project gets the IFC4X3 rule sets |
| 3 | **Fallback To Other Calculators** (round button) | When the chosen calculator can't measure something, try the other one |
| 4 | **Target Units** | **Length**, **Area**, **Volume**, **Mass** and **Time** units to write the quantities in. Leave them empty for the project's units |
| 5 | **Perform Quantity Take-off** | Measures and writes the quantity sets |

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-quantity-take-off-quantity-take-off"

### Manual Quantification

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-quantity-take-off-manual-quantification-about"

Writes one quantity, measured one way, to the selected elements: for a quantity no rule set provides. Starts closed.

![Screenshot cs-05 · One quantity](images/cs-05-manual-quantification.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Calculator** | **IfcOpenShell** or **Blender** |
| 2 | **Function** | What to measure, grouped by kind, such as *Length: Gross X* or *Area: Net Side Area*. *Gross* measures the element as if it had no openings, *net* takes them out |
| 3 | Unit | For a function that returns a measure: the unit to write it in |
| 4 | Quantity set and quantity | The names to write it to, such as `Qto_WallBaseQuantities` and `NetSideArea`, or your own (`My_Qto` and `MyDimension` until you change them) |
| 5 | **Calculate Single Quantity** | Measures and writes it |

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-quantity-take-off-manual-quantification"

### Simple Quantity Calculator

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-quantity-take-off-simple-quantity-calculator-about"

Quick measurements of meshes, not written anywhere. Starts closed.

![Screenshot cs-06 · The calculator](images/cs-06-simple-quantity-calculator.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Results** | The answer, ready to copy |
| 2 | **Calculate Circle Radius** | The radius of a circle through the selected vertices, in Edit Mode |
| 3 | **Calculate Edge Lengths** | The total length of the selected edges |
| 4 | **Calculate Face Areas** | The total area of the selected faces |
| 5 | **Calculate Object Volumes** | The volume of the selected objects |
| 6 | **Calculate Formwork Area** | Every exposed surface except the top, with touching objects merged first so their shared faces don't count |
| 7 | **Calculate Side Formwork Area** | The vertical faces only |

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-quantity-take-off-simple-quantity-calculator"

### Parametric Cost Relationships

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-quantity-take-off-parametric-cost-relationships-about"

The cost items whose quantity is linked to the selected element. Starts closed.

![Screenshot cs-07 · A wall's cost item](images/cs-07-parametric-cost-relationships.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Relating Cost Item* | The cost items that take a quantity from this element. *No Related Cost Item* if none; *No Selected Object* with nothing selected |
| 2 | *Cost item name* | |
| 3 | *Quantity name* | The quantity it takes, such as the wall's `NetSideArea` |
| 4 | *Quantity value* | Its value, in the project's units |
| 5 | *Quantity type* | `IfcQuantityArea`, `IfcQuantityVolume` and so on |

Here the wall counts in two items called *External walls*: one in each of the project's two cost plans ([Chapter 35](../part-6-model-to-site/35-cost-schedules.md) builds one and imports the other from CSV).

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-quantity-take-off-parametric-cost-relationships"

## Resources

Construction resources: the crews, labour, equipment, materials and products that build the project, and subcontracts. Resources are assigned to tasks and cost items, which is how a programme gets durations from productivity and a cost plan gets rates from labour and plant. KMU has no resources, so the pictures below use a small crew added for the purpose.

![Screenshot cs-08 · Before loading, with none in the project](images/cs-08-resources.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Resources Found* | How many resources the project has, or *No Resources found.* |
| 2 | **Load Resources** (pencil) | Opens the list (below) |
| 3 | **Import Resources** | Reads resources from a `.csv` file |
| 4 | **Export Resources** | Writes them to a `.csv` file |

![Screenshot cs-09 · A crew of bricklayers, a crane and blocks, with the bricklayers highlighted](images/cs-09-resources-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Resources Found* | How many there are |
| 2 | Close (X) | Closes the list |
| 3 | **Add SubContract** | Adds a top-level subcontract resource |
| 4 | **Add Crew** | Adds a top-level crew, to hold other resources |
| 5 | Add inside | Adds a **SubContract**, **Equipment**, **Labor**, **Material** or **Product** resource inside the highlighted one. Not shown when a subcontract is highlighted |
| 6 | **Enable Editing Resource Time** (clock) | For labour and equipment: edits when and how much the resource is used (below) |
| 7 | **Enable Editing Resource Base Quantity** | Its base quantity: how much of it there is, such as hours of labour or a volume of material (below) |
| 8 | **Enable Editing Resource Costs** (disc) | Its cost values, such as an hourly rate (below) |
| 9 | **Enable Editing Resource** (pencil) | Edits its attributes (below) |
| 10 | **Remove Resource** (X) | Deletes it, with anything inside it |
| 11 | Columns | Each resource's **Name** and **Schedule Usage**, how many of it are needed: two cranes, three bricklayers |
| 12 | Resource list | The resources, nested under their crew or subcontract. Click a triangle to open or close one. Double-click a name to rename it |
| 13 | Assign or unassign (diamond) | With an object selected: hollow to assign the resource to the selected objects, filled to unassign it |
| 14 | **Resource Tools** | Shows the productivity tools (below) |
| 15 | **Resource Quantity Sets** | Quantity sets of the highlighted resource, added and edited as an element's are on the [Object Information](object-information.md) tab |
| 16 | **Resource Property Sets** | Property sets of the highlighted resource, the same way |

![Screenshot cs-10 · Editing the bricklayers' attributes](images/cs-10-resources-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Resource** (tick) | Saves the attributes. The same tick and cancel appear on the resource's row |
| 2 | Cancel (X) | Discards the changes |
| 3 | Attributes | **GlobalId**, **Name**, **Description**, **ObjectType**, **Identification** and **LongDescription** |
| 4 | **PredefinedType** | The kind within the class, such as `CARPENTRY` or `MASONRY` for labour |

![Screenshot cs-11 · Editing the bricklayers' usage](images/cs-11-resources-time.png){ width="610" }

The resource's time data, its `IfcResourceTime`. Fields left empty stay unset.

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Resource Usage** (tick) | Saves it |
| 2 | Cancel (X) | Discards the changes |
| 3 | **Name** | |
| 4 | **DataOrigin** | Whether the figures are **MEASURED**, **PREDICTED** or **SIMULATED** |
| 5 | **ScheduleWork** | How much work is planned, as a duration such as `P5D` or `PT40H` |
| 6 | **ScheduleUsage** | What share of the resource is planned to be used: 1.0 for full time |
| 7 | **ScheduleStart**, **ScheduleFinish** | When it's planned to be used. The clock button opens a date picker |
| 8 | **ScheduleContour** | How the work is spread over that time, as text |
| 9 | **LevelingDelay** | A delay added to resolve overallocation |
| 10 | **IsOverAllocated** | Whether it's planned for more than it can give |
| 11 | **StatusTime** | The date the actual figures below were recorded |
| 12 | **ActualWork**, **ActualUsage**, **ActualStart**, **ActualFinish** | What really happened |
| 13 | **RemainingWork**, **RemainingUsage** | What's left |
| 14 | **Completion** | How much is done, from 0 to 1 |

![Screenshot cs-12 · The bricklayers' base quantity, before one is added](images/cs-12-resources-quantity.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Quantity class | The kind of quantity: `IfcQuantityTime` for labour, `IfcQuantityVolume` or `IfcQuantityWeight` for a material, and so on |
| 2 | **Add Resource Quantity** (+) | Adds the base quantity. Once there is one, it shows its name and value, with a pencil to edit it and an X to remove it; a material also gets **Calculate Resource Quantity**, which adds up the same-named quantity of the elements its tasks build |

![Screenshot cs-13 · The bricklayers' costs, before one is added](images/cs-13-resources-costs.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Cost type | **Fixed** (a single amount), **Sum** (adds up the values inside) or **Category** (a named column, with a field for its name) |
| 2 | **Add Cost Value** (+) | Adds the value. Each value then has a formula icon, to type it as a formula such as `45 * 1.2`, a pencil for its attributes and an X |

![Screenshot cs-14 · The productivity tools for the bricklayers](images/cs-14-resources-tools.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Resource Tools** | Shows the tools. They work for labour and equipment only; other resources show *Resource type cannot have productivity data* |
| 2 | *Schedule Work* | The resource's work. With none stored, it's marked *(Derived)* with an asterisk: for a crew, the total of the work stored on the resources in it, in hours; for anything else, *None h\** |
| 3 | **Schedule Usage** | How many are needed, as in the list |
| 4 | **Calculate Resource Work**, **Calculate Resource Usage** | Work out the work from the productivity and the quantities its tasks build, or the usage from the work and the task's duration |
| 5 | Lock | **Constrain Resource Work**: locks the value, so calculating leaves it as it is. Click the closed lock to unlock it |
| 6 | *Productivity* | The resource's productivity rate, such as *100 NetVolume / P1D*; an inherited rate from its crew, marked with an asterisk; or *No productivity data found* |
| 7 | **Add Productivity** (+) | Adds a rate, or with one already there, **Edit Productivity** (pencil) and remove (X). It's stored in `EPset_Productivity` |

### Resources

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-resources-resources-about"

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-resources-resources"

#### Resource Quantity Sets

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-resources-resources-resource-quantity-sets-about"

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-resources-resources-resource-quantity-sets"

#### Resource Property Sets

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-resources-resources-resource-property-sets-about"

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-resources-resources-resource-property-sets"

## Cost

### Cost Schedules

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-cost-schedules-about"

A cost schedule is a cost plan, an estimate, a tender or a schedule of rates: a tree of cost items, each with a quantity and a value.

![Screenshot cs-15 · The project's two cost plans](images/cs-15-cost-schedules.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Export All Schedules** | Writes every schedule to a spreadsheet, as CSV, XLSX or ODS, in a folder you choose |
| 2 | **Export Cost Schedule to PDF** (printer) | Prints a schedule to PDF, with options for the cover page, descriptions and how much of the tree to show. Greyed out until the `typst` Python package is installed, which the **Pip Install** box in *Quality and Coordination › Debug* can do |
| 3 | *Cost Schedules Found* | How many schedules there are, or *No Cost Schedules found.* |
| 4 | **Add Cost Schedule** (+) | Adds an empty schedule |
| 5 | **Import Cost Schedule CSV** | Builds a schedule from a CSV file, as [Chapter 35](../part-6-model-to-site/35-cost-schedules.md#import-a-schedule-from-csv) does |
| 6 | Schedule | Each schedule, as *name[type]* |
| 7 | **Enable Editing Cost Items** (list) | Opens its cost items (below) |
| 8 | **Enable Editing Cost Schedule Attributes** (pencil) | Edits its attributes (below) |
| 9 | **Copy Cost Schedule** | Copies it with its items |
| 10 | **Remove Cost Schedule** (X) | Deletes it |

![Screenshot cs-16 · Editing the design-stage estimate](images/cs-16-cost-schedule-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Cost Schedule** (tick) | Saves the attributes |
| 2 | Cancel (X) | Closes the schedule |
| 3 | *Linked CSV* | The CSV file the schedule was imported from, with buttons to re-read it and to unlink it; or *No CSV file found* |
| 4 | **Import Cost Schedule CSV** | Links and reads a CSV file |
| 5 | **Export spreadsheet** | Writes this schedule to a spreadsheet |
| 6 | **Generate spreadsheet browser** | Opens the schedule as a page in Bonsai's web interface, in your browser |
| 7 | **Project Currency** | Shows the currency settings (below) |
| 8 | **Schedule Columns** | Shows the column settings (below) |
| 9 | **Assigned** | Selects every element the schedule counts |
| 10 | **Unassigned** | Selects every element no cost item counts: a quick check for something missed |
| 11 | Attributes | **GlobalId**, **Name**, **Description**, **ObjectType** and **Identification** |
| 12 | **PredefinedType** | The kind of schedule: `BUDGET`, `COSTPLAN`, `ESTIMATE`, `TENDER`, `PRICEDBILLOFQUANTITIES`, `UNPRICEDBILLOFQUANTITIES` or `SCHEDULEOFRATES` |
| 13 | **Status** | Such as *DRAFT* or *APPROVED*, as text |
| 14 | **SubmittedOn**, **UpdateDate** | Dates, as ISO date-times |

![Screenshot cs-17 · The estimate's items, with External walls highlighted](images/cs-17-cost-items.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Cancel (X) | Closes the schedule |
| 2 | *Linked CSV* | As above |
| 3 | **Import Cost Schedule CSV** | As above |
| 4 | **Export spreadsheet** | As above |
| 5 | **Generate spreadsheet browser** | As above |
| 6 | **Project Currency** | Shows the currency (pictured below) |
| 7 | **Schedule Columns** | Shows the columns (pictured below) |
| 8 | **Assigned** | Selects every element the schedule counts |
| 9 | **Unassigned** | Selects every element no cost item counts |
| 10 | *Cost Item Tools* | |
| 11 | **Add Summary Cost** | Adds a top-level item |
| 12 | **Expand All** | Opens every item in the tree |
| 13 | **Contract All** | Closes them |
| 14 | **Edit** | Shows the editing buttons for the highlighted item (pictured below) |
| 15 | **Add** | Adds an item inside the highlighted one |
| 16 | **Copy** | Copies the highlighted item |
| 17 | **Delete** | Deletes it, with the items inside it |
| 18 | Columns | **ID**, **Name**, **Quantity**, **Value**, any schedule columns, **Total Cost** and **Rate**. In a schedule of rates, **Unit** replaces **Quantity** |
| 19 | Item list | The items, as a tree. Double-click an ID or name to change it. A magnifier in the **Rate** column shows which rate an item takes its value from |
| 20 | **Cost Item Quantities** | The elements, tasks and resources the item counts (below) |
| 21 | **Cost Item Rates** | Assigns a rate from a schedule of rates (below) |
| 22 | **Cost Item Classifications** | Classification references for the item, as for an element on the Object Information tab |

![Screenshot cs-18 · With the columns, currency and editing buttons shown](images/cs-18-cost-items-settings.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Column name | A name for a new schedule column, such as *Labour* or *Material* |
| 2 | **Add Cost Column** (+) | Adds it. A column is a cost *category*: each item can carry a separate value in it |
| 3 | Column list | The schedule's columns, each with an X to remove it |
| 4 | *Currency used* | The project's currency, here *EUR*. With none: *No currency set*, a currency list (or **Custom** with an ISO 4217 code) and **+** |
| 5 | Remove (X) | Removes the currency |
| 6 | **Change Cost Item Parent** (link) | Turns on parent-picking: a link appears on each row; click one to move the highlighted item under it |
| 7 | **Enable Reorder** (sort) | Shows up and down arrows on the rows |
| 8 | **Enable Editing Cost Item Quantities** | The item's own quantities (below). Not shown in a schedule of rates |
| 9 | **Enable Editing Cost Item Values** (disc) | The item's values (below) |
| 10 | **Enable Editing Cost Item Attributes** (pencil) | Its attributes (below) |
| 11 | **Edit** | Shows or hides these buttons |

![Screenshot cs-19 · Editing the External walls item](images/cs-19-cost-item-attributes.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Attributes | **GlobalId**, **Name**, **Description**, **ObjectType** and **Identification**, the item's code, such as *330* |
| 2 | **PredefinedType** | Left as `USERDEFINED` or `NOTDEFINED`: IFC has no list of cost item kinds |
| 3 | **Edit Cost Item** (tick) | Saves them |
| 4 | Cancel (X) | Discards the changes |

![Screenshot cs-20 · The item's quantities: one wall area each](images/cs-20-cost-item-quantities-editing.png){ width="610" }

The quantities that make up the item's quantity. Quantities taken from the model are listed here too: one per wall, here. Cancel (X) on the edit row closes them.

| # | Control | What it does |
| --- | --- | --- |
| 1 | Quantity class | The kind of quantity. Once the item has one, it's fixed: here `IfcQuantityArea` |
| 2 | **Add Cost Item Quantity** (+) | Adds a quantity you type in, for something not in the model |
| 3 | Quantities | Each quantity, by name and value |
| 4 | **Enable Editing Cost Item Quantity** (pencil) | Edits it: its name, value and formula |
| 5 | **Remove Cost Item Quantity** (X) | Removes it |

![Screenshot cs-21 · The item's value: €420 per m²](images/cs-21-cost-item-values.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Cost type | **Fixed** (a number), **Sum** (adds up the items inside) or **Category** (a schedule column) |
| 2 | Value | For **Fixed**, the amount; for **Category**, the column's name |
| 3 | **Add Value** | Adds it |
| 4 | Value | Each value, as formula and result: here *420.00 = 420.0* |
| 5 | **Enable Editing Cost Item Value Formula** | Edits it as a formula, such as `420 * 1.19` |
| 6 | **Enable Editing Cost Item Value** (pencil) | Edits its attributes: name, category, unit basis and so on |
| 7 | **Remove Cost Value** (X) | Removes it |

The next four panels sit under **Cost Schedules** and act on the highlighted item. They start closed.

![Screenshot cs-22 · External walls, linked to five walls by their GrossSideArea](images/cs-22-cost-item-quantities.png){ width="610" }

**Cost Item Quantities** links the item to things in the model, in three columns: elements, tasks and resources. A link carries a quantity, so the item's quantity follows the model: change a wall and the estimate changes with it.

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Elements (n)* | How many elements the item is linked to |
| 2 | **Select Cost Item Products** (arrow) | Selects them in the viewport |
| 3 | **Assign Cost Item Quantity** (list icon) | With elements selected: links them, taking the quantity named at 11 from each |
| 4 | **Assign Cost Item Quantity** (+) | With elements selected: links them without a quantity, so the item counts them instead |
| 5 | **Unassign Cost Item Quantity** (−) | Unlinks the selected elements |
| 6 | **Show nested** | Lists the elements of nested items too |
| 7 | Element list | Each element with its quantity, an arrow to select it and an X to unlink it. Here the five ground-floor walls, at about 46 to 69 m² each |
| 8 | *Tasks (n)* | The same for tasks: the + buttons appear once a task is highlighted in **Work Schedules** |
| 9 | **Calculate Cost Item Resource Value** (disc) | Works out the item's value from its resources. It replaces any values the item has |
| 10 | **Clear assignments** | Unlinks every element (or task, or resource, under its own column) |
| 11 | Quantity name | Which of the elements' quantities to take: here `GrossSideArea`. Only the quantities the selected elements have are listed |

The resources column works the same way, with the + buttons once a resource is highlighted in **Resources**.

![Screenshot cs-23 · Taking a rate from another schedule](images/cs-23-cost-item-rates.png){ width="610" }

**Cost Item Rates** takes the item's value from another schedule, rather than typing it. The item keeps a link to the rate, so when the rate changes, the item's value changes too.

| # | Control | What it does |
| --- | --- | --- |
| 1 | Schedule | The schedule to take rates from. Every cost schedule in the project is listed, not only schedules of rates: here the estimate itself |
| 2 | **Assign Cost Rate Value** | Gives the active item the highlighted rate's value. An item has one rate at a time: assigning another replaces it |
| 3 | Rates | The schedule's items, with their ID, name, unit, value and total |

![Screenshot cs-24 · No library loaded yet](images/cs-24-cost-item-classifications.png){ width="610" }

**Cost Item Classifications** gives the item a classification reference, such as a cost code from a standard elemental breakdown. It works as for elements: see *Object Information › Classification References*.

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Source** | **IFC File**, **Manual Entry**, or a bSDD dictionary |
| 2 | Active library | *No Active Classification Library* until you load one |
| 3 | Import (arrow) | Loads a classification library file |
| 4 | References | The item's references. *No References* here |

![Screenshot cs-25 · A rate in the schedule of rates, ready for types](images/cs-25-cost-item-types.png){ width="610" }

**Cost Item Types** is shown instead of **Cost Item Quantities** while you edit a schedule of rates. A rate is linked to element types rather than to elements, so every wall of a type can share the type's rate.

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Elements* | The types the rate is assigned to |
| 2 | **Assign Cost Item To Product Types** (+) | Assigns it to the selected or active types |
| 3 | **Unassign** (−) | Removes the selected types |
| 4 | **Select Cost Item Products** (arrow) | Selects the elements of those types |
| 5 | *Tasks* | The tasks the rate is linked to |
| 6 | **Calculate Cost Item Resource Value** (disc) | Works out the rate from its resources, as above |
| 7 | Lists | Types, tasks and resources. All empty here: the rate is new |

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-cost-schedules"

#### Cost Item Quantities

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-cost-schedules-cost-item-quantities-about"

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-cost-schedules-cost-item-quantities"

#### Cost Item Types

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-cost-schedules-cost-item-types-about"

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-cost-schedules-cost-item-types"

#### Cost Item Rates

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-cost-schedules-cost-item-rates-about"

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-cost-schedules-cost-item-rates"

#### Cost Item Classifications

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-cost-schedules-cost-item-classifications-about"

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-cost-schedules-cost-item-classifications"

### 5D Tools

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-5d-tools-about"

Which cost items the selected element is in. Starts closed.

![Screenshot cs-26 · A ground-floor wall, in two cost items](images/cs-26-5d-tools.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Get Product Cost Assignments** | Lists the active element's cost items |
| 2 | Cost items | Each item it's in. The wall is in *External walls* twice: once in each cost plan |
| 3 | **Highlight Product Cost Items** (pen) | Highlights the item in **Cost Schedules**. Its schedule has to be the one open there, or it reports *Cost schedule is not active* |
| 4 | Quantity | The element's share of the item: here *53.44/566.21 m2*, the wall's 53.44 m² out of the item's 566.21 m² |

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-cost-5d-tools"

## Construction Scheduling

### Work Plans

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-plans-about"

A work plan groups work schedules, such as a main contractor's programme with its subcontractors'. Starts closed.

![Screenshot cs-27 · With no work plans](images/cs-27-work-plans.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Work Plans Found* | How many work plans there are, or *No Work Plans found.* |
| 2 | **Add Work Plan** (+) | Adds one |

![Screenshot cs-28 · A work plan, assigning a schedule to it](images/cs-28-work-plans-editing.png){ width="610" }

KMU has no work plan; this one was added for the picture. Each plan, when no plan is being edited, has a **pencil** for its attributes, a schedules icon to open its work schedules (as here) and an **X** to delete it.

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Work Plans Found* | |
| 2 | **Add Work Plan** (+) | |
| 3 | Work plan | The plan being edited |
| 4 | **Cancel** | Closes it |
| 5 | Work schedule | A schedule to put in the plan. *No schedules found. See Work Schedule Panel* if there are none |
| 6 | **Assign Work Schedule** (+) | Puts it in the plan. Each assigned schedule is then listed with an X to take it out |

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-plans"

### Work Schedules

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-schedules-about"

A work schedule is a construction programme: a tree of tasks, with dates, links between them and the elements each one builds.

![Screenshot cs-29 · The construction programme](images/cs-29-work-schedules.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Work Schedules Found* | How many there are, or *No Work Schedules found.* |
| 2 | **Add Work Schedule** (+) | Adds one |
| 3 | **Import Work Schedule CSV** | Builds a schedule from a CSV file of tasks. Primavera P6 (`.xml`, `.xer`), Powerproject (`.pp`) and Microsoft Project (`.xml`) files import from **File › Import**, and P6 and Microsoft Project files export from **File › Export** |
| 4 | Schedule | Each schedule, as *name[type]* |
| 5 | **Enable Editing Work Schedule Tasks** | Opens its tasks (below) |
| 6 | **Enable Editing Work Schedule** (pencil) | Edits its attributes (below) |
| 7 | **Copy Work Schedule** | Copies it with its tasks |
| 8 | **Remove Work Schedule** (X) | Deletes it |

![Screenshot cs-30 · Editing the programme's attributes](images/cs-30-work-schedule-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Work Schedule** (tick) | Saves the attributes |
| 2 | Cancel (X) | Discards the changes |
| 3 | Attributes | **GlobalId**, **Name**, **Description**, **ObjectType** and **Identification** |
| 4 | **CreationDate** | When the schedule was made |
| 5 | **Purpose** | What it's for, as text |
| 6 | **Duration**, **TotalFloat** | Years, months, days, hours, minutes and seconds |
| 7 | **StartTime**, **FinishTime** | When the work starts and finishes. Tasks are scheduled from **StartTime** |
| 8 | **PredefinedType** | **ACTUAL**, **BASELINE** or **PLANNED**. Only a planned schedule can have baselines |
| 9 | **Work Schedule Property Sets** | The schedule's property sets (below) |
| 10 | **Animation Tools** | 4D animation of the schedule (below) |

![Screenshot cs-31 · The programme's tasks, with A20 highlighted](images/cs-31-tasks.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Cancel** | Closes the tasks |
| 2 | **Generate Gantt** | Opens the programme as a Gantt chart in Bonsai's web interface, in your browser |
| 3 | **Re-calculate Schedule** | Works out every task's dates from the durations, the links between tasks and the calendar |
| 4 | **Schedule Columns** | Shows the column settings (pictured below) |
| 5 | **Select Assigned** | Selects every element the schedule's tasks build |
| 6 | **Select Unassigned** | Selects every element no task builds |
| 7 | **Baselines** | For a planned schedule: shows the baselines. **Add Baseline** saves a named copy of the current dates; each baseline has **Compare** (a Gantt chart of it against the programme), **Display Schedule** and X |
| 8 | *Task Tools* | |
| 9 | **Add Summary Task** | Adds a top-level task |
| 10 | **Expand All** | Opens every task in the tree |
| 11 | **Contract All** | Closes them |
| 12 | **Edit** | Shows or hides the buttons below the row |
| 13 | **Add** | Adds a task inside the highlighted one |
| 14 | **Copy** | Copies the highlighted task |
| 15 | **Delete** | Deletes it, with the tasks inside it |
| 16 | **Select Elements** | Selects the elements the task builds |
| 17 | **Auto Select** | Selects them whenever you click a task |
| 18 | **Enable Reorder** (sort) | Shows up and down arrows on the rows |
| 19 | **Enable Editing Task Sequence** | The task's links to other tasks (below) |
| 20 | **Enable Editing Task Time** (clock) | Its dates and duration (below) |
| 21 | **Enable Editing Task Calendar** | Its calendar (below) |
| 22 | **Enable Editing Task Attributes** (pencil) | Its attributes (below) |
| 23 | Columns | **ID** (**I**, here, for lack of room), **Name** and any columns you add |
| 24 | Task list | The tasks, as a tree. A date with an asterisk, such as `2027-03-08*`, is derived: worked out from the task's children or links rather than stored on it |
| 25 | **Task ICOM** | The highlighted task's inputs, resources and outputs (below) |
| 26 | **Task Quantity Sets** | Its quantity sets (below) |
| 27 | **Work Schedule Property Sets** | The schedule's property sets (below) |
| 28 | **Animation Tools** | 4D animation (below) |

![Screenshot cs-32 · With the column settings shown](images/cs-32-tasks-columns.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Setup Default Columns** | Adds the usual columns: start, finish and duration |
| 2 | Column kind | **IfcTask** (a task attribute), **IfcTaskTime** (a time attribute) or **Special** (worked-out values such as the number of elements) |
| 3 | Attribute | Which attribute, such as **GlobalId** or **ScheduleStart** |
| 4 | **Set Task Sort Column** (sort) | Sorts the tasks by that attribute |
| 5 | Reverse | Reverses the sort |
| 6 | **Add Task Column** (+) | Adds the column |
| 7 | Column list | The task list's extra columns, each with an X to remove it |

![Screenshot cs-33 · Editing A20's attributes](images/cs-33-task-attributes.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Task** (tick) | Saves the attributes |
| 2 | **Cancel** | Discards the changes |
| 3 | Tick boxes | Appear on every row while you edit: tick the tasks to copy values to |
| 4 | Attributes | **GlobalId**, **Name**, **Description**, **ObjectType**, **Identification** and **LongDescription** |
| 5 | **Status** | Such as *Not started* or *Complete*, as text |
| 6 | **WorkMethod** | How the work is done, as text |
| 7 | **IsMilestone** | Marks a milestone, a task with no duration |
| 8 | **Priority** | A number, for your own ordering |
| 9 | **PredefinedType** | **CONSTRUCTION**, **DEMOLITION**, **INSTALLATION**, **MOVE**, **OPERATION** and others. 4D animation colours elements by it |
| 10 | **Copy Task Attribute** | Copies that attribute's value to the ticked tasks |

![Screenshot cs-34 · Editing A20's time](images/cs-34-task-time.png){ width="610" }

The task's time, its `IfcTaskTime`. Dates have a clock button that opens a date picker.

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Task Time** (tick) | Saves it |
| 2 | **Cancel** | Discards the changes |
| 3 | **Name**, **UserDefinedDataOrigin** | |
| 4 | **DataOrigin** | Whether the figures are **MEASURED**, **PREDICTED** or **SIMULATED** |
| 5 | **DurationType** | **WORKTIME** counts working time only, by the task's calendar; **ELAPSEDTIME** counts every day |
| 6 | **ScheduleDuration** | How long the task takes: years, months, days, hours, minutes and seconds. Here 15 days |
| 7 | **ScheduleStart**, **ScheduleFinish** | When it's planned. **Re-calculate Schedule** works these out from the duration and the links |
| 8 | **EarlyStart**, **EarlyFinish** | The earliest it can happen, from the critical path calculation |
| 9 | **LateStart**, **LateFinish** | The latest it can happen without delaying the end |
| 10 | **FreeFloat**, **TotalFloat** | How much it can slip without delaying the next task, or the end |
| 11 | **IsCritical** | On the critical path: it can't slip at all |
| 12 | **StatusTime** | The date the actual figures below were recorded |
| 13 | **ActualDuration**, **ActualStart**, **ActualFinish** | What really happened |
| 14 | **RemainingTime** | What's left |
| 15 | **Completion** | How much is done, from 0 to 1 |

![Screenshot cs-35 · A20's links to other tasks](images/cs-35-task-sequence.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Cancel** | Closes the links |
| 2 | **Assign Predecessor** (left arrow) | On every other row: makes that task a predecessor of the highlighted one. A dotted arrow means it already is; click it to remove the link |
| 3 | **Assign Successor** (right arrow) | The same, for a successor |
| 4 | *Predecessors* | How many there are, then each one |
| 5 | Predecessor | Its ID and name, an arrow to select it, and the **SequenceType**: `FINISH_START` and so on |
| 6 | **Add Time Lag** | Adds a lag, such as `P2D` for two days. With one, **Edit Time Lag** and an X to remove it |
| 7 | **Edit Sequence** | Changes the **SequenceType**: **START_START**, **START_FINISH**, **FINISH_START** or **FINISH_FINISH** |
| 8 | **Unassign** (X) | Removes the link |
| 9 | *Successors* | How many there are, then each one |
| 10 | Successor | As for a predecessor, with the same buttons |

![Screenshot cs-36 · A20's calendar, before one is assigned](images/cs-36-task-calendar.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Calendar | One of the project's work calendars. *Must Create a Calendar First* if there are none. Once a task has a calendar, its name shows with an X to remove it |
| 2 | **Edit Task Calendar** (+) | Assigns it. A task without a calendar uses its parent task's, and so on up the tree: here A20 follows *Shell and core* |
| 3 | **Cancel** | Closes it |

The next four panels sit under **Work Schedules** and act on the highlighted task, or on the schedule itself. They start closed.

![Screenshot cs-37 · What A20 builds: the ground-floor walls, columns and beams](images/cs-37-task-icom.png){ width="610" }

**Task ICOM** links the task to what goes in, what it uses and what comes out: inputs, resources and outputs. The outputs are what a 4D animation shows being built.

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Inputs (n)* | Elements the task works on or takes away, such as a wall to be demolished |
| 2 | **Assign Process** (+) | With elements selected: makes them inputs |
| 3 | **Select Task Related Inputs** (arrow) | Selects the inputs. A − to remove inputs appears once there are some: it removes the selected elements, or with nothing selected, the highlighted one |
| 4 | **Show nested** (tree) | Lists the inputs of the task's subtasks too |
| 5 | *Resources (n)* | Resources assigned to the task, with + and − once a resource is highlighted in **Resources** |
| 6 | **Calculate Task Duration** (clock) | Works out the duration from the resources' work. A crew with 10 days of work at 200% gives 5 days. Without resources, nothing changes |
| 7 | **Show nested** (tree) | The same, for resources |
| 8 | **Assign Product** (+) | With elements selected: makes them outputs |
| 9 | **Unassign Product** (−) | Removes outputs, as for inputs |
| 10 | **Select Task Related Products** (arrow) | Selects the outputs |
| 11 | **Show nested** (tree) | The same, for outputs |
| 12 | Outputs | Each output with an arrow to select it. Here wall EW-340, the stair, a beam and columns |
| 13 | Lists | Inputs and resources. Both empty for A20 |

![Screenshot cs-38 · A20's base quantities: 15 days of work](images/cs-38-task-quantity-sets.png){ width="610" }

**Task Quantity Sets** holds quantities on the task, as for an element's. `Qto_TaskBaseQuantities` has `StandardWork`, the time the work takes: 15 for A20, its 15 days. No unit shows because the KMU project sets no time unit.

| # | Control | What it does |
| --- | --- | --- |
| 1 | Quantity set name | **Custom Qto** or a standard set for tasks |
| 2 | **Add Qto** (+) | Adds it |
| 3 | Set | Expand and its name |
| 4 | **Enable Editing** (pencil) | Edits the values |
| 5 | Template | The set comes from a template |
| 6 | **Select Template** (magnifier) | Finds the template it comes from |
| 7 | **Remove** (X) | Removes the set |
| 8 | Quantities | Each quantity and its value |

![Screenshot cs-39 · Property sets on the schedule](images/cs-39-work-schedule-property-sets.png){ width="610" }

**Work Schedule Property Sets** holds properties on the schedule itself, not on a task. It works as for an element's property sets.

| # | Control | What it does |
| --- | --- | --- |
| 1 | Property set name | **Custom Pset** or a standard set for work schedules |
| 2 | **Add Pset** (+) | Adds it |

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-schedules"

#### Task ICOM

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-schedules-task-icom-about"

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-schedules-task-icom"

#### Task Quantity Sets

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-schedules-task-quantity-sets-about"

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-schedules-task-quantity-sets"

#### Work Schedule Property Sets

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-schedules-work-schedule-property-sets-about"

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-schedules-work-schedule-property-sets"

#### Animation Tools

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-schedules-animation-tools-about"

Plays the schedule in the viewport, the 4D view: each task's outputs appear, coloured, as its dates go by. The two buttons at the top switch between an animation over a date range and a snapshot of a single date.

![Screenshot cs-40 · Animation settings for the construction schedule](images/cs-40-animation-tools.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Animation Settings** | Shows the animation settings, as here |
| 2 | **Snapshot Settings** | Shows the snapshot settings instead (below) |
| 3 | **Start Date** | The first date to show. The button shows the date once it's set |
| 4 | **Finish Date** | The last date |
| 5 | **Guess** | Sets both from the schedule: its earliest start and latest finish |
| 6 | Speed type | **Frame-based** (so many frames = so much real time), **Duration-based** (so many seconds of video = so much real time) or **Multiplier** (so many times real speed) |
| 7 | Frames | For **Frame-based**: how many frames, |
| 8 | Real time | and how much schedule time they show. Here 24 frames for a week (`1 w`) |
| 9 | **Task Bars** | Shows the task bar options (below) |
| 10 | Color scheme | A saved colour scheme to use, or *No Color Scheme Saved*: then the default colours are used (see *Animation Color Scheme*) |
| 11 | **Create Animation** | Animates the outputs over the date range: keyframes their visibility and colour, adds a date text, and draws any task bars. Greyed out until the dates are set |
| 12 | **Add Camera** | Adds a camera, *4D Camera*, framing the visible model |
| 13 | **Reset Animation** | Removes the animation: clears the elements' keyframes (including any of your own), colours and hidden state. It doesn't restore animation or colours they had before |

![Screenshot cs-46 · Task bar options](images/cs-46-animation-settings.png){ width="610" }

Task bars are Gantt bars drawn in the viewport beside the model, filling as each task goes on.

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Task Bars** | Shows these options |
| 2 | **Enable Selection** | Adds a column to the task list in **Work Schedules**, to pick which tasks get a bar |
| 3 | **Generate bars** | Draws the bars for those tasks |
| 4 | **Progress Bar** | The colour of the part done |
| 5 | **Full Bar** | The colour of the whole bar |

![Screenshot cs-47 · A snapshot of one date](images/cs-47-snapshot-settings.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Snapshot Settings** | Shows these settings |
| 2 | **Date** | The date to show |
| 3 | **Create SnapShot** | Colours the model as it stands on that date: built, under way or not started. Greyed out until the date is set |
| 4 | **Add Camera** | As above |
| 5 | **Reset Animation** | Clears the snapshot |

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-schedules-animation-tools"

### Work Calendars

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-calendars-about"

Working days and hours, and holidays, for scheduling tasks in working time. Starts closed.

![Screenshot cs-41 · The 5-day week](images/cs-41-work-calendars.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Work Calendars Found* | How many calendars there are, or *No Work Calendars found.* |
| 2 | **Add Work Calendar** (+) | Adds one |
| 3 | Calendar | Each calendar, by name |
| 4 | **Enable Editing Work Calendar Times** (grid) | Its working and exception times (below) |
| 5 | **Enable Editing Work Calendar** (pencil) | Its attributes (below) |
| 6 | **Remove Work Calendar** (X) | Deletes it |

![Screenshot cs-42 · Editing the calendar's attributes](images/cs-42-work-calendar-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Work Calendar** | Saves the attributes |
| 2 | Cancel (X) | Discards the changes |
| 3 | Attributes | **GlobalId**, **Name**, **Description**, **ObjectType** and **Identification** |
| 4 | **PredefinedType** | **FIRSTSHIFT**, **SECONDSHIFT** or **THIRDSHIFT** |

![Screenshot cs-43 · The calendar's working time](images/cs-43-work-calendar-times.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Cancel (X) | Closes the times |
| 2 | **Add Work Time** | Adds a working time, such as weekdays |
| 3 | **Add Exception Time** | Adds a non-working time, such as a holiday or a site shutdown |
| 4 | Time | Each time, by name, with its start and finish dates if it has them. A work time and an exception time have different icons |
| 5 | **Enable Editing Work Time** (pencil) | Edits it: its name, dates and when it repeats. A recurrence pattern, **Daily**, **Weekly**, **Monthly on Specified Date**, **Monthly on Specified Weekday**, **Yearly on Specified Date** or **Yearly on Specified Weekday**, shows the boxes it needs: days, weekdays, months, a position (such as the first), an interval and a number of occurrences. Time periods set the working hours, if not 09:00 to 17:00 |
| 6 | **Remove Work Time** (X) | Removes it |

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-work-calendars"

### Animation Color Scheme

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-animation-color-scheme-about"

The colours a 4D animation or snapshot uses, by the kind of task. Starts closed.

![Screenshot cs-44 · The default colours](images/cs-44-animation-color-scheme.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Load default** | Fills both lists with the default colours: green for building and installing, blue for operation and maintenance, yellow and orange for moving things, red for taking them away, grey for anything else |
| 2 | **Save Scheme** | Saves the colours under a name, in the IFC file, so others get the same animation. Once a scheme is saved, **Load Scheme** appears beside it, and the scheme can be picked in *Animation Tools* |
| 3 | *INPUT COLORS* | Colours for a task's inputs: |
| 4 | Input list | each task type (the task's **PredefinedType**) with its colour. Here `DEMOLITION`, `DISMANTLE` and so on. Click a colour to change it |
| 5 | *OUTPUT COLORS* | Colours for a task's outputs: |
| 6 | Output list | the same, for the elements a task builds. Here `CONSTRUCTION`, `INSTALLATION` and so on |

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-animation-color-scheme"

### 4D Tools

--8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-4d-tools-about"

Which tasks the selected element belongs to. Starts closed.

![Screenshot cs-45 · A ground-floor wall, built by A20](images/cs-45-4d-tools.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Load Tasks** | Lists the tasks the active element is an input or output of |
| 2 | **Filter by Active Schedule** | Only the tasks in the schedule open in **Work Schedules** |
| 3 | *Product Input Tasks* | Tasks the element is an input of. None for the wall |
| 4 | Input tasks | Each such task |
| 5 | *Product Output Tasks* | Tasks the element is an output of: |
| 6 | **Highlight Task** (pen) | here *Ground floor walls and frame*. The pen highlights it in **Work Schedules**, if its schedule is the one open there |

??? info "Buttons and settings"

    --8<-- "reference/costing-and-scheduling.md:costing-and-scheduling-construction-scheduling-4d-tools"


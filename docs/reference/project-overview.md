---
shots:
- id: po-16b
  file: images/po-16b-bsdd-loaded.png
  kind: ui
  status: manual
- id: po-01
  file: images/po-01-project-overview-tab.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_info', 'BIM_PT_tab_spatial', 'BIM_PT_tab_grouping_and_filtering', 'BIM_PT_tab_project_setup', 'BIM_PT_tab_geometry', 'BIM_PT_tab_stakeholders'], ['BIM_PT_tab_geometry', 'BIM_PT_tab_grouping_and_filtering', 'BIM_PT_tab_project_info', 'BIM_PT_tab_project_setup', 'BIM_PT_tab_spatial', 'BIM_PT_tab_stakeholders'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.pscroll(-3000)
- id: po-02
  file: images/po-02-current-project.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_info'], ['BIM_PT_project', 'BIM_PT_tab_project_info'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_project'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 137
      r: 20
    - badge: '2'
      at:
      - 1200
      - 137
      r: 20
    - badge: '3'
      at:
      - 20
      - 208
      r: 20
    - badge: '4'
      at:
      - 20
      - 280
      r: 20
    - badge: '5'
      at:
      - 20
      - 352
      r: 20
    - badge: '6'
      at:
      - 20
      - 424
      r: 20
    - badge: '7'
      at:
      - 20
      - 496
      r: 20
    - badge: '8'
      at:
      - 1200
      - 496
      r: 20
- id: po-03
  file: images/po-03-current-project-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_info'], ['BIM_PT_project', 'BIM_PT_tab_project_info'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_editing_header")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_project'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_header")
  annotate:
    items:
    - badge: '1'
      at:
      - 1083
      - 93
      r: 20
    - badge: '2'
      at:
      - 1200
      - 137
      r: 20
    - badge: '3'
      at:
      - 20
      - 280
      r: 20
    - badge: '4'
      at:
      - 20
      - 388
      r: 20
    - badge: '5'
      at:
      - 20
      - 532
      r: 20
    - badge: '6'
      at:
      - 20
      - 640
      r: 20
- id: po-04
  file: images/po-04-git.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_info'], ['BIM_PT_tab_project_info', 'IFCGIT_PT_panel', 'IFCGIT_PT_revision_inspector'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['IFCGIT_PT_panel'])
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
      - 20
      - 352
      r: 20
    - badge: '5'
      at:
      - 610
      - 308
      r: 20
    - badge: '6'
      at:
      - 20
      - 555
      r: 20
    - badge: '7'
      at:
      - 210
      - 739
      r: 20
    - badge: '8'
      at:
      - 465
      - 739
      r: 20
    - badge: '9'
      at:
      - 757
      - 739
      r: 20
    - badge: '10'
      at:
      - 1035
      - 739
      r: 20
    - badge: '11'
      at:
      - 20
      - 874
      r: 20
- id: po-05
  file: images/po-05-advanced-loading.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_info'], ['BIM_PT_project', 'BIM_PT_tab_project_info'], [])
    o = C.obj("IfcWall"); C.select(o)
    tool.Project.get_project_props().is_loading = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_project'])
    C.pscroll(-3000)
  teardown: |
    tool.Project.get_project_props().is_loading = False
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
      - 20
      - 279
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
      - 20
      - 495
      r: 20
    - badge: '7'
      at:
      - 20
      - 567
      r: 20
    - badge: '8'
      at:
      - 20
      - 639
      r: 20
    - badge: '9'
      at:
      - 20
      - 856
      r: 20
    - badge: '10'
      at:
      - 20
      - 1000
      r: 20
    - badge: '11'
      at:
      - 20
      - 1072
      r: 20
    - badge: '12'
      at:
      - 20
      - 1144
      r: 20
- id: po-06
  file: images/po-06-spatial-decomposition.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_spatial'], ['BIM_PT_spatial_decomposition', 'BIM_PT_tab_spatial'], [])
    o = C.obj("IfcWall"); C.select(o)
    sp = tool.Spatial.get_spatial_props()
    sp.active_container_index = next(i for i, c in enumerate(sp.containers) if c.name == 'Ground Floor')
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_spatial_decomposition'])
    C.pscroll(-3000)
  teardown: |
    tool.Spatial.get_spatial_props().active_container_index = 0
  annotate:
    items:
    - badge: '1'
      at:
      - 1094
      - 72
      r: 20
    - badge: '2'
      at:
      - 1153
      - 72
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
      - 279
      r: 20
    - badge: '6'
      at:
      - 1200
      - 279
      r: 20
    - badge: '7'
      at:
      - 20
      - 352
      r: 20
    - badge: '8'
      at:
      - 1077
      - 308
      r: 20
    - badge: '9'
      at:
      - 1200
      - 352
      r: 20
    - badge: '10'
      at:
      - 20
      - 600
      r: 20
    - badge: '11'
      at:
      - 20
      - 1140
      r: 20
    - badge: '12'
      at:
      - 789
      - 1169
      r: 20
    - badge: '13'
      at:
      - 906
      - 1169
      r: 20
    - badge: '14'
      at:
      - 962
      - 1169
      r: 20
    - badge: '15'
      at:
      - 1021
      - 1169
      r: 20
    - badge: '16'
      at:
      - 1077
      - 1169
      r: 20
    - badge: '17'
      at:
      - 1137
      - 1169
      r: 20
    - badge: '18'
      at:
      - 20
      - 1282
      r: 20
    - badge: '19'
      at:
      - 1200
      - 1282
      r: 20
    - badge: '20'
      at:
      - 20
      - 1450
      r: 20
- id: po-07
  file: images/po-07-grids.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_spatial'], ['BIM_PT_grids', 'BIM_PT_tab_spatial'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_grids'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 1100
      - 72
      r: 20
    - badge: '2'
      at:
      - 1158
      - 72
      r: 20
    - badge: '3'
      at:
      - 20
      - 208
      r: 20
- id: po-08
  file: images/po-08-search.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_grouping_and_filtering'], ['BIM_PT_search', 'BIM_PT_tab_grouping_and_filtering'], [])
    o = C.obj("IfcWall"); C.select(o)
    if not tool.Search.get_search_props().filter_groups:
        C.op("add_filter_group", module="search")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_search'])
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
    - badge: '4'
      at:
      - 20
      - 279
      r: 20
    - badge: '5'
      at:
      - 1200
      - 279
      r: 20
    - badge: '6'
      at:
      - 20
      - 366
      r: 20
    - badge: '7'
      at:
      - 861
      - 322
      r: 20
    - badge: '8'
      at:
      - 1200
      - 366
      r: 20
    - badge: '9'
      at:
      - 20
      - 451
      r: 20
- id: po-09
  file: images/po-09-filter-selection.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_grouping_and_filtering'], ['BIM_PT_filter', 'BIM_PT_tab_grouping_and_filtering'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_filter'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 347
      - 164
      r: 20
    - badge: '2'
      at:
      - 909
      - 164
      r: 20
- id: po-10
  file: images/po-10-colour-by-property.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_grouping_and_filtering'], ['BIM_PT_colour_by_property', 'BIM_PT_tab_grouping_and_filtering'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("colour_by_property")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_colour_by_property'])
    C.pscroll(-3000)
  teardown: |
    C.op("reset_object_colours")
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
    - badge: '4'
      at:
      - 20
      - 366
      r: 20
    - badge: '5'
      at:
      - 20
      - 438
      r: 20
    - badge: '6'
      at:
      - 324
      - 466
      r: 20
    - badge: '7'
      at:
      - 801
      - 466
      r: 20
    - badge: '8'
      at:
      - 1083
      - 466
      r: 20
    - badge: '9'
      at:
      - 1200
      - 510
      r: 20
    - badge: '10'
      at:
      - 20
      - 700
      r: 20
- id: po-11
  file: images/po-11-select-similar.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_grouping_and_filtering'], ['BIM_PT_select_similar', 'BIM_PT_tab_grouping_and_filtering'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_select_similar'])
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
- id: po-12
  file: images/po-12-groups.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_grouping_and_filtering'], ['BIM_PT_group_psets', 'BIM_PT_group_qtos', 'BIM_PT_groups', 'BIM_PT_tab_grouping_and_filtering'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_groups")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_groups'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_group_editing_ui")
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
    - badge: '4'
      at:
      - 729
      - 320
      r: 20
    - badge: '5'
      at:
      - 846
      - 320
      r: 20
    - badge: '6'
      at:
      - 962
      - 320
      r: 20
    - badge: '7'
      at:
      - 1021
      - 320
      r: 20
    - badge: '8'
      at:
      - 1078
      - 320
      r: 20
    - badge: '9'
      at:
      - 1137
      - 320
      r: 20
    - badge: '10'
      at:
      - 20
      - 366
      r: 20
    - badge: '11'
      at:
      - 20
      - 732
      r: 20
    - badge: '12'
      at:
      - 20
      - 910
      r: 20
- id: po-13
  file: images/po-13-groups-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_grouping_and_filtering'], ['BIM_PT_groups', 'BIM_PT_tab_grouping_and_filtering'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_groups")
    C.op("enable_editing_group", group=tool.Ifc.get().by_type("IfcGroup")[1].id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_groups'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_group")
    C.op("disable_group_editing_ui")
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
      - 640
      r: 20
    - badge: '3'
      at:
      - 1200
      - 640
      r: 20
- id: po-14
  file: images/po-14-project-library.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_project_library', 'BIM_PT_tab_project_setup'], [])
    o = C.obj("IfcWall"); C.select(o)
    tool.Project.get_project_props().library_file = "IFC4 Demo Library.ifc"
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_project_library'])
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
      - 1077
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
      - 352
      r: 20
    - badge: '6'
      at:
      - 1020
      - 308
      r: 20
    - badge: '7'
      at:
      - 1200
      - 352
      r: 20
    - badge: '8'
      at:
      - 20
      - 423
      r: 20
    - badge: '9'
      at:
      - 1200
      - 423
      r: 20
    - badge: '10'
      at:
      - 20
      - 540
      r: 20
- id: po-15
  file: images/po-15-links.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_links', 'BIM_PT_tab_project_setup'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.link("disciplines/kmu-mep.ifc")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_links'])
    C.pscroll(-3000)
  teardown: |
    bpy.ops.bim.unlink_ifc(link_index=0)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 846
      - 323
      r: 20
    - badge: '3'
      at:
      - 903
      - 323
      r: 20
    - badge: '4'
      at:
      - 962
      - 323
      r: 20
    - badge: '5'
      at:
      - 1021
      - 323
      r: 20
    - badge: '6'
      at:
      - 1078
      - 323
      r: 20
    - badge: '7'
      at:
      - 1137
      - 323
      r: 20
    - badge: '8'
      at:
      - 20
      - 366
      r: 20
    - badge: '9'
      at:
      - 1051
      - 410
      r: 20
    - badge: '10'
      at:
      - 20
      - 712
      r: 20
- id: po-16
  file: images/po-16-bsdd.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_bsdd', 'BIM_PT_tab_project_setup'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_bsdd'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
- id: po-17
  file: images/po-17-explorer.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_explorer', 'BIM_PT_tab_project_setup'], [])
    o = C.obj("IfcWall"); C.select(o)
    tool.Attribute.get_explorer_props().is_loaded = True
    tool.Attribute.get_explorer_props().ifc_class = "IfcTelecomAddress"
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_explorer'])
    C.pscroll(-3000)
  teardown: |
    tool.Attribute.get_explorer_props().is_loaded = False
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 210
      r: 20
    - badge: '2'
      at:
      - 1200
      - 210
      r: 20
    - badge: '3'
      at:
      - 20
      - 282
      r: 20
    - badge: '4'
      at:
      - 1084
      - 238
      r: 20
    - badge: '5'
      at:
      - 1200
      - 282
      r: 20
    - badge: '6'
      at:
      - 20
      - 367
      r: 20
- id: po-18
  file: images/po-18-classifications.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_classifications', 'BIM_PT_tab_project_setup'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_classifications'])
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
      - 1200
      - 279
      r: 20
    - badge: '4'
      at:
      - 20
      - 352
      r: 20
    - badge: '5'
      at:
      - 1078
      - 308
      r: 20
    - badge: '6'
      at:
      - 1200
      - 352
      r: 20
- id: po-19
  file: images/po-19-classifications-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_classifications', 'BIM_PT_tab_project_setup'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_editing_classification", classification=tool.Ifc.get().by_type("IfcClassification")[0].id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_classifications'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_classification")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 352
      r: 20
    - badge: '2'
      at:
      - 1200
      - 352
      r: 20
    - badge: '3'
      at:
      - 20
      - 567
      r: 20
- id: po-20
  file: images/po-20-libraries.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_libraries', 'BIM_PT_tab_project_setup'], [])
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcLibraryInformation"):
        lib = ifcopenshell.api.run("library.add_library", f, name="KMU product library")
        ref = ifcopenshell.api.run("library.add_reference", f, library=lib)
        ref.Identification = "D01-DS"; ref.Name = "Door D01 data sheet"
    library = f.by_type("IfcLibraryInformation")[0]
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_libraries'])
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
      - 1083
      - 235
      r: 20
    - badge: '4'
      at:
      - 1200
      - 279
      r: 20
- id: po-21
  file: images/po-21-libraries-references.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_libraries', 'BIM_PT_tab_project_setup'], [])
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcLibraryInformation"):
        lib = ifcopenshell.api.run("library.add_library", f, name="KMU product library")
        ref = ifcopenshell.api.run("library.add_reference", f, library=lib)
        ref.Identification = "D01-DS"; ref.Name = "Door D01 data sheet"
    library = f.by_type("IfcLibraryInformation")[0]
    C.op("enable_editing_library_references", library=library.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_libraries'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_library_references")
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
      - 20
      - 352
      r: 20
    - badge: '5'
      at:
      - 20
      - 438
      r: 20
- id: po-22
  file: images/po-22-constraints.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_constraints', 'BIM_PT_tab_project_setup'], [])
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcObjective"):
        o = ifcopenshell.api.run("constraint.add_objective", f)
        o.Name = "Fire rating REI 90"; o.ObjectiveQualifier = "REQUIREMENT"
    objective = f.by_type("IfcObjective")[0]
    C.op("load_objectives")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_constraints'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_constraint_editing_ui")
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
    - badge: '4'
      at:
      - 20
      - 294
      r: 20
- id: po-23
  file: images/po-23-constraints-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_constraints', 'BIM_PT_tab_project_setup'], [])
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcObjective"):
        o = ifcopenshell.api.run("constraint.add_objective", f)
        o.Name = "Fire rating REI 90"; o.ObjectiveQualifier = "REQUIREMENT"
    objective = f.by_type("IfcObjective")[0]
    C.op("load_objectives")
    C.op("enable_editing_constraint", constraint=objective.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_constraints'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_constraint")
    C.op("disable_constraint_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 1056
      - 250
      r: 20
    - badge: '2'
      at:
      - 1200
      - 294
      r: 20
    - badge: '3'
      at:
      - 20
      - 640
      r: 20
- id: po-24
  file: images/po-24-documents.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_documents', 'BIM_PT_tab_project_setup'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_project_documents")
    d = tool.Document.get_document_props()
    d.active_document_index = next(i for i, x in enumerate(d.documents) if x.name == "GROUND FLOOR PLAN")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_documents'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_document_editing_ui")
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
      - 846
      - 323
      r: 20
    - badge: '4'
      at:
      - 906
      - 323
      r: 20
    - badge: '5'
      at:
      - 963
      - 323
      r: 20
    - badge: '6'
      at:
      - 1020
      - 323
      r: 20
    - badge: '7'
      at:
      - 1078
      - 323
      r: 20
    - badge: '8'
      at:
      - 1137
      - 323
      r: 20
    - badge: '9'
      at:
      - 20
      - 437
      r: 20
    - badge: '10'
      at:
      - 20
      - 726
      r: 20
- id: po-25
  file: images/po-25-property-set-templates.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_pset_template', 'BIM_PT_tab_project_setup'], [])
    from bonsai.bim.module.pset_template.prop import getPsetTemplateFiles
    pt = bpy.context.scene.BIMPsetTemplateProperties
    pt.pset_template_files = next(i[0] for i in getPsetTemplateFiles(pt, bpy.context) if "EPset_Status" in i[0] + i[1])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_pset_template'])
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
      - 1021
      - 164
      r: 20
    - badge: '3'
      at:
      - 1078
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
      - 279
      r: 20
    - badge: '6'
      at:
      - 1021
      - 235
      r: 20
    - badge: '7'
      at:
      - 1078
      - 235
      r: 20
    - badge: '8'
      at:
      - 1200
      - 279
      r: 20
    - badge: '9'
      at:
      - 20
      - 424
      r: 20
    - badge: '10'
      at:
      - 1200
      - 712
      r: 20
    - badge: '11'
      at:
      - 20
      - 783
      r: 20
- id: po-26
  file: images/po-26-property-set-templates-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_project_setup'], ['BIM_PT_pset_template', 'BIM_PT_tab_project_setup'], [])
    from bonsai.bim.module.pset_template.prop import getPsetTemplateFiles
    pt = bpy.context.scene.BIMPsetTemplateProperties
    pt.pset_template_files = next(i[0] for i in getPsetTemplateFiles(pt, bpy.context) if "EPset_Status" in i[0] + i[1])
    C.op("enable_editing_pset_template")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_pset_template'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_pset_template")
  annotate:
    items:
    - badge: '1'
      at:
      - 1083
      - 235
      r: 20
    - badge: '2'
      at:
      - 1200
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
      - 495
      r: 20
    - badge: '5'
      at:
      - 20
      - 567
      r: 20
- id: po-27
  file: images/po-27-units.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometry'], ['BIM_PT_tab_geometry', 'BIM_PT_units'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_units'])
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
      - 352
      r: 20
- id: po-28
  file: images/po-28-units-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometry'], ['BIM_PT_tab_geometry', 'BIM_PT_units'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_units")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_units'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_unit_editing_ui")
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
      - 279
      r: 20
    - badge: '4'
      at:
      - 796
      - 235
      r: 20
    - badge: '5'
      at:
      - 1200
      - 279
      r: 20
    - badge: '6'
      at:
      - 20
      - 437
      r: 20
- id: po-29
  file: images/po-29-units-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometry'], ['BIM_PT_tab_geometry', 'BIM_PT_units'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_units")
    C.op("enable_editing_unit", unit=next(u for u in tool.Ifc.get().by_type("IfcSIUnit") if u.UnitType == "LENGTHUNIT").id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_units'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_unit")
    C.op("disable_unit_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 1000
      - 641
      r: 20
    - badge: '2'
      at:
      - 1059
      - 641
      r: 20
    - badge: '3'
      at:
      - 20
      - 712
      r: 20
- id: po-30
  file: images/po-30-georeferencing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometry'], ['BIM_PT_gis', 'BIM_PT_gis_blender', 'BIM_PT_gis_calculator', 'BIM_PT_gis_true_north', 'BIM_PT_gis_wcs', 'BIM_PT_tab_geometry'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_gis'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 1153
      - 77
      r: 20
    - badge: '2'
      at:
      - 20
      - 208
      r: 20
    - badge: '3'
      at:
      - 1078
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
      - 712
      r: 20
    - badge: '6'
      at:
      - 20
      - 1164
      r: 20
    - badge: '7'
      at:
      - 20
      - 1557
      r: 20
    - badge: '8'
      at:
      - 20
      - 1735
      r: 20
    - badge: '9'
      at:
      - 20
      - 1912
      r: 20
- id: po-31
  file: images/po-31-true-north-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 780
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometry'], ['BIM_PT_gis', 'BIM_PT_gis_true_north', 'BIM_PT_tab_geometry'], ['BIM_PT_gis_blender', 'BIM_PT_gis_calculator', 'BIM_PT_gis_wcs'])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_editing_true_north")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_gis'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_true_north")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 132
      r: 20
    - badge: '2'
      at:
      - 20
      - 204
      r: 20
    - badge: '3'
      at:
      - 20
      - 349
      r: 20
    - badge: '4'
      at:
      - 1200
      - 349
      r: 20
- id: po-32
  file: images/po-32-wcs-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 744
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometry'], ['BIM_PT_gis', 'BIM_PT_gis_wcs', 'BIM_PT_tab_geometry'], ['BIM_PT_gis_blender', 'BIM_PT_gis_calculator', 'BIM_PT_gis_true_north'])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_editing_wcs")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_gis'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_wcs")
  annotate:
    items:
    - badge: '1'
      at:
      - 1078
      - 89
      r: 20
    - badge: '2'
      at:
      - 1200
      - 133
      r: 20
    - badge: '3'
      at:
      - 20
      - 204
      r: 20
- id: po-33
  file: images/po-33-georeferencing-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometry'], ['BIM_PT_gis', 'BIM_PT_tab_geometry'], ['BIM_PT_gis_blender', 'BIM_PT_gis_calculator', 'BIM_PT_gis_true_north', 'BIM_PT_gis_wcs'])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_editing_georeferencing")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_gis'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_georeferencing")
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
      - 279
      r: 20
    - badge: '4'
      at:
      - 20
      - 784
      r: 20
- id: po-34
  file: images/po-34-representation-contexts.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometry'], ['BIM_PT_context', 'BIM_PT_tab_geometry'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_context'])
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
      - 294
      r: 20
    - badge: '4'
      at:
      - 20
      - 375
      r: 20
    - badge: '5'
      at:
      - 1200
      - 375
      r: 20
    - badge: '6'
      at:
      - 20
      - 457
      r: 20
- id: po-35
  file: images/po-35-representation-contexts-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_geometry'], ['BIM_PT_context', 'BIM_PT_tab_geometry'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_editing_context", context=next(c for c in tool.Ifc.get().by_type("IfcGeometricRepresentationSubContext") if c.ContextIdentifier == "Body").id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_context'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_context")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 457
      r: 20
    - badge: '2'
      at:
      - 1200
      - 457
      r: 20
    - badge: '3'
      at:
      - 20
      - 567
      r: 20
- id: po-36
  file: images/po-36-people.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_stakeholders'], ['BIM_PT_people', 'BIM_PT_tab_stakeholders'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_people'])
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
      - 1200
      - 279
      r: 20
- id: po-37
  file: images/po-37-people-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_stakeholders'], ['BIM_PT_people', 'BIM_PT_tab_stakeholders'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_editing_person", person=tool.Ifc.get().by_type("IfcPerson")[0].id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_people'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_person")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 294
      r: 20
    - badge: '2'
      at:
      - 1200
      - 294
      r: 20
    - badge: '3'
      at:
      - 20
      - 457
      r: 20
    - badge: '4'
      at:
      - 20
      - 621
      r: 20
    - badge: '5'
      at:
      - 20
      - 1113
      r: 20
    - badge: '6'
      at:
      - 20
      - 1194
      r: 20
- id: po-38
  file: images/po-38-organisations.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_stakeholders'], ['BIM_PT_organisations', 'BIM_PT_tab_stakeholders'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_organisations'])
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
      - 1200
      - 279
      r: 20
    - badge: '4'
      at:
      - 1200
      - 351
      r: 20
- id: po-39
  file: images/po-39-organisations-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_stakeholders'], ['BIM_PT_organisations', 'BIM_PT_tab_stakeholders'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_editing_organisation", organisation=tool.Ifc.get().by_type("IfcOrganization")[0].id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_organisations'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_organisation")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 294
      r: 20
    - badge: '2'
      at:
      - 1200
      - 294
      r: 20
    - badge: '3'
      at:
      - 20
      - 457
      r: 20
    - badge: '4'
      at:
      - 20
      - 662
      r: 20
- id: po-40
  file: images/po-40-owner-history.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_stakeholders'], ['BIM_PT_owner', 'BIM_PT_tab_stakeholders'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_owner'])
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
    - badge: '4'
      at:
      - 20
      - 423
      r: 20
    - badge: '5'
      at:
      - 1083
      - 379
      r: 20
    - badge: '6'
      at:
      - 1200
      - 423
      r: 20
- id: po-41
  file: images/po-41-actors.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_stakeholders'], ['BIM_PT_actor', 'BIM_PT_tab_stakeholders'], [])
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcActor"):
        actor = ifcopenshell.api.run("owner.add_actor", f, actor=f.by_type("IfcPersonAndOrganization")[0])
        actor.Name = "Facilities manager"
    actor = f.by_type("IfcActor")[0]
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_actor'])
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
      - 681
      - 164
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
      - 351
      r: 20
    - badge: '6'
      at:
      - 1078
      - 307
      r: 20
    - badge: '7'
      at:
      - 1200
      - 351
      r: 20
- id: po-42
  file: images/po-42-actors-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_stakeholders'], ['BIM_PT_actor', 'BIM_PT_tab_stakeholders'], [])
    f = tool.Ifc.get()
    import ifcopenshell.api
    if not f.by_type("IfcActor"):
        actor = ifcopenshell.api.run("owner.add_actor", f, actor=f.by_type("IfcPersonAndOrganization")[0])
        actor.Name = "Facilities manager"
    actor = f.by_type("IfcActor")[0]
    C.op("enable_editing_actor", actor=actor.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_actor'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_actor")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 366
      r: 20
    - badge: '2'
      at:
      - 1200
      - 366
      r: 20
    - badge: '3'
      at:
      - 20
      - 520
      r: 20
- id: po-43
  file: images/po-43-applications.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_stakeholders'], ['BIM_PT_applications', 'BIM_PT_tab_stakeholders'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_applications'])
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
      - 1083
      - 235
      r: 20
    - badge: '4'
      at:
      - 1200
      - 279
      r: 20
- id: po-44
  file: images/po-44-applications-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_stakeholders'], ['BIM_PT_applications', 'BIM_PT_tab_stakeholders'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("enable_editing_application", application_id=tool.Ifc.get().by_type("IfcApplication")[0].id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_applications'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_application")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 293
      r: 20
    - badge: '2'
      at:
      - 1200
      - 293
      r: 20
    - badge: '3'
      at:
      - 20
      - 375
      r: 20
    - badge: '4'
      at:
      - 20
      - 520
      r: 20
- id: po-45
  file: images/po-45-new-project-wizard.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  wait: 4
  setup: |
    bpy.ops.bim.new_project(preset="wizard")


    def after():
        C.restore_panels()
        C.tab("PROJECT")
        C.properties_width(610)
        C.solo(["BIM_PT_new_project_wizard"])
        C.pscroll(-3000)


    bpy.app.timers.register(after, first_interval=1.0)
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
      - 244
      r: 20
    - badge: '3'
      at:
      - 20
      - 460
      r: 20
    - badge: '4'
      at:
      - 20
      - 640
      r: 20
    - badge: '5'
      at:
      - 20
      - 713
      r: 20
    - badge: '6'
      at:
      - 20
      - 798
      r: 20
- id: po-46
  file: images/po-46-unsaved-project.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  wait: 4
  setup: |
    bpy.ops.bim.new_project(preset="metric_m")


    def after():
        C.restore_panels()
        C.tab("PROJECT")
        C.properties_width(610)
        C.solo(["BIM_PT_project"])
        C.pscroll(-3000)


    bpy.app.timers.register(after, first_interval=1.0)
---

<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-09.
Using a newer release? Panels move between versions; see [This edition](../about/edition.md).
</div>

# Project Overview

The **Project Overview** tab holds everything that belongs to the project as a whole rather than to one element: the file itself, the spatial structure, searching and grouping, the libraries and reference data the project uses, units and georeferencing, and the people and organisations involved. This page covers every panel on the tab, in every state each panel can be in, with every button, field and list.

To open the tab, click its icon (the Bonsai logo, first in the row of tab icons) at the top of the Properties editor, or pick **Project Overview** from the drop-down under the icons.

![Screenshot po-01 · The Project Overview tab with a project open](images/po-01-project-overview-tab.png){ width="610" }

The tab has six groups of panels, each with a header you can fold away:

- **Project Info**: the open file, its header, and Git version control.
- **Spatial**: the spatial structure (site, buildings, storeys, spaces) and the grids.
- **Grouping and Filtering**: searching, colouring by property, selecting similar elements, and groups.
- **Project Setup**: libraries of reusable assets, linked models, classification systems, objectives, documents and property set templates. Closed by default.
- **Geometry**: units, georeferencing and representation contexts. Closed by default.
- **Stakeholders**: people, organisations, owner history, actors and applications. Closed by default.

With no project open, the tab shows the **New Project Wizard** instead ([below](#with-no-project-open)).

### New Project Wizard

--8<-- "reference/project-overview.md:project-overview-new-project-wizard-new-project-wizard-about"

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-new-project-wizard-new-project-wizard"

## Project Info

### Current Project

--8<-- "reference/project-overview.md:project-overview-project-info-current-project-about"

The first panel, with no header of its own. It describes the open IFC file.

![Screenshot po-02 · The open project's file details](images/po-02-current-project.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | File name | The IFC file that's open |
| 2 | **Enable Editing Header** (pencil) | Edits the file header (below) |
| 3 | **IFC Schema** | The schema the file is written in: `IFC2X3`, `IFC4` or `IFC4X3_ADD2`. It can't be changed here; see [Chapter 9](../part-2-project-setup/09-schemas-units-templates/index.md) |
| 4 | **MVD** | The model view definition named in the header, such as `DesignTransferView` |
| 5 | Header fields | Author, author email, organisation, organisation email and authoriser, each shown only when it has a value |
| 6 | **Saved** | When the file was last saved. *Saved\** means there are changes since |
| 7 | File path | Where the file is, greyed out because it's for reading only |
| 8 | **Select IFC File** (folder) | Picks another IFC file and opens it in place of this one |

**Editing the header.** Click the pencil and the header fields become editable. These are the `FILE_DESCRIPTION` and `FILE_NAME` lines at the top of the IFC file, which other programs read to see who wrote it and for what:

![Screenshot po-03 · Editing the file header](images/po-03-current-project-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Header** (tick) | Saves the header |
| 2 | Cancel (X) | Discards the changes |
| 3 | **MVD** | The model view definition. Leave it unless the file is for a particular exchange that names one |
| 4 | **Author**, **Author Email** | Who wrote the file |
| 5 | **Organisation**, **Organisation Email** | Who they wrote it for |
| 6 | **Authoriser** | Who approved it. Bonsai writes *Nobody* when it's empty |

When a project is opened in advanced mode (**File > Open IFC Project** with **Advanced Mode** ticked), this panel holds the loading options instead, until you click **Load Project Elements**:

![Screenshot po-05 · The loading options of advanced mode](images/po-05-advanced-loading.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Filter Mode** | Which elements to load: all of them (**None**), or only some, picked by **Decomposition**, **IFC Class** or **IFC Type** from a list, or by a query that includes (**Whitelist**) or excludes (**Blacklist**) them |
| 2 | **CPU Multiprocessing** | Builds the geometry on all processor cores. Faster for large files |
| 3 | **Clean Meshes** | Merges duplicate vertices as meshes are built |
| 4 | **Load Geometry** | Untick to load the elements' data without their shapes |
| 5 | **Merge Materials by Colour** | Makes one Blender material per colour instead of one per IFC style |
| 6 | **Load Indexed Maps** | Loads UV and colour maps stored in the file |
| 7 | **Geometry Library** | The geometry kernel that builds the shapes: **Hybrid CGAL-OCC** (the default: CGAL, falling back to OpenCASCADE where it fails), **OpenCASCADE** (the most stable and accurate), **CGAL** (the fastest) or **CGAL Simple** (CGAL without booleans) |
| 8 | **Deflection Tolerance**, **Angular Tolerance** | How finely curves are cut into flat faces: lower is smoother and slower |
| 9 | **Void Limit**, **Style Limit**, **Distance Limit** | Limits for heavy models: an element with more openings than the void limit is loaded without its openings; past the style limit, styles are merged; and geometry further from the origin than the distance limit counts as having large coordinates |
| 10 | **False Origin Mode** | How a model with large coordinates is moved close to Blender's origin on loading, so its geometry stays accurate. **Automatic** detects it from the geometry; **Manual** lets you give the **False Origin** and **Project North** yourself; **Disabled** shows the model at its own coordinates |
| 11 | **Element limit** | **Load Everything**, or **Load Subset of Elements**: an offset and a count, for loading a huge file in parts |
| 12 | **Load Project Elements** | Loads the model with these settings |

A model with more than 30,000 elements also shows a *Large Model* warning here.

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-info-current-project"

### Git

--8<-- "reference/project-overview.md:project-overview-project-info-git-about"

Version control for the IFC file with Git, inside Bonsai. It needs Git installed on the computer: when it isn't, the panel says *Git is not installed*, and on Windows offers **Install Git**. What the panel shows depends on where the file is:

- **The file isn't saved yet**: *No Git repository found*, and a box to **Clone repository** from a Git URL into a local folder.
- **The folder isn't a repository**: a **Create '…' repository** button, to start one in the file's folder.
- **The folder is a repository but the file isn't in it** (the case below): **Add '…' to repository**.
- **The file is tracked**: the controls below, with the list of commits.

![Screenshot po-04 · The Git panel, with the file in a repository but not yet added](images/po-04-git.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Repository | The repository's working folder |
| 2 | **Add file to repository** | Starts tracking this file. Once it's tracked, its name shows here instead |
| 3 | **Working branch** | The branch you're on, with **Rename Branch** (pencil) |
| 4 | **Browse branch** | Which branch's history the list shows |
| 5 | **Filter revisions** | **All** commits, only **Tagged** ones, or only the **Relevant** ones that change this file |
| 6 | Commit list | The history. Click a commit to work with it below |
| 7 | **Refresh** | Reloads the list |
| 8 | **Colourise Revision** | Colours the model by what changed in the selected commit |
| 9 | **Switch Revision** | Checks out the selected commit and reloads the file at that point in time |
| 10 | **Merge this branch** | Merges the browsed branch into the working branch. ++ctrl++-click previews the merge without doing it |
| 11 | **Git History** | A sub-panel with **Selected Object History** (the commits that changed the selected element) and **Git Diff** (the differences between the file on disk and the last commit). ++alt++-click **Git Diff** to save its output to a file |

When the saved file differs from the last commit, the panel adds a warning, **Show uncommitted changes** (colours the changed elements), **Discard uncommitted changes**, a **Commit message** field, an optional new branch name, and **Commit changes**. The last three buttons in the row are greyed out until everything is committed. If a merge fails, the conflicts are listed with a button to select each conflicting element.

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-info-git"

#### Git History

--8<-- "reference/project-overview.md:project-overview-project-info-git-git-history-about"

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-info-git-git-history"

### With no project open

With no project open, the tab shows only the **New Project Wizard**. It's what **File › New IFC Project › New Project Wizard** opens, and [Chapter 9](../part-2-project-setup/09-schemas-units-templates/index.md) explains when to use it:

![Screenshot po-45 · The New Project Wizard](images/po-45-new-project-wizard.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **IFC Schema** | The schema for the new file |
| 2 | **Unit System**, **Length Unit** | Metric or imperial, and the length unit. These are Blender's scene unit settings, so they change the scene too |
| 3 | **Area Unit**, **Volume Unit**, **Mass Unit**, **Time Unit** | The other units written to the project |
| 4 | **Template** | A blank project, or a template file to start from |
| 5 | **Create Project** | Makes the project |
| 6 | **Clone a remote Git repository** | Instead of a new project, clone one: a **Git URL**, a **Local folder**, and **Clone repository**. Only shown when Git is installed |

A project made with **File › New IFC Project** and not yet saved shows *No File Found* and *File Not Saved* in place of the file name and date, until you save it:

![Screenshot po-46 · A new project, not yet saved](images/po-46-unsaved-project.png){ width="610" }

## Spatial

### Spatial Decomposition

--8<-- "reference/project-overview.md:project-overview-spatial-spatial-decomposition-about"

The project's spatial structure, from the project down through site, building and storeys to spaces, and the elements each level contains. Click a level to work with it.

![Screenshot po-06 · The spatial structure, with the ground floor active](images/po-06-spatial-decomposition.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Is Visible** (eye, in the header) | Shows or hides the spatial elements themselves (sites, buildings, storeys and spaces) in the Viewport |
| 2 | **Is Locked** (padlock, in the header) | Stops spatial elements being edited, deleted or duplicated by accident |
| 3 | *Default* | The default container: where new elements go. *Warning: No Default Container* when there's none |
| 4 | **Load Container Manager** (refresh) | Reloads the list from the IFC file |
| 5 | Class | The class of a new spatial element to add inside the active one, such as `IfcBuildingStorey` inside a building |
| 6 | **Add Part to Object** (+) | Adds it |
| 7 | **Set Default** | Makes the active level the default container |
| 8 | **Select Container** (square) | Selects the active level's own object. ++shift++-click adds it to the selection, ++alt++-click removes it |
| 9 | **Delete Container** (X) | Deletes the active level. Not offered for the project |
| 10 | Spatial tree | Each level with its name, long name and elevation. Double-click any of the three to change it here. The arrows fold levels away; the search field at the bottom filters the list by name |
| 11 | Count | The active level's class and how many elements it contains |
| 12 | Visibility | **Isolate** (shows only these elements), **Show** and **Hide** the active level's elements |
| 13 | **Assign Container** (folder arrow) | Moves the selected elements into the active level. Elements that are parts of an aggregate are skipped: assign the aggregate instead |
| 14 | **Reference from Provided Structure** (chain) | Makes the selected elements referenced by the active level as well, without moving them, such as a stair that serves several storeys. ++alt++-click removes the reference |
| 15 | **Copy to Container** | Copies the selected elements into the active level, keeping their position relative to it: a quick way to repeat a wall on every storey |
| 16 | **Select Decomposed Element** (square) | Selects the element highlighted in the list below |
| 17 | **Select Elements** (arrow) | Selects every element in the list |
| 18 | Grouping | How the list below groups the elements: **Class > Type > Occurrence**, **Element Decomposition** (by aggregate), or **Element Classification** |
| 19 | **Should Include Children** (tree) | Includes elements of the levels inside the active one, so a building lists everything in its storeys |
| 20 | Element list | The elements, grouped, with a count for each group. Unfold a group to see its elements |

A level that contains nothing shows *No Elements* with its own **Assign Container** button, and no list.

If the Bonsai add-on preferences have **Container hide/show/isolate** turned on, the row with **Set Default** also has **Isolate**, **Show** and **Hide** buttons for the active level itself.

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-spatial-spatial-decomposition"

### Grids

--8<-- "reference/project-overview.md:project-overview-spatial-grids-about"

![Screenshot po-07 · The Grids panel](images/po-07-grids.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Is Visible** (eye) | Shows or hides every grid |
| 2 | **Is Locked** (padlock) | Stops grids and grid axes being edited, deleted or duplicated |
| 3 | **Add Grids** | Adds a new grid: three axes each way, 10 m apart. Change the number of axes and their spacing (**Number of U Grids**, **U Spacing** and the same for V) in the **Adjust Last Operation** panel in the corner of the Viewport straight after |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-spatial-grids"

## Grouping and Filtering

The **?** in the group's header opens the IfcOpenShell documentation for the query syntax that searches, saved searches and colour queries use.

### Search

--8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-search-about"

Builds a search from filters and selects what it finds. The same search editor appears wherever Bonsai needs a set of elements, such as the element filters of a drawing.

![Screenshot po-08 · A search group with one filter](images/po-08-search.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Saved Searches* | How many searches are saved in the project |
| 2 | **Select Entity by Guid** | Selects the element whose GlobalId is on the clipboard |
| 3 | **Save Search** | Saves the search to an IFC group: the query goes in the group's description, and the elements found are assigned to it. **Load Search** (import arrow) and **Remove Search** appear once there's a saved search |
| 4 | **Add Search Group** | Adds a group of filters. Elements must pass every filter in a group; a second group adds more elements, so groups combine as *or* |
| 5 | **Edit Filter Query** (funnel) | Shows the whole search as a text query, to read or edit directly |
| 6 | Facet | The kind of filter to add: **Class**, **Attribute**, **Property**, **Material**, **Classification**, **Location**, **Type**, **Group**, **Parent** or **Query** |
| 7 | **Add Filter** | Adds a filter of that kind to the group, with its own fields |
| 8 | Remove (X) | Removes the group |
| 9 | **Search** | Runs the search and adds what it finds to the selection |

If the Bonsai add-on preferences have **NEW Filter mode: Enable chained filters with set operations** turned on, there are no groups: filters are chained one after another, and each can add to, subtract from or filter the result so far.

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-search"

### Filter Selection

--8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-filter-selection-about"

![Screenshot po-09 · Filter Selection](images/po-09-filter-selection.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Filter by Class** | Lists the IFC classes in the current selection, with how many of each. Untick a class to drop its elements from the selection; **Select All** and **Deselect All** tick or untick the lot. Needs something selected |
| 2 | **Filter by Container** | The same, by the container each element is in (usually a storey), with *None* for elements in no container |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-filter-selection"

### Colour By Property

--8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-colour-by-property-about"

Colours the visible elements by the value of an attribute or property, with a legend, so you can see at a glance which walls have which fire rating, or which elements have no value.

![Screenshot po-10 · The model coloured by class](images/po-10-colour-by-property.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Saved Colourschemes* | How many colour schemes are saved in the project |
| 2 | **Save Colourscheme** | Saves the scheme to an IFC group. **Load Colourscheme** appears once one is saved |
| 3 | **Colour By** | What to colour by: the active element's attributes and properties, or **Custom Query** |
| 4 | **Query** | For a custom query, the value to colour by, such as `class` or `Pset_WallCommon.FireRating` |
| 5 | **Palette** | The colours: **Default** and **Paired** for categories, **Rocket**, **Mako** and **Coolwarm** for numbers. With a number palette, **Min Value** and **Max Value** set the ends of the range automatically or by hand |
| 6 | **Colour by Property** | Colours every visible element |
| 7 | **Reset Colours** | Puts the colours back |
| 8 | Flat colours (sphere) | Shows the colours flat, without lighting, which is easier to read |
| 9 | **Select by Property** (arrow) | Selects the elements with the value highlighted in the legend |
| 10 | Legend | Each value with its count and colour. Click a swatch to change the colour |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-colour-by-property"

### Select Similar

--8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-select-similar-about"

![Screenshot po-11 · Select Similar for a wall](images/po-11-select-similar.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Key | An attribute or property of the active element, such as `GlobalId`, `Name` or a property from one of its property sets. *No Active Element* when nothing is selected |
| 2 | **Select Similar** (arrow) | Selects every element with the same value as the active one |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-select-similar"

### Groups

--8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-groups-about"

Groups gather elements for any purpose: a package of work, a set of things to review, or a saved search. Systems, zones and structural load groups are also groups in IFC, but they have panels of their own on other tabs.

![Screenshot po-12 · The project's groups, with one active](images/po-12-groups.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Groups Found* | How many groups the project has. The pencil (**Load Groups**) opens the list |
| 2 | **Add New Group** (+) | Adds a group at the top level |
| 3 | Close (X) | Closes the list |
| 4 | **Select Group elements** (arrow) | Selects the elements in the active group and every group nested in it. ++alt++-click leaves the nested groups out |
| 5 | Visibility | **Isolate**, **Show** and **Hide** the active group's elements |
| 6 | **Assign Group** (folder arrow) | Adds the selected elements to the active group. ++alt++-click takes them out |
| 7 | **Enable Editing Group** (pencil) | Edits the group's attributes (below) |
| 8 | **Add New Group** (+) | Adds a group nested inside the active one |
| 9 | **Remove Group** (X) | Deletes the active group. Its elements stay |
| 10 | Group list | The groups, with nested groups under their parent |
| 11 | **Group Property Sets** | Property sets of the active group, as for an element on the Object Information tab: pick a set (or **Custom Pset**) and click **+** |
| 12 | **Group Quantity Sets** | The same for quantity sets |

**Editing a group:**

![Screenshot po-13 · Editing a group's attributes](images/po-13-groups-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Attributes | **GlobalId**, **Name**, **Description** and **ObjectType**. The buttons beside them work as when [editing an element's attributes](object-information.md#object-attributes): search existing values, regenerate the GlobalId, or set an attribute to null |
| 2 | **Save Group** | Saves the changes |
| 3 | Cancel (X) | Discards them |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-groups"

#### Group Property Sets

--8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-groups-group-property-sets-about"

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-groups-group-property-sets"

#### Group Quantity Sets

--8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-groups-group-quantity-sets-about"

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-grouping-and-filtering-groups-group-quantity-sets"

## Project Setup

### Project Library

--8<-- "reference/project-overview.md:project-overview-project-setup-project-library-about"

A project library is another IFC file of reusable assets (types, materials, profiles, styles) that you append into the project as you need them. Bonsai comes with several, and any IFC file can serve as one.

![Screenshot po-14 · The IFC4 Demo Library loaded](images/po-14-project-library.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Library file | One of the libraries that come with Bonsai (demo, furniture, entourage, landscape, and steel sections for Australia, Europe and the US), or **Custom Library**, with a folder button to pick any IFC file. ++alt++-click the folder to reload the file you have |
| 2 | Loaded library | The file's name and schema. *No Library Loaded* until you pick one |
| 3 | **Append Library Element By Query** | Appends every asset that matches a query in one go |
| 4 | **Save Library File** | Saves changes you've made to the library file, such as declaring assets in it |
| 5 | Project library | The `IfcProjectLibrary` within the file to work with: a library file can hold several, nested |
| 6 | **Add Project Library** (+), edit (pencil), **Remove Project Library** (X) | Adds an `IfcProjectLibrary` inside the selected one, edits the selected one's attributes and parent, or removes it |
| 7 | **Show Library Tree** | Shows the project libraries as a tree, or just the asset classes |
| 8 | Where you are | *Top Level Assets*, or the folder you've opened, with **Rewind Library** to go back up |
| 9 | **Refresh Library** | Reloads the list |
| 10 | Asset list | Folders with how many assets each holds; click one to open it. Inside, each asset has **Append Library Element** to copy it into the project (a tick once it's there), and a diamond that declares it as part of the selected project library. ++alt++-click append to skip reusing materials, profiles and styles of the same name |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-setup-project-library"

### Links

--8<-- "reference/project-overview.md:project-overview-project-setup-links-about"

Linked IFC files: other models shown with this one, read-only, such as the services or structural model of the same building. [Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md) uses them.

![Screenshot po-15 · A linked services model](images/po-15-links.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Link IFC** | Picks an IFC file to link |
| 2 | **Enable Editing Link** (pencil) | Unlocks the link's handle so you can move the linked model. A tick then saves the new position, and X puts it back |
| 3 | **Select Linked Model Element** (magnifying glass) | Selects an element of the linked model by its GlobalId |
| 4 | **Select Link Handle** | Selects the empty that positions the linked model |
| 5 | **Unload Link** | Unloads the model but keeps the link. An unloaded link has **Load Link** instead of these buttons |
| 6 | **Reload Link** | Reads the file again, after someone has changed it |
| 7 | **Unlink IFC** (X) | Removes the link |
| 8 | Link list | Each linked file. The icon before the path says whether its georeferencing matches this project's (*No Georef*, *Not Compatible* or *Full Compatible*: hover over it for details); a second icon appears when the link has a transformation of its own |
| 9 | Toggles | For each link: whether its elements can be selected, whether it's drawn as wireframe or solid, and whether it's shown at all |
| 10 | Inspected element | Click an element of a linked model with the **Explore** tool and its attributes, property sets and type properties show here, with **Append Inspected Linked Element** to copy it into this project. Until then: *No Object Queried with Explore Tool* |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-setup-links"

### buildingSMART Data Dictionary

--8<-- "reference/project-overview.md:project-overview-project-setup-buildingsmart-data-dictionary-about"

The bSDD is buildingSMART's online library of classification systems and their properties. Loading its list of dictionaries needs an internet connection.

![Screenshot po-16 · The bSDD panel before loading](images/po-16-bsdd.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Load bSDD Dictionaries** | Downloads the list of dictionaries |

Once loaded, the panel lists the dictionaries with their organisation and status; you tick the ones to use. The selected one shows its language and version, with **Open bSDD In Browser**. The ticked dictionaries are what **All Active bSDDs** searches on the Object Information tab, when [classifying an element](object-information.md#classification-references) or adding properties.

![Screenshot po-16b · Loaded: Raumnutzungsarten nach DIN 277-2 2024.0.1 ticked and selected](images/po-16b-bsdd-loaded.png){ width="600" }

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-setup-buildingsmart-data-dictionary"

### Explorer

--8<-- "reference/project-overview.md:project-overview-project-setup-explorer-about"

Lists every entity of one IFC class in the file, with its attributes, so you can see and edit the data that has no panel of its own.

![Screenshot po-17 · The Explorer listing organisations](images/po-17-explorer.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Class | The IFC class to list. Shown as *Explorer UI is not Loaded* with a load button until you open it |
| 2 | Close (X) | Unloads the Explorer |
| 3 | *Entities found* | How many entities of the class there are |
| 4 | **Add Entity** (+) | Adds a new entity of the class |
| 5 | Edit (pencil) | Edits the highlighted entity's attributes, with **Edit Entity** (tick) to save |
| 6 | Entity list | The entities. Click one to see its attributes below |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-setup-explorer"

### Classifications

--8<-- "reference/project-overview.md:project-overview-project-setup-classifications-about"

The classification systems the project uses, such as Uniclass or OmniClass. Elements are classified against them on the Object Information tab.

![Screenshot po-18 · The project's classification systems](images/po-18-classifications.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Source** | Where to add a system from: **IFC File** (a classification library file), **Manual Entry**, or **All Active bSDDs** |
| 2 | Library | For **IFC File**: the systems in the loaded library file, with **Add Classification** (+). *No Active Classification Library* until you load one |
| 3 | **Load Classification Library** | Picks a classification library file. Bonsai comes with several |
| 4 | System | Each system in the project |
| 5 | **Enable Editing Classification** (pencil) | Edits the system's attributes (below) |
| 6 | **Remove Classification** (X) | Removes the system from the project, with all its references and every element's classification in it |

With **Manual Entry**, **Add Classification** opens fields for a system's attributes, saved with **Save**. With **All Active bSDDs**, **Add Classification From bSDD** adds the dictionary selected in the bSDD panel.

![Screenshot po-19 · Editing a classification system](images/po-19-classifications-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Save changes** (tick) | Saves the attributes |
| 2 | Cancel (X) | Discards the changes |
| 3 | Attributes | **Source** (the publisher), **Edition**, **EditionDate** (with a date picker), **Name**, **Description**, **Location** (a web address or file), and **ReferenceTokens**: the characters that separate the parts of a code, such as `_` in `Pr_20_93`. Use **+** to add a token |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-setup-classifications"

### Libraries

--8<-- "reference/project-overview.md:project-overview-project-setup-libraries-about"

Library information: external catalogues the project refers to, such as a manufacturer's product data. Elements refer to them on the Object Information tab, under **Library References**.

![Screenshot po-20 · A library in the project](images/po-20-libraries.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Library** | Adds a library |
| 2 | Library | Each library, by name |
| 3 | **Enable Editing Library References** (list) | Opens the library and its references (below) |
| 4 | **Remove Library** (X) | Removes the library |

![Screenshot po-21 · A library's references](images/po-21-libraries-references.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Enable Editing Library** (pencil) | Edits the library's attributes: name, version, publisher, date and location |
| 2 | Close (X) | Goes back to the list of libraries |
| 3 | Library attributes | The library's attributes |
| 4 | **Add Library Reference** | Adds a reference: one item in the library, such as a product data sheet |
| 5 | Reference list | The library's references. Each can be edited (pencil) or removed (X); the highlighted one's attributes show below |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-setup-libraries"

### Constraints

--8<-- "reference/project-overview.md:project-overview-project-setup-constraints-about"

Objectives: requirements that elements must meet, such as a fire rating or an acoustic performance. They're assigned to elements on the Object Information tab.

![Screenshot po-22 · The project's objectives](images/po-22-constraints.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Objectives Found* | How many objectives the project has. The pencil (**Load Objectives**) opens the list |
| 2 | Close (X) | Closes the list |
| 3 | **Add Objective** (+) | Adds an objective |
| 4 | Objective list | The objectives. Edit (pencil) opens one's attributes (below); **Remove Constraint** (X) deletes it |

![Screenshot po-23 · Editing an objective](images/po-23-constraints-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Objective** (tick) | Saves the attributes |
| 2 | Cancel (X) | Discards the changes |
| 3 | Attributes | **Name**, **Description**, **ConstraintGrade** (hard, soft, advisory), **ConstraintSource** (where it comes from, such as a code), **CreationTime**, **UserDefinedGrade**, **LogicalAggregator** (how its parts combine), **ObjectiveQualifier** (what kind of objective: a requirement, code compliance, a design intent, and so on) and **UserDefinedQualifier** |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-setup-constraints"

### Documents

--8<-- "reference/project-overview.md:project-overview-project-setup-documents-about"

The project's documents: information documents (drawings, schedules, specifications, reports) and references to their files.

![Screenshot po-24 · The project's documents, with a drawing highlighted](images/po-24-documents.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Documents found* | How many documents the project has. The import arrow (**Load Project Documents**) opens the list |
| 2 | Close (X) | Closes the list |
| 3 | **Add Information** (+) | Adds an information document inside the highlighted one, or at the top level when the project's entry is highlighted |
| 4 | **Add Document Reference** | Adds a reference (a file and its location) to the highlighted information document |
| 5 | **Select Document Objects** (arrow) | Selects the elements the document is assigned to |
| 6 | **Assign Document** (brush) | Assigns the document to the selected elements |
| 7 | **Enable Editing Document** (pencil) | Edits its attributes |
| 8 | **Remove Document** (X) | Deletes it |
| 9 | Document list | The documents, nested under the project's own entry at the top, with each document's references under it. The project's entry has none of the buttons above but **Add Information** |
| 10 | *Assigned Objects* | The elements the highlighted document is assigned to |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-setup-documents"

### Property Set Templates

--8<-- "reference/project-overview.md:project-overview-project-setup-property-set-templates-about"

Property set templates define your own property sets: their names, which elements they apply to, and each property's type. Templates are kept in template files, in the folder set as **Default Psets Directory** in the Bonsai add-on preferences. Bonsai reads every file there when it opens a project, so their property sets are offered when you add a property set to an element, alongside the standard ones.

![Screenshot po-25 · A template file and one of its templates](images/po-25-property-set-templates.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Template file | The template file to work with |
| 2 | **Add Pset Template File** (+) | Makes a new template file |
| 3 | **Remove Pset Template File** (X) | Deletes the file from disk. There's no undo |
| 4 | **Open Path** (folder) | Opens the template folder in your file browser |
| 5 | Template | The property set template within the file |
| 6 | **Add Pset Template** (+) | Adds a template to the file |
| 7 | **Enable Editing Pset Template** (pencil) | Edits the template (below) |
| 8 | **Remove Pset Template** (X) | Removes the template |
| 9 | Template details | Its GlobalId, name, description, template type and the classes it applies to |
| 10 | **Add Prop Template** (+) | Adds a property to the template |
| 11 | Property templates | Each property: name, description, data type and kind (single value, enumerated and so on), with edit (pencil) and remove (X) |

![Screenshot po-26 · Editing a property set template](images/po-26-property-set-templates-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Pset Template** (tick) | Saves the template |
| 2 | Cancel (X) | Discards the changes |
| 3 | **Name**, **Description** | The property set's name and description |
| 4 | **Template Type** | What the set is for: **Pset - IfcObject** for elements, **Pset - IfcTypeObject** for types only, **Pset - IfcTypeObject - Override** for types whose elements can override the values, **Pset - IfcPerformanceHistory**, and the same choices for quantity sets (**Qto - …**) |
| 5 | **Applicable Entity** | The classes it applies to, such as `IfcWall` or `IfcProduct` for all |

Editing a property (its pencil) gives fields for its name, description, data type, kind and, for an enumerated property, the list of values to choose from.

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-project-setup-property-set-templates"

## Geometry

### Units

--8<-- "reference/project-overview.md:project-overview-geometry-units-about"

The project's units: what a length, an area, a volume, an angle and so on are measured in.

![Screenshot po-27 · The project's main units](images/po-27-units.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Units Found* | How many units the file defines |
| 2 | **Load Units** (pencil) | Opens the full list (below) |
| 3 | Main units | The project's length, area and volume units |

**The full list.** Every unit in the file, including the ones defined but not used as the project's default:

![Screenshot po-28 · Every unit in the file](images/po-28-units-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Assign Scene Units** (tools) | Makes units from Blender's scene unit settings and assigns them as the project's defaults |
| 2 | Close (X) | Closes the list |
| 3 | Unit class | The kind of unit to add: **IfcSIUnit** (metre, square metre, second and so on), **IfcConversionBasedUnit** (feet, inches, degrees and other units defined from SI ones), **IfcContextDependentUnit** (a unit that only means something in context, such as a pallet), **IfcDerivedUnit** (one built from others, such as kilonewtons per metre) or **IfcMonetaryUnit** (a currency) |
| 4 | Unit type | For the class picked: what the unit measures, such as `LENGTHUNIT` |
| 5 | Add (+) | Adds the unit |
| 6 | Unit list | Each unit with its type and name. The diamond shows whether the unit is a project default: click a filled one to unassign it, an empty one to assign it. Edit (pencil) opens its attributes (below); X removes it |

![Screenshot po-29 · Editing a unit](images/po-29-units-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Unit** (tick) | Saves the unit |
| 2 | Cancel (X) | Discards the changes |
| 3 | Attributes | The unit's attributes, which depend on its class. For an SI unit: its **UnitType**, a **Prefix** such as `MILLI`, and its **Name** such as `METRE`. A prefix that's switched off (the round button highlighted, as here) isn't used, whatever the drop-down shows |

!!! warning "Changing units in a project that has geometry"
    Changing a unit here relabels the numbers, it doesn't convert them: a 6 m wall becomes a 6 mm wall. To convert a model to another length unit, see [Chapter 9](../part-2-project-setup/09-schemas-units-templates/index.md#convert-the-length-unit).

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-geometry-units"

### Georeferencing

--8<-- "reference/project-overview.md:project-overview-geometry-georeferencing-about"

Where the model sits on the Earth: the map coordinate system, and the coordinates of the model's origin in it. [Chapter 12](../part-2-project-setup/12-georeferencing.md) sets it up step by step.

The **Visualise** button in the header (eye) draws the map axes and true north in the Viewport, with a **Size** slider when it's on.

![Screenshot po-30 · A georeferenced project, with every sub-panel open](images/po-30-georeferencing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Visualise (eye, in the header) | Shows or hides the georeferencing aids in the Viewport |
| 2 | **Projected CRS** | The map coordinate system: its **Name** (an EPSG code, such as `EPSG:25832`), **Description**, **GeodeticDatum**, **MapProjection**, **MapZone** and **MapUnit** |
| 3 | Edit (pencil) | Edits the coordinate system and coordinate operation together (below) |
| 4 | **Remove Georeferencing** (X) | Removes the georeferencing |
| 5 | **Coordinate Operation** | How the model's coordinates become map coordinates: its type (`IfcMapConversion`), the **Eastings**, **Northings** and **OrthogonalHeight** of the model's origin on the map, the rotation to grid north, and a **Scale** |
| 6 | **Blender Coordinates** | Where Blender's origin is on the map, and its angle to grid north. *Temporary Offset Is Active* when Bonsai has moved a far-away model near Blender's origin (the false origin) |
| 7 | **World Coordinate System** | The model's own coordinate system. *No WCS Transformation* is what you want: a moved or rotated WCS is shown as *Unrecommended Transformation Found*. The pencil edits it (below) |
| 8 | **True North** | Which way is north in the model, for sun studies. *No True North Found* until you set it; the pencil sets it (below) |
| 9 | **Georeferencing Calculator** | Converts coordinates: type **Local** (model) coordinates and read the **Map** ones, or the other way round. The target button fills **Local** from the 3D cursor |

A project that isn't georeferenced shows *Not Georeferenced*, with a choice of coordinate operation and **Add Georeferencing** (+). An IFC2X3 file shows *IFC2X3 Fallback In Use*, because that schema has no georeferencing entities and Bonsai stores it in property sets instead.

**Editing the georeferencing:**

![Screenshot po-33 · Editing the georeferencing](images/po-33-georeferencing-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Georeferencing** (tick) | Saves the changes |
| 2 | Cancel (X) | Discards them |
| 3 | Projected CRS | Its attributes, editable, with the usual buttons to search existing values and to set an optional one to null |
| 4 | Coordinate Operation | Its attributes. The rotation can be given as an **Angle** to grid north, or as an **XAxis Abscissa** and **XAxis Ordinate** (the direction of the model's X axis on the map): typing one fills in the other. The round button beside them leaves the rotation out, for a model aligned with grid north |

**Setting true north:**

![Screenshot po-31 · Setting true north](images/po-31-true-north-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Angle** | True north as an angle, in degrees, from the model's Y axis |
| 2 | **Abscissa**, **Ordinate** | The same direction as a vector. Typing either the angle or the vector fills in the other |
| 3 | **Edit True North** (tick) | Saves it |
| 4 | Cancel (X) | Discards it |

**Editing the world coordinate system:**

![Screenshot po-32 · Editing the world coordinate system](images/po-32-wcs-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit WCS** (tick) | Saves it |
| 2 | Cancel (X) | Discards it |
| 3 | **X**, **Y**, **Z**, **Rotation** | The position and rotation of the model's coordinate system. Leave them at zero unless a model you've received needs them: other software rarely handles a moved WCS well |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-geometry-georeferencing"

#### Blender Coordinates

--8<-- "reference/project-overview.md:project-overview-geometry-georeferencing-blender-coordinates-about"

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-geometry-georeferencing-blender-coordinates"

#### World Coordinate System

--8<-- "reference/project-overview.md:project-overview-geometry-georeferencing-world-coordinate-system-about"

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-geometry-georeferencing-world-coordinate-system"

#### True North

--8<-- "reference/project-overview.md:project-overview-geometry-georeferencing-true-north-about"

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-geometry-georeferencing-true-north"

#### Georeferencing Calculator

--8<-- "reference/project-overview.md:project-overview-geometry-georeferencing-georeferencing-calculator-about"

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-geometry-georeferencing-georeferencing-calculator"

### Geometric Representation Contexts

--8<-- "reference/project-overview.md:project-overview-geometry-geometric-representation-contexts-about"

Every shape in IFC belongs to a context: the 3D **Model** or the 2D **Plan**, and within it a subcontext that says what the shape is for (the **Body**, an **Axis** line, a bounding **Box**, an **Annotation**) and in which view it's meant to be seen.

![Screenshot po-34 · The project's contexts](images/po-34-representation-contexts.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Context type | **Model** or **Plan**, for a new context |
| 2 | Add (+) | Adds a context of that type, if the project doesn't have one |
| 3 | Context | Each context, with edit (pencil) and **Remove Context** (X) |
| 4 | Subcontext | For a new subcontext: its identifier (**Body**, **Axis**, **Box**, **Annotation** and others; the magnifying glass searches them) and its target view (**MODEL_VIEW**, **PLAN_VIEW**, **SECTION_VIEW**, **ELEVATION_VIEW**, **GRAPH_VIEW** and others) |
| 5 | **Add Subcontext** (+) | Adds it |
| 6 | Subcontexts | Each subcontext: its context, identifier and target view, with edit (pencil) and remove (X). A subcontext with a scale shows it too, such as *1:100* |

**Remove Context** also removes every shape in that context, and every subcontext of a context. Don't remove contexts from a model that has geometry unless you mean it.

**Editing a context:**

![Screenshot po-35 · Editing the Body subcontext](images/po-35-representation-contexts-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Context** (tick) | Saves it |
| 2 | Cancel (X) | Discards the changes |
| 3 | Attributes | **ContextIdentifier**, **ContextType**, **ScaleDenominator** (for a view at a particular scale, such as 100 for 1:100), **TargetView** and **UserDefinedTargetView** |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-geometry-geometric-representation-contexts"

### Space Boundaries

--8<-- "reference/project-overview.md:project-overview-geometry-space-boundaries-about"

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-geometry-space-boundaries"

## Stakeholders

The people and organisations involved in the project. An IFC file records them once and refers to them wherever they're needed: as the authors of changes (owner history), as actors responsible for elements, and as the organisation behind each application that wrote the file.

### People

--8<-- "reference/project-overview.md:project-overview-stakeholders-people-about"

![Screenshot po-36 · The people in the project](images/po-36-people.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Person** | Adds a person |
| 2 | Person | Each person, by identification and name, with their roles if they have any |
| 3 | Edit (pencil) | Edits the person (below). A person can only be removed (X) when nothing refers to them; FM-01 here is part of a user, so has no X |

![Screenshot po-37 · Editing a person](images/po-37-people-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Person** (tick) | Saves the person |
| 2 | Cancel (X) | Discards the changes |
| 3 | **Identification**, **FamilyName**, **GivenName** | Who they are. IFC needs at least a family or a given name |
| 4 | **MiddleNames**, **PrefixTitles**, **SuffixTitles** | Lists of names and titles, such as *Dr* or *PhD*. They appear twice: among the attributes, where the round button sets the whole list to null, and again below, where **+** adds an entry and each entry can be removed |
| 5 | **Roles** | The person's roles, such as architect or client. **+** adds one, which you can edit (pencil) or remove (X) |
| 6 | **Addresses** | Postal or telecom addresses (phone, email, website): pick the kind and click **+**. Each address can be edited or removed |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-stakeholders-people"

### Organisations

--8<-- "reference/project-overview.md:project-overview-stakeholders-organisations-about"

![Screenshot po-38 · The organisations in the project](images/po-38-organisations.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Organisation** | Adds an organisation |
| 2 | Organisation | Each organisation, with its roles |
| 3 | Edit (pencil) | Edits it (below) |
| 4 | **Remove Organisation** (X) | Only shown when nothing refers to the organisation |

![Screenshot po-39 · Editing an organisation](images/po-39-organisations-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Organisation** (tick) | Saves it |
| 2 | Cancel (X) | Discards the changes |
| 3 | **Identification**, **Name**, **Description** | The organisation's attributes. **Name** is required |
| 4 | **Roles**, **Addresses** | As for a person |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-stakeholders-organisations"

### Owner History

--8<-- "reference/project-overview.md:project-overview-stakeholders-owner-history-about"

A user, in IFC, is a person working for an organisation. This panel makes users and picks the active one, meant to be the one Bonsai records as the author when you add or change elements. At this version Bonsai records the first user in the file instead, whichever is active (E-29 in the upstream errata). IFC2X3 files must record this owner history for every element. In IFC4 it's optional, and Bonsai records it once the file has a user.

![Screenshot po-40 · Users, with none active](images/po-40-owner-history.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Person** | The person |
| 2 | **Organisation** | The organisation they work for |
| 3 | **Add Person And Organisation** | Makes the user. *No people found* or *No organisations found* until there's one of each |
| 4 | User | Each user |
| 5 | **Set User** (filled diamond) | Makes this the active user. The active user gets a user icon and a hollow diamond, which clears it again (**Clear User**) |
| 6 | Remove (X) | Removes the user |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-stakeholders-owner-history"

### Actors

--8<-- "reference/project-overview.md:project-overview-stakeholders-actors-about"

An actor is a person, organisation or user acting in a role, such as the facilities manager. Actors are made here and assigned to elements on the [Object Information](object-information.md#actor) tab.

![Screenshot po-41 · An actor](images/po-41-actors.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Class | **Actor**, or **Occupant** (an actor who occupies a space, such as a tenant) |
| 2 | Type | Whether the actor is a **Person**, an **Organisation** or a **User** |
| 3 | Who | The person, organisation or user. *No users found* if there's none of that type |
| 4 | **Add Actor** (+) | Adds the actor |
| 5 | Actor | Each actor: its name and who it is |
| 6 | Edit (pencil) | Edits its attributes (below) |
| 7 | **Remove Actor** (X) | Removes it |

![Screenshot po-42 · Editing an actor](images/po-42-actors-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Actor** (tick) | Saves it |
| 2 | Cancel (X) | Discards the changes |
| 3 | Attributes | **GlobalId** (with a button to make a new one), **Name**, **Description** and **ObjectType**. For an occupant, also its **PredefinedType**: an assignee, assignor, lessee, lessor, owner and so on |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-stakeholders-actors"

### Applications

--8<-- "reference/project-overview.md:project-overview-stakeholders-applications-about"

The software that wrote the file, which owner history refers to. Bonsai adds itself.

![Screenshot po-43 · The applications in the file](images/po-43-applications.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Application** | Adds an application |
| 2 | Application | Each application, by name and version |
| 3 | Edit (pencil) | Edits it (below) |
| 4 | **Remove Application** (X) | Removes it. For safety it only works on applications nothing refers to, which show *(unused)* |

![Screenshot po-44 · Editing an application](images/po-44-applications-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Application** (tick) | Saves it |
| 2 | Cancel (X) | Discards the changes |
| 3 | **ApplicationDeveloper** | The organisation that makes the software |
| 4 | **Version**, **ApplicationFullName**, **ApplicationIdentifier** | Its version, full name and a short identifier |

??? info "Buttons and settings"

    --8<-- "reference/project-overview.md:project-overview-stakeholders-applications"


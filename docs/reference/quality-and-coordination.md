---
shots:
- id: qc-01
  file: images/qc-01-quality-and-coordination-tab.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_quality_control', 'BIM_PT_tab_clash_detection', 'BIM_PT_tab_collaboration', 'BIM_PT_tab_sandbox'], ['BIM_PT_tab_clash_detection', 'BIM_PT_tab_collaboration', 'BIM_PT_tab_quality_control', 'BIM_PT_tab_sandbox'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.pscroll(-3000)
- id: qc-02
  file: images/qc-02-purge-data.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_quality_control'], ['BIM_PT_purge', 'BIM_PT_tab_quality_control'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_purge'])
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
      - 423
      - 424
      r: 20
    - badge: '6'
      at:
      - 795
      - 424
      r: 20
    - badge: '7'
      at:
      - 20
      - 640
      r: 20
    - badge: '8'
      at:
      - 20
      - 856
      r: 20
    - badge: '9'
      at:
      - 20
      - 928
      r: 20
    - badge: '10'
      at:
      - 600
      - 928
      r: 20
    - badge: '11'
      at:
      - 1200
      - 928
      r: 20
- id: qc-03
  file: images/qc-03-ifc-tester.png
  kind: ui
  status: recipe
  checkpoint: 27-bulk
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_quality_control'], ['BIM_PT_tab_quality_control', 'BIM_PT_tester'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    p = bpy.context.scene.IfcTesterProperties
    p.specs.single_file = os.path.join(root, "ids", "kmu-requirements.ids")
    p.should_load_from_memory = True
    p.flag = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_tester'])
    C.pscroll(-3000)
  teardown: |
    bpy.ops.bim.reset_object_colours()
    p = bpy.context.scene.IfcTesterProperties
    p.specifications.clear()
    p.flag = False
  annotate:
    items:
    - badge: '1'
      at:
      - 470
      - 208
      r: 20
    - badge: '2'
      at:
      - 470
      - 280
      r: 20
    - badge: '3'
      at:
      - 470
      - 352
      r: 20
    - badge: '4'
      at:
      - 470
      - 424
      r: 20
    - badge: '5'
      at:
      - 470
      - 496
      r: 20
    - badge: '6'
      at:
      - 260
      - 568
      r: 20
    - badge: '7'
      at:
      - 1120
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
      - 743
      r: 20
- id: qc-04
  file: images/qc-04-ifc-tester-report.png
  kind: ui
  status: recipe
  checkpoint: 27-bulk
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_quality_control'], ['BIM_PT_tab_quality_control', 'BIM_PT_tester'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    p = bpy.context.scene.IfcTesterProperties
    p.specs.single_file = os.path.join(root, "ids", "kmu-requirements.ids")
    p.should_load_from_memory = True
    p.flag = True
    bpy.ops.bim.execute_ifc_tester()
    p.active_specification_index = next(i for i, s in enumerate(p.specifications) if s.name.startswith("External walls"))
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_tester'])
    C.pscroll(-3000)
  teardown: |
    bpy.ops.bim.reset_object_colours()
    p = bpy.context.scene.IfcTesterProperties
    p.specifications.clear()
    p.flag = False
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 830
      r: 20
    - badge: '2'
      at:
      - 20
      - 1062
      r: 20
    - badge: '3'
      at:
      - 20
      - 1175
      r: 20
    - badge: '4'
      at:
      - 20
      - 1247
      r: 20
    - badge: '5'
      at:
      - 20
      - 1476
      r: 20
    - badge: '6'
      at:
      - 1200
      - 1476
      r: 20
    - badge: '7'
      at:
      - 20
      - 1563
      r: 20
    - badge: '8'
      at:
      - 20
      - 1727
      r: 20
    - badge: '9'
      at:
      - 1070
      - 1685
      r: 20
    - badge: '10'
      at:
      - 1128
      - 1685
      r: 20
    - badge: '11'
      at:
      - 20
      - 1814
      r: 20
- id: qc-05
  file: images/qc-05-diff.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_quality_control'], ['BIM_PT_diff', 'BIM_PT_tab_quality_control'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    d = tool.Blender.get_diff_props()
    d.active_file = "NEW"
    d.old_file = os.path.join(repo, "build", "kmu", "38-services.ifc")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_diff'])
    C.pscroll(-3000)
  teardown: |
    d = tool.Blender.get_diff_props()
    d.diff_json_file = ""
    d.old_file = ""
  annotate:
    items:
    - badge: '1'
      at:
      - 270
      - 280
      r: 20
    - badge: '2'
      at:
      - 270
      - 352
      r: 20
    - badge: '3'
      at:
      - 1120
      - 352
      r: 20
    - badge: '4'
      at:
      - 475
      - 424
      r: 20
    - badge: '5'
      at:
      - 220
      - 496
      r: 20
    - badge: '6'
      at:
      - 1120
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
      - 220
      - 784
      r: 20
    - badge: '11'
      at:
      - 1025
      - 740
      r: 20
    - badge: '12'
      at:
      - 1083
      - 740
      r: 20
- id: qc-06
  file: images/qc-06-diff-results.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_quality_control'], ['BIM_PT_diff', 'BIM_PT_tab_quality_control'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    d = tool.Blender.get_diff_props()
    d.active_file = "NEW"
    d.old_file = os.path.join(repo, "build", "kmu", "38-services.ifc")
    # DiffData caches the last JSON path, and once the field has been cleared it returns nothing for that same path
    # again: forget it, so the results show.
    from bonsai.bim.module.diff.data import DiffData
    DiffData.diff_json_file = None
    bpy.ops.bim.execute_ifc_diff(filepath=os.path.join(root, "kmu-diff.json"))
    import json
    changed = json.load(open(d.diff_json_file))["changed"]
    o = tool.Ifc.get_object(tool.Ifc.get().by_guid(sorted(changed)[0]))
    C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_diff'])
    C.pscroll(-3000)
  teardown: |
    d = tool.Blender.get_diff_props()
    d.diff_json_file = ""
    d.old_file = ""
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 858
      r: 20
    - badge: '2'
      at:
      - 20
      - 918
      r: 20
    - badge: '3'
      at:
      - 20
      - 974
      r: 20
    - badge: '4'
      at:
      - 20
      - 1062
      r: 20
    - badge: '5'
      at:
      - 20
      - 1143
      r: 20
- id: qc-07
  file: images/qc-07-patch.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_quality_control'], ['BIM_PT_patch', 'BIM_PT_tab_quality_control'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    props = bpy.context.scene.BIMPatchProperties
    props.should_load_from_memory = True
    props.ifc_patch_recipes = "ExtractElements"
    bpy.ops.bim.update_ifc_patch_arguments(recipe="ExtractElements")
    props.ifc_patch_output = os.path.join(root, "patches", "kmu-extract.ifc")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_patch'])
    C.pscroll(-3000)
  teardown: |
    props = bpy.context.scene.BIMPatchProperties
    props.ifc_patch_input = ""
    props.ifc_patch_output = ""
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
      - 505
      - 281
      r: 20
    - badge: '4'
      at:
      - 20
      - 352
      r: 20
    - badge: '5'
      at:
      - 20
      - 425
      r: 20
    - badge: '6'
      at:
      - 1200
      - 425
      r: 20
    - badge: '7'
      at:
      - 20
      - 498
      r: 20
    - badge: '8'
      at:
      - 1200
      - 498
      r: 20
    - badge: '9'
      at:
      - 505
      - 569
      r: 20
    - badge: '10'
      at:
      - 20
      - 642
      r: 20
- id: qc-08
  file: images/qc-08-patch-merge.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_quality_control'], ['BIM_PT_patch', 'BIM_PT_tab_quality_control'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    props = bpy.context.scene.BIMPatchProperties
    props.should_load_from_memory = False
    props.ifc_patch_recipes = "MergeProjects"
    bpy.ops.bim.update_ifc_patch_arguments(recipe="MergeProjects")
    props.ifc_patch_input = os.path.join(root, "39-handover.ifc")
    props.ifc_patch_output = os.path.join(root, "patches", "kmu-merged.ifc")
    argument = [a for a in props.ifc_patch_args_attr if a.name == "Filepaths"][0]
    argument.filepath_value.single_file = os.path.join(root, "disciplines", "kmu-mep.ifc")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_patch'])
    C.pscroll(-3000)
  teardown: |
    props = bpy.context.scene.BIMPatchProperties
    props.ifc_patch_input = ""
    props.ifc_patch_output = ""
  annotate:
    items:
    - badge: '1'
      at:
      - 320
      - 208
      r: 20
    - badge: '2'
      at:
      - 1200
      - 208
      r: 20
    - badge: '3'
      at:
      - 495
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
      - 20
      - 496
      r: 20
    - badge: '7'
      at:
      - 1200
      - 496
      r: 20
    - badge: '8'
      at:
      - 20
      - 568
      r: 20
    - badge: '9'
      at:
      - 20
      - 640
      r: 20
- id: qc-09
  file: images/qc-09-debug.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_quality_control'], ['BIM_PT_debug', 'BIM_PT_tab_quality_control'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_debug'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 209
      r: 20
    - badge: '2'
      at:
      - 1050
      - 165
      r: 20
    - badge: '3'
      at:
      - 1112
      - 165
      r: 20
    - badge: '4'
      at:
      - 20
      - 280
      r: 20
    - badge: '5'
      at:
      - 1200
      - 280
      r: 20
    - badge: '6'
      at:
      - 20
      - 351
      r: 20
    - badge: '7'
      at:
      - 1200
      - 351
      r: 20
    - badge: '8'
      at:
      - 20
      - 423
      r: 20
    - badge: '9'
      at:
      - 20
      - 496
      r: 20
    - badge: '10'
      at:
      - 20
      - 569
      r: 20
    - badge: '11'
      at:
      - 20
      - 639
      r: 20
    - badge: '12'
      at:
      - 20
      - 712
      r: 20
    - badge: '13'
      at:
      - 20
      - 784
      r: 20
    - badge: '14'
      at:
      - 20
      - 857
      r: 20
    - badge: '15'
      at:
      - 20
      - 928
      r: 20
    - badge: '16'
      at:
      - 20
      - 1000
      r: 20
    - badge: '17'
      at:
      - 20
      - 1072
      r: 20
    - badge: '18'
      at:
      - 20
      - 1145
      r: 20
    - badge: '19'
      at:
      - 20
      - 1216
      r: 20
    - badge: '20'
      at:
      - 20
      - 1288
      r: 20
    - badge: '21'
      at:
      - 20
      - 1359
      r: 20
    - badge: '22'
      at:
      - 20
      - 1432
      r: 20
    - badge: '23'
      at:
      - 20
      - 1504
      r: 20
    - badge: '24'
      at:
      - 20
      - 1647
      r: 20
    - badge: '25'
      at:
      - 20
      - 1720
      r: 20
    - badge: '26'
      at:
      - 600
      - 1720
      r: 20
- id: qc-10
  file: images/qc-10-debug-inspector.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_quality_control'], ['BIM_PT_debug', 'BIM_PT_tab_quality_control'], [])
    o = C.obj("IfcWall"); C.select(o)
    bpy.ops.bim.inspect_from_object()
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_debug'])
    C.pscroll_end()
  max_height: 1290
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 217
      r: 20
    - badge: '2'
      at:
      - 20
      - 290
      r: 20
    - badge: '3'
      at:
      - 615
      - 290
      r: 20
    - badge: '4'
      at:
      - 20
      - 362
      r: 20
    - badge: '5'
      at:
      - 20
      - 433
      r: 20
    - badge: '6'
      at:
      - 1200
      - 578
      r: 20
    - badge: '7'
      at:
      - 1076
      - 895
      r: 20
    - badge: '8'
      at:
      - 1200
      - 937
      r: 20
    - badge: '9'
      at:
      - 20
      - 1225
      r: 20
    - badge: '10'
      at:
      - 20
      - 2451
      r: 20
- id: qc-11
  file: images/qc-11-clash-sets.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_clash_detection'], ['BIM_PT_ifcclash', 'BIM_PT_tab_clash_detection'], [])
    props = bpy.context.scene.BIMClashProperties
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_ifcclash'])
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
      - 1077
      - 164
      r: 20
    - badge: '3'
      at:
      - 1137
      - 164
      r: 20
- id: qc-12
  file: images/qc-12-clash-sets-loaded.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_clash_detection'], ['BIM_PT_ifcclash', 'BIM_PT_tab_clash_detection'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    props = bpy.context.scene.BIMClashProperties
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
    bpy.ops.bim.import_clash_sets(filepath=os.path.join(root, "clash", "kmu-clash-sets.json"))
    for clash_set in props.clash_sets:
        for source in list(clash_set.a) + list(clash_set.b):
            source.name = os.path.join(root, source.name)
    props.export_path = os.path.join(root, "clash", "kmu-clashes.json")
    props.should_create_clash_snapshots = False
    props.active_clash_set_index = [i for i, s in enumerate(props.clash_sets) if s.name == "Services clearance"][0]
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_ifcclash'])
    C.pscroll(-3000)
  teardown: |
    props = bpy.context.scene.BIMClashProperties
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 207
      r: 20
    - badge: '2'
      at:
      - 1083
      - 163
      r: 20
    - badge: '3'
      at:
      - 1143
      - 163
      r: 20
    - badge: '4'
      at:
      - 20
      - 293
      r: 20
    - badge: '5'
      at:
      - 20
      - 640
      r: 20
    - badge: '6'
      at:
      - 1200
      - 640
      r: 20
    - badge: '7'
      at:
      - 20
      - 714
      r: 20
    - badge: '8'
      at:
      - 20
      - 784
      r: 20
    - badge: '9'
      at:
      - 20
      - 857
      r: 20
    - badge: '10'
      at:
      - 1200
      - 961
      r: 20
    - badge: '11'
      at:
      - 20
      - 1047
      r: 20
    - badge: '12'
      at:
      - 578
      - 1005
      r: 20
    - badge: '13'
      at:
      - 689
      - 1005
      r: 20
    - badge: '14'
      at:
      - 1200
      - 1047
      r: 20
    - badge: '15'
      at:
      - 20
      - 1130
      r: 20
    - badge: '16'
      at:
      - 20
      - 1475
      r: 20
    - badge: '17'
      at:
      - 20
      - 1547
      r: 20
    - badge: '18'
      at:
      - 20
      - 1619
      r: 20
    - badge: '19'
      at:
      - 20
      - 1691
      r: 20
- id: qc-13
  file: images/qc-13-clash-results.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_clash_detection'], ['BIM_PT_ifcclash', 'BIM_PT_tab_clash_detection'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    props = bpy.context.scene.BIMClashProperties
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
    bpy.ops.bim.import_clash_sets(filepath=os.path.join(root, "clash", "kmu-clash-sets.json"))
    for clash_set in props.clash_sets:
        for source in list(clash_set.a) + list(clash_set.b):
            source.name = os.path.join(root, source.name)
    props.export_path = os.path.join(root, "clash", "kmu-clashes.json")
    props.should_create_clash_snapshots = False
    props.active_clash_set_index = [i for i, s in enumerate(props.clash_sets) if s.name == "Services clearance"][0]
    bpy.ops.bim.execute_ifc_clash(filepath=props.export_path)
    props.active_clash_index = 0
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_ifcclash'])
    C.pscroll_end()
  teardown: |
    props = bpy.context.scene.BIMClashProperties
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 1691
      r: 20
    - badge: '2'
      at:
      - 1200
      - 1691
      r: 20
    - badge: '3'
      at:
      - 20
      - 1765
      r: 20
    - badge: '4'
      at:
      - 20
      - 1850
      r: 20
    - badge: '5'
      at:
      - 837
      - 1810
      r: 20
    - badge: '6'
      at:
      - 1056
      - 1810
      r: 20
    - badge: '7'
      at:
      - 20
      - 2196
      r: 20
    - badge: '8'
      at:
      - 1200
      - 2196
      r: 20
- id: qc-14
  file: images/qc-14-smart-clash-manager.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_clash_detection'], ['BIM_PT_clash_manager', 'BIM_PT_smart_clash_manager', 'BIM_PT_tab_clash_detection'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    props = bpy.context.scene.BIMClashProperties
    props.clash_results_path = os.path.join(root, "clash", "kmu-clashes.json")
    props.smart_grouped_clashes_path = os.path.join(root, "clash", "kmu-clashes-grouped.json")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_smart_clash_manager'])
    C.pscroll(-3000)
  teardown: |
    props = bpy.context.scene.BIMClashProperties
    props.clash_results_path = ""
    props.smart_grouped_clashes_path = ""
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
      - 524
      r: 20
    - badge: '4'
      at:
      - 1200
      - 524
      r: 20
    - badge: '5'
      at:
      - 20
      - 596
      r: 20
    - badge: '6'
      at:
      - 20
      - 668
      r: 20
    - badge: '7'
      at:
      - 20
      - 740
      r: 20
    - badge: '8'
      at:
      - 20
      - 888
      r: 20
    - badge: '9'
      at:
      - 20
      - 1173
      r: 20
- id: qc-15
  file: images/qc-15-bcf-project.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_collaboration'], ['BIM_PT_bcf', 'BIM_PT_bcf_comments', 'BIM_PT_bcf_metadata', 'BIM_PT_tab_collaboration'], [])
    from bonsai.bim.module.bcf import bcfstore
    if bcfstore.BcfStore.get_bcfxml():
        bpy.ops.bim.unload_bcf_project()
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_bcf'])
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
      - 610
      - 208
      r: 20
    - badge: '3'
      at:
      - 260
      - 280
      r: 20
    - badge: '4'
      at:
      - 20
      - 458
      r: 20
    - badge: '5'
      at:
      - 20
      - 636
      r: 20
- id: qc-16
  file: images/qc-16-bcf-project-loaded.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_collaboration'], ['BIM_PT_bcf', 'BIM_PT_tab_collaboration'], ['BIM_PT_bcf_comments', 'BIM_PT_bcf_metadata'])
    from bonsai.bim.module.bcf import bcfstore
    if bcfstore.BcfStore.get_bcfxml():
        bpy.ops.bim.unload_bcf_project()
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    bpy.ops.bim.load_bcf_project(filepath=os.path.join(root, "bcf", "kmu-coordination.bcf"))
    props = bpy.context.scene.BCFProperties
    props.active_topic_index = next(i for i, t in enumerate(props.topics) if t.title.startswith("SA-02 branch"))
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_bcf'])
    C.pscroll(-3000)
  teardown: |
    from bonsai.bim.module.bcf import bcfstore
    if bcfstore.BcfStore.get_bcfxml():
        bpy.ops.bim.unload_bcf_project()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 600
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
      - 510
      r: 20
    - badge: '8'
      at:
      - 1200
      - 495
      r: 20
    - badge: '9'
      at:
      - 1200
      - 552
      r: 20
    - badge: '10'
      at:
      - 1200
      - 612
      r: 20
    - badge: '11'
      at:
      - 20
      - 855
      r: 20
    - badge: '12'
      at:
      - 20
      - 927
      r: 20
    - badge: '13'
      at:
      - 1026
      - 883
      r: 20
    - badge: '14'
      at:
      - 1084
      - 883
      r: 20
    - badge: '15'
      at:
      - 1140
      - 883
      r: 20
    - badge: '16'
      at:
      - 20
      - 999
      r: 20
    - badge: '17'
      at:
      - 20
      - 1303
      r: 20
- id: qc-17
  file: images/qc-17-bcf-topic-editing.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_collaboration'], ['BIM_PT_bcf', 'BIM_PT_tab_collaboration'], ['BIM_PT_bcf_comments', 'BIM_PT_bcf_metadata'])
    from bonsai.bim.module.bcf import bcfstore
    if bcfstore.BcfStore.get_bcfxml():
        bpy.ops.bim.unload_bcf_project()
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    bpy.ops.bim.load_bcf_project(filepath=os.path.join(root, "bcf", "kmu-coordination.bcf"))
    props = bpy.context.scene.BCFProperties
    props.active_topic_index = next(i for i, t in enumerate(props.topics) if t.title.startswith("SA-02 branch"))
    props.topics[props.active_topic_index].is_editable = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_bcf'])
    C.pscroll(-3000)
  teardown: |
    from bonsai.bim.module.bcf import bcfstore
    if bcfstore.BcfStore.get_bcfxml():
        bpy.ops.bim.unload_bcf_project()
  annotate:
    items:
    - badge: '1'
      at:
      - 1200
      - 612
      r: 20
    - badge: '2'
      at:
      - 20
      - 855
      r: 20
    - badge: '3'
      at:
      - 20
      - 999
      r: 20
    - badge: '4'
      at:
      - 1200
      - 999
      r: 20
    - badge: '5'
      at:
      - 20
      - 1173
      r: 20
- id: qc-18
  file: images/qc-18-bcf-metadata.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_collaboration'], ['BIM_PT_bcf', 'BIM_PT_bcf_metadata', 'BIM_PT_tab_collaboration'], [])
    from bonsai.bim.module.bcf import bcfstore
    if bcfstore.BcfStore.get_bcfxml():
        bpy.ops.bim.unload_bcf_project()
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    bpy.ops.bim.load_bcf_project(filepath=os.path.join(root, "bcf", "kmu-coordination.bcf"))
    props = bpy.context.scene.BCFProperties
    props.active_topic_index = next(i for i, t in enumerate(props.topics) if t.title.startswith("SA-02 branch"))
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_bcf_cap"):
            c.draw = lambda self, context: None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_bcf_metadata'])
    C.pscroll(-3000)
  teardown: |
    from bonsai.bim.module.bcf import bcfstore
    if bcfstore.BcfStore.get_bcfxml():
        bpy.ops.bim.unload_bcf_project()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 280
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
      - 568
      r: 20
    - badge: '5'
      at:
      - 20
      - 640
      r: 20
    - badge: '6'
      at:
      - 20
      - 712
      r: 20
    - badge: '7'
      at:
      - 20
      - 784
      r: 20
    - badge: '8'
      at:
      - 20
      - 856
      r: 20
    - badge: '9'
      at:
      - 20
      - 928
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
    - badge: '13'
      at:
      - 20
      - 1360
      r: 20
    - badge: '14'
      at:
      - 20
      - 1432
      r: 20
    - badge: '15'
      at:
      - 20
      - 1504
      r: 20
    - badge: '16'
      at:
      - 20
      - 1576
      r: 20
    - badge: '17'
      at:
      - 20
      - 1648
      r: 20
    - badge: '18'
      at:
      - 20
      - 1720
      r: 20
    - badge: '19'
      at:
      - 20
      - 1792
      r: 20
    - badge: '20'
      at:
      - 20
      - 1864
      r: 20
- id: qc-19
  file: images/qc-19-bcf-comments.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_collaboration'], ['BIM_PT_bcf', 'BIM_PT_bcf_comments', 'BIM_PT_tab_collaboration'], [])
    from bonsai.bim.module.bcf import bcfstore
    if bcfstore.BcfStore.get_bcfxml():
        bpy.ops.bim.unload_bcf_project()
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    bpy.ops.bim.load_bcf_project(filepath=os.path.join(root, "bcf", "kmu-coordination.bcf"))
    props = bpy.context.scene.BCFProperties
    props.active_topic_index = next(i for i, t in enumerate(props.topics) if t.title.startswith("SA-02 branch"))
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_bcf_cap"):
            c.draw = lambda self, context: None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_bcf_comments'])
    C.pscroll(-3000)
  teardown: |
    from bonsai.bim.module.bcf import bcfstore
    if bcfstore.BcfStore.get_bcfxml():
        bpy.ops.bim.unload_bcf_project()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 280
      r: 20
    - badge: '2'
      at:
      - 20
      - 366
      r: 20
    - badge: '3'
      at:
      - 1011
      - 322
      r: 20
    - badge: '4'
      at:
      - 1068
      - 322
      r: 20
    - badge: '5'
      at:
      - 1128
      - 322
      r: 20
    - badge: '6'
      at:
      - 20
      - 470
      r: 20
    - badge: '7'
      at:
      - 20
      - 614
      r: 20
    - badge: '8'
      at:
      - 500
      - 686
      r: 20
    - badge: '9'
      at:
      - 20
      - 758
      r: 20
- id: qc-20
  file: images/qc-20-spreadsheet.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_collaboration'], ['BIM_PT_ifccsv', 'BIM_PT_tab_collaboration'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    c = bpy.context.scene.CsvProperties
    c.should_load_from_memory = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_ifccsv'])
    C.pscroll(-3000)
  teardown: |
    c = bpy.context.scene.CsvProperties
    c.should_show_settings = c.should_show_sort = c.should_show_group = c.should_show_summary = c.should_show_formatting = False
    bpy.ops.bim.remove_all_csv_attributes()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
    - badge: '2'
      at:
      - 1025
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
    - badge: '5'
      at:
      - 20
      - 280
      r: 20
    - badge: '6'
      at:
      - 1200
      - 280
      r: 20
    - badge: '7'
      at:
      - 20
      - 352
      r: 20
    - badge: '8'
      at:
      - 1200
      - 352
      r: 20
    - badge: '9'
      at:
      - 20
      - 424
      r: 20
    - badge: '10'
      at:
      - 20
      - 527
      r: 20
    - badge: '11'
      at:
      - 966
      - 483
      r: 20
    - badge: '12'
      at:
      - 20
      - 600
      r: 20
    - badge: '13'
      at:
      - 642
      - 600
      r: 20
- id: qc-21
  file: images/qc-21-spreadsheet-settings.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_collaboration'], ['BIM_PT_ifccsv', 'BIM_PT_tab_collaboration'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    c = bpy.context.scene.CsvProperties
    c.should_load_from_memory = True
    c.should_show_settings = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_ifccsv'])
    C.pscroll(-3000)
  teardown: |
    c = bpy.context.scene.CsvProperties
    c.should_show_settings = c.should_show_sort = c.should_show_group = c.should_show_summary = c.should_show_formatting = False
    bpy.ops.bim.remove_all_csv_attributes()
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
    - badge: '8'
      at:
      - 20
      - 712
      r: 20
    - badge: '9'
      at:
      - 20
      - 784
      r: 20
    - badge: '10'
      at:
      - 20
      - 856
      r: 20
- id: qc-22
  file: images/qc-22-spreadsheet-schedule.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_collaboration'], ['BIM_PT_ifccsv', 'BIM_PT_tab_collaboration'], [])
    import os
    root = C._project_dir()
    repo = os.path.dirname(os.path.dirname(root))
    c = bpy.context.scene.CsvProperties
    c.should_load_from_memory = True
    bpy.ops.bim.import_csv_attributes(filepath=os.path.join(root, "schedules", "room-schedule.json"))
    c.should_show_sort = c.should_show_group = c.should_show_summary = c.should_show_formatting = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_ifccsv'])
    C.pscroll(-3000)
  teardown: |
    c = bpy.context.scene.CsvProperties
    c.should_show_settings = c.should_show_sort = c.should_show_group = c.should_show_summary = c.should_show_formatting = False
    bpy.ops.bim.remove_all_csv_attributes()
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 436
      r: 20
    - badge: '2'
      at:
      - 20
      - 519
      r: 20
    - badge: '3'
      at:
      - 966
      - 665
      r: 20
    - badge: '4'
      at:
      - 20
      - 781
      r: 20
    - badge: '5'
      at:
      - 225
      - 739
      r: 20
    - badge: '6'
      at:
      - 456
      - 739
      r: 20
    - badge: '7'
      at:
      - 621
      - 739
      r: 20
    - badge: '8'
      at:
      - 778
      - 739
      r: 20
    - badge: '9'
      at:
      - 966
      - 739
      r: 20
    - badge: '10'
      at:
      - 1083
      - 739
      r: 20
    - badge: '11'
      at:
      - 1200
      - 781
      r: 20
    - badge: '12'
      at:
      - 20
      - 1069
      r: 20
    - badge: '13'
      at:
      - 643
      - 1069
      r: 20
- id: qc-23
  file: images/qc-23-cityjson.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_collaboration'], ['BIM_PT_ifccityjson', 'BIM_PT_tab_collaboration'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_ifccityjson'])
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
      - 1200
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
      - 590
      - 496
      r: 20
    - badge: '9'
      at:
      - 20
      - 568
      r: 20
    - badge: '10'
      at:
      - 20
      - 640
      r: 20
- id: qc-24
  file: images/qc-24-web-ui.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_collaboration'], ['BIM_PT_tab_collaboration', 'BIM_PT_webui'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_webui'])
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
      - 1200
      - 280
      r: 20
- id: qc-25
  file: images/qc-25-temporary-section-cutaways.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sandbox'], ['BIM_PT_section_plane', 'BIM_PT_tab_sandbox'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_section_plane'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 475
      - 314
      r: 20
    - badge: '2'
      at:
      - 20
      - 386
      r: 20
    - badge: '3'
      at:
      - 20
      - 458
      r: 20
    - badge: '4'
      at:
      - 20
      - 528
      r: 20
    - badge: '5'
      at:
      - 606
      - 528
      r: 20
- id: qc-26
  file: images/qc-26-section-cutaways-with-cappings.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sandbox'], ['BIM_PT_section_with_cappings', 'BIM_PT_tab_sandbox'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_section_with_cappings'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 314
      r: 20
    - badge: '2'
      at:
      - 642
      - 314
      r: 20
    - badge: '3'
      at:
      - 20
      - 400
      r: 20
    - badge: '4'
      at:
      - 1012
      - 356
      r: 20
    - badge: '5'
      at:
      - 1070
      - 356
      r: 20
    - badge: '6'
      at:
      - 1128
      - 356
      r: 20
    - badge: '7'
      at:
      - 20
      - 600
      r: 20
- id: qc-27
  file: images/qc-27-miscellaneous.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sandbox'], ['BIM_PT_misc_utilities', 'BIM_PT_tab_sandbox'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_misc_utilities'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 314
      r: 20
    - badge: '2'
      at:
      - 1200
      - 314
      r: 20
    - badge: '3'
      at:
      - 20
      - 386
      r: 20
    - badge: '4'
      at:
      - 20
      - 458
      r: 20
    - badge: '5'
      at:
      - 1200
      - 458
      r: 20
    - badge: '6'
      at:
      - 20
      - 528
      r: 20
    - badge: '7'
      at:
      - 1200
      - 528
      r: 20
    - badge: '8'
      at:
      - 20
      - 601
      r: 20
    - badge: '9'
      at:
      - 20
      - 673
      r: 20
    - badge: '10'
      at:
      - 20
      - 745
      r: 20
    - badge: '11'
      at:
      - 20
      - 817
      r: 20
    - badge: '12'
      at:
      - 20
      - 888
      r: 20
    - badge: '13'
      at:
      - 1083
      - 845
      r: 20
    - badge: '14'
      at:
      - 1140
      - 845
      r: 20
    - badge: '15'
      at:
      - 20
      - 961
      r: 20
- id: qc-28
  file: images/qc-28-quick-favorites-manager.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sandbox'], ['BIM_PT_quick_favorites_manager', 'BIM_PT_tab_sandbox'], [])
    mp = bpy.context.scene.BIMMiscProperties
    while len(mp.quick_favorites):
        bpy.ops.bim.remove_quick_favorites_item(index=0)
    bpy.ops.bim.add_quick_favorites_item()
    bpy.context.scene.BIMMiscProperties.quick_favorites[0].is_expanded = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_quick_favorites_manager'])
    C.pscroll(-3000)
  teardown: |
    mp = bpy.context.scene.BIMMiscProperties
    while len(mp.quick_favorites):
        bpy.ops.bim.remove_quick_favorites_item(index=0)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 314
      r: 20
    - badge: '2'
      at:
      - 1025
      - 270
      r: 20
    - badge: '3'
      at:
      - 1083
      - 270
      r: 20
    - badge: '4'
      at:
      - 1140
      - 270
      r: 20
    - badge: '5'
      at:
      - 20
      - 386
      r: 20
    - badge: '6'
      at:
      - 20
      - 504
      r: 20
    - badge: '7'
      at:
      - 1200
      - 504
      r: 20
    - badge: '8'
      at:
      - 20
      - 585
      r: 20
    - badge: '9'
      at:
      - 1200
      - 585
      r: 20
    - badge: '10'
      at:
      - 20
      - 666
      r: 20
    - badge: '11'
      at:
      - 20
      - 765
      r: 20
    - badge: '12'
      at:
      - 1200
      - 765
      r: 20
- id: qc-29
  file: images/qc-29-cove-tool.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sandbox'], ['BIM_PT_covetool', 'BIM_PT_tab_sandbox'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_covetool'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 314
      r: 20
    - badge: '2'
      at:
      - 20
      - 386
      r: 20
    - badge: '3'
      at:
      - 20
      - 458
      r: 20
- id: qc-30
  file: images/qc-30-augin.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sandbox'], ['BIM_PT_augin', 'BIM_PT_tab_sandbox'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_augin'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 314
      r: 20
    - badge: '2'
      at:
      - 20
      - 386
      r: 20
    - badge: '3'
      at:
      - 20
      - 458
      r: 20
- id: qc-31
  file: images/qc-31-clip-box.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sandbox'], ['BIM_PT_clip_box', 'BIM_PT_tab_sandbox'], [])
    sp = tool.ClipBox.get_scene_props(bpy.context.scene)
    while len(sp.clip_boxes):
        bpy.ops.bim.remove_clip_box(index=0)
    sp.enabled = False
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_clip_box'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 344
      r: 20
    - badge: '2'
      at:
      - 583
      - 300
      r: 20
    - badge: '3'
      at:
      - 1081
      - 300
      r: 20
    - badge: '4'
      at:
      - 1140
      - 300
      r: 20
    - badge: '5'
      at:
      - 20
      - 476
      r: 20
    - badge: '6'
      at:
      - 1200
      - 476
      r: 20
    - badge: '7'
      at:
      - 20
      - 600
      r: 20
    - badge: '8'
      at:
      - 20
      - 792
      r: 20
- id: qc-32
  file: images/qc-32-clip-box-active.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("QUALITY")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sandbox'], ['BIM_PT_clip_box', 'BIM_PT_tab_sandbox'], [])
    sp = tool.ClipBox.get_scene_props(bpy.context.scene)
    while len(sp.clip_boxes):
        bpy.ops.bim.remove_clip_box(index=0)
    sp.enabled = False
    bpy.ops.bim.add_clip_box()
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_clip_box'])
    C.pscroll(-3000)
  teardown: |
    sp = tool.ClipBox.get_scene_props(bpy.context.scene)
    while len(sp.clip_boxes):
        bpy.ops.bim.remove_clip_box(index=0)
    sp.enabled = False
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 344
      r: 20
    - badge: '2'
      at:
      - 20
      - 562
      r: 20
    - badge: '3'
      at:
      - 1054
      - 520
      r: 20
    - badge: '4'
      at:
      - 1120
      - 520
      r: 20
    - badge: '5'
      at:
      - 20
      - 792
      r: 20
    - badge: '6'
      at:
      - 20
      - 849
      r: 20
    - badge: '7'
      at:
      - 20
      - 1081
      r: 20
    - badge: '8'
      at:
      - 20
      - 1312
      r: 20
---

<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-10.
Using a newer release? Panels move between versions; see [This edition](../about/edition.md).
</div>

# Quality and Coordination

The **Quality and Coordination** tab holds the tools for checking a model and working with other people's: cleaning up unused data, validating against an IDS, comparing versions, patching, debugging, clash detection, BCF issues and spreadsheet exchange, plus a **Sandbox** of experimental tools. This page covers every panel on the tab, in every state each panel can be in, with every button, field and list.

To open the tab, click its icon (two people, ninth in the row) at the top of the Properties editor, or pick **Quality and Coordination** from the drop-down under the icons. It's one of the tabs that shows with no project open.

![Screenshot qc-01 · The tab: every panel starts closed](images/qc-01-quality-and-coordination-tab.png){ width="610" }

The tab has four groups: **Quality Control**, **Clash Detection**, **Collaboration** and **Sandbox**. Every panel starts closed. The Sandbox group opens with a warning, *More Experimental Than Usual*: its tools work, but change more between releases than the rest of Bonsai.

## Quality Control

### Purge Data

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-quality-control-purge-data-about"

Removes data nothing uses, and merges duplicates.

![Screenshot qc-02 · The purge and merge buttons](images/qc-02-purge-data.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Purge Unused Profiles** | Deletes profiles no element or type uses |
| 2 | **Purge Unused Types** | Deletes types with no occurrences |
| 3 | **Purge Unused Openings in Selected Objects** | Deletes openings in the selected elements that no longer cut them. Greyed out with nothing selected |
| 4 | Object kind | One row each for materials, styles, organisations, applications, people, and people and organisations: |
| 5 | **Purge Unused** | deletes the ones nothing uses, |
| 6 | **Merge Identical** | and merges those whose attributes are all the same into one. Shift-click to merge by name alone, which also catches copies named `Concrete.001` |
| 7 | The other rows | The same two buttons, for each kind |
| 8 | **Purge Unused Representations** | Deletes shape representations nothing uses |
| 9 | Class | An IFC class, for the next button. Empty means every class |
| 10 | **Purge Orphaned** | Deletes elements of that class that nothing refers to. Use it with care: an element nothing refers to isn't always unwanted |
| 11 | **Print Unused Elements Stats** | Lists every unused element, of all classes, in the system console, without deleting anything. Run it before **Purge Orphaned** |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-quality-control-purge-data"

### IFC Tester

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-quality-control-ifc-tester-about"

Checks a model against an IDS file, and reports what fails. [Chapter 28](../part-4-data/28-ids-validation.md) runs the KMU building's IDS.

![Screenshot qc-03 · Set up to check the open model](images/qc-03-ifc-tester.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Load from Memory** | Checks the open model. Off, an **IFC File(s)** field appears for files on disk |
| 2 | **Generate HTML report** | Also writes the report as a web page, and opens it |
| 3 | **Generate ODS report** | Also writes it as a spreadsheet |
| 4 | **Flag Failed Entities** | Adds a button to the report for colouring failed elements (6 below) |
| 5 | **Hide skipped Specifications** | Hides optional specifications nothing in the model applies to |
| 6 | **IDS File(s)** | The IDS to check against. Several can be chosen |
| 7 | Folder | Picks them |
| 8 | **Execute IfcTester** | Runs the check |
| 9 | **Start IfcTester Webapp** | Opens the IfcTester web app in your browser, connected to Bonsai. While it runs, the button becomes **Stop IfcTester Webapp**, with the ports it uses and a button to open the page again |

![Screenshot qc-04 · The report, on the model before Chapter 28's fixes](images/qc-04-ifc-tester-report.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Specifications | Each specification in the IDS, with a tick or a cross |
| 2 | Failed specification | Highlight one to see it below |
| 3 | *Passed* | How many of its checks passed |
| 4 | *Instructions* | The IDS author's instructions for it, when there are any |
| 5 | *Requirements (n)* | What it requires of each element it applies to: |
| 6 | **Color Failed Entities** | Colours the elements that failed every requirement red, and those that failed some yellow. Shown with **Flag Failed Entities** on |
| 7 | Requirements | Each requirement, with a tick or a cross |
| 8 | Failed requirement | Here the walls lack their warranty data |
| 9 | **Select Requirement** (list) | Lists the elements that failed it, under the report, with why |
| 10 | **Select Failed Entities** (arrow) | Selects them in the viewport |
| 11 | **Export BCF** | Saves the failures as BCF topics, one for each element and requirement that failed, each with a viewpoint on the element, for whoever has to fix them |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-quality-control-ifc-tester"

### Diff

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-quality-control-diff-about"

Compares two versions of a model, element by element. [Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md) uses it with Git.

![Screenshot qc-05 · The open model against Chapter 38's](images/qc-05-diff.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Active File** | Which side the open model is: **New** (compare an older file with it), **Old**, or **N/A** (compare two files on disk) |
| 2 | **Old IFC File** | The other file. With **Active File** at **Old** this is **New IFC File** instead; with **N/A**, both show |
| 3 | Folder | Picks it |
| 4 | **Load Changed Elements** | When comparing with the open model, also brings the other file's versions of the changed and deleted elements into the scene, in their own collections, to compare by eye |
| 5 | **Relationships** | Also count changes to these relationships: type, properties, container, aggregate or classification. Without any, only attributes and geometry count |
| 6 | **Add** (+) | Adds a relationship row, each with a drop-down and a − |
| 7 | *Saved Searches* | Limits the comparison to elements a search finds, as in *Project Overview › Search* |
| 8 | **Add Search Group** | Adds a filter group, with the funnel to show the filter list |
| 9 | **Execute IFC Diff** | Asks where to save the report, as JSON, then compares |
| 10 | **JSON Output** | The report to read. Shown when the open model is one side |
| 11 | Folder | Picks a report saved earlier |
| 12 | **Visualise Diff** (eye) | Colours the model: added elements green, deleted red, changed blue, the rest white |

![Screenshot qc-06 · Eleven elements changed between Chapters 38 and 39](images/qc-06-diff-results.png){ width="610" }

Once there's a report, the panel lists what changed.

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Select n Added** | Selects the elements added since the old file |
| 2 | **Select n Deleted** | Selects those deleted. They aren't in the open model, so this needs **Load Changed Elements** |
| 3 | **Select n Changed** | Selects those changed. Here eleven: the elements Chapter 39 gave handover data |
| 4 | *Active Object Changes* | What changed on the active element: |
| 5 | Change | here its attributes. Property, geometry and relationship changes show the same way |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-quality-control-diff"

### Patch

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-quality-control-patch-about"

Runs an IfcPatch recipe: a script that changes a whole file at once, such as extracting part of a model, merging projects or changing its schema. [Chapter 89](../part-13-programming-bonsai/89-ifcpatch-recipes.md) covers the recipes.

![Screenshot qc-07 · Extracting elements from the open model](images/qc-07-patch.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Recipes** | The recipe. **ExtractElements** saves the elements a query finds as a new file |
| 2 | Search | Finds a recipe by name |
| 3 | **Load from Memory** | Runs on the open model. Off, an **IFC Patch Input IFC** field appears |
| 4 | **IFC Patch Output IFC** | Where the result goes, with a folder to pick it. **Left empty, the result overwrites the input file**: always give a new name |
| 5 | **Preset** | Saved settings for this recipe |
| 6 | + and − | Save the current settings as a preset, or remove the active one |
| 7 | **Query** | This recipe's own setting: which elements to keep, as a selector query such as `IfcWall` |
| 8 | Eyedropper | Fills the query from the selected elements |
| 9 | **Assume Asset Uniqueness By Name** | Another of its settings: treat materials, profiles and styles with the same name as the same |
| 10 | **Execute IFCPatch** | Runs it |

![Screenshot qc-08 · Merging a services model into a file on disk, as in Chapter 57](images/qc-08-patch-merge.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Recipes** | The recipe |
| 2 | Search | Finds one by name |
| 3 | **Load from Memory** | Off: the recipe reads a file on disk, |
| 4 | **IFC Patch Input IFC** | this one |
| 5 | **IFC Patch Output IFC** | Where the result goes. Not shown for recipes that only report. **Left empty, the result overwrites the input file**: always give a new name |
| 6 | **Preset** | Saved settings for this recipe |
| 7 | + and − | Save the current settings as a preset, or remove the active one |
| 8 | Recipe settings | The recipe's own arguments: here **Filepaths**, the files to merge in |
| 9 | **Execute IFCPatch** | Runs it |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-quality-control-patch"

### Debug

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-quality-control-debug-about"

Tools for finding out why something's wrong, mostly for bug reports. Most of them write to the system console (*Window › Toggle System Console* on Windows).

![Screenshot qc-09 · The debug tools](images/qc-09-debug.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | IFC file | The file to work on: the open model's path |
| 2 | **Validate IFC File** (tick) | Checks it against the IFC schema and its rules, and reports problems in the console |
| 3 | Folder | Picks another file |
| 4 | EXPRESS file | An IFC schema definition, as an `.exp` file |
| 5 | **Parse Express** and folder | Load the schema from it, for schemas Bonsai doesn't ship |
| 6 | Package name | A Python package, |
| 7 | **Pip Install** | installed into Blender's Python from PyPI |
| 8 | **Validate IFC Assets** | Checks that profiles, materials and styles have unique names, which Bonsai's libraries rely on |
| 9 | **Incrementally Reload Changes** | Reloads the file from disk, updating only what changed |
| 10 | **Print IFC File** | Prints the whole file in the console |
| 11 | **Copy Debug Information** | Copies your Bonsai and Blender versions and the file's details to the clipboard, for a bug report |
| 12 | **Manually Save Representation** | Writes the selected objects' current Blender meshes into IFC. Converting to a tessellation removes material layer and profile sets |
| 13 | **Convert To Blender File** | Removes all IFC data, leaving plain Blender objects. It can't be undone |
| 14 | Geometry library and **Test All Shapes** | Builds every shape in the file with the chosen geometry engine, and reports failures in the console |
| 15 | **Profile Import IFC** | Reloads the project and saves timing statistics, for slow files |
| 16 | **Search Active Drawing For Failing Elements** | Narrows down which element stops the active drawing from generating |
| 17 | **Toggle Detailed IfcOpenShell Logs** | Detailed geometry logs in the console. Alt-click turns them off |
| 18 | Log level and **Change Log Level** | How much Bonsai's Python code logs |
| 19 | **Restart Blender** | Restarts at once. Save first |
| 20 | **Create Shape From STEP ID** | Makes an object for the element with that number in the file |
| 21 | **Select High Polygon Meshes** | Selects objects with more faces than the number beside it |
| 22 | **Select Highest Polygon Meshes** | Selects the objects above that percentile of face counts |
| 23 | Display type and **Override Display Type** | Shows the selected objects as **Bounds**, **Wire**, **Solid** or **Textured**, to lighten a heavy scene |
| 24 | *Inspector* | A STEP ID, the number before each line of an IFC file, |
| 25 | **Inspect From STEP ID** | to look at that entity (below) |
| 26 | **Inspect From Object** | Or look at the active object's element. Greyed out with nothing selected |

![Screenshot qc-10 · A ground-floor wall, inspected](images/qc-10-debug-inspector.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | STEP ID | The entity being looked at: here 204, the wall. Once you've gone from one entity to another, a back arrow appears before it |
| 2 | **Inspect From STEP ID** | Looks up another |
| 3 | **Inspect From Object** | Looks up the active object's |
| 4 | *Direct attributes* | The entity's own attributes, as stored in the file: |
| 5 | Attributes | name and value |
| 6 | **Select GlobalId** (arrow) | Selects the element |
| 7 | **Print Object Placement** | Prints where it is in the console. Alt-click adds an empty there |
| 8 | **Inspect** (arrow) | Goes to the entity an attribute points to |
| 9 | *Inverse attributes* | Relationships that point to it: its type, container, openings, property sets and so on. Each has an arrow to go to it |
| 10 | *Inverse references* | Every entity that refers to it, as its line in the file, each with an arrow |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-quality-control-debug"

## Clash Detection

### Clash Sets

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-clash-detection-clash-sets-about"

Finds where elements clash: overlap, touch or come too close. A clash set compares two groups of elements, each read from an IFC file on disk, at the path its source names. It doesn't see unsaved changes in the model you have open, so save first, and check that each source path points at the file you mean. (*Debug › Validate IFC File* is the opposite: it checks only the model that's open.) [Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md) checks the KMU services against its structure.

![Screenshot qc-11 · No clash sets](images/qc-11-clash-sets.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Clash Set** | Adds a set |
| 2 | **Import Clash Sets** | Loads sets saved as JSON |
| 3 | **Export Clash Sets** | Saves them, to reuse or share |

![Screenshot qc-12 · Chapter 40's two sets, with the clearance check open](images/qc-12-clash-sets-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Clash Set** | Adds a set |
| 2 | Import | As above |
| 3 | Export | As above |
| 4 | Clash sets | The sets. The one highlighted is shown below |
| 5 | **Name** | Its name |
| 6 | **Remove Clash Set** (X) | Removes it |
| 7 | **Mode** | **Intersection** (elements overlap by more than a tolerance), **Collision** (they touch or overlap) or **Clearance** (they come closer than a distance) |
| 8 | **Clearance** | For **Clearance**, the distance. **Intersection** has **Tolerance** here instead, and **Collision** **Allow Touching** |
| 9 | **Check All** | Reports every clash between two elements, not just the first. Not shown for **Collision** |
| 10 | **Add Clash Source** (+) | Adds a file to group A. Group B works the same way; without a group B, group A is checked against itself |
| 11 | Source | The file. Here the federated KMU model |
| 12 | Folder | Picks it |
| 13 | Source mode | **All Elements**, or **Include** or **Exclude** the elements a filter finds |
| 14 | **Remove Clash Source** (X) | Removes the file |
| 15 | **Filter** | With **Include** or **Exclude**: the filter, as in *Project Overview › Search*. Here structural elements |
| 16 | **Create Snapshots** | Saves a viewpoint image of each clash, for BCF |
| 17 | **Export Path** | Where to save the results: `.json`, or `.bcf` to send them as issues |
| 18 | **Execute IFC Clash** | Runs every set, and loads the results of the one highlighted. Alt-click runs without saving |
| 19 | *Clashes Are Not Loaded* | Until it has run |

![Screenshot qc-13 · Six clearance clashes](images/qc-13-clash-results.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *n Clashes Found* | How many the set found |
| 2 | Unload (bin) | Clears the results from the panel. The saved file stays |
| 3 | Columns | Number, the two elements, and the type of clash |
| 4 | Clashes | Each clash. Highlighting one marks it in the viewport |
| 5 | Type | The kind of clash |
| 6 | Status | A tick to mark it dealt with. It isn't saved anywhere: it's only a reminder while you work |
| 7 | **Select Clash** | Selects the two elements |
| 8 | **Hide Clash** | Hides the clash marker |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-clash-detection-clash-sets"

### Clash Manager

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-clash-detection-clash-manager-about"

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-clash-detection-clash-manager"

#### Smart Clash Manager

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-clash-detection-clash-manager-smart-clash-manager-about"

Groups clashes that are close together, so twenty clashes along one duct are one problem, not twenty. The **Clash Manager** panel itself is only a heading.

![Screenshot qc-14 · Paths set, before grouping](images/qc-14-smart-clash-manager.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Clash results | The `.json` results file to group, |
| 2 | Folder | picked here |
| 3 | Output path | Where to save the groups |
| 4 | Folder | Picks it |
| 5 | **Smart Clash Grouping Max Distance** | How close, in metres, clashes must be to be grouped |
| 6 | **Smart Group Clashes** | Groups them, and lists the groups for the clash set highlighted in **Clash Sets** |
| 7 | **Load Smart Groups for Active Clash Set** | Loads groups saved earlier. Greyed out until a clash set is highlighted |
| 8 | Groups | Each group |
| 9 | **Select Smart Group** | Selects every element in the highlighted group |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-clash-detection-clash-manager-smart-clash-manager"

## Collaboration

### BCF Project

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-bcf-project-about"

Reads and writes BCF, the standard format for issues about a model: each issue, a *topic*, has a title, a description, viewpoints that show it, and comments. [Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md) raises the KMU building's first issues.

![Screenshot qc-15 · No BCF project open](images/qc-15-bcf-project.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **New Project** | Starts a BCF project |
| 2 | **Load Project** | Opens a `.bcf` file |
| 3 | **BCF Version** | The version for a new project: **v3.0** or **v2.1**. Use the one the other side's software reads |
| 4 | *BCF Metadata* | Its two inside panels wait for a project, |
| 5 | *BCF Comments* | both closed at first |

![Screenshot qc-16 · Chapter 40's coordination issues](images/qc-16-bcf-project-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Save Current Project** | Saves to the same file |
| 2 | **Save Project As...** | Saves to a new one |
| 3 | **Unload BCF Project** (X) | Closes the project, without saving |
| 4 | **BCF Version** | The loaded project's version, for reading only |
| 5 | **Project Name** | The project's name |
| 6 | **Author Email** | Who you are, for topics and comments you add |
| 7 | Topics | Each topic, by title |
| 8 | **Add BCF Topic** (+) | Adds one |
| 9 | **Remove BCF Topic** (−) | Removes the highlighted one |
| 10 | Edit (pencil) | Makes its fields editable (below) |
| 11 | Description | What the issue is |
| 12 | **BCF Viewpoints** | Its viewpoints: saved views of the model, with what was selected and hidden |
| 13 | **Activate BCF Viewpoint** | Shows the model as in the viewpoint |
| 14 | **Add BCF Viewpoint** (+) | Saves the current view as a new one |
| 15 | **Remove BCF Viewpoint** (X) | Removes it |
| 16 | Topic fields | **Type**, **Status**, **Priority**, **Assigned To** and **Due Date**, where set |
| 17 | *Date*, *Author* | Who made it and when. After a change: who changed it and when |

![Screenshot qc-17 · The topic, editable](images/qc-17-bcf-topic-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Done (tick) | Stops editing |
| 2 | Description | Now editable |
| 3 | Topic fields | So are the fields, each with the values the project allows |
| 4 | Clear (X) | Empties a field |
| 5 | Empty fields | Fields not set yet, such as **Stage**, show too |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-bcf-project"

#### BCF Metadata

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-bcf-project-bcf-metadata-about"

The highlighted topic's links to files, websites, labels, documents and other topics. Starts closed.

![Screenshot qc-18 · The topic's metadata](images/qc-18-bcf-metadata.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Header Files* | The model files the topic is about. Each listed file can be loaded, extracted or removed |
| 2 | **Reference** | A file to add, picked with the folder, |
| 3 | **IFC Project**, **IFC Spatial Structure Element** | with the GlobalIds of its project and of the storey or space concerned |
| 4 | **Add BCF Header File** | Adds it |
| 5 | *Reference Links* | Web links about the topic, each with a button to open it and one to remove it |
| 6 | **New Reference Link** | A link to add, |
| 7 | **Add BCF Reference Link** | added here |
| 8 | *Labels* | Labels, such as a discipline or a zone, each removable |
| 9 | **Label** | A label to add, |
| 10 | **Add BCF Label** | added here |
| 11 | *BIM Snippet* | One piece of data attached to the topic, such as an IFC fragment or an IDS: |
| 12 | **Reference**, **Type**, **Schema** | the file or link, what it is, and the schema it follows |
| 13 | **Add BCF BIM Snippet** | Attaches it. Once attached, it shows with buttons to open or extract it, and to remove it |
| 14 | *Document References* | Documents the topic refers to, such as a specification section: |
| 15 | **Referenced Document** | the file or link, |
| 16 | **Document Description** | what it is |
| 17 | **Add BCF Document Reference** | Adds it |
| 18 | *Related Topics* | Other topics in the project this one relates to, each with a button to go to it |
| 19 | **Related Topic** | The topic to relate, |
| 20 | **Add BCF Related Topic** | added here |

The add buttons stay greyed out until their fields are filled.

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-bcf-project-bcf-metadata"

#### BCF Comments

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-bcf-project-bcf-comments-about"

The discussion on the highlighted topic. Starts closed.

![Screenshot qc-19 · The architect's question](images/qc-19-bcf-comments.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Comment Text Width** | How many characters to a line, for wrapping comments in the panel |
| 2 | Comment | Who wrote it, and when |
| 3 | **Activate BCF Viewpoint** | Shows the viewpoint the comment refers to, when it has one |
| 4 | Edit (pencil) | Edits the comment |
| 5 | **Remove BCF Comment** (X) | Removes it |
| 6 | Text | The comment, wrapped to the width at 1 |
| 7 | **Comment** | A new comment, |
| 8 | **Has Related Viewpoint** | tied to the topic's active viewpoint, |
| 9 | **Add BCF Comment** | added as **Author Email**. Greyed out until there's text |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-bcf-project-bcf-comments"

### Spreadsheet Import/Export

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-spreadsheet-importexport-about"

Exports element data as a spreadsheet, and imports changes made to it back into the model. [Chapter 33](../part-5-documentation/33-schedules.md) uses it for schedules, and [Chapter 34](../part-6-model-to-site/34-quantity-takeoff.md) for quantities.

![Screenshot qc-20 · Before choosing anything](images/qc-20-spreadsheet.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Load from Memory** | Uses the open model. Off, an **IFC File** field appears |
| 2 | **Load CSV Settings** | Loads a set of columns and settings saved as JSON |
| 3 | **Save CSV Settings** | Saves them, for reuse |
| 4 | Settings (gear) | Shows the output settings (below) |
| 5 | *Saved Searches* | Which elements to export: a saved search, |
| 6 | Search buttons | loaded, saved or cleared here, |
| 7 | **Add Search Group** | or filters added here, as in *Project Overview › Search*. The funnel shows the filter list |
| 8 | Filter list | Shows the filters |
| 9 | **Select** | Selects the elements the filters find, to check them |
| 10 | **Add CSV Attribute** | Adds a column |
| 11 | Column options | Show sorting, grouping, a summary row and formatting for each column (below) |
| 12 | **Open Web UI** | Exports, in the chosen format. With **web**, it opens the data in your browser, where you can edit it |
| 13 | **Import to IFC** | Reads a spreadsheet back, and changes the model where its values differ. With **Load from Memory** off, it writes straight into the IFC file on disk, with no undo: work on a copy |

![Screenshot qc-21 · The output settings](images/qc-21-spreadsheet-settings.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Settings (gear) | On |
| 2 | **Output format** | **csv**, **xlsx**, **ods** or **web**. With **csv**, a delimiter setting appears |
| 3 | **Generate SVG** | Also writes the table as an SVG, to place on a sheet |
| 4 | **Preserve Existing** | Updates an existing spreadsheet instead of replacing it, keeping its formatting. For `.xlsx`, rows beyond a shorter new export are left behind |
| 5 | **Include GlobalId** | Adds each element's GlobalId as the first column. **Import to IFC** needs it to match rows to elements |
| 6 | **Null Value** | What to write for a value that isn't set |
| 7 | **Empty String Value** | For empty text |
| 8 | **True Value** | For true |
| 9 | **False Value** | For false |
| 10 | **Concat Value** | What goes between values joined into one cell |

![Screenshot qc-22 · Chapter 33's room schedule, loaded](images/qc-22-spreadsheet-schedule.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Filter | The settings' filter: the class, |
| 2 | Value | here `IfcSpace` |
| 3 | Column options | All four on |
| 4 | Column | What to export, as a query: an attribute (`Name`), a property (`Qto_SpaceBaseQuantities.NetFloorArea`) or a relation (`storey.Name`) |
| 5 | Header | The column heading |
| 6 | Sort | **Ascending**, **Descending** or **None** |
| 7 | Group | Rows with the same value are grouped. With **Sum**, **Average**, **Min** or **Max** this column is worked out for the group; **Concatenation** joins the values, and **Varies** shows a word when they differ |
| 8 | Summary | A total row: **Sum**, **Average**, **Min** or **Max** |
| 9 | Formatting | How to write the value: `{{value}}` as it is, or a formula such as `round({{value}}, 0.1)` |
| 10 | Arrows | Move the column |
| 11 | Remove (X) | Removes it |
| 12 | **Export IFC to ODS** | Writes the schedule, in the format chosen in the settings |
| 13 | **Import to IFC** | As above |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-spreadsheet-importexport"

### CityJSON

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-cityjson-about"

Converts a CityJSON file, a city model such as surrounding buildings, into IFC.

![Screenshot qc-23 · The converter](images/qc-23-cityjson.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **CityJSON Input** | The file to convert, |
| 2 | Folder | picked here |
| 3 | **Find LODs in CityJSON File** | Reads which levels of detail it has |
| 4 | **IFC Output** | Where to save the IFC |
| 5 | Folder | Picks it |
| 6 | **Identifier** | The CityJSON attribute to name the IFC elements by, such as `name`. Empty, each is named with its city object's ID |
| 7 | **Should Split LOD** | Puts each level of detail in its own representation |
| 8 | **Load After Converting** | Opens the IFC when it's done |
| 9 | **LOD** | Which level of detail to convert, once found. Greyed out until then |
| 10 | **Convert CityJSON to IFC** | Converts |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-cityjson"

### Web UI

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-web-ui-about"

Connects Bonsai to a web interface in your browser, through a local server.

![Screenshot qc-24 · Not running](images/qc-24-web-ui.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Websocket server Port** | The port to use |
| 2 | **Connect/Start websocket server** | Starts the server, or connects to one already running. With port 0, a free port is picked. Then the panel shows the port, and buttons to stop the server or disconnect |
| 3 | **Open Web Browser** | Opens the web interface |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-collaboration-web-ui"

## Sandbox

### Temporary Section Cutaways

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-temporary-section-cutaways-about"

Cuts the view, not the model: everything below a plane is hidden, for a quick look inside.

![Screenshot qc-25 · The settings](images/qc-25-temporary-section-cutaways.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Section Selected Objects** | Cuts only the selected objects, not everything |
| 2 | **Cutaway Colour** | The colour of the cut faces |
| 3 | **Line Decorator Width** | The width of the cut line |
| 4 | **Add Temporary Section Cutaway** | Adds an empty as the plane: everything below its local Z axis is hidden. Move and rotate it to move the cut |
| 5 | **Remove Temporary Section Cutaway** | Removes the selected cutaway. Greyed out unless one is selected |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-temporary-section-cutaways"

### Section Cutaways With Cappings

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-section-cutaways-with-cappings-about"

Cuts selected objects with clipping planes, closing the cut faces, for presentation views.

![Screenshot qc-26 · No clipping planes yet](images/qc-26-section-cutaways-with-cappings.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Cut** | Cuts the selected objects with the planes, and caps the cuts |
| 2 | **Revert Cut** | Puts the objects back as they were |
| 3 | *Clipping Planes* | The planes: |
| 4 | **Save Clipping Planes** | Saves them to a file, |
| 5 | **Load Clipping Planes** | loads them, |
| 6 | **Create Clipping Plane** (+) | or adds one, placed by clicking in the viewport |
| 7 | List | Each plane. Highlighting one shows its location and rotation below |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-section-cutaways-with-cappings"

### Miscellaneous

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-miscellaneous-about"

Assorted tools that don't have a home yet. Most are greyed out until the right objects are selected.

![Screenshot qc-27 · Nothing selected](images/qc-27-miscellaneous.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Colour | A colour, |
| 2 | **Set Override Colour** | shown on the selected objects in the viewport. It isn't saved to IFC |
| 3 | **Snap Spaces Together** | Moves facing faces of the selected spaces to meet halfway, closing gaps up to 0.5 m |
| 4 | Storeys | How many storeys, for the next button |
| 5 | **Resize To Storey** | Moves the selected objects to their storey's elevation and stretches them to the storey's height, or several storeys' |
| 6 | **Split Along Edge** | Splits the selected objects where the active object cuts them. The cutter can be a plain Blender plane |
| 7 | **Bisect At Faces** | The same, by bisecting the mesh |
| 8 | **Get Connected System Elements** | Selects everything connected to the selected element in its system |
| 9 | **Draw System Arrows** | Draws the flow direction of the selected system elements |
| 10 | **Clean Wireframes** | Adds Blender's Edge Split modifier to the selected meshes (or all, with nothing selected), for cleaner edges in the viewport. It isn't saved to IFC |
| 11 | **Set MEP segment Material Profile** | Gives a duct or pipe that's a plain mesh a material profile and an axis, so it becomes a parametric segment |
| 12 | **Start Sketching** | Sketches a new outline for the selected extruded element, such as a slab, |
| 13 | Apply | applies the sketch, |
| 14 | Cancel | or cancels it |
| 15 | **Import Plot Coordinates** | Draws a site boundary from a CSV of coordinates |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-miscellaneous"

### Quick Favorites Manager

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-quick-favorites-manager-about"

Blender can't edit its **Quick Favorites** menu (++q++) itself. This panel lets you set up operators with the settings and labels you want, then add them to the menu.

![Screenshot qc-28 · One item, expanded](images/qc-28-quick-favorites-manager.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Quick Favorites* | The list, |
| 2 | **Add Quick Favorites Item** (+) | with a button to add an item, |
| 3 | **Import Quick Favorites** | one to bring in what's already in Blender's Quick Favorites, with its settings, |
| 4 | Description | and one that explains how the manager works |
| 5 | Item button | Each item as a button, with its settings. Click to run it; right-click and choose **Add to Quick Favorites** to put it in the menu |
| 6 | Item | Expand it, and its label: the name it gets in the menu |
| 7 | Remove (X) | Removes it. Arrows to reorder appear with more than one item |
| 8 | Operator | Which operator it runs: type to search, |
| 9 | **Confirm Operator** | then confirm |
| 10 | *Properties* | The operator's settings: |
| 11 | Setting | each with a value, |
| 12 | Active | and a switch: only active settings are passed when the item runs |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-quick-favorites-manager"

### cove.tool

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-covetool-about"

Sends the model to cove.tool, an online energy and daylight analysis service. You need a cove.tool account.

![Screenshot qc-29 · Signed out](images/qc-29-cove-tool.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Username** | Your cove.tool account, |
| 2 | **Password** | and password |
| 3 | **Login to cove.tool** | Signs in. Then the panel shows **Run Analysis**, and the settings for a quicker **Run Simple Analysis** |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-covetool"

### Augin

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-augin-about"

Uploads the model to Augin, for viewing in augmented reality on a phone or tablet. You need an Augin account.

![Screenshot qc-30 · Signed out](images/qc-30-augin.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Username** | Your Augin account, |
| 2 | **Password** | and password |
| 3 | **Login to Augin** | Signs in. Then the panel asks for a project name and has **Create New Augin Model**, which uploads the saved IFC file |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-augin"

### Clip Box

--8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-clip-box-about"

Hides everything outside a box in the viewport, with the cut faces filled: a quick way to look into one room or one floor.

![Screenshot qc-31 · No clip box yet](images/qc-31-clip-box.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Enable Clipping** | Turns clipping on, using the active box |
| 2 | **Show Caps** | Fills the cut faces of IFC elements. On by default; turn it off for speed in a heavy model |
| 3 | Settings (gear) | Whether to clip only IFC elements, whether to clip linked models too, and whether to show handles for dragging the box's faces |
| 4 | Info | How the face handles work |
| 5 | **Add Clip Box** | Adds a box at the 3D cursor |
| 6 | From source | Adds one fitted to a spatial element, a class, type, material, profile, drawing, status, system, group or zone |
| 7 | Clip boxes | Each box |
| 8 | *No active clip box* | Until there's one |

![Screenshot qc-32 · A 20 m box at the origin, clipping on](images/qc-32-clip-box-active.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Enable Clipping** | On |
| 2 | Box | The active box. Clipping uses the one highlighted |
| 3 | Duplicate | Copies it |
| 4 | Remove (X) | Removes it |
| 5 | Hint | Move, rotate and resize the box like any object: ++g++, ++r++, ++s++ |
| 6 | **Location** | Or type its centre, |
| 7 | **Euler Rotation** | its rotation, |
| 8 | **Scale** | and its size: the scale is half the box's width, depth and height, so 10 makes a 20 m box |

??? info "Buttons and settings"

    --8<-- "reference/quality-and-coordination.md:quality-and-coordination-sandbox-clip-box"


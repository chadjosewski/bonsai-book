---
shots:
- id: dd-01
  file: images/dd-01-drawings-and-documents-tab.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sheets', 'BIM_PT_tab_drawings', 'BIM_PT_tab_schedules', 'BIM_PT_tab_references'], ['BIM_PT_tab_drawings', 'BIM_PT_tab_references', 'BIM_PT_tab_schedules', 'BIM_PT_tab_sheets'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.pscroll(-3000)
- id: dd-02
  file: images/dd-02-sheets.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sheets'], ['BIM_PT_sheets', 'BIM_PT_tab_sheets'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_sheets'])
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
- id: dd-03
  file: images/dd-03-sheets-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sheets'], ['BIM_PT_sheets', 'BIM_PT_tab_sheets'], [])
    dp = tool.Drawing.get_document_props()
    C.op("load_sheets")
    s = next(x for x in tool.Ifc.get().by_type("IfcDocumentInformation") if x.Scope == "SHEET" and x.Identification == "A-201")
    C.op("expand_sheet", sheet=s.id())
    i = next(i for i, x in enumerate(dp.sheets) if x.ifc_definition_id == s.id())
    dp.active_sheet_index = i
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_sheets'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_sheets")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 135
      r: 20
    - badge: '2'
      at:
      - 1078
      - 91
      r: 20
    - badge: '3'
      at:
      - 1200
      - 135
      r: 20
    - badge: '4'
      at:
      - 70
      - 250
      r: 20
    - badge: '5'
      at:
      - 134
      - 250
      r: 20
    - badge: '6'
      at:
      - 194
      - 250
      r: 20
    - badge: '7'
      at:
      - 658
      - 250
      r: 20
    - badge: '8'
      at:
      - 722
      - 250
      r: 20
    - badge: '9'
      at:
      - 779
      - 250
      r: 20
    - badge: '10'
      at:
      - 838
      - 250
      r: 20
    - badge: '11'
      at:
      - 896
      - 250
      r: 20
    - badge: '12'
      at:
      - 954
      - 250
      r: 20
    - badge: '13'
      at:
      - 1018
      - 250
      r: 20
    - badge: '14'
      at:
      - 1078
      - 250
      r: 20
    - badge: '15'
      at:
      - 1137
      - 250
      r: 20
    - badge: '16'
      at:
      - 20
      - 400
      r: 20
- id: dd-04
  file: images/dd-04-sheets-drawing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_sheets'], ['BIM_PT_sheets', 'BIM_PT_tab_sheets'], [])
    dp = tool.Drawing.get_document_props()
    C.op("load_sheets")
    s = next(x for x in tool.Ifc.get().by_type("IfcDocumentInformation") if x.Scope == "SHEET" and x.Identification == "A-201")
    C.op("expand_sheet", sheet=s.id())
    i = next(i for i, x in enumerate(dp.sheets) if x.ifc_definition_id == s.id())
    dp.active_sheet_index = next(j for j, x in enumerate(dp.sheets) if j > i and x.reference_type == "DRAWING")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_sheets'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_sheets")
  annotate:
    items:
    - badge: '1'
      at:
      - 70
      - 250
      r: 20
    - badge: '2'
      at:
      - 658
      - 250
      r: 20
- id: dd-05
  file: images/dd-05-drawings.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_drawings'], ['BIM_PT_drawings', 'BIM_PT_tab_drawings'], [])
    o = C.obj("IfcWall"); C.select(o)
    bpy.context.scene.camera = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_drawings'])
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
- id: dd-06
  file: images/dd-06-drawings-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_drawings'], ['BIM_PT_drawings', 'BIM_PT_tab_drawings'], [])
    dp = tool.Drawing.get_document_props()
    C.op("load_drawings")
    C.op("toggle_target_view", target_view="PLAN_VIEW", toggle_all=True, option="EXPAND")
    dp.active_drawing_index = next(i for i, x in enumerate(dp.drawings) if x.is_drawing and x.name == "GROUND FLOOR PLAN")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_drawings'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_drawings")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 135
      r: 20
    - badge: '2'
      at:
      - 614
      - 91
      r: 20
    - badge: '3'
      at:
      - 1078
      - 91
      r: 20
    - badge: '4'
      at:
      - 1200
      - 135
      r: 20
    - badge: '5'
      at:
      - 70
      - 250
      r: 20
    - badge: '6'
      at:
      - 134
      - 250
      r: 20
    - badge: '7'
      at:
      - 838
      - 250
      r: 20
    - badge: '8'
      at:
      - 903
      - 250
      r: 20
    - badge: '9'
      at:
      - 962
      - 250
      r: 20
    - badge: '10'
      at:
      - 1018
      - 250
      r: 20
    - badge: '11'
      at:
      - 1078
      - 250
      r: 20
    - badge: '12'
      at:
      - 1137
      - 250
      r: 20
    - badge: '13'
      at:
      - 20
      - 395
      r: 20
    - badge: '14'
      at:
      - 20
      - 465
      r: 20
    - badge: '15'
      at:
      - 1010
      - 465
      r: 20
    - badge: '16'
      at:
      - 20
      - 725
      r: 20
- id: dd-07
  file: images/dd-07-active-drawing-none.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_drawings'], ['BIM_PT_camera', 'BIM_PT_tab_drawings'], ['BIM_PT_drawing_underlay', 'BIM_PT_element_filters'])
    o = C.obj("IfcWall"); C.select(o)
    bpy.context.scene.camera = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_camera'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 208
      r: 20
- id: dd-08
  file: images/dd-08-active-drawing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_drawings'], ['BIM_PT_camera', 'BIM_PT_tab_drawings'], ['BIM_PT_drawing_underlay', 'BIM_PT_element_filters'])
    d = next(a for a in tool.Ifc.get().by_type("IfcAnnotation") if a.ObjectType == "DRAWING" and a.Name == "GROUND FLOOR PLAN")
    if not (bpy.context.scene.camera and tool.Ifc.get_entity(bpy.context.scene.camera) == d):
        C.op("activate_drawing", drawing=d.id())
    cam = bpy.context.scene.camera; cp = tool.Drawing.get_camera_props(cam)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_camera'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 267
      r: 20
    - badge: '2'
      at:
      - 1083
      - 163
      r: 20
    - badge: '3'
      at:
      - 20
      - 383
      r: 20
    - badge: '4'
      at:
      - 20
      - 453
      r: 20
    - badge: '5'
      at:
      - 20
      - 612
      r: 20
    - badge: '6'
      at:
      - 20
      - 684
      r: 20
    - badge: '7'
      at:
      - 20
      - 756
      r: 20
    - badge: '8'
      at:
      - 20
      - 828
      r: 20
    - badge: '9'
      at:
      - 20
      - 900
      r: 20
    - badge: '10'
      at:
      - 20
      - 972
      r: 20
    - badge: '11'
      at:
      - 20
      - 1080
      r: 20
    - badge: '12'
      at:
      - 20
      - 1188
      r: 20
    - badge: '13'
      at:
      - 20
      - 1260
      r: 20
    - badge: '14'
      at:
      - 1200
      - 1260
      r: 20
- id: dd-09
  file: images/dd-09-active-drawing-options.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_drawings'], ['BIM_PT_camera', 'BIM_PT_tab_drawings'], ['BIM_PT_drawing_underlay', 'BIM_PT_element_filters'])
    d = next(a for a in tool.Ifc.get().by_type("IfcAnnotation") if a.ObjectType == "DRAWING" and a.Name == "GROUND FLOOR PLAN")
    if not (bpy.context.scene.camera and tool.Ifc.get_entity(bpy.context.scene.camera) == d):
        C.op("activate_drawing", drawing=d.id())
    cam = bpy.context.scene.camera; cp = tool.Drawing.get_camera_props(cam)
    cp.update_props = False
    cp.has_underlay = True; cp.use_edge_classification = True
    cp.update_props = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_camera'])
    C.pscroll(-3000)
  teardown: |
    cp = tool.Drawing.get_camera_props(bpy.context.scene.camera)
    cp.update_props = False
    cp.has_underlay = False; cp.use_edge_classification = False
    cp.update_props = True
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 1044
      r: 20
    - badge: '2'
      at:
      - 20
      - 1116
      r: 20
    - badge: '3'
      at:
      - 20
      - 1188
      r: 20
    - badge: '4'
      at:
      - 20
      - 1546
      r: 20
- id: dd-10
  file: images/dd-10-element-filters.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_drawings'], ['BIM_PT_element_filters', 'BIM_PT_tab_drawings'], ['BIM_PT_drawing_underlay'])
    d = next(a for a in tool.Ifc.get().by_type("IfcAnnotation") if a.ObjectType == "DRAWING" and a.Name == "GROUND FLOOR PLAN")
    if not (bpy.context.scene.camera and tool.Ifc.get_entity(bpy.context.scene.camera) == d):
        C.op("activate_drawing", drawing=d.id())
    cam = bpy.context.scene.camera; cp = tool.Drawing.get_camera_props(cam)
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_camera_cap"):
            c.draw = lambda self, context: None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_element_filters'])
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
      - 1200
      - 279
      r: 20
    - badge: '3'
      at:
      - 20
      - 352
      r: 20
    - badge: '4'
      at:
      - 1083
      - 308
      r: 20
    - badge: '5'
      at:
      - 1200
      - 352
      r: 20
- id: dd-11
  file: images/dd-11-element-filters-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_drawings'], ['BIM_PT_element_filters', 'BIM_PT_tab_drawings'], ['BIM_PT_drawing_underlay'])
    d = next(a for a in tool.Ifc.get().by_type("IfcAnnotation") if a.ObjectType == "DRAWING" and a.Name == "GROUND FLOOR PLAN")
    if not (bpy.context.scene.camera and tool.Ifc.get_entity(bpy.context.scene.camera) == d):
        C.op("activate_drawing", drawing=d.id())
    cam = bpy.context.scene.camera; cp = tool.Drawing.get_camera_props(cam)
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_camera_cap"):
            c.draw = lambda self, context: None
    C.op("enable_editing_element_filter", filter_mode="INCLUDE")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_element_filters'])
    C.pscroll(-3000)
  teardown: |
    C.op("enable_editing_element_filter", filter_mode="NONE")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 281
      r: 20
    - badge: '2'
      at:
      - 963
      - 237
      r: 20
    - badge: '3'
      at:
      - 1022
      - 237
      r: 20
    - badge: '4'
      at:
      - 1078
      - 237
      r: 20
    - badge: '5'
      at:
      - 1200
      - 281
      r: 20
    - badge: '6'
      at:
      - 20
      - 353
      r: 20
    - badge: '7'
      at:
      - 1200
      - 353
      r: 20
    - badge: '8'
      at:
      - 20
      - 425
      r: 20
    - badge: '9'
      at:
      - 1200
      - 425
      r: 20
- id: dd-12
  file: images/dd-12-drawing-underlay.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_drawings'], ['BIM_PT_drawing_underlay', 'BIM_PT_tab_drawings'], ['BIM_PT_element_filters'])
    d = next(a for a in tool.Ifc.get().by_type("IfcAnnotation") if a.ObjectType == "DRAWING" and a.Name == "GROUND FLOOR PLAN")
    if not (bpy.context.scene.camera and tool.Ifc.get_entity(bpy.context.scene.camera) == d):
        C.op("activate_drawing", drawing=d.id())
    cam = bpy.context.scene.camera; cp = tool.Drawing.get_camera_props(cam)
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_camera_cap"):
            c.draw = lambda self, context: None
    C.op("reload_drawing_styles")
    cp.active_drawing_style_index = 0
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_drawing_underlay'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 281
      r: 20
    - badge: '2'
      at:
      - 1022
      - 237
      r: 20
    - badge: '3'
      at:
      - 1078
      - 237
      r: 20
    - badge: '4'
      at:
      - 1200
      - 281
      r: 20
    - badge: '5'
      at:
      - 20
      - 420
      r: 20
    - badge: '6'
      at:
      - 20
      - 713
      r: 20
    - badge: '7'
      at:
      - 20
      - 785
      r: 20
    - badge: '8'
      at:
      - 20
      - 857
      r: 20
    - badge: '9'
      at:
      - 1200
      - 857
      r: 20
- id: dd-13
  file: images/dd-13-schedules.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_schedules'], ['BIM_PT_schedules', 'BIM_PT_tab_schedules'], [])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_schedules'])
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
- id: dd-14
  file: images/dd-14-schedules-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_schedules'], ['BIM_PT_schedules', 'BIM_PT_tab_schedules'], [])
    o = C.obj("IfcWall"); C.select(o)
    C.op("load_schedules")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_schedules'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_schedules")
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
      - 1023
      - 250
      r: 20
    - badge: '4'
      at:
      - 1081
      - 250
      r: 20
    - badge: '5'
      at:
      - 1140
      - 250
      r: 20
    - badge: '6'
      at:
      - 20
      - 330
      r: 20
- id: dd-15
  file: images/dd-15-references.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_references'], ['BIM_PT_references', 'BIM_PT_tab_references'], [])
    import bonsai.core.drawing as core
    if not [d for d in tool.Ifc.get().by_type("IfcDocumentInformation") if d.Scope == "REFERENCE"]:
        core.add_document(tool.Ifc, tool.Drawing, "REFERENCE", uri="references/site-survey.svg")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_references'])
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
- id: dd-16
  file: images/dd-16-references-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("DRAWINGS")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_references'], ['BIM_PT_references', 'BIM_PT_tab_references'], [])
    import bonsai.core.drawing as core
    if not [d for d in tool.Ifc.get().by_type("IfcDocumentInformation") if d.Scope == "REFERENCE"]:
        core.add_document(tool.Ifc, tool.Drawing, "REFERENCE", uri="references/site-survey.svg")
    C.op("load_references")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_references'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_references")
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
      - 1083
      - 250
      r: 20
    - badge: '4'
      at:
      - 1140
      - 250
      r: 20
    - badge: '5'
      at:
      - 20
      - 330
      r: 20
---

<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-09.
Using a newer release? Panels move between versions; see [This edition](../about/edition.md).
</div>

# Drawings and Documents

The **Drawings and Documents** tab is where the model becomes paper: the drawing views cut through it, the sheets those views are placed on, the schedules that go on sheets with them, and outside SVG files used as references. This page covers every panel on the tab, in every state each panel can be in, with every button, field and list. [Part 5](../part-5-documentation/index.md) shows how to use them together, from the first plan to a printed set.

To open the tab, click its icon (a sheet of paper, fourth in the row) at the top of the Properties editor, or pick **Drawings and Documents** from the drop-down under the icons.

![Screenshot dd-01 · The tab, before any list is loaded](images/dd-01-drawings-and-documents-tab.png){ width="610" }

The tab has four groups of panels:

- **Sheets**: the project's sheets and what's placed on each.
- **Drawings**: the drawing views, and the settings of the one that's active.
- **Schedules**: spreadsheets added to the project, to place on sheets.
- **References**: outside SVG files added to the project, to place on sheets.

Unlike most of Bonsai, these panels don't depend on what's selected. They do depend on the project having been saved: drawings, sheets and schedules are files kept in folders next to the `.ifc` file, so until it's saved each panel shows only *Project Not Yet Saved*. Each list starts closed, as a count with a **Load** button (import arrow), because reading every document can take a moment on a large project.

## Sheets

![Screenshot dd-02 · Before loading](images/dd-02-sheets.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Sheets Found* | How many sheets the project has |
| 2 | **Load Sheets** (import arrow) | Opens the list (below). If a sheet's layout file is missing from disk, Bonsai warns you as it loads |

![Screenshot dd-03 · The sheets, with A-201 opened to show what's on it](images/dd-03-sheets-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Titleblock | The titleblock the next new sheet gets. The list has Bonsai's own **A1**, **A2** and **A3**, plus any SVG in the project's titleblocks folder |
| 2 | **Add Sheet** (+) | Adds a sheet with that titleblock, and creates its layout file |
| 3 | Close (X) | Closes the list |
| 4 | **Remove Sheet** (X) | Deletes the highlighted sheet and its layout file. With a drawing or schedule highlighted instead, it becomes **Remove Drawing From Sheet** |
| 5 | **Duplicate Sheet** | Copies the highlighted sheet, with everything on it |
| 6 | **Open Documentation Web UI** (globe) | Opens the documentation page of Bonsai's web UI in your browser, connecting to it first if needed |
| 7 | **Activate Drawing** (camera) | Available when a drawing on the sheet is highlighted: makes it the active drawing, as in the [Drawings](#drawings) list |
| 8 | **Edit Sheet / Drawing** (pencil) | Opens a dialog to change the highlighted row: a sheet's number and name, the number a drawing or schedule carries on the sheet, or which titleblock the sheet uses |
| 9 | **Add Selected Drawing To Sheet** | Places the drawing highlighted in the [Drawings](#drawings) list on this sheet |
| 10 | **Add Schedule To Sheet** | Places the schedule highlighted in the [Schedules](#schedules) list |
| 11 | **Add Reference To Sheet** | Places the reference highlighted in the [References](#references) list |
| 12 | **Open Sheet Layout** | Opens the sheet's layout SVG, the file you arrange things in, in your default SVG program (or the layout command set in the Bonsai preferences) |
| 13 | **Select All Sheets** (tick) | Ticks every sheet. ++shift++-click unticks them all |
| 14 | **Create Sheets** (printer) | Builds the finished sheet from its layout and opens it. If the preferences set PDF and DXF commands, it makes those too. ++shift++-click builds every ticked sheet without opening them; add ++ctrl++ to open each as it's made |
| 15 | **Open Sheet** (eye) | Opens the last finished sheet. ++shift++-click opens every ticked sheet |
| 16 | Sheet list | Each sheet, as number and name, with a tick box for the batch buttons. Click the triangle to show what's on a sheet: its titleblock (numbered *X*), then each drawing, schedule and reference, numbered as they appear on the sheet. ++shift++-click the triangle to open every sheet |

![Screenshot dd-04 · A drawing on the sheet highlighted](images/dd-04-sheets-drawing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Remove Drawing From Sheet** (X) | Takes the highlighted drawing off the sheet. The drawing itself stays in the project |
| 2 | **Activate Drawing** (camera) | Makes the drawing active, ready to edit, without hunting for it in the Drawings list |

[Chapter 32](../part-5-documentation/32-sheets-and-titleblocks.md) builds a set of sheets and explains the layout and finished files.

### Sheets

--8<-- "reference/drawings-and-documents.md:drawings-and-documents-sheets-sheets-about"

??? info "Buttons and settings"

    --8<-- "reference/drawings-and-documents.md:drawings-and-documents-sheets-sheets"

## Drawings

### Drawings

--8<-- "reference/drawings-and-documents.md:drawings-and-documents-drawings-drawings-about"

![Screenshot dd-05 · Before loading](images/dd-05-drawings.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Drawings Found* | How many drawing views the project has |
| 2 | **Load Drawings** (import arrow) | Opens the list (below) |

![Screenshot dd-06 · The drawings, grouped by kind, with the ground floor plan highlighted](images/dd-06-drawings-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Target view | The kind of drawing **Add Drawing** makes: **Plan**, **Reflected Plan** (a ceiling plan), **Elevation**, **Section** or **Model** (a 3D view) |
| 2 | Location hint | Where the new drawing's camera goes. For a plan, **Origin** or a storey, which sets its height. For an elevation or section, **North**, **South**, **East** or **West**, which sets the direction it looks in. For a model view, **Orthographic** or **Perspective** |
| 3 | **Add Drawing** (+) | Adds a drawing of that kind. A plan, elevation or section starts at the 3D cursor; a model view takes the viewport's current view |
| 4 | Close (X) | Closes the list |
| 5 | **Remove Drawing** (X) | Deletes the highlighted drawing with its camera, its annotations and its SVG file. ++shift++-click removes every ticked drawing |
| 6 | **Duplicate Drawing** | Copies the highlighted drawing. A dialog asks whether to copy its annotations too (off by default) |
| 7 | **Activate Model** | Leaves the drawing: shows all the model again and hides the annotations |
| 8 | **Copy Annotation To Drawing** | Copies the selected annotations to another drawing you pick, placed in its view plane. The copies are separate from the originals. Needs annotations selected |
| 9 | **Select All Drawings** (tick) | Ticks every drawing in view. ++shift++-click unticks them all |
| 10 | **Create Drawing** | Generates the drawing's SVG file from the model and opens it. Needs an active drawing |
| 11 | **Convert SVG to DXF** | Makes a DXF from the drawing's SVG, for CAD users. ++shift++-click converts every ticked drawing |
| 12 | **Open Drawing** (eye) | Opens the drawing's last generated SVG. ++shift++-click opens every ticked drawing |
| 13 | Kind row | Drawings are grouped by kind, with a count. Click the triangle or the name to open or close the group (++shift++-click for all groups); the tick box ticks every drawing in it |
| 14 | Drawing | A drawing, with a tick box for the batch buttons. Double-click the name to rename it |
| 15 | **Activate Drawing** (camera) | Makes this drawing active: the viewport looks through its camera, shows only what the drawing shows, and loads its annotations. A filled camera marks the one that's active. Hover for the ++alt++, ++shift++ and ++ctrl++ variations, such as keeping the viewport where it is |
| 16 | **Show Only Drawings on Sheets** | Hides drawings that aren't on any sheet, and groups that would be empty |

[Chapter 29](../part-5-documentation/29-drawings-and-views/index.md) makes each kind of drawing and generates it.

??? info "Buttons and settings"

    --8<-- "reference/drawings-and-documents.md:drawings-and-documents-drawings-drawings"

### Active Drawing

--8<-- "reference/drawings-and-documents.md:drawings-and-documents-drawings-active-drawing-about"

The settings of the active drawing: the one the viewport is looking through. Most are saved with the drawing, in its `EPset_Drawing` property set, so each drawing keeps its own. The cache switches and **Draw Linked Projects** are the exception: they apply to every drawing.

![Screenshot dd-07 · With no drawing active](images/dd-07-active-drawing-none.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *No Active Drawing* | Nothing is active. Activate a drawing with its camera button in the list above. If the scene's camera isn't one of Bonsai's drawing cameras, the panel says *This is not a BIM camera* instead |

![Screenshot dd-08 · The ground floor plan, active](images/dd-08-active-drawing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Underlay**, **Linework**, **Annotation** | The three layers **Create Drawing** puts in the SVG. **Underlay** is a rendered image of the view, as a background; it's off by default and slow. **Linework** is the cut and projected lines of the model. **Annotation** is the drawing's dimensions, text, tags and other annotations |
| 2 | Cache (circular arrows) | For each layer: reuse the file made last time, if it exists, instead of generating that layer again. Saves time when only another layer has changed. Applies to all drawings |
| 3 | **Draw Linked Projects** | Includes linked IFC projects in the drawings. Applies to all drawings |
| 4 | **Linked Projects to Draw** | Each loaded linked project, with a tick to leave it in or out. *No IFC projects linked and loaded* when there are none; [Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md) links them |
| 5 | **Target View** | The kind of drawing: plan, reflected plan, elevation, section or model view. For a model view, **Camera Type** appears below it: orthographic or perspective, and for perspective the camera's **Shift X/Y** |
| 6 | **Linework Mode** | How the lines are made: **OpenCASCADE**, slower and more accurate, with fills; or **Freestyle**, Blender's line renderer, faster and less accurate, with no fills |
| 7 | **Generate Material Layers** | Draws the lines between the layers of a layered wall or slab where it's cut |
| 8 | **Fill Mode** | OpenCASCADE only: fills areas seen in projection, not just cut ones. **None**, **Shapely** (recommended) or **SVGFill** (experimental) |
| 9 | **Cut Mode** | OpenCASCADE only: how the model is cut. **Bisect** is faster and copes better with bad geometry; **OpenCASCADE** is more technically correct |
| 10 | **Use Edge Classification** | Sorts projection lines by the angle between faces, so each kind can be styled and some left out (below) |
| 11 | **Width**, **Height** | The area the drawing covers, in model units |
| 12 | **Depth** | How far the drawing sees past the cut: the camera's clipping distance |
| 13 | **Scale** | The drawing's scale, from 1:1 to 1:5000 or in imperial scales. **Custom** shows two fields for your own ratio |
| 14 | **Is NTS** | Marks the drawing *not to scale*: its title on the sheet says NTS instead of a scale |

![Screenshot dd-09 · With the underlay and edge classification on](images/dd-09-active-drawing-options.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Render Creases**, **Valley Angle Minimum** | Draws concave edges (an inside corner) whose faces turn by more than the angle (12° by default) |
| 2 | **Render Sharp**, **Ridge Angle Minimum** | Draws convex edges (an outside corner) whose faces turn by more than the angle (45° by default) |
| 3 | **Render Flush** | Draws edges between faces that turn by less than either angle, such as the seams of a curved surface. Off by default |
| 4 | **DPI** | With **Underlay** on: the resolution of the rendered image. When the image would be over 50 megapixels with the Eevee render engine, a warning box appears here: the render may crash if the graphics card runs out of memory |

[Chapter 29](../part-5-documentation/29-drawings-and-views/index.md#active-drawing) sets these for a plan; [Chapter 31](../part-5-documentation/31-drawing-styles.md#epset_drawing-in-full) lists every `EPset_Drawing` property they write.

??? info "Buttons and settings"

    --8<-- "reference/drawings-and-documents.md:drawings-and-documents-drawings-active-drawing"

### Element Filters

--8<-- "reference/drawings-and-documents.md:drawings-and-documents-drawings-active-drawing-element-filters-about"

Which elements the active drawing shows. With no filters, a drawing shows everything its camera sees. Starts closed.

![Screenshot dd-10 · No include filter, and an exclude filter](images/dd-10-element-filters.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Include Filter* | Whether the drawing has one: *No Include Filter Found* if not. With one, the drawing shows only the elements it finds |
| 2 | Add (+) or edit (pencil) | Opens the include filter for editing (below) |
| 3 | *Exclude Filter* | Whether the drawing has one. Elements it finds are left out of the drawing |
| 4 | **Exclude Annotation** (−) | Leaves the selected automatic annotations out of this drawing: the grid lines, level marks and section and elevation marks that Bonsai adds by itself |
| 5 | Add (+) or edit (pencil) | Opens the exclude filter for editing |

![Screenshot dd-11 · Editing the include filter](images/dd-11-element-filters-editing.png){ width="610" }

The editor is the same search editor as [Search](project-overview.md#search) on the Project Overview tab.

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Saved Searches* | How many searches are saved in the project |
| 2 | **Select Entity by Guid** | Selects the element whose GlobalId is on the clipboard |
| 3 | **Save Search** | Saves the filter as a search, to use again elsewhere. **Load Search** appears beside it once there's one |
| 4 | Save (tick) | Saves the filter, as **Save Include Filter** below |
| 5 | Cancel (X) | Closes the editor without saving |
| 6 | **Add Search Group** | Adds a group of filters. Elements must pass every filter in a group; groups combine as *or* |
| 7 | **Edit Filter Query** (funnel) | Shows the filter as a text query, to read or edit directly |
| 8 | **Save Include Filter** | Saves it to the drawing. For the exclude filter it's **Save Exclude Filter** |
| 9 | Cancel (X) | Closes the editor without saving |

??? info "Buttons and settings"

    --8<-- "reference/drawings-and-documents.md:drawings-and-documents-drawings-active-drawing-element-filters"

### Drawing Underlay

--8<-- "reference/drawings-and-documents.md:drawings-and-documents-drawings-active-drawing-drawing-underlay-about"

The drawing styles: named sets of render settings for the underlay, such as a flat technical look or a shaded one. Starts closed.

![Screenshot dd-12 · The styles of the active drawing](images/dd-12-drawing-underlay.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Current Shading Style* | The style the drawing last used for its underlay, or *Current style is not set* |
| 2 | **Add Drawing Style** (+) | Adds a style called *New Drawing Style*. Rename it to save it |
| 3 | **Remove Drawing Style** (X) | Deletes the highlighted style |
| 4 | **Reload Drawing Styles** | Reads the styles again from the drawing's styles file, a JSON file named in its `EPset_Drawing` |
| 5 | Style list | The styles. Highlight one to see it below |
| 6 | **Name** | The style's name |
| 7 | **Render Type** | **Default**: Blender's render engine, as set in the Render properties. **Viewport**: a render of the viewport in its *Rendered* shading |
| 8 | **Save Drawing Style** | Saves Blender's current render and viewport settings into the highlighted style |
| 9 | **Activate Drawing Style** | Applies the style's settings to Blender, ready to render the underlay, and makes it the drawing's current style |

[Chapter 31](../part-5-documentation/31-drawing-styles.md) makes a style and uses it.

??? info "Buttons and settings"

    --8<-- "reference/drawings-and-documents.md:drawings-and-documents-drawings-active-drawing-drawing-underlay"

## Schedules

Spreadsheets added to the project as documents, so they can go on sheets. Bonsai doesn't make the spreadsheet: you export it from the model with **Spreadsheet Import/Export** on the Quality and Coordination tab, or make it by hand, then add the file here.

![Screenshot dd-13 · Before loading](images/dd-13-schedules.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Schedules Found* | How many schedules the project has |
| 2 | **Load Schedules** (import arrow) | Opens the list (below) |

![Screenshot dd-14 · The schedules](images/dd-14-schedules-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Schedule** | Picks an `.ods`, `.xls` or `.xlsx` file and adds it. **Build Schedule** can only draw `.ods` and `.xlsx` |
| 2 | Close (X) | Closes the list |
| 3 | **Open Schedule** | Opens the spreadsheet in your default program |
| 4 | **Build Schedule** | Makes an SVG of the spreadsheet, the form it takes on a sheet, and opens it |
| 5 | **Remove Schedule** (X) | Takes the schedule out of the project. The file stays on disk |
| 6 | Schedule list | The schedules. Highlight one to place it with **Add Schedule To Sheet** in the [Sheets](#sheets) panel |

[Chapter 33](../part-5-documentation/33-schedules.md) makes the door, window and room schedules shown here.

### Schedules

--8<-- "reference/drawings-and-documents.md:drawings-and-documents-schedules-schedules-about"

??? info "Buttons and settings"

    --8<-- "reference/drawings-and-documents.md:drawings-and-documents-schedules-schedules"

## References

Outside SVG files added to the project, so they can go on sheets: a location plan, a logo, a detail drawn in another program.

![Screenshot dd-15 · Before loading](images/dd-15-references.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *References Found* | How many references the project has |
| 2 | **Load References** (import arrow) | Opens the list (below) |

![Screenshot dd-16 · The references](images/dd-16-references-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Reference** | Picks one or more `.svg` files and adds them, by default with paths relative to the project |
| 2 | Close (X) | Closes the list |
| 3 | **Open Reference** | Opens the SVG in your default program |
| 4 | **Remove Reference** (X) | Takes the reference out of the project. The file stays on disk |
| 5 | Reference list | The references. Highlight one to place it with **Add Reference To Sheet** in the [Sheets](#sheets) panel |

### References

--8<-- "reference/drawings-and-documents.md:drawings-and-documents-references-references-about"

??? info "Buttons and settings"

    --8<-- "reference/drawings-and-documents.md:drawings-and-documents-references-references"


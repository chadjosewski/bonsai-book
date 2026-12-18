---
shots:
- id: fm-01
  file: images/fm-01-facility-management-tab.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_handover', 'BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_tab_handover', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.pscroll(-3000)
- id: fm-02
  file: images/fm-02-facility-management.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_handover'], ['BIM_PT_fm', 'BIM_PT_tab_handover'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    fm = tool.Blender.get_fm_props()
    fm.should_load_from_memory = False
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_fm'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 470
      - 208
      r: 20
    - badge: '2'
      at:
      - 260
      - 280
      r: 20
    - badge: '3'
      at:
      - 1120
      - 280
      r: 20
    - badge: '4'
      at:
      - 315
      - 352
      r: 20
    - badge: '5'
      at:
      - 315
      - 424
      r: 20
    - badge: '6'
      at:
      - 20
      - 496
      r: 20
    - badge: '7'
      at:
      - 20
      - 568
      r: 20
    - badge: '8'
      at:
      - 1200
      - 568
      r: 20
    - badge: '9'
      at:
      - 20
      - 640
      r: 20
- id: fm-03
  file: images/fm-03-facility-management-memory.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_handover'], ['BIM_PT_fm', 'BIM_PT_tab_handover'], [])
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    fm = tool.Blender.get_fm_props()
    fm.should_load_from_memory = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_fm'])
    C.pscroll(-3000)
  teardown: |
    fm = tool.Blender.get_fm_props()
    fm.should_load_from_memory = False
  annotate:
    items:
    - badge: '1'
      at:
      - 455
      - 208
      r: 20
    - badge: '2'
      at:
      - 20
      - 424
      r: 20
- id: fm-04
  file: images/fm-04-brickschema.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_brickschema_create_entity', 'BIM_PT_brickschema_namespaces', 'BIM_PT_brickschema_project_info', 'BIM_PT_brickschema_viewport', 'BIM_PT_ifc_brickschema_references', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_brickschema'])
    C.pscroll(-3000)
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 280
      r: 20
    - badge: '2'
      at:
      - 610
      - 280
      r: 20
    - badge: '3'
      at:
      - 20
      - 458
      r: 20
- id: fm-05
  file: images/fm-05-project-info.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_brickschema_project_info', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    C.op("new_brick_file")
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_brickschema_project_info'])
    C.pscroll(-3000)
  teardown: |
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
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
      - 600
      - 424
      r: 20
    - badge: '5'
      at:
      - 1200
      - 424
      r: 20
- id: fm-06
  file: images/fm-06-namespaces.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_brickschema_namespaces', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    C.op("new_brick_file")
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_brickschema_namespaces'])
    C.pscroll(-3000)
  teardown: |
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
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
      - 496
      r: 20
    - badge: '3'
      at:
      - 600
      - 496
      r: 20
    - badge: '4'
      at:
      - 1200
      - 496
      r: 20
- id: fm-07
  file: images/fm-07-create-entity.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_brickschema_create_entity', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    C.op("new_brick_file")
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    for _o in bpy.context.selected_objects:
        _o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_brickschema_create_entity'])
    C.pscroll(-3000)
  teardown: |
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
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
      - 20
      - 496
      r: 20
- id: fm-08
  file: images/fm-08-create-entity-element.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_brickschema_create_entity', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    C.op("new_brick_file")
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    o = tool.Ifc.get_object(tool.Ifc.get().by_type("IfcSpace")[0])
    o.hide_viewport = False
    o.hide_set(False)
    C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_brickschema_create_entity'])
    C.pscroll(-3000)
  teardown: |
    tool.Ifc.get_object(tool.Ifc.get().by_type("IfcSpace")[0]).hide_viewport = True
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 424
      r: 20
- id: fm-09
  file: images/fm-09-viewport.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_brickschema_viewport', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    C.op("new_brick_file")
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    C.op("convert_ifc_to_brick")
    bp.brick_list_root = "Location"
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_brickschema_viewport'])
    C.pscroll(-3000)
  teardown: |
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
  annotate:
    items:
    - badge: '1'
      at:
      - 1022
      - 240
      r: 20
    - badge: '2'
      at:
      - 1080
      - 240
      r: 20
    - badge: '3'
      at:
      - 1137
      - 240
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
      - 1020
      - 726
      r: 20
    - badge: '7'
      at:
      - 1078
      - 726
      r: 20
    - badge: '8'
      at:
      - 1137
      - 726
      r: 20
    - badge: '9'
      at:
      - 20
      - 840
      r: 20
    - badge: '10'
      at:
      - 1200
      - 984
      r: 20
- id: fm-10
  file: images/fm-10-viewport-item.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_brickschema_viewport', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    C.op("new_brick_file")
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    C.op("convert_ifc_to_brick")
    bp.brick_list_root = "Location"
    bp.brick_create_relations_toggled = True
    bp.brick_edit_relations_toggled = True
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_brickschema_viewport'])
    C.pscroll(-3000)
  teardown: |
    bp = tool.Brick.get_brick_props()
    bp.brick_create_relations_toggled = False
    bp.brick_edit_relations_toggled = False
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
  annotate:
    items:
    - badge: '1'
      at:
      - 20
      - 840
      r: 20
    - badge: '2'
      at:
      - 600
      - 840
      r: 20
    - badge: '3'
      at:
      - 1200
      - 840
      r: 20
    - badge: '4'
      at:
      - 1200
      - 912
      r: 20
- id: fm-11
  file: images/fm-11-viewport-split.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_brickschema_viewport', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    C.op("new_brick_file")
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    C.op("convert_ifc_to_brick")
    bp.brick_list_root = "Location"
    bp.set_list_root_toggled = True
    bp.split_screen_toggled = True
    bp.brick_create_relations_toggled = True
    bp.split_screen_brick_list_root = "System"
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_brickschema_viewport'])
    C.pscroll(-3000)
  teardown: |
    bp = tool.Brick.get_brick_props()
    bp.set_list_root_toggled = False
    bp.split_screen_toggled = False
    bp.brick_create_relations_toggled = False
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
  annotate:
    items:
    - badge: '1'
      at:
      - 1022
      - 240
      r: 20
    - badge: '2'
      at:
      - 1080
      - 240
      r: 20
    - badge: '3'
      at:
      - 20
      - 410
      r: 20
    - badge: '4'
      at:
      - 20
      - 878
      r: 20
    - badge: '5'
      at:
      - 20
      - 950
      r: 20
    - badge: '6'
      at:
      - 20
      - 1368
      r: 20
- id: fm-12
  file: images/fm-12-references-unsaved.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_ifc_brickschema_references', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    C.op("new_brick_file")
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_ifc_brickschema_references'])
    C.pscroll(-3000)
  teardown: |
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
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
- id: fm-13
  file: images/fm-13-project-info-saved.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_brickschema_project_info', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    C.op("new_brick_file")
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    import os
    C.op("serialize_brick", filepath=os.path.join(C._project_dir(), "kmu-brick.ttl"), should_save_as=True)
    C.op("convert_brick_project")
    lib = tool.Ifc.get().by_type("IfcLibraryInformation")[-1]
    bp.libraries = str(lib.id())
    C.op("convert_ifc_to_brick")
    bp.brick_list_root = "Location"
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_brickschema_project_info'])
    C.pscroll(-3000)
  teardown: |
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    for lib in [l for l in tool.Ifc.get().by_type("IfcLibraryInformation") if (l.Name or "").endswith(".ttl")]:
        tool.Ifc.run("library.remove_library", library=lib)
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
- id: fm-14
  file: images/fm-14-references.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("FM")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_operations'], ['BIM_PT_brickschema', 'BIM_PT_ifc_brickschema_references', 'BIM_PT_tab_operations'], [])
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    C.op("new_brick_file")
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    import os
    C.op("serialize_brick", filepath=os.path.join(C._project_dir(), "kmu-brick.ttl"), should_save_as=True)
    C.op("convert_brick_project")
    lib = tool.Ifc.get().by_type("IfcLibraryInformation")[-1]
    bp.libraries = str(lib.id())
    C.op("convert_ifc_to_brick")
    bp.brick_list_root = "Location"
    o = tool.Ifc.get_object(tool.Ifc.get().by_type("IfcSpace")[0])
    o.hide_viewport = False
    o.hide_set(False)
    C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_ifc_brickschema_references'])
    C.pscroll(-3000)
  teardown: |
    tool.Ifc.get_object(tool.Ifc.get().by_type("IfcSpace")[0]).hide_viewport = True
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        C.op("close_brick_project")
    for lib in [l for l in tool.Ifc.get().by_type("IfcLibraryInformation") if (l.Name or "").endswith(".ttl")]:
        tool.Ifc.run("library.remove_library", library=lib)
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
      - 352
      r: 20
    - badge: '4'
      at:
      - 620
      - 352
      r: 20
    - badge: '5'
      at:
      - 20
      - 424
      r: 20
    - badge: '6'
      at:
      - 1077
      - 380
      r: 20
    - badge: '7'
      at:
      - 1137
      - 380
      r: 20
---

<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-10.
Using a newer release? Panels move between versions; see [This edition](../about/edition.md).
</div>

# Facility Management

The **Facility Management** tab covers two jobs: handing the model over as asset spreadsheets (COBie and similar), and describing the building's systems for building automation with [Brick](https://brickschema.org), a vocabulary for sensors, equipment and the spaces they serve. This page covers every panel on the tab, in every state each panel can be in, with every button, field and list.

To open the tab, click its icon (a stack of boxes, eighth in the row) at the top of the Properties editor, or pick **Facility Management** from the drop-down under the icons.

![Screenshot fm-01 · The tab, with no Brick project open](images/fm-01-facility-management-tab.png){ width="610" }

The tab has two groups. **Handover** has one panel, for the spreadsheets. **Operations** has the **Brickschema Project** panel, with five panels inside it. [Chapter 39](../part-6-model-to-site/39-facility-management/index.md) prepares the KMU building's data and exports COBie with the first panel.

## Handover

### Facility Management

--8<-- "reference/facility-management.md:facility-management-handover-facility-management-about"

Writes the model's asset data as a spreadsheet, using [IfcFM](https://docs.ifcopenshell.org/ifcfm.html), and merges spreadsheets written that way.

![Screenshot fm-02 · Exporting files from disk](images/fm-02-facility-management.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Load from Memory** | Exports the open model. Off by default, and only shown while a model is open |
| 2 | **IFC File(s)** | With **Load from Memory** off, the files to export. With several, each gets its own spreadsheet, named after it |
| 3 | Folder | Picks the files |
| 4 | **Engine** | Which sheets and columns to write: **IFC Basic** (buildingSMART's basic asset properties), **COBie 2.4**, or **COBie 2.4 Legacy** (a port of the original COBie tool) |
| 5 | **Format** | *ods* (the default), *xlsx* or *csv*. With *csv*, the sheets are written as files in a folder named `tmp`, in Blender's working folder, not where you choose |
| 6 | **Convert To Spreadsheet** | Asks where to save, then writes the spreadsheet. Greyed out until there's a file to export |
| 7 | *N Spreadsheets Selected* | How many spreadsheets are chosen for merging |
| 8 | Folder | Chooses them |
| 9 | **Merge Spreadsheets** | Combines them into one, using the engine's sheets, as *ods* or *xlsx*. Greyed out until spreadsheets are chosen |

![Screenshot fm-03 · Exporting the open model](images/fm-03-facility-management-memory.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Load from Memory** | On: the file field goes, |
| 2 | **Convert To Spreadsheet** | and the button is ready, for the open model |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-handover-facility-management"

## Operations

### Brickschema Project

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-about"

A Brick project is a separate file, in Turtle (`.ttl`), that describes the building as a graph: equipment, the spaces it serves, the systems it belongs to, and how they connect. Bonsai can build one from the IFC model, and link the two through an IFC library, so each element knows its Brick entity.

![Screenshot fm-04 · No Brick project open](images/fm-04-brickschema.png){ width="610" }

With no Brick project open, only two of the panels inside show.

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Create Project** | Starts a Brick project in memory, with the Brick schema loaded and a namespace, `digitaltwin`, bound for new entities |
| 2 | **Load Project** | Opens a `.ttl` file |
| 3 | *No Brickschema Project Loaded* | **Brickschema References** waits for a project |

The rest of this page has a project open. Each panel is shown on its own.

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project"

#### Project Info

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-project-info-about"

![Screenshot fm-05 · A new project, not yet saved](images/fm-05-project-info.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | File | Where the project is saved: *No file* until it is |
| 2 | Saved | When it was last saved: *Not saved* until it is |
| 3 | **Save** | Saves to the same file. The first time, asks where |
| 4 | **Save As** | Saves to a new file |
| 5 | **Close Brick Project** (X) | Closes the project without saving |

![Screenshot fm-13 · Saved beside the model](images/fm-13-project-info-saved.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | File | The `.ttl` file's path |
| 2 | Saved | The date and time of the last save |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-project-info"

#### Namespaces

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-namespaces-about"

A namespace is the prefix of each entity's identifier, such as `https://example.org/digitaltwin#`. Starts closed.

![Screenshot fm-06 · The namespace new entities go in](images/fm-06-namespaces.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Active Namespace** | Where new entities are created. Every namespace the project has bound is listed |
| 2 | Alias | A short name for a new namespace, such as `kmu`, |
| 3 | URI | and its address, ending in `#` or `/` |
| 4 | **Add Brick Namespace** (+) | Binds it |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-namespaces"

#### Create Entity

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-create-entity-about"

Adds one entity to the project. Starts closed.

![Screenshot fm-07 · Nothing selected](images/fm-07-create-entity.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Class** | The top-level kind of thing: **Equipment**, **System**, **Point** and so on |
| 2 | **Type** | The Brick class within it, such as **AHU** (air handling unit) or **Damper** |
| 3 | Search | Finds a type by name |
| 4 | **Label** | The entity's name |
| 5 | **Create Entity** | Adds it, in the active namespace |

![Screenshot fm-08 · A space selected](images/fm-08-create-entity-element.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Label* | With an element selected, the label is the element's name, here space *0.01*. **Create Entity** then makes the entity for that element, and links the two when an IFC library is chosen in **Brickschema References** |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-create-entity"

#### Viewport

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-viewport-about"

Browses the project: a list of classes and entities, and the relations of the one highlighted.

![Screenshot fm-09 · The KMU building converted to Brick, browsing Location](images/fm-09-viewport.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | List root (tree) | Shows a drop-down above the list, to start it from another class (below) |
| 2 | Split screen | Shows a second list beside the first (below) |
| 3 | **Refresh Brick Viewer** | Reloads the list |
| 4 | Class | The class being browsed. Once you've gone into a class, an arrow before it goes back |
| 5 | List | Subclasses that have entities, with how many, and an arrow to go in; then the class's own entities. Here the site |
| 6 | Add relations (plug) | Shows a row for adding a relation (below) |
| 7 | Edit relations (spanner) | Shows a button to remove each relation (below) |
| 8 | **Remove Brick** (X) | Deletes the highlighted entity, and its IFC reference |
| 9 | Relations | Each relation of the highlighted entity: its label, its type, and here `hasPart`, *Building A* |
| 10 | **View Brick Item** | Goes to the related entity. A relation to an IFC GlobalId has a third button that selects that element in the viewport |

**Convert IFC To Brick** (in **Brickschema References**) made these entities from the KMU model: the site, building, storeys and spaces, linked by `hasPart`, and the supply air system. Bonsai gives the building, storeys and spaces RealEstateCore classes (`rec:Building`, `rec:Level`, `rec:Room`), which the Brick schema Bonsai loads doesn't place under **Location**, so only the site is listed here. **View Brick Item** reaches the rest through the relations.

![Screenshot fm-10 · Adding and removing relations](images/fm-10-viewport-item.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Relation type | The kind of relation. Empty here: see below |
| 2 | Object | The other entity's name in the active namespace, or the text, for a label |
| 3 | **Add Brick Relation** (+) | Adds the relation. If no such entity exists, *Failed to find this entity!* shows under the row |
| 4 | **Remove Relation** (broken link) | Removes that relation. The entity's type can't be removed |

In Bonsai 0.9.0post1 the relation type list offers only `label`, and only for an entity that has no label yet. Bonsai looks for relations the Brick schema declares as sub-properties of `brick:Relationship`, but the schema it ships declares them as instances (`brick:hasPart a brick:Relationship`), so none are found. Until that's fixed, relations such as `feeds` and `hasLocation` come from **Convert IFC To Brick**, or from a script.

![Screenshot fm-11 · Two lists: locations and systems](images/fm-11-viewport-split.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | List root | On, |
| 2 | Split screen | on, and relations on (the plug, further down): |
| 3 | Root | the class the first list starts from |
| 4 | Second root | and the second's |
| 5 | Second list | The entities of the second root. Here the supply air system |
| 6 | Relation row | With the split screen on, the add-relation row names the entity highlighted in the second list, instead of a field to type one: **Add Brick Relation** relates the first list's entity to it. *No selection* shows if nothing, or a class, is highlighted there |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-viewport"

#### Brickschema References

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-brickschema-references-about"

Links IFC elements to Brick entities through an IFC library that points to the `.ttl` file. Starts closed.

![Screenshot fm-12 · A project not saved yet](images/fm-12-references-unsaved.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *No IFC Libraries* | The project needs a file first, |
| 2 | Note | because the library's location is the `.ttl` file |

Once the project is saved, the first message is *No IFC Libraries* with a + to make the library.

![Screenshot fm-14 · The project saved and linked, with space 0.01 selected](images/fm-14-references.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Libraries** | The IFC library for this Brick project |
| 2 | **Convert Brick Project** (+) | Makes a new IFC library for the saved project, named after its file |
| 3 | **Assign Brick Reference** | Links the selected element to the entity highlighted in **Viewport** |
| 4 | **Convert IFC To Brick** | Makes entities for the model's spatial elements (`hasPart` from site down to spaces), its systems, and its distribution elements other than ducts, pipes and fittings: each with `hasLocation` to its space or storey, `hasPart` from its systems, and `feeds` to equipment it's connected to downstream. With a library chosen, each entity is linked to its element. Structural analysis models and zones are left out |
| 5 | References | The selected element's Brick references: the entity's identifier and name |
| 6 | **Unassign Library Reference** (X) | Removes the link |
| 7 | **View Brick Item** | Shows the entity in **Viewport** |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-brickschema-references"


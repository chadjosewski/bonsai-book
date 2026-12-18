---
shots:
- id: st-01
  file: images/st-01-structural-analysis-tab.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    C.pscroll(-3000)
- id: st-02
  file: images/st-02-analysis-models.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_structural_analysis_models', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_structural_analysis_models'])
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
- id: st-03
  file: images/st-03-analysis-models-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_structural_analysis_models', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    C.op("load_structural_analysis_models")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_structural_analysis_models'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_structural_analysis_model_editing_ui")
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
      - 993
      - 336
      r: 20
    - badge: '4'
      at:
      - 1050
      - 336
      r: 20
    - badge: '5'
      at:
      - 1110
      - 336
      r: 20
    - badge: '6'
      at:
      - 20
      - 294
      r: 20
- id: st-04
  file: images/st-04-analysis-models-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_structural_analysis_models', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    m = tool.Ifc.get().by_type("IfcStructuralAnalysisModel")[0]
    C.op("load_structural_analysis_models")
    C.op("enable_editing_structural_analysis_model", structural_analysis_model=m.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_structural_analysis_models'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_structural_analysis_model")
    C.op("disable_structural_analysis_model_editing_ui")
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
      - 928
      r: 20
    - badge: '3'
      at:
      - 1055
      - 336
      r: 20
    - badge: '4'
      at:
      - 1112
      - 336
      r: 20
- id: st-05
  file: images/st-05-show-loads.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_show_structural_activities', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_show_structural_activities'])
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
- id: st-06
  file: images/st-06-load-cases.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_structural_load_cases', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_structural_load_cases'])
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
      - 1022
      - 322
      r: 20
    - badge: '4'
      at:
      - 1078
      - 322
      r: 20
    - badge: '5'
      at:
      - 1137
      - 322
      r: 20
- id: st-07
  file: images/st-07-load-cases-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_structural_load_cases', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    lc = next(x for x in tool.Ifc.get().by_type("IfcStructuralLoadCase") if x.Name == "G - Dead load")
    C.op("enable_editing_structural_load_case", load_case=lc.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_structural_load_cases'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_structural_load_case")
  annotate:
    items:
    - badge: '1'
      at:
      - 1076
      - 244
      r: 20
    - badge: '2'
      at:
      - 1136
      - 244
      r: 20
    - badge: '3'
      at:
      - 20
      - 352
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
      - 784
      r: 20
    - badge: '7'
      at:
      - 20
      - 856
      r: 20
    - badge: '8'
      at:
      - 20
      - 928
      r: 20
- id: st-08
  file: images/st-08-load-cases-groups.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_structural_load_cases', 'BIM_PT_tab_structural'], [])
    def _find(lc):
        if lc.collection.name == "IfcStructuralItem":
            return lc
        return next((r for ch in lc.children if (r := _find(ch))), None)
    _find(bpy.context.view_layer.layer_collection).hide_viewport = False
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    lc = next(x for x in tool.Ifc.get().by_type("IfcStructuralLoadCase") if x.Name == "G - Dead load")
    lg = next(x for x in tool.Ifc.get().by_type("IfcStructuralLoadGroup") if x.Name == "G - Beam line load")
    C.op("enable_editing_structural_load_case_groups", load_case=lc.id())
    try:
        C.op("enable_editing_structural_load_group_activities", load_group=lg.id())
    except RuntimeError:
        pass  # E-12: listing existing activities fails; the group is open regardless
    from bonsai.bim.module.structural.data import StructuralLoadCasesData
    StructuralLoadCasesData.load()
    tool.Structural.get_structural_props().applicable_structural_load_types = "IfcStructuralLoadLinearForce"
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_structural_load_cases'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_structural_load_case")
    def _find(lc):
        if lc.collection.name == "IfcStructuralItem":
            return lc
        return next((r for ch in lc.children if (r := _find(ch))), None)
    _find(bpy.context.view_layer.layer_collection).hide_viewport = True
  annotate:
    items:
    - badge: '1'
      at:
      - 1083
      - 236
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
      - 1071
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
      - 450
      r: 20
    - badge: '7'
      at:
      - 840
      - 408
      r: 20
    - badge: '8'
      at:
      - 1200
      - 450
      r: 20
    - badge: '9'
      at:
      - 20
      - 560
      r: 20
- id: st-09
  file: images/st-09-loads.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_structural_loads', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_structural_loads'])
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
- id: st-10
  file: images/st-10-loads-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_structural_loads', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    C.op("load_structural_loads")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_structural_loads'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_structural_load_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 868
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
      - 366
      r: 20
    - badge: '6'
      at:
      - 1050
      - 408
      r: 20
    - badge: '7'
      at:
      - 1110
      - 408
      r: 20
- id: st-11
  file: images/st-11-loads-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_structural_loads', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    ld = tool.Ifc.get().by_type("IfcStructuralLoadLinearForce")[0]
    C.op("load_structural_loads")
    C.op("enable_editing_structural_load", structural_load=ld.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_structural_loads'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_structural_load")
    C.op("disable_structural_load_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 1050
      - 408
      r: 20
    - badge: '2'
      at:
      - 1109
      - 408
      r: 20
    - badge: '3'
      at:
      - 20
      - 712
      r: 20
    - badge: '4'
      at:
      - 20
      - 856
      r: 20
    - badge: '5'
      at:
      - 20
      - 1072
      r: 20
- id: st-12
  file: images/st-12-boundary-conditions.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_boundary_conditions', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_boundary_conditions'])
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
- id: st-13
  file: images/st-13-boundary-conditions-loaded.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_boundary_conditions', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    C.op("load_boundary_conditions")
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_boundary_conditions'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_boundary_condition_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 868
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
      - 425
      r: 20
    - badge: '6'
      at:
      - 1050
      - 322
      r: 20
    - badge: '7'
      at:
      - 1110
      - 322
      r: 20
- id: st-14
  file: images/st-14-boundary-conditions-editing.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  trim: 16
  scale: 2
  cut_top: 150
  setup: |
    C.restore_panels()
    C.tab("STRUCTURE")
    C.properties_width(610)
    C.open_panels(['BIM_PT_tab_structural'], ['BIM_PT_boundary_conditions', 'BIM_PT_tab_structural'], [])
    o = C.obj("IfcStructuralCurveMember", "B-B1-2"); C.select(o)
    bc = next(x for x in tool.Ifc.get().by_type("IfcBoundaryCondition") if x.Name == "Fixed")
    C.op("load_boundary_conditions")
    C.op("enable_editing_boundary_condition", boundary_condition=bc.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_boundary_conditions'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_boundary_condition")
    C.op("disable_boundary_condition_editing_ui")
  annotate:
    items:
    - badge: '1'
      at:
      - 1050
      - 322
      r: 20
    - badge: '2'
      at:
      - 1109
      - 322
      r: 20
    - badge: '3'
      at:
      - 20
      - 712
      r: 20
    - badge: '4'
      at:
      - 20
      - 856
      r: 20
    - badge: '5'
      at:
      - 20
      - 1072
      r: 20
    - badge: '6'
      at:
      - 1072
      - 748
      r: 20
    - badge: '7'
      at:
      - 1137
      - 748
      r: 20
---

<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-09.
Using a newer release? Panels move between versions; see [This edition](../about/edition.md).
</div>

# Structural Analysis

The **Structural Analysis** tab builds the analytical model an engineer's software needs: an analysis model, the loads and load cases on it, and a library of support conditions. The members and nodes themselves, and the conditions at each node, are edited on the selected element, in **Object Information › Misc** (see [Object Information](object-information.md)). Bonsai describes the analytical model; it doesn't analyse it. This page covers every panel on the tab, in every state each panel can be in, with every button, field and list.

To open the tab, click its icon (a beam with a load, sixth in the row) at the top of the Properties editor, or pick **Structural Analysis** from the drop-down under the icons.

![Screenshot st-01 · The tab, with a beam member selected](images/st-01-structural-analysis-tab.png){ width="610" }

The tab has one group, **Structural**, with five panels: analysis models, **Show Loads**, load cases, loads and boundary conditions. None of them appears in an IFC2X3 project. [Chapter 37](../part-6-model-to-site/37-structural-analysis.md) builds the frame, loads and supports shown on this page.

## Structural Analysis Models

--8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-analysis-models-about"

An analysis model groups the members, connections and loads that are analysed together, such as one frame or one floor.

![Screenshot st-02 · Before loading](images/st-02-analysis-models.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Structural Analysis Models Found* | How many analysis models the project has |
| 2 | **Load Structural Analysis Models** (pencil) | Opens the list (below) |

![Screenshot st-03 · The models, with a beam member selected](images/st-03-analysis-models-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Structural Analysis Model** (+) | Adds a model |
| 2 | Close (X) | Closes the list |
| 3 | Assign or unassign (diamond) | Shown when an object is selected. Hollow: the selected element isn't in this model; click to add the selected objects to it. Filled: it is; click to take them out |
| 4 | **Enable Editing Structural Analysis Model** (pencil) | Edits its attributes (below) |
| 5 | **Remove Structural Analysis Model** (X) | Deletes the model. Its members and connections stay |
| 6 | Model list | The analysis models |

Here the diamond is filled: the selected beam member is one of the eleven structural items [Chapter 37](../part-6-model-to-site/37-structural-analysis.md#add-members-and-connections-with-a-script) puts in the model.

![Screenshot st-04 · Editing the model](images/st-04-analysis-models-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Attributes | The model's **GlobalId**, **Name**, **Description** and **ObjectType** |
| 2 | **PredefinedType** | The kind of analysis: `LOADING_3D` (a 3D frame), `IN_PLANE_LOADING_2D`, `OUT_PLANE_LOADING_2D` or `USERDEFINED` |
| 3 | **Edit Structural Analysis Model** (tick) | Saves the attributes |
| 4 | Cancel (X) | Discards the changes |

??? info "Buttons and settings"

    --8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-analysis-models"

## Show Loads

--8<-- "reference/structural-analysis.md:structural-analysis-structural-show-loads-about"

Draws the loads, or analysis results, on the members in the Viewport.

![Screenshot st-05 · Ready to show the dead load](images/st-05-show-loads.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Show Loads** | Draws them as arrows along the members. Press ++esc++ in the Viewport to hide them. It needs force units in the project and a load case linked to the analysis model ([E-13](../appendices/upstream-errata.md)) |
| 2 | **Reference Frame** | **Global**: arrows in the project's axes. **Local**: in each member's own axes |
| 3 | **Activity Type** | What to draw: **Actions** (the applied loads), **External Reactions** (at the supports) or **Internal Reactions** (in the members). Reactions come from analysis results brought back from the engineer's software |
| 4 | **Load Groups** | Which case, combination or group to draw, marked *L.Case*, *L.Comb* or *L.Gr* |

??? info "Buttons and settings"

    --8<-- "reference/structural-analysis.md:structural-analysis-structural-show-loads"

## Structural Load Cases

--8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-load-cases-about"

A load case is a set of loads analysed together, such as dead load or imposed load. Its loads are organised in load groups, and in each group an **activity** applies a load to a member.

![Screenshot st-06 · The dead load case](images/st-06-load-cases.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Structural Load Case** | Adds a load case |
| 2 | Load case | Each case, by name |
| 3 | **Enable Editing Structural Load Case Groups** (ghost) | Opens its load groups (below) |
| 4 | **Enable Editing Structural Load Case** (pencil) | Edits its attributes (below) |
| 5 | **Remove Structural Load Case** (X) | Deletes it |

![Screenshot st-07 · Editing the load case](images/st-07-load-cases-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Structural Load Case** (tick) | Saves the attributes |
| 2 | Cancel (X) | Discards the changes |
| 3 | **GlobalId**, **Name**, **Description**, **ObjectType** | |
| 4 | **PredefinedType** | `LOAD_CASE` for a case |
| 5 | **ActionType** | How the load acts over time, as the Eurocodes classify it: permanent (`PERMANENT_G`), variable (`VARIABLE_Q`) or accidental (`EXTRAORDINARY_A`) |
| 6 | **ActionSource** | Where it comes from: `DEAD_LOAD_G`, `LIVE_LOAD_Q`, `SNOW_S`, `WIND_W` and many others |
| 7 | **Coefficient** | A factor applied to the whole case, for a combination |
| 8 | **Purpose** | A free-text note on what it's for |

![Screenshot st-08 · The case's load group, with its activities open](images/st-08-load-cases-groups.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Structural Load Group** (+) | Adds a load group to the case |
| 2 | Cancel (X) | Closes the groups |
| 3 | Load group | Each group in the case, or *No Load Groups Found* |
| 4 | **Enable Editing Structural Load Group Activities** (ghost) | Opens its activities: the controls below |
| 5 | **Remove Structural Load Group** (X) | Deletes the group |
| 6 | Load class | The kind of load to apply. The list depends on what's selected: a temperature load always; a linear force for a curve member; a planar force for a surface member; a single force or displacement for a point connection |
| 7 | Load | A load of that class from the [Structural Loads](#structural-loads) library |
| 8 | **Add Structural Activity** (+) | Applies the load to each selected member, as an activity in this group |
| 9 | Activity list | Each activity, with its member and load class |

!!! bug "Opening a group that has activities shows an error"
    Opening the activities of a group that already has some fails with an `AttributeError`, and the list shows a blank row instead of the activities. They're in the model regardless. The same error follows **Add Structural Activity**. Listed as [E-12](../appendices/upstream-errata.md).

??? info "Buttons and settings"

    --8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-load-cases"

## Structural Loads

--8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-loads-about"

The load library: each load is a set of values (a force per metre, a point force, a temperature) defined once and applied by any number of activities.

![Screenshot st-09 · Before loading](images/st-09-loads.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Structural Loads Found* | How many loads the project has |
| 2 | **Load Structural Loads** (pencil) | Opens the list (below) |

![Screenshot st-10 · The 36 kN/m line load](images/st-10-loads-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Toggle Filter Structural Loads** | **FILTER - ON** hides duplicates: loads with the same name as another that nothing uses. Imported models often have many |
| 2 | Close (X) | Closes the list |
| 3 | Load class | The kind of load **Add** makes: `IfcStructuralLoadLinearForce`, `IfcStructuralLoadPlanarForce`, `IfcStructuralLoadSingleForce`, `IfcStructuralLoadSingleDisplacement` or `IfcStructuralLoadTemperature` |
| 4 | **Add Structural Load** (+) | Adds a load of that class |
| 5 | Load list | Each load: its name, in brackets how many times it's referenced, and its class |
| 6 | **Enable Editing Structural Load** (pencil) | Edits its values (below) |
| 7 | **Remove Structural Load** (X) | Deletes it |

![Screenshot st-11 · Editing the line load](images/st-11-loads-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Structural Load** (tick) | Saves the values |
| 2 | Cancel (X) | Discards the changes |
| 3 | **Name** | |
| 4 | **LinearForceX**, **Y**, **Z** | Force per metre along each axis, in the project's units. Here −36 000 N/m: downwards |
| 5 | **LinearMomentX**, **Y**, **Z** | Moment per metre about each axis |

The fields depend on the class: a temperature load has temperature differences, a planar force has force per square metre, and so on.

??? info "Buttons and settings"

    --8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-loads"

## Boundary Conditions

--8<-- "reference/structural-analysis.md:structural-analysis-structural-boundary-conditions-about"

A library of named support conditions, such as *Fixed* or *Pinned*, that connections can share. A connection's own condition is set on the connection itself, in **Object Information › Misc › Structural Boundary Conditions**.

![Screenshot st-12 · Before loading](images/st-12-boundary-conditions.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Boundary Conditions Found* | How many boundary conditions the project has |
| 2 | **Load Boundary Conditions** (pencil) | Opens the list (below) |

![Screenshot st-13 · The KMU frame's four supports](images/st-13-boundary-conditions-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Toggle Filter Boundary Conditions** | **FILTER - ON** hides duplicates: conditions with the same name as another that nothing uses |
| 2 | Close (X) | Closes the list |
| 3 | Condition class | The kind **Add** makes: `IfcBoundaryNodeCondition` for a point, `IfcBoundaryEdgeCondition` for an edge or `IfcBoundaryFaceCondition` for a face |
| 4 | **Add Boundary Condition** (+) | Adds one of that class |
| 5 | Condition list | Each condition: its name, how many times it's referenced, and its class. Here each support has its own, made on its connection |
| 6 | **Enable Editing Boundary Condition** (pencil) | Edits it (below) |
| 7 | **Remove Boundary Condition** (X) | Deletes it |

![Screenshot st-14 · Editing a fixed support](images/st-14-boundary-conditions-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Boundary Condition** (tick) | Saves it |
| 2 | Cancel (X) | Discards the changes |
| 3 | **Name** | |
| 4 | **TranslationalStiffnessX**, **Y**, **Z** | Restraint against movement along each axis |
| 5 | **RotationalStiffnessX**, **Y**, **Z** | Restraint against rotation about each axis |
| 6 | Value | For `IfcBoolean`, a tick: ticked is rigid, unticked is free. Switch the drop-down to a stiffness measure to enter a spring stiffness instead |
| 7 | Null (round button) | Leaves the value unset |

A fixed support has all six ticked; a pinned one has the three translations only.

??? info "Buttons and settings"

    --8<-- "reference/structural-analysis.md:structural-analysis-structural-boundary-conditions"


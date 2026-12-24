---
shots:
- id: 36-1-05
  file: ../images/36-1-05-dates-after-commit.png
  kind: ui
  status: manual
- id: 36-1-01
  file: ../images/36-1-01-crew-derived-work.png
  kind: ui
  status: recipe
  checkpoint: 36-work-schedule
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.resource as RA, ifcopenshell.api.pset as PA, ifcopenshell.api.sequence as SA
    f = tool.Ifc.get()
    task = next(t for t in f.by_type("IfcTask") if t.Identification == "A40")
    crew = RA.add_resource(f, ifc_class="IfcCrewResource", name="Masonry crew")
    lab = RA.add_resource(f, parent_resource=crew, ifc_class="IfcLaborResource", name="Bricklayers")
    lab.PredefinedType = "MASONRY"
    q = RA.add_resource_quantity(f, resource=lab, ifc_class="IfcQuantityTime")
    RA.edit_resource_quantity(f, physical_quantity=q, attributes={"TimeValue": 8.0})
    mat = RA.add_resource(f, parent_resource=crew, ifc_class="IfcConstructionMaterialResource", name="Calcium silicate blocks")
    ps = PA.add_pset(f, product=lab, name="EPset_Productivity")
    PA.edit_pset(f, pset=ps, properties={"BaseQuantityConsumed": "P1D", "BaseQuantityProducedName": "NetSideArea",
                                         "BaseQuantityProducedValue": 20.0})
    SA.assign_process(f, relating_process=task, related_object=lab)
    C.tab("SCHEDULING")
    bpy.ops.bim.load_resources()
    rp = tool.Resource.get_resource_props()
    for r in (crew,):
        try:
            bpy.ops.bim.expand_resource(resource=r.id())
        except Exception:
            pass
    rp.active_resource_index = next(i for i, x in enumerate(rp.tree.resources) if x.ifc_definition_id == lab.id())
    rp.should_show_resource_tools = True
    C.open_panels(["BIM_PT_tab_resources"], ["BIM_PT_tab_resources", "BIM_PT_resources"], ["BIM_PT_resource_qtos", "BIM_PT_resource_psets"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_resources"])
    C.pscroll(-3000)
  teardown: |
    for op in ("disable_editing_resource", "disable_resource_editing_ui", "disable_editing_task", "disable_editing_work_schedule"):
        try:
            getattr(bpy.ops.bim, op)()
        except Exception:
            pass
    tool.Resource.get_resource_props().should_show_resource_tools = False
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 36-1-02
  file: ../images/36-1-02-crew-calculated.png
  kind: ui
  status: recipe
  checkpoint: 36-work-schedule
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.resource as RA, ifcopenshell.api.pset as PA, ifcopenshell.api.sequence as SA
    f = tool.Ifc.get()
    task = next(t for t in f.by_type("IfcTask") if t.Identification == "A40")
    crew = RA.add_resource(f, ifc_class="IfcCrewResource", name="Masonry crew")
    lab = RA.add_resource(f, parent_resource=crew, ifc_class="IfcLaborResource", name="Bricklayers")
    lab.PredefinedType = "MASONRY"
    q = RA.add_resource_quantity(f, resource=lab, ifc_class="IfcQuantityTime")
    RA.edit_resource_quantity(f, physical_quantity=q, attributes={"TimeValue": 8.0})
    mat = RA.add_resource(f, parent_resource=crew, ifc_class="IfcConstructionMaterialResource", name="Calcium silicate blocks")
    ps = PA.add_pset(f, product=lab, name="EPset_Productivity")
    PA.edit_pset(f, pset=ps, properties={"BaseQuantityConsumed": "P1D", "BaseQuantityProducedName": "NetSideArea",
                                         "BaseQuantityProducedValue": 20.0})
    SA.assign_process(f, relating_process=task, related_object=lab)
    RA.calculate_resource_work(f, resource=lab)
    lab.Usage.ScheduleUsage = 2.0
    SA.calculate_task_duration(f, task=task)
    C.tab("SCHEDULING")
    bpy.ops.bim.load_resources()
    rp = tool.Resource.get_resource_props()
    for r in (crew,):
        try:
            bpy.ops.bim.expand_resource(resource=r.id())
        except Exception:
            pass
    rp.active_resource_index = next(i for i, x in enumerate(rp.tree.resources) if x.ifc_definition_id == lab.id())
    rp.should_show_resource_tools = True
    C.open_panels(["BIM_PT_tab_resources"], ["BIM_PT_tab_resources", "BIM_PT_resources"], ["BIM_PT_resource_qtos", "BIM_PT_resource_psets"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_resources"])
    C.pscroll(-3000)
  teardown: |
    for op in ("disable_editing_resource", "disable_resource_editing_ui", "disable_editing_task", "disable_editing_work_schedule"):
        try:
            getattr(bpy.ops.bim, op)()
        except Exception:
            pass
    tool.Resource.get_resource_props().should_show_resource_tools = False
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 36-1-03
  file: ../images/36-1-03-task-resources.png
  kind: ui
  status: recipe
  checkpoint: 36-work-schedule
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.resource as RA, ifcopenshell.api.pset as PA, ifcopenshell.api.sequence as SA
    f = tool.Ifc.get()
    task = next(t for t in f.by_type("IfcTask") if t.Identification == "A40")
    crew = RA.add_resource(f, ifc_class="IfcCrewResource", name="Masonry crew")
    lab = RA.add_resource(f, parent_resource=crew, ifc_class="IfcLaborResource", name="Bricklayers")
    lab.PredefinedType = "MASONRY"
    q = RA.add_resource_quantity(f, resource=lab, ifc_class="IfcQuantityTime")
    RA.edit_resource_quantity(f, physical_quantity=q, attributes={"TimeValue": 8.0})
    mat = RA.add_resource(f, parent_resource=crew, ifc_class="IfcConstructionMaterialResource", name="Calcium silicate blocks")
    ps = PA.add_pset(f, product=lab, name="EPset_Productivity")
    PA.edit_pset(f, pset=ps, properties={"BaseQuantityConsumed": "P1D", "BaseQuantityProducedName": "NetSideArea",
                                         "BaseQuantityProducedValue": 20.0})
    SA.assign_process(f, relating_process=task, related_object=lab)
    RA.calculate_resource_work(f, resource=lab)
    lab.Usage.ScheduleUsage = 2.0
    SA.calculate_task_duration(f, task=task)
    C.tab("SCHEDULING")
    ws = f.by_type("IfcWorkSchedule")[0]
    bpy.ops.bim.enable_editing_work_schedule_tasks(work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        bpy.ops.bim.expand_task(task=shell.id())
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == task.id())
    bpy.ops.bim.load_resources()
    rp = tool.Resource.get_resource_props()
    from bonsai.bim.module.cost.data import CostSchedulesData
    def _draw(self, context):
        if not CostSchedulesData.is_loaded:
            CostSchedulesData.load()
    for c in C._registered_panels():
        if C._idname(c).startswith("BIM_PT_work_schedules_cap"):
            c.draw = _draw
    C.open_panels(["BIM_PT_tab_sequence"], ["BIM_PT_tab_sequence", "BIM_PT_work_schedules", "BIM_PT_task_icom"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_task_icom"], keep=["BIM_PT_work_schedules"])
    C.pscroll(-3000)
  teardown: |
    for op in ("disable_editing_resource", "disable_resource_editing_ui", "disable_editing_task", "disable_editing_work_schedule"):
        try:
            getattr(bpy.ops.bim, op)()
        except Exception:
            pass
    tool.Resource.get_resource_props().should_show_resource_tools = False
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 36-1-04
  file: ../images/36-1-04-task-duration.png
  kind: ui
  status: recipe
  checkpoint: 36-work-schedule
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.resource as RA, ifcopenshell.api.pset as PA, ifcopenshell.api.sequence as SA
    f = tool.Ifc.get()
    task = next(t for t in f.by_type("IfcTask") if t.Identification == "A40")
    crew = RA.add_resource(f, ifc_class="IfcCrewResource", name="Masonry crew")
    lab = RA.add_resource(f, parent_resource=crew, ifc_class="IfcLaborResource", name="Bricklayers")
    lab.PredefinedType = "MASONRY"
    q = RA.add_resource_quantity(f, resource=lab, ifc_class="IfcQuantityTime")
    RA.edit_resource_quantity(f, physical_quantity=q, attributes={"TimeValue": 8.0})
    mat = RA.add_resource(f, parent_resource=crew, ifc_class="IfcConstructionMaterialResource", name="Calcium silicate blocks")
    ps = PA.add_pset(f, product=lab, name="EPset_Productivity")
    PA.edit_pset(f, pset=ps, properties={"BaseQuantityConsumed": "P1D", "BaseQuantityProducedName": "NetSideArea",
                                         "BaseQuantityProducedValue": 20.0})
    SA.assign_process(f, relating_process=task, related_object=lab)
    RA.calculate_resource_work(f, resource=lab)
    lab.Usage.ScheduleUsage = 2.0
    SA.calculate_task_duration(f, task=task)
    C.tab("SCHEDULING")
    ws = f.by_type("IfcWorkSchedule")[0]
    bpy.ops.bim.enable_editing_work_schedule_tasks(work_schedule=ws.id())
    shell = next(x for x in f.by_type("IfcTask") if x.Name == "Shell and core")
    tp = tool.Sequence.get_task_tree_props()
    if not any(x.ifc_definition_id != shell.id() for x in tp.tasks):
        bpy.ops.bim.expand_task(task=shell.id())
    wp = tool.Sequence.get_work_schedule_props()
    wp.active_task_index = next(i for i, x in enumerate(tp.tasks) if x.ifc_definition_id == task.id())
    bpy.ops.bim.load_resources()
    rp = tool.Resource.get_resource_props()
    bpy.ops.bim.enable_editing_task_time(task=task.id())
    C.open_panels(["BIM_PT_tab_sequence"], ["BIM_PT_tab_sequence", "BIM_PT_work_schedules"], ["BIM_PT_task_icom", "BIM_PT_task_qtos", "BIM_PT_work_schedule_psets", "BIM_PT_animation_tools"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_work_schedules"])
    C.pscroll(-3000)
  teardown: |
    for op in ("disable_editing_resource", "disable_resource_editing_ui", "disable_editing_task", "disable_editing_work_schedule"):
        try:
            getattr(bpy.ops.bim, op)()
        except Exception:
            pass
    tool.Resource.get_resource_props().should_show_resource_tools = False
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [43 · Work schedules, crews, resources and 4D](../../v1-5-part-06/043.md).


# 36.1 Resources and crews

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Chapter 36 typed each task's duration by hand: ten days for the Level 1 walls because that felt right. A contractor works it out instead: so many square metres of wall, built by a crew that lays so many square metres a day. IFC can hold that reasoning as **construction resources**, and Bonsai can do the arithmetic.

This sub-chapter builds a masonry crew, gives its bricklayers a productivity rate, assigns them to task A40 *Level 1 walls*, and lets Bonsai work out the task's duration. Open [`36-work-schedule.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/36-work-schedule.ifc). Save under another name: the later chapters don't expect resources.

## Kinds of resource

| Class | Is | Measured in |
| --- | --- | --- |
| `IfcCrewResource` | A team that holds other resources | What's in it |
| `IfcLaborResource` | People: bricklayers, carpenters | Time |
| `IfcConstructionEquipmentResource` | Plant: a crane, a scaffold, a mixer | Time |
| `IfcConstructionMaterialResource` | Bulk material used up by the work: blocks, concrete, mortar | Volume, weight or count |
| `IfcConstructionProductResource` | A product the work uses but doesn't build in, such as formwork | Count |
| `IfcSubContractResource` | Work bought in as a package | Money |

Only labour and equipment make a task take longer or shorter, and in Bonsai's editor only they get the controls to edit a productivity rate. A crew gathers them, so a schedule or a cost plan can refer to "the masonry crew" as one thing.

## Build the crew

All of this happens in *Construction Scheduling › Resources*.

1. Click the pencil (**Load Resources**), then **Add Crew**. Double-click the new crew's name and call it *Masonry crew*.
2. With the crew highlighted, click **Labor** in the row of resource types: a labour resource appears inside the crew. Name it *Bricklayers*.
3. Highlight the crew again and click **Material**. Name it *Calcium silicate blocks*.
4. Highlight *Bricklayers* and click the pencil above the list (**Enable Editing Resource**). Set **PredefinedType** to `MASONRY` and click the tick.

## Give the bricklayers a productivity rate

A productivity rate says how much of a quantity a resource produces in a given time. The quantity is named after the base quantities Bonsai calculates for the elements a task builds ([Chapter 34](../34-quantity-takeoff.md)): for walls, `NetSideArea` is the wall area to build, openings left out.

1. With *Bricklayers* highlighted (the labour resource, not the crew), click **Resource Tools**.
2. Click **+** beside *No productivity data found* (**Add Productivity**). Bonsai adds an empty rate, stored in a property set on the resource, `EPset_Productivity`.
3. Click the pencil beside it (**Edit Productivity**). In the dialog, set **Quantity** to 20 and `NetSideArea`, the square metres one gang builds, and **Time** to 1 day (D), the time that takes. Click **OK**.

The tools now show the rate, and **Schedule Work** as *None h\**: there's nothing to work from yet, because the bricklayers aren't assigned to a task.

![Screenshot 36-1-01 · The masonry crew, with the bricklayers' productivity: 20 m² of NetSideArea a day](../images/36-1-01-crew-derived-work.png){ width="610" }

In IFC, a crew can carry a rate too, and labour and equipment inside it without one of their own use the crew's, shown with an asterisk. You may meet that in a file from elsewhere. But Bonsai 0.9.0post1 only offers **Edit Productivity** on labour and equipment, so in this exercise the rate goes on *Bricklayers*. The crew's work is then the sum of what its labour and equipment do on the task.

## Assign the bricklayers to a task

1. In *Work Schedules*, open the schedule's tasks and highlight A40 *Level 1 walls*.
2. With *Bricklayers* still highlighted in the Resources panel, click **+** beside **Resources** in *Task ICOM*.

![Screenshot 36-1-03 · Task A40 with its outputs, the four Level 1 walls, and its resource, the bricklayers](../images/36-1-03-task-resources.png){ width="610" }

The task's **Outputs** are the four Level 1 walls Chapter 36 assigned: that's what the bricklayers will build.

## Let Bonsai work it out

1. Back in *Resources*, with *Bricklayers* highlighted, click the calculator beside **Schedule Work** (**Calculate Resource Work**). Bonsai adds up the `NetSideArea` of the task's four walls (175.4 m²) and divides by the rate: 175.4 ÷ 20 = about 8.8 days of work.
2. Set **Schedule Usage** to 2: two gangs of bricklayers.

    ![Screenshot 36-1-02 · The bricklayers' work, calculated, and their usage set to 2](../images/36-1-02-crew-calculated.png){ width="610" }

3. In *Task ICOM*, click the calculator beside **Resources** (**Calculate Task Duration**). Bonsai divides each labour or equipment resource's work by its usage and takes the longest: 8.8 ÷ 2 = 4.4 days, rounded up to whole days, 5.

    ![Screenshot 36-1-04 · A40's time data: ScheduleDuration is now 5 days. Its start and finish haven't moved yet](../images/36-1-04-task-duration.png){ width="610" }

4. Commit the new duration: click the clock icon (*Task Time*) for A40, check that **ScheduleDuration** reads 5 days, and click the tick to save it.
5. Click **Re-calculate Schedule** to move the dates ([Chapter 36](index.md#calculate-the-dates)). A40 now finishes a week earlier, and so does everything after it on the critical path.
6. Check both dates in A40's *Task Time*: **ScheduleFinish** and **EarlyFinish** should both read 9 April 2027, and A100's both 28 May 2027. If only **EarlyFinish** has moved (and **ScheduleFinish** still says 16 April), the duration wasn't committed in step 4: do it, then recalculate again.

![Screenshot 36-1-05 · A40 before and after committing its 5-day duration and re-calculating, and the downstream A100](../images/36-1-05-dates-after-commit.png){ width="900" }

A working day is 8 hours unless the schedule's `Pset_WorkControlCommon.WorkDayDuration` says otherwise.

## Fix a figure

Each calculated figure has a lock beside it (**Constrain Resource Work**). Lock the work, and **Calculate Resource Work** leaves it alone, so a figure agreed with the contractor survives later recalculation. The calculator beside **Schedule Usage** (**Calculate Resource Usage**) works the other way: from the work and the task's fixed duration, how many gangs are needed.

## Costs from resources

Resources can carry rates too: highlight one, click the disc (**Enable Editing Resource Costs**), and add a cost value, such as an hourly rate for the bricklayers. A cost item in [Chapter 35's](../35-cost-schedules.md) cost schedule can then be priced from the resources assigned to it, with the disc in its **Resources** list (**Calculate Cost Item Resource Value**). [Reference › Resources](../../reference/costing-and-scheduling.md#resources) shows every resource field.

## Common problems

**Calculate Resource Work does nothing.** The resource has no productivity rate, or isn't assigned to a task, or the task's outputs don't have the named quantity. Run the quantity take-off on them ([Chapter 34](../34-quantity-takeoff.md)) and check the quantity's name, which is case-sensitive.

**Calculate Task Duration does nothing.** None of the task's resources has any work yet. Calculate their work first.

**The duration came out much too long.** The usage is empty, which counts as 1. Set how many gangs or machines work at once.

**The dates didn't change.** Durations don't move dates by themselves: click **Re-calculate Schedule**.

**The Labor button is missing.** A subcontract is highlighted; nothing can go inside one. Highlight a crew or nothing.

Next: [Chapter 37](../37-structural-analysis.md) derives a structural analysis model from the building's columns, beams, walls and slabs.

---
shots:
- id: 36-01
  file: ../images/36-01-task-outputs.png
  kind: ui
  size: [1200, 510]
  status: recipe
  checkpoint: 36-work-schedule
  crop: [3235, 1743, 3835, 1998]
  teardown: C.restore_panels()
  setup: |
    C.restore_panels()
    schedule = [s for s in tool.Ifc.get().by_type("IfcWorkSchedule") if s.Name == "Construction programme"][0]
    bpy.ops.bim.enable_editing_work_schedule_tasks(work_schedule=schedule.id())
    tasks = bpy.context.scene.BIMTaskTreeProperties.tasks
    bpy.context.scene.BIMWorkScheduleProperties.active_task_index = [i for i, t in enumerate(tasks) if t.identification == "A20"][0]
    C.open_panels(["BIM_PT_task_icom"], {"BIM_PT_task_icom"})
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.pscroll(60)
- id: 36-02
  file: ../images/36-02-task-list.png
  kind: ui
  size: [1224, 1130]
  status: recipe
  checkpoint: 36-work-schedule
  crop: [3228, 1225, 3840, 1790]
  wait: 4
  teardown: C.close_popups()
  setup: |
    C.restore_panels()
    schedule = [s for s in tool.Ifc.get().by_type("IfcWorkSchedule") if s.Name == "Construction programme"][0]
    bpy.ops.bim.enable_editing_work_schedule_tasks(work_schedule=schedule.id())
    bpy.ops.bim.setup_default_task_columns()   # Start, Finish and Duration
    bpy.context.scene.BIMWorkScheduleProperties.active_task_index = 0
    C.tab("SCHEDULING")
    C.properties_width(610)
    C.pscroll_end()

    # Drag the task list's grip down so all eleven tasks show, as a reader would.
    steps = [("MOUSEMOVE", "NOTHING", 317), ("LEFTMOUSE", "PRESS", 317)]
    steps += [("MOUSEMOVE", "NOTHING", 317 - k * 20) for k in range(1, 10)]
    steps += [("LEFTMOUSE", "RELEASE", 137)]


    def step(i=0):
        def run():
            win, screen = C._ws()
            kind, value, y = steps[i]
            win.event_simulate(type=kind, value=value, x=3545, y=y)
            if i + 1 < len(steps):
                bpy.app.timers.register(step(i + 1), first_interval=0.05)
            else:
                bpy.app.timers.register(lambda: (C.close_popups(), C.pscroll_end(), None)[2], first_interval=0.3)
            return None
        return run


    bpy.app.timers.register(step(), first_interval=0.5)
- id: 36-03
  file: ../images/36-03-gantt.png
  kind: ui
  size: [2000, 340]
  status: recipe
  checkpoint: 36-work-schedule
  image: true
  wait: 120
  teardown: 'tool.Web.kill_websocket_server()

    '
  setup: |
    import os, subprocess, threading
    # Schedule tools > Generate Gantt, but with the web page shot in a headless browser rather than
    # opened in the reader's browser: start Bonsai's web server, keep sending it the chart, and let the
    # headless page pick it up when it connects.
    schedule = [s for s in tool.Ifc.get().by_type("IfcWorkSchedule") if s.Name == "Construction programme"][0]
    web = tool.Web.get_web_props()
    if not web.webserver_port:
        web.webserver_port = tool.Web.generate_port_number()
    port = web.webserver_port
    if tool.Web.is_port_available(port):
        tool.Web.start_websocket_server(port)
    if not web.is_connected:
        tool.Web.connect_websocket_server(port)
    tool.Web.send_theme_data()
    gantt = {"tasks": tool.Sequence.create_tasks_json(schedule), "work_schedule": schedule.get_info(recursive=True)}
    state = {"done": False}


    def push():
        if state["done"]:
            return None
        tool.Web.send_webui_data(data=gantt, data_key="gantt_data", event="gantt_data")
        return 0.5


    def shoot():
        browser = next(b for b in C.BROWSERS if os.path.exists(b))
        tmp = os.path.join(C.OUT, "gantt-tmp.png")
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=2000,700", "--virtual-time-budget=10000", f"--screenshot={tmp}",
                        f"http://127.0.0.1:{port}/sequencing"], capture_output=True, timeout=120)
        state["done"] = True
        # Crop to the chart: the page above it (the connected-Blenders list) varies in height, so find
        # the top of the line between the task table and the bars, and cut from just above the title.
        from PIL import Image
        page = Image.open(tmp).convert("RGB")
        grey = page.convert("L")
        top = min(y for x in range(900, 1200) for y in range(100, 650)
                  if grey.getpixel((x, y)) > 150 and grey.getpixel((x, y + 6)) > 150 and grey.getpixel((x + 2, y + 3)) < 100)
        page.crop((0, top - 34, 2000, top + 306)).save(os.path.join(C.OUT, "shot-36-03-crop.png"))
        os.remove(tmp)
        os.replace(os.path.join(C.OUT, "shot-36-03-crop.png"), os.path.join(C.OUT, "shot-36-03.png"))


    bpy.app.timers.register(push)
    threading.Thread(target=shoot, daemon=True).start()
- id: 36-04
  file: ../images/36-04-snapshot.png
  kind: ui
  size: [900, 691]
  status: recipe
  checkpoint: 36-work-schedule
  crop: [1325, 665, 2615, 1655]
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    for e in tool.Ifc.get().by_type("IfcSpace") + tool.Ifc.get().by_type("IfcGrid") + tool.Ifc.get().by_type("IfcGridAxis"):
        o = tool.Ifc.get_object(e)
        if o:
            o.hide_set(True)
    for o in bpy.context.view_layer.objects:
        element = tool.Ifc.get_entity(o)
        if element and element.is_a("IfcGridAxis"):
            o.hide_set(True)
    C.restore_panels()
    schedule = [s for s in tool.Ifc.get().by_type("IfcWorkSchedule") if s.Name == "Construction programme"][0]
    bpy.ops.bim.enable_editing_work_schedule_tasks(work_schedule=schedule.id())
    props = bpy.context.scene.BIMWorkScheduleProperties
    props.visualisation_start = "2027-04-21"   # Animation Tools › Snapshot Settings
    bpy.ops.bim.visualise_work_schedule_date(work_schedule=schedule.id())
    C.properties_width(610)
    C.view((9, 6, 4.5), azimuth=-28, elevation=24, distance=34, overlays=False)


    def object_colours():
        # The snapshot colours objects; show object colours (set after the setup, as in 26-03).
        win, area, region = C.v3()
        area.spaces[0].shading.color_type = "OBJECT"


    bpy.app.timers.register(object_colours, first_interval=0.5)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [43 · Work schedules, crews, resources and 4D](../../v1-5-part-06/043.md).

# 36. Work schedules and 4D

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

A construction programme says *when*; the model says *what*. Link the two and every task knows which elements it builds, every element knows when it appears, and you can watch the building go up. In this chapter you'll write a shell-and-core programme for the reference building, calculate its dates and critical path, view it as a Gantt chart and as a 4D snapshot and animation, and export it for Microsoft Project.

## Concepts

| IFC entity | What it is | In this chapter |
| --- | --- | --- |
| `IfcWorkSchedule` | One programme. Its predefined type says which kind: `PLANNED`, `BASELINE` or `ACTUAL` | "Construction programme", `PLANNED` |
| `IfcTask` | One activity. Tasks nest: a summary task with children | "Shell and core" with ten tasks |
| `IfcTaskTime` | A task's duration and its start and finish dates | 5 days, 1 March to 5 March 2027 |
| `IfcRelSequence` | A dependency between two tasks, usually finish-to-start | The Level 1 slab can't start until the ground floor walls finish |
| `IfcWorkCalendar` | Working days and hours | Monday to Friday |
| Outputs | The elements a task produces | The ground floor slab task outputs the ground floor slab |

A task's **outputs** are what makes this 4D: they link the programme to the model. **Inputs** are the opposite, the elements a task uses up or removes, for demolition and temporary works.

## Create the schedule

If you're starting here, open [`35-costs.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/35-costs.ifc).

1. Open the **Costing and Scheduling** tab and scroll to **Construction Scheduling › Work Schedules**.
2. Click the **+**. Name the schedule `Construction programme`, choose **PLANNED** as the type, and click **OK**.
3. Click the schedule's pencil icon and set **StartTime** to `2027-03-01`. Confirm with the tick.
4. Click the tasks icon (the first icon) next to the schedule to edit its tasks.

### Set up the calendar

Without a calendar, a five-day task runs over the weekend.

1. In **Work Calendars**, click the **+** and name the calendar `5-day week`.
2. Click the calendar's grid icon to edit its times, then **Add Work Time**.
3. On the new work time, choose **WEEKLY** as the recurrence type and click the **+**. Tick Monday to Friday, and save the work time with its tick.

Bonsai uses 09:00 to 17:00 as the working day unless you add time periods.

## Add the tasks

The programme is one summary task, *A Shell and core*, with ten tasks under it:

| ID | Task | Duration (working days) | Outputs | Follows |
| --- | --- | --- | --- | --- |
| A10 | Ground floor slab | 5 | Ground floor slab | |
| A20 | Ground floor walls and frame | 15 | Ground floor walls, columns, beam, stair flight | A10 |
| A30 | Level 1 slab | 5 | Level 1 slab | A20 |
| A40 | Level 1 walls | 10 | Level 1 walls | A30 |
| A50 | Level 2 slab | 5 | Level 2 slab | A40 |
| A60 | Level 2 walls | 10 | Level 2 walls | A50 |
| A70 | Roof slab | 5 | Roof slab | A60 |
| A80 | Roof covering | 5 | Roof covering RF-260 | A70 |
| A90 | Windows and doors | 10 | All windows and the door | A60 |
| A100 | Floor finishes and railing | 10 | FL-80 coverings, railing | A80, A90 |

The durations are illustrative.

1. In **Task Tools**, click **Add Summary Task**.
2. Select it and click **Edit**. A row of icons appears for the selected task.
3. Click the pencil. Set **Identification** to `A` and **Name** to `Shell and core`, and confirm.
4. Click the calendar icon (the square, *Task Calendar*), choose `5-day week` and confirm. Child tasks use their parent's calendar.
5. With A selected, click **Add** ten times. For each new task, set **Identification**, **Name** and **PredefinedType** `CONSTRUCTION` with the pencil.
6. Click the clock icon (*Task Time*) for each task and set **ScheduleDuration** to its duration, for example `5` days. For A10, also set **ScheduleStart** to `2027-03-01`.

### Assign the outputs

For each task:

1. Select the task in the list.
2. Select its elements in the viewport. Searches from [Chapter 27](../../part-4-data/27-bulk-editing.md) help: `IfcWall` on the *Ground Floor* storey, or `IfcWindow + IfcDoor`.
3. Open **Task ICOM** below the task list and click the **+** next to **Outputs**.

![Screenshot 36-01 · Task ICOM: the outputs of the ground floor walls and frame task](../images/36-01-task-outputs.png){ width="610" }

The furniture, spaces and grid aren't built by any task: the counter is fit-out, and spaces and grids aren't physical. Use **Schedule tools › Select Unassigned** to find elements that no task outputs, and decide for each whether it should be.

### Link the tasks

1. Select A20 and click the tracking icon (*Task Sequence*) in the **Edit** row. Arrows appear on the other rows.
2. On A10's row, click the left arrow: A10 becomes a **predecessor** of A20.
3. Repeat for every dependency in the *Follows* column.

The default relationship is **finish-to-start** with no lag: the second task starts when the first finishes. Start-to-start, finish-to-finish and lags, such as curing time after a slab pour, are set on the relationship itself.

### Calculate the dates

Click **Schedule tools › Re-calculate Schedule**. Bonsai works forward from A10's start through the dependencies, skipping weekends with the calendar, and marks the critical path:

![Screenshot 36-02 · The task list with calculated dates](../images/36-02-task-list.png){ width="610" }

| ID | Start | Finish |
| --- | --- | --- |
| A10 | Mon 1 Mar 2027 | Fri 5 Mar |
| A20 | Mon 8 Mar | Fri 26 Mar |
| A30 | Mon 29 Mar | Fri 2 Apr |
| A40 | Mon 5 Apr | Fri 16 Apr |
| A50 | Mon 19 Apr | Fri 23 Apr |
| A60 | Mon 26 Apr | Fri 7 May |
| A70 | Mon 10 May | Fri 14 May |
| A80 | Mon 17 May | Fri 21 May |
| A90 | Mon 10 May | Fri 21 May |
| A100 | Mon 24 May | Fri 4 Jun |

The summary task spans 70 working days, 1 March to 4 June. Every task is **critical**, with zero float: A90's ten days run alongside A70 and A80's ten, so both paths into A100 are equally long. Lengthen A90 by a day and it alone sets the finish date.

!!! note "Re-calculate after every change"
    Dates aren't recalculated automatically. Change a duration or a dependency, then click **Re-calculate Schedule**.

## View the Gantt chart

Click **Schedule tools › Generate Gantt**. Bonsai starts its local web interface and opens the chart in your browser:

![Screenshot 36-03 · The programme as a Gantt chart in Bonsai's web interface](../images/36-03-gantt.png)

Bars of critical tasks are red; in this programme, all of them. Switch between day, week and month views at the top, and use **Print** at the bottom for a PDF. The chart is a view of the IFC data: edit the programme in Blender and generate it again.

## 4D: see the model on a date

!!! warning "4D changes your Blender scene"
    The snapshot, the animation and **Reset Animation** all work on the Blender objects of the IFC elements: they hide and show them, colour them, and add and clear keyframes. Reset doesn't put back what was there before: it clears the animation and colours and shows the elements again. If any object in this file has animation, colours or visibility of its own that you care about, do 4D in a separate session on a copy, not in the file you model in. The IFC data itself isn't changed.

### Snapshot

1. Open **Animation Tools** and expand **Snapshot Settings**.
2. Set the date of the snapshot to `2027-04-21`, and click **Create SnapShot**.

![Screenshot 36-04 · The model on 21 April 2027: the Level 2 slab under construction](../images/36-04-snapshot.png){ width="560" }

Elements of tasks that haven't started are hidden, elements under construction are orange, and completed ones green. On 21 April the ground floor and Level 1 are done, and the Level 2 slab (A50) is being built. Elements outside the schedule stay white; the snapshot above hides the spaces and grid for clarity.

### Animation

1. In **Animation Settings**, click **Guess** to take the date range from the schedule: 1 March to 4 June 2027.
2. Leave the speed at its default, **24 frames per week** of programme.
3. Click **Create Animation**.

Bonsai keyframes every element's visibility and colour: 327 frames, about 14 seconds at 24 fps. Press ++space++ in the viewport to play it. Each element appears in green when its task starts and fades to its normal colour as the task finishes. **Add Camera** adds a camera for rendering the animation to a video with Blender's usual render settings.

!!! warning "Reset before you carry on modelling"
    The snapshot and the animation hide elements and colour them with keyframes. Click **Reset Animation** when you're done, or elements stay hidden and the viewport stays in object colours. Reset clears every keyframe on the elements, the animation's and any you set yourself, and sets their colours and visibility back to plain. Reset Animation leaves behind the date counter, a text object named `Timeline`: delete it in the Outliner. It's a Blender object only, not part of the IFC.

## Exchange with scheduling software

Planners rarely build programmes in Blender. Bonsai reads and writes their formats:

| Format | Import | Export |
| --- | --- | --- |
| Primavera P6 (XML and XER) | Yes | P6 XML |
| Microsoft Project XML | Yes | Yes |
| Asta Powerproject (PP) | Yes | No |
| CSV | Yes | No |

They're in Blender's **File** menu: **File › Import** has *Work Schedule (.csv)*, *P6 (.xml)*, *P6 (.xer)*, *Powerproject (.pp)* and *Microsoft Project (.xml)*; **File › Export** has *P6 (.xml)* and *Microsoft Project (.xml)*. The CSV import is also the icon next to the **+** in *Work Schedules*.

The programme exported with **File › Export › Microsoft Project (.xml)** is in the repository as [`construction-programme.xml`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/schedules/construction-programme.xml). It carries the tasks, durations, dates, dependencies, critical flags and the 5-day calendar. It doesn't carry the outputs: the link to the model lives only in the IFC. The export takes the file's first work schedule, whichever one is being edited.

An imported programme has no outputs. The workflow is: import the planner's programme once, and assign outputs in Bonsai.

!!! danger "Importing again adds a second schedule"
    Importing an updated programme doesn't update the schedule you have. It adds a new one beside it. Importing `construction-programme.xml` into this chapter's checkpoint leaves two schedules and 22 tasks: the old one with all 34 outputs, the new one with none. And the 4D tools then show whichever schedule you pick, perhaps the one with no outputs.

    So when the planner sends new dates, work on a copy. Either update the dates of the existing tasks from the planner's programme, matching each task by its identification (A10, A20 and so on, which must be unique), or import the new programme and move the outputs to it deliberately, then delete the old schedule. Afterwards check that there's one schedule, with its 11 tasks and 34 outputs: A20 should have eight and A90 nine.

## The scheduling panels in full

### Work Plans

A work plan groups several work schedules, for example a main contractor's programme with its subcontractors'. *N Work Plans Found* (or *No Work Plans found.*) with **+** adds one. Each plan has a **pencil** for its attributes, a schedules icon to assign work schedules to it from a drop-down (or *No schedules found. See Work Schedule Panel*), and **X**.

### Work Schedules

**Schedule rows.** *N Work Schedules Found* (or *No Work Schedules found.*), **+** and the CSV **import** icon. Each schedule shows *name[type]* with:

| Button | What it does |
| --- | --- |
| Tasks icon | Opens the schedule's tasks |
| Pencil | Edits its attributes, such as **Name**, **PredefinedType** and **StartTime** |
| Duplicate (**Copy Work Schedule**) | Copies the schedule with its tasks |
| **X** | Deletes it |

**While the tasks are open**, the schedule row has **Cancel**, and below it:

- **Schedule tools**: **Generate Gantt**, **Re-calculate Schedule**, **Select Assigned** (every element the schedule's tasks output) and **Select Unassigned**. For a `PLANNED` schedule there is also a **Baselines** toggle. **Add Baseline** saves a named copy of the current dates; each baseline has **Compare** (a Gantt chart of the baseline against the current programme), **Display Schedule** and **X**.
- **Settings › Schedule Columns**: adds columns to the task list. **Setup Default Columns** adds start, finish and duration. Otherwise choose a kind (task, task time or other), an attribute, and **+**. Each column has a sort icon; the arrows beside **+** reverse the sort.

**Task Tools.** **Add Summary Task**, **Expand All** and **Contract All**. For the highlighted task: **Add** (a child), **Copy** and **Delete**, and **Edit**, which shows:

| Button | What it does |
| --- | --- |
| **Select Elements** | Selects the task's outputs. The eye icon beside it, **Auto Select**, does this whenever you click a task |
| Sort (**Enable Reorder**) | Shows up and down arrows on the rows |
| Tracking (**Task Sequence**) | Shows the task's **Predecessors** and **Successors**, and arrows on the other rows to add them (below) |
| Clock (**Task Time**) | Edits **ScheduleStart**, **ScheduleDuration**, **ScheduleFinish** and the other time attributes |
| Square (**Task Calendar**) | Assigns a calendar from a drop-down, or shows the assigned one with **X**. With no calendars: *Must Create a Calendar First* |
| Pencil | Edits the task's attributes, such as **Identification**, **Name** and **PredefinedType**. Tick boxes appear on the other rows; the **copy** icon beside an attribute copies its value to the ticked tasks |

**The task list.** **ID**, **Name** and your columns. A value with an asterisk, such as `2027-03-08*`, is derived: worked out from the children or the dependencies rather than stored on the task.

**Sequences.** In sequence mode, each predecessor and successor is listed with its ID, name and **SequenceType** (finish-to-start and so on). For each: **Edit Sequence** (the type), **Add Time Lag** or **Edit Time Lag** (a lag such as `P2D`, two days), **X** to remove the lag, and **X** to remove the link. On the other rows, the left arrow makes that task a predecessor and the right arrow a successor; click again to remove it.

### Task ICOM

For the highlighted task, three columns:

- **Inputs (n)**: elements the task uses up or removes. **+** assigns the selected elements, minus removes them, the arrow selects them, and the list icon includes nested tasks' inputs.
- **Resources (n)**: the resource highlighted in *Resources* is assigned with **+**. The thermometer icon (**Calculate Task Duration**) sets the task's duration from its resources' work. The pen on each row jumps to the resource.
- **Outputs (n)**: elements the task builds, with the same buttons as inputs.

### Work Calendars

*N Work Calendars Found* (or *No Work Calendars found.*) and **+**. Each calendar has a **pencil** for its name, a **grid** icon for its times, and **X**. In the times:

- **Add Work Time** and **Add Exception Time** (holidays, shutdowns). Each time has a name, optional start and finish dates, a pencil and an **X**.
- Editing a time, a recurrence drop-down and **+**: *Daily*, *Weekly*, *Monthly on Specified Date*, *Monthly on Specified Weekday*, *Yearly on Specified Date* or *Yearly on Specified Weekday*. Each shows the boxes it needs: day numbers, weekdays, months, a **Position** (such as the 1st), an **Interval** (every *n*) and **Occurrences** (how many times).
- Time periods: a start and end time and **+**, for working hours other than 09:00 to 17:00.

### Animation Tools

Two toggles show **Animation Settings** and **Snapshot Settings**. At the top, **Add Camera** and **Reset Animation**.

**Animation Settings**:

- **Start Date** and **Finish Date** buttons open a date picker; **Guess** takes them from the schedule.
- **Speed Settings**: *Frame-based* (frames per period of real time), *Duration-based* (video seconds per period of real time) or *Multiplier* (times real speed).
- **Task Bars**: **Enable Selection** adds a tick box to each task row; **Generate bars** draws a 3D bar in the Viewport for each ticked task, coloured by **color_progress** and **color_full**.
- **Color Scheme**: one saved in *Animation Color Scheme*, or *No Color Scheme Saved*.
- **Create Animation**.

**Snapshot Settings**: a **Date** button for the date picker, and **Create SnapShot**.

### Animation Color Scheme

How elements look in the animation, by task type. **Load default** fills in Bonsai's scheme; **Save Scheme** stores your edits in the IFC file and **Load Scheme** brings a saved one back. **INPUT COLORS** and **OUTPUT COLORS** list a colour per task type (*CONSTRUCTION*, *DEMOLITION*, *MOVE* and so on). Not shown in IFC2X3 projects.

### 4D Tools

**Load Tasks** lists the tasks that use the selected element: **Product Input Tasks** and **Product Output Tasks**, with a pen on each to highlight the task. Tick **Filter by Active Schedule** to list only the open schedule's tasks.

### Status

The **Status** panel, in the same tab, filters the Viewport by construction status, for renovation work. Click **Enable Status Filters**, and it lists *No Status*, **NEW**, **EXISTING**, **DEMOLISH**, **TEMPORARY**, **OTHER**, **NOTKNOWN** and **UNSET**, with icons showing which statuses the active element and the model use. Each status has an **eye** to show or hide its elements, an **arrow** to select them, and a **brush** to give the selected elements that status (++alt++-click removes it). The status is written to the element's `Pset_…Common.Status`, or to `EPset_Status` if its class has no common set. The refresh icon re-reads the statuses and the cross turns the filter off.

## Common problems

**Dates don't change after editing a task.**
: Click **Re-calculate Schedule**.

**Tasks run over weekends.**
: The task, or its summary task, has no calendar.

**An element never appears in the animation, or is always there.**
: It isn't an output of any task. Use **Select Unassigned**.

**Elements are missing after a snapshot.**
: Click **Reset Animation**.

## Checkpoint

[`36-work-schedule.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/36-work-schedule.ifc): everything from Chapter 35, with the "Construction programme" work schedule, its eleven tasks, dependencies, outputs and the 5-day calendar.

## Next

[36.1 Resources and crews](1-resources-and-crews.md) works out a task's duration from a crew's productivity instead of typing it. Then [Chapter 37](../37-structural-analysis.md) derives a structural analysis model from the building's columns, beams, walls and slabs.

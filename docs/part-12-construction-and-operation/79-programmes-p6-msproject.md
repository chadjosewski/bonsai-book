---
shots:
- id: 79-01
  file: images/79-01-critical-path-forecast.svg
  kind: diagram
  status: manual
  note: project/harbour/programme/gantt.py, on ARC-27-programme.ifc and progress-2027-07-30.csv
- id: 79-02
  file: images/79-02-cash-flow-two-programmes.svg
  kind: diagram
  status: manual
  note: project/harbour/costs/cash_flow_chart.py, on ARC-27-programme.ifc
- id: 79-03
  file: images/79-03-two-schedules.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-27-programme
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 3
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(1000)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_schedules'], ['BIM_PT_animation_tools', 'BIM_PT_task_icom', 'BIM_PT_task_qtos', 'BIM_PT_work_schedule_psets', 'BIM_PT_work_plans', 'BIM_PT_work_calendars', 'BIM_PT_status'])
    o = C.obj("IfcWall"); C.select(o)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_schedules'])
    C.pscroll(-3000)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [90 · Importing programmes from P6 and Microsoft Project](../v1-5-part-11/090.md).

# 79. Construction programmes from P6 and Microsoft Project

--8<-- "tested-on.md"

The programme of Chapter 78 is the architect's tender-stage view. Once a contractor is appointed, the programme is theirs: their planner runs it in Oracle Primavera P6 or Microsoft Project, revises it every month, and nobody will retype it into Bonsai. But 4D, the cash flow and the site's progress records all need it in the model, linked to the elements. In this chapter you'll send the tender programme to the planner in both formats, bring back their first issue, in which the envelope takes ten days longer, and link it to the model without losing the work of Chapter 78. By the end you'll have `ARC-27-programme.ifc`, with both programmes in it.

## Concepts

### What travels, and what doesn't

| | In the planner's file | In the IFC |
| --- | --- | --- |
| Tasks, with names, durations, dates | Yes | Yes: `IfcTask` with `IfcTaskTime` |
| Dependencies, with their type and lag | Yes | Yes: `IfcRelSequence` |
| The work breakdown, task within task | Yes | Yes: nested tasks |
| Calendars, working times, holidays | Yes, in each tool's own way | Yes: `IfcWorkCalendar` |
| Resources and costs | Often | Partly |
| **Which elements each task builds** | **No** | Yes: the task's outputs |

The last row is the whole problem. A planner's tool knows nothing about the building's elements, so a programme that comes back from P6 or Project has the planner's tasks and dates but no outputs. The link has to be made again in the model, every time a new issue arrives. Making it by hand once, in Chapter 78, was fine; making it again monthly is the reason to script it.

### Matching tasks

A new issue of the programme has to be matched to the old one task by task, so each new task gets the old task's outputs. There are three ways, in order of reliability:

1. **A code both sides keep**: the activity ID in P6, a WBS code or a custom field in Project. The planner must not change it.
2. **The task's name**, if the planner keeps the names. It works for a programme that's revised, not restructured.
3. **By hand**, for tasks that are new or split: a new task *Building A façade scaffold* has no old task, and its outputs, if any, are assigned in Bonsai.

This chapter matches by name, because Bonsai's Microsoft Project export doesn't write the tasks' identifications, and the planner here only changes durations. On a real project, agree a code at the start, write it into the BIM execution plan, and match on it.

### The formats

| Format | Tool | Bonsai | IfcOpenShell |
| --- | --- | --- | --- |
| Microsoft Project XML (`.xml`) | Microsoft Project, and many others that read it | *File › Import* and *File › Export* | `ifc4d.msp2ifc`, `ifc4d.ifc2msp` |
| P6 XML (`.xml`) | Oracle Primavera P6 | *File › Import* and *File › Export* | `ifc4d.p62ifc`, `ifc4d.ifc2p6` |
| P6 XER (`.xer`) | Oracle Primavera P6's own export | *File › Import* only | `ifc4d.p6xer2ifc` |
| Powerproject (`.pp`) | Elecosoft Powerproject | *File › Import* only | `ifc4d.pp2ifc` |

Ask the planner which their tool exports reliably, and test one round trip before the first real issue.

## Send the tender programme

Open `ARC-26-costs.ifc`. In *File › Export*, choose **Microsoft Project (.xml)** and save `RHQ-programme.xml`. Do the same with **P6 (.xml)** for a planner on Primavera.

The same from a script, from `project/harbour/`, with IfcOpenShell's `ifc4d` package (`pip install ifc4d`):

```python
import ifcopenshell
from ifc4d.ifc2msp import Ifc2Msp

exporter = Ifc2Msp()
exporter.file = ifcopenshell.open("ARC-26-costs.ifc")
exporter.work_schedule = exporter.file.by_type("IfcWorkSchedule")[0]
exporter.xml = "RHQ-programme.xml"
exporter.execute()
print("written", exporter.xml)
```

The file has the fifteen tasks with their dates and durations, `PT320H0M0S` for the basement's 40 days of 8 hours, their predecessors, and the Monday-to-Friday calendar. For P6:

```python
import datetime
import ifcopenshell
from ifc4d.ifc2p6 import Ifc2P6

exporter = Ifc2P6()
exporter.file = ifcopenshell.open("ARC-26-costs.ifc")
exporter.work_schedule = exporter.file.by_type("IfcWorkSchedule")[0]
exporter.xml = "RHQ-programme-P6.xml"
exporter.holiday_start_date = datetime.date(2027, 1, 1)    # P6 wants every holiday listed in a range
exporter.holiday_finish_date = datetime.date(2028, 12, 31)
exporter.execute()
print("written", exporter.xml)
```

P6 can't read a calendar's pattern, such as *every Saturday and Sunday*, so the export lists each non-working day between the two dates you give it: 210 weekend days from 2027 to 2028. Give a range that covers the programme and its likely overrun.

## Bring back the planner's issue

The planner's first issue, `RHQ-programme-contractor-1.xml` in the repository's [`project/harbour/programme`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project/harbour/programme) folder, changes one thing: the envelope takes 70 working days, not 60.

In Bonsai, *File › Import › Microsoft Project (.xml)* adds it as a second work schedule beside the tender programme. Two things then need doing that the import doesn't do:

- **The dates.** The planner's file has the planner's dates as they were saved. If they changed a duration and their tool didn't recalculate before saving, the finish is still the old one. Select the schedule's first task and **Re-calculate Schedule**, so every finish follows from its duration and its predecessors.
- **The outputs.** The new tasks have none. For each, select the elements the matching tender task builds (its select icon in the tender schedule), and **Assign** them to the new task.

Fifteen tasks by hand is manageable once; this does it every month. Run it from `project/harbour/` in a copy of the example files, so `ARC-26-costs.ifc` and the `programme/` folder are where it expects them:

```python
from pathlib import Path
import ifcopenshell
import ifcopenshell.api.sequence
import ifcopenshell.util.sequence
from ifc4d.msp2ifc import MSP2Ifc

model = ifcopenshell.open("ARC-26-costs.ifc")
old = next(s for s in model.by_type("IfcWorkSchedule") if s.Name == "RHQ programme, tender stage")
before = {t.Name for t in model.by_type("IfcTask")}

importer = MSP2Ifc()
xml = Path("programme") / "RHQ-programme-contractor-1.xml"
if not xml.is_file():
    raise FileNotFoundError(xml.resolve())
importer.xml = str(xml)
importer.file = model
importer.execute()
new = next(s for s in model.by_type("IfcWorkSchedule") if s != old)

# The file's dates were saved before the duration changed: work each finish out again from its
# duration, then carry the changes through the dependencies
tasks = ifcopenshell.util.sequence.get_root_tasks(new)
for task in tasks:
    ifcopenshell.api.sequence.edit_task_time(model, task_time=task.TaskTime,
                                             attributes={"ScheduleDuration": task.TaskTime.ScheduleDuration})
for task in tasks:
    if not task.IsSuccessorFrom:
        ifcopenshell.api.sequence.cascade_schedule(model, task=task)

# The planner's tasks have no outputs: copy them across by name, and report what moved.
# Matching by name only works while names are unique: stop if they aren't
old_roots = ifcopenshell.util.sequence.get_root_tasks(old)
old_tasks = {t.Name: t for t in old_roots}
if len(old_tasks) != len(old_roots):
    raise ValueError("two tender tasks share a name: match them by an activity ID instead")
copied = 0
for task in ifcopenshell.util.sequence.get_root_tasks(new):
    match = old_tasks.get(task.Name)
    if match is None:
        print("new task, no outputs yet:", task.Name)
        continue
    for element in ifcopenshell.util.sequence.get_task_outputs(match):
        ifcopenshell.api.sequence.assign_product(model, relating_product=element, related_object=task)
        copied += 1
    if task.TaskTime.ScheduleFinish != match.TaskTime.ScheduleFinish:
        print(f"{task.Name}: finish {match.TaskTime.ScheduleFinish[:10]} -> {task.TaskTime.ScheduleFinish[:10]}")
new.Name = "RHQ programme, contractor's issue 1"
print(f"{copied} outputs copied")
model.write("ARC-26-planner.ifc")
```

```text
Building A envelope: finish 2027-11-05 -> 2027-11-19
Building A fit-out: finish 2028-02-25 -> 2028-03-10
External works: finish 2028-03-17 -> 2028-03-31
724 outputs copied
```

Check that *Building B arched steel windows* has the same 35 replacements on both programmes. Of the 724 task-to-element pairs, Building A's envelope task has 189, the fit-out 102 and Building B's strip-out 54. In each programme trace the old loading pairs to strip-out and their glazed replacements to Building B's eight fit-out outputs. Keep `ARC-26-planner.ifc` apart from the supplied `ARC-27-programme.ifc`, and compare the schedule names, task dates and outputs. The scripted build fixes its dates for repeatable rebuilds, so the two files won't be identical byte for byte.

The match by name is the script's limit. It copies outputs only from top-level tasks, and only while each name is used once. A planner who splits *Install doors* into one task per floor, renames a task or retires one needs a mapping you review, keyed by an activity ID that both tools keep.

The ten extra days on the envelope push the fit-out, which follows it, and the external works, which follow the fit-out, two weeks later: completion moves from 17 to 31 March 2028. The frame, which doesn't depend on the envelope, is unchanged. The report is the planner's change, traced through the dependencies, which is what the client's monthly report wants to see.

!!! warning "Cascading doesn't recalculate a task's own finish"
    IfcOpenShell's `cascade_schedule` moves each task's start to follow its predecessors, but takes the task's finish from its existing dates, not from its duration. A task whose duration changed in the file keeps its old finish. Setting the duration again with `edit_task_time` recalculates the finish first, which is why the script does that before cascading.

The build step [`s27_programme.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/build/s27_programme.py) does the same, and makes `ARC-27-programme.ifc`.

## Use the contractor's dates

![Screenshot 79-03 · The Work Schedules panel on ARC-27: the tender programme and the contractor's first issue, side by side in the same model](images/79-03-two-schedules.png){ width="800" }

The panel shows one thing the import leaves undone: the contractor's issue is `NOTDEFINED`, where the tender programme is `PLANNED`. Microsoft Project's XML says nothing about a schedule's purpose, so the import can't. Set it in the schedule's attributes (the pencil), as **PredefinedType** `PLANNED`, so a schedule or a report that filters by purpose finds it.

The model now holds both programmes, *RHQ programme, tender stage* and *RHQ programme, contractor's issue 1*, each task with its outputs. Everything time-based can use either:

- **4D.** In *Work Schedules*, choose the contractor's schedule and **Animate** it ([Chapter 36](../part-6-model-to-site/36-work-schedules-4d/index.md)).
- **The cash flow.** Chapter 78's script takes the first task it finds for each element. With two schedules, pick the schedule: filter the tasks to those in the contractor's schedule (`ifcopenshell.util.sequence.get_task_work_schedule(task)`), and the S-curve stretches by two weeks at the end.

    [`costs/cash_flow_chart.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/costs/cash_flow_chart.py) does that for each programme in the model and draws both. Its tender-stage months are Chapter 78's to the euro, which is the check that it's the same method:

    ![Diagram 79-02 · The cash flow under the tender programme and the contractor's first issue: the same total, with spending moved from August to October into November and on to March 2028](images/79-02-cash-flow-two-programmes.svg)

    The envelope's ten extra days spread its cost more thinly: August to October each spend about €45,000 to €82,000 less, and November twice as much, €350,000 against €165,000. The last €16,000 moves into March 2028. The total is the same €3.92 million; it's the client's monthly funding that changes, and this is the chart their finance team needs with the planner's issue.
- **Baselines.** Keep the tender programme as the baseline the contractor's issues are compared against. Bonsai's **Add Baseline** in *Schedule tools* does the same within one schedule.

Delete nothing: the tender programme is the record of what was tendered, and each contractor's issue is the record of what was planned at the time.

## Record progress from site

Once work starts, each task also gets what actually happened: in its task time, **ActualStart**, **ActualFinish**, and **Completion** for a task under way, as a fraction. The planner records them in their tool and they come back with the next issue; or the site team records them in the model directly, in the task's *Task Time* in Bonsai, and they go to the planner.

At the end of July 2027, the site reports the basement finished on 16 June, the ground floor frame on 7 July, level 1 60% done, and Building B's windows half in. This compares the contractor's programme with what's recorded:

```python
import datetime
import ifcopenshell
import ifcopenshell.util.date as D
import ifcopenshell.util.sequence as S

model = ifcopenshell.open("ARC-27-programme.ifc")
schedule = next(s for s in model.by_type("IfcWorkSchedule") if s.Name.endswith("issue 1"))
today = datetime.date(2027, 7, 30)
print(f"Status on {today}")
for task in S.get_root_tasks(schedule):
    t = task.TaskTime
    start, finish = D.ifc2datetime(t.ScheduleStart).date(), D.ifc2datetime(t.ScheduleFinish).date()
    if t.ActualFinish:
        late = (D.ifc2datetime(t.ActualFinish).date() - finish).days
        state = f"finished {D.ifc2datetime(t.ActualFinish).date()}, {late:+d} days"
    elif t.ActualStart:
        state = f"started {D.ifc2datetime(t.ActualStart).date()}, {t.Completion or 0:.0%} done"
    elif start <= today:
        state = "should have started"
    else:
        continue
    print(f"  {task.Name:<36} {state}")
```

```text
Status on 2027-07-30
  Site set-up                          finished 2027-04-16, +0 days
  Building A basement                  finished 2027-06-16, +5 days
  Building A frame: ground floor       finished 2027-07-07, +5 days
  Building A frame: level 1            started 2027-07-08, 60% done
  Building A frame: level 2            should have started
  Building B strip-out and demolition  finished 2027-05-14, +0 days
  Building B new structure and roof    finished 2027-06-30, +5 days
  Building B arched steel windows    started 2027-07-01, 50% done
```

The basement finished a week late, and the frame has carried the delay: level 2 was planned to start on 26 July and hasn't. That's the report's first line, and the question for the next planner's issue is whether the frame catches up or the envelope moves. Tasks planned after today with nothing recorded aren't listed, so the report is what's done, what's under way, and what's late.

## Which delays matter: the critical path

"Is the frame late?" is the first question; "does it matter?" is the second, and the programme's links answer it. [`programme/critical_path.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/programme/critical_path.py) works through the contractor's tasks and their finish-to-start links in working days, forwards for each task's earliest dates and backwards for its latest, and reports each task's **float**: how many working days it can slip before completion does. Its forward pass gives exactly the dates in the model, which is the check that it reads the links as the planner meant them:

```text
$ python critical_path.py ARC-27-programme.ifc "issue 1"
RHQ programme, contractor's issue 1: 2027-04-05 to 2028-03-31, 260 working days
  A0  Site set-up                          2027-04-05 to 2027-04-16  critical
  A1  Building A basement                  2027-04-19 to 2027-06-11  critical
  A2  Building A frame: ground floor       2027-06-14 to 2027-07-02  critical
  A3  Building A frame: level 1            2027-07-05 to 2027-07-23  critical
  A4  Building A frame: level 2            2027-07-26 to 2027-08-13  critical
  A5  Building A frame: level 3            2027-08-16 to 2027-09-03  float 20 days
  …
  A8  Building A envelope                  2027-08-16 to 2027-11-19  critical
  A9  Building A fit-out                   2027-11-22 to 2028-03-10  critical
  B1  Building B strip-out and demolition  2027-04-19 to 2027-05-14  float 125 days
  …
  X1  External works                       2028-03-13 to 2028-03-31  critical
```

The critical path runs from the site set-up through the basement and the frame up to level 2, then into the envelope, which starts when level 2 is done, and on through the fit-out and the external works. The frame above level 2 has 20 days' float, because the envelope, not the frame, is what the fit-out waits for. Building B has 125 days: half a year.

So the July report's delays aren't equal. Building B's five days cost nothing. The basement's five days, carried by the frame, are on the critical path, and every one of them moves completion unless it's made up before the envelope starts.

### A forecast from progress

The same script forecasts completion from what's been recorded. Give it the progress as a small CSV file, [`progress-2027-07-30.csv`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/programme/progress-2027-07-30.csv): the status date, then each started task's actual start, its actual finish if it's finished, and its completion if not. Finished tasks keep their actual dates; a task under way finishes its remaining share of its duration from the status date; everything else starts as soon as its predecessors and the status date allow:

```text
$ python critical_path.py ARC-27-programme.ifc "issue 1" progress-2027-07-30.csv
Forecast at 2027-07-30: completion 2028-04-14, +10 working days against the programme
  A1  Building A basement                  finish 2027-06-11 -> 2027-06-16
  A2  Building A frame: ground floor       finish 2027-07-02 -> 2027-07-07
  A3  Building A frame: level 1            finish 2027-07-23 -> 2027-08-06
  …
  A8  Building A envelope                  finish 2027-11-19 -> 2027-12-03
  A9  Building A fit-out                   finish 2028-03-10 -> 2028-03-24
  …
  X1  External works                       finish 2028-03-31 -> 2028-04-14
```

[`programme/gantt.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/programme/gantt.py) draws both: the programme, with its critical tasks dark, and under each task that's moved, its forecast:

![Diagram 79-01 · The contractor's programme, with the critical path dark and the forecast at 30 July 2027 in red](images/79-01-critical-path-forecast.svg)

Completion moves two weeks, to 14 April 2028. That's more than the basement's five days, and the report should say why: level 1 started on 8 July and was 60 % done after 17 working days, when its whole duration is 15. The frame isn't only carrying the basement's delay, it's running slower than planned. The forecast assumes the remaining 40 % goes at the planned rate. If it doesn't, completion moves further: a forecast is only as good as that assumption, and the report should state it.

The script writes nothing to the model. A forecast is a question for the planner, whose next issue is the programme; the model records the actual dates, as above, and the planner's answer.

In 4D, the same actual dates drive Bonsai's animation of progress, and **Compare** against a baseline shows the planned and actual bars side by side ([Chapter 36](../part-6-model-to-site/36-work-schedules-4d/index.md)).

## Check your model

| Check | Expected in `ARC-27-programme.ifc` |
| --- | --- |
| Work schedules | 2: *tender stage* and *contractor's issue 1*, 15 tasks each |
| The contractor's programme | Envelope 70 days, finishing 19 November 2027; completion 31 March 2028 |
| Outputs | 724 on each schedule's tasks, the same 724 elements |
| `RHQ-programme.xml` | 15 tasks, the tender dates |
| Critical path | Set-up, basement, frame to level 2, envelope, fit-out, external works; Building B 125 days' float |
| Forecast at 30 July 2027 | Completion 14 April 2028, 10 working days late |
| Validation | No issues |

## Common problems

**The imported programme's dates don't match its durations.**
: The file was saved before the planner's tool recalculated. **Re-calculate Schedule** after importing.

**Every task is matched except a few.**
: The planner renamed them, or split them. Match those by hand, and agree a code that doesn't change.

**The critical path script's dates don't match the programme's.**
: The programme uses a calendar with holidays, or links other than finish-to-start, or lags. The script counts Monday to Friday and finish-to-start only: add the holidays to `np.busday_count` and `busday_offset` as a `holidays` list, or read the float from the planner's own tool.

**The P6 export fails with `'<' not supported between instances of 'NoneType'`.**
: No holiday range was given. Set the start and finish dates of the range, as in the script.

**The P6 import has no calendar.**
: The XML had project calendars the import didn't recognise. Assign the *Monday to Friday* calendar to the tasks, and recalculate.

## Checkpoint

`project/harbour/ARC-27-programme.ifc`: Chapter 78's model with the contractor's first programme beside the tender programme, linked to the same elements. In `project/harbour/programme/`, `critical_path.py`, `gantt.py` and the July progress file; in `project/harbour/costs/`, `cash_flow_chart.py`.

## Next

[Chapter 80](80-handover-brick-digital-twins.md) prepares the model for the building's operation: handover data, Brick, and a digital twin.

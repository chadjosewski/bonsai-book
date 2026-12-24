---
shots:
- id: 78-01
  file: images/78-01-tender-programme.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-26-costs
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(1000)
    C.open_panels(['BIM_PT_tab_sequence'], ['BIM_PT_tab_sequence', 'BIM_PT_work_schedules'], ['BIM_PT_animation_tools', 'BIM_PT_task_icom', 'BIM_PT_task_qtos', 'BIM_PT_work_schedule_psets', 'BIM_PT_work_plans', 'BIM_PT_work_calendars', 'BIM_PT_status'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    ws = next(s for s in f.by_type("IfcWorkSchedule") if s.Name.endswith("tender stage"))
    C.op("enable_editing_work_schedule_tasks", work_schedule=ws.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_work_schedules'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_work_schedule")
- id: 78-02
  file: images/78-02-cost-plan.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-26-costs
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    C.restore_panels()
    C.tab("SCHEDULING")
    C.properties_width(1000)
    C.open_panels(['BIM_PT_tab_cost'], ['BIM_PT_cost_schedules', 'BIM_PT_tab_cost'], ['BIM_PT_cost_classifications', 'BIM_PT_cost_item_quantities', 'BIM_PT_cost_item_rates', 'BIM_PT_cost_item_types'])
    o = C.obj("IfcWall"); C.select(o)
    f = tool.Ifc.get()
    cs = next(s for s in f.by_type("IfcCostSchedule") if s.PredefinedType == "COSTPLAN")
    C.op("enable_editing_cost_items", cost_schedule=cs.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(['BIM_PT_cost_schedules'])
    C.pscroll(-3000)
  teardown: |
    C.op("disable_editing_cost_schedule")
- id: 78-03
  file: images/78-03-sequence.jpg
  kind: render
  size: [1920, 1442]
  status: manual
  note: project/harbour/programme/sequence_stills.py (EEVEE, capture Blender) and sequence_sheet.py, on ARC-26-costs.ifc
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [89 · 5D costs linked to the programme](../v1-5-part-11/089.md).

# 78. 5D: costs linked to the programme

--8<-- "tested-on.md"

The client's first questions about a building are what it will cost and when the money will be spent. A cost plan answers the first; a construction programme, the second; and linking them, so each element's cost is spent while the task that builds it runs, gives the **cash flow**, the curve a client's finance team plans their funding by. The Foundations tier made a cost schedule ([Chapter 35](../part-6-model-to-site/35-cost-schedules.md)) and a work schedule ([Chapter 36](../part-6-model-to-site/36-work-schedules-4d/index.md)) for the KMU building separately. In this chapter you'll do both for the Rheinhafen Quarter, link them through the elements, and get the project's cash flow by month; and you'll see how the three stay in step when the design changes. By the end you'll have `ARC-26-costs.ifc`.

## Concepts

### 4D and 5D

| | Adds to the 3D model | IFC |
| --- | --- | --- |
| **4D** | Time: which task builds each element, and when | `IfcWorkSchedule` with `IfcTask`s; each task's outputs, the elements it builds, by `IfcRelAssignsToProduct`; tasks linked by `IfcRelSequence`; a `IfcWorkCalendar` of working days |
| **5D** | Cost: what each element costs | `IfcCostSchedule` with `IfcCostItem`s; each item's elements by `IfcRelAssignsToControl`, and its quantities taken from theirs |

Neither links directly to the other, and they don't need to: they share the elements. An element has a cost, from the items that count it, and a time, from the task that builds it. So its cost can be spent during its task, and the project's spending, month by month, is the sum over all elements. That's the cash flow, and it's always consistent with both schedules, because it's calculated from them, not kept beside them.

### Cost plans by DIN 276

German cost planning is structured by **DIN 276**: cost groups numbered by what they're for. Group 300 is the building's construction, *Bauwerk – Baukonstruktionen*; 320 its foundations, 330 its external walls, 340 its internal walls, 350 its floors, 360 its roofs; and each splits again, 331 load-bearing external walls, 334 external openings. The standard sets the structure; the **unit rates**, euros per m² of wall or per window, come from the quantity surveyor's experience and the market. The rates in this chapter are round teaching figures in the right range for the Karlsruhe market in 2026, not an estimate.

A cost plan at this stage is an **element estimate**: each item is a quantity of elements times a rate. The quantity is the elements' own, from their quantity sets, so the estimate follows the model.

### What the programme needs

A programme is tasks with durations, joined by **dependencies**: *the envelope can start when the frame has reached level 2*, *fit-out when the frame and envelope are done*. From a start date, the durations, the dependencies and a **calendar** of working days, the tasks' dates follow. Bonsai calls this recalculating the schedule; IfcOpenShell, cascading it. The programme here is a tender-stage programme, a contractor's first view: fifteen tasks, in weeks, not days. [Chapter 79](79-programmes-p6-msproject.md) exchanges it with the planners' own tools.

## Quantify everything

Costs need quantities, and Part 9's model only has them on spaces. Select every element (*Search* `IfcElement`, then drop the openings with `! IfcOpeningElement` or deselect them), and **Perform Quantity Take-off** with the rule set *IFC4 Base Quantities - IfcOpenShell* ([Chapter 56](../part-8-data-that-works/56-area-measurement.md#the-take-off-in-full)). About 1,000 elements get their `Qto_…BaseQuantities` sets: the raft 614.4 m³, the basement's south wall 152.0 m², and so on.

Run the base rules first. For the warehouse windows, take the opening area from the span and height. A mesh projection can count the bars over the pane twice. Add the straight-sided rectangle and the semicircle once.

```python
import math
import ifc5d.qto
import ifcopenshell.api.pset
import ifcopenshell.util.element

elements = {e for e in model.by_type("IfcElement") if not e.is_a("IfcOpeningElement")}
ifc5d.qto.edit_qtos(model, ifc5d.qto.quantify(model, elements, ifc5d.qto.rules["IFC4QtoBaseQuantities"]))
# A projected mesh can count the bars over the pane twice. Measure the rough opening.
for window in model.by_type("IfcWindow"):
    kind = ifcopenshell.util.element.get_type(window)
    if not kind or not kind.Name.startswith(("W-EX-160-", "W-ST-160-")):
        continue
    width, height = window.OverallWidth, window.OverallHeight
    area = width * (height - width / 2) + math.pi * width ** 2 / 8
    quantities = ifcopenshell.util.element.get_pset(window, "Qto_WindowBaseQuantities")
    qto = model.by_id(quantities["id"])
    ifcopenshell.api.pset.edit_qto(model, qto=qto, properties={
        "Width": width, "Height": height, "Area": area,
    })
```

## The programme

In *Costing and Scheduling › Construction Scheduling › Work Schedules* ([Chapter 36](../part-6-model-to-site/36-work-schedules-4d/index.md)), add a work plan *RHQ construction* and a work schedule *RHQ programme, tender stage*, type *PLANNED*, and a calendar *Monday to Friday* with a weekly working time on weekdays 1 to 5. Then add the tasks:

```python
TASKS = [
    ("A0", "Site set-up", 10, [], None),
    ("A1", "Building A basement", 40, ["A0"], "B1"),
    ("A2", "Building A frame: ground floor", 15, ["A1"], "Ground floor"),
    ("A3", "Building A frame: level 1", 15, ["A2"], "Level 1"),
    ("A4", "Building A frame: level 2", 15, ["A3"], "Level 2"),
    ("A5", "Building A frame: level 3", 15, ["A4"], "Level 3"),
    ("A6", "Building A frame: level 4", 15, ["A5"], "Level 4"),
    ("A7", "Building A frame: level 5 and roof", 20, ["A6"], "Level 5,Roof"),
    ("A8", "Building A envelope", 60, ["A4"], "envelope"),
    ("A9", "Building A fit-out", 80, ["A7", "A8"], "fit-out"),
    ("B1", "Building B strip-out and demolition", 20, ["A0"], "demolish"),
    ("B2", "Building B new structure and roof", 30, ["B1"], "B new structure"),
    ("B3", "Building B arched steel windows", 30, ["B2"], "B envelope"),
    ("B4", "Building B fit-out", 30, ["B3"], "B fit-out"),
    ("X1", "External works", 15, ["A9", "B4"], "external"),
]
```

That's the table the build script uses, and you can type it into the panel as it stands: identification, name, duration in working days, the tasks it follows, and what it builds. For each task:

1. Add it, set its identification and name, and assign the calendar.
2. In its task time, set **ScheduleDuration** to the days, as `P40D`, with **DurationType** *WORKTIME*, so the calendar's weekends are skipped.
3. Add a **finish to start** sequence from each task it follows.
4. Select the elements it builds and **Assign** them as outputs. *Building A frame: level 1* builds what's on Level 1 except the envelope and the fit-out; *Building A envelope* builds the external walls, curtain walls, windows and railings on every storey; *Building B strip-out* removes everything with the status `DEMOLISH`. For B3, choose the 35 `NEW` steel windows in Building B. Check the selection against the two replacement types. Assign the glazed street and quay entrance sets to B4 with the other six fit-out elements. Keep the two timber pairs in B1.

Then set *Site set-up*'s **ScheduleStart** to 5 April 2027, and in the schedule's *Schedule tools*, **Re-calculate Schedule**. Every date follows: the basement from 19 April to 11 June, the frame up to level 5 by 22 October, the envelope from 16 August, overlapping the frame from level 3 up, fit-out from 8 November to 25 February 2028, and the external works last, finishing on 17 March 2028. Building B's refurbishment runs alongside, from 19 April to 17 September 2027.

![Screenshot 78-01 · The tender programme open for editing in the Work Schedules panel: the first of its fifteen tasks, by identification and name, with the schedule's and the tasks' tools above](images/78-01-tender-programme.png){ width="800" }

The build step for this chapter, [`project/harbour/build/s26_costs.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/build/s26_costs.py), makes the same programme and the cost plan below from `ARC-25-linked.ifc`, and is the checkpoint's source. A curtain wall's panels and mullions aren't outputs of their own: they're parts of the curtain wall, and built with it.

## The cost plan

In *Costing and Scheduling › Cost Schedules*, set the project's currency to **EUR** under **Settings › Project Currency**, add a cost schedule *RHQ cost plan, DIN 276*, type *COSTPLAN*, and its items:

```python
COSTS = [
    ("320", "Gründung", None, None, None),
    ("322", "Flachgründungen (raft)", 380, "IfcSlab, type=RF-400", "NetVolume"),
    ("330", "Außenwände", None, None, None),
    ("331", "Tragende Außenwände (basement)", 290, "IfcWall, type=BW-300", "NetSideArea"),
    ("335", "Außenwandbekleidungen (external walls)", 420, "IfcWall, type=EW-385", "NetSideArea"),
    ("334", "Außenwandöffnungen (windows)", 1450, "IfcWindow, Pset_WindowCommon.Status!=DEMOLISH", ""),
    ("337", "Elementierte Außenwände (curtain walls)", 850, "IfcPlate, type=GL-40", "NetArea"),
    ("340", "Innenwände", None, None, None),
    ("341", "Tragende Innenwände (cores)", 240, "IfcWall, type=CW-250", "NetSideArea"),
    ("342", "Nichttragende Innenwände", 95, "IfcWall, type=IW-100", "NetSideArea"),
    ("343", "Innenstützen", 650, "IfcColumn, type=CO-400", "NetVolume"),
    ("344", "Innenwandöffnungen (doors)", 1100,
     "IfcDoor, Pset_DoorCommon.Status!=DEMOLISH, Name!=/Market hall entrance .*/", ""),
    ("350", "Decken", None, None, None),
    ("351", "Deckenkonstruktionen", 190, "IfcSlab, type=SL-250 + IfcSlab, type=LD-250 + IfcSlab, type=BF-200", "NetArea"),
    ("359", "Decken, sonstiges (bridge steelwork)", 40000,
     "IfcBeam, type=HEB-200 + IfcMember, type=SHS-120 + IfcColumn, Name=/Bridge.*/", "NetVolume"),
    ("360", "Dächer", None, None, None),
    ("361", "Dachkonstruktionen", 230, "IfcSlab, type=RS-280 + IfcSlab, type=RM-300 + IfcSlab, type=BR-200", "NetArea"),
]
```

Each row is an item: its DIN 276 code and name, its rate in euros, the elements it counts as a search query, and which of their quantities. The rows without a rate are the groups, 320, 330, 340, 350, 360, under the top item 300; each group's value is a **Sum** of its children, and 300's the sum of the groups. For each item, select its elements with the query, choose the quantity and assign them, then add its rate as a **Fixed** value ([Chapter 35](../part-6-model-to-site/35-cost-schedules.md#build-the-items)). The windows and doors are counted, not measured: assign them with **+**, without a quantity name. The bridge's floor and roof are priced with the other floors and roofs, by area; its steelwork, the two trusses, their bearings and its two columns in the warehouse, by volume at €40,000 per m³, about €5,100 a tonne of steel erected.

### Check item 334

Open `schedules/KG334-occurrences.csv`. Filter by building, storey and status. Each row gives the GlobalId and tag for one window or balcony door assigned to the cost item in ARC-26. **UNPHASED** means the status is unset. Filtering for **NEW** alone would drop all of Building A.

Compare the result with `schedules/KG334-windows.csv`. Building A has 99 openings: eight windows on the ground floor, 79 above and the 12 balcony doors. A balcony door takes a French window's place in the external wall, so it's in group 334 at the window rate and stays out of item 344. Building B adds 18 downstairs and 17 upstairs. The 36 outgoing frames belong to demolition. The bridge portal accounts for the difference between the 36 removed and 35 installed.

At the historical exercise rate of €1,450 each, Building A contributes €143,550 and Building B €50,750. Item 334 therefore counts **134 openings for €194,300**. The plan had no separate wall lining item to deduct. Before using the figures for a real estimate, request current allowances for curved steelwork and glazing, masonry repairs and the portal separately.

Open `schedules/warehouse-entrances.csv`. Follow each original door to its replacement via the opening ID. Both new external sets belong to DIN 276 group 334. The window item has no rate for a pair of doors with sidelights and a fanlight. Keep these two sets on the list for a supplier quotation. Neither the window rate nor the internal door rate covers them.

![Screenshot 78-02 · The cost plan open for editing in the Cost Schedules panel: group 300 with its groups and items under it, each with its quantity, value and total](images/78-02-cost-plan.png){ width="800" }

## The cash flow

Now the link. This works out the cost plan item by item, divides each item's total among its elements by their share of its quantity, finds the task that builds each element, and spreads the element's cost evenly over that task's working days:

```python
import datetime
from collections import defaultdict
import ifcopenshell
import ifcopenshell.util.cost as C
import ifcopenshell.util.date as D
import ifcopenshell.util.element as U
import ifcopenshell.util.sequence

model = ifcopenshell.open("ARC-26-costs.ifc")
schedule = next(s for s in model.by_type("IfcCostSchedule") if s.PredefinedType == "COSTPLAN")

# 1. The cost plan, item by item
total, by_element = 0.0, defaultdict(float)
print(f"{'Item':<46}{'Quantity':>11}{'Rate':>7}{'Total (€)':>14}")
for top in C.get_root_cost_items(schedule):
    for group in C.get_nested_cost_items(top):
        for item in C.get_nested_cost_items(group):
            quantity = C.get_total_quantity(item)
            rate = C.calculate_applied_value(item, item.CostValues[0])
            print(f"{item.Identification + ' ' + item.Name:<46}{quantity:>11,.1f}{rate:>7,.0f}{quantity * rate:>14,.0f}")
            total += quantity * rate
            # Spread the item's total over its elements: by each one's own quantity where the item is
            # measured, equally where it's counted. A measured zero is a zero share, not a missing value.
            elements = {e for rel in item.Controls for e in rel.RelatedObjects}   # each element once
            names = [q.Name for q in item.CostQuantities or []]

            def own(element):
                values = U.get_psets(element, qtos_only=True)
                return next((v[n] for n in names for v in values.values() if n in v), None)

            # The item's own quantity says how it's measured: a count is shared equally; a length, area or
            # volume by each element's own quantity, and an element without it stops the script.
            measured = not all(q.is_a("IfcQuantityCount") for q in item.CostQuantities or [])
            allocated = 0.0
            for element in elements:
                if measured:
                    if own(element) is None:
                        raise ValueError(f"{item.Identification}: {element.Name} has no {names}")
                    share = own(element) / quantity if quantity else 0.0
                else:
                    share = 1 / len(elements)
                by_element[element] += share * quantity * rate
                allocated += share * quantity * rate
            assert abs(allocated - quantity * rate) < 0.01, f"{item.Identification} allocates {allocated:,.2f}"
print(f"{'300 Bauwerk – Baukonstruktionen':<64}{total:>14,.0f}")

# 2. Each element's cost, spread over the task that builds it, month by month
months = defaultdict(float)
unplanned = 0.0
schedule = next(s for s in model.by_type("IfcWorkSchedule") if s.Name == "RHQ programme, tender stage")
in_schedule = set(ifcopenshell.util.sequence.get_work_schedule_tasks(schedule))   # every task, nested ones too

def tasks_of(product):
    """The tasks in this schedule that have the product as an output (not the tags, also assigned to it)."""
    return {o for r in product.ReferencedBy if r.is_a("IfcRelAssignsToProduct")
            for o in r.RelatedObjects if o.is_a("IfcTask") and o in in_schedule}

for element, cost in by_element.items():
    # The element's own task, or else the task of what it's part of (a curtain wall's panels are built
    # with it). One task, or none: two would split the cost by a rule this script doesn't have.
    found = tasks_of(element) or tasks_of(U.get_aggregate(element) or element)
    if len(found) > 1:
        raise SystemExit(f"{element.Name}: built by {len(found)} tasks: decide how its cost is shared")
    task = next(iter(found), None)
    if task is None:
        unplanned += cost
        continue
    start = D.ifc2datetime(task.TaskTime.ScheduleStart).date()
    finish = D.ifc2datetime(task.TaskTime.ScheduleFinish).date()
    days = [start + datetime.timedelta(d) for d in range((finish - start).days + 1)
            if (start + datetime.timedelta(d)).weekday() < 5]    # the calendar: Monday to Friday
    if not days:      # a task on a weekend only: money with no working day to go to
        raise SystemExit(f"{task.Name}: no working day between {start} and {finish}")
    for day in days:
        months[day.strftime("%Y-%m")] += cost / len(days)
print()
running = 0.0
for month in sorted(months):
    running += months[month]
    print(f"{month}  {months[month]:>12,.0f}  {running:>13,.0f}  {'#' * round(months[month] / 100_000)}")
print(f"not in the programme: {unplanned:,.0f}")
# Every euro is in a month or not in the programme: the two add up to the cost plan's total.
assert abs(sum(months.values()) + unplanned - total) < 1, "the cash flow doesn't add up to the cost plan"
```

The tasks come from one named schedule, the tender programme: with Chapter 79's contractor's issue in the same model, every element has a task in each, and "the first task found" would pick either. An element takes its own task if it has one, and otherwise its whole's: a curtain wall's panels are built with the wall. An element with two tasks in the schedule stops the script, because splitting its cost between them needs a rule (by duration, by quantity, by an agreed share) that this script doesn't have. Test it on a copy: assign one wall to a second task, and it stops with *built by 2 tasks*.

From `project/harbour/`:

```text
Item                                             Quantity   Rate     Total (€)
322 Flachgründungen (raft)                          614.4    380       233,472
331 Tragende Außenwände (basement)                  772.7    290       224,088
335 Außenwandbekleidungen (external walls)        1,633.4    420       686,008
334 Außenwandöffnungen (windows)                    134.0  1,450       194,300
337 Elementierte Außenwände (curtain walls)         831.6    850       706,856
341 Tragende Innenwände (cores)                   1,043.8    240       250,521
342 Nichttragende Innenwände                      1,219.2     95       115,829
343 Innenstützen                                     74.6    650        48,516
344 Innenwandöffnungen (doors)                       49.0  1,100        53,900
351 Deckenkonstruktionen                          5,428.3    190     1,031,369
359 Decken, sonstiges (bridge steelwork)              1.2 40,000        49,776
361 Dachkonstruktionen                            1,382.4    230       317,961
300 Bauwerk – Baukonstruktionen                                      3,912,596

2027-04       128,591        128,591  #
2027-05       318,304        446,895  ###
2027-06       500,755        947,650  #####
2027-07       356,142      1,303,793  ####
2027-08       596,660      1,900,453  ######
2027-09       863,946      2,764,399  #########
2027-10       855,523      3,619,922  #########
2027-11       165,076      3,784,998  ##
2027-12        46,583      3,831,582
2028-01        42,532      3,874,114
2028-02        38,482      3,912,596
not in the programme: 0
```

The second column is each month's spend, the third the running total: the cash flow's **S-curve**, slow at the start, steep while the frame and envelope go up in September and October, and flat through the fit-out, which this cost plan, group 300 only, barely counts. The last line is the check that matters: every euro of the plan is in a task. When it isn't zero, some costed elements aren't outputs of any task, and the cash flow is short by that much. Three other checks run, silently unless they fail: the months and the unplanned cost add up to the cost plan's total; a task with no working day in its dates stops the script, rather than losing its money; each item's money is shared out exactly once (the shares add up to the item's total), and an item measured by length, area or volume whose element has no such quantity stops the script, rather than quietly taking an equal share; only an item counted in pieces is shared equally. A measured quantity of zero is a zero share. Without those, an item could be counted twice and this line would still say 0.

!!! note "A tender baseline, not the building as built"
    ARC-26 prices 49 door sets at item 344, including both bridge pairs. ARC-33 schedules 117 active sets, including the two unpriced market entrances and the 12 balcony doors priced at item 334. The 48 apartment doors and six basement doors came later ([Chapter 77.2](../part-11-building-disciplines/77-electrical/2-drawing-sets.md)). Keep the €3,912,596 teaching tender as the baseline. Price the 54 extra doors as a variation at the exercise rate of €1,100 each, or €59,400. For a real quotation, price the two glazed pairs and their hardware separately.

!!! tip "Two lookups that trip a script up"
    Two things about the model were found by this script getting them wrong. A curtain wall's glass panels are costed, but the curtain wall is the task's output, so the script looks for the task on the element's whole as well as on the element. And a window is also assigned to the tag that labels it on a plan ([Chapter 60](../part-9-documentation-at-scale/60-annotation-at-scale.md)), by the same kind of relationship as a task's output, so the script picks the task out of the window's assignments, not the first one it finds.

The fit-out months look cheap because the plan stops at group 300: the services, group 400, and the fittings come next, and they're spent mostly during the fit-out. A real cash flow also adds the preliminaries, the site set-up's cost, spread over the whole contract, and retention. Those are rows in the cost plan, not changes to the method.

## The sequence, seen

A cash flow is the programme in money. The same links show it in space: on any date, each element is built, being built or not started, by its task's dates. Bonsai's own 4D animation does this in the Viewport, frame by frame ([Chapter 36](../part-6-model-to-site/36-work-schedules-4d/index.md)); for a report you want four stills, rendered the same way every time. [`programme/sequence_stills.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/programme/sequence_stills.py) does it in a background Blender with Bonsai, with EEVEE:

```text
$ blender -b --python sequence_stills.py -- ARC-26-costs.ifc renders/
1173 elements; 1138 with a task
DATE 2027-05-03 {'built': 0, 'building': 57, 'existing': 14, 'demolish': 76}
DATE 2027-07-12 {'built': 159, 'building': 79, 'existing': 14, 'demolish': 0}
DATE 2027-09-13 {'built': 309, 'building': 618, 'existing': 14, 'demolish': 0}
DATE 2027-11-15 {'built': 969, 'building': 102, 'existing': 14, 'demolish': 0}
DONE, model unchanged
```

For each element it finds the task the cash flow found, through its own assignment or its whole's, and the phasing status of [Chapter 46](../part-7-a-larger-project/46-phasing.md): existing elements are always shown, those to be demolished until the strip-out finishes, and new ones by their task. Each class gets a flat colour, nothing else is restyled, and [`sequence_sheet.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/programme/sequence_sheet.py) sets the four renders on one sheet with a key:

![Render 78-03 · The site on four dates of the tender programme, from the south-east: in May the basement being built and the warehouse's roof and windows red, to be demolished; in July Building A's ground floor going up and Building B's new windows going in; in September Building A's frame and its whole envelope orange; in November everything built](images/78-03-sequence.jpg)

Read it as a site manager would, and it says more than the bar chart:

- **The warehouse's roof and every window come out in the first month,** while the basement next door is dug. Two trades on one plot, side by side, from April: worth a logistics plan.
- **The basement is one task**, so on 3 May the whole of it shows as being built, raft, walls and columns at once. That's how the programme is written, not how concrete is poured.
- **September is the giveaway.** The frame has reached Level 4, but the whole envelope shows as being built, five storeys of curtain wall, because *Building A envelope* is one task from August to November. A picture of the programme can be no finer than the programme. If the client is to see the envelope climb with the frame, split the task by storey, as the frame already is: the stills will follow, and so will the cash flow.
- **The 35 elements with no task** are the warehouse's: its trusses, beams, columns and floors, which stay or go and are shown by their status instead. Every new element is in the programme, which is the 4D form of the cash flow's last line.

Four renders take about 30 seconds, and every number on the sheet comes from the model. Rerun it whenever the programme changes, or for every month of a progress report.

## When the design changes

The quantities are linked, so when an element changes, the take-off updates its quantity, and the cost item follows ([Chapter 35](../part-6-model-to-site/35-cost-schedules.md#when-the-design-changes)). Deleting an element is the exception, and it's easy to miss. Delete the Level 5 partition of [Chapter 73](../part-10-coordination-in-practice/73-design-options-and-studies.md)'s option: the wall leaves the cost item's elements, but its quantity, 17.2 m², stays in the item's quantities, and the item's total doesn't change. This checks every item for that:

```python
import sys
import ifcopenshell
import ifcopenshell.util.cost as C
import ifcopenshell.util.element as U

model = ifcopenshell.open(sys.argv[1])
for item in model.by_type("IfcCostItem"):
    if not item.CostQuantities or not item.Controls:
        continue
    name = item.CostQuantities[0].Name
    elements = [e for rel in item.Controls for e in rel.RelatedObjects]
    if item.CostQuantities[0].is_a("IfcQuantityCount"):
        live = len(elements)
    else:
        live = sum(next((v[name] for v in U.get_psets(e, qtos_only=True).values() if name in v), 0) for e in elements)
    stored = C.get_total_quantity(item)
    if abs(stored - live) > 0.01:
        print(f"{item.Identification} {item.Name}: {stored:,.2f} stored, {live:,.2f} from its {len(elements)} elements")
print("checked", len(model.by_type("IfcCostItem")), "items")
```

```text
342 Nichttragende Innenwände: 1,219.25 stored, 1,202.04 from its 57 elements
checked 17 items
```

The stored total is still the old one, 17.21 m², €1,635, more than its elements. Re-assign the item's elements, or remove the orphaned quantity in *Cost Item Quantities*, and run the check again before any cost report goes out. The programme has the same weakness in reverse: a new element is in no task and no item until it's assigned, so the cash flow's *not in the programme* line and the cost check together catch both.

## Check your model

| Check | Expected in `ARC-26-costs.ifc` |
| --- | --- |
| Quantities | Every element except openings has its base quantities |
| Work schedule | *RHQ programme, tender stage*: 15 tasks, from 5 April 2027 to 17 March 2028, on a Monday-to-Friday calendar |
| Outputs | 674 task-to-element assignments, including the 35 replacement windows on B3 |
| Cost plan | *RHQ cost plan, DIN 276*: 300 with five groups and twelve items, €3,912,596 |
| Cash flow script | €3,912,596 spent by February 2028; *not in the programme: 0* |
| Stale quantities check | No items listed |

## Common problems

**The cascaded dates include weekends.**
: The tasks' **DurationType** isn't *WORKTIME*, or they have no calendar. Set both and **Re-calculate Schedule** again.

**The cash flow has euros *not in the programme*.**
: Costed elements aren't outputs of any task. Select them with the cost item's select icon, and assign them to the task that builds them.

**A cost item's total doesn't change when an element is deleted.**
: Its quantity is still in the item. Run the stale quantities check, and remove it.

**The cost plan's totals have no currency.**
: The project has no monetary unit, so Bonsai shows bare numbers. Set it in *Cost Schedules › Settings › Project Currency* ([Chapter 35](../part-6-model-to-site/35-cost-schedules.md#set-up-the-schedule)).

## Checkpoint

`project/harbour/ARC-26-costs.ifc`: the architecture quantified, with its tender-stage programme and its DIN 276 cost plan for group 300.

## Next

[Chapter 79](79-programmes-p6-msproject.md) sends the programme to the contractor's planner, in Primavera P6 and Microsoft Project, and brings their version back.

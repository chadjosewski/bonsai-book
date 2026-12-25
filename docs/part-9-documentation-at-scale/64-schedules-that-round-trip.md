---
shots:
- id: 64-01
  file: images/64-01-sheet-a-601.png
  checkpoint: ARC-24-schedules
  svg: sheets/A-601 - SCHEDULES.svg
  px_per_mm: 2
  setup: |
    C.create_schedule("door-schedule")
    C.create_schedule("room-schedule")
    C.create_sheet("A-601")
  kind: ui
  status: recipe
  project: harbour
- id: 64-02
  file: images/64-02-door-schedule-setup.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-23-sheet-set
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(1000)
    props = tool.Blender.get_csv_props()
    props.should_load_from_memory = True
    tool.Search.import_filter_query("IfcDoor", props.filter_groups)
    props.csv_attributes.clear()
    for query, header, group in (("type.Name", "Type", "GROUP"), ("Tag", "Marks", "CONCAT"),
                                 ("OverallWidth", "Width (m)", "VARIES"),
                                 ("type.Pset_DoorCommon.FireRating", "Fire rating", "VARIES"),
                                 ("type.KMU_Door.SecurityClass", "Security", "VARIES"),
                                 ("type.KMU_Door.HardwareSet", "Hardware set", "VARIES")):
        a = props.csv_attributes.add()
        a.name, a.header, a.group = query, header, group
    props.should_show_group = True
    props.format = "ods"
    props.include_global_id = False
    props.should_generate_svg = True
    C.tab("QUALITY")
    C.open_panels(["BIM_PT_tab_collaboration"], {"BIM_PT_tab_collaboration", "BIM_PT_ifccsv"})
    C.solo(["BIM_PT_ifccsv"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()
    props = tool.Blender.get_csv_props()
    props.filter_groups.clear()
    props.csv_attributes.clear()
    props.should_show_group = False
    props.format = "web"
    props.include_global_id = True
    props.should_generate_svg = False
    C.restore_panels()
- id: 64-03
  file: images/64-03-room-sheet-05-01.svg
  kind: diagram
  status: manual
  note: project/harbour/schedules/room_sheet.py, on ARC-24-schedules.ifc
- id: 64-04
  file: images/64-04-room-sheet-01-03.svg
  kind: diagram
  status: manual
  note: project/harbour/schedules/room_sheet.py, on ARC-24-schedules.ifc
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [78 · Grouped schedules that round-trip](../v1-5-part-09/078.md).

# 64. Schedules that round-trip

--8<-- "tested-on.md"

[Chapter 33](../part-5-documentation/33-schedules.md) exported a schedule of every door and window, one row each. On a real project, schedules are grouped (one row per door type, listing which doors are that type), they're shared with the people who complete them, and what those people fill in has to come back into the model, or the next schedule is out of date. In this chapter you'll make a grouped door schedule and a room schedule, put them on a sheet, and take the ironmonger's hardware sets back onto the door types. By the end you'll have the checkpoint `ARC-24-schedules.ifc`.

## Concepts

### Grouped schedules

*Spreadsheet Import/Export*'s **Show Grouping** toggle ([Chapter 33](../part-5-documentation/33-schedules.md#spreadsheet-importexport)) merges rows. Choose **Group** on the columns that identify a row, and say for each other column how its values combine:

| Grouping | Gives | Door schedule column |
| --- | --- | --- |
| **Group** | One row per distinct value | Type |
| **Concatenation** | Every value, separated by **Concat Value** | Marks: `A00-D008, A00-D010, …` |
| **Varies** | The value if all rows agree, otherwise a text such as *Varies* | Width: one value per type |
| **Sum**, **Average**, **Min**, **Max** | A number from the rows | Not used here |

There's no *count*. When a schedule needs one, count the marks, or use a script.

!!! note "Concatenated values aren't sorted"
    Bonsai collects concatenated values as a set, so the marks come out in no particular order, and may come out in a different order next time. A door schedule reads better sorted: sort them in the spreadsheet, or by script.

### Occurrence or type?

A query on a door reads the door; `type.` in front reads its type. A grouped schedule by type should read type data through `type.`, so every door of a type agrees. And data that belongs to the type, such as the hardware set, is best collected and returned on the types themselves: one row per type, not one per door.

### Formatting a column

A column's **Formatting** is a formula with `{{value}}` standing for the column's value, in the same language as tag formulas ([Chapter 60](60-annotation-at-scale.md#what-a-literal-can-read)). The ones a schedule needs most:

| Formatting | Value | Prints |
| --- | --- | --- |
| `round({{value}}, 0.1)` | 81.31125 | `81.3` |
| `int({{value}} * 1000)` | 1.0 (a width in metres) | `1000` |
| `metric_length({{value}}, 0.01, 2)` | 1.2345 | `1.23` |
| `imperial_length({{value}}, 4)` | 1.2345 | `1' - 2 3/4"` |
| `upper({{value}})` | d-100 | `D-100` |
| `concat({{value}}, " m²")` | 81.3 | `81.3 m²` |

The second argument of `round` is the step to round to, not a number of decimals: `round({{value}}, 1)` rounds to whole numbers. Formatting changes what's written to the spreadsheet, not the model, and a formatted column can't come back: `81.3 m²` isn't a number. Format only the columns you send, never the ones you'll import.

### What comes back

The rule from [Chapter 54](../part-8-data-that-works/54-ifccsv-round-trips.md) holds for every round trip: send what helps the other side, take back only the column they filled in.

## The door schedule

If you're starting here, open `ARC-23-sheet-set.ifc`.

1. Open *Quality and Coordination › Collaboration › Spreadsheet Import/Export*. Tick **Load from Memory**.
2. Search for `IfcDoor, Pset_DoorCommon.Status!=DEMOLISH`. Check that both original timber pairs are excluded.
3. Columns, with **Show Grouping** on:

    | Query | Header | Grouping |
    | --- | --- | --- |
    | `type.Name` | Type | Group |
    | `Tag` | Marks | Concatenation |
    | `OverallWidth` | Width (m) | Varies |
    | `type.Pset_DoorCommon.FireRating` | Fire rating | Varies |
    | `type.KMU_Door.SecurityClass` | Security | Varies |
    | `type.KMU_Door.HardwareSet` | Hardware set | Varies |

4. In the settings, format **ods**, untick **Include GlobalId**, tick **Generate SVG**. Export as `schedules/door-schedule.ods`.

![Screenshot 64-02 · The door schedule's setup: the search for IfcDoor and six columns, with Show Grouping on: Type grouped, Marks concatenated, the rest Varies](images/64-02-door-schedule-setup.png){ width="1000" }

Six rows cover the 51 active door sets. Count 13 core doors, 6 entrances, 4 service doors, 24 partition doors, 2 glazed bridge pairs and 2 glazed market entrances. Each row lists the marks, the type's fire rating from [Chapter 55](../part-8-data-that-works/55-ids-for-an-eir.md), and its security class and hardware set from [Chapter 52](../part-8-data-that-works/52-advanced-property-sets.md).

## The room schedule

Same panel, a new setup: **Class** `IfcSpace`, and the columns `Name` (Room, sorted ascending), `LongName` (Use), the space's classification codes and its area:

| Query | Header | Formatting |
| --- | --- | --- |
| `Name` | Room | |
| `LongName` | Use | |
| `classification.Identification` | Codes | |
| `Qto_SpaceBaseQuantities.NetFloorArea` | Area (m²) | `round({{value}}, 0.1)` |

The codes column lists every classification the space has, here its DIN 277 group and its Uniclass code, separated by **Concat Value**. Turn on **Show Summary** and give the area column **Sum**, for a total at the bottom. Export as `schedules/room-schedule.ods`.

!!! tip "Save both setups"
    **Save CSV Settings** stores a setup as JSON. Keep the office's schedules (door, window, room, hardware) as JSON files in the standard, so every project's schedules look alike and come from the same queries.

## Schedules the panel can't make

The panel's door schedule has no count, and its marks come out in no fixed order; its room schedule can't pick one classification system. When a schedule needs those, a short script makes the spreadsheet, and Bonsai puts it on a sheet like any other. Both scripts run next to the checkpoint, from a terminal or the Python Console, with pandas ([Chapter 63](63-sheet-sets-and-batch-issue.md#bring-the-register-up-to-date)).

The door schedule, with a count and sorted marks:

```python
import pandas
import ifcopenshell
import ifcopenshell.util.element as U

model = ifcopenshell.open("ARC-24-schedules.ifc")
rows = []
for door in model.by_type("IfcDoor"):
    door_type = U.get_type(door)
    if door_type is None or not door.Tag:
        continue
    rows.append({
        "Type": door_type.Name,
        "Mark": door.Tag,
        "Width (mm)": round(door.OverallWidth * 1000),
        "Fire rating": U.get_pset(door_type, "Pset_DoorCommon", "FireRating"),
        "Hardware set": U.get_pset(door_type, "KMU_Door", "HardwareSet"),
    })
doors = pandas.DataFrame(rows)
schedule = (doors.sort_values("Mark")
            .groupby("Type", as_index=False)
            .agg(Count=("Mark", "size"),
                 Marks=("Mark", ", ".join),
                 Width=("Width (mm)", lambda w: w.iloc[0] if w.nunique() == 1 else "Varies"),
                 Fire=("Fire rating", "first"),
                 Hardware=("Hardware set", "first")))
schedule.columns = ["Type", "Count", "Marks", "Width (mm)", "Fire rating", "Hardware set"]
schedule.to_excel("door-schedule-counted.ods", index=False, engine="odf")
print(schedule.drop(columns="Marks").to_string(index=False))
print(schedule.loc[0, "Marks"][:60], "…")
```

```text
      Type  Count  Width (mm) Fire rating Hardware set
 D-100-210     13        1000      T30-RS        HS-01
 D-129-230      6        1290        NONE        HS-02
 D-135-230      4        1350        NONE        HS-03
 D-220-260      2        2200      T30-RS        HS-05
 D-360-315      2        3600        NONE        HS-06
 D-135-250     12        1350        NONE        HS-07
DP-100-210     24        1000        NONE        HS-04
A00-D008, A00-D010, A01-D004, A01-D006, A02-D003, A02-D005, …
```

The doors are sorted by mark before they're grouped, so each type's marks are in order and stay in order from issue to issue: a schedule whose rows don't move between revisions is one a reader can compare.

The room schedule, with only the DIN 277 code, a total, and a second sheet of areas by DIN 277 group:

```python
import pandas
import ifcopenshell
import ifcopenshell.util.classification as C
import ifcopenshell.util.element as U

def code(element, system):
    """The element's code in one classification system, or an empty string."""
    for reference in C.get_references(element):
        if C.get_classification(reference).Name == system:
            return reference.Identification
    return ""

model = ifcopenshell.open("ARC-24-schedules.ifc")
rooms = pandas.DataFrame([{
    "Room": space.Name,
    "Use": space.LongName,
    "DIN 277": code(space, "DIN 277"),
    "Area (m²)": U.get_pset(space, "Qto_SpaceBaseQuantities", "NetFloorArea") or 0,
} for space in model.by_type("IfcSpace")]).sort_values("Room")
total = pandas.DataFrame([{"Room": "Total", "Area (m²)": rooms["Area (m²)"].sum()}])
by_group = rooms.groupby("DIN 277", as_index=False)["Area (m²)"].sum()   # sum, then round
with pandas.ExcelWriter("room-schedule-din277.ods", engine="odf") as writer:
    pandas.concat([rooms, total]).round(1).to_excel(writer, sheet_name="Rooms", index=False)
    by_group.round(1).to_excel(writer, sheet_name="By DIN 277 group", index=False)
print(rooms.head(3).round(1).to_string(index=False))
print(by_group.round(1).to_string(index=False))
print("Total", round(total.loc[0, "Area (m²)"], 1))
```

```text
 Room          Use DIN 277  Area (m²)
00.01    West shop   NUF 4       81.3
00.02 Office lobby    VF 9       83.8
00.03  Double shop   NUF 4      168.6
DIN 277  Area (m²)
  NUF 1     1103.2
  NUF 2     1795.0
  NUF 4      459.2
  NUF 7       43.9
   VF 9     1100.1
Total 4501.5
```

The group totals are the ones [Chapter 56](../part-8-data-that-works/56-area-measurement.md) worked out, because the areas are summed before they're rounded. Round each room first and add the rounded values, and NUF 2 comes out at 1794.9: small, but enough for a client's quantity surveyor to ask which figure is right.

To use either on A-601, add the spreadsheet as a schedule in *Drawings and Documents › Schedules* in place of the panel's, and build it.

### How a schedule is drawn

**Build Schedule** turns the spreadsheet into an SVG table, keeping the column widths, row heights, merged cells and cell styles set in the spreadsheet. Two things to know:

- **Only the first sheet is drawn.** The room schedule's *By DIN 277 group* sheet stays in the file for the client, but isn't on A-601. To show it, write it to a file of its own and add that as a second schedule.
- **The look comes from a stylesheet**: a `.css` file with the spreadsheet's name beside it (`room-schedule-din277.css`), or the one set in Bonsai's preferences, or Bonsai's own `schedule.css`. Its `--font-size-pt` sets the text size, so the office's schedules match its drawings: copy Bonsai's file into the standard, change the font and size, and keep one beside each schedule, or point the preference at it.

## Put them on a sheet

Add both spreadsheets as schedules in *Drawings and Documents › Schedules*, add a sheet `A-601 SCHEDULES` on KMU-A1 with its title block fields, and add both schedules to it, as in [Chapter 33](../part-5-documentation/33-schedules.md#put-the-schedules-on-a-sheet). Bring the register up to date with the script from [Chapter 63](63-sheet-sets-and-batch-issue.md#bring-the-register-up-to-date): it adds A-601 at P01.

![Sheet A-601: the door schedule and the room schedule](images/64-01-sheet-a-601.png)

### Can you read the last row?

On the A1 layout, measure from the top left in millimetres. Set the door schedule at (40, 40) in a 245 × 270 frame and the room schedule at (300, 40) in a 240 × 500 frame. Leave 3 mm below each frame before its view title. Keep that space as the apartment fit-out adds rows.

At the [C01 issue](../appendices/drawing-sets.md#a-601-schedules), find `B00-D001` and `B00-D002` together on the `D-360-315` row. Then follow `AU1-D008` from A-100 into the `DP-100-210` group on A-601. Read the last line, `AU1-D006, AU1-D007, AU1-D008`, and find its bottom border. On the right, find `U1.41`, parking bay 21. Its 12.5 m² already belong to `U1.07`.

On a **copy**, shorten the door frame to 220 mm and create the sheet again. The last baseline is at 228 mm. Search the SVG for the mark, then look at the page. Explain how the search succeeds when the reader cannot see the row. Restore the frame and check the exported PDF.

## Hardware sets: to the ironmonger and back

The hardware sets so far are placeholders, `HS-D-100-210` and the like. The ironmonger, Beschlag Hoffmann, assigns the real ones. Send them the door types, one row each:

1. In *Spreadsheet Import/Export*, a new setup: **Class** `IfcDoorType`. Exclude `D-EX-360-315` by name.
2. Columns `Name` (Type), `KMU_Door.SecurityClass` (Security), `KMU_Door.HardwareItems` (Items) and `KMU_Door.HardwareSet` (Hardware set). Grouping off.
3. Format **ods**, **Include GlobalId** ticked. Export as `exchange/RHQ-hardware-to-ironmonger.ods`.

Their reply is in the repository as [`exchange/RHQ-hardware-from-ironmonger.ods`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/harbour/exchange/RHQ-hardware-from-ironmonger.ods): the seven active types with their sets, `HS-01` to `HS-07`. Bring back only the hardware set:

4. Save a copy of their file, and in the copy delete every column but **GlobalId** and **Hardware set**.
5. In the panel, remove every row but `KMU_Door.HardwareSet`, so one row matches one column.
6. Save the model, then **Import to IFC** with the trimmed copy.

Select a door type and look at `KMU_Door`: **HardwareSet** reads `HS-01`. Every door of the type has it, because it's on the type. Export the door schedule again with its saved setup: the hardware set column has the new values, and so does sheet A-601 once it's created again.

!!! warning "Importing to a type changes every door of that type"
    A row for a type writes to the type, and every occurrence inherits it. That's what you want for type data. For a value that differs door by door, schedule the doors, not the types, and keep the value on the occurrences.

### Check what came back

An import that ran isn't the same as an import that did what you meant. Compare the ironmonger's file with the model, type by type:

```python
import pandas
import ifcopenshell
import ifcopenshell.util.element as U

model = ifcopenshell.open("ARC-24-schedules.ifc")
reply = pandas.read_excel("exchange/RHQ-hardware-from-ironmonger.ods", engine="odf", dtype=str)
mismatches = 0
for _, row in reply.iterrows():
    element = model.by_guid(row["GlobalId"])
    in_model = U.get_pset(element, "KMU_Door", "HardwareSet")
    doors = len(U.get_types(element))
    if in_model != row["Hardware set"]:
        print(f"{row['Type']}: model has {in_model}, ironmonger sent {row['Hardware set']}")
        mismatches += 1
    else:
        print(f"{row['Type']}: {in_model} on the type and its {doors} doors")
print(f"{mismatches} mismatches")
```

On `ARC-24-schedules.ifc`:

```text
D-100-210: HS-01 on the type and its 13 doors
D-129-230: HS-02 on the type and its 6 doors
D-135-230: HS-03 on the type and its 4 doors
D-220-260: HS-05 on the type and its 2 doors
D-360-315: HS-06 on the type and its 2 doors
D-135-250: HS-07 on the type and its 12 doors
DP-100-210: HS-04 on the type and its 24 doors
0 mismatches
```

Run it on the model before the import, `ARC-23-sheet-set.ifc`, and it lists the seven placeholders against the ironmonger's sets, `model has HS-D-100-210, ironmonger sent HS-01` and so on: the same script is the preview of what an import will change. `U.get_types` lists the occurrences of a type, so the count shows how many doors each change reaches.

## A room data sheet

A schedule gives one line per room. A client's fit-out team, a facilities manager or a building control officer often wants the opposite: one page per room, with the room drawn and everything about it beside the drawing. That's a room data sheet, and every line of it is in the model already: the space's quantities and classifications, the doors and windows round it, and the walls they sit in.

[`schedules/room_sheet.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/schedules/room_sheet.py) makes one. It finds what bounds a room by geometry, not by relationships: it cuts the space, the walls, the doors and the windows of its storey in plan, and keeps whatever lies within 0.4 m of the room's outline, about the thickness of the thickest wall. Bonsai's space boundaries ([21.1](../part-3-building-elements/21-spaces-and-zones/1-space-boundaries.md)) would say the same more precisely, but the Rheinhafen Quarter's model has none yet, and most models received from others don't either.

```text
$ python schedules/room_sheet.py ARC-24-schedules.ifc 05.01 room-05.01.svg
Room            05.01  4-room apartment west
Storey          Level 5
Classification  NUF 1, SL_45
Net floor area  121.3 m²
Clear height    3.12 m
Volume          378 m³
Perimeter       47.4 m
Doors           A05-D001 (D-135-250), A05-D007 (DP-100-210)
Windows         6 and 1 glazed door, 22.8 m² of opening
Curtain wall    none
Glass to floor  18.8%
Walls round it  3 × EW-385, 4 × IW-100
drew room-05.01.svg
```

![Diagram 64-03 · Room data sheet for 05.01, the west four-room apartment on Level 5: the room in plan with its walls, its six windows in blue, and its balcony door and entrance door in red, each labelled with its mark, and the room's data beside it](images/64-03-room-sheet-05-01.svg)

The balcony door counts with the windows. Its two leaves are glass in aluminium frames, the [custom part of Chapter 18](../part-3-building-elements/18-openings-doors-windows.md#make-a-glazed-balcony-door), and its type records a **GlazingAreaFraction** of 0.679. The script adds the rough opening of any outside door with that value. The entrance has none and adds nothing.

The apartment is drawn as one room because it's modelled as one space; the brief leaves the apartments' internal layout to the fit-out. A sheet for a room with a curtain wall shows why the script counts the curtain wall's glass separately. 01.03, the west office on Level 1, has four windows in its west wall, and 23 glass panels along the south front. The panels are `IfcPlate`s of the curtain wall, `CURTAIN_PANEL`, not windows, so a count of `IfcWindow`s would give the office 10.8 m² of glass, 5 % of its floor, when it has 108.5 m²:

![Diagram 64-04 · Room data sheet for 01.03, the west office on Level 1: an L-shaped room with four windows on its west and north walls and the curtain wall's 23 glass panels along its south edge](images/64-04-room-sheet-01-03.svg)

### Every room, and a daylight check

With `all` in place of a room number, the script makes a sheet for each of the 45 rooms into a folder, and lists one line per room. The line carries a check worth having on every project in Baden-Württemberg: § 34 (2) of the state's building code, the LBO, asks that a habitable room's window openings, measured in the rough opening, add up to at least a tenth of its floor area.

```text
$ python schedules/room_sheet.py ARC-24-schedules.ifc all rooms
00.01  West shop                     75.5%  not checked
01.02  Meeting room                  12.3%  ok
01.03  Office west                   50.2%  ok
01.04  Office east                   36.8%  ok
04.02  3-room apartment west         14.8%  ok
04.05  2-room apartment west         15.0%  ok
05.07  Corridor                       0.0%  not checked
```

Here only a few lines of the 45 are shown. Every apartment and office passes. The tightest is the meeting room on each office floor, 12.3 %: two windows, 5.4 m², for 43.9 m² of floor. Three things keep the check honest:

- **It checks only what the rule covers.** The script takes a room as habitable if it's classified NUF 1 (living) or NUF 2 (office work) in DIN 277. Shops, lobbies, cores and stores are listed with `not checked`: whether the rule applies to them, or another one does, is a question for the code, not the script.
- **The window's size isn't the rough opening.** `OverallWidth` × `OverallHeight` is the frame's outside size, a little smaller than the opening it sits in, so the check errs on the safe side. Model the openings themselves, and the script could measure those instead.
- **A space isn't always a room.** An apartment modelled as one space passes as a whole, and a bedroom at its back could still fail once the layout is drawn. Run the check again when the fit-out model adds the rooms.

Other states put the line elsewhere: the model building code, the MBO, asks in § 47 (2) for an eighth of the net floor area, and so do several states that follow it, Bavaria and Saxony among them. Change `MIN_GLASS` at the top of the script for a project elsewhere.

## Check your model

| Check | Expected |
| --- | --- |
| Schedules | `schedules/door-schedule.ods`, six rows; `schedules/room-schedule.ods`, 46 spaces including `01.07` and a total |
| Sheet | `A-601 SCHEDULES` with both, at P01 |
| Room data sheets | 45, from `room_sheet.py ... all`; every NUF 1 and NUF 2 room at least 10 % glass to floor |
| Door types | `KMU_Door.HardwareSet`: `D-100-210` HS-01, `D-129-230` HS-02, `D-135-230` HS-03, `DP-100-210` HS-04, `D-220-260` HS-05, `D-360-315` HS-06, `D-135-250` HS-07 |

## Common problems

**The grouped schedule has one row per door.**
: **Show Grouping** shows the options; a column must actually be set to **Group** for rows to merge.

**The codes column has two codes.**
: `classification.Identification` lists the codes of every system the space is classified in, DIN 277 and Uniclass. A query can't pick one system. For one system only, write the schedule by script, or split the column in the spreadsheet.

**The import changed nothing.**
: The panel's rows don't line up with the trimmed sheet's columns, or the GlobalIds are from another file. See [Chapter 54](../part-8-data-that-works/54-ifccsv-round-trips.md#common-problems).

**The area column is text in the spreadsheet, so the sum is empty.**
: Its formatting adds a unit, such as `concat({{value}}, " m²")`. Put the unit in the header instead, `Area (m²)`, and format with `round` only.

**The total in the schedule differs from the area report by 0.1 m².**
: One of them rounds each room before adding. Add first, then round, as the room schedule script does.

**The import wrote the hardware set to some doors but not others.**
: The rows were doors, not types, and some doors had their own value. Export the types, as above, and remove the occurrence values so every door inherits from its type.

## Checkpoint

`ARC-24-schedules.ifc`: the door and room schedules on sheet A-601, and the ironmonger's hardware sets on the door types.

## Next

[Chapter 65](65-drawing-linked-models.md) draws the surveyor's model into the site plan.

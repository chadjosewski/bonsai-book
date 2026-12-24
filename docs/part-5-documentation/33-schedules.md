---
shots:
- id: 33-04
  file: images/33-04-refresh-after-deletion.png
  kind: ui
  status: manual
- id: 33-01
  file: images/33-01-door-window-schedule.png
  kind: ui
  size: [640, 310]
  status: recipe
  checkpoint: 33-schedules
  svg: schedules/door-and-window-schedule.svg
  px_per_mm: 5
  setup: |
    C.create_schedule("door-and-window-schedule")
- id: 33-02
  file: images/33-02-room-schedule.png
  kind: ui
  size: [480, 160]
  status: recipe
  checkpoint: 33-schedules
  svg: schedules/room-schedule.svg
  px_per_mm: 5
  setup: |
    C.create_schedule("room-schedule")
- id: 33-03
  file: images/33-03-sheet-a601.png
  kind: ui
  size: [1176, 831]
  status: recipe
  checkpoint: 33-schedules
  svg: sheets/A-601 - SCHEDULES.svg
  px_per_mm: 2.8
  setup: |
    C.titleblocks()
    C.create_schedule("door-and-window-schedule")
    C.create_schedule("room-schedule")
    C.create_sheet("A-601")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [39 · Door, window and room schedules](../v1-5-part-05/039.md).

# 33. Schedules

--8<-- "tested-on.md"

A schedule is a table read from the model: every door with its size and fire rating, every room with its area. Because it's generated from the model, it agrees with the model at the moment you export it. It's a snapshot, though: after the model changes, it's out of date until you refresh it ([Keep schedules current](#keep-schedules-current)). In this chapter you'll produce a door and window schedule and a room schedule, and put both on a sheet.

## Concepts

### From model to sheet in three steps

| Step | Tool | Produces |
| --- | --- | --- |
| 1. Extract | *Quality and Coordination › Collaboration › Spreadsheet Import/Export* | A spreadsheet (`.ods`, `.xlsx` or `.csv`) |
| 2. Format | Your spreadsheet program, optionally | Column widths, edits |
| 3. Publish | *Drawings and Documents › Schedules* | An SVG of the table, placed on a sheet |

The spreadsheet in the middle is deliberate. You can check and adjust a schedule in a familiar program before it's published. And the same export, without step 3, is how you hand data to a cost consultant.

### Columns are queries

Each column is a **query** in the selector syntax you've used since [Chapter 27](../part-4-data/27-bulk-editing.md), plus a header:

| Query | Reads | Example value |
| --- | --- | --- |
| `type.Name` | The element's type | `W02` |
| `storey.Name` | The storey containing it | `Level 1` |
| `OverallWidth` | An attribute | `1.5` |
| `Qto_SpaceBaseQuantities.NetFloorArea` | A quantity | `196.06…` |
| `/Pset_(Door\|Window)Common/.FireRating` | A property from whichever set matches the pattern | `EI 30` |

The last form matters for mixed schedules. Doors keep their fire rating in `Pset_DoorCommon` and windows in `Pset_WindowCommon`; the pattern reads both.

## Export the door and window schedule

If you're starting here, open [`32-sheets.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/32-sheets.ifc).

1. Open the **Quality and Coordination** tab, then *Collaboration › Spreadsheet Import/Export*. Tick **Load from Memory**, so it reads the model open in Bonsai.
2. Under the search filter, click **Add Search Group** and add a **Class** filter `IfcDoor`. Add a second search group with `IfcWindow`. As in Chapter 27, separate groups mean "or".
3. Add one attribute row per column:

    | Query | Header | Sort | Formatting |
    | --- | --- | --- | --- |
    | `type.Name` | Type | Ascending | |
    | `storey.Name` | Storey | Ascending | |
    | `OverallWidth` | Width (m) | | `round({{value}}, 0.01)` |
    | `OverallHeight` | Height (m) | | `round({{value}}, 0.01)` |
    | `/Pset_(Door\|Window)Common/.FireRating` | Fire rating | | |
    | `/Pset_(Door\|Window)Common/.ThermalTransmittance` | U-value | | |

    Sort, grouping, summary and formatting are behind the **Show Sorting**, **Show Grouping**, **Show Summary** and **Show Formatting** toggles.

4. Click the **gear** icon to show the settings. Set **Output format** to *ods*, untick **Include GlobalId**, and tick **Generate SVG**.
5. Click **Export IFC to ODS** and save as `schedules/door-and-window-schedule.ods`, in a `schedules` folder next to your IFC file.

Without the formatting, widths come out as `1.7999999523162842`: the model stores lengths as floating-point numbers. `round({{value}}, 0.01)` rounds to the centimetre.

!!! tip "Save the column setup"
    The **Save CSV Settings** icon writes the query and columns to a JSON file, and **Load CSV Settings** reads them back. The reference project's settings are in the repository: [`door-and-window-schedule.json`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/schedules/door-and-window-schedule.json) and [`room-schedule.json`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/schedules/room-schedule.json). Load one instead of typing the rows.

## Export the room schedule

Change the search to a single class filter, `IfcSpace`, and replace the columns:

| Query | Header | Sort | Summary | Formatting |
| --- | --- | --- | --- | --- |
| `Name` | No. | Ascending | | |
| `LongName` | Name | | | |
| `storey.Name` | Storey | | | |
| `Qto_SpaceBaseQuantities.NetFloorArea` | Net area (m²) | | Sum | `round({{value}}, 0.1)` |

Export as `schedules/room-schedule.ods`. The **Sum** summary adds a total row at the bottom.

## Format the columns

Open the `.ods` files in LibreOffice Calc or Excel. Each row is an element and each column is your query, so you can check the values before they're published. Widen the columns so the longest entry fits. The reference project uses 14, 28, 22, 22, 22 and 18 mm for the door and window schedule, and 14, 22, 28 and 30 mm for the room schedule. Save, keeping the ODS format.

Bonsai reads the column widths from the spreadsheet when it draws the table, so this is where table layout is controlled.

!!! warning "Exporting again overwrites your edits"
    Exporting the schedule again replaces the file, column widths included. Do the formatting last, or tick **Preserve Existing**, which updates the values in the existing spreadsheet and keeps the rest.

    **Preserve Existing** is safe when the rows and columns stay the same. It isn't safe for an `.xlsx` file when the export gets *smaller*: the new values are written over the old ones, and rows past the end of the new export stay behind. Exporting one door over a schedule of a door and eight windows leaves nine rows, eight of them stale. `.ods` files don't have this problem. After deleting elements or columns, export to a fresh file instead, then check the row count and the IDs against the model.

## Publish the schedules

1. In the **Drawings and Documents** tab, under **Schedules**, click the **import** icon, then **Add Schedule**, and choose both `.ods` files.
2. Highlight each schedule and click **Build Schedule**. Bonsai writes an SVG next to each spreadsheet, styled by `drawings/assets/schedule.css`, and opens it.

![Screenshot 33-01 · The door and window schedule as built: nine elements, one row each](images/33-01-door-window-schedule.png){ width="480" }

Windows show `N/A` for fire rating, the export's value for a property that doesn't exist. That's correct here: the windows have no fire rating requirement. You can change the text with **Null Value** in the export settings.

![Screenshot 33-02 · The room schedule, with its total](images/33-02-room-schedule.png){ width="360" }

The total is added up from the stored values, before rounding for display: 3 × 196.0624 m² = 588.1872 m², shown as 588.2. Adding the rounded rows would give 588.3, so don't check a total that way.

## Put the schedules on a sheet

1. Add an A3 sheet, `A-601` `SCHEDULES`, on the **KMU-A3** title block ([Chapter 32](32-sheets-and-titleblocks.md)).
2. Highlight the sheet and a schedule, and click **Add Schedule To Sheet** in the Sheets toolbar. Do the same for the second schedule.
3. Both schedules land at the same position. Open the layout and move the room schedule to x 190, y 30, and its view title to x 190, y 67.
4. Click **Create Sheets**.

![Screenshot 33-03 · Sheet A-601 with both schedules](images/33-03-sheet-a601.png){ width="600" }

The view titles show the schedule file names. To get a proper title such as *DOOR AND WINDOW SCHEDULE*, give the spreadsheet that name when you export it.

## Keep schedules current

A schedule is a snapshot of the model at export time. After the model changes:

1. Export the spreadsheet again (or with **Preserve Existing** ticked, to keep your column widths, but see the warning in [Format the columns](#format-the-columns) if anything was deleted). Check that the number of rows matches the model.
2. **Build Schedule**.
3. **Create Sheets**.

Run **Perform Quantity Take-off** first if any spaces changed, so their areas are current.

![Screenshot 33-04 · Deleting the eight windows: a preserved .xlsx keeps nine rows, a fresh export has one, and the rebuilt schedule lists the door only](images/33-04-refresh-after-deletion.png){ width="900" }

### Would you issue this sheet again?

Suppose a colleague moves the door along the same wall. The plan changes, yet the type, storey, size and fire rating in your schedule can all stay the same. Which change would you have to make to test whether the table really refreshed?

1. Keep the first issue of the KMU plan, section and A-601 together. Put a spare copy of that schedule sheet in a folder marked *Training only*. Work in a separate copy of the IFC and its drawing, layout and schedule folders. Check the active paths before editing.
2. Find the entrance on A-101 and the south elevation on A-201. Record its `GlobalId` in a separate checking export with **Include GlobalId** on. Keep the published table at its original width.
3. [Move the door and its opening](../part-3-building-elements/18-openings-doors-windows.md#move-a-door-or-window) along the wall in the copy. Predict what should change on the elevation and whether the section cut crosses the opening at either position.
4. To make a change that the schedule can show, [override one occurrence](../part-4-data/25-property-sets/index.md#override-a-value-on-one-occurrence). Record the original `Pset_DoorCommon.FireRating` and use the text `TEST` on this door only. Leave its type alone.
5. Save and reopen the working IFC. Regenerate the drawings, repeat both exports and rebuild the schedules and sheets. Match the changed row to the door in your checking export. Check for `TEST` and the last complete row on the final practice sheet at issue scale.
6. Substitute the old A-601 in the **practice** set. The row count still passes. Find the obsolete value, reject the set and restore the rebuilt practice sheet. Keep all files marked `TEST` out of real issues.

If you ask a partner to review the reissue, give them the two issue IDs and the selection rule. Ask them to point to the changed row and the opening in the drawing. A matching total alone would have let the old sheet through.

## The schedule panels in full

### Spreadsheet Import/Export

*Quality and Coordination › Collaboration › Spreadsheet Import/Export* has, from the top:

**The first row.** **Load from Memory** (off by default), the **import** and **export** icons (**Load CSV Settings** and **Save CSV Settings**, for the JSON column setup) and the **gear**, which shows the settings. With **Load from Memory** off, an **IFC File** row and a folder button pick the file to read instead.

**The settings:**

| Setting | Default | What it does |
| --- | --- | --- |
| **Output format** | *web* | *csv*, *xlsx*, *ods*, or *web*, which shows the table in your browser instead of writing a file |
| **IFC CSV Delimiter** | `,` | For CSV: `;`, `,`, `.` or a custom character |
| **Generate SVG** | Off | Also writes an SVG of the table |
| **Preserve Existing** | Off | Updates the values in an existing spreadsheet, keeping its formatting |
| **Include GlobalId** | On | Adds a GlobalId column. Needed to import edits back |
| **Null Value** | `N/A` | Shown when a value doesn't exist |
| **Empty String Value** | `-` | Shown for an empty text value |
| **True Value**, **False Value** | `YES`, `NO` | Shown for booleans |
| **Concat Value** | `, ` | Placed between values when several are joined |

**The search.** The same search groups as *Search* ([Chapter 27](../part-4-data/27-bulk-editing.md#search)), with **Select** to select what they find.

**The columns.** **Add CSV Attribute** adds a row with a query and a header. Four toggles beside it show more boxes on every row:

| Toggle | Options |
| --- | --- |
| **Show Sorting** | *None*, *Ascending*, *Descending* |
| **Show Grouping** | *Group* merges rows where this value is the same. The other columns then say how to combine: *Concatenation*, *Varies* (shows a text of your choice, *Varies* by default), *Sum*, *Average*, *Min* or *Max* |
| **Show Summary** | A total row: *Sum*, *Average*, *Min* or *Max* |
| **Show Formatting** | An expression around `{{value}}`, such as `round({{value}}, 0.01)` |

Each row has arrows to reorder it and an **X**.

**The buttons.** **Export IFC to ODS** (the label follows the format; *Open Web UI* for *web*) and **Import to IFC**, which reads a spreadsheet back and writes every column's values into the model, changed or not ([Chapter 54](../part-8-data-that-works/54-ifccsv-round-trips.md) shows how to do that safely). Import needs the GlobalId column, so leave **Include GlobalId** on for a sheet you'll send out for filling in.

!!! danger "Import to IFC can write straight to the file"
    With **Load from Memory** ticked, Import changes the model open in Bonsai, and you can look before you save. With it *unticked*, Import writes the changes into the IFC file you picked, on disk, at once: there's nothing to inspect first and no undo. Before importing a filled-in sheet, work on a copy of the IFC, keep the exported columns exactly as they were (GlobalId first), and try one changed row first. Then compare the copy with the original before going further. Keep tables you've rounded or reformatted for publishing separate from sheets meant for import.

### Schedules

*Drawings and Documents › Schedules* starts collapsed as *N Schedules Found*, with the **import** icon to load the list. **Add Schedule** accepts `.ods`, `.xls` or `.xlsx` files, but **Build Schedule** can only draw `.ods` and `.xlsx`. Use `.ods`, as this chapter does, and convert an old `.xls` file before adding it. For the highlighted schedule: the **globe** (**Open Schedule**) opens the spreadsheet, **Build Schedule** writes and opens the SVG, and **X** removes it from the project.

## Common problems

**A column is empty.**
: The query found nothing. Test it in the Search panel, or on one element in a text annotation's **CurrentValue** ([Chapter 30](30-annotation.md#label-the-room)). Check the spelling, and check whether the value lives on the type (`type.` prefix).

**Numbers have too many decimals.**
: Add `round({{value}}, 0.01)` as the column's formatting.

**Text runs out of its cell.**
: Widen the column in the spreadsheet, save, and build the schedule again.

**Add Schedule doesn't offer the CSV file.**
: Schedules must be `.ods` or `.xlsx` (`.xls` is accepted by **Add Schedule**, but **Build Schedule** can't draw it). Export as ODS.

**The schedule still lists an element you deleted.**
: An `.xlsx` exported with **Preserve Existing** over a longer one keeps the old rows. Export to a fresh file, build the schedule, then create the sheet again.

## Checkpoint

[`33-schedules.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/33-schedules.ifc): everything from Chapter 32 plus the two schedules and sheet `A-601`. The spreadsheets, with the column widths used here, are in the repository's [`project/schedules`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project/kmu/schedules) folder, and the sheet's layout is in [`project/layouts`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project/kmu/layouts).

## Next

Part 5 ends here: the reference building has a drawing set. [Part 6](../part-6-model-to-site/index.md) puts the model to work for analysis and management: quantities, cost, time, structure, services and operations.

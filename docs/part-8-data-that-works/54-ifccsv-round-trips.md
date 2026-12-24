---
shots:
- id: 54-01
  file: images/54-01-imported-tenancy.png
  checkpoint: ARC-14-tenancies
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
    C.select(tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type("IfcSpace") if e.Name == "01.03")))
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_tab_object_metadata"], ["BIM_PT_tab_object_metadata", "BIM_PT_object_psets"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_object_psets"])
    C.pscroll(-3000)
  project: harbour
  kind: ui
  status: recipe
- id: 54-02
  file: images/54-02-spreadsheet-panel.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-13-classified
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
    C.properties_width(800)
    props = tool.Blender.get_csv_props()
    props.should_load_from_memory = True
    tool.Search.import_filter_query("IfcSpace, KMU_Space.Tenancy*=Office", props.filter_groups)
    props.csv_attributes.clear()
    for query, header, sort in (("Name", "Room", "ASC"), ("LongName", "Use", "NONE"), ("KMU_Space.Tenancy", "Tenant", "NONE")):
        a = props.csv_attributes.add()
        a.name, a.header, a.sort = query, header, sort
    props.should_show_sort = True
    props.format = "xlsx"
    props.should_show_settings = True
    C.tab("QUALITY")
    C.open_panels(["BIM_PT_tab_collaboration"], {"BIM_PT_tab_collaboration", "BIM_PT_ifccsv"})
    C.solo(["BIM_PT_ifccsv"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()
    props = tool.Blender.get_csv_props()
    props.filter_groups.clear()
    props.csv_attributes.clear()
    props.should_show_settings = props.should_show_sort = False
    props.format = "web"
    C.restore_panels()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [68 · IfcCSV and spreadsheet round trips](../v1-5-part-08/068.md).

# 54. Spreadsheet round trips with IfcCSV

--8<-- "tested-on.md"

Not everyone who has data for the model works in Bonsai. The letting agent knows which tenant takes which office; the ironmonger knows the hardware sets; the client's facilities team knows asset numbers. They all work in spreadsheets. [Chapter 33](../part-5-documentation/33-schedules.md) took data *out* of the model to a spreadsheet. In this chapter you'll send a sheet out to be filled in and bring the answers back in, without letting the spreadsheet change anything you didn't ask it to. By the end you'll have the checkpoint `ARC-14-tenancies.ifc`.

## Concepts

### How Import to IFC works

*Spreadsheet Import/Export* is Bonsai's front end to IfcCSV, part of IfcOpenShell. **Import to IFC** reads the sheet row by row:

1. The first column must be a **GlobalId**. It finds the element; a row whose GlobalId isn't in the model is skipped.
2. Every other column is matched to a query by its *position*: the second column to the panel's first attribute row, the third to the second, and so on. With no attribute rows in the panel, the column headers are read as queries instead.
3. It writes each cell's value into the model through that query, **whether or not it changed**.

The third point is the one to remember. A sheet is not a list of changes: it's a list of values, and all of them are written back. Anything the spreadsheet program did to a cell on the way goes into the model.

### What spreadsheets do to data

Spreadsheet programs are built for numbers, and they help. The help is what goes wrong in a round trip:

| What you sent | What comes back | Why |
| --- | --- | --- |
| Room `01.03` | `1.03` | The import reads `.xlsx` and `.ods` sheets with pandas, which turns text that looks like a number into a number. This happens even if nobody edits the cell |
| An empty cell | `nan` | An empty cell is read as *not a number*, and written as the text `nan` |
| `N/A` | No value | The **Null Value** setting: the cell's property is cleared |
| `12-05` | 12 May | Excel and Calc read it as a date, in CSV files too |
| `1.2E3` | `1200` | Scientific notation |

So the rule for every round trip: **bring back only the columns you asked someone to fill**, and nothing else. Context columns, such as the room number and its use, are there to help the person filling in the sheet. Delete them before you import.

### Which values can be written

A column's query decides where its value goes. Attributes (`Name`, `Description`, `Tag`) and properties (`KMU_Space.Tenancy`) can be written; if the property set doesn't exist yet on an element, it's created. A query through the type, such as `type.KMU_Door.HardwareSet`, writes to the type, so every occurrence of that type changes. Columns whose query contains `count` or `material` are skipped, and quantities and anything else that's calculated (`storey.Name`, `type.Name`) can't be meaningfully written back.

## The panel in full

*Quality and Coordination › Collaboration › Spreadsheet Import/Export* has four parts.

**The top row.** **Load from Memory** works on the open model; untick it to export from an IFC file on disk, chosen in the **IFC File** field that appears in the settings. The two icons save and load the whole setup as a JSON file (**Save CSV Settings**, **Load CSV Settings**), and the **gear** shows the settings.

**The settings** (gear):

| Setting | What it does | Default |
| --- | --- | --- |
| **Output format** | *csv*, *xlsx*, *ods*, or *web*: Bonsai's view of the table in a browser, to check before writing a file | *web* |
| **Delimiter** | For CSV: semicolon, comma, full stop, or a custom character such as a tab. Use a semicolon for spreadsheets set to a German locale, which use the comma as the decimal point | Comma |
| **Generate SVG** | Also writes the table as an SVG schedule, for a sheet ([Chapter 64](../part-9-documentation-at-scale/64-schedules-that-round-trip.md)) | Off |
| **Preserve Existing** | Exporting to an `.xlsx` or `.ods` that already exists writes the values into its first sheet and keeps everything else: other sheets, column widths, colours, the recipient's notes. Off, the first sheet is replaced | Off |
| **Include GlobalId** | Writes the GlobalId as the first column. Needed for import | On |
| **Null Value** | What an unset value looks like in the sheet, and what clears a value on import | `N/A` |
| **Empty String Value** | What an empty text looks like, and what writes one on import | `-` |
| **True Value**, **False Value** | How yes/no properties are written and read | `YES`, `NO` |
| **Concat Value** | The separator when one cell holds several values: a list property, or a group of rows | `, ` |

**The search.** Filter groups, as in *Search* ([Chapter 27](../part-4-data/27-bulk-editing.md)), say which elements are rows. **Select** selects them, to check before exporting.

**The attribute rows.** Each row is a query and the header it gets in the sheet. The four icons above the rows show extra columns on every row: **Sort** (ascending or descending), **Group** (*Group* merges rows where this column is identical; on the other columns, *Concatenation* lists their values, *Varies* shows a word of your choice when they differ, and *Sum*, *Average*, *Min* and *Max* combine numbers), **Summary** (a sum, average, minimum or maximum row at the bottom) and **Formatting** (a format string, such as `{{value}} m²`). The arrows reorder rows, the **X** removes one.

**The buttons.** **Export IFC to XLSX** (the label follows the format) writes the sheet; **Import to IFC** reads one back, as described above.

## Send the sheet out

If you're starting here, open `ARC-13-classified.ifc`. In [Chapter 52](52-advanced-property-sets.md#use-the-templates-in-the-panels) you gave the ten office spaces a placeholder **Tenancy**, their own use; the letting agent, Hafen Immobilien, will replace it with tenant names.

1. Open *Quality and Coordination › Collaboration › Spreadsheet Import/Export*. Tick **Load from Memory**.
2. Click **Add Search Group**. Set its drop-down to **Class**, click **Add Filter** and type `IfcSpace`. Change the drop-down to **Property**, click **Add Filter**, and enter `KMU_Space`, `Tenancy`, *contains*, `Office`. Click **Select** to check it: ten spaces are selected.
3. Add three attribute rows:

    | Query | Header | Sort |
    | --- | --- | --- |
    | `Name` | Room | Ascending |
    | `LongName` | Use | |
    | `KMU_Space.Tenancy` | Tenant | |

4. Click the **gear**. Set **Output format** to *xlsx* and leave **Include GlobalId** ticked.
5. Click **Export IFC to XLSX** and save as `exchange/RHQ-tenancies-to-agent.xlsx`, in an `exchange` folder beside the model.

![Screenshot 54-02 · Spreadsheet Import/Export set up as in steps 1 to 4: Load from Memory, the settings with xlsx, the search for offices, and three rows with their sort column](images/54-02-spreadsheet-panel.png)

Open the sheet to look before it goes. Four columns: GlobalId, Room, Use and Tenant, ten rows, sorted by room number. Hide or narrow the GlobalId column, but don't delete it: it's how each row finds its room again. Whatever else the agent does to the sheet won't matter, because only the Tenant column is coming back.

## Bring the answers back

The agent's reply is in the repository as [`exchange/RHQ-tenancies-from-agent.xlsx`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/harbour/exchange/RHQ-tenancies-from-agent.xlsx): Rhein Energie AG takes Level 1, a law firm half of Level 2, a lab Level 3; one office is vacant, and the lobbies are common parts.

1. Save a copy of the agent's file as `RHQ-tenancies-import.xlsx`, and keep the original as it arrived.
2. In the copy, delete the **Room** and **Use** columns. Two columns are left: GlobalId and Tenant. Check every Tenant cell has a value; type `N/A` in any that should have none. Save.
3. In the panel, delete the `Name` and `LongName` attribute rows with their **X**, so the only row is `KMU_Space.Tenancy`. The panel's rows and the sheet's columns now match: one attribute for one column after the GlobalId.
4. Save the model first, so you can go back. Then click **Import to IFC** and choose `RHQ-tenancies-import.xlsx`.

Select office 02.03 and look at its *KMU_Space*: **Tenancy** reads *Kanzlei Vogt & Partner*. Its name is still `02.03`.

!!! danger "What the import would have done with all four columns"
    Try it on a copy if you want to see it: import the agent's file as it arrived, with the three attribute rows in the panel. Every room's **Name** becomes a number: `01.03` turns into `1.03`, and `00.02` into `0.02`, though nobody touched those cells. Any Tenant cell left empty becomes the text `nan`. Neither shows an error.

![Office 01.03 after the import: the tenant's name in KMU_Space.Tenancy](images/54-01-imported-tenancy.png)

## Check before you commit

The import has no preview and no report, so check what it did. In the Python Console:

```python
import bonsai.tool as tool
import ifcopenshell.util.element as U
for space in sorted(tool.Ifc.get().by_type("IfcSpace"), key=lambda s: s.Name):
    tenancy = U.get_pset(space, "KMU_Space", "Tenancy")
    if tenancy:
        print(space.Name, space.LongName, "·", tenancy)
```

Ten lines, every room number with its leading zero, no `nan`. Then save, and commit with a message that says where the data came from: *Tenancies from Hafen Immobilien, sheet of 4 December*. Put the sheet as it arrived in the commit too, so the source is kept with the change.

!!! tip "Keep the column setup"
    Save the panel's setup with **Save CSV Settings** as `exchange/tenancies.json`: the search, and the three rows for sending out. Next time, load it, export, and remove the context rows before importing.

## A safer import, by script

**Import to IFC** writes every value it's given. When the sheet comes from someone else, it's worth seeing first what would change. This script reads one column of the sheet as it arrived, compares it with the model, and prints the differences; set `APPLY` to `True` and run it again to write them:

```python
import openpyxl
import ifcopenshell.api.pset as PS
import ifcopenshell.util.element as U
import bonsai.tool as tool

model = tool.Ifc.get()
SHEET = "C:/rhq/exchange/RHQ-tenancies-from-agent.xlsx"    # the sheet as it arrived
COLUMN, PSET, PROP = "Tenant", "KMU_Space", "Tenancy"
APPLY = False                                              # True writes the changes

rows = openpyxl.load_workbook(SHEET, read_only=True).active.iter_rows(values_only=True)
headers = next(rows)
gid, col = headers.index("GlobalId"), headers.index(COLUMN)
for row in rows:
    try:
        element = model.by_guid(row[gid])
    except RuntimeError:
        print("not in this model:", row[gid]); continue
    new, old = row[col], U.get_pset(element, PSET, PROP)
    if new is None or str(new).strip() == "":
        print(f"{element.Name}: empty in the sheet, left as {old!r}"); continue
    if str(new) == old:
        continue
    print(f"{element.Name}: {old!r} -> {new!r}")
    if APPLY:
        pset = U.get_pset(element, PSET)
        pset = model.by_id(pset["id"]) if pset else PS.add_pset(model, product=element, name=PSET)
        PS.edit_pset(model, pset=pset, properties={PROP: str(new)})
```

On `ARC-13-classified.ifc` with the agent's sheet, untouched, it prints ten lines, from `00.02: 'Office lobby' -> 'Common parts'` to `03.04: 'Office east' -> 'Hafenlabor GmbH'`, and nothing else. Three things make it safer than the panel. It finds columns by their header, not their position, so extra columns in the sheet don't matter and nothing has to be deleted. It reads the cells with openpyxl, which keeps a text cell as text, so `01.03` stays `01.03`. And it skips empty cells instead of writing `nan`, and says so.

It's written for one property; change `COLUMN`, `PSET` and `PROP` for another. For an attribute, such as **Description**, replace the last two lines with `element.Description = str(new)`.

## From the command line

IfcCSV is also a command-line tool, for exports that run by themselves, such as a weekly tenancy list from the latest model. With IfcOpenShell installed (`pip install ifccsv`):

```bash
python -m ifccsv -i ARC-14-tenancies.ifc -s tenancies.csv -f csv \
    -q "IfcSpace, KMU_Space.Tenancy != NULL" \
    -a Name LongName KMU_Space.Tenancy --headers Room Use Tenant \
    --sort Name --order ASC --export
```

It writes the same four columns as the panel, ten rows sorted by room. Without `--export` it imports instead, with the same column rules as the panel, so trim the sheet first.

## Use CSV when you can

A plain CSV file is read as text, so `01.03` stays `01.03` and an empty cell stays empty. It's the safer format for a round trip, as long as nobody opens it in a spreadsheet program and saves it, because that's where the conversions happen. Use it between tools, such as a script or a database export; use `.xlsx` for people, and trim the columns as above.

## Check your model

| Check | Expected |
| --- | --- |
| Office spaces | 10 with `KMU_Space.Tenancy` from the agent: *Common parts* (4), *Rhein Energie AG* (2), *Hafenlabor GmbH* (2), *Kanzlei Vogt & Partner*, *Vacant* |
| Room numbers | Unchanged: `00.02`, `01.01`… with leading zeros |
| Files | `exchange/RHQ-tenancies-from-agent.xlsx`, as received, committed with the model |

## Common problems

**The agent's colours, notes and column widths were lost when I sent the sheet again.**
: The export replaced the first sheet. Tick **Preserve Existing**, and export into the agent's file: the values are updated and the rest is kept.

**The semicolons and commas are in the wrong cells in Excel.**
: The spreadsheet's locale expects a different delimiter. Set **Delimiter** to *;* for a German-locale Excel or Calc, or open the file with the program's import dialog and choose the delimiter there.

**Nothing changed after the import.**
: The first column isn't the GlobalId, or the GlobalIds aren't in this model: the sheet was exported from another file, or **Include GlobalId** was off. Export again from this model.

**Values went into the wrong property.**
: The sheet's columns and the panel's attribute rows don't line up. After the GlobalId, column 2 goes to row 1, column 3 to row 2. Remove rows or columns until they match.

**A property now reads `nan`.**
: A cell was empty. Type the value, or `N/A` for no value, and import again.

**Room names became numbers.**
: The Name column was imported. Reopen the model you saved before importing, trim the sheet, and import again.

## Checkpoint

`ARC-14-tenancies.ifc`: the office spaces' tenancies from the letting agent, imported from a trimmed copy of their sheet.

## Next

[Chapter 55](55-ids-for-an-eir.md) writes the client's information requirements as an IDS file and checks the model against them.

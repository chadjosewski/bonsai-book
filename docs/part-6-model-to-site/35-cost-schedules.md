---
shots:
- id: 35-01
  file: images/35-01-cost-items.png
  kind: ui
  size: [1219, 670]
  status: recipe
  checkpoint: 35-costs
  crop: [3224, 1149, 3834, 1484]
  setup: |
    schedule = [s for s in tool.Ifc.get().by_type("IfcCostSchedule") if s.Name == "Design-stage estimate"][0]
    bpy.ops.bim.enable_editing_cost_items(cost_schedule=schedule.id())
    props = bpy.context.scene.BIMCostProperties
    props.active_cost_item_index = [i for i, c in enumerate(props.cost_items) if c.identification == "330"][0]
    C.tab("SCHEDULING")
    C.properties_width(610)
- id: 35-02
  file: images/35-02-cost-export.png
  kind: ui
  size: [1182, 324]
  status: recipe
  checkpoint: 35-costs
  image: true
  wait: 120
  setup: |
    import os
    # The XLSX that Schedule tools > Export spreadsheet wrote, as LibreOffice Calc calculates it, with
    # the columns widened and the numbers formatted.
    rows = [v for v, _ in C.sheet_values(os.path.join(C._project_dir(), "costs", "design-stage-estimate.xlsx"))]
    header, rows = rows[0][:5], [r[:5] for r in rows[1:] if r[0] is not None]
    def num(v, places):
        return "" if v in (None, "") else f"{float(v):,.{places}f}"
    rows = [[r[0], r[1], num(r[2], 2), num(r[3], 0), num(r[4], 2)] for r in rows]
    C.table_png("shot-33-02", header, rows, [123, 463, 184, 155, 211], (1182, 324),
                align="llrrr", font=31, header_font=32, row_h=41.5, margin=(20, 16))
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [42 · Cost schedules, rates and currency](../v1-5-part-06/042.md).

# 35. Cost schedules

--8<-- "tested-on.md"

[Chapter 34](34-quantity-takeoff.md) gave every element its quantities. This chapter prices them. You'll build a design-stage estimate for the reference building as an IFC cost schedule. Its quantities are linked to model elements, so the estimate follows the design. Then you'll export it to a spreadsheet, and build the same schedule a second way, from a CSV file.

## Concepts

### Cost schedules and cost items

IFC stores estimates in the model itself:

| IFC entity | What it is | In this chapter |
| --- | --- | --- |
| `IfcCostSchedule` | One estimate, budget or tender. Its predefined type says which: `COSTPLAN`, `ESTIMATE`, `TENDER`, `BUDGET`, `SCHEDULEOFRATES` and others | "Design-stage estimate", a `COSTPLAN` |
| `IfcCostItem` | One line of the estimate. Items nest: a **summary** item at the top, with child items below it | Cost group 300 with five children |
| `IfcCostValue` | A rate or amount on an item: a fixed value, or the sum of its children | €420 per m² of external wall |
| Quantity | How much of the item there is: an area, volume or count, typed in or taken from elements | 566.21 m² of wall |

An item's total is its quantity times its value. A summary item adds up its children.

### Linked quantities

The useful part is the link. When you assign elements to a cost item, Bonsai reads a quantity from each element's base quantities and adds them up. The item remembers which elements it counts, so when the design changes you re-run the take-off and the estimate follows.

The items in this chapter use German DIN 276 cost groups as identifiers (300 *Building construction*, 330 *External walls* and so on). Any system works: NRM, Uniformat or your office's own codes. Classifying the cost items themselves, as [Chapter 26](../part-4-data/26-classification-and-bsdd.md) does for elements, is left for a later edition.

## Set up the schedule

If you're starting here, open [`34-quantities.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/34-quantities.ifc). Make sure its base quantities are current: run the take-off from [Chapter 34](34-quantity-takeoff.md#run-the-take-off) if you've changed the geometry.

1. Open the **Costing and Scheduling** tab and find **Cost Schedules**.
2. Click the **+** next to *No Cost Schedules found.* to add a schedule.
3. Click its pencil icon and set **Name** to `Design-stage estimate`, **PredefinedType** to `COSTPLAN` and **Status** to `DRAFT`. Confirm with the tick.
4. Click the list icon next to the schedule to start editing its items.
5. Under **Settings**, click **Project Currency**. Choose **EUR** (or your currency) and click the **+** next to it. An estimate without a currency is just numbers.

## Build the items

The estimate has one summary item with five children:

| Identification | Name | Quantity from | Rate (€) |
| --- | --- | --- | --- |
| 300 | Building construction | Sum of children | |
| 330 | External walls | `NetSideArea` of the `EW-340` walls | 420 / m² |
| 334 | External windows and doors | Count of windows and the door | 1,100 each |
| 351 | Floor structures | `NetArea` of the slabs | 190 / m² |
| 352 | Floor finishes | `NetArea` of the `FL-80` coverings | 75 / m² |
| 363 | Roof coverings | `NetArea` of the `RF-260` covering | 160 / m² |

The rates are illustrative, not market prices.

1. In **Cost Item Tools**, click **Add Summary Cost**.
2. Select the new item and click **Edit**. A row of icons appears for the selected item: the pencil edits its attributes, the list icon its quantities, and the disc its values.
3. Click the pencil and set **Identification** to `300` and **Name** to `Building construction`. Confirm with the tick.
4. With 300 selected, click **Add** five times to add the children. Set each one's identification and name from the table.

### Assign quantities from the model

For each child item:

1. Select the elements to count. A search from [Chapter 27](../part-4-data/27-bulk-editing.md) is quickest: for 330, search for `IfcWall, type="EW-340"`.
2. Select the cost item in the list and open **Cost Item Quantities**.
3. Under the *Elements* list, choose the quantity to read, for example `NetSideArea` for walls or `NetArea` for slabs and coverings.
4. Click the quantity icon next to **Elements**. The selected elements appear in the list, and the item's quantity becomes their sum.

For 334, select the windows and the door and click the **+** instead. It assigns the elements as a **count**, with no quantity name: 9.

!!! warning "Only visible elements are assigned"
    If a drawing is active, elements outside it are hidden, and only the visible ones get assigned, without any warning. Check the *Elements (n)* count against what you expect. Before assigning, switch back to the full model: in *Drawings*, deactivate the drawing, or run `bpy.ops.bim.activate_model()`.

The quantity is stored as an `IfcQuantityArea` (or volume, or count) on the cost item, linked to the elements. Use the select icon next to *Elements* to show which elements an item counts.

### Add rates and the total

1. Select 330 and click the disc icon (*Values*) in the **Edit** row. Choose **Fixed** as the cost type, type `420` and click **Add Value**.
2. Repeat for the other children with the rates from the table.
3. Select 300, choose **Sum** as the cost type and click **Add Value**. Its value is now the sum of its children's totals.

![Screenshot 35-01 · The cost items with quantities, rates and totals](images/35-01-cost-items.png){ width="610" }

The columns are narrow at this panel width; widen the Properties editor, or read the totals from the export below. The estimate for the reference building:

| Item | Quantity | Rate | Total (€) |
| --- | --- | --- | --- |
| 330 External walls | 566.21 m² | 420 | 237,809.74 |
| 334 External windows and doors | 9 | 1,100 | 9,900.00 |
| 351 Floor structures | 856.01 m² | 190 | 162,641.50 |
| 352 Floor finishes | 580.20 m² | 75 | 43,514.63 |
| 363 Roof coverings | 216.00 m² | 160 | 34,560.00 |
| **300 Building construction** | | | **488,425.87** |

The quantities are shown rounded, but each total is worked out from the stored value. That's why 566.21 × 420 = 237,808.20 doesn't match the table: the stored area is 566.2136642… m², and 566.2136642 × 420 = 237,809.74. Check a line by multiplying the full value (in *Object Information › Quantity Sets*, or in the export), not the rounded one.

The quantities match the by-type totals from [Chapter 34](34-quantity-takeoff.md#export-quantities-by-type), as they should.

## When the design changes

A linked cost item doesn't copy the elements' quantities: it points at the same quantity entries in the IFC file. Run the quantity take-off again ([Chapter 34](34-quantity-takeoff.md#run-the-take-off)) and it updates those entries in place, so the estimate follows without re-assigning anything.

The link breaks only if a quantity is deleted and created again, for example by removing an element's quantity set by hand. Then select the elements and assign them to the item again.

New elements, such as a wall added after the estimate, aren't in any item until you assign them. Use **Schedule tools › Unassigned** to select the elements that aren't in any cost item.

## Export to a spreadsheet

1. In **Schedule tools**, click **Export spreadsheet**.
2. Choose **XLSX** as the format, and a folder: `costs/` next to the IFC.

The export writes the items with their quantities and values, and **formulas** for the totals: `=C3*D3` for each item and `=SUM(...)` for the summary. Open it in Excel or LibreOffice, and the totals calculate there.

![Screenshot 35-02 · The XLSX export in LibreOffice Calc, with the columns widened](images/35-02-cost-export.png){ width="560" }

The sheet is a snapshot: changes in it don't come back into the model. The export is in the repository as [`design-stage-estimate.xlsx`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/costs/design-stage-estimate.xlsx).

!!! bug "ODS export: the summary total is broken"
    The **ODS** export writes the summary formula with commas, `=SUM(E3,E4,…)`. LibreOffice expects semicolons in ODS files and shows `Err:508` in the summary row. The item totals are fine. Use **XLSX**, or replace the commas with semicolons by hand. Listed as [E-10](../appendices/upstream-errata.md).

## Import a schedule from CSV

Estimators often work from a spreadsheet of items and rates. Bonsai can turn one into a cost schedule, and assign the quantities while it does.

The CSV needs these columns:

| Column | Meaning |
| --- | --- |
| `Index` | Nesting level: 1 for top-level items, 2 for their children, and so on |
| `Identification` | The item code |
| `Name` | The item name |
| `Unit` | The quantity's unit, for information |
| `Value` | The rate. Summary items without a value add up their children |
| `Query` | Optional: a search query selecting the elements to assign, in the syntax of [Chapter 27](../part-4-data/27-bulk-editing.md) |
| `Property` | Optional: the quantity to read from those elements. Empty means count them |

The reference file, [`design-estimate.csv`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/costs/design-estimate.csv):

```csv
Index,Identification,Name,Unit,Value,Query,Property
1,300,Building construction,,,,
2,330,External walls,m2,420,"IfcWall, type=""EW-340""",NetSideArea
2,334,External windows and doors,,1100,IfcWindow + IfcDoor,
2,343,Columns and beams,m3,650,IfcColumn + IfcBeam,NetVolume
2,351,Floor structures,m2,190,IfcSlab,NetArea
2,352,Floor finishes,m2,75,"IfcCovering, type=""FL-80""",NetArea
2,363,Roof coverings,m2,160,"IfcCovering, type=""RF-260""",NetArea
```

It adds one item the manual schedule left out: 343 *Columns and beams*, priced by volume.

1. In **Cost Schedules**, click the import icon next to the **+**.
2. Choose `costs/design-estimate.csv`. Leave **Is Schedule Of Rates** off: that option makes a rate library rather than an estimate.
3. Click **Import Cost Schedule CSV**.

Bonsai creates a schedule named after the file, `design-estimate`, with the items nested by `Index`, rates as fixed values, and quantities assigned from the queries. Set its predefined type and status as for the manual schedule. With the extra 3.29 m³ of columns and beams at €650, its total is **€490,564.63**.

The schedule stays linked to the CSV (*Linked CSV* in the schedule's settings), and the refresh icon updates it from the file. Know what refresh does before you click it: it doesn't edit the existing items, it *deletes* them and imports the CSV again. The new items have new identities (GlobalIds), and anything you added to the items inside Bonsai and not in the CSV, such as a description, is lost.

So treat the CSV as the master. Before a refresh, save a copy of the IFC, and carry any edits you made in Bonsai back into the CSV. After it, check the item count, that each item still has its quantities assigned, and the total, against the copy.

!!! tip "Which route?"
    Build by hand to learn how items, quantities and values fit together. Use CSV for real estimates: the item list and rates live in a file the estimator can edit, and the queries make the element assignment repeatable.

## The cost panels in full

### Cost Schedules

With no schedule open, the top row reads *N Cost Schedules Found* (or *No Cost Schedules found.*), with **Export All Schedules** and a printer icon (**Export Cost Schedule to PDF**) when there are any, **+** to add a schedule and the **import** icon for a CSV. Each schedule row shows *name[type]* and:

| Button | What it does |
| --- | --- |
| List | Opens the schedule's items for editing |
| Pencil | Edits the schedule's attributes, such as **Name**, **PredefinedType** and **Status** |
| Duplicate (**Copy Cost Schedule**) | Copies the schedule with its items |
| **X** | Deletes the schedule |

While a schedule is open, the panel shows *Currently editing: name[type]*, a cross to close it, and:

- **Linked CSV**: the CSV file it was imported from, with a refresh icon to re-read it and an **X** to unlink it, or *No CSV file found* and an import icon.
- **Schedule tools**: **Export spreadsheet** (CSV, XLSX or ODS to a folder), **Generate spreadsheet browser** (opens the schedule in Bonsai's web interface in your browser), **Assigned** (selects every element the schedule counts) and **Unassigned** (selects every element no cost item counts).
- **Settings**: **Project Currency** shows the currency, with an **X** to remove it, or *No currency set* with a currency drop-down (or **Custom** and an ISO 4217 code) and **+**. **Schedule Columns** adds named columns: each column is a *category*, so an item can carry a separate value per column, such as *Labour* and *Material*.

**Cost Item Tools.** **Add Summary Cost** adds a top-level item; **Expand All** and **Contract All** open or close the tree. For the highlighted item: **Add** (a child), **Copy** and **Delete**, and **Edit**, which shows a second row:

| Button | What it does |
| --- | --- |
| Link (**Change Cost Item Parent**) | Turns on parent-picking: a link icon appears on every row; click one to move the highlighted item under it |
| Sort (**Enable Reorder**) | Shows up and down arrows on the rows |
| Properties (**Quantities**) | Edits the item's own quantities |
| Disc (**Values**) | Edits the item's values |
| Pencil | Edits the item's attributes: **Identification**, **Name**, **Description** and more |

**The list.** Columns are **ID**, **Name**, **Unit**, **Quantity**, **Value**, any schedule columns, and **Total Cost** (**Rate** for a schedule of rates). Double-click an ID or name to rename it. A magnifier in the value column shows which rate an item takes its value from.

**Quantities** (properties icon): a drop-down for the quantity class (*IfcQuantityArea*, *IfcQuantityVolume*, *IfcQuantityCount* and so on; fixed once the item has one) and **+** to add a quantity you type in. Each quantity has a pencil and an **X**.

**Values** (disc icon): a cost type and **Add Value**. **Fixed** takes a number, **Sum** adds up the children, and **Category** takes a column name. Each value has a **formula** icon, which lets you type the value as a formula such as `420 * 1.19`, a pencil for its attributes, and an **X**.

### Cost Item Quantities

Opens below the list for the highlighted item, with three columns:

- **Elements (n)**: the arrow selects them. With elements selected: the quantity-name drop-down and the **properties** icon assign them with that quantity; **+** assigns them as a count; minus removes them. **Show nested** includes the elements of child items. **Clear assignments** removes them all.
- **Tasks (n)**: the same for the task highlighted in *Work Schedules* ([Chapter 36](36-work-schedules-4d/index.md)).
- **Resources (n)**: the same for the resource highlighted in *Resources*. The **disc** icon (**Calculate Cost Item Resource Value**) replaces the item's values with a value calculated from its resources.

Each assigned row shows the element and its quantity, with an arrow to select it and an **X** to unassign it.

### Cost Item Rates

A drop-down of the project's cost schedules, and the items of the one chosen. Choose a schedule of rates, such as one imported with **Is Schedule Of Rates**. Highlight a rate and click the **copy** icon (**Assign Cost Rate Value**) to give the highlighted cost item that rate. The item keeps pointing at the rate, so changing the rate changes every item that uses it.

### Cost Item Types

Replaces *Cost Item Quantities* when the open schedule is a schedule of rates. A rate is assigned to element *types* rather than elements: select some occurrences (or the types themselves) and click **+** to assign their types, minus to remove them, and the arrow to select them.

### 5D Tools

**Get Product Cost Assignments** lists every cost item that counts the selected element, with its share of the item's quantity. The pen icon on a row highlights that item in its schedule.

## Common problems

**An item's quantity is too low.**
: Some elements were hidden when you assigned them (see the warning above), or they aren't in the item at all. Check *Elements (n)* and use the select icon to see which ones are counted.

**The quantity dropdown is missing.**
: The selected elements have no base quantities. Run the quantity take-off first.

**The summary total is zero.**
: It needs a **Sum** value. A summary item with no value doesn't add up its children.

**Quantities didn't change after a design change.**
: Base quantities are stored values. Run the take-off again; the cost items follow.

## Checkpoint

[`35-costs.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/35-costs.ifc): everything from Chapter 34, with the EUR currency, the manual "Design-stage estimate" schedule and the CSV-imported "design-estimate" schedule. The CSV and the XLSX export are in [`project/costs/`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project/kmu/costs).

## Next

[Chapter 36](36-work-schedules-4d/index.md) adds time: a construction schedule whose tasks build the model step by step.

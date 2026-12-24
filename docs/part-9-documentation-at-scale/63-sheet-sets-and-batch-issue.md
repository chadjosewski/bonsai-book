---
shots:
- id: 63-01
  file: images/63-01-sheet-a-201.png
  checkpoint: ARC-23-sheet-set
  svg: sheets/A-201 - SOUTH AND NORTH ELEVATIONS.svg
  px_per_mm: 2
  setup: |
    C.create_drawing("SOUTH ELEVATION")
    C.create_drawing("NORTH ELEVATION")
    C.create_sheet("A-201")
  kind: ui
  status: recipe
  project: harbour
- id: 63-02
  file: images/63-02-sheets-panel.png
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
    C.properties_width(800)
    C.tab("DRAWINGS")
    C.open_panels(["BIM_PT_tab_sheets"], ["BIM_PT_sheets", "BIM_PT_tab_sheets"], [])
    dp = tool.Drawing.get_document_props()
    C.op("load_sheets")
    s = next(x for x in tool.Ifc.get().by_type("IfcDocumentInformation") if x.Scope == "SHEET" and x.Identification == "A-101")
    C.op("expand_sheet", sheet=s.id())
    dp.active_sheet_index = next(i for i, x in enumerate(dp.sheets) if x.ifc_definition_id == s.id())
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_sheets"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()
    C.op("disable_editing_sheets")
    C.restore_panels()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [77 · Batch issue to PDF and DWG](../v1-5-part-09/077.md).

# 63. Sheet sets and batch issue: PDF and DWG

--8<-- "tested-on.md"

Three sheets can be made and issued one at a time. The Rheinhafen Quarter's design set has twenty-two, and each issue means creating every drawing, every sheet, the PDFs, the CAD files for the consultants, and an up-to-date register, all from the same state of the model. In this chapter you'll lay out the rest of the set, create everything in two clicks, bring the register up to date with a script, and put the issue together with the names the client's document system expects. By the end you'll have the checkpoint `ARC-23-sheet-set.ifc`.

## Concepts

### Number sheets by series

A sheet number says what's on the sheet before anyone reads its title. KMU numbers architecture sheets `A-` and a series:

| Series | Holds | In this set |
| --- | --- | --- |
| `A-0xx` | General: register, site | A-000 register, A-001 site plan |
| `A-1xx` | Plans | A-100 to A-107 Building A, A-111 and A-112 Building B, A-121 to A-123 phases |
| `A-2xx` | Elevations | A-201 south and north, A-202 east and west |
| `A-3xx` | Sections | A-301 A-A, A-302 B-B |
| `A-4xx` | Interior elevations | A-401, A-402 the market hall |
| `A-5xx` | Details | A-501 |

Leave gaps: a new storey or a new section fits in without renumbering, and a sheet number never changes once it's been issued.

### One issue, one state

Everything in an issue must come from the same model. A plan created on Monday and a section created on Wednesday, after a wall moved, disagree, and the contractor will find out where. So an issue is made in one go: check the model ([Chapter 57](../part-8-data-that-works/57-model-quality.md)), create all the drawings, then all the sheets, then export, without changing the model between.

### What goes out

| File | For | From |
| --- | --- | --- |
| PDF, one per sheet | Everyone: the contract set | The sheet SVGs |
| DXF, one per drawing | Consultants who trace over the drawings in CAD | The drawing SVGs |
| IFC | Consultants and the client's model checker | The model, as in Chapter 57 |
| The register | Everyone: what's in the issue, at which revision | Sheet A-000 |

Bonsai writes DXF, not DWG. Every CAD program that reads DWG reads DXF; if a consultant insists on DWG, convert with their tool or the free ODA File Converter.

### Layouts and sheets

Each sheet is two SVG files, and only one of them is yours:

| File | Folder | What it is | Edit it? |
| --- | --- | --- | --- |
| The **layout** | `layouts/` | The title block's file name, and each drawing's or schedule's position and size on the paper, as `<image>` links | Yes: Bonsai writes it when you add or move a view, and you can move views in Inkscape |
| The **sheet** | `sheets/` | The finished sheet: the title block filled in, every drawing and schedule copied in, the view titles drawn | No: it's rebuilt from the layout each time |

So the layout is the sheet's source, and it's small: a few lines per sheet. That's also why the layouts are worth keeping in version control with the model ([Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md)), and the sheets aren't: they can always be made again.

### What the DXF holds

Bonsai's DXF is the drawing's **linework only**, so tell the consultants what they're getting:

- Every cut and projected line, as lines and closed polylines. On the ground floor plan: 1,346 lines and 238 polylines.
- **On one layer**, `0`. No separation by class or material.
- **In millimetres on the paper**, not in metres in the model. At 1:100, scale it by 100 to get millimetres in the building, and it starts where the drawing's corner is, not at the project origin.
- **No annotation, text, hatches or underlay.** Tags, dimensions, levels and grids' bubbles aren't in it, nor curved lines.

That's enough to trace over or to check a consultant's layout against, which is what it's for. A consultant who needs the building in their coordinates and layers should take the IFC instead.

## Lay out the rest of the set

If you're starting here, open `ARC-22-titleblock.ifc`.

Add each sheet on **KMU-A1** and place its drawings, as in [Chapter 62](62-title-blocks-and-revisions.md#put-the-first-sheets-on-it):

| Sheet | Drawings |
| --- | --- |
| A-100 B1 PLAN, A-102 to A-106 LEVEL 1–5 PLAN, A-107 ROOF PLAN | The storey's Building A plan |
| A-111 MARKET HALL PLAN, A-112 GALLERY PLAN | Building B's plans |
| A-121 to A-123 MARKET HALL EXISTING, DEMOLITION, NEW | The three phase plans |
| A-201 SOUTH AND NORTH ELEVATIONS | Both, one above the other |
| A-202 EAST AND WEST ELEVATIONS | Both, side by side |
| A-301 SECTION A-A, A-302 SECTION B-B | One each |
| A-401, A-402 MARKET HALL NORTH WALL, SOUTH WALL | One each: at 1:50 each fills most of the sheet |
| A-501 DETAILS | Both details |

Arrange each layout so nothing runs into the title panel at the bottom right ([Chapter 32](../part-5-documentation/32-sheets-and-titleblocks.md#arrange-the-drawings)). Then fill in the title block fields: every new sheet is at **Revision** `P01`, **LastRevisionTime** `2026-12-18T00:00:00`, **Description** `P01 Design issue 1`, with the same **Purpose** and **IntendedUse** as before. With nineteen new sheets, a script is quicker than the Documents panel:

```python
import bonsai.tool as tool
import ifcopenshell.api.document

model = tool.Ifc.get()
for sheet in model.by_type("IfcDocumentInformation"):
    if sheet.Scope == "SHEET" and not sheet.Revision:
        ifcopenshell.api.document.edit_information(model, information=sheet, attributes={
            "Revision": "P01", "LastRevisionTime": "2026-12-18T00:00:00", "Description": "P01 Design issue 1",
            "Purpose": "S2 For information", "IntendedUse": "Design stage"})
        print(sheet.Identification, sheet.Name)
```

It only touches sheets without a revision, so the three from Chapter 62 keep theirs.

![Sheet A-201: the south and north elevations](images/63-01-sheet-a-201.png)

## Bring the register up to date

The register must list every sheet at its current revision. Rather than typing twenty rows by hand, read them from the sheets: this adds a row for every sheet revision the register doesn't have yet, and leaves the existing rows alone.

```python
import pandas

path = "C:/projects/rheinhafen/schedules/RHQ-drawing-register.ods"       # your project's
register = pandas.read_excel(path, engine="odf", dtype=str)
listed = set(zip(register["Sheet"], register["Revision"]))
new = [{"Sheet": s.Identification, "Title": s.Name, "Revision": s.Revision,
        "Date": s.LastRevisionTime[:10], "Description": s.Description.split(" ", 1)[1]}
       for s in model.by_type("IfcDocumentInformation")
       if s.Scope == "SHEET" and (s.Identification, s.Revision) not in listed]
register = pandas.concat([register, pandas.DataFrame(new)], ignore_index=True)
register.sort_values(["Sheet", "Revision"], kind="stable").to_excel(path, index=False, engine="odf")
print(len(new), "rows added")
```

In the Python Console `model` is `tool.Ifc.get()`, as in the script above; from a terminal, use `model = ifcopenshell.open("ARC-23-sheet-set.ifc")`. Run it before every issue. The first time, it prints *20 rows added*: the three rows from Chapter 62 stay, and the twenty other sheet revisions are added, A-000's P02 among them. Then build the schedule again (*Schedules*, **Build Schedule**), so A-000 shows the new rows.

!!! note "pandas in Blender"
    Bonsai brings pandas with it, for its own spreadsheet tools, so the script runs in Blender's Python Console. Outside Blender, install it with `pip install pandas odfpy`.

## Create everything

1. Check the model with the office's script ([Chapter 57](../part-8-data-that-works/57-model-quality.md#run-every-check)). Don't issue a model that fails.
2. In *Drawings*, click **Select All Drawings** (the tick-box icon), so every drawing is ticked. Then ++shift++-click **Create Drawing**: Bonsai creates every ticked drawing, one after another, without opening them. Twenty-four drawings take a few minutes, longest for the elevations with their underlays.
3. In *Sheets*, click **Select All Sheets**, then ++shift++-click **Create Sheets**. Every sheet is built in `sheets/`, with its drawings and title block filled in. If Bonsai's **SVG to PDF Command** is set ([Chapter 32](../part-5-documentation/32-sheets-and-titleblocks.md#pdf)), a PDF is written beside each.
4. For the consultants: ++shift++-click **Convert SVG to DXF** in *Drawings*, which converts every ticked drawing.

![Screenshot 63-02 · The Sheets panel on ARC-23, loaded: the sheets in number order, each ticked by Select All Sheets, and A-101 expanded to its title block, X - KMU-A1.svg (its drawing follows; the list scrolls)](images/63-02-sheets-panel.png){ width="800" }

Open A-000, a plan, an elevation and the details. Read each view title and follow one reference back to its drawing. At the construction issue, check [A-111 and A-112](../appendices/drawing-sets.md#a-111-market-hall-plan) against A-121 through A-123. If the lean-to or the transverse walls reappear on the finished hall plan, inspect the camera’s **Exclude** filter. A clean title block can accompany a drawing of the wrong phase.

## Put the issue together

The client's document system expects ISO 19650 file names, like the model's in [Chapter 57](../part-8-data-that-works/57-model-quality.md#issue-it): `RHQ-KMU-ZZ-ZZ-DR-A-0101` for drawing A-101, with the revision kept separately. Copy the files into an issue folder under those names, leaving Bonsai's own files as they are, so the next issue starts from the same place. In the Python Console:

```python
import pathlib, shutil

project = pathlib.Path("C:/projects/rheinhafen")                        # your project's
issue = project / "issue" / "2026-12-22"
issue.mkdir(parents=True, exist_ok=True)
for sheet in model.by_type("IfcDocumentInformation"):
    if sheet.Scope == "SHEET":
        number = sheet.Identification.replace("A-", "")
        for ext in ("pdf", "svg"):
            source = project / "sheets" / f"{sheet.Identification} - {sheet.Name}.{ext}"
            if source.exists():
                shutil.copy(source, issue / f"RHQ-KMU-ZZ-ZZ-DR-A-0{number}-{sheet.Revision}.{ext}")
```

Add the model as issued, the register as a PDF, and a covering note listing what changed (the register's new rows) and any known failures ([Chapter 57](../part-8-data-that-works/57-model-quality.md#make-git-check-every-commit)). Commit and tag, as for the model: `issue-2026-12-22`.

### The transmittal

Every issue goes with a **transmittal**: the list of what's in it, each document with its number, revision and suitability, so the client's document controller can check what arrived and file it. It comes from the same sheets, so it can't disagree with the title blocks. This writes it as a spreadsheet the document system can import, and checks each name against the ISO 19650 pattern on the way:

```python
import csv
import re
import ifcopenshell

ISO_NAME = re.compile(r"^RHQ-KMU-ZZ-ZZ-DR-A-\d{4}$")   # project-originator-volume-level-type-role-number

model = ifcopenshell.open("ARC-23-sheet-set.ifc")
sheets = sorted((s for s in model.by_type("IfcDocumentInformation") if s.Scope == "SHEET"),
                key=lambda s: s.Identification)
with open("transmittal-2026-12-22.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Document", "Sheet", "Title", "Revision", "Suitability", "Date"])
    for s in sheets:
        document = "RHQ-KMU-ZZ-ZZ-DR-A-0" + s.Identification.removeprefix("A-")
        if not ISO_NAME.match(document):
            print("not an ISO 19650 name:", document)
        writer.writerow([document, s.Identification, s.Name, s.Revision,
                         s.Purpose.split()[0], s.LastRevisionTime[:10]])
print(len(sheets), "sheets in the transmittal")
```

It writes one row per sheet:

```text
Document,Sheet,Title,Revision,Suitability,Date
RHQ-KMU-ZZ-ZZ-DR-A-0000,A-000,DRAWING REGISTER,P02,S2,2026-12-22
RHQ-KMU-ZZ-ZZ-DR-A-0001,A-001,SITE PLAN,P02,S2,2026-12-22
RHQ-KMU-ZZ-ZZ-DR-A-0100,A-100,B1 PLAN,P01,S2,2026-12-18
…
```

The name's fields are fixed by the project's information protocol: the project `RHQ`, the originator `KMU`, the volume and level `ZZ` (all), the type `DR` (drawing), the role `A` (architect) and a four-digit number. A sheet numbered outside the pattern, such as `A-1001`, would be reported before the client's system rejects it. Put the transmittal in the issue folder with the files.

### A partial issue

The second design issue, P02, changes two sheets: the site plan, for the cycle stands, and the register. Issuing all twenty-two again would bury the change, so issue only what changed, with the rest listed in the register at the revisions already issued.

1. Create every drawing again, as before. The model is one state, and a drawing that wasn't meant to change but did is exactly what the [comparison in Chapter 72](../part-10-coordination-in-practice/72-comparing-issues-with-ifcdiff.md) would catch.
2. In *Sheets*, tick only the revised sheets, A-000 and A-001, and ++shift++-click **Create Sheets**.
3. Make the transmittal from the revised sheets only, by keeping the sheets whose revision date is the issue's. Add one line after `sheets = sorted(…)`:

```python
sheets = [s for s in sheets if s.LastRevisionTime.startswith("2026-12-22")]   # only what this issue revises
```

It then prints `2 sheets in the transmittal`, and lists A-000 and A-001 at P02. The register on A-000 still lists every sheet, so anyone can see that A-101 is still at P01 and wasn't reissued.

!!! warning "Don't edit a sheet after it's built"
    A sheet SVG is rebuilt from the layout and the drawings every time you create it. Anything typed into the sheet itself, in Inkscape or a browser, is lost at the next issue. Change the model, the drawing, the layout or the title block instead.

## Check your model

| Check | Expected |
| --- | --- |
| Sheets | 22 on KMU-A1: A-000, A-001, A-100 to A-107, A-111, A-112, A-121 to A-123, A-201, A-202, A-301, A-302, A-401, A-402, A-501 |
| Title blocks | Every sheet at P01 *Design issue 1*, except A-000 and A-001 at P02 |
| Register | 23 rows: one per sheet revision |

## Common problems

**++shift++-click opened one drawing instead of creating all.**
: Only *ticked* drawings are created. Tick them all first with **Select All Drawings**.

**Some drawings in the batch are blank.**
: Bonsai creates each from its camera. A camera moved or resized by mistake shows nothing; check the drawing on its own, and its camera in the Viewport.

**A sheet shows an old version of a drawing.**
: The sheet embeds the drawing's SVG as it was when the sheet was built. Create the drawing, then the sheet.

**The PDFs aren't written.**
: Bonsai's **SVG to PDF Command** isn't set, or the program it names isn't installed. Print the sheet SVGs to PDF from a browser instead ([Chapter 32](../part-5-documentation/32-sheets-and-titleblocks.md#pdf)).

**The consultant says the DXF is a hundred times too small.**
: It's in millimetres on the paper. Tell them the drawing's scale, or send the IFC.

**The DXF has no text or dimensions.**
: Bonsai's DXF is linework only. Send the PDF with it for the annotation.

**The register script adds rows that are already there.**
: A row's **Sheet** or **Revision** differs in spelling from the sheet's, such as a trailing space, so it isn't recognised. Correct the old row, then run it again.

**Two sheets in the transmittal have the same document number.**
: Two sheets have the same identification. Bonsai adds `-X` to a duplicate's number; renumber it in *Sheets*.

## Checkpoint

`ARC-23-sheet-set.ifc`: the design set on twenty-two sheets, with their title blocks, and the register listing every sheet revision.

## Next

[Chapter 64](64-schedules-that-round-trip.md) adds the schedules, and lets them carry data back into the model.

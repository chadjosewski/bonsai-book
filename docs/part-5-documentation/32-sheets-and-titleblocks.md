---
shots:
- id: 32-05
  file: images/32-05-titleblock-opengost.png
  kind: ui
  status: manual
- id: 32-01
  file: images/32-01-sheets-panel.png
  kind: ui
  size: [1219, 580]
  status: recipe
  checkpoint: 32-sheets
  crop: [3224, 197, 3834, 487]
  setup: |
    C.titleblocks()
    bpy.ops.bim.load_sheets()
    props = bpy.context.scene.DocProperties
    bpy.ops.bim.expand_sheet(sheet=[s for s in props.sheets if s.identification == "A-201"][0].ifc_definition_id)
    props.active_sheet_index = [i for i, s in enumerate(props.sheets) if s.identification == "A-101"][0]
    props.titleblock = "A2"
    C.tab("DRAWINGS")
    C.properties_width(610)
- id: 32-02
  file: images/32-02-sheet-a101.png
  kind: ui
  size: [1176, 831]
  status: recipe
  checkpoint: 32-sheets
  svg: sheets/A-101 - GROUND FLOOR PLAN.svg
  px_per_mm: 2.8
  setup: |
    C.titleblocks()
    C.create_drawing("GROUND FLOOR PLAN")
    C.create_sheet("A-101")
- id: 32-03
  file: images/32-03-sheet-a201.png
  kind: ui
  size: [1188, 840]
  status: recipe
  checkpoint: 32-sheets
  svg: sheets/A-201 - SOUTH ELEVATION AND SECTION.svg
  px_per_mm: 2
  setup: |
    C.titleblocks()
    C.create_drawing("SOUTH ELEVATION")
    C.create_drawing("EAST SECTION")
    C.create_sheet("A-201")
- id: 32-04
  file: images/32-04-titleblock.png
  kind: ui
  size: [1680, 208]
  status: recipe
  checkpoint: 32-sheets
  svg: sheets/A-101 - GROUND FLOOR PLAN.svg
  px_per_mm: 4
  crop: [0, 980, 1680, 1188]
  setup: |
    C.titleblocks()
    C.create_drawing("GROUND FLOOR PLAN")
    C.create_sheet("A-101")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [38 · Layouts, title blocks and sheets](../v1-5-part-05/038.md).

# 32. Sheets and title blocks

--8<-- "tested-on.md"

A drawing on its own is a picture. A sheet is what gets issued: a page of a fixed paper size, with a title block saying what it is, who made it and which revision it's at. In this chapter you'll set up three sheets for the reference building, place the drawings on them, customise the title block, and export the result as PDF and DXF.

## Concepts

### Sheets, layouts and references

| Thing | What it is | Where it lives |
| --- | --- | --- |
| **Sheet** | An `IfcDocumentInformation` with a number, name and revision | In the IFC file |
| **Layout** | An SVG that places the title block and drawings on the page, by reference | `layouts/` next to the IFC file |
| **Title block** | An SVG template for the page border and title panel | `layouts/titleblocks/` |
| **Sheet SVG** | The finished page, built from the layout | `sheets/` next to the IFC file |

The layout holds *links* to the drawing SVGs, not copies. When you create the sheet, Bonsai combines the layout, the title block and the current drawings into one self-contained SVG. Update a drawing, create the sheet again, and the sheet is up to date.

### Numbering does itself

When a drawing is placed on a sheet, it gets a number on that sheet: `1`, `2`, …. Every section and elevation mark pointing to that drawing then shows both numbers. A mark reading `2 / A-201` means "drawing 2 on sheet A-201". Before the drawings were on sheets, those marks read `-`.

## Add the sheets

If you're starting here, open [`31-styles.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/31-styles.ifc), and create its drawings first: a sheet can only show drawings that exist as SVGs.

1. In the **Drawings and Documents** tab, under **Sheets**, click the **import** icon to load the sheet list.
2. Choose **A3** in the title block drop-down and click **+**. Bonsai adds sheet `A01 - UNTITLED`.
3. With the sheet highlighted, click the **pencil** (**Edit Sheet / Drawing**). Set **Identification** to `A-101` and **Name** to `GROUND FLOOR PLAN`.
4. Add a second A3 sheet, `A-102` `LEVEL 1 PLAN`, and an **A2** sheet, `A-201` `SOUTH ELEVATION AND SECTION`.

The reference project uses A3 for the plans: at 1:100 the plan is 280 × 220 mm, which fits above an A3 title panel. The elevation and section together are 540 mm wide, so they need A2.

## Place the drawings

1. Highlight sheet `A-101` in the Sheets list, and drawing `GROUND FLOOR PLAN` in the Drawings list.
2. Click **Add Selected Drawing To Sheet** (the picture icon in the Sheets toolbar).
3. Do the same for `LEVEL 1 PLAN` on `A-102`, and for `SOUTH ELEVATION` and then `EAST SECTION` on `A-201`.

![Screenshot 32-01 · Three sheets; A-201 expanded to show its title block and drawings](images/32-01-sheets-panel.png){ width="610" }

Expand a sheet with its triangle to see what's on it: the title block (`X`) and each drawing with its number.

### Arrange the drawings

Bonsai places each new drawing at the top left of the sheet, 30 mm from the edges, with its view title (number, name and scale) underneath. The second drawing goes below the first, which on A-201 runs off the page. Arrange them by editing the layout:

1. Highlight the sheet and click **Open Layout**. The layout SVG opens in your SVG editor.
2. Move the drawings and their view titles where you want them, and save.

A layout is a short, plain SVG. With a vector editor such as [Inkscape](https://inkscape.org), you drag the drawings around. Without one, open the file in a text editor: each drawing is an `<image>` element with `x` and `y` in millimetres, followed by its view title. The reference project uses:

| Sheet | Drawing | Drawing x, y (mm) | View title x, y (mm) |
| --- | --- | --- | --- |
| A-101 | Ground floor plan | 70, 8 | 70, 231 |
| A-102 | Level 1 plan | 70, 8 | 70, 231 |
| A-201 | South elevation | 15, 15 | 15, 220 |
| A-201 | East section | 315, 15 | 315, 220 |

The reference project's layouts are in the repository's [`project/layouts`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project/kmu/layouts) folder.

## Create the sheets

1. Create the drawings again first, because the section and elevation marks need to pick up their new sheet numbers. Tick all the drawings and ++shift++-click **Create Drawing**.
2. In the Sheets toolbar, click **Create Sheets** (the printer icon). It builds the highlighted sheet; tick several and ++shift++-click it to build them all.

![Screenshot 32-02 · Sheet A-101: the ground floor plan on A3, numbered 1, with the office title block](images/32-02-sheet-a101.png){ width="600" }

Look at the plan's section and elevation marks: they now read `2 / A-201` and `1 / A-201`. The view title under the plan reads *1 GROUND FLOOR PLAN 1:100*, from the drawing's number on the sheet, its name and its scale.

![Screenshot 32-03 · Sheet A-201: elevation and section side by side on A2](images/32-03-sheet-a201.png){ width="600" }

## Customise the title block

A title block is an SVG with placeholders in double braces. When a sheet is created, Bonsai fills them in from the sheet's `IfcDocumentInformation`. Bonsai's own title blocks use three:

| Placeholder | Filled with | Reference sheet |
| --- | --- | --- |
| `{{Identification}}` | The sheet number | `A-101` |
| `{{Name}}` | The sheet name | `GROUND FLOOR PLAN` |
| `{{Revision}}` | The sheet's revision | `P01` |

Any other attribute of `IfcDocumentInformation` works the same way, for example `{{Description}}`, `{{Purpose}}` or `{{Status}}`.

To make an office title block:

1. Copy `layouts/titleblocks/A3.svg` to `layouts/titleblocks/KMU-A3.svg`.
2. Edit it in Inkscape or a text editor. The reference office replaced the text `COMPANY` with `KMU ARCHITEKTEN`, and `DO NOT SCALE DRAWINGS` with `DO NOT SCALE · {{Status}}`.
3. Back in Bonsai, the title block drop-down now lists **KMU-A3**. Choose it, expand sheet `A-101`, highlight its title block row (`X`), click **Edit Sheet / Drawing**, and confirm **KMU-A3**.
4. Create the sheet again.

![Screenshot 32-04 · The KMU-A3 title panel: office name, status, sheet name, number and revision](images/32-04-titleblock.png){ width="700" }

!!! tip "Install the title block font"
    Bonsai's title blocks and default stylesheet use the *OpenGost Type B TT* font, falling back to DejaVu, Liberation or Arial if it's missing. The fallback fonts are wider, so labels such as *DRAWING TITLE* can run over the panel lines, as in the first half of Screenshot 32-05. The book's other drawings and sheets are rendered with OpenGost. Install OpenGost, a free font, for the intended look, or change the font in your title block and `kmu.css`. With OpenGost the standard labels fit; *KMU ARCHITEKTEN* still touches its line, because it's longer than the *COMPANY* it replaced, so shorten it or move it left in `KMU-A3.svg`.

    ![Screenshot 32-05 · The same title panel with the fallback font and with OpenGost](images/32-05-titleblock-opengost.png){ width="840" }

## Revisions and status

**Revision** and **Status** are attributes of the sheet's document information. Edit them in *Project Overview › Project Setup › Documents*: load the documents, click the sheet's **pencil**, change the values, and save. The reference project's sheets are at revision `P01`, and `A-101` has status `DRAFT`.

When you issue a new revision, change **Revision**, update the drawings and create the sheets again. Bonsai doesn't keep a revision history in the title block's revision table: fill that in by hand in your title block, or keep the record in a document register.

## Export PDF and DXF

### PDF

The sheet SVGs are the master copies. To get a PDF:

- **From a web browser.** Open the sheet SVG in Chrome, Edge or Firefox, print it, and choose *Save as PDF*. Set the paper size to the sheet's (A3 or A2, landscape) and margins to *None*. This was tested with Chrome: the PDF comes out at exactly 420 × 297 mm, one page.
- **From Bonsai, with Inkscape installed.** Bonsai's add-on preferences have an **SVG to PDF Command** setting, under *Command Paths*. With a command such as `[["C:/Program Files/Inkscape/bin/inkscape.exe", "svg", "-o", "pdf"]]`, **Create Sheets** also writes a PDF next to each sheet. This route wasn't tested for this edition, because the test machine has no Inkscape.

### DXF

For consultants who need CAD files, select a drawing in the Drawings list and click **Convert SVG to DXF**. Bonsai writes a `.dxf` next to the drawing's SVG; ++shift++-click converts all ticked drawings.

Know what you're sending: the DXF of the reference ground floor plan contains only the linework, as 212 lines and polylines on layer `0`. Grids, dimensions, text and hatches aren't included. That's enough for a consultant to trace over, but it isn't a CAD drawing set.

## The Sheets panel in full

*Drawings and Documents › Sheets* starts collapsed as *N Sheets Found* with an **import** icon (**Load Sheets**). Once loaded, the add row has the **title block** drop-down (every SVG in `layouts/titleblocks/`), **+** to add a sheet with it, and the cross to close the list.

**The tool row**, for the highlighted row of the list:

| Button | What it does |
| --- | --- |
| **X** | On a sheet, **Remove Sheet**. On a drawing or schedule row, **Remove Drawing From Sheet**: it takes it off this sheet only |
| **Duplicate Sheet** | Copies the sheet and what's on it |
| Globe (**Open Documentation Web UI**) | Starts Bonsai's local web server and opens its drawings page in your browser |
| Camera (**Activate Drawing**) | On a drawing row, activates that drawing. ++alt++-click keeps the Viewport position; ++shift++-click loads a quick preview |
| Pencil (**Edit Sheet / Drawing**) | On a sheet: its **Identification** and **Name**. On a title block row: which title block. On a drawing or schedule row: its **Identification**, the number shown in marks and view titles |
| Picture (**Add Selected Drawing To Sheet**) | Adds the drawing highlighted in *Drawings* |
| **Add Schedule To Sheet** | Adds the schedule highlighted in *Schedules* ([Chapter 33](33-schedules.md)) |
| **Add Reference To Sheet** | Adds the reference highlighted in the *References* panel. There, **Add Reference** imports an SVG made elsewhere, such as a site plan from another program; the globe opens it and **X** removes it |
| **Open Sheet Layout** | Opens the layout SVG for editing |
| Tick box (**Select All Sheets**) | Ticks every sheet. ++shift++-click unticks them |
| Printer (**Create Sheets**) | Builds the highlighted sheet and opens it. With **SVG to PDF Command** or **SVG to DXF Command** set in the preferences, also writes a PDF or DXF. ++shift++-click builds every ticked sheet without opening them |
| Eye (**Open Sheet**) | Opens the last built sheet: as a PDF when **SVG to PDF Command** is set, otherwise as SVG. ++shift++-click opens every ticked sheet |

**The list.** Each sheet has a triangle, a tick box and *number - name*. Expanded, it lists what's on it, with an icon for each kind: the title block, drawings, schedules, references and revisions. At the bottom of the list, a filter box finds sheets by name, and the arrows beside it invert the filter.

## Common problems

**"The drawing must be generated before adding to a sheet."**
: Create the drawing first, so its SVG exists.

**A drawing appears in the wrong place, or off the page.**
: Edit its `x` and `y` in the layout (*Open Layout*), then create the sheet again.

**Section marks still read `-`.**
: Create the drawings that *contain* the marks again, after their target drawings are on sheets.

**The sheet shows an old version of a drawing.**
: The sheet copies the drawing SVGs when it's created. Create the drawings, then the sheets.

## Checkpoint

[`32-sheets.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/32-sheets.ifc): everything from Chapter 31 plus sheets `A-101`, `A-102` (A3) and `A-201` (A2) at revision `P01`, with `A-101` on the KMU-A3 title block.

The repository has the *inputs* for the sheets, not the *outputs*: drawing SVGs and sheets are generated, so they aren't in it, and the IFC refers to files you'll create. To rebuild everything from a clean folder:

1. Put the IFC file in an empty folder.
2. Copy the repository's [`layouts`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project/kmu/layouts) folder next to it, and [`drawings/assets/kmu.css`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/drawings/assets/kmu.css) into `drawings/assets` ([Chapter 31](31-drawing-styles.md#use-the-stylesheet)).
3. Copy `A2.svg` and `A3.svg` from Bonsai's `bim/data/templates/titleblocks` folder into `layouts/titleblocks`, and `view-title.svg` from `bim/data/assets` into `layouts/assets`. Make `KMU-A3.svg` as described [above](#customise-the-title-block).
4. Open the IFC. In *Drawings*, tick all five drawings and ++shift++-click **Create Drawing**. This writes the drawing SVGs into `drawings/`.
5. In *Sheets*, create each sheet, then open it and check that every drawing and the title block appear, with no broken-image boxes.

The layouts use forward slashes in their links, so the same files work on Windows, macOS and Linux.

## Next

[Chapter 33](33-schedules.md) adds the last kind of document: schedules of doors, windows and rooms, generated from the model and placed on a sheet.

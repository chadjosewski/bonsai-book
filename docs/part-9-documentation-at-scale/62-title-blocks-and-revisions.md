---
shots:
- id: 62-01
  file: images/62-01-sheet-a-101.png
  checkpoint: ARC-22-titleblock
  svg: sheets/A-101 - GROUND FLOOR PLAN.svg
  px_per_mm: 2
  setup: |
    C.create_drawing("A GROUND FLOOR PLAN")
    C.create_sheet("A-101")
  kind: ui
  status: recipe
  project: harbour
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [76 · Title blocks and revision registers](../v1-5-part-09/076.md).

# 62. Building a title block; revision registers

--8<-- "tested-on.md"

[Chapter 32](../part-5-documentation/32-sheets-and-titleblocks.md#customise-the-title-block) changed two words in Bonsai's A3 title block. An office's own title block is a drawing in its own right: the office name, the project, the sheet's number and title, its revision, its status and date, a north point, the standard notes. In this chapter you'll build KMU's A1 title block from scratch, put the first sheets on it, and set up the drawing register that records every revision of every sheet. By the end you'll have the checkpoint `ARC-22-titleblock.ifc`.

## Concepts

### A title block is a template

A title block is an SVG file in `layouts/titleblocks/`. Bonsai fills it in each time it creates a sheet: every `{{Attribute}}` is replaced with that attribute of the sheet's `IfcDocumentInformation`. The template language is *mustache*, and the attributes a sheet has are:

| Attribute | KMU uses it for | Example |
| --- | --- | --- |
| **Identification** | Sheet number | `A-001` |
| **Name** | Sheet title | `SITE PLAN` |
| **Revision** | Current revision | `P02` |
| **LastRevisionTime** | Date of the current revision | `2026-12-22T00:00:00` |
| **Description** | What the current revision changed | `P02 Cycle parking increased…` |
| **Purpose** | ISO 19650 suitability | `S2 For information` |
| **IntendedUse** | Design stage | `Design stage` |
| **Status** | Not used: IFC allows only `DRAFT`, `FINALDRAFT`, `FINAL`, `REVISION` or `NOTDEFINED` | |

Two groups in a title block are special: an SVG group with `data-type="true-north"` is turned to the project's true north, and one with `data-type="grid-north"` to its grid north. A north point drawn in one is always right, on every sheet.

!!! warning "Empty attributes print None"
    An attribute that isn't set is printed as the word `None`. Fill in every attribute your title block uses, on every sheet, or leave it out of the title block.

### Optional fields and special characters

Mustache can do a little more than fill in values, and two things are worth knowing.

A **section** prints its contents only if the attribute is set, so an optional field doesn't print `None`:

```xml
<text class="value" x="64" y="69">{{#Purpose}}{{Purpose}}{{/Purpose}}{{^Purpose}}–{{/Purpose}}</text>
```

`{{#Purpose}}…{{/Purpose}}` prints what's between when **Purpose** is set; `{{^Purpose}}…{{/Purpose}}` prints what's between when it isn't, here a dash. Use sections for the fields that are genuinely optional, and leave the ones that must be filled in as plain placeholders, so a missing value shows.

Values are **escaped**: a sheet called `PLANT & PIPING` is written as `PLANT &amp; PIPING`, which is what an SVG needs. Never use mustache's triple braces, `{{{Name}}}`, which skip the escaping: an ampersand in a sheet name would then make the sheet's SVG invalid.

### Everything a title block can print

The template is filled with every attribute of the sheet's `IfcDocumentInformation`, so the table above isn't the limit:

| Attribute | Notes |
| --- | --- |
| **Identification**, **Name**, **Description**, **Revision**, **Purpose**, **IntendedUse**, **Scope** | Text: print them as they are. **Scope** is always `SHEET` |
| **LastRevisionTime**, **CreationTime**, **ValidFrom**, **ValidUntil** | Dates as IFC writes them, `2026-12-22T00:00:00`. Mustache can't reformat them |
| **Confidentiality** | `PUBLIC`, `RESTRICTED`, `CONFIDENTIAL`, `PERSONAL` or `NOTDEFINED`; useful for a client's restricted project |
| **ElectronicFormat**, **Location** | Rarely useful on paper |
| **DocumentOwner**, **Editors** | Links to a person or organisation, not text: they'd print as a line of IFC. Type the office's name into the title block instead |

The view title under each drawing on a sheet is a template too, `layouts/assets/view-title.svg`. It gets the drawing's number on the sheet as `{{Identification}}`, its `{{Name}}` and `{{Scale}}`, and every sheet attribute with `Sheet` in front: `{{SheetIdentification}}`, `{{SheetName}}`. A view title that prints `1 / A-101` under every view is one line: `{{Identification}} / {{SheetIdentification}}`.

### The current revision and the history

A sheet's document information holds one revision: the current one. That's what the title block prints. The history, every revision of every sheet with its date and reason, is a separate record: the **drawing register**. KMU keeps it as a spreadsheet, adds a row whenever a sheet is revised, and puts it on the set's first sheet, A-000, as a schedule. The note on every title block points there.

| Sheet | Title | Revision | Date | Description |
| --- | --- | --- | --- | --- |
| A-001 | SITE PLAN | P01 | 2026-12-18 | Design issue 1 |
| A-001 | SITE PLAN | P02 | 2026-12-22 | Cycle parking increased to 12 stands, client comment C-07 |
| A-101 | GROUND FLOOR PLAN | P01 | 2026-12-18 | Design issue 1 |

## Build the title block

The office's A1 title block is in the repository: [`project/harbour/layouts/titleblocks/KMU-A1.svg`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/layouts/titleblocks/KMU-A1.svg). Open it in a text editor next to this section. It's short, and every part does one job:

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="841mm" height="594mm" viewBox="0 0 841 594">
  <style> … </style>
  <rect class="frame" x="20" y="10" width="811" height="574"/>
  <g transform="translate(651,510)">
    <rect class="frame" x="0" y="0" width="180" height="74"/>
    …
    <text class="value" x="4" y="22.5">{{Name}}</text>
    <text class="value" x="4" y="36">{{Description}}</text>
    <text class="big" x="4" y="55.5">{{Identification}}</text>
    <text class="big" x="124" y="55.5">{{Revision}}</text>
    <text class="value" x="4" y="69">{{IntendedUse}}</text>
    <text class="value" x="64" y="69">{{Purpose}}</text>
    <text class="date" x="124" y="69">{{LastRevisionTime}}</text>
    <g transform="translate(172.5,68)">
      <g data-type="true-north"><path class="arrow" d="M 0,-5 L 2,3 L 0,1.5 L -2,3 Z"/></g>
    </g>
  </g>
</svg>
```

- **The size** is the paper's, in millimetres: `width="841mm" height="594mm"` with a matching `viewBox`, so one unit is one millimetre.
- **The frame** leaves a 20 mm binding margin on the left and 10 mm elsewhere.
- **The title panel** is a group moved to the bottom right, 180 × 74 mm, with its labels and placeholders inside. Text sizes are in millimetres too: 2.5 for labels, 4.2 for values, 9 for the sheet number and revision, and 3.4 for the date, whose cell is sized for the whole of `2027-01-15T00:00:00`.
- **The north point** is an arrow drawn pointing up, inside a `true-north` group. Bonsai turns it to true north when it creates the sheet.
- **The project name** is typed in. A title block is per project: copy the office's template into each project and type its name, rather than leaving a placeholder nobody fills in.
- **A logo** can be an `<image>` in the title block, with its file beside it: `<image href="kmu-logo.png" …/>`. Bonsai copies the file into the `sheets` folder with each sheet, so the issued sheets carry it. Use an SVG logo if you have one: it stays sharp at every print size.

Draw yours in Inkscape if you prefer, and check the result in a text editor: keep the placeholders as plain text in one `<text>` each, so Inkscape doesn't split them across several.

Save it as `layouts/titleblocks/KMU-A1.svg` beside the model. The title block drop-down in *Sheets* lists it.

## Put the first sheets on it

If you're starting here, open `ARC-21-styles.ifc`.

1. In *Drawings and Documents › Sheets*, choose **KMU-A1** in the title block drop-down and add a sheet. Set its number to `A-001` and its name to `SITE PLAN`.
2. Add the drawing `SITE PLAN` to it, as in [Chapter 32](../part-5-documentation/32-sheets-and-titleblocks.md#place-the-drawings).
3. Add a second sheet, `A-101 GROUND FLOOR PLAN`, with the drawing `A GROUND FLOOR PLAN`.

Now fill in the title block's fields. In *Project Overview › Project Setup › Documents*, load the documents and edit each sheet's attributes ([Chapter 32](../part-5-documentation/32-sheets-and-titleblocks.md#revisions-and-status)):

| Attribute | A-001 | A-101 |
| --- | --- | --- |
| **Revision** | `P02` | `P01` |
| **LastRevisionTime** | `2026-12-22T00:00:00` | `2026-12-18T00:00:00` |
| **Description** | `P02 Cycle parking increased to 12 stands, client comment C-07` | `P01 Design issue 1` |
| **Purpose** | `S2 For information` | `S2 For information` |
| **IntendedUse** | `Design stage` | `Design stage` |

Create the drawings, then the sheets. A-001's title panel reads P02 with the change and its date; the revision cloud from [Chapter 60](60-annotation-at-scale.md#mark-a-revision) marks where on the plan it is; and the north point is turned to the project's true north.

![Sheet A-101 on KMU's A1 title block](images/62-01-sheet-a-101.png)

## Start the drawing register

1. Make a spreadsheet `schedules/RHQ-drawing-register.ods` with the columns **Sheet**, **Title**, **Revision**, **Date** and **Description**, and one row per sheet and revision, as in the table above. Every time a sheet is revised, add a row; never change an old one.
2. In *Drawings and Documents › Schedules*, add it as a schedule, `RHQ DRAWING REGISTER`.
3. Add a sheet `A-000 DRAWING REGISTER` on **KMU-A1**, fill in its attributes as above (revision `P02`, *Register updated for A-001*), and add the schedule to it.
4. Build the schedule, then create the sheet.

The register sheet is revised every time any sheet is, so its revision runs ahead of the others. That's normal: it's the index of the set.

!!! tip "Let a script keep the register"
    A register typed by hand drifts from the sheets. [Chapter 63](63-sheet-sets-and-batch-issue.md) writes the new rows from the sheets' own attributes at each issue, so the title blocks and the register can't disagree.

## Revise a sheet

Every revision of a sheet touches the same five things, and a sheet revised without all five tells two stories. When a sheet changes after it's been issued:

1. **Mark the change on the drawing** with a revision cloud whose **Description** is the new code ([Chapter 60](60-annotation-at-scale.md#mark-a-revision)). Remove the previous revision's clouds, unless the office keeps them.
2. **Revision**: the next code.
3. **LastRevisionTime**: the date of the issue.
4. **Description**: the code and what changed, in a line. Say why if it was asked for: `P02 Cycle parking increased to 12 stands, client comment C-07`.
5. **The register**: a new row with the same code, date and description. Never edit an old row.

KMU's revision codes follow the UK's ISO 19650 practice, which German offices often use on international projects. The letter says what the sheet can be used for, the number counts:

| Code | Meaning | Purpose with it |
| --- | --- | --- |
| `P01`, `P02` … | Preliminary: work in progress, shared for coordination or comment | `S1` For coordination, `S2` For information, `S3` For review and comment, `S4` For stage approval |
| `C01`, `C02` … | Contractual: approved, the version the contract refers to | `A1` … Authorised and accepted, by stage |

A sheet's codes only go up, and the letter changes once, when the design is approved for construction: the first contractual revision of a sheet issued as `P04` is `C01`. If your client or country uses another scheme, such as the German index letters `a`, `b`, `c`, put it in the office standard and use it in the same five places.

## Check the title blocks before an issue

A `None` in a title block is easy to miss on screen and embarrassing on paper. The sheets and their title blocks are both in the project, so a script can find every empty field before any sheet is created. It reads each sheet's title block (its `TITLEBLOCK` reference), finds the placeholders it prints without a section round them, and checks the sheet has each one:

```python
import pathlib
import re
import ifcopenshell

def required_fields(template):
    """The placeholders a title block prints unconditionally."""
    template = re.sub(r"\{\{#(\w+)\}\}.*?\{\{/\1\}\}", "", template, flags=re.S)   # optional parts
    template = re.sub(r"\{\{\^(\w+)\}\}.*?\{\{/\1\}\}", "", template, flags=re.S)
    template = re.sub(r"<!--.*?-->", "", template, flags=re.S)                      # comments
    return set(re.findall(r"\{\{\s*(\w+)\s*\}\}", template))

def check_title_blocks(ifc_path):
    folder = pathlib.Path(ifc_path).parent
    model = ifcopenshell.open(ifc_path)
    problems = 0
    for sheet in sorted(model.by_type("IfcDocumentInformation"), key=lambda d: d.Identification or ""):
        if sheet.Scope != "SHEET":
            continue
        refs = [r for r in sheet.HasDocumentReferences if r.Description == "TITLEBLOCK"]
        template = (folder / refs[0].Location).read_text(encoding="utf-8")
        info = sheet.get_info()
        for field in sorted(required_fields(template)):
            value = info.get(field)
            if value is None or value == "":
                print(f"{sheet.Identification}: {field} is empty, and would print None")
                problems += 1
            elif isinstance(value, ifcopenshell.entity_instance):
                print(f"{sheet.Identification}: {field} is an entity, and would print {value}")
                problems += 1
    print(f"{problems} title block problems")

check_title_blocks("ARC-22-titleblock.ifc")
```

Run it next to the model. On `ARC-22-titleblock.ifc` it prints `0 title block problems`. Clear A-101's **Purpose**, and it prints:

```text
A-101: Purpose is empty, and would print None
1 title block problems
```

Placeholders inside a section are skipped, because the template already handles them being empty. Add it to the issue check with the others ([Chapter 57](../part-8-data-that-works/57-model-quality.md#add-a-check-of-your-own)).

## Change a sheet's title block

The design issue is on A1. If the client asks for A3 prints of a few sheets, don't make new sheets: expand the sheet in the *Sheets* list, select its title block line, and click the **pencil** (*Edit Sheet / Drawing*): it offers the title blocks to choose from. Bonsai points the sheet at the new one and rebuilds its layout. The drawings stay where they are on the sheet, so on a smaller paper size, move them to fit, or make an A3 version of the office's title block at the same layout.

## Check your model

| Check | Expected |
| --- | --- |
| Title block | `layouts/titleblocks/KMU-A1.svg`, A1 landscape, with the seven placeholders and a true-north group |
| Sheets | `A-000 DRAWING REGISTER`, `A-001 SITE PLAN` and `A-101 GROUND FLOOR PLAN`, on KMU-A1 |
| Attributes | Every sheet has **Revision**, **LastRevisionTime**, **Description**, **Purpose** and **IntendedUse** |
| Register | `schedules/RHQ-drawing-register.ods`, three rows, on A-000 |

## Common problems

**The title block prints `None`.**
: An attribute it uses is empty on that sheet. Fill it in, or remove it from the title block.

**A placeholder is printed as typed, `{{Revision}}`.**
: The text editor or Inkscape split it across two `<tspan>` elements, so Bonsai doesn't see it whole. Retype it as one, and check in a text editor.

**The title block isn't in the drop-down.**
: It isn't in `layouts/titleblocks/` beside the IFC, or it isn't an `.svg`. Bonsai lists the files in that folder.

**The north point points straight up.**
: It's not inside a `data-type="true-north"` group, or the project has no true north set ([Chapter 12](../part-2-project-setup/12-georeferencing.md)).

**A sheet's name with an ampersand makes the sheet fail to open.**
: The title block uses triple braces, `{{{Name}}}`, which don't escape it. Use two.

**The logo is missing from the issued sheets.**
: The image's path is wrong, so there was nothing to copy. Put the file beside the title block and refer to it by name alone.

**The date prints with `T00:00:00` after it, or runs into the next cell.**
: That's how IFC stores a date and time, and mustache can't reformat it. Size the cell for all 19 characters: KMU's first title block didn't, and its dates ran into the north point until the construction issue, when the date cell was widened to 44 mm and its text set at 3.4 mm. The [teaching copies](../part-11-building-disciplines/77-electrical/2-drawing-sets.md#print-and-bind-the-sets) show just the project date. Keep the full value in the IFC and its placeholder in the template.

## Checkpoint

`ARC-22-titleblock.ifc`: the first three sheets on KMU's A1 title block, with their revisions, and the drawing register.

## Next

[Chapter 63](63-sheet-sets-and-batch-issue.md) puts the rest of the set on sheets and issues it in one go.

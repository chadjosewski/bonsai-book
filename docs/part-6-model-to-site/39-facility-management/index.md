---
shots:
- id: 39-00
  file: ../images/39-00-cobie-references.svg
  kind: diagram
  status: manual
- id: 39-01
  file: ../images/39-01-cobie-type.png
  kind: ui
  size: [1497, 298]
  status: recipe
  checkpoint: 39-handover
  image: true
  wait: 120
  setup: |
    import os
    # The Type sheet of the COBie export, as LibreOffice Calc shows it: five of its columns, with
    # COBie's colour coding (yellow required, orange reference, purple external, grey header).
    sheet = C.sheet_values(os.path.join(C._project_dir(), "fm", "kmu-cobie.xlsx"), "Type")
    names = ["Name", "Category", "Manufacturer", "ModelNumber", "WarrantyDurationParts"]
    cols = [sheet[0][0].index(n) for n in names]
    body = [(v, f) for v, f in sheet[1:] if v[0]]
    C.table_png("shot-37-01", names, [[v[c] for c in cols] for v, _ in body], [154, 370, 339, 247, 340], (1497, 298),
                fills=[[f[c] for c in cols] for _, f in body], header_fill=sheet[0][1][0] or "#c0c0c0",
                font=31, header_font=32, row_h=41.5, margin=(24, 24))
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [47 · Facility management, assets and Brick](../../v1-5-part-06/047.md).

# 39. Facility management

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

A building is designed for a few years and operated for decades. At handover, the owner's facility managers want to know what they've got: which spaces, which maintainable assets, who made them, how long their warranties run. In this chapter you'll prepare the reference building's handover data and export it as **COBie**, the spreadsheet format many owners ask for.

## Concepts

### COBie

COBie (*Construction Operations Building information exchange*) is a fixed set of spreadsheet tabs, each a list of things with set columns:

| Sheet | One row per | From IFC |
| --- | --- | --- |
| Contact | Person or company | `IfcPersonAndOrganization` |
| Facility, Floor, Space, Zone | Building, storey, space, zone | The spatial structure and zones |
| Type | Kind of maintainable product | Element types of the classes COBie covers |
| Component | Individual maintainable product | Occurrences of those types |
| System | Group of components | `IfcSystem` and `IfcDistributionSystem` |
| Job, Document, Attribute | Task, document, extra property | Tasks, documents, property sets |

COBie is about **maintainable assets**: doors, windows, coverings, equipment. Walls, slabs, beams and columns aren't in it. Its rows are keyed by **name**, so two components called `W02` are one row.

### Colour code

COBie spreadsheets colour their columns: yellow for required, salmon for a reference to another sheet or a picklist, purple for external identifiers, green for optional. Bonsai's export follows that convention.

## Prepare the data

If you're starting here, open [`38-services.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/38-services.ifc).

### Give components unique names

The windows and floor finishes are named after their types: six windows are all `W02`. COBie would merge them into one row. Give each a number: `W02-01` to `W02-06`, ordered by storey, then from south to north and west to east.

For a handful of elements, type the names in *Object Information › Object › Attributes*. For more, run this in the Python Console:

```python
import bonsai.tool as tool
import ifcopenshell.util.element as E

model = tool.Ifc.get()

def position(element):
    location = tool.Ifc.get_object(element).matrix_world.translation
    return (E.get_container(element).Elevation, round(location.y, 2), round(location.x, 2))

for element_type in model.by_type("IfcWindowType") + model.by_type("IfcCoveringType"):
    occurrences = sorted(E.get_types(element_type), key=position)
    if len(occurrences) < 2:
        continue
    for i, element in enumerate(occurrences, 1):
        tool.Ifc.run("attribute.edit_attributes", product=element,
                     attributes={"Name": f"{element_type.Name}-{i:02d}"})
        tool.Ifc.get_object(element).name = f"{element.is_a()}/{element.Name}"
```

The window tags from [Chapter 30](../../part-5-documentation/30-annotation.md) show the *type* name, so the drawings don't change. The door and roof covering are single, and keep their names.

### Add manufacturer and warranty data

COBie's Type sheet has columns for the manufacturer, model number and warranty. Bonsai fills them from standard property sets on the types. With [Chapter 25](../../part-4-data/25-property-sets/index.md)'s property set tools, add to the door and window types:

| Type | `Pset_ManufacturerTypeInformation` | | `Pset_Warranty` |
| --- | --- | --- | --- |
| | **Manufacturer** | **ModelLabel** | **WarrantyPeriod** |
| D01 | Example Türen AG | ET-Double 1800 | P5Y |
| W01 | Example Fenster GmbH | EF-Shop 2400 | P5Y |
| W02 | Example Fenster GmbH | EF-Office 1500 | P5Y |

The manufacturers are placeholders. `P5Y` is an ISO 8601 duration: five years.

### Add a contact

COBie's Contact sheet lists the people and companies responsible for the data. In **Project Overview › Stakeholders**:

1. In **People**, click **Add Person**. With the pencil, set **Identification** `FM-01`, **GivenName** `Anna` and **FamilyName** `Becker`. Add an `IfcTelecomAddress` with the email `facilities@example.com` and a phone number.
2. In **Organisations**, add one with **Identification** `KMU-FM` and **Name** `KMU Facilities`.
3. In **Owner History**, choose that person and organisation and click **Add Person And Organisation**.

## Export COBie

1. Open the **Facility Management** tab and find **Handover › Facility Management**.
2. Tick **Load from Memory** to export the model that's open.
3. Choose **COBie 2.4 Legacy** as the engine, and **xlsx** as the format.
4. Click **Convert To Spreadsheet** and save as `fm/kmu-cobie.xlsx`.

!!! bug "Use the legacy COBie engine"
    The **COBie 2.4** engine (the newer one) fails on every model, with or without spaces: `TypeError: can only concatenate list (not "tuple") to list`. The legacy engine produces the same sheets. Listed as [E-14](../../appendices/upstream-errata.md).

![Screenshot 39-01 · The Type sheet, showing five of its columns](../images/39-01-cobie-type.png)

The export for the reference building:

| Sheet | Rows | Notes |
| --- | --- | --- |
| Contact | 1 | Anna Becker, KMU Facilities |
| Facility | 1 | Building A, in metres and EUR |
| Floor | 4 | Ground Floor to Roof |
| Space | 3 | With their classifications from Chapter 26 |
| Zone | 3 | The office tenancy is two rows: one per space |
| Type | 5 | FL-80, RF-260, D01, W01, W02 |
| Component | 13 | Three floor finishes, the roof, the door, eight windows |
| System | 0 | See below |
| Job | 11 | The construction programme from Chapter 36 |
| Document | 13 | Drawings, sheets and schedules from Part 5 |
| Connection | 2 | The duct segment to bend joints, from Chapter 38 (see below) |
| Attribute | 96 | Properties of all the above |

The file is in the repository as [`kmu-cobie.xlsx`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/fm/kmu-cobie.xlsx). It's a partial teaching export, showing what Bonsai produces from this model, not a handover-ready COBie file: read the next section before you treat any of it as complete.

### Read it critically

COBie sheets refer to each other by name: a Component row names its Type and its Space, a Connection row names two Components. A quick way to test a file is to follow those references. Take Component `W02-01`: its **TypeName**, `W02`, is a row in the Type sheet, so that link works. Its **Space** says `n/a`, so there's nothing to follow. And the two Connection rows name `DuctSegment` and `DuctFitting` in **RowName1** and **RowName2**, which aren't rows in the Component sheet at all. Every lookup should land on a row; here several don't.

![Following references in kmu-cobie.xlsx: a Connection row names DuctSegment, which isn't a Component; W02-01's type W02 is a Type row; its space is n/a; and the CreatedOn date is a placeholder](../images/39-00-cobie-references.svg){ width="800" }

- **Components have no space.** All 13 Component rows say `n/a` for **Space**, although there are three spaces. COBie takes a component's space from the space it's in, and the windows, door and finishes in this model are contained in storeys, not spaces. An owner who wants assets located by room will need them assigned to spaces.
- **The connections point at nothing.** COBie's Connection sheet joins components, but duct segments and fittings aren't COBie component classes, so their rows name element classes that the Component sheet doesn't have. Delete the rows, or include the services as maintainable assets if the owner asks for them.
- **CreatedOn dates are placeholders.** `1900-12-31T23:59:59` means the element has no creation date in its owner history; it isn't a real date.
- **System is empty.** COBie systems list *components*, and duct segments and fittings aren't COBie component classes. A system of air terminals, fans or valves would appear.
- **Job is the construction programme.** COBie's Job sheet is meant for *maintenance* jobs. Delete the construction rows before handover, or keep construction schedules in a separate file.
- **`n/a` everywhere else.** Serial numbers, installation dates and replacement costs are blank because the model doesn't have them yet. They're usually added by the contractor at the end of construction, in the same property sets.
- **CreatedBy is `n/a` for most rows.** Once a person and organisation exist, Bonsai records who created each new element, in its owner history. Everything modelled before that has none.

Owners usually specify which COBie fields they require. Write those as an IDS ([Chapter 28](../../part-4-data/28-ids-validation.md)) and check the model before exporting.

### Other engines

The **IFC Basic** engine writes a simpler spreadsheet: facilities, storeys, spaces, zones, element types, elements and systems, with classification codes in their own columns. It's a useful quick asset list. It too keys elements by name, and for the reference building it lists the zones and the structural analysis model as systems, and the length unit as millimetres although the model is in metres; check its output.

**Merge Spreadsheets** combines exports from several models, such as one per building or discipline, into one.

## The Facility Management panel in full

*Facility Management › Handover › Facility Management*:

| Control | What it does |
| --- | --- |
| **Load from Memory** | Exports the open model. Off by default; only shown while a model is open |
| **IFC File(s)** | With **Load from Memory** off, the files to export. The **folder** icon can pick several, for one spreadsheet per file |
| **Engine** | **IFC Basic** (buildingSMART's standard asset properties), **COBie 2.4** or **COBie 2.4 Legacy** (a port of the original COBie implementation) |
| **Format** | *csv*, *xlsx* or *ods* (the default) |
| **Convert To Spreadsheet** | Writes the spreadsheet |
| *N Spreadsheets Selected* | The **folder** icon chooses spreadsheets to merge |
| **Merge Spreadsheets** | Combines them into one, in the chosen format, using the chosen engine's sheets |

## Common problems

**Components are missing.**
: Two components have the same name. Give them unique names.

**Manufacturer is `n/a`.**
: The property must be on the *type*, in `Pset_ManufacturerTypeInformation`.

**Convert To Spreadsheet is greyed out.**
: Tick **Load from Memory**, or choose an IFC file.

## Checkpoint

[`39-handover.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/39-handover.ifc): everything from Chapter 38, with numbered windows and floor finishes, manufacturer and warranty data on the door and window types, and the facilities contact. The COBie export is in [`project/fm/`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project/kmu/fm).

## Next

[39.1 Brick](1-brick.md) describes the building's equipment, sensors and systems for building management software. Then [Chapter 40](../40-linking-and-coordinating/index.md) takes the model out into the project team: linking a consultant's model, clash detection and BCF.

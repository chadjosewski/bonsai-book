---
shots:
- id: 28-04
  file: images/28-04-applicability-counts.png
  kind: ui
  status: manual
- id: 28-01
  file: images/28-01-ifc-tester.png
  kind: ui
  size: [1224, 1250]
  status: recipe
  checkpoint: 27-bulk
  crop: [3228, 427, 3840, 1052]
  teardown: 'C.restore_panels()

    bpy.ops.bim.reset_object_colours()   # Flag Failed Entities colours the model'
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import os
    p = bpy.context.scene.IfcTesterProperties
    p.specs.single_file = os.path.join(C._project_dir(), "ids", "kmu-requirements.ids")
    p.should_load_from_memory = True
    p.flag = True
    bpy.ops.bim.execute_ifc_tester()
    spec = next(i for i, s in enumerate(p.specifications) if s.name.startswith("External walls"))
    p.active_specification_index = spec
    C.restore_panels()
    C.open_panels(["BIM_PT_tester"], {"BIM_PT_tester"})
    C.tab("QUALITY")
    C.properties_width(610)
    C.pscroll(-3000)
- id: 28-02
  file: images/28-02-failed-requirement.png
  kind: ui
  size: [1224, 826]
  status: recipe
  checkpoint: 27-bulk
  crop: [3228, 1062, 3840, 1475]
  teardown: 'C.restore_panels()

    bpy.ops.bim.reset_object_colours()   # Flag Failed Entities colours the model'
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import os
    p = bpy.context.scene.IfcTesterProperties
    p.specs.single_file = os.path.join(C._project_dir(), "ids", "kmu-requirements.ids")
    p.should_load_from_memory = True
    p.flag = True
    bpy.ops.bim.execute_ifc_tester()
    spec = next(i for i, s in enumerate(p.specifications) if s.name.startswith("External walls"))
    p.active_specification_index = spec
    bpy.ops.bim.select_requirement(spec_index=spec, req_index=2)
    C.restore_panels()
    C.open_panels(["BIM_PT_tester"], {"BIM_PT_tester"})
    C.tab("QUALITY")
    C.properties_width(610)
    C.pscroll_end()
- id: 28-03
  file: images/28-03-all-passed.png
  kind: ui
  size: [1224, 974]
  status: recipe
  checkpoint: 28-validated
  crop: [3228, 733, 3840, 1220]
  teardown: 'C.restore_panels()

    bpy.ops.bim.reset_object_colours()   # Flag Failed Entities colours the model'
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import os
    p = bpy.context.scene.IfcTesterProperties
    p.specs.single_file = os.path.join(C._project_dir(), "ids", "kmu-requirements.ids")
    p.should_load_from_memory = True
    p.flag = True
    bpy.ops.bim.execute_ifc_tester()
    spec = next(i for i, s in enumerate(p.specifications) if s.name.startswith("External walls"))
    p.active_specification_index = spec
    C.restore_panels()
    C.open_panels(["BIM_PT_tester"], {"BIM_PT_tester"})
    C.tab("QUALITY")
    C.properties_width(610)
    C.pscroll_end()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [33 · Validating an IFC with IDS](../v1-5-part-04/033.md).

# 28. Validating with IDS

--8<-- "tested-on.md"

Every chapter in this part has ended with you checking your own work by eye. That doesn't scale, and it doesn't travel: your client can't see what you looked at. An **Information Delivery Specification** (IDS) writes the checks down in a standard file that any IDS-capable program can run. In this chapter you'll run the reference project's IDS in Bonsai, read the report, fix what fails and run it again.

## Concepts

### What an IDS is

An IDS is an XML file, standardised by buildingSMART (IDS 1.0), that lists **specifications**. Each specification has two parts:

- **Applicability**: which elements the rule applies to. "Every wall", or "every wall whose `IsExternal` is true".
- **Requirements**: what those elements must have. "A `Pset_WallCommon.FireRating`", "a material", "a Uniclass reference".

Both are built from the same six **facets**:

| Facet | Tests | Example |
| --- | --- | --- |
| Entity | IFC class, and optionally predefined type | `IFCWALL` |
| Attribute | An attribute's value | `Name` matches `[0-9]\.[0-9]{2}` |
| Property | A property in a set, its data type and optionally its value | `Pset_WallCommon.FireRating`, `IFCLABEL` |
| Classification | A reference from a system, optionally a specific code | System `Uniclass` |
| Material | Any material, or a named one | Required |
| PartOf | Membership of an assembly, group or container | Contained in a storey |

An IDS states requirements; it doesn't fix anything. It's the written version of "here's what the model must contain", and it's increasingly what clients send with their information requirements.

### IfcTester

Bonsai runs IDS files with **IfcTester**, part of IfcOpenShell. It reads property sets, materials and classifications the same way Bonsai shows them, so values inherited from a type count. You met that in [Chapter 25](25-property-sets/index.md#check-an-occurrence).

## The reference project's IDS

The book's IDS is [`project/ids/kmu-requirements.ids`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/ids/kmu-requirements.ids). It has five specifications, one for each kind of data you added in this part:

| Specification | Applies to | Requires |
| --- | --- | --- |
| Wall fire and exposure data | Walls | `Pset_WallCommon.IsExternal` (boolean) and `FireRating` (label) |
| Structural elements have materials | Walls, slabs, columns, beams | A material |
| Elements are classified with Uniclass | Walls, slabs, columns, beams, doors, windows | A reference from the `Uniclass` system |
| Spaces are numbered and named | Spaces | `Name` like `1.01`; a `LongName` |
| External walls have handover data | Walls with `IsExternal` true | `KMU_Handover.CostGroup` and `Supplier` (labels), `Warranty` (count) |

Here's the core of the last one, trimmed. You don't need to write XML by hand, but it's worth seeing how plainly the rule reads:

```xml
<specification name="External walls have handover data" ifcVersion="IFC4">
  <applicability>
    <entity><name><simpleValue>IFCWALL</simpleValue></name></entity>
    <property dataType="IFCBOOLEAN">
      <propertySet><simpleValue>Pset_WallCommon</simpleValue></propertySet>
      <baseName><simpleValue>IsExternal</simpleValue></baseName>
      <value><simpleValue>TRUE</simpleValue></value>
    </property>
  </applicability>
  <requirements>
    <property dataType="IFCCOUNTMEASURE" cardinality="required">
      <propertySet><simpleValue>KMU_Handover</simpleValue></propertySet>
      <baseName><simpleValue>Warranty</simpleValue></baseName>
    </property>
  </requirements>
</specification>
```

The file was generated with a short IfcTester script, [`project/ids/make_ids.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/ids/make_ids.py), which is easier to keep correct than hand-written XML.

!!! note "The data type is part of the rule"
    The requirement says `IFCCOUNTMEASURE`, so a **Warranty** stored as an integer fails even though it reads 5. That's exactly the inconsistency the template in [Chapter 25](25-property-sets/index.md#turn-the-custom-set-into-a-template) prevents.

## Run the IDS

If you're starting here, open [`27-bulk.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/27-bulk.ifc), and download the IDS file.

1. Open the **Quality and Coordination** tab, then *Quality Control › IFC Tester*.
2. Tick **Load from Memory**, so IfcTester checks the model as it is in Bonsai, unsaved changes included. While it's unticked, an **IFC File(s)** row asks for a file on disk instead.
3. Tick **Flag Failed Entities**. Leave the report options unticked for now.
4. Next to **IDS File(s)**, click the **folder** icon and choose `kmu-requirements.ids`.
5. Click **Execute IfcTester**.

![Screenshot 28-01 · Four specifications pass; the handover one fails at 26 of 36 checks](images/28-01-ifc-tester.png){ width="610" }

The list shows each specification with a tick or a cross. Four pass. Click the failing one, **External walls have handover data**: it passed 26 of its 36 checks (12 walls × 3 requirements), and the box below shows the instructions written into the IDS for whoever has to fix it.

## Read the failures

Scroll down to **Requirements**. **CostGroup** and **Supplier** pass, because you bulk-edited them onto every external wall in [Chapter 27](27-bulk-editing.md). **Warranty** fails.

1. Click the **list** icon next to the failing requirement. **Failed entities [10]** appears, one row per wall, each with the reason: *The property set does not contain the required property*.
2. The **arrow** at the end of a row selects that wall. The **arrow** next to the requirement selects all ten.

![Screenshot 28-02 · The Warranty requirement fails on ten walls](images/28-02-failed-requirement.png){ width="610" }

The two walls that pass are the ones that got **Warranty** from the template in Chapter 25. The bulk edit in Chapter 27 set only the two properties you listed.

## Fix and run again

1. Click the **arrow** next to the **Warranty** requirement to select the ten failing walls.
2. In *Object Information › Misc › Bulk Property Editor › Bulk Add / Edit Custom Properties*, add one row: `KMU_Handover`, `Warranty`, value `5`, measure type **`IfcCountMeasure`**.
3. Click **Apply Changes**.
4. Back in **IFC Tester**, click **Execute IfcTester** again.

![Screenshot 28-03 · All five specifications pass](images/28-03-all-passed.png){ width="610" }

All five specifications pass. A pass only means something if the specification found what it was meant to check, though, so look at how many elements each one applied to. Expand a specification in the results, or open the HTML report ([below](#reports-and-bcf)), which lists the applicable elements of each:

| Specification | Elements it should apply to |
| --- | --- |
| Wall fire and exposure data | 12 |
| Structural elements have materials | 19 |
| Elements are classified with Uniclass | 28 |
| Spaces are numbered and named | 3 |
| External walls have handover data | 12 |

To see why this matters, run the same IDS against an empty project, such as the Chapter 9 file: all five specifications pass, each with nothing to check. In this IDS, every specification's applicability is optional, which means "if there are any of these, they must…". An IDS can instead make a specification *required*, so that finding nothing is itself a failure; ask for that when you write requirements for a delivery, so an empty or incomplete model can't pass.

![Screenshot 28-04 · The same IDS on an empty project and on the completed model: every specification passes on both, but only one has anything to check](images/28-04-applicability-counts.png){ width="900" }

If you'd left the measure type at its default, the walls would still fail, now with a data type error: the IDS has your back on the pitfall from Chapter 27.

!!! tip "One more than you selected"
    Bonsai may report *11 elements changed* after you selected ten. The bulk editor includes the active element even when it isn't selected. Here that's harmless, because it's another external wall; in general, check what's active before you apply.

## Reports and BCF

For anything you'll share, tick **Generate HTML report** before you run. IfcTester writes a self-contained web page listing every specification, requirement and failing element, and opens it in your browser. **Generate ODS report** writes the same as a spreadsheet.

**Export BCF**, below the results, saves the failures as BCF issues, the standard format for model coordination comments. A colleague can open them in their own software, each one linked to the failing element. [Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md) covers BCF in detail.

!!! note "Writing IDS files"
    **Start IfcTester Webapp** launches IfcTester's own editor in your browser, where you can write and edit IDS files with forms instead of XML. It's not covered in this edition. Free IDS editors from other vendors also exist, and the format is the same whichever you use.

## The IFC Tester panel in full

*Quality and Coordination › Quality Control › IFC Tester*:

| Control | What it does |
| --- | --- |
| **Load from Memory** | Tests the open model. Only shown while a model is open |
| **Generate HTML report** | Writes a web page report and opens it in your browser |
| **Generate ODS report** | Writes the report as an OpenDocument spreadsheet |
| **Flag Failed Entities** | Colours failing elements in the Viewport when you look at a requirement, and adds a colour button to the results |
| **Hide skipped Specifications** | Hides specifications that matched nothing from the results |
| **IFC File(s)** | The files to test, when **Load from Memory** is off. The **folder** icon can pick several at once |
| **IDS File(s)** | The IDS files to run. The **folder** icon can pick several from one folder; the row then reads *N Files Selected* |
| **Execute IfcTester** | Runs the tests |
| **Start IfcTester Webapp** | Starts IfcTester's IDS editor on this computer. While it runs, the panel shows its ports, a **Stop** button and a **globe** to open it in your browser |

After a run, the results appear below:

- **The specification list.** Each row has a tick or a cross, the specification's name and its description. Click one to show its details.
- **Passed: N/M (P%)**, the checks passed out of all the checks run.
- **Instructions**, if the IDS gives any for the specification.
- **Requirements (N)**, one row each with a tick or a cross. A failing requirement has two buttons: the **list** icon (**Select Specification**) shows its failed entities, and the **arrow** (**Select Failed Entities**) selects them. With **Flag Failed Entities** on, the list icon also colours the failures red and turns on X-ray. The **colour** icon beside the heading (**Color Failed Entities**) colours red the elements that fail every requirement, and yellow those that fail some.
- **Failed entities [N]**, with each element's class and name, the reason it failed and an **arrow** to select it. Instructions written for that requirement appear above it.
- **Export BCF**, which saves the failures as a BCF file.

Flagging changes the Viewport's colour mode to *Object*. Set **Color** back in the Viewport's shading pop-over when you're done.

## Common problems

**"Provided IDS file appears to be invalid."**
: The IDS doesn't conform to the IDS 1.0 schema. The details are in Blender's system console (*Window › Toggle System Console* on Windows). Common causes are IDS 0.9 files and hand-edited XML.

**A specification shows a tick but tests nothing.**
: If nothing in the model matches its applicability, a specification has no checks and passes by default, unless the IDS makes it required. Don't hide those with **Hide skipped Specifications** until you've checked that each specification applied to the number of elements you expected ([Run the IDS](#run-the-ids)).

**Values I can see in Bonsai fail the test.**
: Look at the reason in the failed entities list. It's usually the data type (a label where the IDS asks for a count, say) or a set or property name that differs by a letter or its case.

**Changes don't show in the results.**
: Make sure **Load from Memory** is ticked, or save the file first. Then run IfcTester again: results don't update by themselves.

## Checkpoint

[`28-validated.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/28-validated.ifc): everything from Chapter 27 plus **Warranty** on every external wall. It passes every specification in [`kmu-requirements.ids`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/ids/kmu-requirements.ids), with the applicable counts above.

Passing the IDS isn't the same as being a valid IFC file. An IDS checks that the information you asked for is present and has the right values; it doesn't check the file against IFC's own rules, and it says nothing about whether the geometry is coordinated. A common IFC rule failure at this stage is a railing type that's `USERDEFINED` without saying what it is (`IfcRailingType.CorrectPredefinedType`): if you left RL01's **ElementType** empty in Chapter 19, your model has it, though the supplied checkpoint doesn't. [Chapter 67.1](../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md#check-your-own-model-first) finds and fixes it with *Validate IFC File*, and clashes in the geometry are a job for coordination ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md)).

## Next

That's the end of Part 4. The reference building now has geometry *and* information: types, materials, properties, classification, all checked against a written specification. [Part 5](../part-5-documentation/index.md) turns it into drawings and schedules.

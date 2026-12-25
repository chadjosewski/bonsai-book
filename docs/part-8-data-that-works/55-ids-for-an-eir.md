---
shots:
- id: 55-01
  file: images/55-01-ids-results.png
  checkpoint: ARC-15-requirements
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
    C.tab("QUALITY")
    C.open_panels(['BIM_PT_tab_quality_control'], ['BIM_PT_tab_quality_control', 'BIM_PT_tester'], [])
    import os
    p = bpy.context.scene.IfcTesterProperties
    p.specs.single_file = os.path.join(C._project_dir(), "ids", "RHQ-EIR-design.ids")
    p.should_load_from_memory = True
    p.flag = True
    bpy.ops.bim.execute_ifc_tester()
    p.active_specification_index = 0
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_tester"])
    C.pscroll(-3000)
  teardown: |
    bpy.ops.bim.reset_object_colours()
    p = bpy.context.scene.IfcTesterProperties
    p.specifications.clear()
    p.flag = False
  project: harbour
  kind: ui
  status: recipe
- id: 55-03
  file: images/55-03-ids-history.svg
  kind: diagram
  status: manual
  note: project/harbour/checks/ids_history.py
- id: 55-04
  file: images/55-04-doors-failing.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-14-tenancies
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
    C.tab("QUALITY")
    C.open_panels(['BIM_PT_tab_quality_control'], ['BIM_PT_tab_quality_control', 'BIM_PT_tester'], [])
    import os
    p = bpy.context.scene.IfcTesterProperties
    p.specs.single_file = os.path.join(C._project_dir(), "ids", "RHQ-EIR-design.ids")
    p.should_load_from_memory = True
    p.flag = True
    bpy.ops.bim.execute_ifc_tester()
    i = [k for k, s in enumerate(p.specifications) if s.name == "Doors have a fire rating"][0]
    p.active_specification_index = i
    bpy.ops.bim.select_requirement(spec_index=i, req_index=0)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_tester"])
    C.pscroll(-3000)
  teardown: |
    bpy.ops.bim.reset_object_colours()
    p = bpy.context.scene.IfcTesterProperties
    p.specifications.clear()
    p.failed_entities.clear()
    p.flag = False
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [69 · Writing IDS from client requirements](../v1-5-part-08/069.md).

# 55. Information requirements: writing IDS for a client's EIR

--8<-- "tested-on.md"

In [Chapter 28](../part-4-data/28-ids-validation.md) you ran an IDS file someone else had written. On a real project the client's **Exchange Information Requirements** (EIR) arrive as a document, a few pages of "every door shall have…", and someone has to turn them into checks. In this chapter you'll write the Rheinhafen Quarter's design-stage IDS from the client's EIR, run it, find the problem it was written to find, and fix it where it belongs. By the end you'll have the IDS `RHQ-EIR-design.ids` and the checkpoint `ARC-15-requirements.ifc`.

## Concepts

### From a sentence to a specification

Each requirement in an EIR becomes one IDS **specification**: *what it applies to* (applicability) and *what those things must have* (requirements). The skill is reading the sentence precisely. Section 4 of the client's EIR, for the design issue, says:

| Clause | Requirement |
| --- | --- |
| 4.1 | Every building element is classified in Uniclass 2015, table EF, or Pr for products. |
| 4.2 | Every building element has a DIN 276 cost group. |
| 4.3 | Every door has a fire rating from the fire strategy: T30-RS, T30, T90, or NONE where there's no requirement. |
| 4.4 | Every space is numbered (storey and room, `01.03`), named with its use, classified in Uniclass table SL, and placed on a storey. |
| 4.5 | No element is modelled as a proxy. |

"Every building element" needs a decision: which classes? For this project, the client and KMU agreed the typed classes: walls, slabs, columns, beams, members, plates, curtain walls, doors, windows, ramp flights and coverings. Stairs, railings and the lift aren't in the design-stage scope. Write that down in the IDS, not in an email.

### The facets

An IDS describes things with six kinds of **facet**, each usable in applicability, requirements or both:

| Facet | Matches | In this IDS |
| --- | --- | --- |
| Entity | The class, and optionally its predefined type | `IFCDOOR`; or any of a list of classes |
| Attribute | An attribute and its value | `Name` matching `[0-9]{2}\.[0-9]{2}` |
| Property | A property, its set, its data type and value | `Pset_DoorCommon.FireRating`, an `IFCLABEL` from a list |
| Classification | A system and a code | `Uniclass`, matching `SL_.*` |
| Material | A material name or category | Not used here |
| PartOf | A relationship to a containing element | A space aggregated into an `IFCBUILDINGSTOREY` |

A value can be exact (`NONE`), an **enumeration** (one of several), a **pattern** (a regular expression, matched against the whole value), or a **bound** (a number between two limits).

### Cardinality

Each specification says how many things it must find. **Required** (minimum 1) means finding none is a failure, which stops an empty or half-delivered model passing. **Optional** (minimum 0) means "if there are any, they must…". **Prohibited** (maximum 0) means there must be none: that's clause 4.5, with no requirements at all. Requirements have cardinality too: a property can be required, optional (checked only if present) or prohibited.

## Write the IDS

IDS files are XML. You can write them in IfcTester's webapp (**Start IfcTester Webapp** in the *IFC Tester* panel), in another vendor's editor, or with a short script, which is how the book writes them: a script is easy to review, to rerun when a clause changes, and to keep in Git with the model. Save this as `ids/make_eir_design.py` in the project and run it in Blender's *Text Editor*, or with any Python that has IfcTester:

```python
from ifctester import ids

ELEMENTS = ["IFCWALL", "IFCSLAB", "IFCCOLUMN", "IFCBEAM", "IFCMEMBER", "IFCPLATE", "IFCCURTAINWALL",
            "IFCDOOR", "IFCWINDOW", "IFCRAMPFLIGHT", "IFCCOVERING"]
one_of = lambda values: ids.Restriction(options={"enumeration": values})
like = lambda pattern: ids.Restriction(options={"pattern": pattern})

doc = ids.Ids(title="Rheinhafen Quarter: information requirements, design stage",
              author="bim@hafen-projekt.example", version="1.0", date="2026-12-04",
              purpose="Design-stage deliveries from every discipline (EIR § 4)", milestone="Design issue")

def spec(identifier, name, instructions, minimum=1, maximum="unbounded"):
    s = ids.Specification(name=name, identifier=identifier, instructions=instructions,
                          minOccurs=minimum, maxOccurs=maximum, ifcVersion=["IFC4"])
    doc.specifications.append(s)
    return s

s = spec("EIR-4.1", "Building elements are classified in Uniclass",
         "Classify the element's type from Uniclass 2015, table EF (or Pr for products).")
s.applicability.append(ids.Entity(name=one_of(ELEMENTS)))
s.requirements.append(ids.Classification(system="Uniclass", value=like("(EF|Pr)_.*")))

s = spec("EIR-4.2", "Building elements have a DIN 276 cost group", "Three-digit cost group, DIN 276:2018-12.")
s.applicability.append(ids.Entity(name=one_of(ELEMENTS)))
s.requirements.append(ids.Classification(system="DIN 276", value=like("[1-8][0-9]{2}")))

s = spec("EIR-4.3", "Doors have a fire rating", "From the fire strategy. NONE for a door with no fire requirement.")
s.applicability.append(ids.Entity(name="IFCDOOR"))
s.requirements.append(ids.Property(propertySet="Pset_DoorCommon", baseName="FireRating", dataType="IFCLABEL",
                                   value=one_of(["T30-RS", "T30", "T90", "NONE"])))

s = spec("EIR-4.4", "Spaces are numbered, named, classified and on a storey",
         "Name is the room number, storey and room: 01.03. LongName is its use.")
s.applicability.append(ids.Entity(name="IFCSPACE"))
s.requirements.append(ids.Attribute(name="Name", value=like("[0-9]{2}\\.[0-9]{2}")))
s.requirements.append(ids.Attribute(name="LongName"))
s.requirements.append(ids.Classification(system="Uniclass", value=like("SL_.*")))
s.requirements.append(ids.PartOf(name="IFCBUILDINGSTOREY", relation="IFCRELAGGREGATES"))

s = spec("EIR-4.5", "No proxy elements", "Model every element with its proper class.", minimum=0, maximum=0)
s.applicability.append(ids.Entity(name="IFCBUILDINGELEMENTPROXY"))

doc.to_xml("C:/projects/rheinhafen/ids/RHQ-EIR-design.ids")       # your project's ids folder
```

Each `spec` carries the clause number as its **identifier**, so a failure in the report leads straight back to the sentence in the EIR. The **instructions** say how to fix a failure, for whoever has to. Class names in an IDS are in capitals, and patterns are matched against the whole value: `SL_.*` means "starts with `SL_`".

The finished file is in the repository as [`project/harbour/ids/RHQ-EIR-design.ids`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/harbour/ids/RHQ-EIR-design.ids).

!!! tip "Test the IDS before you trust it"
    A specification that applies to nothing passes. Before relying on a new IDS, check each specification's count of applicable elements in the results against what you expect: here, 1,096 building elements, 65 doors, 46 spaces and no proxies.

## Test the IDS before the model

The tip above checks that each specification finds things. It doesn't check that each one *fails* when it should: a pattern written too loosely, or a requirement on the wrong property set, passes good and bad models alike. Test the IDS the way you'd test any other code: on a small model built to break every rule once.

```python
import ifcopenshell.api.root as R, ifcopenshell.api.aggregate as A, ifcopenshell.api.spatial as S
import ifcopenshell.api.unit as U, ifcopenshell.api.project as P
from ifctester import ids

f = P.create_file(version="IFC4")
project = R.create_entity(f, ifc_class="IfcProject", name="IDS test")
U.assign_unit(f)
site = R.create_entity(f, ifc_class="IfcSite", name="Site")
building = R.create_entity(f, ifc_class="IfcBuilding", name="Building")
storey = R.create_entity(f, ifc_class="IfcBuildingStorey", name="Level 1")
A.assign_object(f, products=[site], relating_object=project)
A.assign_object(f, products=[building], relating_object=site)
A.assign_object(f, products=[storey], relating_object=building)
wall = R.create_entity(f, ifc_class="IfcWall", name="Unclassified wall")      # breaks 4.1 and 4.2
door = R.create_entity(f, ifc_class="IfcDoor", name="Door without rating")     # breaks 4.1, 4.2 and 4.3
S.assign_container(f, products=[wall, door], relating_structure=storey)
space = R.create_entity(f, ifc_class="IfcSpace", name="1.3")                    # breaks 4.4 four ways
proxy = R.create_entity(f, ifc_class="IfcBuildingElementProxy", name="Box")   # breaks 4.5
S.assign_container(f, products=[proxy], relating_structure=storey)

spec = ids.open("ids/RHQ-EIR-design.ids")
spec.validate(f)
for s in spec.specifications:
    print(s.name, "PASS" if s.status else "FAIL", f"{len(s.failed_entities)} failed of {len(s.applicable_entities)}")
```

Every specification should fail, and they do:

```text
Building elements are classified in Uniclass FAIL 2 failed of 2
Building elements have a DIN 276 cost group FAIL 2 failed of 2
Doors have a fire rating FAIL 1 failed of 1
Spaces are numbered, named, classified and on a storey FAIL 1 failed of 1
No proxy elements FAIL 0 failed of 1
```

The last line is right too: a prohibited specification fails when it finds anything at all, and nothing in it is "failed" because it has no requirements to fail. Keep the script beside the IDS, as `ids/test_eir_design.py`, and run it whenever the IDS changes. A specification that suddenly passes on this model has stopped checking anything.

## Run it

If you're starting here, open `ARC-14-tenancies.ifc`.

1. Open *Quality and Coordination › Quality Control › IFC Tester*. Tick **Load from Memory** and **Flag Failed Entities**.
2. Choose `RHQ-EIR-design.ids` next to **IDS File(s)**, and click **Execute IfcTester**.

Four specifications pass, including the classification you did in [Chapter 53](53-classification-systems.md). One fails: **Doors have a fire rating**, 5 of 65.

Open it and click the **list** icon beside its requirement. 60 doors fail, each with *The property set does not contain the required property*, or *The required property set does not exist*. The five that pass are the west core's doors, whose ratings someone typed in [Chapter 52](52-advanced-property-sets.md#a-shortcut-someone-took). Their eight twins in the east core have none, and nor does any other door.

![Screenshot 55-04 · The failure list in an earlier issue, before the bridge doors were added. The current ARC-14 also checks the bridge pairs, loading pairs and market entrances.](images/55-04-doors-failing.png){ width="800" }

![The client's IDS run on ARC-15 in the IFC Tester panel: every specification passes](images/55-01-ids-results.png)

## The IFC Tester panel in full

*Quality and Coordination › Quality Control › IFC Tester* runs IfcTester inside Bonsai.

| Setting or button | What it does |
| --- | --- |
| **Load from Memory** | Checks the open model, unsaved changes included. Untick to choose an IFC file on disk instead |
| **Generate HTML report**, **Generate ODS report** | Also write the report as a web page or a spreadsheet, beside the model |
| **Flag Failed Entities** | Colours the model after the run: red for elements that failed a specification. It switches the viewport's colour to *Object*; **Reset Colours**, in *Project Overview › Grouping and Filtering › Colour By Property*, switches it back |
| **Hide skipped Specifications** | Leaves out of the list, and the HTML report, the optional specifications that found nothing to check, such as the manufacturer rule below before any door has the set |
| **IDS File(s)** | One IDS file, or several, checked together |
| **Execute IfcTester** | Runs the check |
| **Start IfcTester Webapp** | Opens IfcTester's web app in your browser, served from your machine, for editing IDS files and checking models; the panel shows its ports and a button to stop it |

After a run, the list shows every specification with a tick or a cross. Select one, and below it come its **Instructions**, its **Requirements**, each with a tick or a cross, and three icons:

- **Colour** (the paint icon): red for elements that failed every requirement of the specification, yellow for some, white for none.
- **List**: shows the failed elements, each with the reason, such as *The required property set does not exist*. Each has an arrow that selects it in the viewport.
- **Select**: selects all the failed elements at once, to fix them together or to put them in a group.

**Export BCF** writes the failures as BCF topics, one for each element that failed each requirement, with a viewpoint at the element, for the coordination tools in [Chapter 69](../part-10-coordination-in-practice/69-bcf-and-bcf-servers.md). That's how a client's checker usually sends its findings back.

## Fix it where it belongs

The quick fix is to select the 60 doors and give each a rating. It would pass, and it would be wrong: a fire rating is a property of the door *type*, a door set that's been tested and certified. Typed on occurrences, it has to be kept right 65 times, and the next door placed from the type starts without one. So:

1. Select an east core door and click **Select Type**: `D-100-210`. In *Property Sets*, add `Pset_DoorCommon` and set **FireRating** to `T30-RS`. Save.
2. Set `D-220-260` to `T30-RS` too. That is the exercise requirement for the two glazed bridge pairs. A supplier would have to substantiate it for the complete assembly. Use `NONE` for `D-129-230`, `D-135-230`, `D-135-250`, whose type already has the set, `DP-100-210`, `D-EX-360-315` and `D-360-315`. The design check includes the two timber pairs in the demolition record. `NONE` is an exercise value. Confirm requirements for the entrances with the fire engineer.
3. Now remove the duplicates. Select each of the five west core doors in turn. Its *Property Sets* shows `Pset_DoorCommon` twice: its own under **Occurrence Properties**, and the type's under **Inherited Type Properties**. Remove its own with the **X** in that set's header.
4. Run IfcTester again.

All five specifications pass. The occurrences inherit the rating from their type, and IfcTester counts inherited values, as Bonsai shows them.

!!! note "Occurrence and inherited properties"
    *Property Sets* lists a door's own sets under **Occurrence Properties** and its type's under **Inherited Type Properties**. Only the door's own sets have an **X**; the inherited ones can't be removed from here. When both have a set of the same name, the values are merged, and the occurrence's value wins for any property both have.

## Optional requirements and limits

The client's IDS only says what must be there. Two more kinds of rule are worth knowing for the next stage's IDS.

**"If it's there, it must be right."** A requirement can be *optional*: it isn't required, but when the property exists it must meet the rule. KMU's acoustic engineer wants any window that states a sound reduction index to state at least 32 dB:

```python
s = spec("KMU-AC1", "Stated sound reduction is at least 32 dB", "Rw from the acoustic report.", minimum=0)
s.applicability.append(ids.Entity(name="IFCWINDOW"))
s.requirements.append(ids.Property(propertySet="KMU_Window", baseName="SoundReductionIndex", dataType="IFCREAL",
                                   cardinality="optional",
                                   value=ids.Restriction(base="double", options={"minInclusive": 32})))
```

On `ARC-15-requirements.ifc` it applies to 158 windows and passes: the windows whose type has the index have 40, and the others don't state one. A window typed `W-135-120` with 30 would fail; the same window with no index wouldn't.

**"Only these."** Applicability can use a property too, which narrows a specification to the elements that have it: doors with `Pset_ManufacturerTypeInformation.ModelReference` must also name their **Manufacturer**. On this checkpoint that specification applies to nothing yet (no door type has the set), so it passes; once the specified doors arrive in the construction stage, it checks them.

Keep each stage's IDS as its own file, `RHQ-EIR-design.ids`, `RHQ-EIR-construction.ids`, with its **version** and **milestone** filled in, and run the one for the issue you're preparing.

## Run it outside Bonsai

The same check runs from a command line, which is how it runs on every commit in [Chapter 57](57-model-quality.md) and on the client's side when the model arrives:

```bash
python -m ifctester ids/RHQ-EIR-design.ids ARC-15-requirements.ifc
python -m ifctester ids/RHQ-EIR-design.ids ARC-15-requirements.ifc -r Html -o ids/report.html
```

The first prints the result in the terminal; the second writes the HTML report to send with an issue. Other reporters are `Json`, `Ods` and `Bcf`, which writes each failure as a BCF topic for the coordination tools of [Chapter 69](../part-10-coordination-in-practice/69-bcf-and-bcf-servers.md).

## The requirements over the project's life

The IDS can be run on any version of the model, not only the current one. [`checks/ids_history.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/checks/ids_history.py) runs the design-stage IDS on all 28 architecture checkpoints, in seven seconds, and charts the share of entities that meet each requirement at each step:

![Diagram 55-03 · The design IDS on every checkpoint: classification met from ARC-13, door fire ratings from ARC-15, the spaces half-complete from ARC-07 to ARC-12; every requirement met from ARC-15 on](images/55-03-ids-history.svg)

Read it from the left. At ARC-01 there are no building elements, doors or spaces to check, and four of the five specifications still fail. That's the cardinality of [the IDS above](#cardinality): each is *required*, `minOccurs` 1, so a model with nothing it applies to fails it. Only *No proxy elements*, which is *prohibited*, passes on an empty model. A requirement written as optional would pass on nothing, and an IDS of optional requirements says "all clear" to an empty or half-exported file. Write the requirements the client means to see met as required. The chart counts a required specification with nothing to check as 0 %.

Then each requirement rises as the data arrives. Classification stays at 0 % while the walls, slabs and windows arrive untagged, until step 13 classifies all of them ([Chapter 53](53-classification-systems.md)). The doors arrive at ARC-06 with no fire ratings, reach 7.7 % at ARC-12 (the five the shortcut typed in) and all 65 at ARC-15, this chapter's step. The spaces arrive at ARC-07 half-complete and are fixed with the classification at ARC-13. From ARC-15 on, every requirement stays met: the later steps added data without breaking any.

A chart like this, kept for a real project, shows the information delivery the BEP asks for ([Chapter 98](../part-15-running-bim-in-a-practice/98-bim-execution-plan.md)): when each requirement started to be met, and whether anything slipped back. A line that drops after it reached 100 % is a regression, and the version where it dropped is the one to look at.

## Check your model

| Check | Expected |
| --- | --- |
| IDS | `ids/RHQ-EIR-design.ids`: 5 specifications, EIR-4.1 to 4.5 |
| Result | All five requirements pass. The applicable counts are 1,096, 1,096, 65, 46 and zero proxies. |
| Door types | `D-100-210` and `D-220-260` carry `T30-RS`. The others carry `NONE`. |
| Door occurrences | No `Pset_DoorCommon` of their own |

## Common problems

**Every specification passes on the test model too.**
: The specifications don't check what you think. Run the test script and look at which one passes: its pattern is too loose, or its requirement names a set or property the test model happens to have.

**The model stays red after the check.**
: **Flag Failed Entities** set the viewport to colour by object. Click **Reset Colours** in *Colour By Property*, or switch the viewport's *Solid* shading colour back to *Material*.

**"Provided IDS file appears to be invalid."**
: The XML doesn't conform to IDS 1.0. If you edited the file by hand, regenerate it from the script. Class names must be in capitals.

**A specification passes with 0 applicable.**
: Its applicability found nothing: a class name misspelled, or a value it filters on that's spelled differently in the model. An empty model passes too, unless the specification is required.

**The pattern doesn't match a value that looks right.**
: A pattern must match the whole value, and `.` means any character. To match a full stop, write `\.`.

**A door still fails after its type was given a rating.**
: The door has its own `Pset_DoorCommon` with a different **FireRating**, which overrides the type's. Remove the door's set, or correct its value.

## Checkpoint

`ARC-15-requirements.ifc`: fire ratings on every door type, none on the occurrences, and every specification of the client's design-stage IDS passing. The IDS is `ids/RHQ-EIR-design.ids`.

## Next

[Chapter 56](56-area-measurement.md) measures the spaces against the brief.

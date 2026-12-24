---
shots:
- id: 80-01
  file: images/80-01-trend-week.svg
  kind: diagram
  status: manual
  note: project/harbour-mec/brick/trend_chart.py, on RHQ-trend-2028-01-10.csv
- id: 80-02
  file: images/80-02-brick-in-bonsai.png
  kind: ui
  status: recipe
  project: harbour-mec
  checkpoint: MEC-03-handover
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    import os
    C.restore_panels()
    bpy.ops.bim.load_brick_project(filepath=os.path.join(C._project_dir(), "brick", "RHQ-mechanical.ttl"))
    C.tab("FM")
    C.properties_width(800)
    C.open_panels(["BIM_PT_brickschema"], {"BIM_PT_brickschema"})
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_brickschema"])
  teardown: |
    C.restore_panels(["BIM_PT_brickschema"])
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [100 · Equipment records and control points before construction](../v1-5-part-12/100.md) · [152 · Handover requirements, COBie and the asset register](../v1-5-part-19/152.md) · [153 · Brick, asset identity and replacement history](../v1-5-part-19/153.md).

# 80. Handover data, Brick and digital twins

--8<-- "tested-on.md"

When the Rheinhafen Quarter is finished, the model changes hands: from the people who designed and built it to the people who'll run it for fifty years. They don't need the model's walls so much as its **assets**: what each piece of equipment is, who made it, its serial number, when its warranty ends and who to call. And once it's running, the building management system produces a stream of readings, temperatures, flows and states, which mean little until they're tied to the equipment and the rooms they're about. In this chapter you'll check the mechanical model against the client's handover requirements, add the data the contractor collects, export it as COBie, describe the ventilation in **Brick** so the building management system's points can be tied to the model, and use that to ask a question a digital twin should answer: is any office floor overheating, and which air handling unit serves it? By the end you'll have `MEC-03-handover.ifc` and its Brick model.

## Concepts

### What the facilities team needs

| Data | Where in IFC | Who adds it, when |
| --- | --- | --- |
| Manufacturer, model, article number | `Pset_ManufacturerTypeInformation`, on the type | The contractor, when the product is chosen |
| Serial number, bar code or asset tag | `Pset_ManufacturerOccurrence`, on each item | The contractor, at installation |
| Installation date | `Pset_ConstructionOccurrence` | At installation |
| Warranty | `Pset_Warranty`, on the type: start, end, what it covers | At handover |
| Who to call | A person and organisation in the model | At handover |
| Where it is | Its storey and space | From the design model |

The design model has none of the top five, and shouldn't: they're not known until the products are bought and fitted. What the design team can do is say, early, what will be required, as an IDS, so the contractor knows what to collect and the model can be checked against it before handover ([Chapter 55](../part-8-data-that-works/55-ids-for-an-eir.md)).

### COBie, and what it's for

**COBie** is a spreadsheet layout for handover data: a Contact sheet, Facility, Floor, Space, Type, Component, System and so on, each referring to the others by name ([Chapter 39](../part-6-model-to-site/39-facility-management/index.md)). It's what many clients' facilities software imports. It's produced *from* the model, as a view of it, and checked like any other export: every Component should name a Type that's in the Type sheet, and a Space that's in the Space sheet.

### Brick, and why a twin needs it

A building management system knows its **points**: *AHU01_SAT*, the supply air temperature of air handling unit 1, as a stream of values. It doesn't know that AHU-01 feeds the diffusers on levels 1 to 3, which serve the offices there. **Brick** is a vocabulary for saying exactly that, as a graph: `AHU-01 feeds Level_1_diffuser_south_4`, `Level_1_diffuser_south_4 feeds Level_1_offices`, `Level_1_offices hasPoint Level1_ZAT`. Each entity can carry a reference back to the IFC element it describes, by GlobalId, and each point a reference to its stream of values, by the building management system's ID.

That's the core of a **digital twin**: the model says what's there and where, the building management system says what it's doing, and the Brick graph joins them. With it, a question like *is the room this diffuser serves too warm?* is a query, not a phone call. [Chapter 39.1](../part-6-model-to-site/39-facility-management/1-brick.md) made a Brick model in Bonsai's own panel for the KMU building; here it's generated from the mechanical model's systems, because a building has hundreds of points.

## Say what's required: the handover IDS

The client's requirements for maintainable equipment, written as an IDS with IfcTester, in the repository as [`project/harbour/ids/RHQ-handover.ids`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/ids/RHQ-handover.ids):

```python
from ifctester import ids

spec_ids = ids.Ids(title="Rheinhafen Quarter: handover data for maintainable equipment",
                   author="coordination@kmu-architekten.example", version="1.0", date="2027-11-01")
for ifc_class, label in (("IFCUNITARYEQUIPMENT", "Unitary equipment"), ("IFCFAN", "Fans")):
    spec = ids.Specification(name=f"{label}: handover data", ifcVersion=["IFC4"],
                             identifier=f"HO-{ifc_class[3:6]}")
    spec.applicability.append(ids.Entity(name=ifc_class))
    for pset, prop in (("Pset_ManufacturerTypeInformation", "Manufacturer"),
                       ("Pset_ManufacturerTypeInformation", "ModelLabel"),
                       ("Pset_ManufacturerOccurrence", "SerialNumber"),
                       ("Pset_ManufacturerOccurrence", "BarCode"),
                       ("Pset_Warranty", "WarrantyEndDate")):
        spec.requirements.append(ids.Property(propertySet=pset, baseName=prop, cardinality="required"))
    spec_ids.specifications.append(spec)
spec_ids.to_xml("RHQ-handover.ids")
print("written RHQ-handover.ids")
```

One specification per class of equipment, each requiring five properties. A property required on an occurrence passes if the occurrence or its type has it, so the manufacturer's data can sit on the type and the serial number on each item.

Check the mechanical model as the design team left it, and as handed over:

```python
import sys
import ifcopenshell
from ifctester import ids, reporter

specs = ids.open("RHQ-handover.ids")
for path in sys.argv[1:]:
    specs.validate(ifcopenshell.open(path))
    for spec in specs.specifications:
        failed = len(spec.failed_entities)
        print(f"{path.split('/')[-1]:<22}{spec.name:<36}{'passes' if spec.status else f'fails: {failed} of {len(spec.applicable_entities)}'}")
```

```text
MEC-02-systems.ifc    Unitary equipment: handover data    fails: 13 of 13
MEC-02-systems.ifc    Fans: handover data                 fails: 2 of 2
MEC-03-handover.ifc   Unitary equipment: handover data    passes
MEC-03-handover.ifc   Fans: handover data                 passes
```

The design model fails every item, as expected. Send the IDS to the contractor at the start of construction, not at handover: the failures are their to-do list.

## Add the handover data

The contractor collects the data on site and adds it to the model, in Bonsai's property set panels or, for a building's worth of equipment, from their records by script. The build step [`project/harbour-mec/build/s03_handover.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-mec/build/s03_handover.py) adds it from a table, as the contractor's handover records would arrive:

```python
def build(model):
    for t in model.by_type("IfcTypeProduct"):
        if t.Name in MAKERS:
            maker, label, article = MAKERS[t.Name]
            pset = ifcopenshell.api.pset.add_pset(model, product=t, name="Pset_ManufacturerTypeInformation")
            ifcopenshell.api.pset.edit_pset(model, pset=pset, properties={
                "Manufacturer": maker, "ModelLabel": label, "ArticleNumber": article})
            warranty = ifcopenshell.api.pset.add_pset(model, product=t, name="Pset_Warranty")
            ifcopenshell.api.pset.edit_pset(model, pset=warranty, properties={
                "WarrantyIdentifier": f"W-{article}", "WarrantyStartDate": "2028-03-31",
                "WarrantyEndDate": "2033-03-31" if t.Name.startswith("AHU") else "2030-03-31",
                "WarrantyContent": "Parts and labour"})
    equipment = sorted((e for cls in EQUIPMENT for e in model.by_type(cls)), key=lambda e: e.Name)
    for n, element in enumerate(equipment, start=1):
        pset = ifcopenshell.api.pset.add_pset(model, product=element, name="Pset_ManufacturerOccurrence")
        ifcopenshell.api.pset.edit_pset(model, pset=pset, properties={
            "SerialNumber": f"SN-2027-{n:04d}", "BarCode": f"RHQ-M-{n:04d}", "AssemblyPlace": "FACTORY"})
        asset = ifcopenshell.api.pset.add_pset(model, product=element, name="Pset_ConstructionOccurrence")
        ifcopenshell.api.pset.edit_pset(model, pset=asset, properties={"InstallationDate": "2027-11-15"})

    organisation = ifcopenshell.api.owner.add_organisation(model)
    organisation.Identification, organisation.Name = "HTS", "Haustechnik Süd GmbH"
    person = ifcopenshell.api.owner.add_person(model, identification="service@haustechnik-sued.example",
                                               family_name="Service desk", given_name="HTS")
    role = ifcopenshell.api.owner.add_role(model, assigned_object=organisation, role="CONTRACTOR")
    ifcopenshell.api.owner.add_person_and_organisation(model, person=person, organisation=organisation)
    return model
```

Each of the four equipment types gets its manufacturer, model and article number, and a warranty: five years on the air handling unit, two on the rest. Each of the fifteen items of equipment, the AHU, the twelve apartments' MVHR units and the two car park fans, gets a serial number, an asset tag and its installation date. The manufacturers are fictitious; the structure is what a real handover needs. Haustechnik Süd's service desk is added as the contact.

## Export COBie

In *Facility Management › Handover*, choose **COBie 2.4 Legacy** and **xlsx**, and **Convert To Spreadsheet**, as in [Chapter 39](../part-6-model-to-site/39-facility-management/index.md#export-cobie); or from a terminal:

```bash
python -m ifcfm -p cobie24legacy -i harbour-mec/MEC-03-handover.ifc -s MEC-COBie.xlsx -f xlsx
```

| Sheet | Rows | Notes |
| --- | --- | --- |
| Contact | 1 | Haustechnik Süd's service desk |
| Facility | 2 | Building A and Building B |
| Floor | 10 | The storeys of both buildings |
| Space | 0 | The mechanical model has none |
| Type | 4 | With manufacturer and model |
| Component | 57 | The 15 items of equipment, with serial numbers and asset tags, and the 42 office diffusers |
| System | 58 | One row per component per system |
| Connection | 45 | Level 1's supply network |
| Attribute | 179 | Every other property |

Two problems to read in it:

- **Every component's Space is `n/a`.** The spaces are in the architectural model, not the mechanical one, so a component can't name its room. A real handover combines the models first, or gives each item its room as a property, so the facilities team can find the AHU's room without a drawing.
- **The warranty durations are `n/a`.** COBie wants a duration and a unit for parts and for labour, where the model has a start and end date. Either add `WarrantyPeriod` to the type's `Pset_Warranty`, or agree with the client that dates are what they want.

The **COBie 2.4** engine, the newer one, fails at this release on this model too, though it has no spaces ([E-14](../appendices/upstream-errata.md)); use the legacy engine, as above.

## Describe the ventilation in Brick

The ventilation's Brick model is generated from its systems: the AHU, each office diffuser it feeds through the *Office supply air* system, the zone each floor's diffusers serve, and the points the building management system measures. With `rdflib` (`pip install rdflib`):

```python
import ifcopenshell
import ifcopenshell.util.element as U
import ifcopenshell.util.system as S
from rdflib import Graph, Literal, Namespace, RDF

BRICK = Namespace("https://brickschema.org/schema/Brick#")
REF = Namespace("https://brickschema.org/schema/Brick/ref#")
RHQ = Namespace("urn:rheinhafen-quarter#")

model = ifcopenshell.open("harbour-mec/MEC-03-handover.ifc")
g = Graph()
g.bind("brick", BRICK)
g.bind("ref", REF)
g.bind("rhq", RHQ)

# The IFC project the references point into: its own node, with the project's ID and the file's
# location, as Brick's IFC example has it, not just a file name.
ifc_project = model.by_type("IfcProject")[0]
project = RHQ["ifc_project_MEC-03"]
g.add((project, RDF.type, REF.ifcProject))
g.add((project, REF.ifcProjectID, Literal(ifc_project.GlobalId)))
# A path relative to this Turtle file, as plain text: "file://./…" would put "." where a URI's host goes.
# Code that follows it resolves it from the graph's own folder, and checks the project ID it finds.
g.add((project, REF.ifcFileLocation, Literal("../MEC-03-handover.ifc")))

def node(element, brick_class):
    """A Brick entity for an IFC element, with a reference back to it by GlobalId."""
    subject = RHQ[element.Name.replace(" ", "_").replace("³", "3")]
    g.add((subject, RDF.type, brick_class))
    ifc = RHQ[f"ifc_{element.GlobalId}"]
    g.add((subject, REF.hasExternalReference, ifc))
    g.add((ifc, RDF.type, REF.IFCReference))
    g.add((ifc, REF.hasIfcProjectReference, project))
    g.add((ifc, REF.ifcName, Literal(element.Name)))
    g.add((ifc, REF.ifcGlobalID, Literal(element.GlobalId)))
    return subject

def point(parent, name, brick_class, series):
    subject = RHQ[name]
    g.add((subject, RDF.type, brick_class))
    g.add((parent, BRICK.hasPoint, subject))
    ts = RHQ[f"{name}_ts"]
    g.add((subject, REF.hasExternalReference, ts))
    g.add((ts, RDF.type, REF.TimeseriesReference))
    g.add((ts, REF.hasTimeseriesId, Literal(series)))
    return subject

ahu_element = next(e for e in model.by_type("IfcUnitaryEquipment") if e.Name == "AHU-01")
ahu = node(ahu_element, BRICK.AHU)
point(ahu, "AHU01_SAT", BRICK.Supply_Air_Temperature_Sensor, "ahu01_sat")
point(ahu, "AHU01_SAT_SP", BRICK.Supply_Air_Temperature_Setpoint, "ahu01_sat_sp")

supply = next(s for s in model.by_type("IfcDistributionSystem") if s.Name == "Office supply air")
for level in ("Level 1", "Level 2", "Level 3"):
    zone = RHQ[f"{level.replace(' ', '_')}_offices"]
    g.add((zone, RDF.type, BRICK.HVAC_Zone))
    point(zone, f"{level.replace(' ', '')}_ZAT", BRICK.Zone_Air_Temperature_Sensor, f"{level.replace(' ', '').lower()}_zat")
    for terminal in S.get_system_elements(supply):
        if terminal.is_a("IfcAirTerminal") and terminal.Name.startswith(level):
            diffuser = node(terminal, BRICK.Diffuser)
            g.add((ahu, BRICK.feeds, diffuser))
            g.add((diffuser, BRICK.feeds, zone))

g.serialize("harbour-mec/brick/RHQ-mechanical.ttl", format="turtle")
print(len(g), "triples:", len(set(g.subjects(RDF.type, BRICK.Diffuser))), "diffusers,",
      len(set(g.subjects(RDF.type, BRICK.HVAC_Zone))), "zones,",
      len(set(g.objects(None, BRICK.hasPoint))), "points")
```

```text
373 triples: 42 diffusers, 3 zones, 5 points
```

Every entity made from an IFC element carries a `ref:IFCReference` with its GlobalId and name, pointing to one `ref:ifcProject` node, which holds the IFC project's own GlobalId and the file's location, `../MEC-03-handover.ifc`, relative to the Turtle file (code that opens the IFC from it resolves it from the graph's folder, then checks the project's GlobalId matches); every point, a `ref:TimeseriesReference` with the ID the building management system uses for it. The graph is saved as Turtle, `RHQ-mechanical.ttl`, in [`project/harbour-mec/brick`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project/harbour-mec/brick). It loads in Bonsai's Brick panel ([Chapter 39.1](../part-6-model-to-site/39-facility-management/1-brick.md)) to browse, and in any tool that reads RDF.

The zones here are one per office floor, because the mechanical model has no rooms; in the real building's Brick model, each zone is a room or a group of rooms, and its IFC reference points at the architectural model's `IfcSpace`.

![Screenshot 80-02 · RHQ-mechanical.ttl loaded in Bonsai's Brick panel, with the graph's classes to browse from, starting at its one piece of HVAC equipment, the AHU](images/80-02-brick-in-bonsai.png){ width="700" }

## Ask the twin a question

The building management system exports a week of hourly readings in January 2028, in the same folder as `RHQ-trend-2028-01-10.csv`: the AHU's supply air temperature and its setpoint, and each office floor's zone temperature. A facilities manager clicks a diffuser on Level 3 in Bonsai, which shows its GlobalId, and asks: what's the air like where this diffuser blows?

```python
import sys
import pandas
from rdflib import Graph, Literal

graph = Graph().parse("harbour-mec/brick/RHQ-mechanical.ttl")
trend = pandas.read_csv("harbour-mec/brick/RHQ-trend-2028-01-10.csv", parse_dates=["timestamp"])
guid = sys.argv[1]   # an air terminal's GlobalId, as Bonsai shows it

query = """
PREFIX brick: <https://brickschema.org/schema/Brick#>
PREFIX ref: <https://brickschema.org/schema/Brick/ref#>
SELECT ?diffuser ?source ?zone ?sensor ?series WHERE {
    ?diffuser ref:hasExternalReference/ref:ifcGlobalID ?guid .
    ?source brick:feeds ?diffuser .
    ?diffuser brick:feeds ?zone .
    { ?zone brick:hasPoint ?sensor } UNION { ?source brick:hasPoint ?sensor }
    ?sensor a ?kind ; ref:hasExternalReference/ref:hasTimeseriesId ?series .
    FILTER (?kind IN (brick:Zone_Air_Temperature_Sensor, brick:Supply_Air_Temperature_Sensor))
}"""
rows = list(graph.query(query, initBindings={"guid": Literal(guid)}))
if not rows:
    sys.exit(f"{guid}: not in this graph. It's made from MEC-03-handover.ifc: a GlobalId from a later "
             f"issue needs the reviewed old-to-new mapping first, or it's the wrong element")
for row in rows:
    values = trend[str(row.series)]
    working = trend[(trend.timestamp.dt.weekday < 5) & trend.timestamp.dt.hour.between(8, 18)]
    print(f"{row.sensor.split('#')[1]:<14} {row.series:<12} mean {values.mean():5.1f} °C, "
          f"max {values.max():5.1f} °C, working hours over 24 °C: {(working[str(row.series)] > 24).sum()} h")
```

```bash
python twin.py 2kjTO_QoTOFvznJs4hI8Tw
```

```text
Level3_ZAT     level3_zat   mean  21.3 °C, max  24.9 °C, working hours over 24 °C: 25 h
AHU01_SAT      ahu01_sat    mean  20.0 °C, max  20.5 °C, working hours over 24 °C: 0 h
```

An unknown GlobalId doesn't print an empty result: it stops, and says why. Try `1YvD0eShTHKAX5b$xZ5rlN`, the same diffuser in MEC-06 (see the warning below).

The query follows the graph from the diffuser's GlobalId to the AHU that feeds it and the zone it serves, and from each to its temperature sensor's series. Level 3's offices were over 24 °C for 25 working hours in a January week, while the AHU supplied air at a mean of 20 °C. That points away from the supply air's temperature, but it doesn't rule the supply out: air at the right temperature can still arrive in the wrong amount. Before naming a cause, compare the commanded and measured airflow, the dampers' positions, the occupancy and the zone's other trends, and check the sensor. (The count is of hourly readings: the series has one per hour, each taken as the hour that starts at its timestamp, and "working hours" are readings from 08:00 to 18:00 inclusive on weekdays, eleven a day. With readings every 15 minutes, or gaps, count time instead: each reading's interval, and the hours with no reading reported separately, so a missing series doesn't look like a comfortable room.) That's a question for the commissioning engineer, asked with evidence, and the same query works for any of the 42 diffusers without anyone knowing which BMS point belongs to which room.

!!! warning "The graph belongs to one issue"
    `RHQ-mechanical.ttl` is made from `MEC-03-handover.ifc`, and its 43 GlobalIds are that issue's. They don't all survive. In `MEC-04-complete` and every issue after it, 28 of them, the Level 2 and Level 3 diffusers, are gone: Chapter 75.1's build removed those diffusers and placed new ones, with new GlobalIds and the same names. `2kjTO_QoTOFvznJs4hI8Tw`, Level 3 diffuser south 4 in MEC-03, is `1YvD0eShTHKAX5b$xZ5rlN` in MEC-06. The query above still works, because it reads the graph, not the later model; the graph is a record of the handover issue.

    So don't attach the old trend to a same-named element of a later issue by its name, and don't trust a GlobalId on its own either: a bend that became a junction kept its GlobalId through the same change. To carry the graph to a later issue, make a mapping from old to new, element by element, with the reason for each change and the date from which it applies, check each pair against its role, the zone it serves and its system, and have it signed off. List what survives, what's retired, what changed and what's new. Until then, an element with no mapping stays unresolved.

The numbers say what; a chart of the week says when. [`brick/trend_chart.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-mec/brick/trend_chart.py) draws the four series, with working hours shaded:

![Diagram 80-01 · A January week from the BMS: Level 3's zone over 24 °C every working afternoon, Levels 1 and 2 below 23 °C, and the AHU's supply air at 18.6 to 19.4 °C while they do](images/80-01-trend-week.svg)

It's every working afternoon, not one bad day, and only Level 3: Level 2 peaks at 22.7 °C and Level 1 at 22.2 °C, on air from the same AHU. During working hours the AHU supplies air at 18.6 to 19.4 °C, around its setpoint of 19 °C; the 20 °C mean includes the nights, when it idles at 20.5 °C. So the AHU is doing what it's told, and the next look is Level 3 itself: its solar gain, its occupancy, its diffusers' dampers.

The trend file is made for the book, with Level 3 given more afternoon heat than the others; a real one comes from the building management system's export, and in a real twin the series are read from its database through the same references.

## Check your work

| Check | Expected |
| --- | --- |
| `MEC-03-handover.ifc` | Passes `RHQ-handover.ids`; 15 items with serial numbers and asset tags; 4 types with manufacturer, model and warranty; a contact |
| COBie export | 1 contact, 4 types, 57 components, the 15 items with serial numbers |
| `RHQ-mechanical.ttl` | 373 triples: AHU-01 feeding 42 diffusers, 3 zones, 5 points, all pointing into one `ref:ifcProject` for `MEC-03-handover.ifc` |
| Twin query on `2kjTO_QoTOFvznJs4hI8Tw` | Level 3: 25 working hours over 24 °C |

## Common problems

**The IDS fails on items that have the data on their type.**
: The specification requires the property on a property set the type doesn't have, or with a different name. Check the type's set names exactly: `Pset_ManufacturerTypeInformation`, not `Pset_ManufacturerType`.

**The COBie export stops with `can only concatenate list (not "tuple") to list`.**
: The newer **COBie 2.4** engine. Use **COBie 2.4 Legacy** ([E-14](../appendices/upstream-errata.md)).

**The twin query says the GlobalId isn't in the graph.**
: The GlobalId isn't in the graph: the Brick model was made from an older version of the IFC, and the element was recreated. Generate the Brick model again from the handover model, and keep GlobalIds stable from then on.

**The Brick model doesn't load in Bonsai's panel.**
: Bonsai's panel expects the Brick schema's classes; a class name with a typo, such as `brick:Supply_Air_Temp_Sensor`, isn't one. Check names against the Brick schema.

## Checkpoint

`project/harbour-mec/MEC-03-handover.ifc`, with its handover data; `project/harbour-mec/brick/RHQ-mechanical.ttl`, its Brick model; and the client's `project/harbour/ids/RHQ-handover.ids`.

## Next

[Chapter 81](81-sustainability-energy-carbon.md) looks at what the building costs the planet: its energy model and its embodied carbon.

---
shots:
- id: 98-01
  file: images/98-01-register.svg
  kind: diagram
  status: manual
  note: script project/harbour/bep/coverage_figure.py
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [54 · Agreeing the project rules before modelling](../v1-5-part-07/054.md) · [162 · A BIM execution plan based on open standards](../v1-5-part-20/162.md).

# 98. A BIM execution plan built on open standards

--8<-- "tested-on.md"

Every chapter since Part 7 has made a decision about how the Rheinhafen Quarter's information works: the naming of files, the coordinates, the IDS for each stage, the clash rules, the issue process, the handover. A **BIM execution plan** (BEP) is where those decisions are written down for everyone on the project, agreed before the work starts and checked as it goes. This chapter writes the Rheinhafen Quarter's, in a way that makes most of it checkable: every requirement in an open standard, and the list of deliverables as data a script can test. By the end you'll have the BEP, its deliverables register, the tender stage's requirements, and a check that finds the first party not meeting the plan.

## Concepts

### What a BEP says

The ISO 19650 series, the international standard for managing building information, calls the plan a **BIM execution plan** and the appointing party's requirements that it answers the **exchange information requirements** (EIR). A BEP answers, at least:

| Question | The Rheinhafen Quarter's answer is in |
| --- | --- |
| Who produces what? | The parties, and one model per discipline and originator |
| In what format and standard? | IFC4 and IFC4X3; IDS; BCF; Uniclass and DIN 276; COBie |
| How much information, when? | The **level of information need**, per stage: an IDS file per stage |
| How are models named, located and shared? | The office standard's naming; the shared coordinates; the CDE ([Chapter 99](99-cde-and-opencde.md)) |
| How is quality checked? | The issue checks; the clash rules; the IDS |
| What's delivered when? | The **deliverables register**: in ISO 19650's terms, the master and task information delivery plans |

### Why open standards, and why data

A BEP that says "models shall be suitably detailed" can't be checked, and one that says "models shall be delivered in the native format of software X" shuts out every party that doesn't use it. Writing each requirement in an open standard does two things: any party can meet it with any software that speaks the standard, and a machine can check whether they have. The rest of a BEP is prose; this chapter's rule is to make as little of it prose as possible.

## The plan

[`bep/RHQ-BEP.md`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/bep/RHQ-BEP.md) is short, about a thousand words, because almost every requirement points to a file. Its sections:

1. **Parties and responsibilities**: seven, each with a three-letter code used in file names. Two are new since the brief: BGK, the site investigation of [Chapter 94](../part-14-specialist-domains/94-geotechnics-and-site.md), and IVK, the road of [Chapter 93](../part-14-specialist-domains/93-infrastructure-ifc4x3.md).
2. **Standards**: a table of what's used for what, from IFC4 to Brick.
3. **Models**: one per discipline and originator, federated by reference, never merged, and never moved to fit another.
4. **Level of information need**: by stage, as IDS files.
5. **Coordination**: the weekly cycle of sharing, federating, clash rules and BCF topics.
6. **The register**: the deliverables, as a CSV file, and the script that checks it.
7. **Changes**: by whom, and where they're recorded.

## Information need, stage by stage

The design stage's requirements were written in [Chapter 55](../part-8-data-that-works/55-ids-for-an-eir.md): classification, fire ratings, numbered spaces, no proxies. The brief also promised a tender-stage file, and it doesn't exist yet. Here it is, adding what a contractor pricing the building needs: thermal values for the envelope and acoustic values for the doors.

```python
from ifctester import ids

tender = ids.Ids(title="Rheinhafen Quarter: information requirements, tender stage (HOAI 6)",
                 author="coordination@kmu-architekten.example", version="1.0", date="2027-06-01",
                 description="What every model must contain at tender issue, on top of the design stage's RHQ-EIR-design.ids.")


def spec(name, applicability, requirements, description=None):
    s = ids.Specification(name=name, ifcVersion=["IFC4"], description=description)
    s.applicability.extend(applicability)
    s.requirements.extend(requirements)
    tender.specifications.append(s)


spec("External walls have a U-value",
     [ids.Entity(name="IFCWALL"), ids.Property(propertySet="Pset_WallCommon", baseName="IsExternal", value="TRUE",
                                               dataType="IFCBOOLEAN")],
     [ids.Property(propertySet="Pset_WallCommon", baseName="ThermalTransmittance",
                   dataType="IFCTHERMALTRANSMITTANCEMEASURE")], "From the energy review (Chapter 81)")
spec("Windows have a U-value", [ids.Entity(name="IFCWINDOW")],
     [ids.Property(propertySet="Pset_WindowCommon", baseName="ThermalTransmittance",
                   dataType="IFCTHERMALTRANSMITTANCEMEASURE")])
spec("Doors have an acoustic rating", [ids.Entity(name="IFCDOOR")],
     [ids.Property(propertySet="Pset_DoorCommon", baseName="AcousticRating", dataType="IFCLABEL")])
spec("Walls have a material", [ids.Entity(name="IFCWALL")], [ids.Material()])
tender.to_xml("ids/RHQ-EIR-tender.ids")
```

Notice the first specification's applicability: external walls, found by the `IsExternal` that [Chapter 81](../part-12-construction-and-operation/81-sustainability-energy-carbon.md) set. A requirement can only be as precise as the data it selects by, which is why the design stage's data comes first.

## The deliverables register

[`bep/RHQ-deliverables.csv`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/bep/RHQ-deliverables.csv), one row per container and stage:

```text
Container,Originator,Discipline,Description,Stage,Requirements,File
RHQ-KMU-A-ZZ-M3-ARC-0001.ifc,KMU,Architecture,"Buildings A and B, architecture",Design,ids/RHQ-EIR-design.ids,ARC-28-sustainability.ifc
RHQ-KMU-A-ZZ-M3-ARC-0001.ifc,KMU,Architecture,"Buildings A and B, architecture",Tender,ids/RHQ-EIR-design.ids;ids/RHQ-EIR-tender.ids,ARC-28-sustainability.ifc
RHQ-SRG-A-ZZ-M3-STR-0001.ifc,SRG,Structure,"Building A frame, basement and analysis model",Design,ids/RHQ-EIR-design.ids,../harbour-str/STR-02-analysis.ifc
RHQ-HTS-A-ZZ-M3-MEC-0001.ifc,HTS,Mechanical,"Ventilation, heating, cooling",Design,,../harbour-mec/MEC-03-handover.ifc
RHQ-HTS-A-ZZ-M3-PLU-0001.ifc,HTS,Plumbing,"Water, drainage, sprinklers",Design,,../harbour-plu/PLU-03-systems.ifc
RHQ-EPK-A-ZZ-M3-ELE-0001.ifc,EPK,Electrical,"Distribution, lighting, PV",Design,,../harbour-ele/ELE-02-circuits.ifc
RHQ-VMW-ZZ-ZZ-M3-SIT-0001.ifc,VMW,Site,"Survey: terrain, trees, warehouse scan",Design,,../harbour-site/SIT-02-scan.ifc
RHQ-BGK-ZZ-ZZ-M3-GEO-0001.ifc,BGK,Geotechnics,Site investigation boreholes,Design,,../harbour-geo/GEO-01-boreholes.ifc
RHQ-IVK-ZZ-ZZ-M3-ROA-0001.ifc,IVK,Roads,"Hafenstraße extension and basin bridge",Design,,../harbour-road/RD-01-road.ifc
```

**Container** is the name the file is issued under; **Requirements**, the IDS files it must pass at that stage, relative to the project; and **File**, in this book's repository, the latest checkpoint standing in for the party's current model. On a real project, that last column would be the CDE's address for the container ([Chapter 99](99-cde-and-opencde.md)).

Only the architecture and the structure have requirements at the design stage. The building-services models are checked by the clash rules and the handover IDS; the survey, the site investigation and the road have no IDS yet, so their rows check only names. That's a decision, and the register makes it visible.

## Check the register

[`bep/check_register.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/bep/check_register.py):

```python
import argparse
import csv
import pathlib
import re
import sys

import ifcopenshell
from ifctester import ids

HERE = pathlib.Path(__file__).resolve().parent
PROJECT = HERE.parent
NAME = re.compile(r"^RHQ-(?P<originator>[A-Z]{3})-[A-Z0-9]{1,2}-[A-Z0-9]{2}-M3-(?P<discipline>[A-Z]{3})-[0-9]{4}\.ifc$")
PARTIES = {"KMU": "KMU Architekten", "SRG": "Statik Rhein GmbH", "HTS": "Haustechnik Süd", "EPK": "Elektroplan KA",
           "VMW": "Vermessung Weber", "BGK": "Baugrund Karlsruhe", "IVK": "Ingenieurbüro Verkehr Karlsruhe"}


def check(row, stage):
    problems, results = [], []
    match = NAME.match(row["Container"])
    if not match:
        problems.append("name doesn't follow the pattern")
    elif match["originator"] != row["Originator"] or match["originator"] not in PARTIES:
        problems.append(f"originator {match['originator']} isn't the row's or isn't a party to the BEP")
    requirements = [r for r in row["Requirements"].split(";") if r]
    for requirement in requirements:
        if not (PROJECT / requirement).exists():
            problems.append(f"{requirement} doesn't exist")
    if row["Stage"] != stage or problems:
        return problems, results
    model = ifcopenshell.open(PROJECT / row["File"])
    for requirement in requirements:
        specification = ids.open(str(PROJECT / requirement))
        specification.validate(model)
        for spec in specification.specifications:
            if not spec.applicable_entities:
                results.append((spec.name, "n/a", 0))
            else:
                results.append((spec.name, "pass" if spec.status else "FAIL", len(spec.failed_entities)))
    return problems, results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", default="Design")
    stage = parser.parse_args().stage
    failed = False
    with open(HERE / "RHQ-deliverables.csv", newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            problems, results = check(row, stage)
            due = row["Stage"] == stage
            verdict = "problem" if problems else ("FAIL" if any(r[1] == "FAIL" for r in results) else "ok")
            print(f"{row['Container']:<32} {row['Stage']:<7} {verdict if due or problems else 'later'}")
            for problem in problems:
                print(f"    {problem}")
            for name, status, failures in results:
                if status != "n/a":
                    print(f"    {status:<4} {name}" + (f" ({failures} failed)" if failures else ""))
            failed |= due and verdict != "ok"
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
```

```text
$ python bep/check_register.py
RHQ-KMU-A-ZZ-M3-ARC-0001.ifc     Design  ok
    pass Building elements are classified in Uniclass
    pass Building elements have a DIN 276 cost group
    pass Doors have a fire rating
    pass Spaces are numbered, named, classified and on a storey
RHQ-KMU-A-ZZ-M3-ARC-0001.ifc     Tender  later
RHQ-SRG-A-ZZ-M3-STR-0001.ifc     Design  FAIL
    FAIL Building elements are classified in Uniclass (344 failed)
    FAIL Building elements have a DIN 276 cost group (344 failed)
RHQ-HTS-A-ZZ-M3-MEC-0001.ifc     Design  ok
RHQ-HTS-A-ZZ-M3-PLU-0001.ifc     Design  ok
RHQ-EPK-A-ZZ-M3-ELE-0001.ifc     Design  ok
RHQ-VMW-ZZ-ZZ-M3-SIT-0001.ifc    Design  ok
RHQ-BGK-ZZ-ZZ-M3-GEO-0001.ifc    Design  ok
RHQ-IVK-ZZ-ZZ-M3-ROA-0001.ifc    Design  ok
```

**The structural model fails the design stage.** All 344 of SRG's building elements have no Uniclass classification and no DIN 276 cost group. The architecture model passed the same requirements in [Chapter 57](../part-8-data-that-works/57-model-quality.md), and nobody had run them on the consultant's model. Under the BEP, that's SRG's to fix, by the design issue: a BCF topic with the register's output, and a mapping from their types to the classifications, which [Chapter 53](../part-8-data-that-works/53-classification-systems.md)'s table can give them as a start.

Run it against the next stage to see how far there is to go:

```text
$ python bep/check_register.py --stage Tender
RHQ-KMU-A-ZZ-M3-ARC-0001.ifc     Design  later
RHQ-KMU-A-ZZ-M3-ARC-0001.ifc     Tender  FAIL
    pass Building elements are classified in Uniclass
    pass Building elements have a DIN 276 cost group
    pass Doors have a fire rating
    pass Spaces are numbered, named, classified and on a storey
    FAIL External walls have a U-value (42 failed)
    FAIL Windows have a U-value (122 failed)
    FAIL Doors have an acoustic rating (63 failed)
    pass Walls have a material
RHQ-SRG-A-ZZ-M3-STR-0001.ifc     Design  later
RHQ-HTS-A-ZZ-M3-MEC-0001.ifc     Design  later
RHQ-HTS-A-ZZ-M3-PLU-0001.ifc     Design  later
RHQ-EPK-A-ZZ-M3-ELE-0001.ifc     Design  later
RHQ-VMW-ZZ-ZZ-M3-SIT-0001.ifc    Design  later
RHQ-BGK-ZZ-ZZ-M3-GEO-0001.ifc    Design  later
RHQ-IVK-ZZ-ZZ-M3-ROA-0001.ifc    Design  later
```

![Figure 98-01 · The register as a grid: one row per container, one column per specification in the design and tender IDS files. Only the architecture and the structure have requirements; the structure fails two at design, the architecture three at tender](images/98-01-register.svg)

[`bep/coverage_figure.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/bep/coverage_figure.py) draws Figure 98-01 from the register, the IDS files and the models, with the same rule about demolished elements as the check (below). Six of its eight rows are empty: that's the decision of the previous section, made visible. Before the tender stage, a BEP review should go along those rows and decide, for each, whether "no requirements" is still the answer. The services models' handover IDS ([Chapter 80](../part-12-construction-and-operation/80-handover-brick-digital-twins.md)) is the obvious first entry.

At tender, the architecture model still needs U-values on its 42 external walls and 122 windows, and acoustic ratings on its 63 doors. That's the use of a stage's IDS before its stage: a to-do list that can't be argued with.

### What the requirements apply to

The first run of the tender check asked for U-values on all 158 windows. Only 122 will remain in service. The other 36 are the warehouse's 1928 windows, with the status `DEMOLISH` ([Chapter 46](../part-7-a-larger-project/46-phasing.md)): they're in the model so the drawings can show what comes out, and nobody will ever specify their thermal performance. The same filter drops the two boarded loading pairs and keeps both glazed entrances. The IDS was right by its own words, "windows have a U-value", and wrong about the project.

IDS 1.0 can't say "except demolished elements": an applicability selects with every facet it has, and has no "not". A requirement can prohibit a property, but that's a different question: it would fail every demolished window, not skip it. So the rule went where rules about the project belong, in the BEP, § 4: *the requirements apply to what will stand after the works*. And the register's check enforces it, by taking demolished elements out of the model, in memory, before it validates:

```python
for element in model.by_type("IfcElement"):
    statuses = [s for p in ifcopenshell.util.element.get_psets(element).values() if isinstance(p, dict)
                for s in (p.get("Status") or [])]
    if "DEMOLISH" in statuses:
        ifcopenshell.api.root.remove_product(model, product=element)
```

The design stage's results don't change: no demolished element was failing them. The lesson is general: write requirements, run them on the real model, and read who fails before you send them to anyone. A requirement that fails elements nobody can fix will be ignored, and takes the others with it.

### Close the gap, on a copy

[`bep/close_tender_gap.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/bep/close_tender_gap.py) writes the missing values into a copy of the model and runs the tender check on it:

| Value | From |
| --- | --- |
| External walls' U-values | Computed from each type's layers and their materials' conductivities, as [Chapter 81](../part-12-construction-and-operation/81-sustainability-energy-carbon.md) does: `EW-385` 0.21, the warehouse's walls on their own brick |
| Windows' U-values | A table by type, the façade consultant's figures to be: 0.80 W/(m²K) for the new triple-glazed windows, 1.10 for the slim steel windows in the 1928 openings *(illustrative)* |
| Doors still in use, including the street and quay pairs | A table by type: Rw 37 dB for the core doors, 32 for partition, entrance and bridge doors, 27 for service doors *(illustrative)* |

```text
$ python bep/close_tender_gap.py ARC-28-sustainability.ifc /tmp/ARC-tender.ifc
written: {'walls': 42, 'windows': 122, 'doors': 63}
no value for 36 windows: ['W-EX-160-280 DEMOLISH', 'W-EX-160-300 DEMOLISH']
    pass External walls have a U-value
    pass Windows have a U-value
    pass Doors have an acoustic rating
    pass Walls have a material
```

It writes a copy, not the checkpoint, on purpose. The walls' values are calculated and can go in now; the windows' and doors' are proposals until the façade consultant and the acoustician confirm them, and a value in the model is believed. Put a proposal in the model only with its source: here, the script's tables, under version control, which say *illustrative* until someone replaces them.

Run the register check weekly, beside the issue checks, in CI ([Chapter 90](../part-13-programming-bonsai/90-validation-in-ci.md)): its exit code fails the job when a container due at the current stage doesn't meet its requirements.

## Requirements for the services models

The register leaves the mechanical, plumbing and electrical models with no IDS at the design stage. That was a decision for the start of design, when the consultants' models were sketches; by now they carry systems, terminals and equipment, and the coordination meetings keep asking the same questions of them. Which system does this belong to? What flow is this diffuser sized for? Those are requirements, and they can be written down.

Write them as a proposal, run them on the consultants' current models, and only then send them. [`bep/services_ids.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/bep/services_ids.py) writes `ids/RHQ-EIR-services.ids` with six specifications, and with `--check` runs it on the three models:

```text
$ python bep/services_ids.py --check
wrote ids/RHQ-EIR-services.ids (6 specifications)
Specification                                            MEC           PLU           ELE
Services elements belong to a system                      ok            ok    3/150 fail
Services elements are classified in Uniclass    127/127 fail  160/160 fail  150/150 fail
Air terminals have a design air flow                      ok             -             -
Sanitary terminals have discharge units                    -            ok             -
Light fixtures have a wattage                              -             -            ok
Equipment has a manufacturer and model                    ok             -    14/14 fail
```

A dash means the model has nothing the specification applies to. Each kind of result asks for a different answer, and the point of running the check before sending it is to know which is which:

| Result | What it says | What to do |
| --- | --- | --- |
| **System: ELE fails 3** | The main switchboard and the two ground-floor boards belong to no system. They feed sub-mains, and the electrical model has only lighting and photovoltaic systems so far | A real gap in the model. Send it as a BCF topic to EPK, with the three boards |
| **Classification: every element fails** | None of the consultants classifies anything yet; the architecture does, because its IDS asked from the start | A requirement they haven't been asked for. Agree it in their appointments, with a date, before it goes in the register |
| **Air flow, discharge units, wattage: pass** | What each discipline needs for its own design is there | Keep them: they cost nothing, and they catch a model that loses its data on export |
| **Manufacturer: MEC passes, ELE fails 14** | MEC passes only because its checkpoint is the handover model of [Chapter 80](../part-12-construction-and-operation/80-handover-brick-digital-twins.md). At the design stage nobody has chosen the switchboards | The requirement is wrong for the stage. Move it to the handover IDS, `ids/RHQ-handover.ids` |

The first draft of the list of classes also had cable trays in it, and all six failed the system check. That was the requirement's fault too: a tray carries the cables of many circuits and belongs to none of them, and IFC keeps the containment separate from the circuits for that reason. Taking trays out of the list was the fix, not asking the consultant to put them into a system.

So the 454 failures a quick reading would send to the consultants come down to three switchboards for EPK, one requirement to agree in the appointments, and one to move to another stage. Sent as they stood, the 437 classification failures alone would have buried the three that matter. Once classification is agreed and the manufacturer specification has moved to the handover file, add the services IDS to the three rows of the register, and the weekly register check holds the consultants' models to it as it does the architecture's.

## Common problems

**Every specification fails on a consultant's model.**
: Check whether it applies at all: a requirement for doors on a structural model has nothing to check. The register should list only the IDS files that apply to each container, and the script reports specifications with nothing to check as not applicable.

**Parties argue about what a requirement means.**
: Then it's prose. Rewrite it as an IDS specification, with the property set, property, data type and allowed values, and agree that.

**The register and the CDE disagree.**
: Two lists of the same thing drift apart. Make one the source: generate the CDE's containers from the register, or the register from the CDE.

**A new party joins halfway through.**
: Add their code to the BEP's parties and to the check's list, and their containers to the register, in one commit, so the history shows when and why.

## Checkpoint

No model changes. New: `project/harbour/bep/` with the plan, the register, its check, `close_tender_gap.py` and `services_ids.py`; `project/harbour/ids/RHQ-EIR-tender.ids` and the proposed `RHQ-EIR-services.ids`.

## Next

[Chapter 99](99-cde-and-opencde.md) is about where the containers live: the common data environment, and the openCDE APIs that connect it.

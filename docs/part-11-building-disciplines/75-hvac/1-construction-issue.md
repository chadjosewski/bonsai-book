---
shots:
- id: 75-11
  file: ../images/75-11-apartments-level-4.svg
  kind: diagram
  status: manual
  note: project/tools/scripts/plan_figure.py, MEC-05-coordinated.ifc and PLU-05-coordinated.ifc over ARC-31, Level 4
- id: 75-12
  file: ../images/75-12-riser-shaft-level-1.svg
  kind: diagram
  status: manual
  note: project/tools/scripts/plan_figure.py --xlim 0 48 --ylim -0.5 17.5, MEC-06-riser-shaft.ifc over ARC-32, Level 1
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [101 · Extract, heat recovery and apartment balance](../../v1-5-part-12/101.md) · [103 · Coordinating the west-core shaft](../../v1-5-part-12/103.md).

# 75.1 The mechanical construction issue

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-17.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Chapters **98–99** worked on one floor's supply air, because one floor is enough to learn what a ventilation network is. The construction issue is the whole building: every office floor's supply and extract, the shops, the car park, every apartment's ventilation and heating, the offices' heating and cooling panels, the plant that feeds them, and Building B. It has 686 distribution elements in twelve systems, where `MEC-03` had 127 in five. At that size nobody checks a model by looking at it, so this chapter runs the checks you already have on the whole of it, and adds one for the apartments. Each finds something; one finding is the mechanical engineer's to fix, one is the architect's, and fixing that one turns up three more.

## What the construction issue adds

The mechanical engineer's issues after the supply-floor study are build steps in `project/harbour-mec/build/`, and each says what it changes at the top:

| Issue | What it is |
| --- | --- |
| `MEC-04-complete` | Everything the first issues left out, set out from the architect's rooms in ARC-31 ([`s04_complete.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-mec/build/s04_complete.py)) |
| `MEC-05-coordinated` | MEC-04 moved clear of the other disciplines' construction issues, and the apartments balanced ([`s05_coordinated.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-mec/build/s05_coordinated.py)) |

`MEC-04` adds, by system:

- **Office supply and extract air** on all three office floors, the west offices fed by a second main from a junction where Level 1 had a bend (the gap that [Chapter 69](../../part-10-coordination-in-practice/69-bcf-and-bcf-servers.md) sent to the consultants). Extract grilles along the extract main, balanced to the supply.
- **Office heating and cooling:** two ceiling panels in each 4 m bay between the supply branches, on heating and chilled water mains along the corridor bay, from the district heating substation in the basement and a chiller on the roof.
- **Heating water:** the substation, its pumps, and risers in both cores.
- **Apartment ventilation:** in each apartment an MVHR unit above the bathroom's dropped ceiling, supply valves in the living room and bedrooms, extract valves in the bathroom and over the kitchen, and intake and exhaust ducts to the nearest façade.
- **Apartment heating:** an underfloor heating manifold in each hall and a loop in every room.
- **Building B:** an air handling unit on the gallery, supply nozzles and extract along the market hall at high level, and underfloor heating in the hall. On [M-109](../../appendices/drawing-sets/M-109.svg), locate the lift beside the south wall. Link ARC-31, hide the cabin and floor slab and show the opening called *Market hall lift pit*. Isolate the B-00.01 heating loop. Its south-west corner steps around the pit, leaving the same 300 mm margin as at the walls.
- **Handover data** on all the equipment, as `MEC-03` had for the first.

**Set out the high-level ducts.** Open [M-110](../../appendices/drawing-sets/M-110.svg) and look down on the gallery. Both 500 × 300 mm mains run from X = 61 to 87 m at a centre height of 6.80 m. Place the supply and its five nozzles at Y = 10.80 m towards the north wall. Set the extract and its five grilles at Y = 3.20 m towards the south wall. Keep all ten terminals on their respective centrelines.

Link the electrical and architectural models. In plan, measure from the south face of the extract to the north face of the glazed lift frame. Expect 290 mm. Check the other side of the duct against the pendant drops. Moving the duct farther south would eat into the lift clearance.

`MEC-05` is the issue that answers the clash run of [Chapter 68](../../part-10-coordination-in-practice/68-clash-detection-rules.md#the-construction-issue-175-clashes-then-none): ceiling panels a plumbing stack now passes through are left out (686 elements, 15 fewer panels), the loops are laid round the stacks, and the north branches on grids 5 and 6 stop short of the east core. Like every other model, both are rebuilt and compared with:

```bash
python scripts/build_project.py harbour-mec --until 5 --compare
```

![Level 4 of MEC-05 over the architecture: each apartment's MVHR unit by its bathroom with ducts to its valves and to the façade, a heating loop in every room, and the plumbing stacks the loops are laid round. The west core's supply and extract risers stand in the living room of apartment 04.05, top middle](../images/75-11-apartments-level-4.svg)

## The airflow, on every floor

The supply-floor airflow check walks upstream from every diffuser and adds its airflow to each duct it passes. It ended with a prediction: once Levels 2 and 3 were connected, the riser would carry their air too, and be too small. The check is in the repository as [`checks/airflow.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-mec/checks/airflow.py), for any issue of the model. It runs the walk from [the supply rebuild](index.md#rebuild-level-1s-supply-as-a-network) and [the velocity check](index.md#sum-the-airflow-and-check-the-velocities), with the same rules: one velocity-limit table (6 m/s in a riser, 5 m/s in a duct over an office ceiling), unknown airflow reported rather than counted as zero, and a stop with a message at a loop, at an element with two inlets, or at a duct with no size it can read. Its tests, `test_airflow.py` beside it, break each rule on a small made-up network. Run it from the `checks` folder:

```bash
cd project/harbour-mec/checks
python airflow.py ../MEC-05-coordinated.ifc
```

```text
Segment                        Flow (m³/h)      Size  v (m/s)
Supply riser                         14250   800x500      9.9  over 6
Level 1 supply connector              4750   500x300      8.8  over 5
Level 2 supply connector              4750   500x300      8.8  over 5
Level 3 supply connector              4750   500x300      8.8  over 5
Level 1 supply main 1                 3500   500x300      6.5  over 5
…
… 91 of 236 ducts carry air; 10 over their limit
57 of 172 terminals reach Supply riser (#138): 14,250 m³/h there; the walk ends at it
0 terminals with no airflow
145 ducts and 115 terminals with no ports: outside the network, not checked
0 unconnected ports
Supply riser: 1400x500 for 6 m/s
Level 1 supply connector: 900x300 for 5 m/s
…
Level 3 supply main 2: 600x300 for 5 m/s
```

The suggested sizes keep each duct's height, the depth of the ceiling void it runs in, and widen it: a new height would need a clearance check this script doesn't do. Each duct's size is read once, from its type's `Pset_DuctSegmentTypeCommon` or from a type name that follows the convention exactly. If both are there and disagree, the check stops rather than guess, and a round duct gets a diameter from the round series. The riser is reported with its `#` number, because two ducts can share a name.

Read the scope lines before the velocities. The walk reaches 57 of the 172 air terminals: the offices' supply diffusers on Levels 1 to 3, which are connected by ports. The other 115 (the extract grilles, the shops', the car park's and the apartments' valves) have no ports, nor do 145 of the ducts: they're placed and named, but not yet a network, so "0 unconnected ports" says nothing about them. And the walk ends at the supply riser: the riser isn't connected to the air handling unit on the roof, whose rooftop ducts have no ports either.

The prediction was right, and worse than it said: with the west offices fed as well, the riser carries 14,250 m³/h, not 10,500, at 9.9 m/s. Every floor's connector and the first two stretches of every main are fast for the same reason, and the script suggests sizes for all ten.

Most of those are the mechanical engineer's to change, in the next issue: a connector or a main that grows in width fits in the same ceiling. The riser is different. It doesn't fit in the west core at any size: on the office floors the risers stand inside the lift shaft, where no duct belongs, and the core stops at Level 3: above it, the supply and extract risers on their way to the air handling unit on the roof stand in the living rooms of apartments 04.05 and 05.05, in the plan above, with nothing round them. The architecture model has no shaft there. That's a topic for the architect, with the plan: a shaft sized for the risers the engineer needs, which will take floor area from somebody. No clash run found it, because the clash sets compare the services with the structure and with each other, not with the rooms or the lift.

The `0 unconnected ports` line matters as much: the coordinated issue shortened six branches, and a branch that's deleted and drawn again loses its connections. The first version of `MEC-05` did exactly that, and this check found the twelve open ports; the build step now shortens each branch where it is.

## The shaft, and the issue after it

`ARC-32-riser-shaft` ([`s32_riser_shaft.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/build/s32_riser_shaft.py)) builds it from the ground floor to the roof: 3.60 × 1.17 m inside, between the core's east wall and two new 250 mm concrete walls, with the façade as its fourth side, and an opening in every slab it passes. It prints what each room loses:

```text
    00.07 Refuse store: 43.89 -> 38.44 m²
    01.02 Meeting room: 43.89 -> 38.44 m²
    02.02 Meeting room: 43.89 -> 38.44 m²
    03.02 Meeting room: 43.89 -> 38.44 m²
    04.54 Living and kitchen: 35.58 -> 29.78 m²
    05.54 Living and kitchen: 35.58 -> 29.78 m²
```

The office standard's issue check ([Chapter 57](../../part-8-data-that-works/57-model-quality.md)) caught what that does to the brief: the two west 2-room apartments fall to 58.4 m², 12 % under the 66 m² the brief asks for. A shaft is never free, and someone has to accept what it costs. Here the client did, and the brief records it, with the date and the reason; the project's construction check configuration lists the two apartments' agreed size, so the check passes on what was agreed rather than on a tolerance stretched to fit.

`MEC-06-riser-shaft` then moves into the shaft. Both risers are 1400 × 500 mm, side by side, and rise past the roof to ducts that run over the chiller into the air handling unit from above. Each office floor gets a 900 × 300 mm connector from the shaft, south through the meeting room's ceiling and west along the corridor into the junction the old connector fed; the heating and chilled water risers leave the lift shaft for the shaft's east end, with a branch to each floor's mains. Building the step found three more things wrong with the model as it was, none of which a clash run between disciplines can see, because each is one model against itself:

- **The extract main had never reached its riser.** It stopped where the riser's connector should have been. It now has one, and runs 320 mm lower, because at its old height it went through every north supply branch it crossed.
- **The heating and chilled water mains ran through the supply branches** going south, 30 mm into each. They're 100 mm higher.
- **The heating and chilled risers had no branches to the floors.** They do now, under every duct, and the basement's heating mains, which ran diagonally across the car park, come to the risers' new place square to the grid, above the sprinklers ([Chapter 76.2](../76-plumbing-drainage-sprinklers/2-construction-issue.md) says why).

![Level 1 of MEC-06 over ARC-32: the supply and extract risers in the shaft against the north façade east of the west core, the supply connector down through the meeting room's ceiling and along the corridor to the main, the extract main joined to its riser, and the water risers' branches to the mains](../images/75-12-riser-shaft-level-1.svg)

The airflow check on the new issue:

```bash
python airflow.py ../MEC-06-riser-shaft.ifc --top 3
```

```text
Segment                        Flow (m³/h)      Size  v (m/s)
Supply riser                         14250  1400x500      5.7
Level 1 supply connector 3            4750   900x300      4.9
Level 1 supply connector 2            4750   900x300      4.9
… 97 of 251 ducts carry air; 0 over their limit
57 of 172 terminals reach Supply riser (#16186): 14,250 m³/h there; the walk ends at it
0 terminals with no airflow
154 ducts and 115 terminals with no ports: outside the network, not checked
0 unconnected ports
```

The 57 modelled office supply terminals contribute 14,250 m³/h at the riser. All 97 duct segments the check reaches are within the example's velocity limits, and all 390 modelled ports are paired. The trace ends at the riser. Before accepting the network, three things are still open, and they're the engineer's:

- **The roof connection.** The riser isn't joined to `AHU-01` by ports, so nothing here shows the air getting from the unit to the riser. The rooftop supply and extract ducts are drawn without ports.
- **The unit's duty against the demand.** The unit's type is named `AHU-01 12000 m³/h`, and that name is the only place the figure appears: there's no design-airflow property on the unit or its type. The office supply terminals alone ask for 14,250 m³/h, 2,250 m³/h (18.75 %) more. Diversity, a second unit or a mistake in the name could each explain it; the model can't say which. As a sense of scale: 14,250 m³/h through a 1.0 × 0.5 m roof duct would be 7.9 m/s, over this project's limit, if all of it came that way.
- **The other systems.** This walk excludes the extract, shops, car park and apartments. Keep the separate [apartment balance](1-construction-issue.md#the-apartments).

The electrical model follows in `ELE-05-riser-shaft`, which moves the devices the shaft and the new ductwork displaced, and the six clash sets of Chapter 68, pointed at these issues in `clash/RHQ-shaft-clash-sets.json`, find nothing.

**Repeat the size comparison.** In IfcDiff compare `MEC-05-coordinated` with `MEC-06-riser-shaft` using *attributes type container*. Of the 225 duct segments in both, six change type, three from 500 × 300 to 600 × 300 and three to 700 × 300, and the fittings go from 36 to 42. List additions and removals separately.

### Close the coordination record

| Before handing over | Reference result |
|---|---|
| `airflow.py` on MEC-06 | Riser 14,250 m³/h at 5.7 m/s; 0 of 97 ducts over their limit; the trace ends at the riser; 154 ducts and 115 terminals without ports; 0 unconnected ports |
| Issue check on ARC-32, construction configuration | Areas pass, with 04.05 and 05.05 at their agreed 58.4 m² |
| `RHQ-shaft-clash-sets.json` | 0 clashes |

Keep the mechanical designer’s duty response open even when every modelled port is connected. File together the three coordinated issues.

`project/harbour-mec/MEC-06-riser-shaft.ifc`: the mechanical model complete, coordinated, each apartment balanced, and its risers in their shaft, with `project/harbour/ARC-32-riser-shaft.ifc` and `project/harbour-ele/ELE-05-riser-shaft.ifc` beside it.

## The apartments

The airflow check sees only what's connected by ports, and the apartments' small ducts aren't: their valves, louvres and units are placed and named, and an MVHR unit's balance is a sum, not a network. Each unit moves four flows: outside air in through the **intake louvre**, supply to the living room and bedrooms through the **supply valves**, extract from the bathroom and kitchen through the **extract valves**, and out through the **exhaust louvre**. All four must agree.

[`checks/apartments.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-mec/checks/apartments.py) takes the twelve apartments from the architecture model's apartment zones, so a flat with no terminals at all is reported, not skipped. It adds up each flat's terminals by role, stops on a terminal with no airflow instead of counting it as zero, and compares the unrounded totals within a tolerance, 1 m³/h by default. It also checks every room of every apartment for a heating loop: the share of the room the loop covers is the area of loop *inside* the room, and loop outside its room is reported as spill.

```bash
python apartments.py ../MEC-04-complete.ifc ../../harbour/ARC-31-basement-and-hall.ifc
```

```text
12 apartments in the architecture model; flows in m³/h, tolerance 1
Apartment    Intake   Supply  Extract  Exhaust  Result
04.01           135      135       85       85  extract -50 against supply; exhaust -50 against supply
04.02           105      105       85       85  extract -20 against supply; exhaust -20 against supply
…
04.05            75       75       85       85  extract +10 against supply; exhaust +10 against supply
…

60 apartment rooms, 60 with a loop; without: none
Least covered: 04.51 75.1%, 05.51 75.1%, 04.61 75.3%, 05.61 75.3%
Loop area outside its room: none
```

In `MEC-04` not one apartment balances. The supply valves and the intake louvre were sized from the rooms the flat supplies, the extract valves and the exhaust louvre from the bathroom and kitchen, and nobody compared the two: the four-room flats supply 50 m³/h more than they extract, which pushes warm, moist air into the walls and the neighbours' flats, and the two-room flats extract more than they supply. An MVHR unit is set to one airflow in and the same out, so all four terminals must agree. `MEC-05` raises the smaller side of each flat to the larger, which keeps the extract the bathroom and kitchen need, and sets both louvres to the same flow:

```bash
python apartments.py ../MEC-05-coordinated.ifc ../../harbour/ARC-31-basement-and-hall.ifc
```

```text
12 apartments in the architecture model; flows in m³/h, tolerance 1
Apartment    Intake   Supply  Extract  Exhaust  Result
04.01           135      135      135      135  balanced
…
05.06            85       85       85       85  balanced

60 apartment rooms, 60 with a loop; without: none
Least covered: 04.51 73.7%, 05.51 73.7%, 04.61 73.8%, 05.61 73.8%
Loop area outside its room: none
```

Every room has its loop, and the least covered are the bathrooms, where the shower tray and the stacks take a quarter of the floor. That's expected; a living room at 74 % would be a question.

!!! note "Model QA, not commissioning"
    These are the model's values for a teaching example: that the four flows agree in the IFC. They say nothing about the pressures, leakage or moisture in a real building.

An earlier issue of this book balanced only the valves, and its check looked only at the valves too, so both missed the louvres: the intake and exhaust kept MEC-04's values, out by 10 to 50 m³/h. A check that shares the writer's assumptions shares its blind spots. That's why this one starts from the architect's list of apartments and requires all four roles. Test it the same way: in a copy of MEC-05, delete one flat's terminals and clear one louvre's airflow. The check must list the flat with *no intake terminal; no supply terminal…* and the louvre with *no AirFlowRate*, and exit with an error.

## Check your results

| Check | Expected |
| --- | --- |
| `--compare` | `MEC-04-complete` and `MEC-05-coordinated` match |
| Distribution elements | 701 in MEC-04, 686 in MEC-05; 12 systems |
| `airflow.py` on MEC-05 | Riser 14,250 m³/h at 9.9 m/s; 10 ducts over their limit; 57 of 172 terminals reach the riser; 145 ducts and 115 terminals without ports; 0 unconnected ports |
| `apartments.py` on MEC-04 | Every apartment out of balance: extract and exhaust 50 or 20 m³/h under supply in the larger flats, 10 over in the two-room flats |
| `apartments.py` on MEC-05 | All 12 apartments balanced across intake, supply, extract and exhaust; 60 rooms, 60 loops, no spill |
| `test_airflow.py` | 14 tests pass, including a generic type name, a stale one, no name and a round duct |
| The unit's duty | Recorded as an open question: 12,000 m³/h in the type's name against 14,250 m³/h of office supply demand |
| Services IDS ([Chapter 98](../../part-15-running-bim-in-a-practice/98-bim-execution-plan.md)) | All pass |

## Common problems

**`airflow.py` shows no flow in the apartments' ducts.**
: They have no ports, so there's no network to walk. Use `apartments.py`, which adds up the valves and louvres by name.

**After a change to the model, a duct carries less air than before.**
: A connection was lost: look at the unconnected ports line. Deleting a duct deletes its ports; change its geometry instead, or connect the new duct's ports again.

**`apartments.py` lists an apartment you didn't expect.**
: It takes the apartments, and their rooms, from the architecture model's apartment zones (ARC-29). Check that you gave it the architecture issue that goes with the mechanical one.

**`airflow.py` stops with "which is it?"**
: The duct type's name and its `Pset_DuctSegmentTypeCommon` give different sizes. Fix whichever is stale; the check won't choose.

## Checkpoint

Retain `MEC-04-complete.ifc` and `MEC-05-coordinated.ifc` with the apartment balance and the unresolved duty question. Use the second file with ARC-31 and PLU-05 for the option study.

## Next

[Chapter 76](../76-plumbing-drainage-sprinklers/index.md) does the same for water: supply pipework, drainage that falls, and the sprinklers under the car park's slab.

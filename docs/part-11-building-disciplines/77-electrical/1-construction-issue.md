---
shots:
- id: 77-11
  file: ../images/77-11-devices-level-4.svg
  kind: diagram
  status: manual
  note: project/tools/scripts/plan_figure.py --xlim 0 48 --ylim -0.5 17.5, ELE-05-riser-shaft.ifc over ARC-32, Level 4
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [110 · The electrical construction issue](../../v1-5-part-13/110.md).

# 77.1 The electrical construction issue

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-17.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Chapter 77 scheduled twenty lighting circuits on the office floors. The electrical engineer's construction issue has 143 circuits on 25 boards, 1,130 elements where `ELE-02` had 156: every room's lighting, sockets and smoke alarms, emergency lighting, the fire alarm loops, a consumer unit in every apartment, and the sub-mains that feed them all from the main switchboard. A schedule of 143 circuits is too long to read for mistakes. This chapter asks two questions of the whole model instead, each a script you can run on any issue: is the distribution a proper tree, and does every room have what it needs?

## What the construction issue adds

The issues after Chapter 77 are build steps in `project/harbour-ele/build/`:

| Issue | What it is |
| --- | --- |
| `ELE-03-construction` | Everything the construction stage needs, set out from the architect's rooms ([`s04_construction.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-ele/build/s04_construction.py)) |
| `ELE-04-coordinated` | The office lighting laid out again clear of the ceiling panels, devices moved clear of the other disciplines, and the handover data ([`s05_coordinated.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-ele/build/s05_coordinated.py)) |
| `ELE-05-riser-shaft` | Coordinated with the riser shaft, `MEC-06` and `PLU-06`, and this chapter's findings answered ([`s06_riser_shaft.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-ele/build/s06_riser_shaft.py)) |

`ELE-03` fixed two things the first issues had wrong: the floor boards on Levels 4 and 5, copied from the office floors, stood where the west core is below, in apartment 05's bathroom; and the west offices' western part, which Chapter 77 found unlit, gets its fittings. Then it adds, room by room from ARC-31:

- **Boards:** a consumer unit in every apartment's hall, a board in the car park's electrical room, one in Building B's hall under the gallery.
- **Sub-mains** from the main switchboard to every board, on cable ladders in the basement and up the two cores' risers, and in a duct under the yard to Building B; from each floor's east board to the apartments' consumer units.
- **Lighting** by room in the apartments, on a grid in the offices, the circulation, the plant and the car park, and pendants in the market hall. The shops are let as shells: their tenants light them.
- **Emergency luminaires** on an 8 m grid in the circulation, the car park and the market hall.
- **Small power:** sockets by room in the apartments, floor boxes in the offices, sockets in the plant rooms and the market hall.
- **Fire detection:** smoke detectors and manual call points on a loop per building to the fire alarm panel, and, in the apartments, the standalone smoke alarms the state building code asks for in every bedroom and hall.

**Check all six drops.** Link MEC-05 and isolate the six `B-00.01 light` fittings and the two market hall mains. Keep the three southern pendants at Y = 4.055 m and the three northern ones at Y = 9.945 m. In plan, project each 500 mm fitting up to the roof. On either side, the 855 mm between centrelines leaves 355 mm between the projected fitting and the nearest duct face. Check the nozzles and grilles too. Lowering a lamp alone leaves its drop on the same line.

![Level 4 of ELE-05 over ARC-32: light fittings, sockets and smoke alarms in every apartment room, detectors along the corridor, the east core's board, and the riser shaft against the north façade with nothing in it](../images/77-11-devices-level-4.svg)

## Is the distribution a tree?

Power flows from the main switchboard to the boards, and from each board to its circuits. In the model that's a set of groups: each circuit an `IfcDistributionCircuit` with its board and breaker as members and its board's name in `KMU_Circuit`, and each board fed by a sub-main, a circuit on the board above whose members include the board it feeds. If that's right, the boards form a tree: every board but the main switchboard is fed by exactly one sub-main. [`checks/distribution.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-ele/checks/distribution.py) checks that, and that every circuit has one breaker and a board that exists, and that every fire alarm loop reaches the panel; then it runs Chapter 77's voltage drop estimate on every lighting and emergency circuit:

```bash
cd project/harbour-ele/checks
python distribution.py ../ELE-04-coordinated.ifc
```

```text
144 circuits on 25 boards; 1 problems
  Sub-main MSB main switchboard: feeds no board but its own

68 lighting and emergency circuits; the longest voltage drops:
  B1 DB car park circulation lighting 4        16 fittings   640 W  28% of breaker  55.4 m  2.01%
  Building B DB circulation lighting 1         14 fittings   840 W  37% of breaker  41.7 m  1.99%
  B1 DB car park circulation lighting 3        16 fittings   640 W  28% of breaker  47.7 m  1.73%
0 over 3 % or 80 % of the breaker

Lighting load by board: B1 DB car park 3.2 kW, Level 1 DB east 1.4 kW, Level 2 DB east 1.4 kW, Level 3 DB east 1.4 kW …
```

The tree is whole except for one circuit: a 63 A sub-main from the main switchboard to the main switchboard. Nothing is wrong with the drawing; the circuit is simply in a schedule where it doesn't belong, and a cable and breaker would be priced for it. It's a bug in the build step, and a common one in IfcOpenShell scripts. The step meant to give every board but the main switchboard a sub-main, and excluded the main switchboard with Python's `is`. Two lookups of the same IFC entity can come back as two Python objects, which `is` tells apart; `==` compares the entities, and is the test to use. `ELE-05` removes the circuit, and the check on it reads `143 circuits on 25 boards; 0 problems`.

The voltage drops are all within 3 %. The longest is the car park's circulation lighting, 55 m from its board, at 2.0 %: the run is estimated, as in Chapter 77, so it's the circuit the engineer calculates properly first.

## Does every room have what it needs?

[`checks/rooms.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-ele/checks/rooms.py) reads the architect's rooms and puts each device in the room it stands in, then asks what each room is missing:

- a light fitting in every room, except the shops, which are let as shells, and the parking bays, which are part of the car park;
- a socket in every apartment room but the hall;
- a smoke alarm in every bedroom and apartment hall: the Baden-Württemberg building code, LBO § 15 (7), asks for them in rooms people sleep in and the corridors that lead from them;
- an emergency luminaire in every circulation space and plant room;

and the other way round, any device that stands in no room at all.

```bash
python rooms.py ../ELE-04-coordinated.ifc ../../harbour/ARC-31-basement-and-hall.ifc
```

```text
97 rooms checked
Without an emergency luminaire: 3
  U1.04 Water and sprinkler valves
  U1.05 District heating substation
  U1.06 Electrical room
```

The car park's emergency lighting stops at the doors of the three plant rooms off it. Someone working on the sprinkler valves, the substation or the switchboard when the power fails has to see to make the plant safe and get out, so each gets an emergency luminaire, on the car park board's second emergency circuit.

Run on the next issue against the architect's next, the check found the other kind of mistake. The riser shaft took floor from apartments 04.05 and 05.05 ([Chapter 75.1](../75-hvac/1-construction-issue.md#the-shaft-and-the-issue-after-it)), and the step that moved devices out of it had looked for each device's room within 0.6 m. A socket on the living room's north wall was further than that from what was left of the room, so it found none, and was moved only clear of the risers, not out of the shaft:

```text
In no room: 2
  Level 4 socket at (17.28, 16.41)
  Level 5 socket at (17.28, 16.41)
```

A device in no room is almost always in a wall, a shaft, or a room that has changed shape since it was placed. With the search widened to 2 m, both sockets land on the shaft's south wall, inside the living room, and on `ELE-05`:

```bash
python rooms.py ../ELE-05-riser-shaft.ifc ../../harbour/ARC-32-riser-shaft.ifc
```

```text
97 rooms checked
Every room has what it needs
```

## Check your results

| Check | Expected |
| --- | --- |
| `--compare` | `ELE-05-riser-shaft` matches |
| `distribution.py` on ELE-04 | 144 circuits, 1 problem: the main switchboard's sub-main to itself |
| `distribution.py` on ELE-05 | 143 circuits on 25 boards, 0 problems; 0 circuits over 3 % or 80 % |
| `rooms.py` on ELE-04 with ARC-31 | 3 plant rooms without an emergency luminaire |
| `rooms.py` on ELE-05 with ARC-32 | Every room has what it needs |
| `RHQ-shaft-clash-sets.json` | 0 clashes |
| Services IDS ([Chapter 98](../../part-15-running-bim-in-a-practice/98-bim-execution-plan.md)) | All pass |

## Common problems

**`distribution.py` reports a board fed by two sub-mains.**
: Two circuits list the same board as a member. Either one is a duplicate, or a board is fed from two directions, as a changeover board is; then it's a design decision to record, not a mistake.

**`rooms.py` reports a device in no room near a room's edge.**
: It allows 0.3 m beyond each room's outline, for devices on walls. A device further out is in the wall's thickness or beyond: look at it in the plan.

**`rooms.py` checks rooms you didn't expect.**
: It reads rooms by their long names, *Bedroom*, *Hall*, *Corridor*. A room named differently in the architecture model is checked against the rules for its name, or not at all.

## Checkpoint

`project/harbour-ele/ELE-05-riser-shaft.ifc`: the electrical model complete, a whole tree from the main switchboard, every room with what it needs, coordinated with `ARC-32`, `MEC-06` and `PLU-06`.

## Next

[Chapter 77.2](2-drawing-sets.md) draws all six construction models: the construction drawing sets.

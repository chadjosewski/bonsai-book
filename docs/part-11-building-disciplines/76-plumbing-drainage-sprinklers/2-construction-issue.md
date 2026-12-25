---
shots:
- id: 76-21
  file: ../images/76-21-sprinklers-b1-construction.svg
  kind: diagram
  status: manual
  note: project/tools/scripts/plan_figure.py --xlim -1 49 --ylim -1 33 --z -1.2 0.0, PLU-06-car-park-sprinklers.ifc over ARC-32, B1
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [107 · Sprinklers and the plumbing construction issue](../../v1-5-part-13/107.md).

# 76.2 The plumbing construction issue

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-17.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Chapter 76 ended its sprinkler check with a requirement: the car park's layout was a principle, not a design, and the construction issue had to bring one to the rules. The plumbing engineer's construction issue is complete in every other way: 72 sanitary fixtures where `PLU-03` had 24, stacks from every apartment down to a collector in the basement, the water room, the shops' sprinklers and the rainwater from both roofs. The requirement is the one thing it didn't do. This chapter runs Chapter 76's three checks on the whole model, finds that, and follows what fixing it does to three other disciplines.

## What the construction issue adds

The issues after Chapter 76 are build steps in `project/harbour-plu/build/`:

| Issue | What it is |
| --- | --- |
| `PLU-04-complete` | Every apartment's bathroom and kitchen with its stacks to a collector under the basement's soffit and the sewer; the water room; the shops' sprinklers; rainwater from both roofs to the attenuation tank ([`s04_complete.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-plu/build/s04_complete.py)) |
| `PLU-05-coordinated` | The stacks moved to clear corners, and the rest of [Chapter 68](../../part-10-coordination-in-practice/68-clash-detection-rules.md#the-construction-issue-175-clashes-then-none)'s clashes answered ([`s05_coordinated.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-plu/build/s05_coordinated.py)) |
| `PLU-06-car-park-sprinklers` | The car park's sprinklers to the rules, and everything that moves for them ([`s06_car_park_sprinklers.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-plu/build/s06_car_park_sprinklers.py)) |

The checks are in `project/harbour-plu/checks/`, one script each, for any issue of the model.

## The sprinklers, again

[`coverage.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-plu/checks/coverage.py) is Chapter 76's coverage check, reading the heads in the basement and the raft from the structural model:

```bash
cd project/harbour-plu/checks
python coverage.py ../PLU-05-coordinated.ifc ../../harbour-str/STR-02-analysis.ifc
```

```text
47 heads in 4 rows of up to 13
car park 48.0 x 32.0 m
spacing along x: 3.60 to 3.60 m; to the walls 1.80 and 3.00 m
  end: 3.0 m to the wall, more than 2.0 m
spacing along y: 3.60 to 8.40 m; to the walls 10.20 and 6.20 m
  gap 13.8 to 22.2: 8.4 m, more than 4.0 m
  start: 10.2 m to the wall, more than 2.0 m
  end: 6.2 m to the wall, more than 2.0 m
30.2 m² per head at the widest spacing, limit 12.0 m²
```

It's the same layout Chapter 76 found, less the five heads the coordination pass took out of the cores. Two construction issues later, the BCF topic is still open. Nobody decided to leave it; the engineer's construction issue was built from the rooms and the furniture, and the car park's sprinklers were already there. A requirement written in one issue's review is only met if someone checks for it in the next, which is what a script you can run on any issue is for.

`PLU-06` lays the car park out again. Fourteen columns by ten rows over the whole basement, 3.43 × 3.20 m apart and half a spacing from each wall, give 11.0 m² per head; none go in the two cores. Three cross mains along y feed a branch line along each row, between head columns and clear of the column grid, from a header along the south wall that starts at the sprinkler valve set:

```text
128 heads in 10 rows of up to 14
car park 48.0 x 32.0 m
spacing along x: 3.42 to 3.43 m; to the walls 1.71 and 1.71 m
spacing along y: 3.20 to 3.20 m; to the walls 1.60 and 1.60 m
11.0 m² per head at the widest spacing, limit 12.0 m²
```

![The car park's sprinklers in PLU-06: 128 heads in ten rows over the whole basement, none in the two cores, on branch lines from three cross mains and a header along the south wall](../images/76-21-sprinklers-b1-construction.svg)

## What a new layer of pipework moves

The first layout covered two bands; the new one covers the whole ceiling, at the height every other service in the basement was coordinated to keep clear of. Building it, and running the clash sets on it with the other disciplines' latest issues, found what was in the way:

| What | Whose | What changed |
| --- | --- | --- |
| The soil collector, under the new mains | Plumbing | The mains and header run 180 mm above the branches, over it |
| Building A's rainwater pipes, sloping down through every row | Plumbing | At high level under the soffit, falling 1:100 over the water mains, dropping short of the car park's extract duct |
| Building B's rainwater, diagonally across the basement | Plumbing | Round the basement in the ground, east of the ramps |
| Two kitchen stacks' connections, under a row | Plumbing | At 1:100 to just short of the collector, then a drop into it |
| The heating mains from the substation, diagonally across the car park at the sprinklers' height | Mechanical | Square to the grid, above the sprinkler pipework, in `MEC-06` |
| The cable ladder along grid x 12, on a column of heads | Electrical | Moved to x 13.7, between two columns, in `ELE-05` |

Three of those were diagonals: pipes drawn from where they start straight to where they end, which nobody would install, and which a sparse layout let through. The heating mains and the ladder are other consultants' elements, so their steps follow `PLU-06`; with them, the six clash sets of Chapter 68 on the latest issues, `clash/RHQ-shaft-clash-sets.json`, find nothing.

## The falls

Chapter 76's falls check read each branch's fall from its ports. The construction issue's stacks, connections, collectors and rainwater pipes are straight segments without ports, so [`falls.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-plu/checks/falls.py) takes each one's two ends from its placement and length instead, for the soil and waste and the rainwater systems:

```bash
python falls.py ../PLU-05-coordinated.ifc
```

```text
Rainwater: Rainwater collector falls 0.00% over 41.2 m
46 sloping pipes, 1 with less than 1%
```

The rainwater collector, 41 m along the basement's north side to the tank, was drawn level. `PLU-06` makes it fall 1:100 from each end to the tank's inlet, and every new pipe falls at least as much:

```text
52 sloping pipes, 0 with less than 1%
```

## The stacks

[`stacks.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour-plu/checks/stacks.py) is Chapter 76's stack check for the apartments. Their stacks have no ports either, so it goes by the engineer's naming: stack 01 serves apartment 01 on both floors, 04.01 and 05.01, the soil stack its bathroom and the kitchen waste stack its sink:

```bash
python stacks.py ../PLU-06-car-park-sprinklers.ifc
```

```text
Stack                      Fixtures    ΣDU  Qww l/s
kitchen waste stack 01            2    1.6     0.63
soil stack 01                     6    6.2     1.24
…
soil stack 06                     6    6.2     1.24
All fixtures, to the sewer       72   76.8     4.38
```

Each stack carries two floors' worth, 1.24 l/s at most, which the engineer compares with the capacity of the stack's size and ventilation. The last line is the whole building to the sewer connection, the flow the connection is sized for.

## Check your results

| Check | Expected |
| --- | --- |
| `--compare` | `PLU-06-car-park-sprinklers` matches |
| `coverage.py` on PLU-05 | 47 heads; gaps of 8.4 m and up to 10.2 m from a wall |
| `coverage.py` on PLU-06 | 128 heads, 11.0 m² each, 1.71 and 1.60 m from the walls |
| `falls.py` | PLU-05: the rainwater collector level; PLU-06: 52 sloping pipes, none under 1 % |
| `stacks.py` on PLU-06 | 1.24 l/s per soil stack; 76.8 DU, 4.38 l/s to the sewer |
| `RHQ-shaft-clash-sets.json` | 0 clashes |

## Common problems

**`falls.py` lists a pipe at exactly 1.00 %.**
: Floating point: a fall of 1:100 computed from coordinates can come out a hair under. The script allows for it; a check you write yourself should too.

**`stacks.py` counts no fixtures for a stack.**
: The fixtures are named by apartment, `04.01 WC`. A fixture renamed, or in an apartment numbered differently, isn't counted. Ports would make the check independent of names; these stacks don't have them.

**A clash set still reports the sprinklers against the heating mains.**
: It points at `MEC-05` or `ELE-04`. The heating mains and the ladder moved in `MEC-06` and `ELE-05`; point the set at the latest issues.

## Checkpoint

`project/harbour-plu/PLU-06-car-park-sprinklers.ifc`: the plumbing model complete, its car park sprinklers to the rules, every drain falling, with `MEC-06` and `ELE-05` coordinated to it.

## Next

[Chapter 77](../77-electrical/index.md) takes the electrical model from its patched state in Chapter 67 to circuits, containment, lighting and the roof's photovoltaics.

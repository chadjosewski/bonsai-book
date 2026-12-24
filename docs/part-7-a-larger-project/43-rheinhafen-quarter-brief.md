---
shots:
- id: 43-05
  file: images/43-bridge-choice.svg
  kind: diagram
  status: manual
- id: 43-06
  file: images/43-hall-concept.png
  kind: render
  status: manual
  note: Early concept illustration from project/visual/gpt-round2, generated with ChatGPT on 5 December 2026.
- id: 43-07
  file: images/43-bridge-agreed.svg
  kind: diagram
  status: manual
- id: 43-01
  file: images/43-01-site-plan.svg
  kind: diagram
  status: manual
- id: 43-02
  file: images/43-02-section.svg
  kind: diagram
  status: manual
- id: 43-03
  file: images/43-03-model-from-south-west.png
  kind: ui
  size: [1300, 970]
  status: manual
- id: 43-04
  file: images/43-04-model-growth.svg
  kind: diagram
  status: manual
  note: project/harbour/checks/growth.py
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [52 · The Rheinhafen Quarter brief](../v1-5-part-07/052.md).

# 43. The Rheinhafen Quarter brief

--8<-- "tested-on.md"

The Foundations tier taught Bonsai on a small building that one person models in an afternoon. The rest of the book works on a project several firms would share: two buildings, a basement, a bridge, six discipline models and a deadline. This chapter introduces that project, the **Rheinhafen Quarter**, so that later chapters can say "the east core" or "the transfer beams" and you know what they mean. By the end you'll know what's on the site, how the models are split and named, which standards they follow, and where each part of the project comes up in the book.

Before opening the site plan, trace two copies of the section below. The exercise works on paper. If you already have an agreed scheme, [go to the project brief](#the-project-in-one-paragraph).

## Where does the bridge land?

The client wants a market in a 1928 warehouse, a café and a bridge from the offices next door. A timber floor runs the whole length of the warehouse at +4.20 m. The first proposal keeps it all. From a stall downstairs you can see joists, but none of the daylight from upstairs.

![Eight existing bays and the incoming bridge, before the design team chooses a demolition line](images/43-bridge-choice.svg){ width="900" }

![Early concept of the market with daylight reaching the stalls from high windows](images/43-hall-concept.png){ width="650" }

*Concept illustration, ChatGPT image generation, second round, 5 December 2026. The design team had yet to decide how much floor to keep.*

The image suggests opening the roof space to the market. Walk across the bridge from the offices at +4.50 m. **What will you stand on when you open the door?**

1. Keep two western bays on one copy and three on the other. Each bay is 4 m. Mark the landing, a table and the head of the stair.
2. Draw the sightline from a stall under the last bay you kept. Which option brings more of the roof into view? Which leaves more room for a queue?
3. Write down your choice and the evidence that could change it. Keep the other sketch for [the options study](../part-10-coordination-in-practice/73-design-options-and-studies.md).

### AI as a design partner

Ask a colleague or an assistant to challenge the sketch. Share only material the project allows. Working alone, argue first for the stallholder who wants more daylight and then for the café manager who needs to keep the landing clear.

> Make the strongest case for the other gallery depth. Which dimensions are missing? What could I draw or measure that would make you change your recommendation?

A picture can suggest a better use for a building. It cannot tell you how much of the 1928 floor survives. Choose a dimension and mark the evidence for it before reading on.

??? success "Compare the architects’ decision"
    The team kept the three western bays, 12 m, leaving 20 m open to the roof. The bridge drops 0.30 m over 9 m, a fall of 1 in 30 measured east. Looking west, the stair belongs on the north wall to your right and the glazed lift on the south side to your left. Check the concept against these facts. Keep the quality of light you like and flag positions the plan contradicts.

    ![Agreed section with the bridge entering the western gallery](images/43-bridge-agreed.svg){ width="900" }

    The operator now asks whether a guest can reach the café after the market closes. Mark the first door you would need to ask about. Keep the question open until you know which doors the operator locks.

## Why a second project

The KMU building from the Foundations tier is deliberately small: one building, four storeys, one consultant. That keeps the first chapters short, but it hides the problems that take up most of a BIM coordinator's week:

| A larger project needs | KMU can't show it, because | In the Rheinhafen Quarter |
| --- | --- | --- |
| Several buildings on one site | It's one building | A new block, a kept warehouse and a bridge between them |
| Existing fabric and phasing | It's all new | A 1928 warehouse, partly demolished and refurbished |
| Work below ground | It sits on a slab | A basement car park that runs out under the yard |
| A real façade system | It has punched windows | A curtain wall that turns two corners |
| Several consultants | One services model | Structure, mechanical, plumbing, electrical and site, each from a different firm |
| Performance at scale | About 40 elements | 15,000 to 30,000 elements federated at tender stage |
| Mistakes to find | It's clean | Planted problems for the coordination chapters to catch |

The project is fictional. The client, the firms and the numbers are invented, and the coordinates are illustrative, not survey data. Everything else is designed to behave like a real job.

## The project in one paragraph

A developer has bought a plot on the old quay of Karlsruhe's Rheinhafen, the city's Rhine port. On it stand a two-storey brick warehouse from 1928 and a later lean-to shed. The scheme keeps the warehouse and refurbishes it as a market hall with a café, demolishes the shed, and builds a six-storey mixed-use block beside it: shops on the ground floor, offices on three floors and apartments on the top two, over a basement car park. A glazed bridge at level 1 joins the two buildings.

## The site

The plot is on the south quay of the Südbecken, a real basin of Karlsruhe's Rheinhafen; the buildings on it, the scheme and the people are invented. It's 98 × 46 m, with the street, Hafenstraße, to the south and the quay to the north. Street level is the project's ±0.00, at 107.50 m above sea level (NHN, the German height datum), and the ground falls 0.80 m towards the quay.

![Figure 43-01 · The site: Building A with its grid and cores, the basement under the yard, the warehouse with its kept gallery, and the bridge between them](images/43-01-site-plan.svg){ width="900" }

A few decisions on the site plan come up again and again:

- **One building line.** Building A's south face (grid A) and the warehouse's south wall stand on the same line, 3.0 m back from the street.
- **Project north isn't true north.** The grid lines 1–7 run 2.3° east of the map's north, square to the quay wall, and 1.80° east of true north. The model is drawn square to the grid, and the georeferencing carries the rotation ([Chapter 12](../part-2-project-setup/12-georeferencing.md) explains how). Drawings show both arrows.
- **The origin is a grid intersection.** The project origin is A/1, the south-west corner of Building A's grid, at 451 560 E, 5 429 027.5 N in ETRS89 / UTM zone 32N (`EPSG:25832`), the same coordinate system as KMU. Every discipline model uses the same origin, which is what lets them line up without moving anything.
- **The basement is bigger than the building.** It runs 15.2 m north of Building A under the yard, so the yard's paving sits on a podium slab.

## The buildings

### Building A: the new block

| | |
| --- | --- |
| Footprint | 48.0 × 16.8 m |
| Grid | 1–7 at 8.0 m along the street, from the west; A–D across it at 6.0, 4.8 and 6.0 m, A on the street side. Bay B–C is the corridor |
| Storeys | Basement B1, ground floor, levels 1–5, roof |
| Cores | Two, at grid 2 (offices) and grid 6 (apartments, up to the roof), each with a dog-leg stair and a lift, in the bay north of the corridor |
| Structure | Concrete flat slabs on 400 × 400 mm columns; the cores provide stability |

![Figure 43-02 · Building A's storeys and uses, beside the warehouse and the bridge. The vertical scale is doubled for legibility](images/43-02-section.svg){ width="900" }

| Storey | Floor level | Floor to floor | Use |
| --- | --- | --- | --- |
| B1 | −3.40 | 3.40 | Car park (21 spaces), plant, bike store, stores |
| Ground floor | ±0.00 | 4.50 | Three shops, entrance lobbies for the offices and apartments, refuse store |
| Level 1 | +4.50 | 3.40 | Offices; the bridge to the warehouse |
| Level 2 | +7.90 | 3.40 | Offices |
| Level 3 | +11.30 | 3.40 | Offices |
| Level 4 | +14.70 | 3.40 | Apartments |
| Level 5 | +18.10 | 3.40 | Apartments |
| Roof | +21.50 | | Green roof, plant enclosure, photovoltaic array |

Two features of Building A exist mainly because the later chapters need them:

- **The double shop.** The middle shop on the ground floor spans bays 3–5 with no columns at 4/A and 4/B. The columns above stand on two transfer beams at level 1, 600 × 900 mm, along grids A and B. That gives the structure and clash chapters something heavy to route ducts around.
- **The curtain wall turns the corners.** From the ground floor to level 3, the south façade is a unitised curtain wall on a 1.35 m module, and it returns along the east and west façades to grid B with a glazed corner. Bonsai 0.9 has no tool for a corner like that, which is where Part 12's running example starts.

### Building B: the warehouse

The 1928 warehouse stands 9 m east of Building A. It measures 32 × 14 m. Each steel window has a round brick head. The walls are 510 mm thick on the ground floor and 380 mm above. Keep the brick visible from the market, including the reveals. Follow one [original arch](45-survey-site-levels-existing-warehouse.md#the-windows) through to its replacement in [Chapter 46](46-phasing.md#what-changes-at-the-bridge).

The original loading bays face one another across the hall at x = 83 m. Keep both shallow brick arches. Replace the timber leaves with matching black steel and glass entrances, one from Hafenstraße on the south and one from the quay on the north. Keep the route between them clear when laying out stalls.

The café occupies the western three bays of the original timber floor at +4.20 m. The remaining five bays open to the new steel roof, with eaves at +8.40 and ridge at +11.40 m. The roof is dark brown standing-seam steel outside, with its timber deck visible from the hall. Seven steel ties cross the hall under the rafters. The steel inside is black. The roof, two cross walls, shed, ground slab and old steel windows come out. At the west gable one upper window gives way to the bridge. Keep the brickwork at the other 35 window openings and both loading arches.

### The bridge

Two dark brown Warren trusses carry the glazed bridge across the 9 m gap. Mark the centre of the east corridor in Building A at (48.00, 8.40) and the middle of the west gable in B at (57.00, 7.00). The route shifts 1.40 m south. Its 9.108 m plan length carries a 300 mm fall. Draw the 3.00 m deck ends parallel to the walls. Centre a 2.20 × 2.60 m glazed pair at each end and check both jambs against the steel.

Look back into the hall. The stair runs down the north wall on two steel stringers. A handrail, a steel balustrade and the gallery guard protect the open edges. The glazed eight-person lift serves the gallery from the south side. Allow a 630 kg load, a clear car 1.10 m wide by 1.40 m deep and a 900 mm west-facing opening at each stop. In Building A, the east lift continues to both apartment floors and the roof.

![Figure 43-03 · Building A's architecture model, ARC-07, from the south-west. The basement shows above ground because the site model, with the terrain, comes later](images/43-03-model-from-south-west.png){ width="800" }

## The disciplines and their models

Each discipline is its own IFC file, from its own firm, and in the book, its own Git repository ([Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md)). They all share the coordinate system, the origin and the grid.

| Code | Model | Firm in the story | Contents |
| --- | --- | --- | --- |
| `ARC` | Architecture | KMU Architekten | Both buildings, the bridge's enclosure, spaces, finishes, furniture |
| `STR` | Structure | Statik Rhein GmbH | Load-bearing elements, the analysis model, steel connections |
| `MEC` | Mechanical | Haustechnik Süd | Ventilation, heating and cooling |
| `PLU` | Plumbing | Haustechnik Süd | Water, drainage, rainwater, sprinklers |
| `ELE` | Electrical | Elektroplan KA | Power, lighting, containment, photovoltaics |
| `SIT` | Site | Vermessung Weber | Survey, terrain, existing trees, external works |

KMU Architekten, the office from the Foundations tier, is the lead designer. That's you.

### File names

The models are named with an ISO 19650-style pattern: `RHQ-<originator>-<volume>-<level>-M3-<discipline>-<number>.ifc`. For example:

| Part | Meaning | Example |
| --- | --- | --- |
| `RHQ` | Project | Rheinhafen Quarter |
| `KMU` | Originator, the firm that made it | KMU Architekten (`SRG`, `HTS`, `EPK` and `VMW` for the others) |
| `A` | Volume: which building | Building A (`B` for the warehouse, `ZZ` for all) |
| `ZZ` | Level: which storey | All storeys |
| `M3` | Type of information | A 3D model |
| `ARC` | Discipline | Architecture |
| `0001` | Number | The first such file |

So `RHQ-KMU-A-ZZ-M3-ARC-0001.ifc` is the whole of Building A's architecture. The codes look heavy for a two-building project, but they're what lets a common data environment, or a script, sort hundreds of files without opening them. Chapter 50 sets them up as part of the office standard. The working checkpoints in this book use shorter names, such as `ARC-05-envelope.ifc`, so you can see where you are in the chain.

## Phases, stages and standards

| Topic | Choice | Comes up in |
| --- | --- | --- |
| Phases | Existing, Demolition, New, in a `KMU_Phase` property, drawn with the office's phase styles | Chapters 46 and 62 |
| Design stages | **Design** and **Tender** (HOAI stages 3 and 6, the German fee scale's design and tender stages). The tender model adds curtain-wall panels, services fittings and final finishes | Throughout Parts 8–10 |
| Revisions | Git tags: `design-issue-1`, `design-issue-2`, `tender-issue-1` | Chapters 71 and 72 |
| Schema | IFC4 Add2 TC1, Design Transfer View | Chapter 44 |
| Units | Metres in the model, millimetres on drawings | Chapter 44 |
| Classification | Uniclass 2015 for elements and spaces, DIN 276 for costs, DIN 277 for areas | Chapters 53 and 56 |
| Information requirements | One IDS file per stage: `RHQ-EIR-design.ids` and `RHQ-EIR-tender.ids` | Chapter 55 |
| Drawings | The KMU office stylesheet from the Foundations tier, extended for phases and scales | Part 9 |
| Naming | Types `<code>-<descriptor>`, as in the Foundations tier (`EW-385`); occurrences numbered by storey and grid | Chapter 50 |

HOAI and DIN are German, because the project is in Germany. Where your country does it differently, the chapters say what changes; the Bonsai side is the same.

### The types

Building A's types follow the Foundations tier's naming: a code for the kind of element, then its size. A few of them:

| Type | What it is | Build-up, outside to inside (mm) |
| --- | --- | --- |
| `EW-385` | External wall | Render 10, mineral wool 160, concrete 200, gypsum plaster 15 |
| `CW-250` | Core wall | Concrete 250 |
| `BW-300` | Basement wall | Waterproof concrete 300 |
| `IW-100` | Partition | Metal studs and gypsum board, 100 |
| `SL-250` | Floor slab | Concrete 250 |
| `CO-400` | Column | Concrete 400 × 400 |
| `TB-600x900` | Transfer beam | Concrete 600 × 900 |
| `CWP-1350` | Curtain-wall panel | One 1350 mm module |
| `D-EX-360-315` | Original boarded loading pair | 3600 × 3150, spring 2620 |
| `D-360-315` | Market entrance with sidelights and divided fanlight | 3600 × 3150, central pair 2000 |
| `W-135-200` | Office window | 1350 × 2000, sill 900 |

The full list is in the brief, and [Chapter 44](44-multi-building-project-setup.md) shows how they get into the project.

## How big it is

At the tender stage the six models together hold between 15,000 and 30,000 elements, about 22,400 by the brief's targets:

| Model | Design stage | Tender stage |
| --- | --- | --- |
| Architecture, with furniture and curtain-wall panels | 3,500 | 9,000 |
| Structure | 900 | 1,600 |
| Mechanical | 1,200 | 4,500 |
| Plumbing | 900 | 3,500 |
| Electrical | 1,000 | 3,500 |
| Site | 150 | 300 |
| **Total** | **about 7,700** | **about 22,400** |

That's still a mid-sized project, but it's well past the point where a careless setting makes Bonsai slow, and where you need groups, filters and federation to see anything at all.

## Planted problems

A project with no mistakes teaches nothing about coordination. The models contain six on purpose, each left for the chapter that finds it:

| Problem | Found in |
| --- | --- |
| A shop's supply duct, under level 1, runs through a transfer beam | Clash detection (Chapter 68) |
| The sprinkler mains hang 60 mm below the car park's clear height | Clash detection, with clearance (Chapter 68) |
| The plumbing model is 0.5 m out in height: the wrong datum | Federation (Chapter 66) |
| The electrical model has proxies, duplicated types and shared property sets, as from a careless export | Patching consultants' models (Chapter 67) |
| Most doors have no fire rating | Information requirements (Chapter 55) |
| Two apartments are larger than the brief allows | Area measurement (Chapter 56) |

If you'd rather find them yourself, skip this table and come back to it after the chapter.

## How the models are made

None of the Rheinhafen Quarter was drawn by hand. Every model is built by script from one shared set of definitions (the grid, the levels, the types and the sizes in this chapter), using the same IfcOpenShell API that Bonsai's own tools call. Two things follow from that:

- **The models are real Bonsai models.** Walls have material layer set usages and axes, columns have profile set usages, openings fill with doors and windows, so you can select, edit and extend everything with the tools the chapters teach.
- **They can be rebuilt.** When Bonsai releases a new version, the scripts run again and the book checks the results against the brief, so the models and the text don't drift apart.

The chapters then show how a person would make each part in Bonsai. You can follow along and model it yourself, or open the checkpoint at the start of a chapter and work from there.

The architecture model is built in steps, and each step is a checkpoint:

| Checkpoint | Contents | Made in chapter |
| --- | --- | --- |
| `ARC-01-setup.ifc` | Project, georeferencing, both buildings, storeys, grid and types | 44 |
| `ARC-02-basement.ifc` | Basement walls, raft, podium, columns and the car park's ramps | 48, from ARC-01 |
| `ARC-03-frame.ifc` | Columns, slabs and transfer beams | A build step of its own, from ARC-02 |
| `ARC-04-cores.ifc` | Core walls, lift shafts, stairs and slab openings | 49, from ARC-03 |
| `ARC-05-envelope.ifc` | External walls and the curtain wall | A build step of its own |
| `ARC-06-openings.ifc` | Windows and doors | A build step of its own |
| `ARC-07-interiors.ifc` | Partitions, spaces, balconies and railings | 47, from ARC-06 |
| `ARC-08-warehouse-existing.ifc` | The warehouse and its shed as the survey found them | 45, from ARC-07 |
| `ARC-09-warehouse-phases.ifc` | The warehouse in three phases: existing, demolished and new | 46, from ARC-08 |
| `ARC-10-numbered.ifc` to `ARC-17-issue.ifc` | Part 8: marks, the manufacturer's cycle stands, property sets, classification, tenancies, the fire ratings fixed, areas measured, and the design issue | 50 to 57 |

So the files go in build order, and the chapters in teaching order: Chapter 47 goes back to `ARC-06`, and Chapters 45 and 46 come after it in the chain. Each chapter opens with the file to open and the one it ends with. Whatever you've built by hand, Part 8 starts from the supplied `ARC-09-warehouse-phases.ifc`.

The surveyor's site model, `SIT-01-survey.ifc`, and the survey's points file come with them.

How the architecture model grows across its 33 checkpoints, counted by [`checks/growth.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/checks/growth.py), shows the shape of the work ahead:

![Diagram 43-04 · The architecture model, checkpoint by checkpoint: the design's main geometry is in by ARC-09; ARC-10 to ARC-17 add data, not elements; the drawings' annotation arrives from ARC-18; ARC-29 to ARC-33 add the construction stage's walls, doors and spaces; the file grows from 3.1 to 5.0 MB after ARC-09](images/43-04-model-growth.svg)

The design's main geometry is in by ARC-09, Part 7: 172 walls, 421 columns, beams and members, 184 curtain-wall panels and 223 doors and windows. Part 8, ARC-10 to ARC-17, adds almost no elements and almost nothing to the file's size, but it's the part that makes the model useful to anyone else: marks, properties, classification, requirements, areas. Part 9's drawings bring nearly 600 annotations, and Part 12's costs and programme add another 0.7 MB. ARC-29 to ARC-33 then work the model up for construction, with more walls, doors and spaces. Most of a model's value is in data that doesn't show in a 3D view.

!!! note "What comes later"
    The bridge is in the architecture from ARC-09 ([Chapter 46](46-phasing.md)): its floor, roof, glazing and the steel that carries them. The consultants' models, structure and services, arrive with Part 10, which coordinates them; the structure model carries the bridge's steel as well, as the engineer's. The checkpoints are published with the book's example files.

## Common problems

**The model opens but the view is empty.**
: The project is georeferenced and its origin is A/1, so the buildings sit near Blender's origin. If you opened a consultant's model on its own and see nothing, it may be the plumbing model with its planted datum error, or a file exported in map coordinates. Press ++home++ in the Viewport to frame everything, then see Chapter 66.

**Bonsai is slow with every model loaded.**
: That's expected at this size, and it's what Part 10 deals with. Until then, open only the model you need, and link the others ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md)) instead of opening them.

**The north arrow on a drawing looks wrong.**
: Drawings are square to the grid, which is 2.3° off the map's north and 1.80° off true north. Check which north the arrow is meant to show.

## Next

[Chapter 44](44-multi-building-project-setup.md) sets up the project in Bonsai: one file holding two buildings and their storeys, the georeferencing, the grid, and the office template that the rest of the work starts from.

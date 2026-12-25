---
shots:
- id: 84-01
  file: images/84-01-glazed-corners.svg
  kind: diagram
  status: manual
  note: project/tools/scripts/corner_figure.py, on ARC-28-sustainability.ifc
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [134 · Designing a corner curtain-wall tool](../v1-5-part-17/134.md).

# 84. The missing tool: a curtain wall that turns a corner

--8<-- "tested-on.md"

Building A's south front is a glass curtain wall on a 1.35 m module. On the ground floor and Levels 1 to 3 it runs the 48 m of the south façade, turns both corners without a post and runs back along the east and west sides to grid B. In IFC each storey of it is one `IfcCurtainWall` made of 93 parts: 49 mullions and transoms, and 44 panes of glass. The ground floor has 18 more, for its six entrances. The four storeys come to 390 parts, every one of which has to be in the right place, of the right type and joined properly at the corners.

Bonsai 0.9 has no tool for this. Its source mentions curtain walls only in the Plate Tool's description and in an example label for drawings. This chapter looks at what that costs, and writes down what a tool would have to do. The rest of Part 13 builds that tool, step by step: as code in [Chapter 85](85-geometry-from-code.md), as a Bonsai tool with a panel in [Chapter 86](86-operators-panels-properties.md), as an extension anyone can install in [Chapter 87](87-packaging-an-extension.md), as a tool an AI agent can use in [Chapter 88](88-mcp-server.md), tested on every change in [Chapter 90](90-validation-in-ci.md), and offered upstream in [Chapter 92](92-contributing-upstream.md).

## Concepts

### What a curtain wall is in IFC

| Element | Class | Predefined type | Its shape |
| --- | --- | --- | --- |
| The whole wall, one per storey | `IfcCurtainWall` | — | None of its own: it's the sum of its parts |
| Mullions (upright) and transoms (horizontal) | `IfcMember` | `MULLION` for both | A profile from its type, extruded along its axis |
| Glass | `IfcPlate` | `CURTAIN_PANEL` | An outline, extruded through its type's layer set |

`IfcMemberTypeEnum` has no `TRANSOM`, in IFC4 or IFC4X3. A transom is a `MULLION` laid horizontally, and its name or its direction says which it is. Typing one `TRANSOM` doesn't fail: IfcOpenShell quietly makes it `USERDEFINED`, with `TRANSOM` as its object type. Here that's hidden, because a part whose type defines its predefined type shouldn't repeat it: assigning the type clears both values on the part, and the part is a `MULLION` because its type is. On an untyped member it would stay `USERDEFINED`, which most schedules and checks then miss.

The parts are **aggregated** into the curtain wall, as a stair's flights and landings are into the stair ([Chapter 49](../part-7-a-larger-project/49-cores-lifts-vertical-circulation.md)). Select the wall and you select them all; schedule it and it's one line.

What makes a part *parametric* in Bonsai is how its shape is defined. A mullion whose shape is "this type's profile, extruded 3.28 m" can be retyped, resized or re-profiled, and every mullion of the type follows. Its material comes from the type's profile set, so quantity take-off, the carbon count of [Chapter 81](../part-12-construction-and-operation/81-sustainability-energy-carbon.md) and the drawings all know it's 60 × 200 mm aluminium. A mullion whose shape is "these 8 vertices and 12 triangles" is only a picture of one.

### A glazed corner

Where two runs meet without a post, one run's glass has to run through to the outer face and the other's has to stop against it, or the two panes overlap by the glass thickness. The transoms meet the same way. Which run goes through is a choice. On Building A it's the short returns, so the long south run keeps a regular setting-out.

Cut through Level 1's curtain wall at mid-height, by [`corner_figure.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/scripts/corner_figure.py), the two corners show it: each return's glass runs down to the south face, and the south run's glass stops against it. There's no post at either corner: the first mullion is about a metre along the south front.

![Diagram 84-01 · Level 1's curtain wall in plan at mid-height: at both corners the return's glass runs through to the outer face and the south run's glass stops against it; no corner post](images/84-01-glazed-corners.svg)

## The routes without a tool

### Model it in Blender, then classify it

The quickest route looks like this: model the parts as ordinary Blender meshes, then give each an IFC class with **Assign IFC Class** in *Object Information*. To see what that produces, take one mullion, a box 60 × 200 × 3,280 mm, and assign it `IfcMember`, `MULLION`. Tested in a new project, the result is:

| | What the mullion gets |
| --- | --- |
| Class | `IfcMember` |
| Body representation | `Tessellation`: an `IfcPolygonalFaceSet`, its vertices and faces |
| Type | None |
| Material | None |
| Property sets | None |
| Container | The active storey |

It's an `IfcMember` in name only. Nothing about it says it's a 60 × 200 profile, or aluminium, or a mullion of type `MU-60x200`. Assigning it a type afterwards links it to `MU-60x200`, but its shape is still its own mesh: change the type's profile and this mullion won't follow. Quantities come out of the mesh, which is fine for volumes and wrong for anything that asks for a profile's dimensions. Multiply that by 390 parts.

The route has its place: for a one-off object that has no parametric equivalent, a mesh with the right class and type is honest enough. For a curtain wall it gives up everything that makes it worth modelling in IFC.

### Place the parts with Bonsai's own tools

Bonsai's **Member Tool** and **Plate Tool** do make parametric parts: a member from its type's profile, a plate from its type's layers. Placed one by one, they give exactly the curtain wall this book's model contains. But one by one is the cost:

- **390 parts**, each placed, sized and named. **Array** repeats a part along a line, which helps with the mullions of a straight run but not with the make-up panels at the ends, which are a different width.
- **Every corner by hand**: which glass runs through, by exactly how much, and the transoms the same.
- **No memory of the rules.** If the module changes from 1.35 m to 1.5 m, or the returns are extended to grid C, nothing knows how the 390 parts were set out. It's all done again.

### What the model actually did

The Rheinhafen Quarter's curtain walls were made neither way. Build step 5, [`s05_envelope.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/build/s05_envelope.py), makes them in about a hundred lines of IfcOpenShell, with the same API calls the Member and Plate Tools make. That's the right idea. But those lines know about Building A: its grid, its module, its three runs, the names of its storeys. They can't make a curtain wall anywhere else. The tool has to be the same idea, made general.

### Survey what's there

Before writing a tool, count what it has to make. [`survey_curtain_walls.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/scripts/survey_curtain_walls.py) lists each curtain wall's parts by type and job, and checks every pair of them for shared volume:

*External Python · survey excerpt · existing architecture model in memory, read only*

```python
for wall in model.by_type("IfcCurtainWall"):
    parts = element.get_decomposition(wall)
    count = collections.Counter()
    for p in parts:
        t = element.get_type(p)
        job = "transom" if "transom" in p.Name else p.is_a()[3:].lower()
        count[f"{t.Name} {t.PredefinedType} ({job})"] += 1
    boxes = [box(p) for p in parts]
    overlaps = sum(1 for (a0, a1), (b0, b1) in itertools.combinations(boxes, 2)
                   if (np.minimum(a1, b1) - np.maximum(a0, b0) > 0.001).all())
```

`box()` is each part's bounding box in world coordinates, from `ifcopenshell.geom.create_shape`. Two boxes that share more than a millimetre each way count as an overlap. That's crude for sloping or curved parts, but exact for these, which are all boxes square to the grid. Run on `ARC-28-sustainability.ifc`, it takes a second and a half:

```text
Ground floor curtain wall south: 111 parts, 0 overlapping
    6 D-129-230 DOOR (door)
   44 GL-40 CURTAIN_PANEL (plate)
   43 MU-60x200 MULLION (member)
   18 MU-60x200 MULLION (transom)
Level 1 curtain wall south: 93 parts, 0 overlapping
   44 GL-40 CURTAIN_PANEL (plate)
   43 MU-60x200 MULLION (member)
    6 MU-60x200 MULLION (transom)
```

Levels 2 and 3 are the same as Level 1. Three things come out of it:

- **Two types and a module make a storey.** Every Level 1 part is one of two types. A tool needs only those two types, a glass line and a height.
- **The ground floor is different.** Build step 6 ([`s06_openings.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/build/s06_openings.py)) put each of the six entrances into one bay: a `D-129-230` door where the lower glass was, a transom at its head and the glass above kept as a fanlight. The bottom transom is cut into seven pieces around the doors. That's an edit to a curtain wall, not part of making one, so the tool leaves it out. The test below uses Level 1.
- **Nothing overlaps.** The corners already meet as [A glazed corner](#a-glazed-corner) describes. If the tool produces even one overlap on Level 1, it's wrong.

## What the tool has to do

Written down before any code, as a specification the tests will check:

**Input.**

- A **glass line**: an open polyline in plan, through the middle of the glass, with any number of corners. Every corner a right angle; the runs can face any direction.
- A **height** and a **bottom**, by default the storey's elevation.
- A **mullion type** with a rectangular profile, and a **glass type** with a layer set. Their sizes come from the types, never from numbers typed into the tool.
- A **module**, 1.35 m on Building A.

**Rules.**

- Panels are set out on the module from the outer face of each corner, with an equal **make-up panel** at each end of a run, no narrower than three quarters of a module.
- At a corner, no post: the **shorter** run's glass and transoms run through to the outer face, and the longer run's stop against them. A tie goes to the run that leaves the corner.
- A run's **free end** gets an end mullion.
- A bottom and a top transom on every run; glass and mullions between them.

**Output.**

- One `IfcCurtainWall` in the storey, its parts aggregated into it, marked external (`Pset_CurtainWallCommon.IsExternal`).
- Every part typed, with its material from its type, its shape from its profile or layers, and Bonsai's parametric engine recorded on it, as if the Member and Plate Tools had made it.
- No two parts sharing any volume.

**Refusals.** A corner that isn't square, a run too short for one and a half modules, or a wall too low for its transoms: say so clearly and make nothing.

**The test that matters.** Given Level 1's glass line, its height and its two types, the tool must rebuild Level 1's south curtain wall **exactly** as build step 5 made it: the same 93 parts, each in the same box to the tenth of a millimetre. If it can do that, it's at least as good as the hand-written script, and it can do the same for any other building.

!!! note "What the tool won't do, yet"
    Corners that aren't square, curved runs, spandrel panels, doors in the curtain wall and intermediate transoms are all real needs, and each is a small extension once the basic tool exists. They're left out on purpose: a tool that does one thing exactly is easier to test, review and offer upstream than one that does five things roughly.

## Common problems

**The survey prints `None` for a type.** The part has no type: it was made as a mesh and classed afterwards, as in [the first route](#model-it-in-blender-then-classify-it). Assign it one with **Assign Type**, or remake it from a type.

**A transom shows as `USERDEFINED`.** Something typed it `TRANSOM`, which isn't in the enumeration, and it has no type to take its kind from. Give it the mullion type, or set its predefined type to `MULLION` and clear its object type.

**The survey finds overlaps at a corner.** Both runs' glass runs through to the outer face. Only one run's glass and transoms should go through; the other's stop against them, as the rules below say.

**A curtain wall has no parts.** Its parts were placed in the storey but never aggregated. Select them, then the wall last, and use **Assign Aggregate** in *Object Information*.

## Checkpoint

You've counted Building A's curtain walls (111 parts on the ground floor, 93 on each floor above, none overlapping) and written down, as testable rules, what a tool must do to make the 93. The model hasn't changed.

## Check your work

Run `survey_curtain_walls.py` on your own model and compare it with the output above. Then check the specification: every rule should be testable by a script that looks only at the IFC it produces. If you find one that isn't, rewrite it until it is.

## Next

[Chapter 85](85-geometry-from-code.md) writes the tool as an IfcOpenShell function, with its tests.

---
shots:
- id: 85-01
  file: images/85-01-guide-shapes.svg
  kind: diagram
  status: manual
  note: project/tools/scripts/guide_shapes_figure.py, on the test model from conftest.py
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [135 · Creating IFC geometry from code](../v1-5-part-17/135.md).

# 85. Creating geometry from code

--8<-- "tested-on.md"

[Chapter 84](84-corner-curtain-wall.md) wrote down what a corner curtain wall tool has to do. This chapter writes it, as one IfcOpenShell function with no Blender in it: `add_corner_curtain_wall`. Keeping Blender out is deliberate. The same function will run from a script, from a test, behind a button in Bonsai ([Chapter 86](86-operators-panels-properties.md)) and behind a tool an AI agent calls ([Chapter 88](88-mcp-server.md)), and only the first two can be tested quickly and anywhere. By the end you'll have the function, its tests, and proof that it rebuilds Building A's curtain wall exactly.

The code is in the repository as [`project/tools/corner_curtain_wall/core.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/corner_curtain_wall/core.py), with its tests beside it. This chapter walks through it piece by piece.

## Concepts

### Parametric, not meshes

Every part the function makes is made the way Bonsai's own tools make it:

| Part | Shape | Made with |
| --- | --- | --- |
| Mullion or transom | The type's profile, extruded along the member's axis, centred on it (cardinal point 5) | `ifcopenshell.api.geometry.add_profile_representation` |
| Glass | A rectangle, extruded through the type's layer set | `ifcopenshell.api.geometry.add_slab_representation` |

and each gets an `EPset_Parametric` naming the engine Bonsai uses to regenerate it (`Bonsai.DumbProfile` or `Bonsai.DumbLayer3`). Open the result in Bonsai and every part behaves as if you'd placed it with the Member or Plate Tool.

### Placement is a matrix

A part's position is a 4 × 4 matrix: three columns for its local x, y and z axes, and a fourth for its origin. `ifcopenshell.api.geometry.edit_object_placement` writes it into IFC. Every part here is placed by saying where its origin is, which way its local x points, and which way its local z points; y follows from those two. Think in those terms, not in rotation angles, and a run that faces 30° east of north is no harder than one that faces south.

## Sizes come from the types

The tool never takes a mullion size or a glass thickness as a number. It reads them from the types, so a project that changes its mullion type changes its curtain walls:

*External Python · project/tools · core module excerpts through the next complete call*

```python
@dataclass(frozen=True)
class Sizes:
    mullion_width: float        # across the façade
    mullion_depth: float        # through the façade
    glass: float                # glass thickness

    @classmethod
    def from_types(cls, mullion_type, glass_type) -> "Sizes":
        profiles = ifcopenshell.util.element.get_material(mullion_type)
        if not profiles or not profiles.is_a("IfcMaterialProfileSet"):
            raise CornerError(f"{mullion_type.Name} has no material profile set")
        profile = profiles.MaterialProfiles[0].Profile
        if not profile.is_a("IfcRectangleProfileDef"):        # hollow rectangles are rectangles too
            raise CornerError(f"{mullion_type.Name}'s profile is a {profile.is_a()}, not a rectangle")
        layers = ifcopenshell.util.element.get_material(glass_type)
        if not layers or not layers.is_a("IfcMaterialLayerSet"):
            raise CornerError(f"{glass_type.Name} has no material layer set")
        return cls(profile.XDim, profile.YDim, sum(l.LayerThickness for l in layers.MaterialLayers))
```

A hollow mullion ([Chapter 81](../part-12-construction-and-operation/81-sustainability-energy-carbon.md#the-first-run-is-wrong)) is an `IfcRectangleHollowProfileDef`, which is a subtype of `IfcRectangleProfileDef`, so `is_a("IfcRectangleProfileDef")` accepts it too, with the same outer size.

## Setting out the panels

```python
def panels(run: float, module: float) -> list[float]:
    """Panel widths along a run: full modules, and an equal make-up panel at each end no narrower
    than 3/4 of a module."""
    if run < 1.5 * module:
        raise CornerError(f"a run of {run:.3f} m is shorter than one and a half modules")
    full = int((run - 1.5 * module + TOLERANCE) // module)
    end = (run - full * module) / 2
    return [end] + [module] * full + [end]
```

Building A's south run is 48.0 m between the outer faces of its corners: 34 full modules and a make-up panel of 1.05 m at each end, which is what the brief asks for. A 6.0 m return gets two modules and two of 1.65 m. The `TOLERANCE` keeps a run that's exactly a whole number of modules from losing one to rounding.

## Checking the glass line

```python
def check_outline(points) -> list[tuple[tuple[float, float], tuple[float, float], float]]:
    """The runs of an open polyline, as (start, unit direction, length); every corner square."""
    points = [tuple(map(float, p)) for p in points]
    if len(points) < 2:
        raise CornerError("a curtain wall needs at least two points")
    runs = []
    for p, q in zip(points, points[1:]):
        dx, dy = q[0] - p[0], q[1] - p[1]
        length = math.hypot(dx, dy)
        if length < TOLERANCE:
            raise CornerError(f"two points coincide at {p}")
        runs.append((p, (dx / length, dy / length), length))
    for (_, a, _), (_, b, _) in zip(runs, runs[1:]):
        if abs(a[0] * b[0] + a[1] * b[1]) > 1e-4:
            raise CornerError("every corner must be a right angle")
    return runs
```

The function turns the points into runs, each a start, a unit direction and a length, and refuses anything it can't build. Two directions are at right angles when their dot product is zero. Raising a `CornerError`, a subclass of `ValueError`, rather than printing a warning and carrying on means a script, a button and an agent all get the same clear refusal, and none of them gets half a curtain wall.

## Placing a part

```python
def _place(model, element, origin, x_axis, z_axis):
    x, z = np.array(x_axis, float), np.array(z_axis, float)
    matrix = np.eye(4)
    matrix[:3, 0], matrix[:3, 1], matrix[:3, 2], matrix[:3, 3] = x, np.cross(z, x), z, origin
    ifcopenshell.api.geometry.edit_object_placement(model, product=element, matrix=matrix)
```

The y axis is `z × x`, which makes a right-handed frame. Members and plates are built on it:

```python
def _member(model, element_type, container, origin, axis, across, length, name, predefined_type):
    """A member from its type's profile, centred on its axis, `length` along `axis` from `origin`,
    the profile's width along `across`, as Bonsai's Member Tool makes it (cardinal point 5)."""
    element = _part(model, "IfcMember", element_type, container, name, predefined_type)
    _place(model, element, origin, across, axis)
    usage = ifcopenshell.util.element.get_material(element, should_skip_usage=False)
    usage.CardinalPoint = 5
    profile = usage.ForProfileSet.MaterialProfiles[0].Profile
    body = ifcopenshell.api.geometry.add_profile_representation(
        model, context=_context(model), profile=profile, depth=length, cardinal_point=5)
    ifcopenshell.api.geometry.assign_representation(model, product=element, representation=body)
    _parametric(model, element, "Bonsai.DumbProfile")
    return element
```

```python
def _plate(model, element_type, container, start, end, outward, height, thickness, name):
    """Glass as Bonsai's Plate Tool draws it: an upright outline from `start` to `end` on the glass
    line, offset to the glass's inner face, `height` high, its layers building `outward` through the glass."""
    element = _part(model, "IfcPlate", element_type, container, name, "CURTAIN_PANEL")
    start, end = np.array(start, float), np.array(end, float)
    if np.cross(outward, end - start)[2] < 0:          # keep the outline's y axis pointing up
        start, end = end, start
    along = (end - start) / np.linalg.norm(end - start)
    width = float(np.linalg.norm(end - start))
    _place(model, element, start, along, outward)
    usage = ifcopenshell.util.element.get_material(element, should_skip_usage=False)
    usage.DirectionSense = "POSITIVE"
    body = ifcopenshell.api.geometry.add_slab_representation(
        model, context=_context(model), depth=thickness, direction_sense="POSITIVE",
        polyline=[(0.0, 0.0), (width, 0.0), (width, height), (0.0, height)])
    ifcopenshell.api.geometry.assign_representation(model, product=element, representation=body)
    _parametric(model, element, "Bonsai.DumbLayer3")
    return element
```

A plate's outline is drawn in its local x–y plane and extruded along its local z. For glass, local x runs along the façade, local y has to point **up**, and local z points out through the glass. If `outward × along` points down, the outline would hang below its origin, so `_plate` swaps the two ends of the panel instead. The plate's origin is half the glass thickness inside the glass line, so its layers, building outward, straddle the line.

## The corners

The heart of the function is the loop over the runs:

```python
parts, n = [], len(runs)
# At each corner the shorter run's glass and transoms run through to the outer face and the
# longer run's stop against them, so the long runs keep their setting-out; a tie goes to the
# run that leaves the corner.
through = {c: (c - 1 if runs[c - 1][2] < runs[c][2] - TOLERANCE else c) for c in range(1, n)}
for k, (start, d, length) in enumerate(runs):
    corner_at_start, corner_at_end = k > 0, k < n - 1
    # Which way is out? The side the corner turns away from: for a run that turns left at
    # its end (or came from a right turn) the outside is on its right, and vice versa.
    turn = None
    if corner_at_end:
        nxt = runs[k + 1][1]
        turn = d[0] * nxt[1] - d[1] * nxt[0]
    elif corner_at_start:
        prv = runs[k - 1][1]
        turn = prv[0] * d[1] - prv[1] * d[0]
    outward = np.array([d[1], -d[0], 0.0]) if (turn is None or turn > 0) else np.array([-d[1], d[0], 0.0])
    along, up = np.array([d[0], d[1], 0.0]), np.array([0.0, 0.0, 1.0])
    p0 = np.array([start[0], start[1], z0])

    def at(s, z=0.0):
        return p0 + along * s + np.array([0.0, 0.0, z])

    # Panels from the outer face of each corner: the run is longer by half the depth there.
    widths = panels(length + (h if corner_at_start else 0) + (h if corner_at_end else 0), module)
    joints, s = [], -(h if corner_at_start else 0.0)
    for width in widths:
        joints.append((s, s + width))
        s += width
    through_at_start = corner_at_start and through[k] == k
    through_at_end = corner_at_end and through[k + 1] == k
    label = f"{name} run {k + 1}"
    for i, (a, b) in enumerate(joints):
        a, b = max(a, 0.0), min(b, length)
        if i == 0:
            a = (-g if through_at_start else g) if corner_at_start else 2 * w
        else:
            a += w
        if i == len(joints) - 1:
            b = (length + g if through_at_end else length - g) if corner_at_end else length - 2 * w
        else:
            b -= w
        parts.append(_plate(model, glass_type, container, at(a, t) - outward * g, at(b, t) - outward * g,
                            outward, height - 2 * t, sizes.glass, f"{label} glass {i + 1}"))
        if i > 0:
            parts.append(_member(model, mullion_type, container, at(joints[i][0], t), up, along,
                                 height - 2 * t, f"{label} mullion {i}", "MULLION"))
    if not corner_at_start:
        parts.append(_member(model, mullion_type, container, at(w, t), up, along, height - 2 * t,
                             f"{label} mullion start", "MULLION"))
    if not corner_at_end:
        parts.append(_member(model, mullion_type, container, at(length - w, t), up, along, height - 2 * t,
                             f"{label} mullion end", "MULLION"))
    a = (-h if through_at_start else h) if corner_at_start else 0.0
    b = (length + h if through_at_end else length - h) if corner_at_end else length
    for z, which in [(w, "bottom"), (height - w, "top")]:
        parts.append(_member(model, mullion_type, container, at(a, z), along, up, b - a,
                             f"{label} transom {which}", "MULLION"))
```

Three decisions are made for each run.

**Which way is out.** A run with a corner at its end turns left or right there; the sign of the cross product of its direction and the next run's says which. The outside of the building is on the side the wall turns away from. A straight wall with no corners has no inside, and the function takes its right-hand side as out.

**Which run goes through.** Before the loop, `through` records for each corner which of its two runs carries on to the outer face: the shorter one, so the long runs keep their setting-out. On Building A that's both returns, as build step 5 did by hand.

**Where each panel starts and stops.** Joints are set out from the outer face of a corner, so a run with a corner at its start begins half the mullion depth before the glass line's corner point. At a corner the glass goes `g` (half the glass thickness) past the corner point if it runs through, or stops `g` short of it if it doesn't. Between panels the glass stops at the mullion's faces, `w` either side of the joint. At a free end it stops at the end mullion. The transoms follow the same rule with half the mullion's depth, `h`, in place of `g`.

## Using it

On a model with a storey and the two types:

*External Python · project/tools · scratch model and prepared types, in-memory edit*

```python
from corner_curtain_wall.core import add_corner_curtain_wall

wall = add_corner_curtain_wall(model, storey, [(0, 6), (0, 0), (12, 0)], 3.4, mullion_type, glass_type,
                               name="Corner")
```

That's an L, 6 m north–south and 12 m east–west, glazed at the corner: 18 members and 14 panes, aggregated into one `IfcCurtainWall`. The test file's [`conftest.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/corner_curtain_wall/tests/conftest.py) makes such a model from nothing, as Bonsai's **New Project** does: a project, units in metres, a Body context, a site, a building, a storey at +4.50, aluminium and glass, `MU-60x200` with a 60 × 200 profile and `GL-40` with a 40 mm layer.

## The rules, drawn

Before the tests, look at what the function makes. [`scripts/guide_shapes_figure.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/scripts/guide_shapes_figure.py) builds a wall on four glass lines in the test model, cuts each in plan at mid-height, and tries a fifth with a skewed corner:

*Terminal · project/tools · regenerate the study figure on a copy*

```text
$ python scripts/guide_shapes_figure.py guide-shapes.svg
Straight, 12 m                      21 parts: 12 Member, 9 Plate
L: a 6 m return                     32 parts: 18 Member, 14 Plate
U: two returns                      51 parts: 28 Member, 23 Plate
An inside and an outside corner     35 parts: 20 Member, 15 Plate
A skewed corner                    refused: every corner must be a right angle
```

![Diagram 85-01 · Top: the four walls in plan, glass blue, mullions as dots on the dashed glass line. Bottom: two corners 3.8 m across, cut at mid-height: at the L's corner no post, the return's glass running through to the outer face and the long run's stopping against it; the inside corner the same way round](images/85-01-guide-shapes.svg)

The drawing checks things no number does at a glance: that there's no post at a corner, that the make-up panels at the ends are equal, and that the glass line, dashed, runs down the middle of the glass. It also found a bug.

### The bug the tests didn't see

The first version of the drawing showed glass and no mullions. Each mullion's section was 0.06 mm across. The test model's `conftest.py` said *units in metres* in a comment, and called `assign_unit(model)` with no arguments, which gives **millimetres**: IfcOpenShell's default. So the model's 60 × 200 profile, written as `0.06` and `0.2`, was a profile of six hundredths of a millimetre.

Every test had passed on it, because the tool had the matching mistake. It read the profile's and the glass layer's sizes from the types and used them as metres, without the project's unit. In the fixture, the two errors cancelled in the setting-out and nothing overlapped, so every test was green. In a real project in millimetres, the tool would read a 60 mm mullion as 60 m and refuse every wall as *too low for its transoms*. The same went for the storey's elevation, which is in the project's unit too.

The fix is three lines in `core.py`: the project's unit scale from `ifcopenshell.util.unit.calculate_unit_scale`, applied to the sizes from the types and to the storey's elevation, so that everything inside the function is in metres. The fixture now assigns metres, as its comment always said. And a new test, `test_millimetre_project`, builds the same L in a copy of the model converted to millimetres and checks every part lands in the same place:

*Terminal · project/tools · external pytest*

```text
$ python -m pytest corner_curtain_wall/tests/test_core.py -q
............                                                             [100%]
12 passed in 12.82s
```

With the old `core.py`, that test fails and the other eleven still pass. The fix went out as version 1.1.2, by the routine of [Chapter 87](87-packaging-an-extension.md#releasing-an-update): a fix, so the third number. Two lessons, both general. A test model built the same way as the code under test can share its mistakes, so build at least one fixture differently: here, in the other unit. And draw what the code makes, even when the tests pass: a picture is a check with a different blind spot.

## Tests

The tests, in [`tests/test_core.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/corner_curtain_wall/tests/test_core.py), check the specification from Chapter 84 one rule at a time.

**No two parts share volume.** Each part's shape becomes a triangle mesh, and every pair whose boxes overlap is intersected with a boolean:

*External Python · geometry checks · read the assembled wall*

```python
def overlaps(curtain_wall, tolerance=1e-7):
    """Pairs of parts that share volume (touching is fine)."""
    parts = meshes(curtain_wall)
    found = []
    for (a, ma), (b, mb) in itertools.combinations(parts.items(), 2):
        lo, hi = np.maximum(ma.bounds[0], mb.bounds[0]), np.minimum(ma.bounds[1], mb.bounds[1])
        if np.any(hi - lo <= 1e-9):
            continue                                    # boxes don't overlap: no need for a boolean
        shared = trimesh.boolean.intersection([ma, mb], engine="manifold")
        if shared.volume > tolerance:
            found.append((a.Name, b.Name, shared.volume))
    return found
```

Touching is fine; sharing more than a tenth of a cubic centimetre isn't. The test was checked against a wall known to be wrong: the feasibility prototype from before this chapter, whose corner glass overlaps and whose transoms run into each other, fails it with 195 overlapping pairs.

**Valid, clean and glazed, in four shapes**, a straight run, an L, a U, and a step with one inside and one outside corner, plus a wall turned 30° from the grid:

*External Python · continuation of test data, not a standalone command*

```python
])
def test_valid_and_clean(setup, points):
    model, storey, mullion, glass = setup
    wall = add_corner_curtain_wall(model, storey, points, 3.4, mullion, glass)
    logger = ifcopenshell.validate.json_logger()
    ifcopenshell.validate.validate(model, logger, express_rules=True)
    assert [s for s in logger.statements if s["level"] == "ERROR"] == []
    assert overlaps(wall) == []
    plates = [p for p in U.get_decomposition(wall) if p.is_a("IfcPlate")]
    glass_area = sum(meshes(wall)[p].area for p in plates) / 2      # both faces, ignoring the thin edges
    assert glass_area > 0.8 * 3.4 * sum(np.hypot(*np.subtract(q, p)) for p, q in zip(points, points[1:]))
```

**Refusals**, for a corner that isn't square, a run too short and a single point.

**And the one that matters**: given Level 1's glass line and height on `ARC-05-envelope.ifc`, the tool rebuilds the curtain wall that build step 5 made, and the two are compared part by part:

*External Python · pytest fixture · read the linked model*

```python
@pytest.mark.skipif(not (HARBOUR / "ARC-05-envelope.ifc").exists(), reason="needs the Rheinhafen Quarter")
def test_matches_the_harbour_curtain_wall():
    """The tool rebuilds Level 1's south curtain wall exactly as build step 5 made it."""
    model = ifcopenshell.open(HARBOUR / "ARC-05-envelope.ifc")
    storey = next(s for s in model.by_type("IfcBuildingStorey") if s.Name == "Level 1")
    above = next(s for s in model.by_type("IfcBuildingStorey") if s.Name == "Level 2")
    mullion = next(t for t in model.by_type("IfcMemberType") if t.Name == "MU-60x200")
    glass = next(t for t in model.by_type("IfcPlateType") if t.Name == "GL-40")
    old = next(c for c in model.by_type("IfcCurtainWall") if c.Name == "Level 1 curtain wall south")
    new = add_corner_curtain_wall(model, storey, [(0.1, 6.0), (0.1, 0.1), (47.9, 0.1), (47.9, 6.0)],
                                  above.Elevation - storey.Elevation, mullion, glass)

    def boxes(wall):
        return sorted((p.is_a(), *np.round(np.r_[m.bounds[0], m.bounds[1]], 4)) for p, m in meshes(wall).items())

    assert boxes(new) == boxes(old)
```

Run them from `project/tools`:

*Terminal · project/tools · rerun the isolated tests*

```text
$ python -m pytest corner_curtain_wall/tests -q
............                                                             [100%]
12 passed in 12.82s
```

The trimesh and manifold3d packages do the booleans (`pip install trimesh manifold3d`).

That last test is what makes the tool trustworthy. Ninety-three parts, each in the same box to a tenth of a millimetre as the hand-written step made it, means the general function does everything the special-purpose one did. From here on, the build step could call the tool instead, and any change to the tool that breaks Building A's curtain wall fails the test before anyone sees it.

## Common problems

**The mullions are 0.06 mm wide.**
: The model's length unit is the millimetre. Profile dimensions are in project units, but this function's positions and lengths are in metres. Use a model in metres, or scale every input by the unit scale from `ifcopenshell.util.unit.calculate_unit_scale`.

**`CornerError: the model has no Model/Body/MODEL_VIEW context`.**
: The model was made without Bonsai's default contexts. Add a Model context and a Body subcontext, as `conftest.py` does.

**The glass hangs below the floor.**
: A plate whose local y points down. If you change how plates are placed, keep the check that swaps their ends.

**A test fails only on Windows, by 0.0001.**
: Rounding at the last place. Compare boxes rounded to four decimals, as the tests do, never exact floats.

## Checkpoint

No model changes. `project/tools/corner_curtain_wall/`: `core.py` and its tests, all passing.

## Next

[Chapter 86](86-operators-panels-properties.md) puts the function behind a button: an undoable Bonsai operator with a panel and its own properties.

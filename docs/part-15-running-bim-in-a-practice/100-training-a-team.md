---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [164 · Training a team and reviewing its work](../v1-5-part-20/164.md).

# 100. Training a team on Bonsai

--8<-- "tested-on.md"

Tools don't change how an office works; people do. KMU Architekten's switch to Bonsai happened one person at a time: someone who'd used it at home, a project small enough to try it on, a colleague who sat with them, and then a plan for everyone else. This chapter is that plan: who needs to learn what, in what order, how to practise on real work without risking it, and how to know someone's ready. It includes the one part that can be automated: exercises that check a trainee's model and say what's missing, the same way the BEP's checks do for a consultant. By the end you'll have a training plan and five checked exercises.

## Concepts

### Roles, not software

People don't need "Bonsai training"; they need to do their job in it. The office has four roles, and the book's three tiers fit them:

| Role | Does | Learns | Time |
| --- | --- | --- | --- |
| **Modeller** | Models, documents and schedules a building | Foundations tier, Parts 1–6, on the KMU building | Four weeks, part-time |
| **Project BIM coordinator** | Runs a project's information: standards, consultants, federation, issues | Intermediate tier, Parts 7–12, on the Rheinhafen Quarter | Six weeks, part-time, after the Foundations tier |
| **BIM lead** | Runs the office's standard, templates, CDE and training | Advanced tier, Parts 15 and 8 again | Ongoing |
| **Tool developer** | Writes the office's scripts, recipes and extensions | Part 13 | As needed |

Not everyone needs everything. A designer who reviews models but doesn't author them needs Chapters 1–7 and the Viewer, and that's a day.

### Practise on the reference project, not on live work

A trainee's first walls should be in a model where nothing depends on them. The book's checkpoints are that model: every chapter starts from one and ends at the next, so a trainee can start any exercise from a known state, and compare their result with a known answer. On live projects, a trainee works on a branch ([Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md)) that a coordinator merges after review.

### Feedback that doesn't wait for a person

The slowest part of training is waiting to be told what's wrong. Most of what a beginner gets wrong in a model is checkable: walls without types, doors that don't cut their walls, spaces without areas. The same tools that check a consultant's model against the BEP ([Chapter 98](98-bim-execution-plan.md)) can check a trainee's, at once, with a pointer to the chapter that explains the fix. A person still reviews the work, but they review what the checks can't see: whether it's a good model of the building.

## The plan

**Week 1: the interface and a first project.** Chapters 1–10: installation, the interface, opening a model, a first project, units, spatial structure. Pairs: one drives, one reads the chapter; swap each chapter.

**Week 2: building elements.** Chapters 11–22 on the KMU building, with exercises 1 to 3 (below).

**Week 3: data.** Chapters 23–28: types, materials, properties, classification, IDS. Exercises 4 to 6.

**Week 4: documentation and handover.** Chapters 29–40, ending with a federated, validated model. The trainee issues it through the CDE ([Chapter 99](99-cde-and-opencde.md)), and the coordinator publishes it, as on a real project.

**After that**: a real project, small, as a second person beside someone experienced, for at least one issue cycle.

Run it for two or three people at once, not one: they answer each other's questions, and the trainer answers the questions everyone has.

### One Bonsai, office-wide

Everyone trains and works on the same Bonsai release, the one the office's tools are pinned to ([Chapter 87](../part-13-programming-bonsai/87-packaging-an-extension.md)) and this book is tested on. A trainee who installs the newest nightly to fix one problem finds that the next chapter's screenshots don't match. Upgrade together, after the office's tools and templates have been checked on the new release.

## Exercises with feedback

[`standard/training/`](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/main/project/harbour/standard/training) holds six exercises, each with a starting checkpoint, a reference solution and the requirements the checker tests. Exercise 2 in `exercises.json`:

```json
{
  "exercises": [
    …,
    {
      "id": 2,
      "title": "Doors and windows",
      "chapters": [
        18
      ],
      "start": "17-structure.ifc",
      "solution": "18-openings.ifc",
      "ids": "ids/02-openings.ids",
      "typed": [
        {
          "name": "Doors are typed",
          "class": "IfcDoor",
          "text": "Every door comes from a type, so it can be changed in one place (Chapter 18)."
        },
        {
          "name": "Windows are typed",
          "class": "IfcWindow",
          "text": "Every window comes from a type, so it can be changed in one place (Chapter 18)."
        }
      ]
    },
    …
  ]
}
```

Each exercise's requirements are an IDS file, like the BEP's. For example, exercise 2's, in IfcTester's terms: every door and every window must be part of a wall through an opening, `IFCRELVOIDSELEMENT IFCRELFILLSELEMENT`, which is what *cuts the wall* means in IFC. IDS can't ask whether an element has a type, so the checker tests that itself, from the exercise's `typed` list.

The checker, [`check_exercise.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/standard/training/check_exercise.py):

```python
import json
import logging
import pathlib
import sys

import ifcopenshell
import ifcopenshell.util.element
from ifctester import ids

HERE = pathlib.Path(__file__).resolve().parent


def feedback(number, model_path):
    exercise = next(e for e in json.loads((HERE / "exercises.json").read_text())["exercises"] if e["id"] == int(number))
    model = ifcopenshell.open(model_path)
    specification = ids.open(str(HERE / exercise["ids"]))
    specification.validate(model)
    lines, passed = [f"Exercise {exercise['id']}: {exercise['title']} (Chapters {', '.join(map(str, exercise['chapters']))})"], True
    for spec in specification.specifications:
        if not spec.applicable_entities:
            lines.append(f"  ✗ {spec.name}: there's nothing to check yet. {spec.description}")
            passed = False
        elif spec.failed_entities:
            names = sorted({e.Name or f"#{e.id()}" for e in spec.failed_entities})
            lines.append(f"  ✗ {spec.name}: {len(spec.failed_entities)} of {len(spec.applicable_entities)} don't. "
                         f"{spec.description} For example: {', '.join(names[:3])}")
            passed = False
        else:
            lines.append(f"  ✓ {spec.name} ({len(spec.applicable_entities)})")
    # IDS can't ask whether an element has a type, so those requirements are checked here.
    for rule in exercise["typed"]:
        elements = model.by_type(rule["class"])
        untyped = [e for e in elements if not ifcopenshell.util.element.get_type(e)]
        if not elements:
            lines.append(f"  ✗ {rule['name']}: there's nothing to check yet. {rule['text']}")
        elif untyped:
            lines.append(f"  ✗ {rule['name']}: {len(untyped)} of {len(elements)} aren't. {rule['text']} "
                         f"For example: {', '.join(sorted(e.Name or f'#{e.id()}' for e in untyped)[:3])}")
        else:
            lines.append(f"  ✓ {rule['name']} ({len(elements)})")
        passed &= bool(elements) and not untyped
    lines.append("All done." if passed else "Not yet: fix the ✗ lines and check again.")
    return passed, "\n".join(lines)


if __name__ == "__main__":
    logging.disable(logging.WARNING)
    ok, text = feedback(*sys.argv[1:3])
    print(text)
    sys.exit(0 if ok else 1)
```

A trainee who's placed the KMU building's doors and windows but hasn't cut the walls, as on a first try, sees:

```text
$ python check_exercise.py 2 my-openings.ifc
Exercise 2: Doors and windows (Chapter 18)
  ✗ Doors fill openings: 1 of 1 don't. Every door fills an opening in a wall, so the wall is cut (Chapter 18). For example: Door
  ✗ Windows fill openings: 8 of 8 don't. …
  ✓ Doors are typed (1)
  ✓ Windows are typed (8)
Not yet: fix the ✗ lines and check again.
```

and on the reference solution, `18-openings.ifc`:

```text
$ python check_exercise.py 2 18-openings.ifc
Exercise 2: Doors and windows (Chapter 18)
  ✓ Doors fill openings (1)
  ✓ Windows fill openings (8)
  ✓ Doors are typed (1)
  ✓ Windows are typed (8)
All done.
```

Material data, before and after Chapter 24:

```text
$ python check_exercise.py 4 23-types.ifc
Exercise 4: Material data (Chapter 24)
  ✗ Materials have a density: 10 of 10 don't. Every material has its MassDensity, in kg/m³, between 5 and 25,000 (Chapter 24). For example: Bituminous membrane, Calcium silicate masonry, Cement screed
  ✗ Materials have a thermal conductivity: 10 of 10 don't. Every material has its ThermalConductivity (Chapter 24). For example: Bituminous membrane, Calcium silicate masonry, Cement screed
Not yet: fix the ✗ lines and check again.
$ python check_exercise.py 4 24-materials.ifc
Exercise 4: Material data (Chapter 24)
  ✓ Materials have a density (10)
  ✓ Materials have a thermal conductivity (10)
All done.
```

### Keeping the exercises honest

An exercise whose checker passes a wrong model teaches the wrong thing. [`tests/test_exercises.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/standard/training/tests/test_exercises.py) checks every exercise both ways: its reference solution must pass, and its starting model must fail. It runs in CI with the office's other tools ([Chapter 90](../part-13-programming-bonsai/90-validation-in-ci.md)), so a change to the book's checkpoints or to Bonsai that breaks an exercise is found before a trainee finds it.

```text
$ python -m pytest standard/training/tests -q
.......                                                                  [100%]
7 passed in 1.20s
```

### Test the checker with wrong answers

Passing the solution and failing the start proves the checker can tell *nothing done* from *all done*. A trainee's model is neither: it's nearly right, with one mistake in it. The way to know whether the checker catches that mistake is to make it, on purpose. [`mutants.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/standard/training/mutants.py) takes each exercise's solution and makes **mutants**: copies with one plausible mistake each, made with `ifcopenshell.api`, such as a door taken out of its opening, a density typed in the wrong unit, or a fire rating set on each door instead of on its type. Then it runs the checker on each.

The first run, before the changes below:

```text
Exercise 3: Spaces
  caught  a space without its name
  MISSED  a space whose floor area is 0 m²
Exercise 4: Material data
  caught  a material without its density
  MISSED  a density typed in t/m³, 1.8 for 1800
…
Exercise 6: Common property sets
  MISSED  the fire rating set on each of 1 doors, not on the door type
  MISSED  EW-340, an external wall type, marked internal
  caught  EW-340's IsExternal written as the text TRUE
8 of 12 mistakes caught
```

Four of twelve passed. Each says something different about the exercises:

- **A floor area of 0 m² passes.** The IDS asked for a `NetFloorArea`, and 0 is one. Exercise 3's requirement now restricts the value to more than 0, which IDS does with an XML Schema restriction in the property's `value`: `<xs:minExclusive value="0"/>`.
- **A density in the wrong unit passes.** 1.8 is a density, just not one in kg/m³. Exercise 4's requirement now accepts 5 to 25,000 kg/m³, wide enough for every building material and narrow enough to catch t/m³ or g/cm³, and its description says so.
- **A fire rating in the wrong place passes.** This was the limit named above. Exercise 6 now has an `on_type` rule in `exercises.json`, which `check_exercise.py` tests with `get_psets(..., should_inherit=False)`: any door with its own `FireRating` fails, with a line that says to set it on the type.
- **An external wall marked internal passes, and still does.** The value has the right type, and only someone who knows the building knows it's wrong. That's a limit, recorded in `mutants.py` as known, and one of the things the ten-minute review with the trainee is for.

After the changes:

```text
$ python standard/training/mutants.py
…
11 of 12 mistakes caught; missed and not a known limit: 0
```

`mutants.py` fails if a mistake it doesn't list as a known limit gets through, and `test_exercises.py` runs it, so the mutants are now part of CI with the rest. When you add an exercise, add two or three mutants with it: the mistakes you've seen trainees make. A mutant that passes is either a requirement to tighten or a limit to write down, and both are worth knowing before a trainee is told *All done* for a wrong model.

## Add an exercise

The exercises grow with the office: every question three trainees ask is a candidate. Exercise 6, on [Chapter 25](../part-4-data/25-property-sets/index.md)'s common property sets, was added like this, and every new one follows the same four steps.

1. **Pick the chapter's checkpoints.** The start is the checkpoint before the chapter, `24-materials.ifc`; the solution is the chapter's own, `25-psets.ifc`. The trainee does the chapter on the start and should end up where the solution is.
2. **Write the requirements as an IDS**, one specification per thing a trainee can get wrong, each with a description that says what and where to read:

    ```python
    spec("Walls say whether they're external and load-bearing",
         "Pset_WallCommon's IsExternal and LoadBearing on every wall, so energy and structure can select them (Chapter 25).",
         [ids.Entity(name="IFCWALL")],
         [ids.Property(propertySet="Pset_WallCommon", baseName="IsExternal", dataType="IFCBOOLEAN"),
          ids.Property(propertySet="Pset_WallCommon", baseName="LoadBearing", dataType="IFCBOOLEAN")])
    ```

    with three more: fire ratings on walls and doors, and U-values on windows. Saved as `ids/06-psets.ids`.
3. **Add it to `exercises.json`**: number, title, chapters, start, solution, IDS, and any typed-element rules the IDS can't express.
4. **Run the tests.** The parametrised test picks the new exercise up by itself and checks it both ways.

On the starting model, the trainee sees what to do:

```text
$ python standard/training/check_exercise.py 6 24-materials.ifc
Exercise 6: Common property sets (Chapter 25)
  ✗ Walls say whether they're external and load-bearing: 12 of 12 don't. Pset_WallCommon's IsExternal and LoadBearing on every wall, so energy and structure can select them (Chapter 25). For example: EW-340
  ✗ Walls have a fire rating: 12 of 12 don't. Pset_WallCommon.FireRating, as the fire strategy gives it (Chapter 25). For example: EW-340
  ✗ Doors have a fire rating: 1 of 1 don't. Pset_DoorCommon.FireRating, on the door type (Chapter 25). For example: D01
  ✗ Windows have a U-value: 8 of 8 don't. Pset_WindowCommon.ThermalTransmittance, on the window type (Chapter 25). For example: W01, W02
  ✓ Door fire ratings are on the door type (1)
Not yet: fix the ✗ lines and check again.
```

and on the solution, `All done.` Two things make a good exercise requirement:

- **It fails on the start.** A requirement the start already meets teaches nothing; the test catches it, because the start must fail.
- **It says where, not only what.** "On the door type" tells the trainee where Bonsai keeps it, which is half the lesson: a fire rating set on each of a hundred doors instead of on their type passes the check and fails the office.

The second point is also a limit. The IDS checks that each door *has* a fire rating, not where it was set. If the office cares, and it should, that's a check in the typed rules of `check_exercise.py`, which can read whether a property comes from the type or the occurrence, as `ifcopenshell.util.element.get_psets(element, should_inherit=False)` shows.

## What the checks can't see

Review every exercise with the trainee, for ten minutes, looking at what no IDS checks:

- **Is it the building?** Walls of the right type in the wrong place pass every check.
- **Was it made the way the office makes it?** The right tool, not a workaround that happens to produce the right IFC.
- **Could someone else pick it up?** Names, numbers and storeys that follow the standard.
- **What did they find hard?** That's what the next session should start with.

Record what keeps coming up, and turn it into a check where it can be one. A question three trainees ask is a gap in the plan, or in the office's standard.

## Common problems

**Trainees learn the interface, then can't model a real building.**
: Too many exercises, not enough building. After week 2, every exercise should be a part of the KMU building, in order, so the trainee ends with a whole model.

**Experienced users of other tools fight Bonsai.**
: They're looking for the other tool's commands. Start them on the Concepts sections, not the steps: what a type, a container and a property set are in IFC, and then how Bonsai shows them.

**The checker says "nothing to check yet".**
: The trainee opened the wrong starting model, or saved before adding anything. Check the file name.

**Screenshots don't match.**
: A different Bonsai release. Everyone on the office's pinned version.

## Checkpoint

No model changes. New: `project/harbour/standard/training/` with six exercises, their requirements, the checker, its tests and `mutants.py`.

## Next

[Chapter 101](101-concept-images-to-renders.md) brings AI image models into the design loop, and keeps the model the source of truth.

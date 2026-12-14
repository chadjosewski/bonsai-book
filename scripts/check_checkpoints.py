"""Check every reference-project checkpoint.

Usage:
    python scripts/check_checkpoints.py              # schema validation and expectations
    python scripts/check_checkpoints.py --rules      # also check EXPRESS rules (slower)
    python scripts/check_checkpoints.py --self-test  # prove that a missing checkpoint fails

First, every checkpoint in CHECKPOINTS must exist: a missing file is a failure,
not something to skip. Then, for each project/NN-*.ifc file, in chapter order:

1. Opens it with IfcOpenShell and validates it against the schema
   (and, with --rules, the EXPRESS where-rules and functions).
2. Compares the issues found with KNOWN, by signature (entity class and rule
   or attribute, with a count), so one defect can't hide behind another with
   the same total.
3. Runs the chapter's expectations from EXPECT below: facts the chapter says
   the checkpoint contains, including representative geometry and
   relationships. A new Bonsai release that changes behaviour shows up here as
   a failed expectation.

Exits with status 1 if any checkpoint fails, so it can run in CI.

Licence: GPL-3.0-or-later.
"""
import collections
import pathlib
import sys

import ifcopenshell
import ifcopenshell.util.element as E
import ifcopenshell.util.placement
import ifcopenshell.util.system
import ifcopenshell.validate
import numpy as np

PROJECT = pathlib.Path(__file__).resolve().parent.parent / "project"


def count(model, ifc_class):
    return len(model.by_type(ifc_class))


# Every checkpoint the chapters link to. A missing one fails the check.
CHECKPOINTS = [
    "06-first-project", "07-project-setup", "08-spatial-structure", "09-grids", "10-georeferenced",
    "11-libraries", "12-walls", "13-slabs", "14-structure", "15-openings", "16-stair", "17-coverings",
    "18-spaces", "19-custom-elements", "20-types", "21-materials", "22-psets", "23-classification",
    "24-bulk", "25-validated", "26-drawings", "27-annotation", "28-styles", "29-sheets", "30-schedules",
    "31-quantities", "32-costs", "33-work-schedule", "34-structural", "35-services", "36-handover",
    "37-federated", "38-validated", "43-scripted", "46-render",
]


def pset_on_all(model, ifc_class, pset, expected):
    """The set is on every element of the class, and there are exactly `expected` of them:
    all() of an empty list is True, so the count is checked first."""
    elements = model.by_type(ifc_class)
    return len(elements) == expected and all(E.get_pset(e, pset) for e in elements)


def all_of(model, ifc_class, expected, test):
    elements = model.by_type(ifc_class)
    return len(elements) == expected and all(test(e) for e in elements)


def world(element, local=(0.0, 0.0, 0.0)):
    m = ifcopenshell.util.placement.get_local_placement(element.ObjectPlacement)
    return (m @ np.array((*local, 1.0)))[:3]


def near(a, b, tolerance=0.005):
    return float(np.linalg.norm(np.array(a, float) - np.array(b, float))) <= tolerance


def stair_as_corrected(model):
    """Review 1.4: the flight rises from the ground floor finish and meets the stairwell edge."""
    flight = model.by_type("IfcStairFlight")[0]
    return near(world(flight), (17.44, 11.66, 0.08)) and abs(flight.TreadLength - 0.28) < 1e-9


def arrow_runs_west(model):
    arrows = [a for a in model.by_type("IfcAnnotation") if a.ObjectType == "STAIR_ARROW"]
    return len(arrows) == 1 and near(world(arrows[0]), (17.3, 11.06, 1.548), 0.01) and \
        near(world(arrows[0], (0.0, 5.5, 0.0)), (11.8, 11.06, 1.548), 0.01)


def ports_meet(model):
    """Every connected pair of duct ports is at the same point."""
    pairs = model.by_type("IfcRelConnectsPorts")
    return bool(pairs) and all(near(world(r.RelatingPort), world(r.RelatedPort)) for r in pairs)


def column_c01(model):
    columns = model.by_type("IfcColumn")
    return len(columns) == 1 and columns[0].Name == "C-01" and \
        E.get_container(columns[0]).Name == "My Storey" and near(world(columns[0]), (0.0, 0.0, 1.0))


# Chapter number -> list of (description, test). Add to these as chapters change.
EXPECT = {
    6: [("column C-01, 2 m high, on My Storey", column_c01)],
    8: [("three storeys and a roof", lambda m: count(m, "IfcBuildingStorey") == 4)],
    9: [("a grid with seven axes", lambda m: count(m, "IfcGridAxis") == 7)],
    10: [("a map conversion", lambda m: count(m, "IfcMapConversion") == 1)],
    12: [("twelve walls", lambda m: count(m, "IfcWall") == 12)],
    15: [("eight windows and a door", lambda m: count(m, "IfcWindow") == 8 and count(m, "IfcDoor") == 1)],
    16: [("the stair as corrected in review 1.4", stair_as_corrected)],
    18: [("three spaces", lambda m: count(m, "IfcSpace") == 3)],
    20: [("eight windows, all typed", lambda m: all_of(m, "IfcWindow", 8, E.get_type))],
    22: [("Pset_WallCommon on all twelve walls", lambda m: pset_on_all(m, "IfcWall", "Pset_WallCommon", 12))],
    27: [("one stair arrow, running west down the flight", arrow_runs_west)],
    31: [("base quantities on all twelve walls", lambda m: pset_on_all(m, "IfcWall", "Qto_WallBaseQuantities", 12))],
    33: [("a work schedule with 11 tasks", lambda m: count(m, "IfcWorkSchedule") == 1 and count(m, "IfcTask") == 11)],
    34: [("a structural analysis model", lambda m: count(m, "IfcStructuralAnalysisModel") == 1)],
    35: [("two duct segments and a bend whose ports meet", lambda m: count(m, "IfcDuctSegment") == 2 and ports_meet(m))],
    37: [("no ducts in the architect's model", lambda m: count(m, "IfcDuctSegment") == 0)],
    43: [("KMU_Daylight on all three spaces", lambda m: pset_on_all(m, "IfcSpace", "KMU_Daylight", 3))],
    46: [
        ("three external styles", lambda m: count(m, "IfcExternallyDefinedSurfaceStyle") == 3),
        ("eight windows, all with a material", lambda m: all_of(m, "IfcWindow", 8, E.get_material)),
    ],
}
# Expectations that hold for every later checkpoint too.
for later in range(17, 47):
    EXPECT.setdefault(later, []).append(("the stair as corrected in review 1.4", stair_as_corrected))
for later in range(28, 47):
    EXPECT.setdefault(later, []).append(("the stair arrow running west", arrow_runs_west))
EXPECT[36].append(("the bend's ports meet the runs", ports_meet))


# Issues the book knows about, by chapter, as signatures: (entity class, rule or attribute) -> count.
# These checkpoints record the model as the chapters leave it, including Bonsai's intermediate
# states. Any change, in a count or in which rule is broken, is reported as a failure.
#   13-16: types created before their materials (an empty layer set; profiles without a profile).
#   16-37: the railing type is USERDEFINED without an ElementType (fixed in Chapter 38).
#   26-37: 24 shape representations nothing uses, first saved in Chapter 26 (cleaned up in Chapter 38).
LAYERS = {("IfcMaterialLayerSet", "MaterialLayers"): 1}
PROFILES = {("IfcMaterialProfile", "IfcMaterialProfile.Profile"): 3}
RAILING = {("IfcRailingType", "IfcRailingType.CorrectPredefinedType"): 1}
ORPHANS = {("IfcShapeRepresentation", "IfcShapeModel.WR11"): 24}
# chapter -> (schema issues, schema + rule issues)
KNOWN = {13: ({**PROFILES, **LAYERS},) * 2, 14: (LAYERS,) * 2, 15: (LAYERS,) * 2, 16: (LAYERS, {**LAYERS, **RAILING})}
KNOWN.update({chapter: ({}, RAILING) for chapter in range(17, 26)})
KNOWN.update({chapter: ({}, {**RAILING, **ORPHANS}) for chapter in range(26, 38)})


def signature(statements):
    found = collections.Counter()
    for s in statements:
        instance = s.get("instance")
        rule = s.get("attribute") or s["message"].split("\n")[0][:60]
        found[(instance.is_a() if instance is not None else None, rule)] += 1
    return dict(found)


def check(project, names, rules):
    failures = 0
    for name in names:
        if not (project / f"{name}.ifc").exists():
            print(f"FAIL   {name + '.ifc':<28} missing")
            failures += 1
    for path in sorted(project.glob("[0-9][0-9]-*.ifc")):
        chapter = int(path.name[:2])
        model = ifcopenshell.open(str(path))
        logger = ifcopenshell.validate.json_logger()
        ifcopenshell.validate.validate(model, logger, express_rules=rules)
        found = signature(logger.statements)
        known = KNOWN.get(chapter, ({}, {}))[1 if rules else 0]
        problems = []
        if found != known:
            problems.append(f"validation issues {found or 'none'}, expected {known or 'none'}")
        for description, test in EXPECT.get(chapter, []):
            try:
                ok = test(model)
            except Exception as error:  # an expectation that crashes is a failure too
                ok = False
                description += f" ({error})"
            if not ok:
                problems.append(f"expected {description}")
        status = "FAIL" if problems else ("known" if known else "ok")
        elements = count(model, "IfcElement")
        print(f"{status:5}  {path.name:<28} {model.schema:<5} {elements:>4} elements  {'; '.join(problems)}")
        failures += bool(problems)
    return failures


def main():
    rules = "--rules" in sys.argv
    if "--self-test" in sys.argv:
        # A checkpoint that doesn't exist must make the check fail.
        failures = check(PROJECT, CHECKPOINTS + ["99-missing-on-purpose"], rules)
        ok = failures >= 1
        print(f"\nself-test {'passed: the missing file was reported' if ok else 'FAILED: a missing file went unnoticed'}")
        sys.exit(0 if ok else 1)
    failures = check(PROJECT, CHECKPOINTS, rules)
    print(f"\n{failures} checkpoint(s) failed")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()

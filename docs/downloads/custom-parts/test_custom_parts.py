"""Check the three exported studies in a folder. No Blender session required.

python test_custom_parts.py <directory> [--wide <second-directory>]
SPDX-License-Identifier: GPL-3.0-or-later
"""
import argparse
import json
from math import asin, isclose, pi
from pathlib import Path

import ifcopenshell
import ifcopenshell.geom as geom
import ifcopenshell.util.element as element
import ifcopenshell.util.placement as placement
import ifcopenshell.util.shape as shape
import ifcopenshell.validate as validate


def check(condition, message):
    if not condition:
        raise ValueError(message)


def load(folder, name):
    model = ifcopenshell.open(str(folder / (name + ".ifc")))
    log = validate.json_logger()
    validate.validate(model, log, express_rules=True)
    check(not log.statements, str(log.statements[:2]))
    return model


def volume(obj):
    mesh = geom.create_shape(geom.settings(), obj)
    return shape.get_volume(mesh.geometry)


def check_part(obj, names):
    kind = element.get_type(obj)
    contexts = {mapping.MappedRepresentation.ContextOfItems.TargetView
                for mapping in kind.RepresentationMaps}
    if not obj.is_a("IfcCovering"):
        check(contexts == {"MODEL_VIEW", "PLAN_VIEW", "ELEVATION_VIEW"}, obj.Name)
    aspects = {aspect.Name for mapping in kind.RepresentationMaps
               for aspect in mapping.HasShapeAspects}
    constituents = {c.Name for c in element.get_material(kind).MaterialConstituents}
    check(names == aspects == constituents, kind.Name)
    parameters = json.loads(element.get_pset(kind, "KMU_CustomPart", "Parameters"))
    if not obj.is_a("IfcCovering"):
        check((obj.OverallWidth, obj.OverallHeight) == (parameters["width"], parameters["height"]),
              "Outdated parameters " + obj.Name)
        mapped = {i.MappingSource for r in obj.Representation.Representations for i in r.Items
                  if i.is_a("IfcMappedItem")}
        check(mapped == set(kind.RepresentationMaps), "Outdated maps " + obj.Name)
    if obj.is_a("IfcWindow"):
        body, = [r.MappedRepresentation for r in kind.RepresentationMaps
                 if r.MappedRepresentation.ContextOfItems.TargetView == "MODEL_VIEW"]
        parts = sum(shape.get_volume(geom.create_shape(geom.settings(), item)) for item in body.Items)
        check(isclose(volume(obj), parts, abs_tol=.00001), "Frame hole lost when mapped " + obj.Name)
    if obj.is_a("IfcDoor"):
        plan, = [m.MappedRepresentation for m in kind.RepresentationMaps
                 if m.MappedRepresentation.ContextOfItems.TargetView == "PLAN_VIEW"]
        check(sum(item.is_a("IfcTrimmedCurve") or (item.is_a("IfcIndexedPolyCurve") and
                  any(s.is_a("IfcArcIndex") for s in item.Segments or ())) for item in plan.Items) == 2,
              "Expected two door swings")
    check(volume(obj) > 0, obj.Name)


def hall(folder, proposed):
    model = load(folder, "warehouse-reuse" if proposed else "warehouse-1928")
    walls = model.by_type("IfcWall")
    openings = model.by_type("IfcOpeningElement")
    windows = model.by_type("IfcWindow")
    check(len(walls) == 8 and len(openings) == 38, "Incomplete envelope")
    check(len(windows) == (35 if proposed else 36), "Wrong number of windows")
    check(not model.by_type("IfcCovering"), "Unexpected covering over exposed brick")
    positions = {}
    for wall in walls:
        check(element.get_material(wall).Name == "Brick", wall.Name)
        check(element.get_pset(wall, "Pset_WallCommon", "Status") == ["EXISTING"], wall.Name)
        depth = .51 if wall.Name.endswith("0") else .38
        length = 32 if wall.Name[-2] in "NS" else 14 - 2 * depth
        area = length * 4.20
        for link in wall.HasOpenings:
            opening = link.RelatedOpeningElement
            if opening.Name == "Bridge study":
                check(proposed and wall.Name == "Brick W1" and len(opening.HasFillings) == 1
                      and opening.HasFillings[0].RelatedBuildingElement.is_a("IfcDoor"),
                      "Portal is on the wrong wall or lacks its door")
                matrix = placement.get_local_placement(opening.ObjectPlacement)
                centre = tuple(round(v, 5) for v in (matrix @ [1.1, 0., 0., 1.])[:3])
                check(centre == (57., 7., 4.2), "Bridge must meet the centre of the west gable")
                check(isclose(volume(opening), 2.2 * 2.60 * (depth + .10), abs_tol=.001),
                      "Wrong bridge opening size")
                area -= 2.2 * 2.60
                continue
            fill, = opening.HasFillings
            window = fill.RelatedBuildingElement
            if opening.Name in ("S0-07", "N0-02"):
                door = window
                check(door.is_a("IfcDoor") and (door.OverallWidth, door.OverallHeight) == (3.60, 3.15),
                      "Loading bay dimensions")
                check_part(door, {"Framing", "Glazing" if proposed else "Boarding"})
                check(element.get_pset(door, "Pset_DoorCommon", "Status")
                      == (["NEW"] if proposed else ["EXISTING"]), door.Name)
                matrix = placement.get_local_placement(opening.ObjectPlacement)
                centre = tuple(round(v, 5) for v in (matrix @ [1.8, 0., 0., 1.])[:3])
                check(centre == (83., 0. if wall.Name == "Brick S0" else 14., 0.), door.Name)
                positions[centre] = (opening.GlobalId, door.GlobalId)
                radius = (1.8**2 + .53**2) / 1.06
                area -= 3.6 * 2.62 + radius**2 * asin(1.8/radius) - 1.8 * (radius - .53)
                continue
            check(window.is_a("IfcWindow"), opening.Name)
            check_part(window, {"Framing", "Glazing"})
            check(element.get_pset(window, "Pset_WindowCommon", "Status")
                  == (["NEW"] if proposed else ["EXISTING"]), window.Name)
            form = opening.Representation.Representations[0].Items[0].SweptArea.OuterCurve
            check(any(s.is_a("IfcArcIndex") for s in form.Segments), opening.Name)
            w, h = window.OverallWidth, window.OverallHeight
            check(w == 1.60 and h == (2.8 if depth == .51 else 3.0), window.Name)
            arch_area = w * (h - w/2) + pi*w*w/8
            check(isclose(volume(opening), arch_area * (depth + .10), abs_tol=.001),
                  "Wrong arch cut " + opening.Name)
            area -= arch_area
            matrix = placement.get_local_placement(opening.ObjectPlacement)
            centre = tuple(round(v, 5) for v in (matrix @ [w/2, 0., 0., 1.])[:3])
            check(centre not in positions, "Duplicate window position")
            check(placement.get_local_placement(window.ObjectPlacement).round(5).tolist()
                  == matrix.round(5).tolist(), "Filling placement " + window.Name)
            positions[centre] = (opening.GlobalId, window.GlobalId)
        check(isclose(volume(wall), area * depth, abs_tol=.006), "Net masonry " + wall.Name)
    check(len(positions) == len(windows) + 2, "Missing door or window")
    return positions


def doors(folder, width):
    model = load(folder, "glazed-doors")
    wall, = model.by_type("IfcWall")
    canopy, = model.by_type("IfcCovering")
    check_part(canopy, {"Frame", "Glass"})
    check(isclose(volume(wall), .38 * (6 * 4 - 2 * width * 2.50)), "Door cuts")
    records = set()
    for door in model.by_type("IfcDoor"):
        check_part(door, {"Lining", "Framing", "Glazing"})
        check(door.OverallWidth == width and door.OperationType == "DOUBLE_DOOR_SINGLE_SWING",
              door.Name)
        check(0 < element.get_pset(door, "Pset_DoorCommon", "GlazingAreaFraction") < 1,
              "Glazing area")
        fill, = door.FillsVoids
        opening = fill.RelatingOpeningElement
        check(opening.VoidsElements[0].RelatingBuildingElement == wall, opening.Name)
        check(isclose(volume(opening), .48 * width * 2.5), "Stale door void")
        p = placement.get_local_placement(door.ObjectPlacement)
        records.add((door.GlobalId, door.Tag, round(p[0, 3]+width/2, 5)))
    check(len(records) == 2 and len(model.by_type("IfcDoorType")) == 1, "Door instances")
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("--wide", type=Path)
    args = parser.parse_args()
    before = hall(args.directory, False)
    after = hall(args.directory, True)
    check(before.keys() - after.keys() == {(57., 7., 5.)} and not after.keys() - before.keys(),
          "Expected just the original west gable window at the bridge")
    for point, (opening, window) in after.items():
        old_opening, old_window = before[point]
        check(old_opening == opening and old_window != window, "Lost opening or reused window ID")
    original = doors(args.directory, 1.35)
    if args.wide:
        check(original == doors(args.wide, 1.50), "Door identity, marks or centres changed")
    print("Checked IFC4, two retained loading bays, 36 original windows, 35 replacements, centred portal, doors and canopy.")


if __name__ == "__main__":
    main()

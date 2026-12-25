"""Prepare the unconnected practice geometry for Chapters 97–98.

Save this file at the root of the extracted examples package and run it there.
The output is a new file. No model on disk is edited.
Licence: GPL-3.0-or-later.
"""
import argparse
from pathlib import Path
import sys

import ifcopenshell
import ifcopenshell.api.root
import ifcopenshell.api.system
import ifcopenshell.util.element as element
import ifcopenshell.util.system as system


def branch(build):
    """The last bay of the floor, isolated, without any ports or demand."""
    c = build.C
    m = c.new_model("Chapter 97 · two-terminal practice")
    level = c.storey(m, "Level 1")
    main = c.element_type(m, "IfcDuctSegmentType", "SD-RECT-500x300", "RIGIDSEGMENT")
    side = c.element_type(m, "IfcDuctSegmentType", "SD-RECT-300x200", "RIGIDSEGMENT")
    junction = c.element_type(m, "IfcDuctFittingType", "DF-JUNCTION-500", "JUNCTION")
    grille = c.element_type(m, "IfcAirTerminalType", "AT-DIFF-600", "DIFFUSER")
    z = 7.35
    c.segment(m, "IfcDuctSegment", main, level, (38.3, 8, z), (41.7, 8, z), (.5, .3), "Inlet")
    c.box(m, "IfcDuctFitting", junction, level, (42, 8, z - .15), (.6, .6, .3), "Junction")
    for name, y1, y2 in [("A", 7.7, 2.5), ("B", 8.3, 13.5)]:
        c.segment(m, "IfcDuctSegment", side, level, (42, y1, z), (42, y2, z), (.3, .2), "Branch " + name)
        c.box(m, "IfcAirTerminal", grille, level, (42, y2, z - .25), (.6, .6, .05), "Terminal " + name)
    supply = build.system(m, "Office supply air", "VENTILATION")
    ifcopenshell.api.system.assign_system(m, products=m.by_type("IfcDistributionElement"), system=supply)
    return m


def floor(build, path):
    """Add only the 45 replacement bodies to the reader's cleared, assigned fork."""
    m = ifcopenshell.open(str(path))
    systems = m.by_type("IfcDistributionSystem")
    expected = {
        "Office supply air": ("VENTILATION", 60),
        "Office extract air": ("EXHAUST", 5),
        "Shop supply air": ("VENTILATION", 3),
        "Car park extract": ("EXHAUST", 3),
        "Apartment ventilation": ("VENTILATION", 12),
    }
    actual = {s.Name: (s.PredefinedType, len(element.get_grouped_by(s))) for s in systems}
    if len(systems) != len(expected) or actual != expected:
        raise ValueError(f"Check the five systems after clearing Level 1. Expected {expected}, found {actual}")
    supply = next(s for s in systems if s.Name == "Office supply air")
    risers = [e for e in m.by_type("IfcDuctSegment") if e.Name == "Supply riser"]
    if len(risers) != 1 or supply not in system.get_element_systems(risers[0]):
        raise ValueError("Check the office supply system and the supply riser in the working copy")
    if m.by_type("IfcDistributionPort") or m.by_type("IfcDuctFitting"):
        raise ValueError("This exercise needs the unconnected MEC-01 copy before placing any fittings")
    elements = m.by_type("IfcDuctSegment") + m.by_type("IfcAirTerminal")
    if any((e.Name or "").startswith(("Level 1 supply", "Level 1 diffuser")) for e in elements):
        raise ValueError("The old Level 1 supply is still present. Check the cleared copy")
    if len(m.by_type("IfcDuctSegment")) != 39 or len(m.by_type("IfcAirTerminal")) != 28:
        raise ValueError("Expected 39 retained ducts and 28 terminals. Recheck the deletion")
    # Use exactly the reference build's occurrence geometry and system assignment.
    # Strip every generated pair before writing, leaving the port exercise to the reader.
    build.level1_supply(m, supply)
    ports = m.by_type("IfcDistributionPort")
    if len(ports) != 90:
        raise ValueError("Unexpected reference network. Check the version of the example files")
    for port in ports:
        if system.get_connected_port(port):
            ifcopenshell.api.system.disconnect_port(m, port=port)
        ifcopenshell.api.root.remove_product(m, product=port)
    return m


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new .ifc path")
    parser.add_argument("--cleared", type=Path, help="cleared Chapter 98 copy (omit for Chapter 97)")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".ifc" or args.output.exists():
        parser.error("Choose a new .ifc file. Existing files are never replaced")
    module = Path("project/harbour-mec/build").resolve()
    if not (module / "s02_systems.py").is_file():
        parser.error("Run from the root of the trusted book examples with project/harbour-mec/build")
    sys.path.insert(0, str(module))
    import s02_systems as build

    model = floor(build, args.cleared) if args.cleared else branch(build)
    if model.by_type("IfcDistributionPort") or model.by_type("IfcRelConnectsPorts"):
        raise ValueError("The starter should contain no ports or pairs")
    with args.output.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(model.to_string())
    print(f"{args.output.resolve()} · {len(model.by_type('IfcDuctFitting'))} fittings · 0 ports")


if __name__ == "__main__":
    main()

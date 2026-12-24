"""Look up one KMU IfcDoor.Name in an IFC. Exit 0 for one match, 1 otherwise, 2 on error."""
import argparse
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("mark")
    args = parser.parse_args()
    print("IFC", args.file.resolve(), flush=True)
    try:
        import ifcopenshell

        if not args.file.is_file() or not args.mark.strip():
            raise ValueError("Supply a readable IFC file and a non-empty mark.")
        model = ifcopenshell.open(str(args.file))
        matches = [door for door in model.by_type("IfcDoor") if door.Name == args.mark]
    except (ImportError, OSError, RuntimeError, ValueError) as error:
        print("No check completed.", error, file=sys.stderr)
        return 2
    print(args.mark, len(matches), "matching doors")
    for door in matches:
        print(door.GlobalId, door.Name)
    return 0 if len(matches) == 1 else 1


if __name__ == "__main__":
    raise SystemExit(main())

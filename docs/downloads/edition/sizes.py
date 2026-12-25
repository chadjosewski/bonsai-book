"""Chapter 99. Read a copy of the connected mechanical model."""
from pathlib import Path
import sys
import hashlib
import re
from collections import defaultdict
import ifcopenshell
import ifcopenshell.util.element as U
import ifcopenshell.util.system as S

path = Path(sys.argv[1]).resolve(strict=True)
print(path, hashlib.sha256(path.read_bytes()).hexdigest())
model = ifcopenshell.open(str(path))

# The project's velocity limits, in m/s, by where the duct runs: one table, used by the check and
# by the sizing below. They're this project's assumptions, not a standard.
LIMITS = {"riser": 6.0, "ceiling": 5.0}

def limit(element):
    return LIMITS["riser"] if "riser" in element.Name.lower() else LIMITS["ceiling"]

def upstream(element):
    """The element the air comes from: the one connected to this element's inlet (SINK) port."""
    inlets = [S.get_connected_port(p) for p in S.get_ports(element) if p.FlowDirection == "SINK"]
    inlets = [p for p in inlets if p]
    if len(inlets) > 1:
        raise ValueError(f"{element.Name} has {len(inlets)} connected inlets: which way does the air come?")
    return S.get_port_element(inlets[0]) if inlets else None

flow, unknown = defaultdict(float), []
for terminal in model.by_type("IfcAirTerminal"):
    q = U.get_pset(terminal, "Pset_AirTerminalOccurrence", "AirFlowRate")
    if q is None:
        unknown.append(terminal.Name)        # no airflow is unknown, not zero: report it
        continue
    element, seen = terminal, set()
    while element is not None:
        if element.id() in seen:
            raise ValueError(f"The path from {terminal.Name} loops back to {element.Name}")
        seen.add(element.id())
        flow[element] += q
        element = upstream(element)

def section(element):
    """The duct's section in m²: from its type's Pset_DuctSegmentTypeCommon if it has one, or else from
    a type name that follows the convention exactly (SD-RECT-500x300, in mm). Anything else stops."""
    kind = U.get_type(element)
    common = U.get_pset(kind, "Pset_DuctSegmentTypeCommon") or {}
    w, h = common.get("NominalDiameterOrWidth"), common.get("NominalHeight")
    if w and h:
        return w * h
    match = re.fullmatch(r"SD-RECT-(\d+)x(\d+)", kind.Name)
    if not match:
        raise ValueError(f"{element.Name}: no size in {kind.Name}'s properties or name")
    return int(match[1]) / 1000 * int(match[2]) / 1000

print(f"{'Segment':<30}{'Flow (m³/h)':>12}{'Size':>10}{'v (m/s)':>9}")
for element in sorted((e for e in flow if e.is_a("IfcDuctSegment")), key=lambda e: -flow[e]):
    v = flow[element] / section(element)
    note = f"  over {limit(element):g}" if v > limit(element) else ""
    print(f"{element.Name:<30}{flow[element] * 3600:>12.0f}{U.get_type(element).Name[8:]:>10}{v:>9.1f}{note}")

print(f"{len(unknown)} air terminals with no airflow:", unknown)
expected = [e for e in model.by_type("IfcFlowSegment") + model.by_type("IfcFlowFitting") if e.is_a("IfcDuctSegment") or e.is_a("IfcDuctFitting")]
portless = sorted(e.Name for e in expected if not S.get_ports(e))
print(f"{len(portless)} ducts and fittings with no ports at all")
open_ends = [p for e in model.by_type("IfcDistributionFlowElement") for p in S.get_ports(e)
             if not S.get_connected_port(p)]
print(f"{len(open_ends)} unconnected ports:", sorted({S.get_port_element(p).Name for p in open_ends}))

# Suggest a size for each main: the narrowest standard width, at the same 300 mm depth, within its limit
for element in sorted((e for e in flow if e.Name.startswith("Level 1 supply main")), key=lambda e: e.Name):
    width = next((w for w in range(200, 1300, 100) if flow[element] / (w / 1000 * 0.3) <= limit(element)), None)
    print(f"{element.Name}: {f'{width}x300' if width else 'wider than 1200 mm: for the engineer'}")

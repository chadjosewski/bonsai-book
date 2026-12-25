"""From a copy of project/, run python harbour-mec/bridge.py [diffuser GlobalId].
Read-only handover check. Python 3.13, IfcOpenShell, IfcTester, RDFLib and pandas.
"""
import sys
from pathlib import Path

import ifcopenshell
import ifcopenshell.util.element as element
from ifctester import ids
import pandas
from rdflib import Graph, Literal


def check(path):
    model = ifcopenshell.open(str(path))
    test = ids.open("harbour/ids/RHQ-handover.ids")
    test.validate(model)
    results = [(len(s.failed_entities), len(s.applicable_entities)) for s in test.specifications]
    print(path.name, "failed/applicable", results)
    return model, results


def main(guid):
    base = Path("harbour-mec")
    before, missing = check(base / "MEC-02-systems.ifc")
    model, populated = check(base / "MEC-03-handover.ifc")
    if missing != [(13, 13), (2, 2)] or populated != [(0, 13), (0, 2)]:
        raise ValueError("Wrong input pair or unexpected handover result")
    for source in (before, model):
        unit = next(e for e in source.by_type("IfcUnitaryEquipment") if e.Name == "AHU-01")
        data = element.get_pset(unit, "Pset_ManufacturerOccurrence") or {}
        print(unit.Name, data.get("SerialNumber", "missing"), data.get("BarCode", "missing"))
    graph = Graph().parse(base / "brick/RHQ-mechanical.ttl")
    trend = pandas.read_csv(base / "brick/RHQ-trend-2028-01-10.csv", parse_dates=["timestamp"])
    rows = list(graph.query("""
        PREFIX brick: <https://brickschema.org/schema/Brick#>
        PREFIX ref: <https://brickschema.org/schema/Brick/ref#>
        SELECT DISTINCT ?source ?zone ?series WHERE {
            ?diffuser ref:hasExternalReference/ref:ifcGlobalID ?guid .
            ?source brick:feeds ?diffuser .
            ?diffuser brick:feeds ?zone .
            { ?zone brick:hasPoint ?sensor } UNION { ?source brick:hasPoint ?sensor }
            ?sensor a ?kind ; ref:hasExternalReference/ref:hasTimeseriesId ?series .
            FILTER (?kind IN (brick:Zone_Air_Temperature_Sensor, brick:Supply_Air_Temperature_Sensor))
        } ORDER BY ?series""", initBindings={"guid": Literal(guid)}))
    if not rows:
        raise SystemExit("No matching diffuser. Check the MEC-03 GlobalId and graph revision.")
    print(model.by_guid(guid).Name)
    hours = trend[(trend.timestamp.dt.day_of_week < 5) & trend.timestamp.dt.hour.between(8, 18)]
    for row in rows:
        values = hours[str(row.series)]
        print(str(row.source).split("#")[-1], str(row.zone).split("#")[-1],
              str(row.series), int((values > 24).sum()), "working hours above 24 C")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2kjTO_QoTOFvznJs4hI8Tw")

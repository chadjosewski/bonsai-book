"""Read the supplied Brick graph and the small study layer. No server or model writes."""
from pathlib import Path
import csv
from rdflib import Graph, Namespace
from pxr import Usd

g = Graph().parse("RHQ-mechanical.ttl", format="turtle")
site = Namespace("urn:rheinhafen-quarter#")
query = """
PREFIX b: <https://brickschema.org/schema/Brick#>
PREFIX r: <https://brickschema.org/schema/Brick/ref#>
SELECT ?ahu ?unit ?outlet ?zone ?sensor ?series WHERE {
 ?ahu b:feeds ?outlet ; r:hasExternalReference/r:ifcGlobalID ?unit .
 ?outlet r:hasExternalReference/r:ifcGlobalID ?diffuser ; b:feeds ?zone .
 ?zone a b:HVAC_Zone ; b:hasPoint ?sensor .
 ?sensor r:hasExternalReference/r:hasTimeseriesId ?series .
}"""
from rdflib import Literal
terminal = "2kjTO_QoTOFvznJs4hI8Tw"
def resolve(key):
    return list(g.query(query, initBindings={"diffuser": Literal(key)}))


match, = resolve(terminal)
assert not resolve("Level 3 diffuser south 4")
assert str(match.unit) == "3lafTKk_5T0BHaOuVS21UA"
assert str(match.series) == "level3_zat"
print(*match)
print("No match by name")
study = Usd.Stage.Open("study.usda")
for key, node, guid in [("Air", match.ahu, str(match.unit)), ("South4", match.outlet, terminal),
                        ("Zone", match.zone, None), ("Point", match.sensor, None)]:
    p = study.GetPrimAtPath("/Study/"+key)
    assert p.GetAttribute("study:brick").Get() == str(node)
    assert p.GetAttribute("ifc:globalId").Get() == guid
assert study.GetPrimAtPath("/Study/Point").GetAttribute("study:series").Get() == str(match.series)
assert not list(g.query("""PREFIX r: <https://brickschema.org/schema/Brick/ref#>
SELECT ?id WHERE { ?zone r:hasExternalReference/r:ifcGlobalID ?id }""", initBindings={"zone":match.zone}))
print("Hold room identity")
with open("RHQ-trend-2028-01-10.csv", newline="") as src:
    values = {r["timestamp"]:r[str(match.series)] for r in csv.DictReader(src)}

# Synthetic register history. All clocks use the trend file's naive local time.
with open("history.csv", newline="") as src:
    history = list(csv.DictReader(src))


def owner(t, arrived, register):
    rows = [r for r in register if r["series"] == str(match.series) and r["from"] <= t < r["until"]]
    if len(rows) != 1:
        print(t, arrived, "QUARANTINE", len(rows), "owners")
        return None
    r = rows[0]
    print(t, arrived, values[t], r["asset"], r["label"])
    return r["asset"]


day = "2028-01-10T"
assert owner(day+"12:00:00",day+"12:01:00",history) == "Z3-A"
assert owner(day+"14:00:00",day+"14:01:00",history) == "Z3-B"
assert owner(day+"13:00:00",day+"14:04:00",history) == "Z3-A"
extra = dict(history[-1], asset="Z3-C")
assert owner(day+"14:00:00",day+"14:05:00",history+[extra]) is None
assert owner(day+"14:00:00",day+"14:06:00",history[:-1]) is None
assert owner(day+"14:00:00",day+"14:07:00",history) == "Z3-B"

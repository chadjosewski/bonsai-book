"""Run python check.py after extracting returns.zip. No input file is written."""
import csv
from pathlib import Path
import ifcopenshell as F
import ifcopenshell.util.element as U
from ifctester import ids

f = F.open("doors.ifc")
ds = {d.GlobalId: d for d in f.by_type("IfcDoor")}
types = {g:U.get_type(d).GlobalId for g,d in ds.items()}
before = {g:d.Tag for g,d in ds.items()}
rules = ids.open("rating.ids")
rules.validate(f)
spec, = rules.specifications
print("Applicable", len(spec.applicable_entities), "failed", sorted(d.Tag for d in spec.failed_entities))
assert len(spec.applicable_entities)==5 and sorted(d.Tag for d in spec.failed_entities)==["001","004","005"]
spec.applicability[0].name = "IFCWINDOW"
rules.validate(f)
assert not spec.applicable_entities and not spec.status
print("Rejected zero applicable windows")


def review(name):
    with Path(name).open(encoding="utf-8-sig") as fp:
        rows = list(csv.DictReader(fp))
    errors = []
    if len(rows) != len(ds) or {r["GlobalId"] for r in rows} != set(ds):
        errors.append("duplicate or missing identity")
    if any(r["unit"]!="mm" or r["width"]!="1000" for r in rows):
        errors.append("changed dimension or unit")
    if any(len(r["Tag"])!=3 or not r["Tag"].isdigit() for r in rows) or len({r["Tag"] for r in rows})!=len(rows):
        errors.append("invalid or duplicate mark")
    print(name,errors or "ready")
    return errors,{r["GlobalId"]:r["Tag"] for r in rows}


assert len(review("reject.csv")[0])==3
for name in ("change.csv","clean.csv"):
    errors, changes = review(name)
    if errors:
        raise ValueError(errors)
    if name=="change.csv":
        assert [(before[g],v) for g,v in changes.items() if v!=before[g]]==[("003","103")]
    for g,value in changes.items():
        f.by_guid(g).Tag=value
    f=F.file.from_string(f.to_string())
    assert {d.GlobalId:U.get_type(d).GlobalId for d in f.by_type("IfcDoor")}==types
    assert {d.GlobalId:d.Tag for d in f.by_type("IfcDoor")}==changes
assert {d.GlobalId:d.Tag for d in f.by_type("IfcDoor")}==before
print("Five marks restored. Type identities unchanged.")

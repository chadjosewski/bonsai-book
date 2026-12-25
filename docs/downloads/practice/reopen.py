"""Check one relocated drawing folder. Only the local training sheet is regenerated."""
from pathlib import Path
from hashlib import sha256
import csv
import json
import sys
from collections import Counter

root=Path(__file__).resolve().parent
checks=json.loads((root/"issue.json").read_text())
missing=[]
for name,entry in checks.items():
    p=root/name
    if not p.exists() or sha256(p.read_bytes()).hexdigest()!=entry["digest"]:
        print("HOLD",name,entry["effect"])
        missing.append(name)
if missing:
    sys.exit(1)
with (root/"schedules/KG334-occurrences.csv").open(encoding="utf-8-sig") as f:
    rows=list(csv.DictReader(f))
print(len(rows),"source rows")
groups=Counter(r["Type"] for r in rows)
out=root/"return"
out.mkdir(exist_ok=False)
with (out/"groups.csv").open("x",newline="") as g:
    csv.writer(g).writerows(sorted(groups.items()))
assert (out/"groups.csv").read_text()==(root/"reference/groups.csv").read_text()
# Recompose the relative layout links at a new depth. Keep the artwork native.
page=(root/"layouts/study.svg").read_text(encoding="utf8")
(out/"study.svg").write_bytes(page.replace('titleblocks/KMU-A1.svg','../layouts/titleblocks/KMU-A1.svg').encode())
assert (out/"study.svg").read_text(encoding="utf8").replace("../layouts/titleblocks/","titleblocks/")==(root/"reference/study.svg").read_text(encoding="utf8")
print("Reissued",len(groups),"groups and study.svg")

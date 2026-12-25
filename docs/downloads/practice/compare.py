"""Compare a composed C01 layer to the readings and an independently recorded client row."""
from pxr import Usd
from pathlib import Path
import csv
import sys
import hashlib
import json
from pilot import screen

path = Path(sys.argv[1]).resolve()
base = path.with_name("MBR-C01.usdc")
def digest():
    return [hashlib.sha256(p.read_bytes()).hexdigest() for p in (path, base)]


def read():
    s = Usd.Stage.Open(str(path))
    s.Reload()
    meta = s.GetRootLayer().customLayerData
    assert meta["twin:model"] == base.name
    t = meta["twin:moment"]
    with open("readings.csv",newline="") as src:
        row, = (x for x in csv.DictReader(src) if x["time"] == t)
    val = float(row["LT-1005"])
    keys = {"LT-1005":"0uDzePIbrT1Ae48lTAyI4v", "V-103":"00qr1JIu5JchXMDrVjsUGu",
            "LT-1007":"3o9LCz82XVHes1dnGV5ZW7"}
    seen = {}
    for p in s.Traverse():
        tag = p.GetAttribute("ifc:tag").Get()
        if tag in keys:
            assert tag not in seen and p.GetAttribute("ifc:globalId").Get() == keys[tag]
            seen[tag] = p
    assert seen.keys() == keys.keys()
    sensor = seen["LT-1005"]
    result = dict(time=t, tag="LT-1005", asset=keys["LT-1005"], path=str(sensor.GetPath()),
                  unit=sensor.GetAttribute("twin:unit").Get(), value=sensor.GetAttribute("twin:value").Get(),
                  state=sensor.GetAttribute("twin:status").Get())
    assert result["unit"] == "%" and abs(result["value"]-val)<.005
    assert result["state"] == screen(dict(source=t,value=val),t)
    return result


def compare(a,b):
    return [k for k in a if (abs(a[k]-b[k])>=.005 if k=="value" else a[k]!=b[k])]


initial = digest()
good = read()
print(json.dumps(good))
assert compare(good,dict(good,value=good["value"]+1)) == ["value"]
assert compare(good,dict(good,state="unknown")) == ["state"]
assert compare(good,dict(good,asset="unmapped")) == ["asset"]
restored = read()
assert not compare(good,restored) and initial == digest()
print("Three mock mismatches detected. Reloaded original. Base and layer unchanged.")
if len(sys.argv) == 3:
    fields = compare(restored,json.loads(Path(sys.argv[2]).read_bytes()))
    if fields:
        raise SystemExit("Hold "+str(fields))
    print("Fields agree. Record client, version, capture and operator separately.")

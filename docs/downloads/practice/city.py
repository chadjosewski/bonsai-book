"""Independent reader for the two simple solids of the RHQ context exercise, Python standard library."""
from collections import Counter
import json
import math
import sys
from pathlib import Path

model=json.loads(Path(sys.argv[1]).read_bytes())
tr=model["transform"]
v=[[p*s+t for p,s,t in zip(point,tr["scale"],tr["translate"])] for point in model["vertices"]]
assert model["metadata"]["referenceSystem"].endswith("/25832")
for mark in [(451560,5429027.5,107.5),(451607.96133,5429025.57367,107.5),(451560.67421,5429044.28647,107.5)]:
    assert min(math.dist(mark,p) for p in v)<.002, mark
expected={"3pkCYzE49VFv0IQ_Ot2CP3":(806.4,25.03),"23_NSV_AzMH84RzZmZt5vI":(549.2,11.68)}
assert model["CityObjects"].keys()==expected.keys()
for key,(foot,height) in expected.items():
    geom,=model["CityObjects"][key]["geometry"]
    assert geom["type"]=="Solid" and str(geom["lod"])=="1"
    shell,=geom["boundaries"]
    edges=Counter()
    rings=[]
    for face in shell:
        ring,=face
        assert len(set(ring))==len(ring)>=3 and all(0<=i<len(v) for i in ring)
        rings.append(ring)
        edges.update(zip(ring,ring[1:]+ring[:1]))
    assert all(n==edges[b,a]==1 for (a,b),n in edges.items()),"missing or reversed face"
    levels={round(v[i][2],3) for ring in rings for i in ring}
    assert levels=={107.5,round(107.5+height,3)}
    bottom,=[r for r in rings if all(v[i][2]==107.5 for i in r)]
    xy=[(v[i][0]-451560,v[i][1]-5429027.5) for i in bottom]
    area=-sum(x*b-y*a for (x,y),(a,b) in zip(xy,xy[1:]+xy[:1]))/2
    assert abs(area-foot)<.1,(key,area)
    print(key,len(shell),"faces",round(area,3),"m2",height,"m")

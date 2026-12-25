"""Run with a copy of ARC-28-sustainability.ifc, bridge-ids.txt and a NEW output folder."""
from pathlib import Path
import sys
import json
import math
import fiona
import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as E
import ifcopenshell.util.geolocation as G
import numpy as np
from pyproj import Transformer
from shapely.geometry import Polygon, box, MultiPolygon, shape, mapping
from shapely.ops import unary_union, transform
from shapely import set_precision

HALL = "23_NSV_AzMH84RzZmZt5vI"
SHED = "2iOX_DfAzJWgUnSFcCtZnE"
controls=[(0,0,451560,5429027.5),(48,0,451607.96133,5429025.57367),(0,16.8,451560.67421,5429044.28647)]
phases={"survey":{"EXISTING","DEMOLISH"},"proposal":{"EXISTING","NEW"}}
web=Transformer.from_crs(25832,4326,always_xy=True)
back=Transformer.from_crs(4326,25832,always_xy=True)
settings=ifcopenshell.geom.settings()
settings.set("use-world-coords",True)


def select(status,phase,excluded):
    if status not in (["EXISTING"],["DEMOLISH"],["NEW"]):
        return "review"
    if excluded or status[0] not in phases[phase]:
        return "exclude"
    return "include"


def project(f,x,y):
    return tuple(float(v) for v in G.auto_xyz2enh(f,float(x),float(y),0)[:2])


def main():
    f=ifcopenshell.open("ARC-28-sustainability.ifc")
    folder=Path(sys.argv[1])
    folder.mkdir()
    deny=set(Path("bridge-ids.txt").read_text().split())
    for key in deny:
        f.by_guid(key)
    checks=[]
    for x,y,e,n in controls:
        actual=project(f,x,y)
        checks.append([x,y,*actual,math.dist(actual,(e,n))])
        if checks[-1][-1]>.002:
            raise ValueError(checks[-1])
    members=sorted(E.get_decomposition(f.by_guid(HALL)),key=lambda o:o.id())
    features=[]
    audit=["phase,identity,status,decision"]
    for phase in phases:
        triangles=[]
        z=[]
        included=set()
        for obj in members:
            if not (obj.is_a("IfcWall") or (obj.is_a("IfcSlab") and E.get_predefined_type(obj)=="ROOF")):
                continue
            status=E.get_pset(obj,"Pset_"+obj.is_a()[3:]+"Common","Status")
            action=select(status,phase,obj.GlobalId in deny)
            audit.append(f"{phase},{obj.GlobalId},{str(status).replace(',', '/')},{action}")
            if action!="include":
                continue
            included.add(obj.GlobalId)
            solid=ifcopenshell.geom.create_shape(settings,obj)
            v=np.reshape(solid.geometry.verts,(-1,3))
            z.extend(v[:,2])
            for face in np.reshape(solid.geometry.faces,(-1,3)):
                poly=Polygon(v[face,:2])
                if poly.area>1e-7:
                    triangles.append(poly)
        (folder/"selection.csv").write_text("\n".join(audit)+"\n")
        if any(row.endswith(",review") for row in audit):
            raise ValueError("Missing or ambiguous phase. Inspect selection.csv")
        if (SHED in included)!=(phase=="survey"):
            raise ValueError("Shed in wrong issue")
        local=set_precision(unary_union(triangles),.00001).simplify(.000001)
        print(phase,"roof and wall projection",round(local.area,4),"beyond ground walls",
              round(local.difference(unary_union([box(57,0,89,14)]+([box(77,14,89,19.5)] if phase=="survey" else []))).area,4))
        features.append((phase,HALL,local,min(z),max(z)))
    # One raised podium, a real courtyard hole, and a detached wing in the same feature.
    parts=MultiPolygon([box(100,0,110,10).difference(box(102,2,106,6)),box(113,0,116,4)])
    features.append(("test","POD-01",parts,3.,11.))
    schema={"geometry":"MultiPolygon","properties":{"issue":"str","identity":"str","base_m":"float","top_m":"float","height_m":"float","area_m2":"float"}}
    collection=[]
    with fiona.open(folder/"hall.gpkg","w",driver="GPKG",layer="envelopes",crs="EPSG:25832",schema=schema) as dst:
        for issue,key,local,low,high in features:
            if local.geom_type=="Polygon":
                local=MultiPolygon([local])
            projected=transform(lambda x,y:project(f,x,y),local)
            props=dict(issue=issue,identity=key,base_m=float(low),top_m=float(high),height_m=float(high-low),area_m2=local.area)
            dst.write(dict(geometry=mapping(projected),properties=props))
            collection.append(dict(type="Feature",properties=props,geometry=mapping(transform(web.transform,projected))))
    with fiona.open(folder/"hall.gpkg",layer="controls",driver="GPKG",mode="w",crs="EPSG:25832",
                    schema={"geometry":"Point","properties":{"grid":"str"}}) as dst:
        for key,(_,_,e,n,_) in zip(("A/1","A/7","D/1"),checks):
            dst.write(dict(geometry=dict(type="Point",coordinates=(e,n)),properties=dict(grid=key)))
    (folder/"hall.geojson").write_text(json.dumps(dict(type="FeatureCollection",features=collection)))
    print("Wrote",folder,"in projected metres and web longitude, latitude")
    verify(folder)


def verify(folder):
    with fiona.open(folder/"hall.gpkg",layer="controls") as c:
        assert len(c)==3 and c.crs.to_epsg()==25832
        for feature,(_,_,e,n) in zip(c,controls):
            assert math.dist(feature.geometry.coordinates,(e,n))<.002
    with fiona.open(folder/"hall.gpkg",layer="envelopes") as src:
        assert len(src)==3
        data=json.loads((folder/"hall.geojson").read_text())["features"]
        for row,item in zip(src,data):
            g=shape(row.geometry)
            other=transform(back.transform,shape(item["geometry"]))
            assert g.is_valid and abs(g.area-row.properties["area_m2"])<.002,(g.is_valid,g.area,row.properties)
            assert g.symmetric_difference(other).area<.002
            if row.properties["identity"]=="POD-01":
                assert len(g.geoms)==2 and sum(len(a.interiors) for a in g.geoms)==1
                assert abs(g.area-96)<.001 and row.properties["height_m"]==8
            else:
                assert row.properties["identity"]==HALL
                shed=shape(dict(type="Point",coordinates=(451641.617,5429040.235)))
                assert g.contains(shed)==(row.properties["issue"]=="survey")
    print("Controls, projection, courtyard, wing and shed passed")


if __name__=="__main__":
    if len(sys.argv)==3 and sys.argv[1]=="--check":
        verify(Path(sys.argv[2]))
    else:
        main()

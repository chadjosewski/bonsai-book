"""External Python 3.13. Extract the guarded build and exercise it on an empty project."""
from pathlib import Path
import sys
import hashlib
import ifcopenshell as F
import ifcopenshell.validate
from corner_curtain_wall.core import CornerError, add_corner_curtain_wall


def build(f,outline):
    return add_corner_curtain_wall(f,f.by_type("IfcBuildingStorey")[0],outline,3.4,
                                   f.by_type("IfcMemberType")[0],f.by_type("IfcPlateType")[0])


def count(f):
    return len(f.by_type("IfcCurtainWall"))


def main():
    src=Path("corner-start.ifc")
    original=hashlib.sha256(src.read_bytes()).hexdigest()
    f=F.open(src)
    outline=[(0,6),(0,0),(12,0)]
    incoming={o.GlobalId:o.Name for o in f.by_type("IfcRoot")}
    f.begin_transaction()
    try:
        build(f,outline)
        f.by_type("IfcProject")[0].Name="Outside permitted edit"
        if any(f.by_guid(g).Name!=name for g,name in incoming.items()):
            raise RuntimeError("existing object renamed")
    except RuntimeError as exc:
        f.discard_transaction()
        print("Rolled back",exc)
    else:
        raise AssertionError("Scope check failed")
    assert not count(f) and all(f.by_guid(g).Name==name for g,name in incoming.items())
    f.begin_transaction()
    identity=build(f,outline).GlobalId
    f.end_transaction()
    assert count(f)==1
    f.undo()
    assert count(f)==0
    f.redo()
    assert f.by_guid(identity) and count(f)==1
    f=F.file.from_string(f.to_string())
    for guide in (outline,outline[::-1]):
        before=f.to_string()
        try:
            build(f,guide)
        except CornerError as exc:
            assert "already" in str(exc)
        else:
            raise AssertionError("Second corner accepted")
        assert before==f.to_string()
    log=F.validate.json_logger()
    F.validate.validate(f,log)
    assert not [s for s in log.statements if s["level"]=="ERROR"]
    print("After rollback, build, undo, redo and reload",count(f),identity,"duplicates refused")
    with Path("corner-result.ifc").open("x",encoding="utf-8") as out:
        out.write(f.to_string())
    assert F.open("corner-result.ifc").by_guid(identity)
    assert hashlib.sha256(src.read_bytes()).hexdigest()==original


if __name__=="__main__":
    main()

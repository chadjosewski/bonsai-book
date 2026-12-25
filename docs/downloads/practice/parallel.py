"""Run with Python, Git and IfcOpenShell from a fresh folder with 28-validated.ifc."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import subprocess
import ifcopenshell
from ifcopenshell.util.element import get_pset, get_type
from ifcopenshell.api.pset import edit_pset

source=Path("28-validated.ifc")
digest=sha256(source.read_bytes()).hexdigest()
ids=["3XjJ8KtRrJou0wOOCp23KG","3Uqp0O$2fQdgBjVs4nNrab"]


def values(file):
    return [get_pset(file.by_guid(g),"Pset_WallCommon","FireRating") for g in ids]


def revise(file, shared, value):
    wall=file.by_guid(ids[0])
    owner=get_type(wall) if shared else wall
    pset=get_pset(owner,"Pset_WallCommon",should_inherit=False)
    edit_pset(file,pset=file[pset["id"]],properties={"FireRating":value})


with TemporaryDirectory() as folder:
    work=Path(folder)
    def git(*args,author="Coordinator",binary=False):
        data=subprocess.check_output(["git","-c","user.name="+author,"-c","user.email=exercise@example.invalid",
                   "-c","commit.gpgsign=false","-c","core.autocrlf=false",*args],cwd=work)
        return data if binary else data.decode().strip()
    doc=work/"copy.ifc"
    ifcopenshell.open(source).write(str(doc))
    base_digest=sha256(doc.read_bytes()).hexdigest()
    git("init","-q","-b","base")
    git("add","copy.ifc")
    git("commit","-qm","Start")
    assert values(ifcopenshell.open(doc))==["REI 120","REI 90"]
    for key,shared in [("Type",True),("Local",False)]:
        git("switch","-qc",key,"base")
        f=ifcopenshell.open(doc)
        revise(f,shared,key.upper()+"-TEST")
        f.write(str(doc))
        git("commit","-qam",key,author=key)
    print(git("merge","--no-ff","-m","Study only","Type"))
    merged=ifcopenshell.open(doc)
    print("Reopened",values(merged))
    assert values(merged)==["LOCAL-TEST","TYPE-TEST"]
    # The team expected one common value. The local override wins on the first wall.
    revise(merged,False,None)
    merged.write(str(doc))
    git("commit","-qam","Review trial without the local override")
    assert values(ifcopenshell.open(doc))==["TYPE-TEST","TYPE-TEST"]
    print("Trial",values(ifcopenshell.open(doc)))
    restored=work/"restored.ifc"
    restored.write_bytes(git("show","base:copy.ifc",binary=True))
    assert sha256(restored.read_bytes()).hexdigest()==base_digest
    print("Restored",values(ifcopenshell.open(restored)))
assert sha256(source.read_bytes()).hexdigest()==digest

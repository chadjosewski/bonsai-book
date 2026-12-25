"""External Python 3.13 with IfcOpenShell. Read one study file. Exit 1 on a fault."""
import sys
import math
import ifcopenshell
import ifcopenshell.util.system as S
import ifcopenshell.util.placement as L
from ifcopenshell.util.element import get_pset

f=ifcopenshell.open(sys.argv[1])
ports=f.by_type("IfcDistributionPort")
pairs=f.by_type("IfcRelConnectsPorts")
graph={}
issues=[]
owners=S.get_port_element


def at(p):
    return L.get_local_placement(p.ObjectPlacement)[:3,3]


for r in pairs:
    p,q=r.RelatingPort,r.RelatedPort
    a,b=owners(p).Name,owners(q).Name
    if p.FlowDirection!="SOURCE" or q.FlowDirection!="SINK":
        issues.append(f"direction {a} to {b}")
    if p.SystemType!=q.SystemType:
        issues.append(f"wrong system {a} to {b}")
    if math.dist(at(p),at(q))>.001:
        issues.append(f"gap {a} to {b} {math.dist(at(p),at(q))*1000:.1f} mm")
    graph.setdefault(a,[]).append(b)
print(len(ports),"ports",len(pairs),"pairs")
if f.by_type("IfcAirTerminal"):
    reached=set()
    todo=["Inlet"]
    while todo:
        node=todo.pop()
        if node not in reached:
            reached.add(node)
            todo.extend(graph.get(node,[]))
    loads={d.Name:3600*(get_pset(d,"Pset_AirTerminalOccurrence","AirFlowRate") or 0)
           for d in f.by_type("IfcAirTerminal")}
    print("Scheduled",round(sum(loads.values())),"reachable",round(sum(v for k,v in loads.items() if k in reached)))
    if len(ports) not in (10,11) or len(pairs)!=5 or not reached.issuperset(loads):
        issues.append("incomplete branch")
    for p in ports:
        if not S.get_connected_port(p) and not (owners(p).Name=="Inlet" and p.FlowDirection=="SINK"):
            issues.append("open "+owners(p).Name)
else:
    for expected in (["H1","P1","S1","V1","K1","V2","R1"],["C1","C2","C3","C4"]):
        node=expected[0]
        path=[]
        while node not in path:
            path.append(node)
            next_nodes=graph.get(node,[])
            if len(next_nodes)!=1:
                issues.append(f"{node} has {len(next_nodes)} exits")
                break
            node=next_nodes[0]
        print(" / ".join(path+[node]))
        if node!=expected[0] or path!=expected:
            issues.append("wrong closure "+expected[0])
    air=[p for p in ports if p.PredefinedType=="DUCT"]
    if len(air)!=2 or any(owners(p).Name!="K1" or S.get_connected_port(p) for p in air):
        issues.append("air interface")
if issues:
    sys.exit(", ".join(issues))

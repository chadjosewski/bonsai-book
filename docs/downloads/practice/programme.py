"""Read the study calendar. Uses only the Python standard library."""
import csv
from datetime import date,timedelta
from pathlib import Path


def row(name):
    with open(name+".csv",encoding="utf8") as fp:
        record,=csv.DictReader(fp)
    return record


baseline=row("tender")
link=row("map")
outputs=Path("assigned.txt").read_text().splitlines()
assert len(set(outputs))==34
for key in ("tender","bad","accepted"):
    r=row(key)
    start=date.fromisoformat(r["start"])
    current=start
    days=[]
    while len(days)<int(r["work_days"]):
        if current.weekday()<5 and current.isoformat()!=r["holiday"]:
            days.append(current)
        current+=timedelta(days=1)
    attached=(r["task_id"]==baseline["task_id"] or
              (key=="accepted" and link["original"]==baseline["task_id"] and r["task_id"]==link["return"]
               and link["original_guid"]==r["task_guid"]==baseline["task_guid"]))
    errors=[]
    if not attached:
        errors.append("orphan")
    if key!="tender" and date(2027,6,21) in days:
        errors.append("holiday missing")
    if days[-1].isoformat()!=r["reported_finish"]:
        errors.append("finish mismatch")
    print(key,days[-1],len(outputs) if attached else 0,"outputs",errors,"June",sum(d.month==6 for d in days))
    assert errors==(["orphan","holiday missing"] if key=="bad" else [])
assert days[-1]==date(2027,7,5) and r["actual_finish"]=="2027-07-06"

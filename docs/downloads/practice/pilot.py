"""Local simulator. One writer, one reader, no network connection or external credentials."""
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import json
import math
import sys

def digest(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def publish():
    with open("queue.ndjson","xb") as out:
        for line in Path("source.ndjson").read_bytes().splitlines():
            out.write(line + b"\n")
            out.flush()


def apply(msg, data):
    now = datetime.fromisoformat(msg["arrival"])
    if msg["kind"] == "tick":
        return "pause"
    if not msg.get("source"):
        return "missing-time"
    source = datetime.fromisoformat(msg["source"])
    if source > now:
        return "future-time"
    if msg["tag"] != "LT-1005" or msg["asset"] != "0uDzePIbrT1Ae48lTAyI4v":
        return "no-join"
    if msg["unit"] != "%":
        return "wrong-unit"
    if not msg["simulated"] or not isinstance(msg["value"], (float,int)) or not math.isfinite(msg["value"]):
        return "bad-value"
    key = str(msg["seq"])
    content = {k:v for k,v in msg.items() if k != "arrival"}
    if key in data["seen"]:
        return "repeat" if data["seen"][key] == content else "conflict"
    data["seen"][key] = content
    last = data["latest"]
    if last and source <= datetime.fromisoformat(last["source"]):
        return "historical"
    data["latest"] = msg
    return "accepted"


def screen(latest, arrival):
    if not latest:
        return "unknown"
    dt = datetime.fromisoformat(arrival) - datetime.fromisoformat(latest["source"])
    if dt.total_seconds() > 900:
        return "stale"
    x = latest["value"]
    rules = json.loads(Path("sensors.json").read_bytes())["LT-1005"]
    a,b = rules["alarm"]
    lo,hi = rules["band"]
    return "alarm" if x<a or x>b else "warning" if x<lo or x>hi else "normal"


def consume(pause):
    source = digest("source.ndjson")
    if source != digest("queue.ndjson"):
        raise ValueError("Queue differs from sealed source")
    state = Path("restart.json")
    data = json.loads(state.read_bytes()) if state.exists() else dict(
        source=source, rules=digest("sensors.json"), latest=None, seen={}, events=[])
    if source != data["source"] or digest("sensors.json") != data["rules"]:
        raise ValueError("New source or rules require a separate run")
    messages = [json.loads(line) for line in Path("queue.ndjson").read_bytes().splitlines()]
    for msg in messages[len(data["events"]):]:
        decision = apply(msg, data)
        current = screen(data["latest"],msg["arrival"])
        log = dict(arrival=msg["arrival"], source=msg.get("source"), seq=msg.get("seq"),
                   decision=decision, display=current, last=data["latest"])
        data["events"].append(log)
        tmp = state.with_suffix(".tmp")
        tmp.write_text(json.dumps(data,indent=2),encoding="utf-8")
        tmp.replace(state)
        print(log["seq"],log["arrival"],decision,current)
        if pause and decision == "pause":
            return
    result = [r["decision"]+" "+r["display"] for r in data["events"]]
    if result != Path("expected.txt").read_text().splitlines():
        raise ValueError(result)
    print("Reconciled",len(result),"records")


if __name__ == "__main__":
    if sys.argv[1:] == ["publish"]:
        publish()
    elif sys.argv[1:] in (["read"],["read","--pause"]):
        consume("--pause" in sys.argv)
    else:
        raise SystemExit("pilot.py publish | read [--pause]")

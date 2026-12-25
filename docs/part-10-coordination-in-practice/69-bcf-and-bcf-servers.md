---
shots:
- id: 69-01
  file: images/69-01-the-log-in-bonsai.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-25-linked
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 3
  setup: |
    # The log after the second week, as the steps above leave it (no viewpoints: they need the models).
    import os
    import uuid
    from xsdata.models.datatype import XmlDateTime
    from bcf.v2.bcfxml import BcfXml
    from bcf.v2 import model
    bcf = BcfXml.create_new("Rheinhafen Quarter coordination")
    me = "coordination@kmu-architekten.example"
    week1 = XmlDateTime.from_string("2026-12-11T10:00:00+01:00")
    rows = [
        ("Plumbing model 0.5 m above the project datum", "Fault", "Closed", "High", "PLU", "plumbing@haustechnik-sued.example",
         "PLU-01 sits 0.5 m above the project datum: every element, so the clash run against it meant nothing. Fixed in PLU-02.", "Checked in PLU-02: on the datum. Closed."),
        ("Shop supply duct through transfer beam B", "Clash", "In progress", "High", "MEC", "mechanical@haustechnik-sued.example",
         "The 600 mm shop supply duct along grid 3 passes through transfer beam B between grids 3 and 5, at level 1: the whole duct depth, 600 mm. Reroute below the beam, or propose an opening for the structural engineer to check.",
         "We'll drop the duct below the beam and lower the shop's ceiling by 150 mm."),
        ("Sprinkler mains below the car park's clear height", "Clash", "Open", "High", "PLU", "plumbing@haustechnik-sued.example", "", None),
        ("Electrical export: proxies, duplicate types, shared property sets", "Fault", "Open", "Normal", "ELE", "coordination@elektroplan-ka.example", "", None),
    ]
    for title, kind, status, priority, label, who, text, comment in rows:
        h = bcf.add_topic(title, text, me, kind, status)
        t = h.topic
        t.priority, t.assigned_to, t.labels, t.creation_date = priority, who, [label], week1
        if comment:
            author = me if status == "Closed" else who
            h.comments.append(model.Comment(guid=str(uuid.uuid4()), date=XmlDateTime.from_string("2026-12-17T16:00:00+01:00"), author=author, comment=comment))
    path = os.path.join(C._project_dir(), "RHQ-issues.bcf")
    bcf.save(path)
    props = bpy.context.scene.BCFProperties
    props.author = me
    bpy.ops.bim.load_bcf_project(filepath=path)
    props.active_topic_index = [i for i, t in enumerate(props.topics) if t.title.startswith("Shop supply duct")][0]
    C.restore_panels()
    C.open_panels(["BIM_PT_bcf"], {"BIM_PT_bcf", "BIM_PT_bcf_comments"}, {"BIM_PT_bcf_metadata"})
    C.tab("QUALITY")
    C.properties_width(1000)
    C.solo(["BIM_PT_bcf", "BIM_PT_bcf_comments"])
  teardown: |
    C.unsolo()
    bpy.ops.bim.unload_bcf_project()
    C.restore_panels()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [84 · BCF 3.0, viewpoints and issue ownership](../v1-5-part-10/084.md).

# 69. BCF 3.0 and BCF servers

--8<-- "tested-on.md"

[Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md#track-the-issues-with-bcf) sent two issues to one consultant in a BCF file. The Rheinhafen Quarter has four firms, issues that stay open for weeks, and a client who wants to see them all in one place. In this chapter you'll keep the project's issues as one BCF log that's updated every week, decide between BCF 2.1 and 3.0, and see how the log gets to a BCF server, the issue store in the client's common data environment. By the end you'll have the issue log `RHQ-issues.bcf`.

## Concepts

### One log, updated, not a file per meeting

A BCF file holds a project's topics: each with a title, description, status, assignee and due date, viewpoints that open the models where the problem is, and a thread of comments. If each week's meeting writes a new file, nobody knows which is current, and closing an issue means finding it. So keep one log for the job, `RHQ-issues.bcf`, in the job folder, under version control like the models:

- each week, **load** it, update the topics, add the new ones, and **save** it;
- topics are never deleted, only closed, so the log is also the record of what was found and how it was fixed.

### BCF 2.1 and 3.0

Bonsai reads and writes both ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md#bcf)). **3.0** is the current version: it tidies the file format, and lets the project declare the lists that type, status, priority and labels must come from, so every tool offers the same choices. **2.1** is still what most tools read and write. Choose by your team: if every firm's tool and the client's server read 3.0, use it; if any doesn't, use 2.1. A file can't be both, and a new project's version can't be changed afterwards.

The Rheinhafen team agreed 2.1, because one consultant's checker reads nothing newer.

### BCF servers

A **BCF server** keeps the topics on a server instead of in a file, and lets every tool read and write them over the web through buildingSMART's **BCF API**. Many common data environments and issue trackers have one. Nobody sends files; everyone sees the same issues at once.

Bonsai 0.9.0post1 works with BCF *files*, not with the BCF API. With a server, the routine is file-shaped at Bonsai's end: download the project's topics as a `.bcf` from the server, work on them in Bonsai, and upload the file back, using the server's own import and export. Check how your server matches topics on import, so an updated topic replaces its old self rather than arriving as a copy: most match on the topic's GUID, which Bonsai keeps.

### What's inside a .bcf file

A `.bcf` file is a zip archive. Rename a copy to `.zip` and open it, and you'll see:

| File | Holds |
| --- | --- |
| `bcf.version` | The version: 2.1 or 3.0 |
| `project.bcfp` | The project's name and ID |
| `extensions.xml` (3.0) | The agreed lists of types, statuses, priorities and labels |
| A folder per topic, named by its GUID | |
| `…/markup.bcf` | The topic: title, description, type, status, priority, labels, assignee, dates, header files, and the comments |
| `…/<guid>.bcfv` | A viewpoint: the camera, the selected and hidden elements by GlobalId, and section planes |
| `…/snapshot.png` | The viewpoint's picture |

Everything is XML, and everything that points at the model points by **GlobalId**. That's why BCF works between tools: a topic says *this element*, not *this place in my file*, and any tool with the same model finds it. It's also why a consultant who re-exports with new GlobalIds breaks every open topic about their model, which is worth a line in the BIM execution plan.

The IfcOpenShell `bcf` package, installed with Bonsai and available with `pip install bcf-client`, reads and writes these files from Python. The two scripts in this chapter use it.

### Agreed lists

Whatever the version, the team agrees the words, and writes them in the coordination plan:

| Field | Values |
| --- | --- |
| Type | *Clash*, *Request*, *Fault* (a model fault, not a design problem) |
| Status | *Open*, *In progress*, *Resolved* (the author says it's fixed), *Closed* (checked fixed by the coordinator) |
| Priority | *High* (blocks others), *Normal*, *Low* |
| Labels | The discipline: *STR*, *MEC*, *PLU*, *ELE*, *ARC*, *SIT* |
| Assigned To | The firm's coordination address |

### A topic someone can act on

A topic is a request to another firm, read by someone who wasn't in the meeting. The ones that get fixed have the same shape:

| Part | Weak | Strong |
| --- | --- | --- |
| Title | `Clash` | `Shop supply duct through transfer beam B` |
| What and where | `See viewpoint` | `The 600 mm shop supply duct along grid 3 passes through transfer beam B between grids 3 and 5, at level 1` |
| By how much | | `The whole duct depth, 600 mm` |
| What's wanted | `Please fix` | `Reroute below the beam, or propose an opening for the structural engineer to check` |
| By when | | **Due Date** set to the next model exchange |

One problem per topic. The sprinkler topic is one because it's one cause; the electrical export topic bundles three model faults because the same export settings cause all three, and one reissue fixes them. Two unrelated problems in one topic means one gets closed with the other still open.

Write the description for the person, and let the viewpoint do the pointing: the selection in the viewpoint tells their tool which elements, the description tells them why.

## Start the log

If you're starting here, open `ARC-25-linked.ifc` with the consultants' models linked ([Chapter 68](68-clash-detection-rules.md#write-the-clash-sets)).

1. In *Quality and Coordination › Collaboration › BCF Project*, set **BCF Version** to *v2.1* and click **New Project**. Name it *Rheinhafen Quarter coordination* and set **Author Email** to your address.
2. **Save Project As...** `RHQ-issues.bcf` in the job folder.

## Add the first week's issues

Four issues came out of Chapters 66 to 68. Add a topic for each (**+** next to the topics list), set up the view first and add a viewpoint (**+** next to **BCF Viewpoints**) so it opens where the problem is:

| Title | Type | Status | Priority | Label | Assigned to | Viewpoint |
| --- | --- | --- | --- | --- | --- | --- |
| Plumbing model 0.5 m above the project datum | Fault | Closed | High | PLU | plumbing@haustechnik-sued.example | A section through the west core with the WC and the slab |
| Shop supply duct through transfer beam B | Clash | Open | High | MEC | mechanical@haustechnik-sued.example | **Select Clash** on the STR vs MEC result |
| Sprinkler mains below the car park's clear height | Clash | Open | High | PLU | plumbing@haustechnik-sued.example | The car park in section, with a main selected |
| Electrical export: proxies, duplicate types, shared property sets | Fault | Open | Normal | ELE | coordination@elektroplan-ka.example | A distribution board selected |

Give each a description that says what's wrong, by how much, and what's wanted, as in [Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md#edit-a-topic). The datum fault is already fixed by `PLU-02`: record it anyway, closed, with a comment that says so, because it's part of the record. Add the labels in *BCF Metadata › Labels*, and the model each topic refers to in **Header Files**.

!!! bug "Viewpoints with links visible"
    At 0.9.0post1, adding a viewpoint with a linked model or the grid visible fails part-way ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md#raise-your-own-topic), E-19). Hide the grids and unload the links before adding each viewpoint, and the viewpoint keeps its camera, snapshot and selection. The selection is what lets the consultant's tool find the element.

Save the project. Send `RHQ-issues.bcf` to every firm with the meeting's notes, or upload it to the server.

### Clash results as topics

Typing a topic per clash set every week is where the log falls behind. The clash results already say what clashed, by GlobalId, and where. This turns each clash set with results into one topic, with the counts by kind of element in its description, and a viewpoint that looks at the worst result with every element involved selected:

```python
import json
import re
from collections import Counter
import numpy as np
from bcf.v2.bcfxml import BcfXml

AUTHOR = "coordination@kmu-architekten.example"

def kind(name):
    return re.sub(r"[\d.\-]+[a-z]?$", "…", name or "?")

bcf = BcfXml.create_new("Rheinhafen Quarter clashes 2026-12-18")
for clash_set in json.load(open("clash/RHQ-clashes.json")):
    clashes = list(clash_set["clashes"].values())
    if not clashes:
        continue
    clearance = clashes[0]["type"] == "clearance"
    worst = (min if clearance else max)(clashes, key=lambda c: c["distance"])
    kinds = Counter(f"{kind(c['b_name'])} / {kind(c['a_name'])}" for c in clashes)
    topic = bcf.add_topic(
        title=f"{clash_set['name']}: {len(clashes)} results",
        description="\n".join(f"{n} x {k}" for k, n in kinds.most_common())
                    + f"\nWorst: {worst['distance']:.3f} m, {worst['a_name']} / {worst['b_name']}.",
        author=AUTHOR, topic_type="Clash", topic_status="Open")
    guids = sorted({c["a_global_id"] for c in clashes} | {c["b_global_id"] for c in clashes})
    topic.add_viewpoint_from_point_and_guids(np.array(worst["p1"]), *guids)
bcf.save("clash/RHQ-clash-topics.bcf")
for t in bcf.topics.values():
    print(t.topic.title, "|", t.topic.description.replace("\n", "; "))
```

Run it from `project/harbour/` after the clash run of [Chapter 68](68-clash-detection-rules.md#run-them-from-a-terminal). It prints:

```text
STR vs MEC: 1 results | 1 x Transfer beam B … / Shop supply duct x …; Worst: 0.600 m, Shop supply duct x 24 / Transfer beam B 3-5.
Car park clear height: 106 results | 52 x Sprinkler head … / B1 raft; 52 x Sprinkler branch … / B1 raft; 2 x Sprinkler main … / B1 raft; Worst: 2.377 m, B1 raft / Sprinkler head 2.3s.
```

The 107 clash results are two topics, which is what the meeting needs. `RHQ-clash-topics.bcf` is a draft, not the log: load it in Bonsai, check each topic, give it its priority, label and assignee, improve the title, and copy the ones that are new into `RHQ-issues.bcf`. A topic made by a script and never looked at is the same list nobody reads, in another format.

The viewpoint made from a point and GlobalIds has no snapshot. Activate it in Bonsai, and add one with **+** next to the viewpoints before sending.

### A topic from a plan, with its snapshot

Not every issue comes from a clash. The plans of the services over the architecture in [Chapter 75](../part-11-building-disciplines/75-hvac/index.md#add-the-design-airflows) and [Chapter 77](../part-11-building-disciplines/77-electrical/index.md#model-the-photovoltaic-array) show something no clash run finds: the west offices' western part has neither air nor light. That's one topic, for two consultants, and it's best sent with the plan that shows it.

[`bcf/plan_topic.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/bcf/plan_topic.py) counts, for each west office, the air terminals and light fittings inside its outline and how many of them are west of x 17. It draws Level 1's ventilation and lighting over the architecture with [`plan_figure.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/scripts/plan_figure.py), and writes a topic with that drawing as its viewpoint's snapshot:

```python
viewpoint = VisualizationInfoHandler.create_from_point_and_guids(np.mean(centres, axis=0), *(o.GlobalId for o in offices))
viewpoint.snapshot = snapshot.read_bytes()
topic.add_visinfo_handler(viewpoint, snapshot_filename="snapshot.png")
```

```text
$ python plan_topic.py
West offices: no air terminals or light fittings west of x 17
01.03: 2 air terminals, 2 light fittings; 0 of them west of x 17
02.03: 2 air terminals, 2 light fittings; 0 of them west of x 17
03.03: 2 air terminals, 2 light fittings; 0 of them west of x 17
```

The topic's viewpoint selects the three offices, by the architecture model's GlobalIds, so **Activate Viewpoint** in Bonsai shows the rooms the issue is about, and the snapshot shows what's wrong with them before anyone opens a model. The `.bcf` holds the topic, the viewpoint and the 36 kB snapshot, as any BCF tool expects.

Counting inside each room's outline matters. A first version of the script counted inside each office's bounding box, and found four terminals per office: the west office wraps round the lobby and the meeting room, and their terminals were inside its box. A count that's wrong by a factor of two in a topic sent to a consultant costs more time than it saves.

Copy the topic into `RHQ-issues.bcf`, label it for both Haustechnik Süd and Elektroplan KA, and assign it to whoever leads the services coordination.

## The next week

The consultants reply in the file: Haustechnik Süd comments on the duct topic that they'll drop the duct below the beam and lower the shop's ceiling by 150 mm, and sets it to *In progress*. Their new models arrive.

1. **Load Project** `RHQ-issues.bcf`, the version they sent back.
2. For each open topic, **Activate Viewpoint**, look at the new models, and update its status: *Resolved* topics you've checked become *Closed*, with a comment saying in which model version.
3. Add new topics from this week's clash run.
4. Save, commit with the models, send.

![Screenshot 69-01 · RHQ-issues.bcf back from Haustechnik Süd, loaded in Bonsai: the four topics, the duct topic selected, In progress, with their comment that the duct drops below the beam](images/69-01-the-log-in-bonsai.png){ width="1000" }

The log grows by a few topics a week, and the history of each issue stays in it: who raised it, what was said, when it was closed.

## The log for the meeting

Not everyone at the meeting opens BCF files, and the minutes need the list anyway. This writes the log as a spreadsheet, one row per topic, with how long each open one has been open and its last comment:

```python
import datetime
import pandas
from bcf.v2.bcfxml import BcfXml

bcf = BcfXml.load("RHQ-issues.bcf")
today = datetime.date(2026, 12, 18)
rows = []
for handler in bcf.topics.values():
    topic = handler.topic
    created = datetime.date.fromisoformat(str(topic.creation_date)[:10])
    rows.append({
        "Title": topic.title,
        "Type": topic.topic_type,
        "Status": topic.topic_status,
        "Assigned to": topic.assigned_to,
        "Labels": ", ".join(topic.labels or []),
        "Days open": (today - created).days if topic.topic_status != "Closed" else "",
        "Comments": len(handler.comments),
        "Last comment": handler.comments[-1].comment if handler.comments else "",
    })
log = pandas.DataFrame(rows).sort_values(["Status", "Title"])
log.to_excel("RHQ-issue-log.ods", index=False, engine="odf")
print(log[["Status", "Days open", "Comments", "Title"]].to_string(index=False))
```

On the log after the second week:

```text
     Status Days open  Comments                                                             Title
     Closed                   1                      Plumbing model 0.5 m above the project datum
In progress         7         1                          Shop supply duct through transfer beam B
       Open         7         0 Electrical export: proxies, duplicate types, shared property sets
       Open         7         0                 Sprinkler mains below the car park's clear height
```

`RHQ-issue-log.ods` goes out with the minutes; `RHQ-issues.bcf` stays the record. Set `today` to the meeting's date. *Days open* is the column to read first: an issue open for three meetings without a comment is one somebody has to pick up the phone about.

## Check your log

| Check | Expected |
| --- | --- |
| `RHQ-issues.bcf` | BCF 2.1, *Rheinhafen Quarter coordination* |
| Topics | 4: one closed (the datum), three open, each with a viewpoint, a label and an assignee |

## Common problems

**A consultant's tool doesn't open the file.**
: It doesn't read the version you wrote. A project's version is fixed when it's created: start a new 2.1 project and copy the open topics over by hand, or ask what their tool reads before you start.

**Updated topics arrive as duplicates on the server.**
: The server didn't match them to the existing ones. Check its import settings for matching by GUID.

**The viewpoint opens on the wrong place.**
: The models moved between versions, or the topic's model isn't loaded. Load the models in the header files, and check positions first ([Chapter 66](66-federating-in-the-viewer.md#check-every-models-position)).

**Every topic about the electrical model opens on nothing.**
: The consultant's new export has new GlobalIds, so the viewpoints' selections find nothing. Ask them to keep GlobalIds between exports, which every major tool can do; meanwhile, select the elements again and add a new viewpoint to each topic.

**The script's topics have no picture.**
: Viewpoints made from a point and GlobalIds have no snapshot. Activate each in Bonsai and add a viewpoint with a snapshot before sending.

**The log spreadsheet's *Days open* is negative.**
: `today` is earlier than a topic's creation date. Set it to the meeting's date.

## Checkpoint

New: `project/harbour/bcf/plan_topic.py`, which writes `RHQ-west-offices.bcf` when it's run.

No model changes. The issue log is `RHQ-issues.bcf`, in the job folder.

## Next

[Chapter 70](70-round-trips-with-other-tools.md) looks at the tools those firms model in, and how their models get into and out of Bonsai.

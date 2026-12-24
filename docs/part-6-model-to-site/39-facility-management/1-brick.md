---
shots:
- id: 39-1-03
  file: ../images/39-1-03-reopened-graph.png
  kind: ui
  status: manual
- id: 39-1-01
  file: ../images/39-1-01-ahu.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        bpy.ops.bim.close_brick_project()
    bpy.ops.bim.new_brick_file()
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    bpy.ops.bim.convert_ifc_to_brick()
    from rdflib import Namespace, Literal, RDF, RDFS
    g = BrickStore.graph
    BRICK = Namespace("https://brickschema.org/schema/Brick#")
    DT = Namespace("https://example.org/digitaltwin#")
    f = tool.Ifc.get()
    room = DT[next(s for s in f.by_type("IfcSpace") if s.Name == "1.01").GlobalId]
    system = DT[next(s for s in f.by_type("IfcSystem") if s.Name.startswith("SA-01")).GlobalId]
    ahu, sensor = DT["AHU-01"], DT["TS-1.01"]
    g.add((ahu, RDF.type, BRICK.AHU))
    g.add((ahu, RDFS.label, Literal("AHU-01")))
    g.add((ahu, BRICK.isPartOf, system))
    g.add((ahu, BRICK.feeds, room))
    g.add((sensor, RDF.type, BRICK.Zone_Air_Temperature_Sensor))
    g.add((sensor, RDFS.label, Literal("TS-1.01")))
    g.add((sensor, BRICK.isPointOf, room))
    def browse(root, label):
        bp.brick_list_root = root
        bpy.ops.bim.refresh_brick_viewer()
        for _ in range(8):
            names = [b.label for b in bp.bricks]
            if label in names:
                bp.active_brick_index = names.index(label)
                return
            cls = next(b.name for b in bp.bricks if b.total_items)
            bpy.ops.bim.view_brick_class(brick_class=cls)
    browse("Equipment", "AHU-01")
    C.tab("FM")
    C.open_panels(["BIM_PT_tab_operations"], ["BIM_PT_tab_operations", "BIM_PT_brickschema", "BIM_PT_brickschema_viewport"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_brickschema_viewport"])
    C.pscroll(-3000)
  teardown: |
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        bpy.ops.bim.close_brick_project()
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 39-1-02
  file: ../images/39-1-02-sensor.png
  kind: ui
  status: recipe
  checkpoint: 39-handover
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        bpy.ops.bim.close_brick_project()
    bpy.ops.bim.new_brick_file()
    bp = tool.Brick.get_brick_props()
    bp.namespace = "https://example.org/digitaltwin#"
    bpy.ops.bim.convert_ifc_to_brick()
    from rdflib import Namespace, Literal, RDF, RDFS
    g = BrickStore.graph
    BRICK = Namespace("https://brickschema.org/schema/Brick#")
    DT = Namespace("https://example.org/digitaltwin#")
    f = tool.Ifc.get()
    room = DT[next(s for s in f.by_type("IfcSpace") if s.Name == "1.01").GlobalId]
    system = DT[next(s for s in f.by_type("IfcSystem") if s.Name.startswith("SA-01")).GlobalId]
    ahu, sensor = DT["AHU-01"], DT["TS-1.01"]
    g.add((ahu, RDF.type, BRICK.AHU))
    g.add((ahu, RDFS.label, Literal("AHU-01")))
    g.add((ahu, BRICK.isPartOf, system))
    g.add((ahu, BRICK.feeds, room))
    g.add((sensor, RDF.type, BRICK.Zone_Air_Temperature_Sensor))
    g.add((sensor, RDFS.label, Literal("TS-1.01")))
    g.add((sensor, BRICK.isPointOf, room))
    def browse(root, label):
        bp.brick_list_root = root
        bpy.ops.bim.refresh_brick_viewer()
        for _ in range(8):
            names = [b.label for b in bp.bricks]
            if label in names:
                bp.active_brick_index = names.index(label)
                return
            cls = next(b.name for b in bp.bricks if b.total_items)
            bpy.ops.bim.view_brick_class(brick_class=cls)
    browse("Point", "TS-1.01")
    C.tab("FM")
    C.open_panels(["BIM_PT_tab_operations"], ["BIM_PT_tab_operations", "BIM_PT_brickschema", "BIM_PT_brickschema_viewport"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_brickschema_viewport"])
    C.pscroll(-3000)
  teardown: |
    from bonsai.tool.brick import BrickStore
    if BrickStore.graph is not None:
        bpy.ops.bim.close_brick_project()
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [47 · Facility management, assets and Brick](../../v1-5-part-06/047.md).


# 39.1 Brick

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

COBie, in Chapter 39, hands over a list of assets. Running the building needs something else as well: which air handler feeds which room, which sensor measures which room's temperature, which meter belongs to which system. Building management systems and analytics software read that from a **Brick** model: a graph of equipment, points (sensors, setpoints, commands), locations and systems, with typed relations between them, defined by the open [Brick schema](https://brickschema.org).

This sub-chapter builds a small Brick model for the reference building from the IFC model, links the two, and adds an air handling unit and a temperature sensor. Open [`39-handover.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/39-handover.ifc). The Brick model is a separate file; save it beside the IFC model.

## Brick in a nutshell

A Brick model is a set of statements of the form *subject, relation, object*, stored as Turtle text (`.ttl`):

| Statement | Means |
| --- | --- |
| *AHU-01* `a` `brick:AHU` | AHU-01 is an air handling unit |
| *AHU-01* `brick:feeds` *1.01* | it supplies air to room 1.01 |
| *AHU-01* `brick:isPartOf` *SA-01* | it belongs to the supply air system |
| *TS-1.01* `a` `brick:Zone_Air_Temperature_Sensor` | TS-1.01 is a room temperature sensor |
| *TS-1.01* `brick:isPointOf` *1.01* | it measures room 1.01 |

The classes form a hierarchy: an AHU is a kind of HVAC equipment, which is a kind of equipment. A building management system with the same graph can then answer "which sensors are in rooms fed by AHU-01?" without anyone listing them by hand.

## Start the Brick model from the IFC model

Everything is in *Facility Management › Operations › Brickschema Project*.

1. Click **Create Project**. Bonsai starts an empty Brick model, with the Brick schema loaded and the namespace `digitaltwin` for new entities.
2. In *Project Info*, click **Save As** and save it beside the IFC model as `kmu-brick.ttl`.
3. In *Brickschema References*, click **+** (**Convert Brick Project**). Bonsai adds an IFC library to the model pointing at `kmu-brick.ttl`. Choose it under **Libraries** if it isn't already.
4. Click **Convert IFC To Brick**. Bonsai makes an entity for the site, building, storeys and spaces, with `hasPart` from site down to rooms, and one for each system: here SA-01, labelled with its full name, *SA-01 Supply air*. Because a library is chosen, each entity is linked to its IFC element as a library reference.

The entities are named by their elements' GlobalIds and labelled with their names. Select a space and *Brickschema References* lists its Brick reference, with an arrow to show it in *Viewport*.

## Add the equipment and the sensor

The model has no air handler, so add one to the Brick model only:

1. In *Create Entity*, set **Class** to *Equipment*, **Type** to *AHU* (type *AHU* in the search field to find it), and **Label** to *AHU-01*. Make sure nothing is selected in the Viewport, or the label is taken from the selected element. Click **Create Entity**.
2. Do the same for the sensor: **Class** *Point*, **Type** *Zone_Air_Temperature_Sensor*, **Label** *TS-1.01*.

## Relate them, with a script

The *Viewport* panel can add relations, but at this version its relation list offers only `label` ([E-30](../../appendices/upstream-errata.md)): Bonsai looks for the relations in a way the Brick schema it ships doesn't match. Until that's fixed, add relations in Blender's Python Console:

```python
from bonsai.tool.brick import BrickStore
from rdflib import Namespace, RDFS

g = BrickStore.graph
BRICK = Namespace("https://brickschema.org/schema/Brick#")

def find(label):
    """The one entity labelled exactly this. Stops if there are none, or several."""
    found = {s for s, l in g.subject_objects(RDFS.label) if str(l) == label}
    if len(found) != 1:
        raise ValueError(f"{len(found)} entities labelled {label!r}, expected 1")
    return found.pop()

ahu, system, room, sensor = find("AHU-01"), find("SA-01 Supply air"), find("1.01"), find("TS-1.01")

with BrickStore.new_changeset() as cs:  # a PROJECT changeset, as Bonsai uses
    cs.add((ahu, BRICK.isPartOf, system))
    cs.add((ahu, BRICK.feeds, room))
    cs.add((sensor, BRICK.isPointOf, room))
```

Two details matter. `find` matches the whole label and insists on exactly one match: a label that only *starts* with `1.01` could be room `1.010`, and a wrong link would look perfectly plausible in the graph. And the three relations are added inside a changeset on the `PROJECT` graph, the way Bonsai's own tools add entities. Added straight to the graph with `g.add`, they show up in the Viewer but are left out when the project is saved, and are gone when you reopen it.

Then click **Refresh Brick Viewer** in *Viewport*, and **Save** in *Project Info*. Save the IFC model too, under its own name, so its library reference to `kmu-brick.ttl` is kept.

To check, close both and open them again. In *Viewport*, highlight *AHU-01*: it should list `isPartOf` SA-01 Supply air and `feeds` 1.01, and *TS-1.01* should list `isPointOf` 1.01. The room links back to IFC space 1.01; the AHU and the sensor exist only in the Brick model, since the IFC model has no air handler or sensor.

![Screenshot 39-1-03 · After reopening both files: the three relations, and space 1.01 linked to its Brick entity](../images/39-1-03-reopened-graph.png){ width="900" }

## Browse the model

In *Viewport*, open the tree button and choose *Equipment* as the list root, then go into *HVAC_Equipment* and *AHU*. Highlight *AHU-01*:

![Screenshot 39-1-01 · AHU-01: an AHU, part of SA-01, feeding room 1.01](../images/39-1-01-ahu.png){ width="610" }

The arrow beside a relation goes to the entity it points at: from *feeds 1.01* to the room, and from there, with the IFC reference, to the space in the model. The sensor is under *Point*:

![Screenshot 39-1-02 · TS-1.01: a zone air temperature sensor, a point of room 1.01](../images/39-1-02-sensor.png){ width="610" }

## What goes where

The IFC model and the Brick model each keep what they're good at. IFC holds the geometry, types, properties and the documents of the handover; Brick holds the operational graph that the building management system uses. The library reference ties each Brick entity to its IFC element, so a facilities manager can go from a sensor alarm to the room in the model and back.

Hand over both files together: `39-handover.ifc` with its library reference, and `kmu-brick.ttl`. If the `.ttl` file moves, update the library's location in *Project Overview › Project Setup › Libraries*.

## Common problems

**Create Entity used a room's name as the label.** An element was selected. Deselect everything first, or change the label after.

**The relation list only offers `label`.** The bug above. Use the script.

**`StopIteration` from the script.** No entity has a label starting with that text. Check the spelling in *Viewport*, and run **Convert IFC To Brick** if the rooms and systems aren't there.

**Brickschema References says there are no IFC libraries.** The Brick model hasn't been saved yet. Save it, then click **+**.

**The relations are gone after reopening.** They were added after the last save. Save in *Project Info* after running the script.

Next: [Chapter 40](../40-linking-and-coordinating/index.md) takes the model out into the project team: linking a consultant's model, clash detection and BCF.

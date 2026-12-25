---
shots:
- id: 83-01
  file: images/83-01-script-and-pset.png
  kind: ui
  size: [1600, 792]
  status: recipe
  checkpoint: 82-scripted
  crop: [683, 39, 3840, 1602]
  wait: 2
  teardown: 'C._area("TEXT_EDITOR").type = "VIEW_3D"

    import bonsai.bim.module.pset.data as D

    D.is_expanded.clear()'
  setup: |
    import os
    import ifcopenshell.util.element as E
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    space = next(s for s in tool.Ifc.get().by_type("IfcSpace") if s.Name == "1.01")
    C.select(tool.Ifc.get_object(space))
    C.restore_panels()
    C.tab("OBJECT")
    C.properties_width(610)
    # The script in the Text Editor, where the chapter runs it: the Viewport becomes a Text Editor.
    path = os.path.join(C._project_dir(), "scripts", "daylight.py")
    text = bpy.data.texts.get("daylight.py") or bpy.data.texts.load(path)
    win, screen = C._ws()
    area = C._area("VIEW_3D")
    area.type = "TEXT_EDITOR"
    area.spaces[0].text = text
    area.spaces[0].show_line_numbers = True
    area.spaces[0].show_syntax_highlight = True
    area.spaces[0].top = 0
    import bonsai.bim.module.pset.data as D
    sets = E.get_psets(space)
    for name, data in sets.items():
        D.is_expanded[data["id"]] = name in ("KMU_Daylight", "Qto_SpaceBaseQuantities")
    C.pscroll(-3000)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [131 · Reading and changing IFC with IfcOpenShell](../v1-5-part-17/131.md).

# 83. IfcOpenShell in depth

--8<-- "tested-on.md"

Everything Bonsai does, it does through IfcOpenShell: a library that reads, edits and writes IFC files. You've already used it in a few one-off snippets in Part 6 and Chapter 57. This chapter shows the library properly. The first half, on the KMU building, covers the essentials: how to query a model, how to change it safely, how to compute from its geometry, and where scripts run. The second half goes deeper on the Rheinhafen Quarter's federated models: entities and their relationships, the schema, selector queries, types and occurrences, transactions, geometry in bulk, and spatial questions across models.

## Concepts

### Three layers

| Layer | What it gives you | Use it for |
| --- | --- | --- |
| `ifcopenshell` | The file and its entities, attribute by attribute | Reading anything |
| `ifcopenshell.util` | Helpers that know IFC's relationships: an element's type, storey, property sets, materials | Most queries |
| `ifcopenshell.api` | Authoring functions that keep the model consistent | Every change you make |

The rule that matters: **read with anything, write with the API**. Setting an attribute directly works for simple values like a name, but anything involving relationships (property sets, types, materials, containment) has rules about which entities to create and share. The API functions follow those rules. They're the same functions Bonsai's buttons call.

### Where scripts run

- **Inside Bonsai**, in Blender's *Text Editor* or *Python Console*. The open model is `tool.Ifc.get()`, and changes show in the Viewport and panels.
- **Outside Blender**, as an ordinary Python script. No Blender, no Viewport: fast, and right for reports, checks and batch jobs.

The [IfcOpenShell documentation](https://docs.ifcopenshell.org/) lists every function at version 0.9.0post1.

## Reading a model

Open the Python Console (*Scripting* workspace, or ++shift+f4++ in any area) with the reference model loaded, and try:

*Studio · Blender Python in the open KMU session · inspect the selection*

```python
import bonsai.tool as tool
import ifcopenshell.util.element as E

model = tool.Ifc.get()
model.schema                      # 'IFC4'
model.by_type("IfcWindow")        # all eight windows
doors = [d for d in model.by_type("IfcDoor") if d.Name == "D01"]
if len(doors) != 1:
    raise ValueError(f"Expected one D01, found {len(doors)}")
door = doors[0]
door.id(), door.GlobalId          # (1636, '1G2aZkrA1QBxNHAL7SstZs') in 58-validated.ifc
E.get_type(door).Name             # 'D01'
E.get_container(door).Name        # 'Ground Floor'
E.get_pset(door, "Pset_DoorCommon", "FireRating")   # 'EI 30'
```

The door is found by its name, not by a number copied from a page: the number and the GlobalId are those of the file you have open. The values in the comments are the supplied [`58-validated.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/58-validated.ifc)'s. A model you built yourself has its own GlobalIds, and the same calls find them.

The pieces you'll use most:

| Call | Returns |
| --- | --- |
| `model.by_type("IfcWall")` | Every wall, including subclasses |
| `model.by_guid(door.GlobalId)`, `model.by_id(door.id())` | One entity, by GlobalId or by its `#` number in the file. `#` numbers belong to one file: in `58-validated.ifc` the door is `#1636`, and `#2794` is a drawing's document record. A GlobalId stays with an element while the element is kept and edited. An element deleted and made again gets a new one, unless the tool that remakes it deliberately keeps the old. Check the class of what you get: `model.by_id(1636).is_a("IfcDoor")` |
| `element.Name`, `element.is_a()`, `element.is_a("IfcElement")` | Attributes, the class, a class test |
| `E.get_type`, `E.get_types` | An occurrence's type; a type's occurrences |
| `E.get_container`, `E.get_aggregate`, `E.get_contained` | The storey an element is in; the whole a part belongs to; what a storey contains |
| `E.get_psets(element)`, `E.get_pset(element, name, prop)` | All property and quantity sets as a dictionary; one set or one value. Values from the type are included unless the occurrence overrides them |
| `E.get_material(element)` | The material, layer set or profile set |
| `ifcopenshell.util.selector.filter_elements(model, query)` | Elements matching a selector query, the same syntax as the search in [Chapter 27](../part-4-data/27-bulk-editing.md#selector-syntax) |

Spaces are *aggregated* into a storey, not contained in it, so `E.get_container(space)` returns `None` and `E.get_aggregate(space)` returns the storey. The [spatial structure](../part-2-project-setup/10-spatial-structure/index.md) decides which call you need.

## A report, outside Blender

[`window_report.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/scripts/window_report.py) writes every window to a CSV file:

*External Python · window_report.py in project/kmu/scripts · write a new CSV*

```python
import csv
import sys

import ifcopenshell
import ifcopenshell.util.element as E

model = ifcopenshell.open(sys.argv[1])

with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Type", "Storey", "Width", "Height", "U-value", "GlobalId"])
    for window in model.by_type("IfcWindow"):
        window_type = E.get_type(window)
        storey = E.get_container(window)
        writer.writerow([
            window.Name,
            window_type.Name if window_type else "",
            storey.Name if storey else "",
            round(window.OverallWidth, 3),
            round(window.OverallHeight, 3),
            E.get_pset(window, "Pset_WindowCommon", "ThermalTransmittance"),
            window.GlobalId,
        ])
```

Run it from the `project/kmu` folder of a working copy, where the checkpoint is and the script is in `scripts/`, with Python that has the same IfcOpenShell version as Bonsai ([below](#which-python)):

*Terminal · project/kmu · external IfcOpenShell*

```
python scripts/window_report.py 58-validated.ifc windows.csv
```

`windows.csv` should have a header row and eight data rows, one per window:

```
Name,Type,Storey,Width,Height,U-value,GlobalId
W01-01,W01,Ground Floor,2.4,2.4,1.1,1L9dJyMZbEOuI2Sfi00Beb
W01-02,W01,Ground Floor,2.4,2.4,1.1,1pUYRwB2D3yvLEFqYDwfvc
W02-01,W02,Level 1,1.5,1.5,1.1,3YFGcmb3LAWgD1EEeMxMUs
…
```

The U-value comes from the window type's `Pset_WindowCommon`: `get_pset` looks through to the type.

### Which Python

Any Python 3 with IfcOpenShell installed runs these scripts. Two ways to get one:

- **Install it**: `pip install ifcopenshell`. Check that `ifcopenshell.version` matches your Bonsai version (`0.9.0.post1` for this edition): a different version can write files that differ in small ways.
- **Use Blender's**: Blender ships Python, and Bonsai installs IfcOpenShell into Blender's extensions folder. Point `PYTHONPATH` at that folder and run Blender's Python. This is what the book's own scripts use, because the versions always match:

    === "Windows (PowerShell)"

        ```powershell
        $env:PYTHONPATH = "$env:APPDATA\Blender Foundation\Blender\5.2\extensions\.local\lib\python3.13\site-packages"
        & "C:\Program Files\Blender Foundation\Blender 5.2\5.2\python\bin\python.exe" scripts/window_report.py 58-validated.ifc windows.csv
        ```

    === "macOS"

        ```bash
        export PYTHONPATH="$HOME/Library/Application Support/Blender/5.2/extensions/.local/lib/python3.13/site-packages"
        /Applications/Blender.app/Contents/Resources/5.2/python/bin/python3.13 scripts/window_report.py 58-validated.ifc windows.csv
        ```

    === "Linux"

        ```bash
        export PYTHONPATH="$HOME/.config/blender/5.2/extensions/.local/lib/python3.13/site-packages"
        /path/to/blender-5.2/5.2/python/bin/python3.13 scripts/window_report.py 58-validated.ifc windows.csv
        ```

## Changing a model, inside Bonsai

The practice's design brief asks for windows of at least 10% of the floor area in every room, the shop included. [`daylight.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/scripts/daylight.py) works out each space's ratio and records it in a property set, `KMU_Daylight`, so it can be scheduled and checked like any other data.

1. Save your model.
2. Switch an area to the **Text Editor**, click **Open** and choose `daylight.py`, or **New** and paste it in.
3. Click the **Run Script** button (▶) in the header, or press ++alt+p++ with the pointer over the text.

![Screenshot 83-01 · The script in the Text Editor, and the property set it wrote on space 1.01](images/83-01-script-and-pset.png)

*Studio · Text Editor on the working IFC · commit a property change, then test Undo*

```python
import bonsai.tool as tool
import ifcopenshell.api.pset
import ifcopenshell.util.element as E

TARGET = 0.10  # the brief: windows at least 10% of the floor area

model = tool.Ifc.get()

spaces = model.by_type("IfcSpace")
for space in spaces:
    storey = E.get_aggregate(space)
    # Every window on the storey is counted for the space, so this only works
    # with one space per storey, as in the reference building.
    if sum(E.get_aggregate(other) == storey for other in spaces) > 1:
        print(f"{space.Name}: skipped, its storey has more than one space")
        continue
    windows = [e for e in E.get_contained(storey) if e.is_a("IfcWindow")]
    window_area = sum((w.OverallWidth or 0) * (w.OverallHeight or 0) for w in windows)
    floor_area = E.get_pset(space, "Qto_SpaceBaseQuantities", "NetFloorArea")
    if not floor_area or floor_area <= 0:
        print(f"{space.Name}: skipped, no floor area (run the quantity take-off)")
        continue
    ratio = window_area / floor_area

    pset = E.get_pset(space, "KMU_Daylight")
    if pset:
        pset = model.by_id(pset["id"])
    else:
        pset = ifcopenshell.api.pset.add_pset(model, product=space, name="KMU_Daylight")
    ifcopenshell.api.pset.edit_pset(
        model,
        pset=pset,
        properties={
            "WindowArea": round(window_area, 2),
            "WindowToFloorRatio": round(ratio, 3),
            "MeetsTarget": ratio >= TARGET,
        },
    )
    print(f"{space.Name} {space.LongName}: {window_area:.2f} m² of windows, {ratio:.1%}")

# Tell Bonsai's panels the data changed.
import bonsai.bim.handler
bonsai.bim.handler.refresh_ui_data()
```

Blender prints the result to its system console (*Window › Toggle System Console* on Windows; the terminal you started Blender from on macOS and Linux):

```
0.01 Shop: 11.52 m² of windows, 5.9%
1.01 Office: 6.75 m² of windows, 3.4%
2.01 Office: 6.75 m² of windows, 3.4%
```

None of the spaces meets the target. That's a design finding worth raising, and now it's in the model where an IDS check ([Chapter 28](../part-4-data/28-ids-validation.md)) or a schedule ([Chapter 33](../part-5-documentation/33-schedules.md)) can pick it up.

Three things in the script are worth copying into your own:

- **It runs twice safely.** It looks for an existing `KMU_Daylight` set before adding one. Without that check, each run would add another set with the same name.
- **It uses the API to write.** `add_pset` creates the property set and its relationship to the space; `edit_pset` picks IFC data types from the Python values: `IfcReal` for the numbers, `IfcBoolean` for `MeetsTarget`.
- **The window area is the frame size**, `OverallWidth × OverallHeight`. Good enough for a first check; glass area needs the window's lining and panel data.

Know the script's limits before you reuse it. It counts every window on a space's storey for that space, which is right only when each storey has one space, as in the reference building; with two rooms on a floor, each would be credited with the whole facade, so the script skips such spaces rather than give a wrong answer. For a real building, each window has to be tied to the room it lights, for example through the space boundaries of [21.1](../part-3-building-elements/21-spaces-and-zones/1-space-boundaries.md). It also assumes the model is in metres, and that the quantity take-off has given each space a floor area; a space without one is skipped. And a frame-area ratio is a rule of thumb, not a measure of light: [42.1](../part-6-model-to-site/42-visualization-in-cycles/1-radiance.md) simulates the light itself.

### What Bonsai doesn't notice

A script changes the IFC data directly, behind Bonsai's back:

- **Undo doesn't cover it.** ++ctrl+z++ undoes Bonsai operations, not script changes. To go back, reopen the saved file. That's why step 1 is *save*.
- **Panels can show old values.** Bonsai caches what its panels display. End scripts that change data with:

    ```python
    import bonsai.bim.handler
    bonsai.bim.handler.refresh_ui_data()
    ```
- **Geometry isn't redrawn.** Changing a representation from a script doesn't update the Blender object. Keep scripts that change geometry outside Blender, or reload the model afterwards.

## Computing from geometry

Quantities in a model are only as good as whoever calculated them. IfcOpenShell can compute geometry itself. [`wall_volumes.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/scripts/wall_volumes.py) checks every wall's stored volume against its actual geometry:

*External Python · geometry report · pass a copy of the IFC as the first argument*

```python
import sys

import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as E
import ifcopenshell.util.selector
import ifcopenshell.util.shape

model = ifcopenshell.open(sys.argv[1])
settings = ifcopenshell.geom.settings()

for wall in ifcopenshell.util.selector.filter_elements(model, "IfcWall"):
    shape = ifcopenshell.geom.create_shape(settings, wall)
    computed = ifcopenshell.util.shape.get_volume(shape.geometry)
    stored = E.get_pset(wall, "Qto_WallBaseQuantities", "NetVolume")
    storey = E.get_container(wall).Name
    print(f"{wall.GlobalId}  {storey:<12} computed {computed:7.3f} m³  stored {stored:7.3f} m³")
```

```
3$4et753D4rR6ej6mMXAZx  Level 1      computed  11.814 m³  stored  11.814 m³
2z_9nXaJn8RAxeB$t9671U  Ground Floor computed  14.985 m³  stored  14.985 m³
0hp3t_wK1Dn9pZZM8Pmvgg  Ground Floor computed  22.697 m³  stored  22.697 m³
…
```

They agree: the stored quantities came from the same engine in [Chapter 34](../part-6-model-to-site/34-quantity-takeoff.md). Run the same check on a model from another tool and they often won't. `create_shape` includes the opening cuts, so this is the *net* volume. `ifcopenshell.util.shape` also has areas, footprints, bounding boxes and elevations; all twelve walls take 0.15 seconds.

## In depth, on the Rheinhafen Quarter

The KMU building is small enough that nothing above is slow and nothing is far from anything else. The Rheinhafen Quarter is neither: its architecture model has about 49,000 entities, and four consultants' models sit beside it. This half of the chapter works on those, from a Python outside Blender, with `ARC-28-sustainability.ifc` and `MEC-03-handover.ifc` from [Chapter 81](../part-12-construction-and-operation/81-sustainability-energy-carbon.md) and [Chapter 80](../part-12-construction-and-operation/80-handover-brick-digital-twins.md).

### An entity close up

*External Python · work folder with ARC-28 · start the shared read-only session*

```python
import ifcopenshell

model = ifcopenshell.open("ARC-28-sustainability.ifc")
wall = next(w for w in model.by_type("IfcWall") if w.Name == "Level 1 external wall north")
print(wall)
print(wall.id(), wall.is_a(), wall[2], wall.Name)
print(list(wall.get_info(recursive=False)))
print(sorted({r.is_a() for r in model.get_inverse(wall)}))
print(len(model.traverse(wall)), len(model.traverse(wall, max_levels=1)))
```

```text
#9769=IfcWall('1YC6glMlTThuRQ1CSxS$$J',$,'Level 1 external wall north',$,$,#9776,#9790,$,$)
9769 IfcWall Level 1 external wall north Level 1 external wall north
['id', 'type', 'GlobalId', 'OwnerHistory', 'Name', 'Description', 'ObjectType', 'ObjectPlacement', 'Representation', 'Tag', 'PredefinedType']
['IfcRelAssignsToControl', 'IfcRelAssignsToProduct', 'IfcRelAssociatesMaterial', 'IfcRelConnectsPathElements', 'IfcRelContainedInSpatialStructure', 'IfcRelDefinesByProperties', 'IfcRelDefinesByType', 'IfcRelVoidsElement']
53 3
```

The printed line is the wall exactly as it's written in the file. Its attributes can be read by name or by position (`wall[2]` is the third, `Name`). The step number, `9769`, belongs to this copy of the file and changes when it's written again; the `GlobalId` is the wall's identity for life.

The wall's own attributes say little. Almost everything about it is in the **relationships that point at it**, which `get_inverse` finds: its type, material, property sets and container, the openings cut in it, the two walls it's joined to, the drawing it's annotated on (`IfcRelAssignsToProduct`) and the task that builds it (`IfcRelAssignsToControl`, [Chapter 78](../part-12-construction-and-operation/78-5d-costs-and-programme.md)). `ifcopenshell.util.element` reads those relationships for you, so you rarely call `get_inverse` yourself, but it's what to reach for when no helper exists. `traverse` goes the other way, collecting the wall and everything it refers to: 53 entities in all, or 3 if you stop one level down (the wall itself, its placement and its representation; its owner history is unset).

### The schema is data too

Every class, attribute and inverse is described in the schema, and IfcOpenShell lets you read it:

*External Python · same session · inspect schema metadata*

```python
import ifcopenshell.ifcopenshell_wrapper as W

door = W.schema_by_name(model.schema).declaration_by_name("IfcDoor")
print(door.supertype().name(), [a.name() for a in door.all_attributes()][-5:], len(door.all_inverse_attributes()))
```

```text
IfcBuildingElement ['OverallHeight', 'OverallWidth', 'PredefinedType', 'OperationType', 'UserDefinedOperationType'] 24
```

That's the way to write a script that works in more than one schema. IFC4's `IfcBuildingElement` is IFC4X3's `IfcBuiltElement`: `model.by_type("IfcBuiltElement")` fails on this IFC4 file, and `wall.is_a("IfcBuiltElement")` quietly returns `False`. Look the name up in the schema of the file you've opened rather than hard-coding either.

### Selector queries

For most "find me all the …" questions, `ifcopenshell.util.selector` has a query language, the same one as Bonsai's search ([Chapter 27](../part-4-data/27-bulk-editing.md)):

*External Python · same session · filter the open model*

```python
import ifcopenshell.util.selector as S

for query in ["IfcWall, /Pset_WallCommon/.IsExternal=TRUE",
              "IfcWindow, type=W-135-200",
              "IfcSpace, Qto_SpaceBaseQuantities.NetFloorArea > 80",
              'IfcElement, location="Level 1"',
              "IfcWall, material=Concrete"]:
    print(f"{query:<55} {len(S.filter_elements(model, query))}")

space = next(s for s in model.by_type("IfcSpace") if s.Name == "01.03")
print(round(S.get_element_value(space, "Qto_SpaceBaseQuantities.NetFloorArea"), 2), S.get_element_value(wall, "type.Name"),
      S.get_element_value(wall, "container.Name"))
```

```text
IfcWall, /Pset_WallCommon/.IsExternal=TRUE              42
IfcWindow, type=W-135-200                               36
IfcSpace, Qto_SpaceBaseQuantities.NetFloorArea > 80     21
IfcElement, location="Level 1"                          181
IfcWall, material=Concrete                              93
216.11 EW-385 Level 1
```

`get_element_value` is the other half: one value from one element, by a path that can follow relationships (`type.Name`, `container.Name`). A query string can live in a settings file or a spreadsheet column, which makes it the natural way to let colleagues who don't write Python say what a script should work on.

### Types and occurrences

A property can be set on a type, on an occurrence, or on both. `get_pset` and `get_psets` return what applies to the occurrence: the type's values, overridden by the occurrence's own. That's usually what you want, but it can surprise a script that then edits the set it got back.

*External Python · working copy only · change memory and discard by reopening*

```python
import ifcopenshell.api.pset
import ifcopenshell.util.element as U

door = model.by_type("IfcDoor")[0]
print(U.get_pset(door, "Pset_DoorCommon"))
model.begin_transaction()
pset = ifcopenshell.api.pset.add_pset(model, product=door, name="Pset_DoorCommon")
ifcopenshell.api.pset.edit_pset(model, pset=pset, properties={"FireRating": "T30"})
model.end_transaction()
print(U.get_pset(door, "Pset_DoorCommon"))
model.undo()
print(U.get_pset(door, "Pset_DoorCommon"))
```

```text
{'IsExternal': True, 'FireRating': 'NONE', 'id': 17620}
{'IsExternal': True, 'FireRating': 'T30', 'id': 54266}
{'IsExternal': True, 'FireRating': 'NONE', 'id': 17620}
```

Before the edit, the door's `Pset_DoorCommon` is its type's: note the `id`. `add_pset` on the occurrence makes a new set of its own, and from then on `get_pset` merges the two: `IsExternal` from the type, `FireRating` from the door. Had the script edited the set with `id` 17620 instead, it would have changed every door of that type.

The `begin_transaction`, `end_transaction` and `undo` around it are IfcOpenShell's own undo, outside Blender: everything between the first two is undone as one step. It makes a script that tries something, checks the result and backs out cheap to write. Inside Bonsai, the Blender undo stack does this job ([Chapter 86](86-operators-panels-properties.md)).

### Geometry in bulk

`create_shape` one element at a time is simple, and for a few hundred elements it's fine. For a whole model, the **geometry iterator** processes elements in parallel and reuses work it's already done, such as a shared type's representation:

*External Python · same session · geometry iterator, read only*

```python
import multiprocessing
import ifcopenshell.geom

settings = ifcopenshell.geom.settings()
iterator = ifcopenshell.geom.iterator(settings, model, multiprocessing.cpu_count(),
                                      exclude=model.by_type("IfcOpeningElement"))
count = 0
if iterator.initialize():
    while True:
        shape = iterator.get()          # shape.id, shape.guid, shape.geometry, shape.transformation
        count += 1
        if not iterator.next():
            break
print(count)
```

```text
1170
```

On the two-core machine this book is tested on, the architecture model's 1,170 shapes take 4.4 s with the iterator and 5.2 s one by one; with eight cores the iterator's lead is far larger. Pass `include` or `exclude` to limit it to the classes you need: the openings are excluded here because their shapes are only ever used to cut others.

### Across models: what's in which room

The services models don't know about rooms. `MEC-03-handover.ifc` places 42 air terminals by storey; which office each one serves is a spatial question, and IfcOpenShell's **tree** answers spatial questions quickly. Put the architecture model's spaces in a tree, then ask it which space contains each terminal's insertion point:

*External Python · add MEC-03 to the same folder · spatial query*

```python
import collections
import ifcopenshell.ifcopenshell_wrapper as W
import ifcopenshell.util.placement as P

mechanical = ifcopenshell.open("MEC-03-handover.ifc")
settings = ifcopenshell.geom.settings()
settings.set("use-world-coords", True)
settings.set("iterator-output", W.NATIVE)            # the tree needs the geometry kernel's own shapes
tree = ifcopenshell.geom.tree()
tree.add_iterator(ifcopenshell.geom.iterator(settings, model, multiprocessing.cpu_count(),
                                             include=model.by_type("IfcSpace")))

rooms = collections.Counter()
for terminal in mechanical.by_type("IfcAirTerminal"):
    point = tuple(float(v) for v in P.get_local_placement(terminal.ObjectPlacement)[:3, 3])
    spaces = [e for e in tree.select(point) if e.is_a("IfcSpace")]
    rooms[spaces[0].LongName if spaces else "(none)"] += 1
    if spaces and "core" in spaces[0].LongName:
        print(terminal.Name, "is in the", spaces[0].LongName)
print(dict(rooms))
```

```text
Level 2 diffuser north 5 is in the East core
Level 2 diffuser north 6 is in the East core
…
{'Office west': 6, 'Meeting room': 6, 'Office east': 24, 'East core': 6}
```

It runs in a fraction of a second, and it finds something the clash tests of [Chapter 68](../part-10-coordination-in-practice/68-clash-detection-rules.md) didn't: on each office floor, two of the north diffusers are inside the east core's stair and lift lobby. They don't clash with anything, because the core's walls are around them, not through them. The mechanical engineer laid the diffusers on a regular grid and the grid runs through the core. It's a BCF topic for HTS ([Chapter 69](../part-10-coordination-in-practice/69-bcf-and-bcf-servers.md)), and a good example of a check that only a script asks.

The tree works because both models share one coordinate system ([Chapter 66](../part-10-coordination-in-practice/66-federating-in-the-viewer.md)): a model with its own false origin needs its points moved first. It can also select by box (`select_box`) and find clashes (`clash_collision_many`), which is what IfcClash uses underneath.

### How fast is it?

| Job, on the architecture model | Time |
| --- | --- |
| Open the file (49,987 entities) | 0.07 s |
| `by_type("IfcElement")` | effectively instant: indexed |
| Write it back | 0.18 s |
| All its shapes, with the iterator on two cores | 4.4 s |
| A tree of its 45 spaces, and 42 points looked up in it | 0.2 s |

Reading and writing are rarely the slow part. Geometry is, so compute it once, keep what you need, and work from that.

## Common problems

**`ModuleNotFoundError: No module named 'ifcopenshell'`.**
: Outside Blender, the Python you're running doesn't have IfcOpenShell. See [Which Python](#which-python).

**`NameError: name 'tool' is not defined`.**
: Blender doesn't import Bonsai's modules into the Python Console or the Text Editor. Start every script with `import bonsai.tool as tool`.

**The script ran, but the panel shows nothing new.**
: Bonsai's panel cache. Run `bonsai.bim.handler.refresh_ui_data()`, as in [What Bonsai doesn't notice](#what-bonsai-doesnt-notice).

**`by_type("IfcBuiltElement")` fails, or `is_a` returns `False` for every element.**
: The class is IFC4X3's; in IFC4 it's `IfcBuildingElement`. Check `model.schema` and look the class up in that schema.

**`tree.add_iterator` fails with "requires native brep elements".**
: The iterator is producing triangulated shapes. Set `iterator-output` to `ifcopenshell.ifcopenshell_wrapper.NATIVE` in its settings.

**`tree.select(point, extend=…)` finds nothing.**
: For a point, leave `extend` out: on 0.9.0post1 a point query with `extend` returned no spaces even for points well inside them.

**A property set appears twice.**
: The script added it on each run. Look for the existing set first, as `daylight.py` does, and delete the duplicate in *Property Sets*.

## Checkpoint

[`82-scripted.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/82-scripted.ifc): the `KMU_Daylight` property set on the three spaces. The scripts are in [`project/scripts`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/kmu/scripts).

The second half changes nothing in the Rheinhafen Quarter's models.

## Next

[Chapter 84](84-corner-curtain-wall.md) starts Part 13's running example: Building A's curtain wall turns a corner, and Bonsai has no tool for that. [Chapter 89](89-ifcpatch-recipes.md) packages a script like the daylight check as an IfcPatch recipe, so anyone can run it from Bonsai's Patch panel.

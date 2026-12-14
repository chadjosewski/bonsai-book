# 43. IfcOpenShell in Python

--8<-- "tested-on.md"

Everything Bonsai does, it does through IfcOpenShell: a library that reads, edits and writes IFC files. You've already used it in a few one-off snippets in Parts 6 and 7. This chapter shows the library properly: how to query a model, how to change it safely, how to compute from its geometry, and where scripts run.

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

```python
import bonsai.tool as tool
import ifcopenshell.util.element as E

model = tool.Ifc.get()
model.schema                      # 'IFC4'
model.by_type("IfcWindow")        # all eight windows
door = model.by_type("IfcDoor")[0]
door.Name, door.GlobalId          # ('D01', '3h0lM$NJz609UxOc3cGysa')
E.get_type(door).Name             # 'D01'
E.get_container(door).Name        # 'Ground Floor'
E.get_pset(door, "Pset_DoorCommon", "FireRating")   # 'EI 30'
```

The pieces you'll use most:

| Call | Returns |
| --- | --- |
| `model.by_type("IfcWall")` | Every wall, including subclasses |
| `model.by_guid(door.GlobalId)`, `model.by_id(door.id())` | One entity, by GlobalId (here the door's is `3h0lM$NJz609UxOc3cGysa`) or by its `#` number in the file (`2794` for the door in `38-validated.ifc`; numbers change between files, GlobalIds don't) |
| `element.Name`, `element.is_a()`, `element.is_a("IfcElement")` | Attributes, the class, a class test |
| `E.get_type`, `E.get_types` | An occurrence's type; a type's occurrences |
| `E.get_container`, `E.get_aggregate`, `E.get_contained` | The storey an element is in; the whole a part belongs to; what a storey contains |
| `E.get_psets(element)`, `E.get_pset(element, name, prop)` | All property and quantity sets as a dictionary; one set or one value. Values from the type are included unless the occurrence overrides them |
| `E.get_material(element)` | The material, layer set or profile set |
| `ifcopenshell.util.selector.filter_elements(model, query)` | Elements matching a selector query, the same syntax as the search in [Chapter 24](../part-4-data/24-bulk-editing.md#selector-syntax) |

Spaces are *aggregated* into a storey, not contained in it, so `E.get_container(space)` returns `None` and `E.get_aggregate(space)` returns the storey. The [spatial structure](../part-2-project-setup/08-spatial-structure/index.md) decides which call you need.

## A report, outside Blender

[`window_report.py`](https://github.com/cjosewski/bonsai-book/blob/main/project/scripts/window_report.py) writes every window to a CSV file:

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

Run it from the `project` folder of a copy of the repository, where the checkpoint is and the script is in `scripts/`, with Python that has the same IfcOpenShell version as Bonsai ([below](#which-python)):

```
python scripts/window_report.py 38-validated.ifc windows.csv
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
        & "C:\Program Files\Blender Foundation\Blender 5.2\5.2\python\bin\python.exe" scripts/window_report.py 38-validated.ifc windows.csv
        ```

    === "macOS"

        ```bash
        export PYTHONPATH="$HOME/Library/Application Support/Blender/5.2/extensions/.local/lib/python3.13/site-packages"
        /Applications/Blender.app/Contents/Resources/5.2/python/bin/python3.13 scripts/window_report.py 38-validated.ifc windows.csv
        ```

    === "Linux"

        ```bash
        export PYTHONPATH="$HOME/.config/blender/5.2/extensions/.local/lib/python3.13/site-packages"
        /path/to/blender-5.2/5.2/python/bin/python3.13 scripts/window_report.py 38-validated.ifc windows.csv
        ```

## Changing a model, inside Bonsai

The practice's design brief asks for windows of at least 10% of the floor area in every room, the shop included. [`daylight.py`](https://github.com/cjosewski/bonsai-book/blob/main/project/scripts/daylight.py) works out each space's ratio and records it in a property set, `KMU_Daylight`, so it can be scheduled and checked like any other data.

1. Save your model.
2. Switch an area to the **Text Editor**, click **Open** and choose `daylight.py`, or **New** and paste it in.
3. Click the **Run Script** button (▶) in the header, or press ++alt+p++ with the pointer over the text.

![Screenshot 43-01 · The script in the Text Editor, and the property set it wrote on space 1.01](images/43-01-script-and-pset.png)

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

None of the spaces meets the target. That's a design finding worth raising, and now it's in the model where an IDS check ([Chapter 25](../part-4-data/25-ids-validation.md)) or a schedule ([Chapter 30](../part-5-documentation/30-schedules.md)) can pick it up.

Three things in the script are worth copying into your own:

- **It runs twice safely.** It looks for an existing `KMU_Daylight` set before adding one. Without that check, each run would add another set with the same name.
- **It uses the API to write.** `add_pset` creates the property set and its relationship to the space; `edit_pset` picks IFC data types from the Python values: `IfcReal` for the numbers, `IfcBoolean` for `MeetsTarget`.
- **The window area is the frame size**, `OverallWidth × OverallHeight`. Good enough for a first check; glass area needs the window's lining and panel data.

Know the script's limits before you reuse it. It counts every window on a space's storey for that space, which is right only when each storey has one space, as in the reference building; with two rooms on a floor, each would be credited with the whole facade, so the script skips such spaces rather than give a wrong answer. For a real building, each window has to be tied to the room it lights, for example through the space boundaries of [18.1](../part-3-building-elements/18-spaces-and-zones/1-space-boundaries.md). It also assumes the model is in metres, and that the quantity take-off has given each space a floor area; a space without one is skipped. And a frame-area ratio is a rule of thumb, not a measure of light: [46.1](46-visualization-in-cycles/1-radiance.md) simulates the light itself.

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

Quantities in a model are only as good as whoever calculated them. IfcOpenShell can compute geometry itself. [`wall_volumes.py`](https://github.com/cjosewski/bonsai-book/blob/main/project/scripts/wall_volumes.py) checks every wall's stored volume against its actual geometry:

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

They agree: the stored quantities came from the same engine in [Chapter 31](../part-6-analysis/31-quantity-takeoff.md). Run the same check on a model from another tool and they often won't. `create_shape` includes the opening cuts, so this is the *net* volume. `ifcopenshell.util.shape` also has areas, footprints, bounding boxes and elevations; all twelve walls take 0.15 seconds.

## Common problems

**`ModuleNotFoundError: No module named 'ifcopenshell'`.**
: Outside Blender, the Python you're running doesn't have IfcOpenShell. See [Which Python](#which-python).

**`NameError: name 'tool' is not defined`.**
: Blender doesn't import Bonsai's modules into the Python Console or the Text Editor. Start every script with `import bonsai.tool as tool`.

**The script ran, but the panel shows nothing new.**
: Bonsai's panel cache. Run `bonsai.bim.handler.refresh_ui_data()`, as in [What Bonsai doesn't notice](#what-bonsai-doesnt-notice).

**A property set appears twice.**
: The script added it on each run. Look for the existing set first, as `daylight.py` does, and delete the duplicate in *Property Sets*.

## Checkpoint

[`43-scripted.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/43-scripted.ifc): the `KMU_Daylight` property set on the three spaces. The scripts are in [`project/scripts`](https://github.com/cjosewski/bonsai-book/tree/main/project/scripts).

## Next

[Chapter 44](44-ifcpatch-recipes.md) packages a script like this one as an IfcPatch recipe, so anyone can run it from Bonsai's Patch panel.

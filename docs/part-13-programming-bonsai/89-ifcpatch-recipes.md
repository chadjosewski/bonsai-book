---
shots:
- id: 89-01
  file: images/89-01-custom-recipe.png
  kind: ui
  size: [654, 497]
  status: recipe
  checkpoint: 58-validated
  crop: [3228, 205, 3840, 670]
  wait: 2
  teardown: 'C.restore_panels()

    # Take the recipe out of IfcPatch again.

    import os, importlib.util

    import bonsai.bim.module.patch.prop as patch_prop

    os.remove(os.path.join(importlib.util.find_spec("ifcpatch").submodule_search_locations[0], "recipes", "DaylightCheck.py"))

    patch_prop.ifcpatchrecipes_enum.clear()'
  setup: |
    import os, shutil, importlib.util
    import bonsai.bim.module.patch.prop as patch_prop
    root = C._project_dir()
    # Install the chapter's recipe where IfcPatch keeps its own, as the chapter does, and let the
    # Patch panel list it again (the chapter restarts Blender for that).
    recipes = os.path.join(importlib.util.find_spec("ifcpatch").submodule_search_locations[0], "recipes")
    shutil.copyfile(os.path.join(root, "recipes", "DaylightCheck.py"), os.path.join(recipes, "DaylightCheck.py"))
    patch_prop.ifcpatchrecipes_enum.clear()
    props = bpy.context.scene.BIMPatchProperties
    props.ifc_patch_recipes = "DaylightCheck"
    bpy.ops.bim.update_ifc_patch_arguments(recipe="DaylightCheck")
    props.ifc_patch_input = os.path.join(root, "58-validated.ifc")
    props.ifc_patch_output = os.path.join(root, "38-daylight.ifc")
    C.restore_panels()
    C.open_panels(["BIM_PT_patch"], {"BIM_PT_patch"})
    C.tab("QUALITY")
    C.properties_width(610)
    C.pscroll(-3000)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [139 · Writing and testing IfcPatch recipes](../v1-5-part-17/139.md).

# 89. IfcPatch recipes for a practice

--8<-- "tested-on.md"

[Chapter 67.1](../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md) used three IfcPatch recipes from Bonsai's Patch panel. This chapter covers the rest: what all the built-in recipes do, how to run them from the command line, and how to turn a script like Chapter 83's into a recipe of your own.

## Concepts

A **recipe** is a Python file holding one class, `Patcher`. Its `__init__` takes the model and any arguments; its `patch()` method changes the model. IfcPatch loads the file, runs the recipe and writes the result.

That small contract is the point. A recipe runs the same way from Bonsai's Patch panel, from the command line and from Python, so a fix written once can be used by people who never open a script, and run unattended on every model that arrives.

## The built-in recipes

Bonsai 0.9.0post1 ships 38 recipes. Here is every one, grouped by what it's for, with the settings the Patch panel asks for.

**Take a model apart or combine models**

| Recipe | What it does | Settings |
| --- | --- | --- |
| ExtractElements | Copies the elements a query finds, with everything they depend on, into a new file; not the fills and wall joins between them ([E-42](../appendices/upstream-errata.md)) | **Query**; **Assume Asset Uniqueness By Name** speeds it up by treating same-named profiles, materials and styles as one |
| SplitByBuildingStorey | Writes one file per storey | **Output Dir** |
| MergeProjects | Combines several models into one project | **Filepaths**: the other files to merge in |

**Make a model smaller**

| Recipe | What it does | Settings |
| --- | --- | --- |
| Optimise | Removes duplicated geometry and other repeated data. Lossy: only for read-only copies | — |
| RecycleNonRootedElements | Reuses identical non-rooted entities (points, directions and the like) instead of repeating them. Also only for read-only copies | — |
| MergeStyles | Merges identical styles and colours | — |
| MergeDuplicateTypes | Merges element types that share a **Tag** (Revit's element ID) or another attribute | **Attribute**; **Should Merge Null** |

**Coordinates and placement**

| Recipe | What it does | Settings |
| --- | --- | --- |
| SetFalseOrigin | Moves the model so a chosen local point becomes the origin, and records the map coordinates it corresponds to | **Name**, **X**, **Y**, **Z** (local), **E**, **N**, **H** (map), **Gn Angle** (grid north), **Rotate Angle**, **Reset Spatial Elements** |
| ResetAbsoluteCoordinates | Brings large coordinates in the geometry itself back near the origin | **Mode**, **Automatic Offset Point**, **Threshold**, **X**, **Y**, **Z** |
| OffsetObjectPlacements | Moves and rotates every placement | **X**, **Y**, **Z**, **Should Rotate First**, **Ax**, **Ay**, **Az** |
| OffsetStoreyElevations | Shifts every storey by a height | **Z** |
| SetWorldCoordinateSystem | Sets the origin and rotation of the geometric context | **X**, **Y**, **Z**, **Ax**, **Ay**, **Az** |
| SetRefElevation | Sets every site's reference elevation | **Elevation** |
| ResetSpatialElementLocations | Moves sites, buildings or storeys back to 0,0,0 | **Ifc Class**; **Only Xy** keeps their heights |
| RemoveSiteRepresentation | Deletes sites' 3D geometry | — |

**Fix another tool's export**

| Recipe | What it does | Settings |
| --- | --- | --- |
| FixRevitClassificationCodeTypes | Moves classifications Revit put on occurrences to their types | — |
| RemoveRevitUniformatClassification | Removes Revit's built-in Uniformat classification | — |
| FixRevitTINs, FixRevit2025TINs | Cleans terrain meshes from 12d or Civil 3D so Revit's spot tools work on them | **Filepath**, **Is Solid**; for 2025, **Should Create Edges** |
| FixArchiCADToRevitDoorSwings | Converts Archicad's 2D door swings into a form Revit can show | — |
| FixArchiCADToRevitSpaces | Rebuilds Archicad spaces so Revit opens them as rooms | — |
| ConvertNestToAggregate | Turns nesting into aggregation, which Revit loads | — |
| RegenerateGlobalIds | Gives elements new GlobalIds | **Only Duplicates**: replace only GlobalIds that are duplicated or malformed, or renew all. Either way some IDs change, so BCF topics, links and other files that point at those elements can lose them: keep the output's before-and-after list of IDs, and reopen an existing BCF ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md)) against the patched copy to check that its viewpoints still select the right elements |

**Help a weak viewer**

| Recipe | What it does | Settings |
| --- | --- | --- |
| DowngradeIndexedPolyCurve | Replaces IFC4 indexed polycurves with plain polylines, approximating arcs | — |
| TessellateElements | Converts the matching elements' bodies to meshes (faceted breps in IFC2X3). Styles aren't kept | **Query** (`IfcBeam` by default), **Force Faceted Brep** |

**Data**

| Recipe | What it does | Settings |
| --- | --- | --- |
| ConvertPropertiesToQuantities | Copies a property into a standard quantity. The property stays | **Property Name**, **Quantity Name** |
| UnsharePsets | Gives every element its own copy of shared property sets | **Query** |
| AssignConstituentFractions | Sets each material constituent's fraction from its width | — |
| ExtractPropertiesToSQLite | Writes properties and relationships to an SQLite database, as simple key–value pairs | — |
| Ifc2Sql | Converts the whole model to SQLite or MySQL | **Sql Type**, server details for MySQL, and options for the full schema, inverses, property sets and geometry |
| PurgeData | Removes properties, quantities, materials, styles, types, classifications, documents, groups and systems, leaving mainly geometry. It keeps people, organisations and owner history, georeferencing, GlobalIds, cost and work schedules, and the file header (see [Chapter 67.1](../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md)). For resets, or as a first pass on a copy before you check it by hand; not, on its own, for confidentiality | — |

**Schema and units**

| Recipe | What it does | Settings |
| --- | --- | --- |
| Migrate | Converts the model to another IFC version | **Schema** |
| ConvertLengthUnit | Converts every length to another unit | **Unit** |

**Infrastructure**

| Recipe | What it does | Settings |
| --- | --- | --- |
| AGS2IFC | Builds a new IFC4X3 model of boreholes and strata from an AGS 3 geotechnical file | **Ags File**, **Docs Dir** |
| AddGeometricRepresentationToAlignment | Adds geometry to alignment layouts that have none | — |
| AddLinearPlacementFallbackPosition | Adds a plain coordinate fallback to every linear placement | — |
| AddZeroLengthSegmentToAlignment | Adds the zero-length end segment alignment layouts need | — |
| PatchStationReferentPosition | Places unplaced alignment referents by their station values | — |

Each recipe's description, with its arguments, is the tooltip on the **Recipes** list in the Patch panel, and in the [IfcPatch documentation](https://docs.ifcopenshell.org/ifcpatch.html).

## Running recipes

### From Bonsai

*Quality and Coordination › Quality Control › Patch*, as in [Chapter 67.1](../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md#the-patch-panel): choose a recipe, an input and an output file, fill in its arguments, and click **Execute IFCPatch**.

!!! danger "Give the output its own name"
    In Bonsai, as on the command line, an empty output writes the result over the input file. Check the output box holds a new file name before you click **Execute IFCPatch**.

**Preset** saves the arguments you've filled in under a name, per recipe, so a query you use every week is one click away.

### From the command line

IfcPatch has a command-line interface. With a Python that has IfcOpenShell (see [Which Python](83-ifcopenshell-python.md#which-python); `pip install ifcpatch` adds it to a pip install):

*Terminal · project/kmu · external IfcPatch, new output path*

```
python -m ifcpatch -i 58-validated.ifc -o level-1.ifc -r ExtractElements -a 'IfcElement, location = "Level 1"'
```

| Option | Meaning |
| --- | --- |
| `-i` | Input file |
| `-o` | Output file |
| `-r` | Recipe name, exactly as listed above |
| `-a` | The recipe's arguments, in order |
| `-l` | Log file. Default: `ifcpatch.log` in the current folder |

That command writes Level 1's 10 elements and their 5 openings to `level-1.ifc`.

!!! danger "Always give `-o`"
    Without `-o`, IfcPatch writes the result **over the input file**. For a recipe that writes its results elsewhere, such as SplitByBuildingStorey, it still rewrites the input. Keep the original under version control ([Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md)) or always name an output.

### From Python

*External Python · same directory · read the working IFC and write a separate result*

```python
import ifcopenshell
import ifcpatch

model = ifcopenshell.open("58-validated.ifc")
output = ifcpatch.execute({"file": model, "recipe": "ExtractElements", "arguments": ["IfcWall"]})
ifcpatch.write(output, "walls.ifc")
```

Use this when one script runs several recipes in a row, or runs a recipe on every file in a folder.

### Splitting by storey

SplitByBuildingStorey writes one file per storey, named `0-Ground Floor.ifc`, `1-Level 1.ifc` and so on, into the folder you give it. Each file keeps the whole spatial structure and every space, but only the storey's own elements. On Linux it works. On Windows it stops with *could not replace the existing file*: listed as [E-21](../appendices/upstream-errata.md). On Windows, run ExtractElements once per storey instead, with the query `IfcElement, location = "Level 1"`.

## Write your own recipe

[Chapter 83](83-ifcopenshell-python.md)'s daylight script, as a recipe: [`DaylightCheck.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/recipes/DaylightCheck.py).

*External Python · recipe module · edit an in-memory copy*

```python
from logging import Logger

import ifcopenshell
import ifcopenshell.api.pset
import ifcopenshell.util.element as E
import ifcpatch


class Patcher(ifcpatch.BasePatcher):
    def __init__(self, file: ifcopenshell.file, logger: Logger, target: float = 0.1):
        """Record each space's window-to-floor ratio in KMU_Daylight.

        For every space, adds up the frame size of the windows on its storey,
        divides by the space's net floor area, and writes the result to the
        KMU_Daylight property set. Running it again updates the values.

        :param target: The smallest acceptable ratio of window area to floor
            area, from 0 to 1. Sets MeetsTarget.
        """
        super().__init__(file, logger)
        self.target = float(target)

    def patch(self) -> None:
        spaces = self.file.by_type("IfcSpace")
        for space in spaces:
            storey = E.get_aggregate(space)
            floor_area = E.get_pset(space, "Qto_SpaceBaseQuantities", "NetFloorArea")
            if not storey or not floor_area or floor_area <= 0:
                self.logger.warning("Skipped %s: no storey or no floor area", space.Name)
                continue
            # Every window on the storey counts for the space: one space per storey only.
            if sum(E.get_aggregate(other) == storey for other in spaces) > 1:
                self.logger.warning("Skipped %s: its storey has more than one space", space.Name)
                continue
            windows = [e for e in E.get_contained(storey) if e.is_a("IfcWindow")]
            window_area = sum((w.OverallWidth or 0) * (w.OverallHeight or 0) for w in windows)
            ratio = window_area / floor_area

            pset = E.get_pset(space, "KMU_Daylight")
            if pset:
                pset = self.file.by_id(pset["id"])
            else:
                pset = ifcopenshell.api.pset.add_pset(self.file, product=space, name="KMU_Daylight")
            ifcopenshell.api.pset.edit_pset(
                self.file,
                pset=pset,
                properties={
                    "WindowArea": round(window_area, 2),
                    "WindowToFloorRatio": round(ratio, 3),
                    "MeetsTarget": ratio >= self.target,
                },
            )
            self.logger.info("%s: %.1f%% (target %.0f%%)", space.Name, ratio * 100, self.target * 100)
```

What makes it a good recipe:

- **The docstring is the interface.** Bonsai reads it: the text below the first line becomes the tooltip, and each `:param name:` line describes an argument.
- **Type hints become fields.** `target: float = 0.1` shows as a number field called *Target*, set to 0.10. Use `str`, `int`, `float` or `bool`; `Literal["A", "B"]` gives a drop-down list.
- **Arguments may arrive as text.** From the command line, `-a 0.1` passes the string `"0.1"`. Convert it, as `float(target)` does.
- **It checks its inputs.** A space with no floor area is skipped with a warning in the log, not a crash halfway through.
- **It writes with the API**, and it's safe to run twice, for the reasons in [Chapter 83](83-ifcopenshell-python.md#changing-a-model-inside-bonsai).

### Running it from the command line

Point the `IFCPATCH_RECIPE_DIR` environment variable at the folder holding your recipe:

=== "Windows (PowerShell)"

    ```powershell
    $env:IFCPATCH_RECIPE_DIR = "D:\KMU\recipes"
    python -m ifcpatch -i 58-validated.ifc -o 38-daylight.ifc -r DaylightCheck -a 0.1
    ```

=== "macOS and Linux"

    ```bash
    IFCPATCH_RECIPE_DIR=~/kmu/recipes python -m ifcpatch -i 58-validated.ifc -o 38-daylight.ifc -r DaylightCheck -a 0.1
    ```

The log, `ifcpatch.log`, gets one line per space:

```
INFO:IFCPatch:0.01: 5.9% (target 10%)
INFO:IFCPatch:1.01: 3.4% (target 10%)
INFO:IFCPatch:2.01: 3.4% (target 10%)
```

!!! warning "The variable replaces the built-in recipes"
    While `IFCPATCH_RECIPE_DIR` is set, IfcPatch looks for **every** recipe in that folder, and the built-in ones fail with *No such file or directory*. Set it only for the commands that run your own recipes, as the macOS and Linux example does.

### Running it from Bonsai

The Patch panel lists only the recipes in IfcPatch's own `recipes` folder, inside Bonsai's installation. To add yours:

1. Find the folder: in Blender's Python Console, run

    ```python
    import ifcpatch, os; os.path.join(os.path.dirname(ifcpatch.__file__), "recipes")
    ```

2. Copy `DaylightCheck.py` into it.
3. Restart Blender. Bonsai reads the list of recipes once per session.

![Screenshot 89-01 · DaylightCheck in the Patch panel, its Target argument read from the code](images/89-01-custom-recipe.png){ width="480" }

The folder belongs to Bonsai: **updating Bonsai deletes your recipe**. Keep the original in your own project folder, or in Git, and copy it back after each update. For recipes that a whole office shares, the command line with `IFCPATCH_RECIPE_DIR` is easier to maintain.

## Recipes for a practice

A recipe written for one job is a script. A recipe kept in the office standard, tested and run the same way by everyone, is part of how the practice works. The KMU office keeps its recipes beside its standard, in [`project/harbour/standard/recipes`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/harbour/standard/recipes), and everyone's `IFCPATCH_"""KMU office recipe: material data from the office's table (Chapter 89).

Licence: GPL-3.0-or-later.
"""
import csv
from logging import Logger

import ifcopenshell
import ifcopenshell.api.pset
import ifcopenshell.util.element
import ifcpatch

SETS = {"ThermalConductivity": "Pset_MaterialThermal", "MassDensity": "Pset_MaterialCommon", "GWP_A1A3": "KMU_Carbon"}


class Patcher(ifcpatch.BasePatcher):
    def __init__(self, file: ifcopenshell.file, logger: Logger, table: str = "materials.csv",
                 overwrite: bool = False):
        """Fill in each material's thermal, density and carbon data from the office's table.

        Matches materials by name. Values already in the model are kept unless Overwrite is
        ticked. Materials the table doesn't know are listed in the log, so they can be added.

        :param table: The office's material table, a CSV file with the columns Material,
            ThermalConductivity (W/(m·K)), MassDensity (kg/m³) and GWP_A1A3 (kg CO2e/kg).
        :param overwrite: Replace values the model already has.
        """
        super().__init__(file, logger)
        self.table = table
        self.overwrite = overwrite in (True, "True", "true", "1")

    def patch(self) -> None:
        with open(self.table, newline="", encoding="utf-8") as stream:
            rows = {row["Material"]: row for row in csv.DictReader(stream)}
        filled, unknown = 0, []
        for material in self.file.by_type("IfcMaterial"):
            row = rows.get(material.Name)
            if row is None:
                unknown.append(material.Name)
                continue
            for column, set_name in SETS.items():
                current = ifcopenshell.util.element.get_pset(material, set_name)
                if current and current.get(column) is not None and not self.overwrite:
                    continue
                pset = self.file.by_id(current["id"]) if current else ifcopenshell.api.pset.add_pset(
                    self.file, product=material, name=set_name)
                ifcopenshell.api.pset.edit_pset(self.file, pset=pset, properties={column: float(row[column])})
                filled += 1
        self.logger.info("%d values filled in on %d materials", filled, len(self.file.by_type("IfcMaterial")))
        for name in sorted(unknown):
            self.logger.warning("Not in the table: %s", name)_DIR` points there, so the Patch panel lists them next to IfcPatch's own.

### Data from the office's tables

[Chapter 81](../part-12-construction-and-operation/81-sustainability-energy-carbon.md) gave every material in the Rheinhafen Quarter its thermal conductivity, density and carbon. The values came from a table the office keeps, [`standard/materials.csv`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/standard/materials.csv), one row per material:

```text
Material,ThermalConductivity,MassDensity,GWP_A1A3
Concrete,2.3,2400,0.15
Waterproof concrete,2.3,2400,0.16
Mineral wool,0.035,30,1.3
…
```

The same table should reach every model the office touches: its own other projects, and the consultants' models it receives. That's a recipe, [`ApplyMaterialData.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/standard/recipes/ApplyMaterialData.py):

*External Python · recipe module · table-driven material changes*

```python
"""KMU office recipe: material data from the office's table (Chapter 89).

Licence: GPL-3.0-or-later.
"""
import csv
from logging import Logger

import ifcopenshell
import ifcopenshell.api.pset
import ifcopenshell.util.element
import ifcpatch

SETS = {"ThermalConductivity": "Pset_MaterialThermal", "MassDensity": "Pset_MaterialCommon", "GWP_A1A3": "KMU_Carbon"}


class Patcher(ifcpatch.BasePatcher):
    def __init__(self, file: ifcopenshell.file, logger: Logger, table: str = "materials.csv",
                 overwrite: bool = False):
        """Fill in each material's thermal, density and carbon data from the office's table.

        Matches materials by name. Values already in the model are kept unless Overwrite is
        ticked. Materials the table doesn't know are listed in the log, so they can be added.

        :param table: The office's material table, a CSV file with the columns Material,
            ThermalConductivity (W/(m·K)), MassDensity (kg/m³) and GWP_A1A3 (kg CO2e/kg).
        :param overwrite: Replace values the model already has.
        """
        super().__init__(file, logger)
        self.table = table
        self.overwrite = overwrite in (True, "True", "true", "1")

    def patch(self) -> None:
        with open(self.table, newline="", encoding="utf-8") as stream:
            rows = {row["Material"]: row for row in csv.DictReader(stream)}
        filled, unknown = 0, []
        for material in self.file.by_type("IfcMaterial"):
            row = rows.get(material.Name)
            if row is None:
                unknown.append(material.Name)
                continue
            for column, set_name in SETS.items():
                current = ifcopenshell.util.element.get_pset(material, set_name)
                if current and current.get(column) is not None and not self.overwrite:
                    continue
                pset = self.file.by_id(current["id"]) if current else ifcopenshell.api.pset.add_pset(
                    self.file, product=material, name=set_name)
                ifcopenshell.api.pset.edit_pset(self.file, pset=pset, properties={column: float(row[column])})
                filled += 1
        self.logger.info("%d values filled in on %d materials", filled, len(self.file.by_type("IfcMaterial")))
        for name in sorted(unknown):
            self.logger.warning("Not in the table: %s", name)
```

What makes it a practice recipe rather than a one-off:

- **It doesn't overwrite by default.** A value already in a model may be a manufacturer's, put there on purpose. **Overwrite** is there, unticked.
- **It reports what it couldn't do.** A material the table doesn't know isn't an error, but it's listed, because it's the next row someone has to add.
- **It's safe to run twice.** The second run fills in nothing.
- **The data is a file, not code.** The office updates the table without touching the recipe.

Run on the Rheinhafen Quarter's model from before step 28, `ARC-27-programme.ifc`, and then again on the result, from Python:

*External Python · copied table and IFC · compare the return before accepting it*

```python
import logging
import ifcopenshell
import ifcpatch

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
model = ifcopenshell.open("ARC-27-programme.ifc")
model = ifcpatch.execute({"input": "ARC-27-programme.ifc", "file": model, "recipe": "ApplyMaterialData",
                          "arguments": ["standard/materials.csv"]})
ifcpatch.execute({"input": "ARC-27-programme.ifc", "file": model, "recipe": "ApplyMaterialData",
                  "arguments": ["standard/materials.csv"]})
```

```text
INFO 45 values filled in on 16 materials
WARNING Not in the table: Steel, hot-dip galvanised
INFO 0 values filled in on 16 materials
WARNING Not in the table: Steel, hot-dip galvanised
```

The first run found a gap: the railings' galvanised steel had no row, so it had no data, and the first version of step 28, which had its own copy of the values, had missed it too. The row was added to the table, and step 28 now reads the table instead of keeping a copy, so the two can't drift apart again. With the row in, the recipe's result matches `ARC-28-sustainability.ifc` value for value.

On the structural engineer's `STR-02-analysis.ifc` it fills in 27 values on 10 materials and lists `B500B`, the reinforcing steel, as unknown: their material names follow their own standard. That's the conversation to have with the consultant, and the recipe's log is the list to have it with.

### Keeping the recipes honest

A recipe the whole office runs needs the same care as the curtain wall tool of [Chapter 85](85-geometry-from-code.md): tests, run on every change. [Chapter 90](90-validation-in-ci.md) runs this recipe on the Rheinhafen Quarter's model in CI and checks its result against step 28's checkpoint.

## Common problems

**My recipe isn't in the Recipes list.**
: It isn't in IfcPatch's `recipes` folder, or Blender hasn't been restarted since you copied it. After a Bonsai update, copy it again.

**`FileNotFoundError: ... ExtractElements.py`.**
: `IFCPATCH_RECIPE_DIR` is still set. Clear it for built-in recipes.

**The input file changed.**
: The command had no `-o`. Restore the file from your backup or Git.

**`TypeError` comparing a `str` and a `float`.**
: A command-line argument arrived as text. Convert arguments in `__init__`.

## Checkpoint

No model changes. The KMU building's recipe is [`project/recipes/DaylightCheck.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/recipes/DaylightCheck.py); the office's are in [`project/harbour/standard/recipes`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/harbour/standard/recipes), with the table `standard/materials.csv` and their tests.

## Next

[Chapter 90](90-validation-in-ci.md) runs the office's tools and recipes on every change. [Chapter 95](../part-14-specialist-domains/95-large-models.md) covers working with models far bigger than the reference building.

# 44. IfcPatch recipes

--8<-- "tested-on.md"

[Chapter 38](../part-7-coordination/38-merging-and-patching.md) used three IfcPatch recipes from Bonsai's Patch panel. This chapter covers the rest: what all the built-in recipes do, how to run them from the command line, and how to turn a script like Chapter 43's into a recipe of your own.

## Concepts

A **recipe** is a Python file holding one class, `Patcher`. Its `__init__` takes the model and any arguments; its `patch()` method changes the model. IfcPatch loads the file, runs the recipe and writes the result.

That small contract is the point. A recipe runs the same way from Bonsai's Patch panel, from the command line and from Python, so a fix written once can be used by people who never open a script, and run unattended on every model that arrives.

## The built-in recipes

Bonsai 0.9.0post1 ships 38 recipes. Here is every one, grouped by what it's for, with the settings the Patch panel asks for.

**Take a model apart or combine models**

| Recipe | What it does | Settings |
| --- | --- | --- |
| ExtractElements | Copies the elements a query finds, with everything they depend on, into a new file | **Query**; **Assume Asset Uniqueness By Name** speeds it up by treating same-named profiles, materials and styles as one |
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
| RegenerateGlobalIds | Gives elements new GlobalIds | **Only Duplicates**: replace only GlobalIds that are duplicated or malformed, or renew all. Either way some IDs change, so BCF topics, links and other files that point at those elements can lose them: keep the output's before-and-after list of IDs, and reopen an existing BCF ([Chapter 40](../part-7-coordination/40-bcf.md)) against the patched copy to check that its viewpoints still select the right elements |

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
| PurgeData | Removes properties, quantities, materials, styles, types, classifications, documents, groups and systems, leaving mainly geometry. It keeps people, organisations and owner history, georeferencing, GlobalIds, cost and work schedules, and the file header (see [Chapter 38](../part-7-coordination/38-merging-and-patching.md)). For resets, or as a first pass on a copy before you check it by hand; not, on its own, for confidentiality | — |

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

*Quality and Coordination › Quality Control › Patch*, as in [Chapter 38](../part-7-coordination/38-merging-and-patching.md#the-patch-panel): choose a recipe, an input and an output file, fill in its arguments, and click **Execute IFCPatch**.

!!! danger "Give the output its own name"
    In Bonsai, as on the command line, an empty output writes the result over the input file. Check the output box holds a new file name before you click **Execute IFCPatch**.

**Preset** saves the arguments you've filled in under a name, per recipe, so a query you use every week is one click away.

### From the command line

IfcPatch has a command-line interface. With a Python that has IfcOpenShell (see [Which Python](43-ifcopenshell-python.md#which-python); `pip install ifcpatch` adds it to a pip install):

```
python -m ifcpatch -i 38-validated.ifc -o level-1.ifc -r ExtractElements -a 'IfcElement, location = "Level 1"'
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
    Without `-o`, IfcPatch writes the result **over the input file**. For a recipe that writes its results elsewhere, such as SplitByBuildingStorey, it still rewrites the input. Keep the original under version control ([Chapter 45](45-git-and-revisions.md)) or always name an output.

### From Python

```python
import ifcopenshell
import ifcpatch

model = ifcopenshell.open("38-validated.ifc")
output = ifcpatch.execute({"file": model, "recipe": "ExtractElements", "arguments": ["IfcWall"]})
ifcpatch.write(output, "walls.ifc")
```

Use this when one script runs several recipes in a row, or runs a recipe on every file in a folder.

### Splitting by storey

SplitByBuildingStorey writes one file per storey, named `0-Ground Floor.ifc`, `1-Level 1.ifc` and so on, into the folder you give it. Each file keeps the whole spatial structure and every space, but only the storey's own elements. On Linux it works. On Windows it stops with *could not replace the existing file*: listed as [E-21](../appendices/upstream-errata.md). On Windows, run ExtractElements once per storey instead, with the query `IfcElement, location = "Level 1"`.

## Write your own recipe

[Chapter 43](43-ifcopenshell-python.md)'s daylight script, as a recipe: [`DaylightCheck.py`](https://github.com/cjosewski/bonsai-book/blob/main/project/recipes/DaylightCheck.py).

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
- **It writes with the API**, and it's safe to run twice, for the reasons in [Chapter 43](43-ifcopenshell-python.md#changing-a-model-inside-bonsai).

### Running it from the command line

Point the `IFCPATCH_RECIPE_DIR` environment variable at the folder holding your recipe:

=== "Windows (PowerShell)"

    ```powershell
    $env:IFCPATCH_RECIPE_DIR = "D:\KMU\recipes"
    python -m ifcpatch -i 38-validated.ifc -o 38-daylight.ifc -r DaylightCheck -a 0.1
    ```

=== "macOS and Linux"

    ```bash
    IFCPATCH_RECIPE_DIR=~/kmu/recipes python -m ifcpatch -i 38-validated.ifc -o 38-daylight.ifc -r DaylightCheck -a 0.1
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

![Screenshot 44-01 · DaylightCheck in the Patch panel, its Target argument read from the code](images/44-01-custom-recipe.png){ width="480" }

The folder belongs to Bonsai: **updating Bonsai deletes your recipe**. Keep the original in your own project folder, or in Git, and copy it back after each update. For recipes that a whole office shares, the command line with `IFCPATCH_RECIPE_DIR` is easier to maintain.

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

No model changes. The recipe is [`project/recipes/DaylightCheck.py`](https://github.com/cjosewski/bonsai-book/blob/main/project/recipes/DaylightCheck.py).

## Next

[Chapter 45](45-git-and-revisions.md) puts the model under version control, so every change, scripted or not, can be seen and undone.

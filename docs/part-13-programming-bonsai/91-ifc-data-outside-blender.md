---
shots:
- id: 91-01
  file: images/91-01-supply-air-per-room.svg
  kind: diagram
  status: manual
  note: project/harbour/analysis/airflow_chart.py
- id: 91-02
  file: images/91-02-model-history.svg
  kind: diagram
  status: manual
  note: project/harbour/analysis/history.py, on ARC-01 to ARC-28
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [132 · Querying IFC with SQL, pandas and notebooks](../v1-5-part-17/132.md).

# 91. Working with IFC data outside Blender: SQL, pandas and notebooks

--8<-- "tested-on.md"

Not everyone who needs the model's data will open Bonsai. The cost planner wants a spreadsheet, the client's facilities team a database their reporting tool can read, the services engineer an answer to "how much air does each office get?". All of those are questions about data, and the tools built for data are better at them than a 3D modeller. This chapter takes the Rheinhafen Quarter's models out of Blender: into an **SQLite database** anyone can query, into **pandas** tables that can be joined across models, and into **notebooks** that keep the question, the code and the answer together. By the end you'll have found that more than a third of Building A's office floor area gets almost no fresh air.

## Concepts

### Three ways to work with the data

| | What it is | Good for |
| --- | --- | --- |
| **SQL**, on an SQLite file | A database: one table per IFC class, one row per entity, queried in SQL | Sharing with people and tools that speak SQL: reporting, BI dashboards, other software |
| **pandas** | Tables in Python memory, with joins, groups and pivots | Analysis, especially across several models |
| **Notebooks** | A document of code cells and their output, run step by step | Exploring, and handing someone the reasoning as well as the answer |

None of them replaces the IFC file. They're views of it, made when needed and thrown away when the model changes.

## The model as a database

IfcPatch's **Ifc2Sql** recipe writes a model to SQLite. The script below is [`project/harbour/analysis/to_sqlite.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/analysis/to_sqlite.py), run as `python to_sqlite.py ARC-28-sustainability.ifc ARC-28.sqlite`. Each IFC class used in the model becomes a table, its attributes the columns, and each entity a row keyed by its step ID. A reference to another entity is stored as that entity's ID, and a list of references as JSON.

On 0.9.0post1, the recipe's own property table fails on the Rheinhafen Quarter: the property sets of [Chapter 52](../part-8-data-that-works/52-advanced-property-sets.md) have complex, table and bounded properties, which the recipe tries to write into SQLite as Python dictionaries ([E-36](../appendices/upstream-errata.md)). So turn that part off and write the property table yourself:

*External Python · working folder with ARC-28 · create the scratch SQLite database*

```python
import json
import sqlite3

import ifcopenshell
import ifcopenshell.util.element as U
import ifcpatch

model = ifcopenshell.open("ARC-28-sustainability.ifc")
# SQLite, then host, username, password (unused for SQLite), the database file, full_schema,
# is_strict, should_expand, should_get_inverses, should_get_psets (see the note below), should_get_geometry
ifcpatch.execute({"input": "ARC-28-sustainability.ifc", "file": model, "recipe": "Ifc2Sql",
                  "arguments": ["SQLite", "", "", "", "ARC-28.sqlite", False, False, False, True, False, False]})

# The psets table, written here: complex, table and bounded properties as JSON.
db = sqlite3.connect("ARC-28.sqlite")
db.execute("CREATE TABLE psets (ifc_id INTEGER, pset_name TEXT, name TEXT, value TEXT)")
rows = []
for element in model.by_type("IfcObjectDefinition"):
    for pset, properties in U.get_psets(element).items():
        for name, value in properties.items():
            if name != "id":
                if isinstance(value, (list, dict)):
                    value = json.dumps(value, default=str)
                rows.append((element.id(), pset, name, value))
db.executemany("INSERT INTO psets VALUES (?, ?, ?, ?)", rows)
db.commit()
print(len(rows), "property values")
```

```text
9847 property values
```

That takes about a second and makes a 7 MB file with 139 tables: one per class, plus `id_map` (every entity's ID and class), `metadata` and `psets` (one row per element, set and property, as `get_psets` sees it, with type values merged in). The `inverses` column on every table lists, as JSON, the IDs of the entities that point at that row.

### Querying it

Doors per storey, by fire rating:

*SQLite · query the scratch database without modifying it*

```sql
SELECT storey.Name AS storey, COALESCE(fire.value, '(none)') AS fire_rating, COUNT(*) AS doors
FROM IfcDoor AS door
JOIN IfcRelContainedInSpatialStructure AS rel
  ON door.ifc_id IN (SELECT value FROM json_each(rel.RelatedElements))
JOIN IfcBuildingStorey AS storey ON storey.ifc_id = rel.RelatingStructure
LEFT JOIN psets AS fire
  ON fire.ifc_id = door.ifc_id AND fire.pset_name = 'Pset_DoorCommon' AND fire.name = 'FireRating'
GROUP BY storey.Name, fire.value
ORDER BY storey.Elevation, fire.value
```

```text
storey        fire_rating  doors
B1            T30-RS       2
Ground floor  NONE         7
Ground floor  T30-RS       2
Gallery       T30-RS       1
Level 1       NONE         3
Level 1       T30-RS       3
…
Roof          T30-RS       1
```

It runs in a few milliseconds. `json_each` unpacks a relationship's list of related elements, so the join from a door to its storey goes through `IfcRelContainedInSpatialStructure`, exactly as it does in IFC.

Add up the doors, though, and there are 59, while the model has 65. The six missing are the entrance doors in the ground floor curtain wall. They're parts of the curtain wall, not contained in the storey themselves ([Chapter 60](../part-9-documentation-at-scale/60-annotation-at-scale.md)), so this query, like a naive script, misses them. In SQL as in Python, "where is it?" means following containment *or* aggregation.

[`doors.sql`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/analysis/doors.sql) does both. It first finds each door's storey in either of two ways, then counts:

*SQLite · same database · inspect duplicate joins*

```sql
WITH located AS (
  SELECT door.ifc_id AS door, rel.RelatingStructure AS storey
  FROM IfcDoor AS door
  JOIN IfcRelContainedInSpatialStructure AS rel
    ON door.ifc_id IN (SELECT value FROM json_each(rel.RelatedElements))
  UNION ALL
  SELECT door.ifc_id, rel.RelatingStructure
  FROM IfcDoor AS door
  JOIN IfcRelAggregates AS parts
    ON door.ifc_id IN (SELECT value FROM json_each(parts.RelatedObjects))
  JOIN IfcRelContainedInSpatialStructure AS rel
    ON parts.RelatingObject IN (SELECT value FROM json_each(rel.RelatedElements))
)
SELECT storey.Name AS storey, COALESCE(fire.value, '(none)') AS fire_rating, COUNT(*) AS doors
FROM located
JOIN IfcBuildingStorey AS storey ON storey.ifc_id = located.storey
LEFT JOIN psets AS fire
  ON fire.ifc_id = located.door AND fire.pset_name = 'Pset_DoorCommon' AND fire.name = 'FireRating'
GROUP BY storey.Name, fire.value
ORDER BY storey.Elevation, fire.value;
```

The second half goes from a door to the curtain wall it's part of, then from the curtain wall to its storey. The ground floor now has 13 doors without a rating instead of 7, and the total is 65, the same as `SELECT COUNT(*) FROM IfcDoor`. Checking a query's total against a plain count like that is the quickest way to find what a join has lost. The query only goes one level up, which is enough here. A door inside something that is itself inside something would need a recursive query (`WITH RECURSIVE`), or Python.

Hand the file to anyone with an SQLite client, a reporting tool or a spreadsheet's database connection, with a note of which tables matter: the element classes, `psets`, and the relationship tables.

## Tables in pandas, across models

pandas is better when the question needs more than one model. The mechanical model knows how much air each terminal supplies; only the architecture model knows the rooms. [Chapter 83](83-ifcopenshell-python.md#across-models-whats-in-which-room) put a terminal in its room with a spatial tree. Do that for every terminal, make both into tables, and join them:

*External Python · same folder with MEC-03 beside ARC-28 · pandas analysis*

```python
import multiprocessing

import pandas as pd
import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.ifcopenshell_wrapper as W
import ifcopenshell.util.element as U
import ifcopenshell.util.placement as P

architecture = ifcopenshell.open("ARC-28-sustainability.ifc")
mechanical = ifcopenshell.open("MEC-03-handover.ifc")

# The rooms, as a table.
spaces = pd.DataFrame([{"space": s.GlobalId, "number": s.Name, "use": s.LongName,
                        "storey": (U.get_aggregate(s) or U.get_container(s)).Name,
                        "area": U.get_pset(s, "Qto_SpaceBaseQuantities", "NetFloorArea"),
                        "volume": U.get_pset(s, "Qto_SpaceBaseQuantities", "NetVolume")}
                       for s in architecture.by_type("IfcSpace")])

# The air terminals, each with the room it's in (Chapter 83's tree).
settings = ifcopenshell.geom.settings()
settings.set("use-world-coords", True)
settings.set("iterator-output", W.NATIVE)
tree = ifcopenshell.geom.tree()
tree.add_iterator(ifcopenshell.geom.iterator(settings, architecture, multiprocessing.cpu_count(),
                                             include=architecture.by_type("IfcSpace")))
rows = []
for terminal in mechanical.by_type("IfcAirTerminal"):
    point = tuple(float(v) for v in P.get_local_placement(terminal.ObjectPlacement)[:3, 3])
    inside = [e for e in tree.select(point) if e.is_a("IfcSpace")]
    rows.append({"terminal": terminal.Name, "space": inside[0].GlobalId if inside else None,
                 "flow": U.get_pset(terminal, "Pset_AirTerminalOccurrence", "AirFlowRate") * 3600})   # m³/h
terminals = pd.DataFrame(rows)

# Supply air per room, per square metre and as air changes an hour.
supply = terminals.groupby("space").agg(terminals=("terminal", "count"), flow=("flow", "sum")).reset_index()
rooms = spaces.merge(supply, on="space", how="inner")
rooms["per_m2"] = rooms["flow"] / rooms["area"]
rooms["air_changes"] = rooms["flow"] / rooms["volume"]
print(rooms[["storey", "number", "use", "area", "terminals", "flow", "per_m2", "air_changes"]]
      .sort_values(["storey", "number"]).round(1).to_string(index=False))
```

```text
 storey number          use  area  terminals   flow  per_m2  air_changes
Level 1  01.02 Meeting room  43.9          2  500.0    11.4          3.6
Level 1  01.03  Office west 216.1          2  500.0     2.3          0.7
Level 1  01.04  Office east 338.3          8 2000.0     5.9          1.9
Level 1  01.06    East core  40.2          2  500.0    12.4          3.9
Level 2  02.02 Meeting room  43.9          2  500.0    11.4          3.6
Level 2  02.03  Office west 216.1          2  500.0     2.3          0.7
Level 2  02.04  Office east 338.3          8 2000.0     5.9          1.9
Level 2  02.06    East core  40.2          2  500.0    12.4          3.9
Level 3  03.02 Meeting room  43.9          2  500.0    11.4          3.6
Level 3  03.03  Office west 216.1          2  500.0     2.3          0.7
Level 3  03.04  Office east 338.3          8 2000.0     5.9          1.9
Level 3  03.06    East core  40.2          2  500.0    12.4          3.9
```

[`analysis/airflow_chart.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/analysis/airflow_chart.py) makes the same join and draws the last column of the table:

![Diagram 91-01 · Supply air per square metre in each room with air terminals: the three west offices well below the others](images/91-01-supply-air-per-room.svg)

Every diffuser supplies 250 m³/h. The east offices get 5.9 m³/(h·m²) and the meeting rooms 11.4. The west offices, 216 m² on each floor, get 2.3, from two diffusers, which is about 0.7 air changes an hour. The east core's stair and lift lobby, 40 m², gets as much air as the whole west office. That's the misplaced pair of diffusers from Chapter 83, and now it's clear where they should have gone. The mechanical engineer's grid of diffusers starts too far east: most of the west office has none.

None of the earlier checks could see this. Clash detection finds things in the wrong place, not things missing. The IDS checks find missing data, not missing air. It takes two models joined on space, which is what pandas does well. Raise it with HTS as a BCF topic, with this table attached ([Chapter 69](../part-10-coordination-in-practice/69-bcf-and-bcf-servers.md)).

### A spreadsheet for the cost planner

The cost planner asked for a spreadsheet, and pandas writes Excel files directly (it needs `openpyxl`). [`quantities_to_excel.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/analysis/quantities_to_excel.py) reads the SQLite database, not the IFC file, so it runs anywhere the database is. It takes every wall and slab with its type's name, through `IfcRelDefinesByType`, and their quantities from the `psets` table. Then it turns the quantities from rows into columns, sums them by type, and writes two sheets, a summary and every element:

*External Python · same notebook or interpreter · read the generated SQL tables*

```python
quantities = pd.read_sql("""
    SELECT ifc_id, name, CAST(value AS REAL) AS value FROM psets
    WHERE pset_name IN ('Qto_WallBaseQuantities', 'Qto_SlabBaseQuantities')
      AND name IN ('NetSideArea', 'NetArea', 'NetVolume')""", db)
wide = quantities.pivot_table(index="ifc_id", columns="name", values="value").reset_index()
table = elements.merge(wide, on="ifc_id", how="left")
table["area"] = table["NetSideArea"].fillna(table.get("NetArea"))
summary = (table.groupby(["ifc_class", "type"])
           .agg(count=("ifc_id", "count"), area_m2=("area", "sum"), volume_m3=("NetVolume", "sum"))
           .round(1).reset_index())
```

```text
ifc_class   type  count  area_m2  volume_m3
  IfcSlab SL-250      7   5363.2     1340.8
  IfcWall EW-385     26   1633.4      613.4
  IfcWall IW-100     58   1219.2      121.9
  IfcWall CW-250     67   1043.8      254.8
…
```

(18 types in all; the 210 walls and slabs all have their quantities.) A wall's area is its net side area and a slab's its net area, so the one `area` column means what the cost planner expects for each. `pivot_table` is the step that matters: the `psets` table has one row per property, and a spreadsheet wants one column per quantity.

These are the model's quantities, as Bonsai's quantity take-off left them ([Chapter 78](../part-12-construction-and-operation/78-5d-costs-and-programme.md)). If the take-off hasn't been run since the last change, the spreadsheet is out of date too, and nothing in it says so. Put the model's file name and date on the summary sheet before sending it.

### From the database instead

The same tables can come out of SQLite: `pd.read_sql("SELECT * FROM IfcSpace", db)` gives a table with one row per space, and `pd.read_sql("SELECT * FROM psets", db)` the properties, to pivot into columns. For one model, that's a good way to share an analysis with someone who has the database but not IfcOpenShell. Across models, read the IFC files directly as above, because the spatial join needs geometry.

## A model's history, across 28 files

"Across models" can also mean across time. The architecture model has a checkpoint for every chapter that changed it, 28 files from `ARC-01-setup.ifc` to `ARC-28-sustainability.ifc`, so its whole history is on disk, and one loop turns it into one table. [`analysis/history.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/analysis/history.py) takes the latest checkpoint, opens it and each one before it in turn, counts what each holds, and closes it again. From `project/harbour`:

*Terminal · project/harbour · external Python against copied checkpoints*

```text
$ python analysis/history.py ARC-28-sustainability.ifc history.csv history.svg
Checkpoint   MB  Entities  Elements  Openings  Spaces  Types  Property sets  Classified  Drawing items  Cost items  Tasks
    ARC-01 0.02       258         0         0       0     20             12           0              0           0      0
    ARC-05 1.08     17676       685        36       0     24            714           0              0           0      0
    ARC-09 3.05     54831      1187       219      46     53           1215           0              0           0      0
    ARC-10 3.05     54831      1187       219      46     53           1215           0              0           0      0
    ARC-14 3.08     55184      1195       219      46     54           1248          36              0           0      0
    ARC-15 3.08     55177      1195       219      46     54           1243          36              0           0      0
    ARC-25 3.64     64629      1199       219      46     54           1550          42            599           0      0
    ARC-26 4.30     73480      1199       219      46     54           2594          42            599          18     15
    ARC-28 4.33     73844      1201       219      46     55           2628          43            599          18     30
Most entities added: ARC-07 (+18,395), ARC-26 (+8,851), ARC-09 (+8,404)
drew history.svg
```

Here only nine of the 28 rows are shown. The whole run takes under four seconds, because the largest file is 4 MB; the same loop over a large project's weekly issues ([Chapter 95](../part-14-specialist-domains/95-large-models.md)) needs a database per issue instead, as above. Six of the columns, drawn:

![Diagram 91-02 · The architecture model from ARC-01 to ARC-28 in six small charts: entities and physical elements grow fast to ARC-09 and then level off; classification links appear at ARC-13, annotations at ARC-18, and property sets, tasks and cost items jump at ARC-26](images/91-02-model-history.svg)

Read as a history, the table answers questions about the project that no single file can:

- **The building was finished by ARC-09.** Physical elements reach 1,187 there, the warehouse included, and grow by 14 in the nineteen checkpoints after. Everything after Part 7 adds information to a building that already exists, which is the argument of Parts 8 to 12 in one curve.
- **The railings are the largest step.** ARC-07 adds 18,395 entities, most of them the posts, rails and bars of 40 railings. An element can be one line in a count and hundreds of extrusions in the file.
- **The costs added more than the envelope.** ARC-26 adds 8,851 entities. Measuring the openings in the core walls and the glazing in the bridge affects the cost plan even though it adds no walls. Compare the item quantities with [Chapter 78](../part-12-construction-and-operation/78-5d-costs-and-programme.md).
- **Classification is small.** ARC-28 contains 43 classification relationships. A single relationship at type level can serve many occurrences.
- **Investigate a falling count.** At ARC-15 the number of `Pset_DoorCommon` sets drops from eleven to six. [Chapter 55](../part-8-data-that-works/55-ids-for-an-eir.md) removed the five west-core overrides. The bridge still has its phase data and the five types carry the ratings. Verify those values before accepting the drop.
- **Some checkpoints change values, not counts.** ARC-10 counts exactly as ARC-09 does: numbering the doors and windows edits their marks and adds nothing. A count can't see that. To see what changed in values, compare the two files themselves ([Chapter 72](../part-10-coordination-in-practice/72-comparing-issues-with-ifcdiff.md)).

`history.csv` is the start of a project dashboard: add a row at every issue, from the issue's file, and plot the columns that matter to the project. The fall in property sets is worth an alarm in CI ([Chapter 90](90-validation-in-ci.md)), with a list of the checkpoints where a count may fall on purpose.

## Notebooks

A notebook keeps the question, the code and the answer in one document. In JupyterLab (`pip install jupyterlab`, then `jupyter lab`), the airflow analysis above becomes [`airflow.ipynb`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/analysis/airflow.ipynb), with five code cells:

1. Open the two models, and show how many rooms and terminals there are: 45 and 42.
2. Build the spaces table, and show its first rows.
3. Put the terminals in their rooms, and show how many found no room: none of the 42.
4. Join, compute and show the result, sorted.
5. Pick out the offices below a minimum supply per square metre, and total their area.

The last cell turns the table into the finding:

```text
648 of 1663 m² of office below 4.0 m³/(h·m²)
```

That's the "more than a third" from the start of the chapter: the three west offices. The 4.0 in the notebook is illustrative; use the figure in the project's brief.

The third cell is worth a second look. "How many terminals found no room?" is a check on the method, not a result. If it said 6 instead of 0, the table below it would quietly leave out six terminals' air. Show checks like that as you go, so the reader sees them too.

To run every cell from the top without opening JupyterLab, which is also how a check runs in CI:

*Terminal · working notebook directory · Jupyter, write a new executed copy*

```text
jupyter nbconvert --to notebook --execute airflow.ipynb --output airflow-run.ipynb
```

It runs in about four seconds and writes a copy with every output filled in. The notebook in the repository was saved that way, so its outputs are the ones its code produces.

Each cell's output appears under it, so a reader sees what the data looked like at each step, not just the conclusion. That's what to send the mechanical engineer: not a claim that their layout is wrong, but the reasoning they can rerun themselves on their next revision.

Two rules keep notebooks useful:

- **Run all, top to bottom, before you share it.** A notebook whose cells were run out of order shows results its code doesn't produce.
- **When a notebook becomes a routine check, move it into a script** and run it in CI ([Chapter 90](90-validation-in-ci.md)). Notebooks are for questions; scripts are for checks.

## Common problems

**Ifc2Sql stops with "type 'dict' is not supported".**
: The model has complex, table or bounded properties. Turn **should_get_psets** off and write the property table yourself, as above.

**Rows are missing from a join.**
: An element is part of something (an aggregate) rather than contained in a storey. Follow aggregation as well as containment.

**A space's volume is `None`.**
: The space has no `Qto_SpaceBaseQuantities`. Run the quantity take-off on spaces first ([Chapter 78](../part-12-construction-and-operation/78-5d-costs-and-programme.md)).

**The spatial join puts everything outside every room.**
: The two models don't share a coordinate system, or the tree was built without `use-world-coords`. Check one terminal's point against a room's extent by hand.

**A query's total is less than a plain count.**
: The join lost rows. Count each step's rows, and look for elements related some other way: aggregated, nested, or in no storey at all.

**`ImportError: Missing optional dependency 'openpyxl'`.**
: pandas writes Excel files with `openpyxl`: `pip install openpyxl`.

**`jupyter nbconvert --execute` stops with a cell's error.**
: That's what it's for: it runs every cell in order and stops at the first that fails, as a reader's **Run All** would. Fix the cell, or the step before it that it depended on.

**The database is out of date.**
: It's a copy. Make it again from the IFC whenever the model changes, never edit it and expect the change to reach the model.

## Checkpoint

No model changes. New in `project/harbour/analysis/`: `to_sqlite.py`, `doors.sql`, `quantities_to_excel.py`, `airflow.ipynb`, run, and `airflow_chart.py`. The databases and spreadsheets they make aren't committed: they're copies, made when needed.

## Next

[Chapter 92](92-contributing-upstream.md) offers the corner curtain wall tool to Bonsai itself.

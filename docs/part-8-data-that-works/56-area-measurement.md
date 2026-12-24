---
shots:
- id: 56-01
  file: images/56-01-apartment-quantities.png
  checkpoint: ARC-16-areas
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
    C.select(tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type("IfcSpace") if e.Name == "05.01")))
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_tab_object_metadata"], ["BIM_PT_tab_object_metadata", "BIM_PT_object_qtos"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_object_qtos"])
    C.pscroll(-3000)
  project: harbour
  kind: ui
  status: recipe
- id: 56-02
  file: images/56-02-din277-classification.png
  checkpoint: ARC-16-areas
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
    C.select(tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type("IfcSpace") if e.Name == "05.01")))
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_tab_object_metadata"], ["BIM_PT_tab_object_metadata", "BIM_PT_classification_references"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_classification_references"])
    C.pscroll(-3000)
  project: harbour
  kind: ui
  status: recipe
- id: 56-03
  file: images/56-03-area-plans.svg
  kind: diagram
  status: manual
  note: project/harbour/design/scripts/area_plans.py, on ARC-16-areas.ifc (ARC-28 gives the same)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [70 · Area measurement and the accommodation brief](../v1-5-part-08/070.md).

# 56. Area measurement standards and space data for briefs

--8<-- "tested-on.md"

"How big is it?" has more than one answer. The developer's brief asks for 4-room apartments of about 120 m²; the planning authority wants floor areas to DIN 277; the letting agent advertises living area to the *Wohnflächenverordnung*. Each measures something slightly different, and the model has to give each the right number. In this chapter you'll sort the spaces into DIN 277's usage groups, measure them, compare them with the brief, find the two apartments that don't fit and fix them. By the end you'll have the checkpoint `ARC-16-areas.ifc`.

## Concepts

### Which area?

| Standard | Measures | Used for |
| --- | --- | --- |
| DIN 277 | Floor areas and volumes of buildings, split by what they're for | Planning applications, cost planning (with DIN 276), comparing buildings |
| Wohnflächenverordnung (WoFlV) | The living area of a dwelling | Rents, sales, subsidised housing |
| The brief | Whatever the client said | Checking the design does what was asked |

Other countries have their own: RICS's *International Property Measurement Standards* (IPMS) in the UK and internationally, BOMA in North America, NEN 2580 in the Netherlands. The principle is the same everywhere: a standard says where a boundary runs (the inside face of a wall, its centre, its outside face) and what counts in full, in part or not at all.

### DIN 277 in brief

DIN 277 divides a storey's gross floor area into the area taken by construction (walls, columns) and the **net room area** (*Netto-Raumfläche*, NRF), measured to the finished faces of the walls. The NRF splits three ways, and the usable area into seven usage groups:

| Part | Code | Usage groups used here |
| --- | --- | --- |
| Usable area (*Nutzungsfläche*) | NUF 1–7 | NUF 1 Wohnen und Aufenthalt (the apartments); NUF 2 Büroarbeit (offices and meeting rooms); NUF 4 Lagern, Verteilen und Verkaufen (shops and their stores); NUF 7 Sonstige Nutzungen (the refuse store) |
| Technical area (*Technikfläche*) | TF 8 | Plant rooms: none on these floors |
| Circulation area (*Verkehrsfläche*) | VF 9 | Corridors, lobbies, stairs and lifts |

It also separates areas that are enclosed on all sides at full height (the normal case, *R*) from those that aren't, such as balconies (*S*). They're reported separately, never added together.

### What the model measures

A space's base quantities, `Qto_SpaceBaseQuantities`, come from its geometry: **NetFloorArea** is the area of its footprint. So the number is only as right as the space's outline. Spaces made with **Generate Space from Cursor** follow the inside faces of the walls around them, which is where DIN 277 and the WoFlV both measure from. Draw a space any other way and you must draw it to the same line.

### Classification for areas

DIN 277's usage groups are a classification, like Uniclass and DIN 276 in [Chapter 53](53-classification-systems.md), and are recorded the same way: a third classification, *DIN 277*, from the office's own file `classification/KMU-DIN277.ifc`, with a reference on each space.

## Classify the spaces in DIN 277

If you're starting here, open `ARC-15-requirements.ifc`. The office's file is in the repository as [`project/harbour/standard/classification/KMU-DIN277.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/harbour/standard/classification/KMU-DIN277.ifc): the three parts and nine usage groups, by code and title.

1. In *Project Setup › Classifications*, load `KMU-DIN277.ifc` and click **+**.
2. Classify the spaces from the office's table, as in Chapter 53. In the Python Console:

```python
import bonsai.tool as tool
import ifcopenshell.api.classification

GROUPS = {"NUF 1": "Wohnen und Aufenthalt", "NUF 2": "Büroarbeit", "NUF 4": "Lagern, Verteilen und Verkaufen",
          "NUF 7": "Sonstige Nutzungen", "VF 9": "Verkehrserschließung und -sicherung"}
USE = {"Office": "NUF 2", "Meeting": "NUF 2", "shop": "NUF 4", "Refuse": "NUF 7",
       "lobby": "VF 9", "Corridor": "VF 9", "core": "VF 9", "apartment": "NUF 1"}

model = tool.Ifc.get()
din277 = next(c for c in model.by_type("IfcClassification") if c.Name == "DIN 277")
for space in model.by_type("IfcSpace"):
    code = next(c for word, c in reversed(USE.items()) if word in space.LongName)
    ifcopenshell.api.classification.add_reference(model, products=[space], classification=din277,
                                                  identification=code, name=GROUPS[code])
```

The words are tried from the end of the list, so *Office lobby* is circulation, VF 9, not an office, and *West shop back of house* is NUF 4 like the shop. In a real standard, this mapping lives in the office's classification table with the others.

![Apartment 05.01 in DIN 277 usage group NUF 1, and in Uniclass](images/56-02-din277-classification.png)

## Measure

1. Select all 46 spaces with *Search*, as in [Chapter 27](../part-4-data/27-bulk-editing.md#search-for-elements): one search group with a **Class** filter `IfcSpace`, then **Search**.
2. Open *Costing and Scheduling › Quantity Take-off*. It reads *Quantifying 45 Selected Objects*. Leave the rule set at **IFC4 Base Quantities - IfcOpenShell** and click **Perform Quantity Take-off**.

Every space now has `Qto_SpaceBaseQuantities`: floor areas, perimeter, height and volume.

![Apartment 05.01's base quantities after redrawing: 121.3 m², like the floor below](images/56-01-apartment-quantities.png)

## The take-off in full

*Object Information › Quantity Sets* shows a selected element's quantities, read-only, with the take-off controls at the bottom; *Costing and Scheduling › Quantity Take-off* has the same controls for the selection as a whole.

| Control | What it does |
| --- | --- |
| Rule set | Which quantities to write, and how to calculate them. *IFC4 Base Quantities - IfcOpenShell* measures the IFC geometry with IfcOpenShell's geometry kernel; *IFC4 Base Quantities - Blender* measures the Blender meshes. They agree for ordinary shapes. The IfcOpenShell rules are the ones the command-line tools and CI use too, so results match outside Bonsai |
| Radio button | **Fallback To Other Calculators**: when the chosen calculator can't calculate a quantity, try the other one instead of leaving it out |
| **Perform Quantity Take-off** | Calculates and writes the base quantity set for every selected element: `Qto_SpaceBaseQuantities` for a space, `Qto_WallBaseQuantities` for a wall, and so on |

Two things about what it does. With **nothing selected**, it quantifies every `IfcElement` in the model, and spaces aren't elements, so they're left out: select the spaces, as above. And it **writes values, not formulas**: a quantity is right for the shape it was calculated from, and goes stale the moment the shape changes. That's why [Chapter 57](57-model-quality.md) runs the take-off again before every issue.

## An area table by usage group

A planning application asks for DIN 277 areas by usage group, per building. The spaces carry both the group and the area, so the table is a sum:

```python
import collections
import ifcopenshell.util.element as U, ifcopenshell.util.classification as C

table = collections.defaultdict(float)
for space in model.by_type("IfcSpace"):
    code = next((r.Identification for r in C.get_references(space)
                 if C.get_classification(r).Name == "DIN 277"), "?")
    storey = U.get_aggregate(space)
    building = U.get_aggregate(storey).Name
    area = U.get_pset(space, "Qto_SpaceBaseQuantities", "NetFloorArea") or 0.0
    table[(building, code)] += area

codes = sorted({code for _, code in table})
print(f"{'':12}" + "".join(f"{c:>9}" for c in codes) + f"{'NRF':>9}")
for building in sorted({b for b, _ in table}):
    row = [table.get((building, c), 0.0) for c in codes]
    print(f"{building:12}" + "".join(f"{v:9.1f}" for v in row) + f"{sum(row):9.1f}")
```

On the finished checkpoint it prints:

```text
                NUF 1    NUF 2    NUF 4    NUF 7     VF 9      NRF
Building A     1103.2   1795.0    459.2     43.9   1100.1   4501.5
```

A `?` column would mean a space without a DIN 277 code. Only Building A appears: the market hall's areas come with its spaces, which the refurbishment chapters didn't model. A planning table would need them, so they're the first thing to add when the market hall's design moves on.

### What the model doesn't measure

Two of DIN 277's figures don't come from the spaces, and the take-off doesn't calculate them:

- **Gross floor area** (*Brutto-Grundfläche*, BGF), measured to the outside faces of the external walls. The rule sets include `Qto_BuildingStoreyBaseQuantities`, but leave its values empty: a storey has no geometry of its own to measure. Take BGF from the floor slabs' outlines, as [below](#gross-floor-area-from-the-model), or draw a gross area outline per storey as its own space, `GrossArea` in **ObjectType**, and leave it out of the NRF sum.
- **Areas not enclosed on all sides** (*S*), such as balconies. Here they're slabs, not spaces, so they're missing from the table above, which is right: they're reported separately. [Living area for the letting agent](#living-area-for-the-letting-agent) reads them from the slabs.

### Gross floor area from the model

Taking BGF from the slabs is a few lines more than the table, and the same script can draw the area plans a planning application wants. [`design/scripts/area_plans.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/design/scripts/area_plans.py) does both for Building A:

- **BGF per storey** is the outline of the storey's floor slab, joined with the walls and the curtain wall's members and panels that stand on it, with its holes filled. DIN 277 measures BGF to the outside of the enclosing construction, and counts shafts and stairs, so the slab's openings go back in. The curtain wall matters: on Levels 1 to 3 the slab stops 0.25 m inside it, and the slab alone gives 794.5 m², 12 m² short.
- **NRF per storey** is the spaces' net areas, as in the table above.

```text
$ python area_plans.py ARC-16-areas.ifc area-plans.svg
Storey              BGF      NRF  NRF/BGF
B1               1536.5      0.0       0%
Ground floor      806.4    751.3      93%
Level 1           806.4    754.4      94%
Level 2           806.4    754.4      94%
Level 3           806.4    754.4      94%
Level 4           806.4    743.5      92%
Level 5           806.4    743.5      92%
Building A       6374.9   4501.5      71%
```

Read it with DIN 277's arithmetic: BGF minus NRF is the construction area, *KGF*, the walls' and columns' footprint. Above ground it's 6 to 8 % of each floor, which is reasonable for a building with 300 mm external walls and light partitions. The total's 71 % is the basement's doing: its 1,536 m² is BGF, the raft's outline (the 0.5 m² over the round figure is the ramp walls' ends where they meet it), but there are no spaces in it, so it adds nothing to NRF. That's the model telling you what's missing, as the `?` column would: the car park's parking, ramps, plant and stores need spaces before this table can go into an application.

![Diagram 56-03 · Building A's ground floor, Level 1 and Level 5 in plan: each space coloured by its DIN 277 usage group and labelled with its number and area; the BGF outline dashed round each floor](images/56-03-area-plans.svg)

The plans are drawn from the same geometry as the numbers, so they can't disagree with them. Each space is filled with its usage group's colour, and the dashed line is the BGF outline the script measured. They also show the classification at a glance, which a table can't: the ground floor's shops are NUF 4, storage and sales, the lobbies and cores VF 9, and on Level 5 the corridor is circulation, VF 9, between the apartments' NUF 1. A space in the wrong colour is a classification to fix before the numbers are issued.

## Compare with the brief

The brief gives three apartment sizes. Check every apartment against them in the Python Console:

```python
import ifcopenshell.util.element as U
BRIEF = {"2-room": 66.0, "3-room": 88.0, "4-room": 120.0}
for space in sorted(model.by_type("IfcSpace"), key=lambda s: s.Name):
    size = next((k for k in BRIEF if space.LongName.startswith(k)), None)
    if size:
        area = U.get_pset(space, "Qto_SpaceBaseQuantities", "NetFloorArea")
        off = 100 * (area - BRIEF[size]) / BRIEF[size]
        print(space.Name, space.LongName, f"{area:6.1f} m²", f"{off:+5.1f} %", "<--" if abs(off) > 5 else "")
```

Ten apartments are within 2 % of the brief. Two aren't:

```text
05.01 4-room apartment west  162.1 m²  +35.1 % <--
05.04 4-room apartment east  162.4 m²  +35.3 % <--
```

The same apartments on Level 4, 04.01 and 04.04, measure 121.3 and 121.6 m². Look at 05.01 in plan on Level 5: its outline runs straight through the façade and round the corner balcony to the balcony's outer edge. Someone drew it by hand, round the outside of everything, instead of generating it from the walls.

!!! note "A brief and a standard aren't the same thing"
    35 % is clearly wrong. A smaller difference needs a conversation first: does the brief's 120 m² include balconies, or walls, or the stair in a maisonette? Ask the client which standard their figures follow, and write the answer into the brief, as § 3 now says: *apartment sizes are net floor areas, without balconies*.

## Fix the two spaces

Regenerate each space from its walls. Bonsai keeps the space, with its name, properties and classifications, and replaces only its shape.

1. Isolate Level 5: in the Outliner, hide the other storeys, so only Level 5's walls are used.
2. Select space 05.01, so it's both selected and active.
3. With the **Spatial Tool** active ([Chapter 21](../part-3-building-elements/21-spaces-and-zones/index.md#the-spatial-tool)), press ++shift+a++, or click **Generate Space from Cursor**. With a space active, it works from a point inside the space's own outline rather than from the 3D cursor, and rebuilds that space.
4. Do the same for 05.04.
5. Select both and click **Perform Quantity Take-off** again.

Run the comparison again: every apartment is now close to the brief, 05.01 and 05.04 at about 121 m² like the floor below. Bonsai's outline may differ from the checkpoint's by a few tenths of a square metre, depending on which columns it cuts out (Chapter 21 noted that it doesn't always); the checkpoint uses Level 4's outlines, 121.3 and 121.6 m².

!!! warning "Delete and generate is not the same"
    Deleting the wrong space and generating a new one in its place would give a new space with a new GlobalId and none of the old one's data: its number, use, classifications, tenancy. Anything that pointed at the old one, such as the agent's spreadsheet of [Chapter 54](54-ifccsv-round-trips.md), would no longer find it. Regenerate instead.

## Living area for the letting agent

The WoFlV counts rooms in full where they're at least 2 m high, and balconies and terraces usually at a quarter (at most a half) of their area. So the agent's figure for a 4-room apartment is its net floor area plus a quarter of its balcony. Select the twelve balcony slabs on Levels 4 and 5 (they're named *Level 4 balcony 4-room west* and so on), run **Perform Quantity Take-off** on them, and then:

```python
for slab in model.by_type("IfcSlab"):
    if " balcony " in (slab.Name or ""):
        storey, apartment = slab.Name.split(" balcony ")         # "Level 5", "4-room west"
        size, side = apartment.split()
        space = next(s for s in model.by_type("IfcSpace") if s.LongName == f"{size} apartment {side}"
                     and U.get_aggregate(s).Name == storey)
        room = U.get_pset(space, "Qto_SpaceBaseQuantities", "NetFloorArea")
        balcony = U.get_pset(slab, "Qto_SlabBaseQuantities", "NetArea")
        print(space.Name, f"{room:.1f} + {balcony:.1f} / 4 = {room + balcony / 4:.1f} m² living area")
```

A 4-room apartment comes to 121.3 + 27.5 / 4 = 128.2 m² of living area, a 3-room to 88.6 + 12.6 / 4 = 91.8 m², and a 2-room to 65.6 + 12.6 / 4 = 68.8 m². That's the agent's number, and it's not the brief's: the brief is a net floor area. Keep both, labelled, and never compare one with the other.

## Check your model

| Check | Expected |
| --- | --- |
| Classifications | A third, *DIN 277* (2021-08), with every space in a usage group: NUF 1 12, NUF 2 9, NUF 4 6, NUF 7 1, VF 9 17 |
| Quantities | `Qto_SpaceBaseQuantities` on all 46 spaces |
| Apartments | All 12 within 2 % of the brief: about 66, 88 and 121 m² |
| 05.01, 05.04 | 121.3 and 121.6 m², same GlobalIds as before |
| `area_plans.py` | BGF 806.4 m² on every floor above ground, 1,536.5 m² in the basement; NRF/BGF 92 to 94 % above ground |

## Common problems

**The take-off ran but the spaces have no quantities.**
: Nothing was selected, so it quantified elements only, and spaces aren't elements. Select the spaces and run it again.

**The area table has a `?` column.**
: Some spaces have no DIN 277 reference. Run the classification script again, or add the missing word to `USE`.

**Generate Space from Cursor made a space that's far too big, or failed.**
: It found no closed ring of walls at the cut height. Check **RL** in the Spatial Tool's settings is within the storey's walls (the default cuts 1 m above the storey), and that the walls around the room meet.

**It made a new space instead of fixing the old one.**
: The space wasn't the *active* object. Delete the new one, click the old space so it's active, and try again.

**`NetFloorArea` didn't change after fixing a space.**
: Quantities aren't live: run **Perform Quantity Take-off** again on the spaces you changed.

**`StopIteration` in the classification script.**
: A space's long name has none of the words in `USE`. Add a word for it.

## Checkpoint

`ARC-16-areas.ifc`: every space in a DIN 277 usage group and measured, and the two Level 5 apartments redrawn to their walls, so all twelve match the brief.

## Next

[Chapter 57](57-model-quality.md) brings the checks of this part together into one routine before every issue.

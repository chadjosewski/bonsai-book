---
shots:
- id: 53-01
  file: images/53-01-override.png
  checkpoint: ARC-13-classified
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
    C.select(tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type("IfcWall") if e.Name == "Ramp cut wall middle")))
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_tab_object_metadata"], ["BIM_PT_tab_object_metadata", "BIM_PT_classification_references"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_classification_references"])
    C.pscroll(-3000)
  project: harbour
  kind: ui
  status: recipe
- id: 53-02
  file: images/53-02-classifications.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-13-classified
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    C.tab("PROJECT")
    C.open_panels(["BIM_PT_tab_project_setup"], {"BIM_PT_tab_project_setup", "BIM_PT_classifications"})
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_classifications"])
    C.pscroll(-3000)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [67 · Managing multiple classification systems](../v1-5-part-08/067.md).

# 53. Classification systems in practice

--8<-- "tested-on.md"

[Chapter 26](../part-4-data/26-classification-and-bsdd.md) classified the KMU building's ten types by hand, in one system. The Rheinhafen Quarter has 54 types, 46 spaces and a client who wants two systems: Uniclass 2015 for elements and spaces, and DIN 276 cost groups for the quantity surveyor. In this chapter you'll make the office's own classification file for DIN 276, classify a few types in the panels to see how it works, override a type's classification on one element, and then classify everything else from the office's table with a short script. By the end you'll have the checkpoint `ARC-13-classified.ifc`.

## Concepts

### Systems for different questions

Each classification system answers one question, so a project usually needs more than one:

| System | Answers | Where it comes from | Used here for |
| --- | --- | --- | --- |
| Uniclass 2015 | What is it? | NBS, UK; free | Types (table EF, Elements/Functions) and spaces (table SL, Spaces/Locations) |
| DIN 276 | Which cost group does it belong to? | DIN, Germany | Types: the quantity surveyor's cost plan |
| DIN 277 | Which area category is it? | DIN, Germany | Spaces: [Chapter 56](56-area-measurement.md) |
| OmniClass | What is it? | CSI, North America; free | Not used here: the North American counterpart of Uniclass, with its own tables for elements (Table 21), products (23) and spaces (13) |

Uniclass and OmniClass describe things; DIN 276 groups them by how they're costed. They don't line up one to one. A basement wall is *Substructure* in Uniclass but a load-bearing external wall, 331, in DIN 276; an internal lining of an external wall is part of the *External walls* element in Uniclass, but its own cost group, 336.

### Libraries and the office's own files

Bonsai reads codes from a *classification library*: an IFC file holding one `IfcClassification` and its references, in a tree. Over thirty systems come with Bonsai, including Uniclass, OmniClass, MasterFormat, Uniformat, NL-SfB and the Austrian ÖNORM B 6241-2. DIN 276 isn't among them, because DIN publishes it under licence.

When a system isn't bundled, an office makes its own library. It needn't be the whole system: KMU's `classification/KMU-DIN276.ifc` holds only the cost groups the office uses, by number and short title, as an index to the standard rather than a copy of it. Anyone with the standard can look up what each group includes.

!!! note "One library at a time"
    Bonsai holds one classification library open at a time. **Active Classification Library** in the *Classification References* panel names it. Loading another file replaces it; the codes already in the model aren't affected. To classify in two systems, you work through one, then load the other.

### Types, occurrences and overrides

Classify types wherever you can: every occurrence inherits its type's references, as with property sets. When one occurrence is different, give it a reference of its own in the same system. Bonsai then shows the occurrence's own reference in place of the type's for that system, and still shows the type's references in the other systems.

### One reference, many elements

In the file, a code is one `IfcClassificationReference`, and elements are linked to it, not given copies. In this chapter's checkpoint, 158 links from types, spaces and the two overriding walls go to just 34 reference entities: one per code. That has two consequences. Changing a reference's code or name changes it for everything that uses it, which is what you want when a classification is revised ([When codes change](#when-codes-change)). And removing a reference from one element, with the **X** in its panel, only unlinks that element; the reference stays for the others.

### The office's table

54 types and 22 kinds of space in two systems is over a hundred choices. They're decided once, by the office, and written down: `classification/KMU-classification.csv` in the standard says which code each type and kind of space gets. The next project with an `EW-385` wall type gets the same codes without anyone thinking about it again, and the table is what a reviewer checks, not the model.

| Applies to | System | Identification | Name |
| --- | --- | --- | --- |
| `EW-385` | Uniclass | `EF_25_10_25` | External walls |
| `EW-385` | DIN 276 | `331` | Tragende Außenwände |
| `W-ST-160-280` | DIN 276 | `334` | Außenwandöffnungen |
| `W-ST-160-300` | DIN 276 | `334` | Außenwandöffnungen |
| `D-EX-360-315`, `D-360-315` | DIN 276 | `334` | Außenwandöffnungen |
| `D-220-260` | DIN 276 | `334` | Außenwandöffnungen |
| `Office west` | Uniclass | `SL_20_15_61` | Open-plan offices |

## Make the DIN 276 library

If you're starting here, open `ARC-12-psets.ifc`. The office's library is in the repository as [`project/harbour/standard/classification/KMU-DIN276.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/harbour/standard/classification/KMU-DIN276.ifc); copy it into your standard's `classification` folder and skip to the next section. To see what's in one, make it yourself in the Python Console (++shift+f4++):

```python
import ifcopenshell, ifcopenshell.api.project, ifcopenshell.api.root

f = ifcopenshell.api.project.create_file(version="IFC4")
ifcopenshell.api.root.create_entity(f, ifc_class="IfcProject", name="KMU classification: DIN 276")
system = f.createIfcClassification("DIN", "2018-12", None, "DIN 276",
                                   "Kosten im Bauwesen: cost groups, as used by KMU Architekten", None, None)
groups = {
    "300": "Bauwerk – Baukonstruktionen", "320": "Gründung, Unterbau",
    "322": "Flachgründungen und Bodenplatten", "330": "Außenwände/Vertikale Baukonstruktionen, außen",
    "331": "Tragende Außenwände", "334": "Außenwandöffnungen", "336": "Außenwandbekleidungen, innen",
    "337": "Elementierte Außenwandkonstruktionen", "340": "Innenwände/Vertikale Baukonstruktionen, innen",
    "341": "Tragende Innenwände", "342": "Nichttragende Innenwände", "343": "Innenstützen",
    "344": "Innenwandöffnungen", "350": "Decken/Horizontale Baukonstruktionen", "351": "Deckenkonstruktionen",
    "360": "Dächer", "361": "Dachkonstruktionen",
    "500": "Außenanlagen und Freiflächen", "560": "Einbauten in Außenanlagen und Freiflächen",
}
refs = {}
for number, title in groups.items():
    parent = system if number.endswith("00") else refs[number[0] + "00"] if number.endswith("0") else refs[number[:2] + "0"]
    refs[number] = f.createIfcClassificationReference(None, number, title, parent, None, None)
f.write("C:/kmu-standard/classification/KMU-DIN276.ifc")       # your standard's folder
```

Each reference names its parent in **ReferencedSource**: 331 belongs to 330, 330 to 300, and 300 to the classification itself. That's the tree the panel lets you browse.

## Add both systems to the project

1. Open *Project Overview › Project Setup › Classifications*, with **Source** at *IFC File*.
2. Click the **import** icon and load `Uniclass July 2023.ifc` from Bonsai's classification folder, as in [Chapter 26](../part-4-data/26-classification-and-bsdd.md#add-uniclass-to-the-project). Click **+**.
3. Click **import** again and load `KMU-DIN276.ifc` from your standard. Click **+**.

The panel lists two classifications, *Uniclass* and *DIN 276*. The DIN 276 library is now the active one.

## Classify types in the panel

Start with the cost groups, since that library is loaded.

1. Select an external wall, an `EW-385`, and click **Select Type**.
2. Open *Object Information › Classification References*. It reads *Active Classification Library: DIN 276*. Click the **pencil**.
3. The list shows 300 and 500. Click the **triangle** beside 300, then beside 330, highlight **331 Tragende Außenwände**, and click **+**.

Do the same for `CW-250`, the cores' walls, with **341 Tragende Innenwände**.

Now Uniclass: go back to *Project Setup › Classifications*, load `Uniclass July 2023.ifc` again, and in the drop-down choose *Uniclass*, but don't click **+**: it's already in the project. Classify `EW-385` as **EF_25_10_25 External walls**, under EF › EF_25 › EF_25_10, and `CW-250` as **EF_25_10_40 Internal walls**.

Select any external wall. Its *Classification References* panel shows both codes, *DIN 276 · 331* and *Uniclass · EF_25_10_25*, inherited from its type.

## The classification panels in full

Two panels do the work: *Project Setup › Classifications* for the systems in the project, and *Object Information › Classification References* for the selected element's codes. Both start with a **Source** drop-down:

| Source | What you add from | When to use it |
| --- | --- | --- |
| *IFC File* | A classification library: one of Bonsai's, or the office's own, loaded with the **import** icon | The normal way: you browse the system's tree and can't mistype a code |
| *Manual* | Nothing: you type the classification's or the reference's attributes | A system with no library, or one code you need now. In *Classification References*, choose a classification already in the project, click **Add Reference**, type **Identification** and **Name**, and **Save** |
| *bSDD* | The buildingSMART Data Dictionary ([Chapter 26](../part-4-data/26-classification-and-bsdd.md)) | Codes from a dictionary published there |

![Screenshot 53-02 · Project Setup › Classifications on ARC-13: the Source drop-down, the import icon (no library is active in a newly opened file until you load one), and the project's two systems, Uniclass and DIN 276, each with its pencil and X](images/53-02-classifications.png)

**Classifications** lists each system in the project with a **pencil** to edit its attributes (Source, Edition, EditionDate, Name, Description, Location) and an **X** to remove it, with every reference in it.

**Classification References**, with *IFC File* as the source, names the **Active Classification Library**; its **pencil** opens the library's tree, where a **triangle** opens a level, the **back arrow** goes up one, and **+** adds the highlighted code to every selected element. Below come the element's own references and, for an occurrence, its type's: each with the system's name, the code and its title, a **link** icon if the reference has a **Location** (a web address for the code), a **pencil** to edit the reference, and an **X** to unlink it. The same panel appears for materials (*Material Classifications*, in the material's panel), cost items and zones, so all four are classified the same way.

!!! tip "Manual references sidestep the one-library rule"
    Classifying a handful of elements in a second system doesn't need its library loaded. With the source on *Manual*, choose the classification and type the code. The script in [Classify the rest from the table](#classify-the-rest-from-the-table) works the same way: it needs the classifications in the project, not their libraries.

## Override one element

The car park's ramps are separated by a wall of the basement's type, `BW-300`, which the office's table puts in cost group 331 with the outer walls. The divider is inside the building, though, so it's costed as 341.

1. Load `KMU-DIN276.ifc` again in *Project Setup › Classifications*.
2. Select the two parts of the divider: *B1 ramp wall*, inside the basement, and *Ramp cut wall middle*, in the open cut. In the Outliner, they're under *B1*.
3. In *Classification References*, browse to **341** and click **+**. It's added to both selected walls.

Their panel now shows *DIN 276 · 341*, their own, and *Uniclass · EF_20_05*, from the type. Every other `BW-300` wall still shows 331.

!!! tip "Classify the type, not the occurrences, when you can"
    An override is right when one element really differs from the rest of its type. If several do, they're probably a different type. Here, the divider could have been its own type, `BW-300-INT`; the office decided one wall didn't justify it.

![A ramp wall's classification references: its own DIN 276 reference, 341, overriding its type's, and its type's Uniclass code](images/53-01-override.png)

## Classify the rest from the table

Clicking through 54 types and 46 spaces in two systems would take an afternoon and invite mistakes. The office's table already holds the answers, so let the Python Console read it. Both classifications are in the project, so the script only needs their names.

```python
import csv
import bonsai.tool as tool
import ifcopenshell.api.classification
import ifcopenshell.util.classification as C

model = tool.Ifc.get()
systems = {c.Name: c for c in model.by_type("IfcClassification")}
targets = {t.Name: [t] for t in model.by_type("IfcTypeObject")}
for space in model.by_type("IfcSpace"):
    targets.setdefault(space.LongName, []).append(space)

added = 0
with open("C:/kmu-standard/classification/KMU-classification.csv", encoding="utf-8") as table:
    for row in csv.DictReader(table):
        system = systems[row["System"]]
        for element in targets.get(row["Applies to"], []):
            if any(C.get_classification(r) == system for r in C.get_references(element)):
                continue                                    # already classified in this system
            ifcopenshell.api.classification.add_reference(model, products=[element], classification=system,
                                                          identification=row["Identification"], name=row["Name"])
            added += 1
print(added, "references added")
```

It skips anything that already has a code in that system, so the two types you classified by hand keep theirs, and it's safe to run twice. If you did the sections above, it prints *150 references added*: two for each of the other 52 types, and one for each of the 46 spaces.

Save, and select a few things to check: a window shows *EF_25_30_97 Windows* and *334*; an office on Level 2 shows *SL_20_15_61 Open-plan offices*; a cycle stand shows *Pr_40_30_21 Cycle stands and lockers* and *560*.

!!! note "A product code for a product"
    The cycle stands get a code from Uniclass's **Pr** (Products) table rather than **EF**: a cycle stand is a bought product, not a building element. Use the table that matches what the thing is.

## A cost-group list for the quantity surveyor

The quantity surveyor doesn't need the model; they need to know what's in each cost group, how many of each type, and its Uniclass code to cross-check. A dozen lines in the console write that list:

```python
import csv, collections
import bonsai.tool as tool
import ifcopenshell.util.classification as C
import ifcopenshell.util.element as U

model = tool.Ifc.get()
rows = collections.Counter()
for element in model.by_type("IfcElement"):
    element_type = U.get_type(element)
    if element_type is None:
        continue
    codes = {C.get_classification(r).Name: r.Identification for r in C.get_references(element)}
    rows[(codes.get("DIN 276", ""), element_type.Name, codes.get("Uniclass", ""))] += 1

with open("C:/rhq/exchange/RHQ-cost-groups.csv", "w", newline="", encoding="utf-8") as f:
    out = csv.writer(f)
    out.writerow(["DIN 276", "Type", "Uniclass", "Count"])
    for (din, name, uniclass), count in sorted(rows.items()):
        out.writerow([din, name, uniclass, count])
```

`C.get_references(element)` reads an element's references with its type's, and an element's own reference in a system replaces its type's, so the ramps' divider walls are counted under 341, apart from the rest of their type:

```text
DIN 276,Type,Uniclass,Count
322,GN-350,EF_30_20,1
322,GS-150,EF_30_20,1
322,RF-400,EF_20_05_30,1
331,BW-300,EF_20_05,6
331,EW-385,EF_25_10_25,26
...
341,BW-300,EF_20_05,2
```

It counts elements, not quantities: the quantities come from the take-off, in [Chapter 34](../part-6-model-to-site/34-quantity-takeoff.md) and [Chapter 56](56-area-measurement.md), and the cost plan joins the two by cost group.

## When codes change

Classifications are revised: Uniclass is republished regularly, and now and then a code is split, merged or renamed. A model classified two years ago may carry codes the current edition doesn't have. Because each code is one shared reference, changing it is a change to one entity, and every element follows. Write the changes the new edition makes as a table, and apply it:

```python
import ifcopenshell.api.classification as CA
import ifcopenshell.util.classification as C

renamed = {   # old code: (new code, new title), from the edition's change log
    "EF_25_30_97": ("EF_25_30_95", "Windows and rooflights"),
}
system = next(c for c in model.by_type("IfcClassification") if c.Name == "Uniclass")
for ref in model.by_type("IfcClassificationReference"):
    if C.get_classification(ref) == system and ref.Identification in renamed:
        identification, name = renamed[ref.Identification]
        CA.edit_reference(model, reference=ref, attributes={"Identification": identification, "Name": name})
CA.edit_classification(model, classification=system, attributes={"Edition": "January 2025"})
```

The codes in `renamed` above are an invented example, to show the shape; take the real ones from the new edition's notes. Update the office's table in the same commit, so the next project starts from the new codes. And record the edition on the classification, as the last line does, so a reader of the model knows which edition its codes are from.

## Find what isn't classified

Once the script has run, everything in the table has a code. What isn't in the table, such as a new type someone adds next week, won't. The quickest check is in the console:

```python
import ifcopenshell.util.classification as C
for t in model.by_type("IfcTypeObject"):
    names = {C.get_classification(r).Name for r in C.get_references(t)}
    if names != {"Uniclass", "DIN 276"}:
        print(t.Name, sorted(names))
```

It prints nothing when every type has both. [Chapter 55](55-ids-for-an-eir.md) turns this into a rule the client's IDS checks on every issue, and [Chapter 57](57-model-quality.md) runs it before every issue.

## Check your model

| Check | Expected |
| --- | --- |
| Classifications | Two: *Uniclass* (July 2023) and *DIN 276* (2018-12) |
| Types | All 54 with a Uniclass and a DIN 276 reference |
| Spaces | All 46 with a Uniclass reference from the SL table |
| `EW-385` | `EF_25_10_25` External walls, `331` |
| The ramps' divider walls | Their own `341`, and `EF_20_05` from `BW-300` |
| The office's files | `classification/KMU-DIN276.ifc` and `classification/KMU-classification.csv` in the standard, committed |

## Common problems

**Removing a code from one wall didn't remove it from the others.**
: The **X** unlinks the reference from the selected element only. To take a code off every element, select them all first (with **Search** and a classification filter, [Chapter 27](../part-4-data/27-bulk-editing.md)), or remove the reference in a script.

**Editing a reference's title changed it on every type.**
: References are shared. That's right for correcting a title; to give one element a different code, add a new reference to it instead of editing the shared one.

**Active Classification Library reads the wrong system.**
: Bonsai shows whichever library you loaded last. Load the other file in *Project Setup › Classifications* and choose it in the drop-down.

**Clicking + in Classifications added a second *Uniclass*.**
: You added a classification that was already in the project. Remove the newer one with its **X**: it has no references yet.

**The reference went on the occurrence, not the type.**
: Classification goes on whatever is selected. Remove it with the **X** on the occurrence's reference, click **Select Type** and add it again.

**`KeyError` in the script.**
: The `System` column names a classification that isn't in the project, or its name differs, such as `DIN276` without the space. The names must match exactly.

## Checkpoint

`ARC-13-classified.ifc`: every type in Uniclass 2015 and DIN 276, every space in Uniclass, and the ramps' divider walls overriding their type's cost group. The office's DIN 276 library and classification table are in the standard.

## Next

[Chapter 54](54-ifccsv-round-trips.md) takes the model's data out to a spreadsheet and back.

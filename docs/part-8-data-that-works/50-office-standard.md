---
shots:
- id: 50-01
  file: images/50-01-door-mark.png
  checkpoint: ARC-10-numbered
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
    C.select(tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type("IfcDoor") if e.Name == "West core door Ground floor")))
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_tab_object_metadata"], ["BIM_PT_tab_object_metadata", "BIM_PT_object_attributes"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_object_attributes"])
    C.pscroll(-3000)
  project: harbour
  kind: ui
  status: recipe
- id: 50-02
  file: images/50-02-attributes-editing.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-10-numbered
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
    C.properties_width(800)
    obj = tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type("IfcDoor") if e.Name == "West core door Ground floor"))
    C.select(obj)
    bpy.ops.bim.enable_editing_attributes(obj=obj.name)
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_tab_object_metadata"], ["BIM_PT_tab_object_metadata", "BIM_PT_object_attributes"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_object_attributes"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()
    bpy.ops.bim.disable_editing_attributes(obj=bpy.context.active_object.name)
    C.restore_panels()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [54 · Agreeing the project rules before modelling](../v1-5-part-07/054.md) · [63 · Implementing the office standard](../v1-5-part-08/063.md).

# 50. An office standard: naming, numbering and templates in version control

The KMU exercise in [the door checker](../v1-5-part-04/034.md) reads **Name**. Here a door’s **Tag** is its plan mark. At ARC-33 find `AU1-D008` by Tag and read `DP-100-210` from the assigned type. Several doors can share that type. Keep the GlobalId for matching an occurrence between records, then verify the issue and mark. A blank Tag needs investigation.

--8<-- "tested-on.md"

Part 7 named everything as it went: `Level 1 mullion south 12`, `EW-385`, `04.03`. That works because one person modelled it all in one sitting. On a real project, five people in three firms add to the models over two years, and the names drift unless they're written down. In this chapter you'll read KMU's office standard, see where it lives, and apply its numbering rules to the Rheinhafen Quarter. By the end you'll have the checkpoint `ARC-10-numbered.ifc`, with every door and window marked.

## Concepts

### What an office standard is for

A standard says how the office's models are made, so that anyone can open one and find things where they expect: what files are called, how storeys, types, elements and spaces are named, how doors and windows are numbered, which properties and classifications are used, and what's checked before a model leaves the office. It's short, it's specific, and it's enforced by checks rather than by memory.

KMU's is `KMU-office-standard.md`, in the book's example files under `project/harbour/standard/`. Read it now: it's two pages, and every rule in it is one this book has already followed.

### The standard is more than a document

The rules come with the things that apply them: the project template with the office's types and materials ([Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md#make-the-office-template)), the type library (Chapter 51), the property set templates (Chapter 52), the classifications (Chapter 53), the IDS files that check them (Chapter 55), the drawing styles (Part 9), and small scripts for what Bonsai has no tool for, such as numbering. They change together, so they belong together.

### Keep it in version control

Put the whole standard in one Git repository, `kmu-standard`, as in [Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md). Then every change is recorded, with who made it and why, and a project can say exactly which version of the standard it started from: a *tag*, such as `v1.0`. When the standard moves on, the running project doesn't change underneath you; updating it is a decision you make and record.

IFC files are text, so Git can show what changed in the template line by line, and Bonsai's **Git** panel ([Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md#the-git-and-diff-panels-in-full)) works on the template like on any model.

### Names and marks

IFC gives every element a **Name**, a **Description** and a **Tag**. KMU uses them like this:

| Attribute | Use | Example |
| --- | --- | --- |
| **Name** | What and where, unique within the storey | `Level 1 window north 3` |
| **Tag** | The *mark*: the number on the drawings and in the schedules | `A01-W007` |
| **Description** | Free text, for anything a reader needs to know | |

A mark is what the contractor's door schedule, the ironmonger's list and the drawings all agree on. Once issued it stays with its element: if a door is deleted, its number isn't reused.

### Marks over a project's life

A mark has two phases. **Before the first issue** it's only bookkeeping: rerun the script as often as you like, and the numbers follow the model, in order and without gaps. **From the first issue** it's a promise. The door schedule, the ironmonger's quote and the contractor's site drawings all carry it, so the door keeps its mark however the model changes around it:

- A door that's **moved** keeps its mark, even if the order along the façade is no longer perfect.
- A door that's **deleted** takes its mark with it. The number is retired, never given to another door.
- A door that's **added** gets the next free number on its storey, after every number used so far, including retired ones.

That's why the standard says "a mark never moves to another element once it's issued", and why [Marks after the first issue](#marks-after-the-first-issue), below, has a second script.

### Why Tag, and not Name

Any attribute could hold a number, but **Tag** is the one IFC defines for it: "the tag (or label) identifier at the particular instance of a product". So that's where readers of the model look for it: the door schedule in [Chapter 64](../part-9-documentation-at-scale/64-schedules-that-round-trip.md) lists it, and the tags on the drawings in [Chapter 60](../part-9-documentation-at-scale/60-annotation-at-scale.md) print it with `{{Tag}}`. Before renumbering a consultant's model, check what their tool wrote there: some exporters fill Tag with their own internal element ID. Keep **Name** for people reading the model: `Level 1 door corridor 3` says what and where, `A01-D003` doesn't.

## Set up the standard's repository

1. Create `kmu-standard` and copy `project/harbour/standard/KMU-office-standard.md` into it. Copy `KMU office.ifc` from Chapter 44 into this folder as `KMU-template.ifc`. If starting here, use a copy of `project/harbour/ARC-01-setup.ifc` under that name. Leave the installed template alone. Save the script below as `numbering.py` in the same folder.
2. In Bonsai, open `KMU-template.ifc`. In *Project Overview › Project Info › Git*, click **Create 'kmu-standard' repository**, then **Add 'KMU-template.ifc' to repository**. Bonsai makes the first commit.
3. Bonsai's Git panel tracks the IFC file you have open. Add the other files in a terminal, in the folder: `git add KMU-office-standard.md numbering.py`, then `git commit -m "Office standard v1.0"`.
4. Tag it: `git tag v1.0`.
5. Record the release in the project. Open the Rheinhafen Quarter's model, select the project in the Outliner (`IfcProject/Rheinhafen Quarter`), and in *Object Information › Object Attributes* click **Edit**. Set **Description** to `KMU office standard v1.0` and click **Save Attributes**. Section 6 of the standard asks for this, so that anyone opening the model years later knows which rules it was made to.

The other folders the standard lists fill up as you work through Part 8.

## Number the doors and windows

Bonsai has no numbering tool, so the standard has a script. Run it in Blender's *Python Console* (++shift+f4++ over any area) with the model open. If you're starting here, open `ARC-09-warehouse-phases.ifc`.

```python
import bonsai.tool as tool
import ifcopenshell.util.element as U
import ifcopenshell.util.placement as P

model = tool.Ifc.get()
storey_codes = {"B1": "U1", "Ground floor": "00", "Level 1": "01", "Level 2": "02", "Level 3": "03",
                "Level 4": "04", "Level 5": "05", "Roof": "RF", "Market hall": "00", "Gallery": "01"}
building_codes = {"Building A": "A", "Building B": "B"}

def status(e):
    for name, pset in U.get_psets(e).items():
        if name.endswith("Common") and pset.get("Status"):
            return pset["Status"][0]

for ifc_class, letter in (("IfcDoor", "D"), ("IfcWindow", "W")):
    groups = {}
    for e in model.by_type(ifc_class):
        if status(e) == "DEMOLISH":
            continue                        # demolished elements get no mark
        storey = U.get_container(e)
        prefix = building_codes[U.get_aggregate(storey).Name] + storey_codes[storey.Name]
        m = P.get_local_placement(e.ObjectPlacement)
        groups.setdefault(prefix, []).append((round(m[1, 3], 2), round(m[0, 3], 2), e.Name, e))
    for prefix, items in sorted(groups.items()):
        for n, (*_, e) in enumerate(sorted(items, key=lambda t: t[:3]), start=1):
            e.Tag = f"{prefix}-{letter}{n:03d}"
```

It writes each mark straight into the IFC. Check one: select a door and look at **Tag** in *Object Information › Object Attributes*. The ground floor's service doors on the north façade are `A00-D012` to `A00-D015`; the warehouse's new windows `B00-W001` onwards; the old ones have no mark.

The order is by position: south to north, then west to east, then by name where two share a spot. Run it again after a change and the marks follow the model. That's fine before the first issue. After it, marks are fixed: give a new door the next free number by hand instead of renumbering.

!!! tip "Save the script with the standard"
    Save it as `numbering.py` in the repository, and open it in Blender's *Text Editor* to run it with **Run Script**. Then every project runs the same version.

## See the marks

Marks are attributes like any other, so the tools of the Foundations tier work on them:

- **Search** ([Chapter 27](../part-4-data/27-bulk-editing.md#search-for-elements)) with the query `IfcDoor, Tag=/A04-.*/` selects Level 4's doors.
- **Colour By Property** on `Tag` shows which elements have none.
- A door schedule ([Chapter 33](../part-5-documentation/33-schedules.md)) lists them in order.

![A core door's attributes: its Tag holds the office mark, A00-D008: building A, ground floor, the eighth door](images/50-01-door-mark.png)

## The Object Attributes panel in full

The panel you checked the marks in, *Object Information › Object Attributes*, shows every attribute IFC defines for the selected element's class, in IFC's order. A door shows GlobalId, Name, Description, ObjectType, Tag, OverallHeight, OverallWidth, PredefinedType, OperationType and UserDefinedOperationType; a space shows its LongName instead of a Tag. Attributes with no value are left out until you edit.

**Reading.** Each value is a button. Click it and Bonsai selects every element with the same value of that attribute (it's **Select Similar**, keyed on the attribute). That's a quick check for marks: click a door's Tag, and if more than one door is selected, the mark is used twice. Shift-click removes the matching elements from the selection instead. On a number, such as OverallWidth, Ctrl-click shows the sum over the selected elements.

**Editing.** Click **Edit**, and each attribute becomes a field with buttons beside it. Alt-click **Edit** to start editing on every selected element at once; each keeps its own values until you change one:

| Button | What it does |
| --- | --- |
| Field | The value. Enumerations, such as PredefinedType, are drop-down lists |
| Magnifier | **Search Attribute Values**: lists the values the same attribute has on other elements of the same class, to pick one. Use it to keep spellings consistent: `Level 1 window north 3`, not `level 1 window N3` |
| Radio button | Shown for optional attributes: switches the value off (unset) and on. Unset isn't the same as an empty text: a Tag that's unset is `$` in the file, and `Tag=NULL` finds it |
| Copy down | **Copy Attribute To Selection**: writes this value to the same attribute of every other selected element, and reports how many changed. Good for a Description or an ObjectType; wrong for a mark, which must be different on every door |
| Refresh (GlobalId only) | Generates a new GlobalId. Don't, on an element anyone else has seen: the GlobalId is how other models, BCF issues and IfcDiff recognise it |

![Screenshot 50-02 · The same door's attributes while editing: each value a field, with the magnifier, the radio button on optional attributes and the copy-down button beside it, and the GlobalId's refresh](images/50-02-attributes-editing.png)

**Save Attributes** (the tick) writes all the changes at once; the cross throws them away.

## Marks after the first issue

Once the model has been issued, don't rerun the numbering script on it: it would renumber by position. Use this one instead. It leaves every mark alone, and gives marks only to doors and windows that have none, each the next free number on its storey:

```python
import re
import ifcopenshell
import bonsai.tool as tool
import ifcopenshell.util.element as U

ISSUED = "issue/RHQ-KMU-ZZ-ZZ-M3-ARC-0001.ifc"   # the last issued model, or None before the first issue

model = tool.Ifc.get()
storey_codes = {"B1": "U1", "Ground floor": "00", "Level 1": "01", "Level 2": "02", "Level 3": "03",
                "Level 4": "04", "Level 5": "05", "Roof": "RF", "Market hall": "00", "Gallery": "01"}
building_codes = {"Building A": "A", "Building B": "B"}
mark = re.compile(r"^([AB](?:U1|\d\d|RF))-([DW])(\d{3})$")

def status(e):
    for name, pset in U.get_psets(e).items():
        if name.endswith("Common") and pset.get("Status"):
            return pset["Status"][0]

issued = ifcopenshell.open(ISSUED) if ISSUED else None
for ifc_class, letter in (("IfcDoor", "D"), ("IfcWindow", "W")):
    elements = sorted(model.by_type(ifc_class), key=lambda e: e.id())   # oldest first
    used = {e.Tag for e in issued.by_type(ifc_class)} if issued else set()
    highest, seen = {}, set()
    for tag in used:
        if (m := mark.match(tag or "")):
            highest[m[1]] = max(highest.get(m[1], 0), int(m[3]))
    for e in elements:
        if e.Tag in seen:
            e.Tag = None                    # a copy that carried its original's mark
        elif (m := mark.match(e.Tag or "")):
            seen.add(e.Tag)
            highest[m[1]] = max(highest.get(m[1], 0), int(m[3]))
    for e in elements:
        if e.Tag or status(e) == "DEMOLISH":
            continue
        storey = U.get_container(e)
        prefix = building_codes[U.get_aggregate(storey).Name] + storey_codes[storey.Name]
        highest[prefix] = highest.get(prefix, 0) + 1
        e.Tag = f"{prefix}-{letter}{highest[prefix]:03d}"
        print(e.Name, "->", e.Tag)
```

Three things in it are worth knowing:

- **It reads the last issued model**, which [Chapter 57](57-model-quality.md#issue-it) saves in the project's `issue` folder. A door deleted since the issue has gone from your model, but not from the issued one, so its number still counts as used and isn't handed out again. Without `ISSUED`, the script can only see the marks still in the model, and if the highest-numbered door on a storey was deleted, its number would come back.
- **It clears marks that copies carry.** **IFC Duplicate** (++shift+d++) copies every attribute, Tag included, so a copied door arrives with its original's mark. Of two elements with the same mark, the script keeps it on the older one (the lower step number in the file) and gives the copy a new one.
- **It prints what it changed**, so you can add the new marks to the issue's covering note.

Try it on the checkpoint: delete Level 3's last door, copy another door on Level 3 with ++shift+d++, and run it with `ISSUED` pointing at a copy of `ARC-10-numbered.ifc`. Level 3's doors ran to `A03-D005` in the issued model, so the copy gets `A03-D006`, not the deleted door's number.

## Other ways to set marks

The script is the standard's way, but not the only one:

| Way | When it fits |
| --- | --- |
| **By hand**, in Object Attributes | One or two elements. Type the Tag, Save Attributes |
| **Spreadsheet round trip** ([Chapter 54](54-ifccsv-round-trips.md)) | The client or the contractor numbers the doors: export Name and Tag, let them fill the Tag column, import it back |
| **From the other tool** | A consultant's model may arrive with Tags already filled; find out whether they're the consultant's marks or the exporting tool's internal IDs before you rely on them |
| **Bulk Property Editor** (*Object Information › Misc*) | Not for marks: it edits properties, not attributes. If an office keeps its mark in a property set as well, it's the tool for copying one to the other |

## Check the rest of the standard

The model already follows most of the standard, because Part 7 built it that way. Check a few rules with **Search**:

| Rule | Query | Expected |
| --- | --- | --- |
| Every type named `<code>-<size>` | `IfcTypeObject, Name!=/[A-Z]+-[0-9x-]+/` | Nothing, apart from the template's own types you haven't used |
| No custom set named `Pset_` | in *Property Sets*, look for any set without a template | None |
| Spaces numbered | `IfcSpace, Name!=/[0-9U]{2}\.[0-9]{2}/` | Nothing |
| Every door and window to be built has a mark | `IfcDoor, IfcWindow, Tag=NULL` | Only the warehouse's demolished windows and timber loading pairs |

## Check your model

| Check | Expected |
| --- | --- |
| Doors with marks | 63, including `B00-D001` on the street, `B00-D002` on the quay, `A01-D001` and `B01-D001` at the bridge |
| Windows with marks | 122, none repeated |
| Demolished fillings | 36 windows and two timber loading pairs, all unmarked |
| The repository | `kmu-standard`, committed and tagged `v1.0` |
| The project's Description | `KMU office standard v1.0` |
| Duplicate marks | None: clicking any door's or window's Tag selects only that element |

## Common problems

**`KeyError: 'Market hall'`, or another storey.**
: The script's table doesn't know a storey. Add it to `storey_codes`, with the code the standard gives it.

**The marks changed after a small edit.**
: The script numbers by position, so moving a door can shift the ones after it. Before the first issue that's what you want. After it, stop running the script on the issued storeys.

**A copied door has the same mark as its original.**
: IFC Duplicate copies the Tag with everything else. Before the first issue, rerun the numbering script; after it, run the second script, which gives the copy the next free number.

**`Copy Attribute To Selection` gave twenty doors the same Tag.**
: It copies one value to every selected element, which is what it's for. Undo (++ctrl+z++), or clear the Tags in a Search and run the second script.

**A deleted door's number came back.**
: The second script ran without `ISSUED`, so it couldn't see the retired number. Set `ISSUED` to the last issued model and give the door a new mark by hand.

**The script ran but the panel shows no Tag.**
: The panel shows what it read when you selected the element. Select another element and back.

## Checkpoint

`ARC-10-numbered.ifc`: the model with every door and window that will be built marked by the office standard.

## Next

[Chapter 51](51-type-libraries/index.md) builds the office's type library and brings in a manufacturer's product.

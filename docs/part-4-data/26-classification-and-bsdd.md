---
shots:
- id: 26-01
  file: images/26-01-classifications-panel.png
  kind: ui
  size: [1224, 300]
  status: recipe
  checkpoint: 25-psets
  crop: [3228, 1647, 3840, 1797]
  teardown: C.restore_panels()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import os, bonsai
    library = os.path.join(os.path.dirname(bonsai.__file__), "bim", "data", "classifications", "Uniclass July 2023.ifc")
    bpy.ops.bim.load_classification_library(filepath=library)
    bpy.ops.bim.add_classification()   # step 3 of chapter 25; this checkpoint is from before it
    C.restore_panels()
    C.open_panels(["BIM_PT_classifications"], {"BIM_PT_classifications"})
    C.tab("PROJECT")
    C.properties_width(610)
    C.pscroll_end()
- id: 26-02
  file: images/26-02-reference-browser.png
  kind: ui
  size: [1224, 644]
  status: recipe
  checkpoint: 25-psets
  crop: [3228, 1160, 3840, 1482]
  teardown: C.restore_panels()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import os, bonsai
    library = os.path.join(os.path.dirname(bonsai.__file__), "bim", "data", "classifications", "Uniclass July 2023.ifc")
    bpy.ops.bim.load_classification_library(filepath=library)
    bpy.ops.bim.add_classification()   # as step 3 of chapter 25 does; this checkpoint is from before it
    t = next(t for t in tool.Ifc.get().by_type("IfcWallType") if t.Name == "EW-340")
    C.select(tool.Ifc.get_object(t))
    C.restore_panels()
    C.open_panels(["BIM_PT_classification_references"], {"BIM_PT_classification_references"})
    C.tab("OBJECT")
    C.properties_width(610)
    s = bpy.context.scene.BIMClassificationProperties


    def level(code):
        """Go one level down, to the reference with this Identification."""
        item = next(r for r in s.available_library_references if r.identification == code)
        bpy.ops.bim.change_classification_level(parent_id=item.ifc_definition_id)


    bpy.ops.bim.change_classification_level(parent_id=int(s.available_classifications))
    level("EF")
    level("EF_25")
    s.active_library_reference_index = next(i for i, r in enumerate(s.available_library_references) if r.identification == "EF_25_10")
    C.pscroll_end()
- id: 26-03
  file: images/26-03-inherited-reference.png
  kind: ui
  size: [1224, 300]
  status: recipe
  checkpoint: 26-classification
  crop: [3228, 1828, 3840, 1978]
  teardown: C.restore_panels()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import os, bonsai
    import ifcopenshell.util.element as E
    library = os.path.join(os.path.dirname(bonsai.__file__), "bim", "data", "classifications", "Uniclass July 2023.ifc")
    bpy.ops.bim.load_classification_library(filepath=library)
    t = next(t for t in tool.Ifc.get().by_type("IfcWallType") if t.Name == "EW-340")
    C.select(tool.Ifc.get_object(sorted(E.get_types(t), key=lambda e: e.GlobalId)[0]))
    C.restore_panels()
    C.open_panels(["BIM_PT_classification_references"], {"BIM_PT_classification_references"})
    C.tab("OBJECT")
    C.properties_width(610)
    C.pscroll_end()
- id: 26-04
  file: images/26-04-bsdd-search.png
  kind: ui
  size: [1224, 730]
  status: recipe
  checkpoint: 26-classification
  crop: [3228, 1501, 3840, 1866]
  teardown: C.restore_panels()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.classification as UC
    space = next(s for s in tool.Ifc.get().by_type("IfcSpace") if s.Name == "1.01")
    obj = tool.Ifc.get_object(space)
    C.select(obj)
    # The checkpoint already has the reference this shot is about to add: take it off again.
    for reference in UC.get_references(space):
        if reference.Identification == "2.1":
            bpy.ops.bim.remove_classification_reference(reference=reference.id(), obj=obj.name, obj_type="Object")
    b = bpy.context.scene.BIMBSDDProperties
    bpy.ops.bim.load_bsdd_dictionaries()   # needs an internet connection
    dictionary = max((d for d in b.dictionaries if d.name == "Raumnutzungsarten nach DIN 277-2"), key=lambda d: d.version)
    dictionary.is_active = True
    s = bpy.context.scene.BIMClassificationProperties
    s.classification_source = dictionary.uri
    b.should_filter_ifc_class = False
    b.keyword = "Büro"
    bpy.ops.bim.search_bsdd_classifications()
    b.active_classification_index = next(i for i, c in enumerate(b.classifications) if c.reference_code == "2.1")
    C.restore_panels()
    C.open_panels(["BIM_PT_classification_references"], {"BIM_PT_classification_references"})
    C.tab("OBJECT")
    C.properties_width(610)
    C.pscroll_end()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [31 · Classification and the buildingSMART Data Dictionary](../v1-5-part-04/031.md).

# 26. Classification and the bSDD

--8<-- "tested-on.md"

An IFC class tells you what an element *is* in IFC's terms: `IfcWall`, `IfcSpace`. Cost planners, facility managers and clients usually sort the same things by their own system: a cost group, a work section, a room-use code. That's classification. In this chapter you'll classify the eleven types of physical elements in the reference building, from EW-340 to RL01, with Uniclass, which ships with Bonsai, and the three spaces themselves with Uniclass and with the German DIN 277 room-use codes, taken live from the buildingSMART Data Dictionary. The space type SP01 stays unclassified: its spaces carry their own codes, because each room's use differs.

## Concepts

### Classification systems and references

A **classification system** (`IfcClassification`) is a published table of codes: Uniclass, OmniClass, MasterFormat, NL-SfB, DIN 276 and many more. It's recorded once in the project, with its name, edition and publisher.

A **classification reference** (`IfcClassificationReference`) is one code from that system, such as `EF_25_10 Walls`, linked to the elements it applies to. One reference can be used by any number of elements, and an element can carry references from several systems at once.

| | Classification system | Classification reference |
| --- | --- | --- |
| IFC entity | `IfcClassification` | `IfcClassificationReference` |
| Example | Uniclass, July 2023 | `EF_25_10` Walls |
| Stored | Once per project | Once per code used, linked to elements |

As with property sets, a reference on a type applies to all its occurrences.

### Which system?

Use whatever your client or national standard asks for. Projects often need more than one: one system for elements, another for rooms. The reference building uses two:

- **Uniclass** for elements and spaces. It's a UK system, but it's free, in English, covers everything from rooms to products, and a copy is bundled with Bonsai, which makes it a good one to learn on.
- **DIN 277-2** room-use codes for spaces, because the building is in Germany and German area calculations sort rooms by those codes.

### The bSDD

The **buildingSMART Data Dictionary** (bSDD) is an online service where standards bodies, manufacturers and others publish classification systems and property definitions, each with a permanent web address (URI). Bonsai can search it directly. A reference taken from the bSDD carries its URI, so any program can look up exactly what the code means.

## Add Uniclass to the project

If you're starting here, open [`25-psets.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/25-psets.ifc).

1. Open *Project Overview › Project Setup › Classifications*. Leave **Source** at *IFC File*.
2. Click the **import** icon and, in the file browser, go to Bonsai's classification folder, which holds over thirty systems. Choose **`Uniclass July 2023.ifc`**.

    The folder is inside Bonsai's installation. On Windows with a standard install it's `%APPDATA%\Blender Foundation\Blender\5.2\extensions\.local\lib\python3.13\site-packages\bonsai\bim\data\classifications`. On any system, you can ask Blender: open a **Python Console** editor and enter `import bonsai; print(bonsai.__path__[0])`. The classification folder is `bim/data/classifications` inside the folder it prints.
3. The drop-down now reads *Uniclass*. Click **+** to add it to the project.

![Screenshot 26-01 · Uniclass loaded from the library and added to the project](images/26-01-classifications-panel.png){ width="610" }

The row below, *Uniclass*, is the classification now in your model. Its **pencil** shows what was copied: the publisher, the edition (July 2023) and a web address.

!!! note "Library and project"
    The file you loaded is a *library*: Bonsai reads codes from it but doesn't copy it into your model. Only the system's name and the codes you actually use are added. Uniclass has about 18,000 codes; the reference building uses ten.

## Classify the wall type

1. Select an external wall and click **Select Type**.
2. At the bottom of *Object Information*, open **Classification References**. It shows *Active Classification Library: Uniclass*. Click its **pencil** to browse the library.
3. The list shows Uniclass's tables. Click the **triangle** next to a code to go one level down, and the **back** icon above the list to go up. Go to **EF** (Elements / Functions), then **EF_25** (Wall and barrier elements).
4. Click **EF_25_10 Walls** to highlight it, and click **+** above the list.

![Screenshot 26-02 · Browsing Uniclass: EF_25_10 Walls highlighted on the EW-340 type](images/26-02-reference-browser.png){ width="610" }

The reference appears below the list: *Uniclass · EF_25_10 · Walls*. Close the browser with the **cross** next to **+**.

Now select any wall. It shows the same reference, inherited from its type.

![Screenshot 26-03 · A wall occurrence with EF_25_10, inherited from EW-340](images/26-03-inherited-reference.png){ width="610" }

!!! tip "Classify several at once"
    **+** adds the reference to every selected element, not just the active one. Select all the windows in the Viewport and you classify them in one click. Types are hidden in the Viewport, though, so classify those one at a time.

## Classify the other types and the spaces

Classify the remaining types the same way:

| Type | Uniclass code | Name |
| --- | --- | --- |
| SL-220 | `EF_30_20` | Floors |
| CO-300, BE-300x500 | `EF_20_10_30` | Framed structures |
| D01 | `EF_25_30_25` | Doors |
| W01, W02 | `EF_25_30_97` | Windows |
| ST01 | `EF_35_10_40` | Internal stairs |
| RL01 | `EF_25_55` | Barriers |
| FL-80 | `EF_30_20` | Floors |
| RF-260 | `EF_30_10_30` | Flat roofs |

The three spaces have their own table, **SL** (Spaces / Locations). Classify the spaces themselves rather than their type, because the shop and the offices are used differently:

| Space | Uniclass code | Name |
| --- | --- | --- |
| 0.01 Shop | `SL_20_50` | Commercial spaces |
| 1.01, 2.01 Office | `SL_20_15_59` | Offices |

Spaces are hidden, so turn them on first, as in [Chapter 21](../part-3-building-elements/21-spaces-and-zones/index.md).

!!! note "Choosing a level"
    Classify as precisely as you honestly can, but no more. `EF_20_10_30` *Framed structures* says more than `EF_20` *Structural elements*. For the shop, though, none of Uniclass's detailed retail codes fits a small shop unit, so the reference project stops at `SL_20_50`.

## Add codes from the bSDD

Next, the German room-use codes. They're not in Bonsai's library folder, but they're published in the bSDD by CAFM Ring as *Raumnutzungsarten nach DIN 277-2*.

### Choose the dictionary

1. Open *Project Overview › Project Setup › buildingSMART Data Dictionary* and click **Load bSDD Dictionaries**. Bonsai downloads the list of published dictionaries. You need an internet connection.
2. In the list, tick **Raumnutzungsarten nach DIN 277-2**. This book used version **2024.0.1**; the reference file records it in the dictionary's location, `https://identifier.buildingsmart.org/uri/cafmring/din277-2/2024.0.1`. Tick that version if it's listed, so your codes match. If only a newer one is offered, use it, and compare the two codes you add (2.1 and 4.5) with the steps below: a newer version may renumber or rename them. Ticked dictionaries are the ones Bonsai searches.

### Search and add

1. Select space **1.01**. In its **Classification References**, set **Source** to *Raumnutzungsarten nach DIN 2…*, the dictionary you ticked.
2. Click the **filter** icon to turn it *off*. When it's on, Bonsai only shows codes the dictionary links to the selected element's IFC class, and this dictionary doesn't link its codes to `IfcSpace`.
3. Type `Büro` (office) in the search box and click the **magnifying glass**.
4. Highlight **2.1 Büroräume** (offices) and click **Add Classification Reference**.

![Screenshot 26-04 · Searching DIN 277-2 in the bSDD from space 1.01](images/26-04-bsdd-search.png){ width="610" }

Do the same for **2.01** (`2.1` Büroräume) and **0.01**, searching `Verkauf` for **4.5 Verkaufsräume** (sales rooms).

The first time you add a code, Bonsai also adds the dictionary to the project as a second classification system. Each reference keeps its bSDD URI in its **Location**: the **globe** icon next to a reference opens its definition in your browser.

!!! tip "Search terms are in the dictionary's language"
    The bSDD searches names as published. This dictionary is in German, so `Büro` finds offices and `office` finds nothing. Type the umlaut: `Buero` finds nothing either.

## Add properties from the bSDD

Dictionaries in the bSDD can define properties as well as codes. Bonsai can fetch them into property sets. The reference project doesn't need any, but here is how it works.

1. Select the element. In its **Property Sets** drop-down, choose a *bSDD:* dictionary, or **All Data Dictionaries** to search every ticked one.
2. A second drop-down appears in place of **+**. Choose how to find properties:
    - **By Class** lists the dictionary's property groups. If the selected elements already have bSDD classification references, their classes are listed too. The **filter** icon limits the groups to those linked to the element's IFC class, and the **refresh** icon (**Import bSDD Classes**) fetches the list. Click a class to see its properties.
    - **By Keyword** searches the dictionary's properties by name. Type a word and click the **magnifying glass**.
3. Each property in the list shows its name, its property set if it has one, a **globe** to open its definition and a tick box. Tick the ones you want. Each ticked property then gets a field below the list, a drop-down if the bSDD gives allowed values. Fill them in.
4. Click **Add bSDD Properties**. Bonsai adds the values to the property sets the bSDD names, creating each set if the element doesn't have it yet.

## The classification panels in full

### Classifications (project setup)

*Project Overview › Project Setup › Classifications* manages the classification systems in the project. Its **Source** drop-down chooses where a new system comes from, and the rows below it change to match:

| Source | Controls |
| --- | --- |
| **IFC File** | A drop-down of the systems in the loaded library file, the **import** icon (**Load Classification Library**) to load a different file, and **+** to add the chosen system to the project. With no library loaded, the row reads **No Active Classification Library** and only the import icon is offered |
| **Manual Entry** | **Add Classification** opens the empty attributes (in IFC4: **Source**, **Edition**, **EditionDate**, **Name**, **Description**, **Location** and **ReferenceTokens**); **Save** adds the system |
| **All Active bSDDs**, or one ticked dictionary | **Add Classification From bSDD** adds the dictionary, or every ticked dictionary, as a classification system. A dictionary already in the project is skipped |

The bSDD choices only appear once you've ticked dictionaries in the bSDD panel. Below the source rows, each system in the project has a **pencil** to edit its attributes, with **Save changes** and a cross, and an **X** to remove it.

### Classification References (on an element)

*Object Metadata › Classification References* has the same **Source** drop-down, and each source gives a different way to add a reference:

| Source | Controls |
| --- | --- |
| **IFC File** | **Active Classification Library:** and the library's name, with a **pencil** to browse it. While browsing: the **back** icon goes up a level, **+** (**Add Classification Reference**) adds the highlighted code to the selected elements, and the cross closes the browser. In the list, a **triangle** beside a code opens the level below |
| **Manual Entry** | A drop-down of the project's systems and **Add Reference**, which opens the empty reference attributes (in IFC4: **Location**, **Identification**, **Name**, **Description** and **Sort**); **Save** adds it. Use this for a code from a system you only have on paper |
| A bSDD choice | A search box, the **filter** icon, the **magnifying glass**, a results list (**No Search Results** until you search) with a **globe** on each result, and **Add Classification Reference** |

Below, each reference on the element is listed with its system, its code (**No Identification** if it has none) and its name. A **globe** opens the reference's **Location**, if it has one. The **pencil** edits it, including which **Classification System Name** it belongs to. The **X** removes it. An element with no references reads **No References**.

The same reference panels appear for other things IFC lets you classify: **Material Classifications** under *Materials* while a material is being edited, **Cost Item Classifications** under *Cost Schedules*, and **Zone Classifications** under *Zones*.

### buildingSMART Data Dictionary

*Project Overview › Project Setup › buildingSMART Data Dictionary* starts with one button, **Load bSDD Dictionaries**. Once loaded, the button gains a refresh icon, and the panel lists every published dictionary as *name (owner) vVersion*. Dictionaries the bSDD no longer marks as active show their status and a warning icon. The tick box at the right of each row makes it active, so Bonsai uses it in the classification and property panels. Click a row to see its **Language** and **Version**, and **Open bSDD In Browser** to read it online.

## Common problems

**The Classification References panel says *No Active Classification Library*.**
: The library isn't loaded in this Blender session. Click the **import** icon there and load the same file again. Bonsai doesn't remember the library between sessions; the references already in your model are safe.

**A bSDD search finds nothing.**
: Check the **filter** icon (try it off), the spelling and language of your search term, and that the dictionary is ticked in the bSDD panel. If the panel's list is empty, Bonsai couldn't reach the bSDD.

**I classified a type, but a schedule says the occurrences aren't classified.**
: Some programs only read references on the element itself and ignore the type's. IFC says type references apply to occurrences, and Bonsai and IfcTester read them that way. If a recipient's software doesn't, ask them to fix it before you duplicate the references onto every occurrence.

## Checkpoint

[`26-classification.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/26-classification.ifc): everything from Chapter 25 plus Uniclass references on the eleven element types (not on the space type SP01) and on the three spaces, and DIN 277-2 references (version 2024.0.1) from the bSDD on the three spaces.

## Next

You've now filled in a lot of data one element at a time. [Chapter 27](27-bulk-editing.md) shows how to find, check and change data across the whole model at once.

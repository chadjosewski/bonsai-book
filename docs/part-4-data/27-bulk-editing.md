---
shots:
- id: 27-05
  file: images/27-05-bulk-before-after.png
  kind: ui
  status: manual
- id: 27-01
  file: images/27-01-search.png
  kind: ui
  size: [1224, 644]
  status: recipe
  checkpoint: 27-bulk
  crop: [3228, 1083, 3840, 1405]
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    p = bpy.context.scene.BIMSearchProperties
    p.filter_groups.clear()
    p.facet = "entity"
    group = p.filter_groups.add()
    wall = group.filters.add()
    wall.type = "entity"
    wall.value = "IfcWall"
    rating = group.filters.add()
    rating.type = "property"
    rating.pset = "Pset_WallCommon"
    rating.name = "FireRating"
    rating.value = "REI 120"
    C.restore_panels()
    C.tab("PROJECT")
    C.properties_width(610)
    C.pscroll_end()
- id: 27-02
  file: images/27-02-colour-by-property.png
  kind: ui
  size: [1224, 716]
  status: recipe
  checkpoint: 27-bulk
  crop: [3228, 1062, 3840, 1420]
  teardown: 'C.restore_panels()

    bpy.ops.bim.reset_object_colours()'
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    t = next(t for t in tool.Ifc.get().by_type("IfcWallType") if t.Name == "EW-340")
    import ifcopenshell.util.element as E
    C.select(tool.Ifc.get_object(sorted(E.get_types(t), key=lambda e: e.GlobalId)[0]))
    p = bpy.context.scene.BIMSearchProperties
    p.colourscheme_key = '/.*Common/."FireRating"'
    bpy.ops.bim.colour_by_property()
    p.active_colourscheme_index = 0
    C.restore_panels()
    C.open_panels(["BIM_PT_colour_by_property"], {"BIM_PT_colour_by_property"})
    C.tab("PROJECT")
    C.properties_width(610)
    C.pscroll_end()
- id: 27-03
  file: images/27-03-colour-by-fire-rating.png
  kind: ui
  size: [1100, 876]
  status: recipe
  checkpoint: 27-bulk
  crop: [1100, 420, 2880, 1838]
  teardown: bpy.ops.bim.reset_object_colours()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)
    bpy.context.view_layer.objects.active = None
    for e in tool.Ifc.get().by_type("IfcSpace"):
        o = tool.Ifc.get_object(e)
        if o:
            o.hide_set(True)
    t = next(t for t in tool.Ifc.get().by_type("IfcWallType") if t.Name == "EW-340")
    import ifcopenshell.util.element as E
    C.select(tool.Ifc.get_object(sorted(E.get_types(t), key=lambda e: e.GlobalId)[0]))   # Colour By offers the keys of the selected element
    p = bpy.context.scene.BIMSearchProperties
    p.colourscheme_key = '/.*Common/."FireRating"'
    bpy.ops.bim.colour_by_property()
    bpy.context.active_object.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    C.view((9, 6, 4.5), azimuth=-32, elevation=24, distance=26, overlays=True)


    def object_colours():
        # Colour by Property shows object colours; something resets the viewport to material
        # colours after a selection change, so set it once the setup has finished.
        win, area, region = C.v3()
        area.spaces[0].shading.color_type = "OBJECT"


    bpy.app.timers.register(object_colours, first_interval=0.5)
- id: 27-04
  file: images/27-04-bulk-edit.png
  kind: ui
  size: [1224, 504]
  status: recipe
  checkpoint: 27-bulk
  crop: [3228, 1540, 3840, 1792]
  teardown: C.restore_panels()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    t = next(t for t in tool.Ifc.get().by_type("IfcWallType") if t.Name == "EW-340")
    import ifcopenshell.util.element as E
    walls = [tool.Ifc.get_object(w) for w in E.get_types(t)]
    for o in walls:
        o.select_set(True)
    bpy.context.view_layer.objects.active = walls[0]
    p = tool.Pset.get_global_pset_props()
    p.psets_to_add_edit.clear()
    for name, value in (("CostGroup", "331"), ("Supplier", "Muster Bau GmbH")):
        row = p.psets_to_add_edit.add()
        row.pset_name = "KMU_Handover"
        row.name = name
        row.string_value = value
        row.primary_measure_type = "IfcLabel"
    C.restore_panels()
    C.open_panels(["BIM_PT_tab_misc"], {"BIM_PT_tab_misc", "BIM_PT_bulk_property_editor", "BIM_PT_add_edit_custom_properties"})
    C.tab("OBJECT")
    C.properties_width(610)
    C.pscroll_end()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [32 · Editing many elements safely](../v1-5-part-04/032.md).

# 27. Editing data in bulk

--8<-- "tested-on.md"

So far you've filled in data one element or one type at a time. That's fine for twelve walls, and hopeless for a real building with twelve hundred. In this chapter you'll learn the three tools that work on many elements at once: **Search** to select elements by what they are and what they hold, **Colour By Property** to see the data at a glance, and the **Bulk Property Editor** to change many elements in one go.

## Concepts

### Selector queries

Behind Bonsai's search is a small text language from IfcOpenShell, the *selector syntax*. A query is a list of filters separated by commas. The first is usually a class; each one after it narrows the result:

```text
IfcWall, Pset_WallCommon.FireRating="REI 120"
```

reads as "walls, whose `Pset_WallCommon.FireRating` is `REI 120`". You don't have to type queries: the Search panel builds them for you. But reading them helps, and the same syntax turns up again in Colour By Property and in drawings later in the book.

### Bulk editing writes to occurrences

The Bulk Property Editor changes every *selected element*. Types are hidden in the Viewport, so they're never part of a Viewport selection. That means bulk edits land on occurrences, and an occurrence value overrides its type ([Chapter 25](25-property-sets/index.md#override-a-value-on-one-occurrence)). Keep that in mind before you bulk-edit a standard set that's already on the type.

## Search for elements

If you're starting here, open [`26-classification.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/26-classification.ifc).

Find the one wall with REI 120:

1. Open *Project Overview › Grouping and Filtering › Search* and click **Add Search Group**.
2. The group's drop-down reads **Class**. Click **Add Filter**, and type `IfcWall` in the new row.
3. Change the drop-down to **Property** and click **Add Filter** again. In the new row enter `Pset_WallCommon`, `FireRating`, *equal to* and `REI 120`. The **magnifying glass** next to each box suggests values found in the model.
4. Click **Search**.

![Screenshot 27-01 · A search group: walls whose FireRating is REI 120](images/27-01-search.png){ width="610" }

One wall is selected: the south wall you gave REI 120 in the property sets chapter. (If the Outliner shows it as `EW-340.003`, the `.003` is Blender's suffix for objects with the same name; its IFC **Name** is `EW-340`, like the other eleven.) Search *adds* to the current selection, so deselect everything first (++alt+a++ in the Viewport) when you want only the results.

The **funnel** icon next to **Add Search Group** shows the query the group builds, in selector syntax, and lets you edit it as text. Each extra search group is an alternative: elements matching *any* group are selected.

### Selector syntax

These queries were all tested on the reference building. The number is how many elements each finds.

| Query | Finds | Count |
| --- | --- | --- |
| `IfcWall` | All walls | 12 |
| `IfcWindow + IfcDoor` | Windows and doors (`+` means "or") | 9 |
| `IfcElement, !IfcWall` | Every element except walls (`!` means "not") | 34 |
| `IfcElement, type="EW-340"` | Occurrences of a type | 12 |
| `IfcElement, material="Reinforced concrete"` | Elements using a material, directly or in a set | 7 |
| `IfcElement, classification="EF_25_10"` | Elements with a classification code, including through their type | 12 |
| `IfcElement, location="Level 1"` | Elements contained in a storey | 15 |
| `IfcWall, Pset_WallCommon.IsExternal=TRUE` | Walls with a property value, including inherited ones | 12 |
| `IfcElement, Pset_WallCommon.FireRating=/REI.*/` | Values matching a pattern (a regular expression between slashes) | 12 |
| `IfcElement, KMU_Handover.Warranty>=5` | Number comparisons: `>`, `>=`, `<`, `<=` | 2 |
| `IfcWall, KMU_Handover.CostGroup!=NULL` | Elements where a property has a value | 2 |

!!! warning "NULL also matches missing sets"
    `IfcElement, Pset_WallCommon.FireRating=NULL` finds 34 elements, not zero: every element *without* `Pset_WallCommon`, such as slabs and windows, counts as having no value. Start a NULL query with the class you mean.

### Save a search

The **export** icon at the top of the panel saves the current search as an IFC group, with the query stored in the group's description. Saved searches travel with the model, so a colleague can run the same check.

## Colour the model by a property

A query tells you *which* elements match; colour shows you the whole picture at once.

1. Select any wall, so Bonsai can suggest keys from its data.
2. Open *Grouping and Filtering › Colour By Property*.
3. In **Colour By**, choose `/.*Common/."FireRating"`. That key reads **FireRating** from whichever `…Common` set an element has, so walls, slabs, columns, beams and doors are compared in one go.
4. Leave **Palette** at *Default (Qualitative)* and click **Colour by Property**.

![Screenshot 27-02 · The colour scheme: five values and how many elements have each](images/27-02-colour-by-property.png){ width="610" }

The list shows each value with its element count and colour. You can change a colour by clicking its swatch. The **arrow** icon above the list selects every element with the highlighted value.

![Screenshot 27-03 · The reference building coloured by fire rating: the REI 120 wall stands out on the ground floor](images/27-03-colour-by-fire-rating.png){ width="550" }

**None (22)** is worth a look. It covers elements with no fire rating at all: windows, coverings, the railing, the stair and the furniture. Some of those may need one. Colour checks like this are the quickest way to find gaps.

Click **Reset Colours** when you're done. Colouring only changes how Blender draws the objects; nothing is written to the IFC.

!!! tip "Numbers get gradients"
    For numeric keys, such as a quantity, switch **Palette** to a sequential one, like *Rocket*. Bonsai colours from the lowest value to the highest, and you can fix the range with **Min Value** and **Max Value**.

## Edit properties in bulk

Every external wall should carry the office's handover data. Two walls already have `KMU_Handover` from [Chapter 25](25-property-sets/index.md); the other ten don't.

1. Select all twelve external walls. A search for `IfcWall` with `Pset_WallCommon` `IsExternal` *equal to* `True` does it.
2. In *Object Information*, scroll to the bottom and open *Misc › Bulk Property Editor › Bulk Add / Edit Custom Properties*.
3. Click **Add Property to Edit**. Fill in the row: property set `KMU_Handover`, property `CostGroup`, value `331`.
4. Set the measure type, the fourth box, to `IfcLabel`. Leave the last box at *IfcPropertySingleValue*.
5. Add a second row for `Supplier`, `Muster Bau GmbH`, `IfcLabel`.
6. Click **Apply Changes**.

![Screenshot 27-04 · Two properties ready to apply to the twelve selected walls](images/27-04-bulk-edit.png){ width="610" }

Bonsai reports *12 elements changed*. Where a wall already had `KMU_Handover`, the two properties are updated and its other properties, such as **Warranty**, are kept. Where it didn't, the set is created.

![Screenshot 27-05 · Wall #256 before and after: Supplier changes, CostGroup and Warranty survive](images/27-05-bulk-before-after.png){ width="900" }

!!! warning "Set the measure type every time"
    A new row's measure type defaults to the first in the alphabetical list, `IfcAbsorbedDoseMeasure`, a radiation dose. The bulk editor doesn't use your property set templates to choose it, so check it on every row before you click **Apply Changes**.

!!! warning "Don't bulk-edit type data on occurrences"
    If you use the bulk editor to set `Pset_WallCommon.FireRating` on twelve walls, you create twelve occurrence overrides. They'll silently keep the old value when someone later changes the type. Change type data on the type.

The other two sub-panels are described [below](#the-bulk-property-editor-in-full).

## Select Similar

For a quick selection without building a search, select one element and open *Grouping and Filtering › Select Similar*. Choose a key, such as one of its attributes (its **Name**, say) or any property it has, and click the **arrow** to select everything that shares that value.

## The Grouping and Filtering panels in full

The *Grouping and Filtering* tab of *Project Overview* holds four panels for finding elements.

### Search

The top row counts the searches saved in the model (*N Saved Searches*) and has these icons:

| Icon | What it does |
| --- | --- |
| First icon (**Select Entity by Guid**) | Selects the element whose GlobalId is on the clipboard |
| Import (**Load Search**) | Loads a saved search back into the panel. Only shown when there are saved searches |
| Export (**Save Search**) | Saves the current search as an IFC group. The query goes in the group's description, and the elements it finds are assigned to the group |
| Minus (**Remove Search**) | Deletes a saved search |

Below that are **Add Search Group** and the **funnel** (**Edit Filter Query**), which shows the whole search as selector text that you can edit.

Each search group is a box. Its drop-down picks the kind of filter that **Add Filter** adds, and its **X** removes the group. The kinds are:

| Filter | Row | Example |
| --- | --- | --- |
| **Class** | A class name | `IfcWall` |
| **Attribute** | An attribute name and a value | `Name`, `EW-340` |
| **Property** | A property set, a property, a comparison and a value | `Pset_WallCommon`, `FireRating`, *equal to*, `REI 120` |
| **Material** | A material name | `Reinforced concrete` |
| **Classification** | A classification code or name | `EF_25_10` |
| **Location** | A spatial element | `Level 1` |
| **Type** | A type name | `EW-340` |
| **Group** | An `IfcGroup` name | A saved search's group |
| **Parent** | The name of a parent element, such as the building or an assembly | The building's name |
| **Query** | A special query, a comparison and a value | `types.count`, *equal to*, `0` finds types with no occurrences |
| **GlobalId** | One or more GlobalIds. The **eyedropper** fills in the selected elements' GlobalIds | `2W83_qKWvEGgeo5v66dTxG` |

The comparisons are *equal to*, *not equal to*, *greater than or equal to*, *lesser than or equal to*, *greater than*, *less than*, *contains* and *does not contain*. Every row has a **magnifying glass** that suggests values found in the model, and an **X** to remove the filter. **Search** runs the whole search.

!!! note "Chained filters"
    Bonsai's add-on preferences have an option, *NEW Filter mode: Enable chained filters with set operations*. With it on, there's a single chain of filters instead of groups. Each filter after the first gets a button that cycles between **Add** (union), **Subtract** (difference) and **Filter** (intersection). This book uses the default groups.

### Filter Selection

Two buttons narrow an existing selection. **Filter by Class** lists the IFC classes in the selection, with a count each; **Filter by Container** lists their storeys (and *None*). Untick a row to deselect those elements, and tick it again to reselect them. **Select All** and **Deselect All** tick or untick every row.

### Colour By Property

The top row counts the colour schemes saved in the model. The **import** icon loads one and the **export** icon (**Save Colourscheme**) saves the current one as an IFC group.

| Control | What it does |
| --- | --- |
| **Colour By** | The key: an attribute, or a property of the active element. `/.*Common/."Name"` matches any `…Common` set, and `/.*BaseQuantities/."Name"` any base quantity set. **Custom Query** shows a **Query** box for your own key |
| **Palette** | *Default* and *Paired* for categories; *Rocket*, *Mako* (sequential), *CoolWarm* and *Spectral* (diverging) for numbers |
| **Min Value** / **Max Value** | For number palettes: *Automatic* uses the lowest and highest values found; *Manual* shows a box for your own |
| **Colour by Property** | Colours every visible element |
| **Reset Colours** | Puts the normal colours back |
| Shaded sphere (**Flat Colours**) | Switches the Viewport to flat shading, so the colours read clearly |
| Arrow (**Select by Property**) | Selects every element with the value highlighted in the list |

The list shows each value, its element count and its colour swatch.

### Select Similar

A drop-down of keys taken from the active element: its attributes and every property it has. The **arrow** selects every element with the same value for that key. With nothing selected, the panel reads **No Active Element**.

## The Bulk Property Editor in full

*Object Information › Misc › Bulk Property Editor* has three sub-panels. Each starts with **Add Property to Edit**, which adds a row; each row has an **X** to remove it, and the cross beside the apply button clears every row.

| Sub-panel | Row | Apply button | Works on |
| --- | --- | --- | --- |
| **Bulk Add / Edit Custom Properties** | Property set, property, value, measure type, and *IfcPropertySingleValue* or *IfcPropertyEnumeratedValue* | **Apply Changes** | The selected elements |
| **Bulk Rename Properties** | Property set, current property name, new property name | **Rename Parameters** | Every element in the model, selected or not |
| **Bulk Remove Psets** | Property set name | **Apply Changes** | The selected elements |

For an enumerated property, **Add Enum** adds a choice below the row, with a tick box to mark which choices are the value.

!!! warning "Rename works on the whole model"
    **Rename Parameters** ignores the selection. It renames the property in every element's set of that name, occurrences only: property sets on types aren't touched.

## Common problems

**The search finds elements but selects fewer.**
: Search only selects what can be selected in the Viewport. Hidden elements, such as spaces and types, are found but not selected. The report at the bottom of the window says how many of each.

**Colour By offers no property keys.**
: The keys come from the active element. Select an element that has the property you want and look again, or choose **Custom Query** and type the key yourself.

**Bulk-edited values have the wrong data type.**
: Check the measure type on each row (see the warning above). To fix a property with the wrong type, select only the elements that have it, add a row for **that property alone** with the right measure type, and click **Apply Changes**: the property is rewritten and the set's other properties are kept. Don't remove the whole set with **Bulk Remove Psets** to start again: that also deletes the properties you didn't bulk-edit, such as **Warranty**, and applying again doesn't bring them back. Before you save, check that an element you corrected still has its other values.

## Checkpoint

[`27-bulk.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/27-bulk.ifc): everything from Chapter 26 plus `KMU_Handover` with **CostGroup** and **Supplier** on all twelve external walls.

## Next

You've been checking data by eye: a colour here, a search there. [Chapter 28](28-ids-validation.md) writes the checks down as an IDS file and runs them automatically.

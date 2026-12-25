---
shots:
- id: 25-03
  file: ../images/25-03-false-versus-unset.png
  kind: ui
  status: manual
- id: 25-01
  file: ../images/25-01-pset-on-type.png
  kind: ui
  size: [1224, 1368]
  status: recipe
  checkpoint: 25-psets
  crop: [3228, 648, 3840, 1332]
  teardown: 'o = bpy.context.active_object

    bpy.ops.bim.disable_pset_editing(obj=o.name, obj_type="Object")'
  setup: |
    for o in bpy.data.objects:   # pset editing left open by an earlier shot
        if getattr(o, "PsetProperties", None) and o.PsetProperties.active_pset_id:
            bpy.ops.bim.disable_pset_editing(obj=o.name, obj_type="Object")
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E
    f = tool.Ifc.get()
    def typed(cls, name):
        t = next(t for t in f.by_type(cls + "Type") if t.Name == name)
        occ = sorted(E.get_types(t), key=lambda e: e.Name or "")
        return t, occ
    import ifcopenshell.util.element as E
    t, occ = typed("IfcWall", "EW-340")
    pset = E.get_pset(t, "Pset_WallCommon")
    o = tool.Ifc.get_object(t)
    C.select(o)
    C.restore_panels()
    C.tab("OBJECT")
    C.properties_width(610)
    bpy.ops.bim.enable_pset_editing(pset_id=pset["id"], obj=o.name, obj_type="Object")
    C.pscroll(-3000)
- id: 25-02
  file: ../images/25-02-inherited-pset.png
  kind: ui
  size: [1224, 910]
  status: recipe
  checkpoint: 25-psets
  crop: [3228, 935, 3840, 1390]
  setup: |
    for o in bpy.data.objects:   # pset editing left open by an earlier shot
        if getattr(o, "PsetProperties", None) and o.PsetProperties.active_pset_id:
            bpy.ops.bim.disable_pset_editing(obj=o.name, obj_type="Object")
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E
    f = tool.Ifc.get()
    walls = [w for w in f.by_type("IfcWall") if E.get_type(w) and E.get_type(w).Name == "EW-340"]
    own = lambda w: E.get_psets(w, should_inherit=False)
    w = next(w for w in walls if set(own(w)) == {"EPset_Parametric", "Qto_WallBaseQuantities"} and w.HasOpenings)
    C.select(tool.Ifc.get_object(w))
    C.restore_panels()
    C.tab("OBJECT")
    C.properties_width(610)
    C.pscroll(-3000)
- id: 25-04
  file: ../images/25-04-occurrence-override.png
  kind: ui
  size: [1224, 1394]
  status: recipe
  checkpoint: 25-psets
  crop: [3228, 935, 3840, 1632]
  setup: |
    for o in bpy.data.objects:   # pset editing left open by an earlier shot
        if getattr(o, "PsetProperties", None) and o.PsetProperties.active_pset_id:
            bpy.ops.bim.disable_pset_editing(obj=o.name, obj_type="Object")
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E
    f = tool.Ifc.get()
    walls = [w for w in f.by_type("IfcWall") if E.get_type(w) and E.get_type(w).Name == "EW-340"]
    own = lambda w: E.get_psets(w, should_inherit=False)
    w = next(w for w in walls if "Pset_WallCommon" in own(w))
    C.select(tool.Ifc.get_object(w))
    C.restore_panels()
    C.tab("OBJECT")
    C.properties_width(610)
    C.pscroll(-3000)
- id: 25-05
  file: ../images/25-05-custom-pset.png
  kind: ui
  size: [1224, 900]
  status: recipe
  checkpoint: 25-psets
  crop: [3228, 935, 3840, 1385]
  teardown: 'o = bpy.context.active_object

    bpy.ops.bim.disable_pset_editing(obj=o.name, obj_type="Object")'
  setup: |
    for o in bpy.data.objects:   # pset editing left open by an earlier shot
        if getattr(o, "PsetProperties", None) and o.PsetProperties.active_pset_id:
            bpy.ops.bim.disable_pset_editing(obj=o.name, obj_type="Object")
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E
    f = tool.Ifc.get()
    walls = [w for w in f.by_type("IfcWall") if E.get_type(w) and E.get_type(w).Name == "EW-340"]
    own = lambda w: E.get_psets(w, should_inherit=False)
    w = next(w for w in walls if "Pset_WallCommon" in own(w))
    o = tool.Ifc.get_object(w)
    C.select(o)
    C.restore_panels()
    C.tab("OBJECT")
    C.properties_width(610)
    bpy.ops.bim.enable_pset_editing(pset_id=own(w)["KMU_Handover"]["id"], obj=o.name, obj_type="Object")
    p = o.PsetProperties
    p.active_pset_has_template = False   # as before chapter 24 adds the template
    p.properties.remove(next(i for i, x in enumerate(p.properties) if x.name == "Warranty"))
    p.prop_name = "Warranty"
    p.prop_value = "5"
    C.pscroll(-3000)
- id: 25-06
  file: ../images/25-06-pset-from-template.png
  kind: ui
  size: [1224, 720]
  status: recipe
  checkpoint: 25-psets
  crop: [3228, 935, 3840, 1295]
  teardown: 'o = bpy.context.active_object

    bpy.ops.bim.disable_pset_editing(obj=o.name, obj_type="Object")'
  setup: |
    for o in bpy.data.objects:   # pset editing left open by an earlier shot
        if getattr(o, "PsetProperties", None) and o.PsetProperties.active_pset_id:
            bpy.ops.bim.disable_pset_editing(obj=o.name, obj_type="Object")
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E
    f = tool.Ifc.get()
    walls = [w for w in f.by_type("IfcWall") if E.get_type(w) and E.get_type(w).Name == "EW-340"]
    own = lambda w: E.get_psets(w, should_inherit=False)
    w = next(w for w in walls if "KMU_Handover" in own(w) and "Pset_WallCommon" not in own(w))
    o = tool.Ifc.get_object(w)
    C.select(o)
    C.restore_panels()
    C.tab("OBJECT")
    C.properties_width(610)
    bpy.ops.bim.enable_pset_editing(pset_id=own(w)["KMU_Handover"]["id"], obj=o.name, obj_type="Object")
    C.pscroll(-3000)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [30 · Property sets, templates and shared values](../../v1-5-part-04/030.md).

# 25. Property sets and templates

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

The reference building now has types, materials and colours, but ask it whether a wall is external or what fire rating it needs and it has no answer. Those facts live in property sets. In this chapter you'll fill in the standard sets on every type, override one value on a single wall, add a custom set for the office's own data, and turn that custom set into a template so it's entered the same way every time.

## Concepts

[Chapter 1](../../part-1-foundations/01-bim-and-ifc.md) introduced property sets: named groups of name–value pairs attached to an element. Three ideas matter when you start writing them yourself.

### Standard and custom sets

| | Standard | Custom |
| --- | --- | --- |
| Name starts with | `Pset_` (properties) or `Qto_` (quantities) | Anything else, for example `KMU_Handover` |
| Defined by | buildingSMART, as part of IFC | You, your office or your client |
| Bonsai knows the properties | Yes: it offers the right fields with the right data types | Only if you give it a template |

Always look for a standard property first. A receiving program knows to look for `Pset_WallCommon.FireRating`. Your own `KMU_Handover.FireRating` is invisible to it.

### Type properties and occurrence properties

A property set can belong to a type or to a single occurrence.

- **On the type**, it applies to every occurrence of that type. You enter it once and all twelve EW-340 walls have it.
- **On the occurrence**, it applies to that element only.

If both carry a set with the same name, the occurrence wins, property by property. A wall can inherit four properties from its type and override the fifth.

Put shared facts on types. Use occurrences for what's genuinely different about one element.

### Templates

A property set template (`IfcPropertySetTemplate`) describes a set: its name, the classes it applies to, and each property's name, description and data type. Bonsai ships templates for every standard `Pset_` and `Qto_` set. That's why choosing `Pset_WallCommon` gives you a tick box for **IsExternal** and a text box for **FireRating**. For a custom set you can write your own template, and Bonsai treats it just like a standard one.

## Add a standard set to a type

If you're starting here, open [`24-materials.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/24-materials.ifc).

1. Select any external wall and click **Select Type** in its **Type** sub-panel. The Properties editor now shows `IfcWallType/EW-340`.
2. Scroll down to **Property Sets**. In the drop-down choose `Pset_WallCommon` and click **+**.
3. The set opens for editing with every property the standard defines. Fill in:

    | Property | Value |
    | --- | --- |
    | **FireRating** | REI 90 |
    | **IsExternal** | ticked |
    | **LoadBearing** | ticked |
    | **Reference** | EW-340 |
    | **ThermalTransmittance** | 0.21 |

4. Click the **tick** at the top of the set to save it.

![Screenshot 25-01 · Pset_WallCommon on the EW-340 type, being edited](../images/25-01-pset-on-type.png){ width="610" }

The round button at the right of each property controls whether it has a value. Properties you leave untouched stay empty (null) and aren't written to the file, so the saved set only holds the five you filled in. Leave a property empty rather than guess. An empty value says "not known yet"; a wrong value says something false.

!!! note "FireRating is text"
    IFC doesn't define fire rating codes, so **FireRating** is free text. The reference project uses the European classification (REI 90 means 90 minutes of load-bearing capacity, integrity and insulation). Use whatever your local code uses, and write it the same way every time.

### Check an occurrence

Select one of the external walls. In its **Property Sets** sub-panel, `Pset_WallCommon` appears under **Inherited Type Properties**. Its **cross** is disabled: the set belongs to the type, so you can't remove it from one wall. To change it, change the type.

![Screenshot 25-02 · A wall occurrence: its own sets, then the set inherited from EW-340](../images/25-02-inherited-pset.png){ width="610" }

The sets above it, under **Occurrence Properties**, belong to the wall. `BBIM_Boolean` and `EPset_Parametric` are Bonsai's own bookkeeping, recording the wall's openings and how its geometry is generated. Leave them alone.

## Fill in the other types

Repeat for the other types. The reference project uses these values:

| Type | Property set | Values |
| --- | --- | --- |
| SL-220 | `Pset_SlabCommon` | Reference SL-220, LoadBearing ticked, IsExternal unticked, FireRating REI 90 |
| CO-300 | `Pset_ColumnCommon` | Reference CO-300, LoadBearing ticked, IsExternal unticked, FireRating R 90 |
| BE-300x500 | `Pset_BeamCommon` | Reference BE-300x500, LoadBearing ticked, IsExternal unticked, FireRating R 90 |
| D01 | `Pset_DoorCommon` | Reference D01, IsExternal ticked, FireRating EI 30, ThermalTransmittance 1.3 |
| W01, W02 | `Pset_WindowCommon` | Reference (W01 or W02), IsExternal ticked, ThermalTransmittance 1.1 |

!!! warning "Unticked isn't the same as false"
    For SL-220, CO-300 and BE-300x500, **IsExternal** must be stored as *false*, not left empty. An unticked box on its own may just be an empty property, which isn't written to the file at all. A receiving program, or an IDS check ([Chapter 28](../28-ids-validation.md)), treats those differently: *false* says "internal", empty says "not known".

    So click the round button at the right of **IsExternal** to give it a value (it fills in), and leave the box unticked. Save the set, then check one: save the IFC, reopen it, select the type and look at `Pset_SlabCommon`. **IsExternal** should be listed, unticked, with its round button filled. A property that was left empty isn't listed in the saved set at all.

    ![Screenshot 25-03 · Both boxes unticked after reopening: IsExternal holds False, Combustible holds nothing](../images/25-03-false-versus-unset.png){ width="752" }

The stair and railing types already have `Pset_StairFlightCommon` and `Pset_RailingCommon`, which Bonsai's tools created with them. Look at what they hold before adding values.

!!! tip "Units"
    **ThermalTransmittance** is the U-value, in W/(m²·K) in an SI project. Bonsai shows the number only. The unit comes from the project's units ([Chapter 9](../../part-2-project-setup/09-schemas-units-templates/index.md)), so a receiving program reads it correctly.

## Override a value on one occurrence

Say the fire engineer asks for REI 120 on one external wall, the one nearest the neighbouring building, instead of the type's REI 90. For this exercise the reference project uses the south wall of the ground floor, along grid A at Y = 0 (in the supplied files its GlobalId is `0KeXedU8rBXxmHtMKfZM9v`). The Outliner may show it as `EW-340.003`: the `.003` is the suffix Blender adds to tell objects of the same name apart, and it changes between sessions. In the IFC, all twelve external walls are named `EW-340`, so select the wall by where it is, not by that suffix.

1. Select that wall. In its **Property Sets** sub-panel, choose `Pset_WallCommon` and click **+**.
2. Fill in **FireRating** only: REI 120. Leave everything else empty.
3. Save.

The wall now shows `Pset_WallCommon` twice: its own copy under **Occurrence Properties**, with one value, and the type's under **Inherited Type Properties**, with five. Any program reading the wall gets REI 120 for **FireRating** and the type's values for the rest.

![Screenshot 25-04 · The south wall overrides FireRating and keeps the type's other values](../images/25-04-occurrence-override.png){ width="610" }

!!! warning "Only fill in what's different"
    If you fill in all five properties on the occurrence, they'll stay fixed even when someone later updates the type. Copy only the values that genuinely differ.

## Add a custom property set

The office wants handover data that no standard set covers: a cost group, a supplier and a warranty period. That's a custom set.

1. Select the same wall again. In the **Property Sets** drop-down choose **Custom Pset** and click **+**.
2. An empty set called `My_Data` opens for editing. Rename it `KMU_Handover` in the box in its header.
3. At the bottom of the set are a name box and a value box. Type **CostGroup** and **331**, then click **+** to add the property. Add **Supplier** with **TBC** and **Warranty** with **5** the same way.
4. Save.

![Screenshot 25-05 · Building KMU_Handover by hand: two properties added, Warranty about to be](../images/25-05-custom-pset.png){ width="610" }

Bonsai guesses each property's data type from what you type: whole numbers become integers, decimals become real numbers, `true` and `false` become booleans, and everything else becomes text. So **Warranty** is saved as an integer, which is reasonable, but so is **CostGroup**, though `331` is a code, not a quantity. The next wall someone does by hand may get `0331` as text, or `WarrantyYears` instead of `Warranty`. A template prevents both.

!!! tip "Name custom sets with a prefix"
    Start custom sets with a prefix that says who owns them, like the office's initials. Never start them with `Pset_`: that prefix is reserved for buildingSMART, and a validator will flag a `Pset_` set it doesn't recognise.

## Turn the custom set into a template

Typing property names by hand on every element invites `Warranty`, `warranty` and `WarrantyYears` in the same model. A template fixes the names and data types once.

1. Open *Project Overview › Project Setup › Property Set Templates*.
2. Click **+** next to the file drop-down to create a template file, and call it `kmu-psets`. Bonsai saves it in your user data folder: the **folder** icon opens it. Files there are available in every project you open on this computer.
3. The new file holds one template, `New_Pset`, already open for editing. Set:
    - **Name**: `KMU_Handover`
    - **Description**: Handover data required by the KMU office
    - **Template Type**: leave it at *Pset - IfcTypeObject - Override*
    - **Applicable Entity**: `IfcElement`
4. Under **Property Templates** there's one property, `NewProperty`. Click its **pencil**, set its name, description and measure type, and click its **tick**. Click **+** for each further property:

    | Name | Description | Measure type |
    | --- | --- | --- |
    | CostGroup | DIN 276 cost group | `IfcLabel` |
    | Supplier | Supplier or manufacturer | `IfcLabel` |
    | Warranty | Warranty period in years | `IfcCountMeasure` |

5. Click the **tick** next to the template's name to save it.

**Template Type** records where the set is meant to go: only on types (*Pset - IfcTypeObject*), on types but overridable on occurrences (*… - Override*, the default), only on occurrences (*Pset - IfcObject*), on performance history, or the matching *Qto* choices for a quantity set. **Applicable Entity** decides where the set is offered. `IfcElement` covers walls, slabs, doors and every other physical element, but not spaces. The template type matters too: with the default *… - Override*, a set is meant to be given to a type and overridden on occurrences, so Bonsai offers it on the elements' types as well. With the reference template, the drop-down offers `KMU_Handover` like this:

| Selected | Offered? |
| --- | --- |
| A wall (`IfcWall`) | Yes |
| A wall type (`IfcWallType`) | Yes |
| A space (`IfcSpace`) | No |
| A space type (`IfcSpaceType`) | No |

In this chapter you add the set to occurrences, the walls themselves, because that's where this project records them.

The reference template is in the repository as [`project/templates/kmu-psets.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/templates/kmu-psets.ifc). Copy it into the folder the **folder** icon opens to skip the steps above.

### Use the template

Select another external wall. Its **Property Sets** drop-down now lists `KMU_Handover` alongside the standard sets. Choose it, click **+**, and the set opens with its three properties already there, each with the right kind of field.

![Screenshot 25-06 · KMU_Handover added from the template: named fields, Warranty as a number](../images/25-06-pset-from-template.png){ width="610" }

Fill in 331, TBC and 5, and save. **CostGroup** is now text, whatever you type.

Now fix the first wall. Select it, note its three values, remove its hand-built `KMU_Handover` with the **cross** in the set's header, add it again from the template and fill in the same three values: 331, TBC and 5. Removing a set removes every value in it, so this is only safe on a set you've just made and can retype. Every `KMU_Handover` in the model now has the same names and data types, which is what [Chapter 28](../28-ids-validation.md) will check automatically.

!!! tip "Save an existing set as a template"
    A set with no template shows a **Save Pset As Template** icon in its header. Once a template file exists, that's a quicker way to start: it copies the set's properties into the file, and you only have to correct the data types.

### The Property Set Templates panel in full

*Project Overview › Project Setup › Property Set Templates* edits template files, not the open project. Its rows are:

| Control | What it does |
| --- | --- |
| File drop-down | Chooses the template file. Reads **No Pset Template Files** until you make one |
| **+** / **X** | Creates a new template file, or removes the chosen one |
| Folder | Opens the folder where your template files are kept |
| Template drop-down | Chooses a template in the file. Reads **No Pset Templates** when the file is empty |
| **+** | Adds a template, called `New_Pset`, with one property |
| Pencil | Edits the template's **Name**, **Description**, **Template Type** and **Applicable Entity** |
| **X** | Removes the template |
| Tick and cross (while editing) | Save or discard |

Below, each property template shows its name, description, measure type and kind. **+** beside **Property Templates** adds one; each row has a **pencil** to edit it and an **X** to remove it. While editing, the last drop-down sets the kind of property: *P_SINGLEVALUE* for one value, or *P_ENUMERATEDVALUE* for a choice from a list. A list gets **Add Enum** for each choice. Quantity templates offer the *Q_* kinds, such as *Q_LENGTH* and *Q_AREA*, and have no measure type.

Every change is written straight to the template file.

## The Property Sets panel in full

*Properties › Object Metadata › Property Sets* appears for every IFC object and type. Here is everything on it.

**The header.** The search box in the panel's header filters what's shown. Type part of a property name or value, and only matching properties are listed. *Quantity Sets* has its own box.

**The add row.** The drop-down lists, in this order:

- **Custom Pset**, for a set with no template.
- Once you've ticked dictionaries in the bSDD panel, **All Data Dictionaries** and one *bSDD:* entry for each ticked dictionary. Choosing one swaps the **+** for a bSDD property search, described in [Chapter 26](../26-classification-and-bsdd.md#add-properties-from-the-bsdd).
- Every standard set and template whose applicable classes include the selected element. Sets the element already has are left out.

**+** (**Add Pset**) opens the chosen set for editing. Nothing is written to the file until you save it.

**The sets.** They're listed under **Occurrence Properties** (or **Type Properties** when a type is selected), then **Inherited Type Properties** with a chain icon. Each set is a box whose header holds:

| Control | What it does |
| --- | --- |
| Triangle | Folds or unfolds the set |
| Set name | The name. While editing, it's a text box, so you can rename the set |
| Number (shared sets only) | Shows how many elements share this set. Click it (**Unshare Pset**) to give the selected elements their own copies |
| Pencil | Starts editing the set |
| Template icon and magnifier | Shown when the set has a template. The magnifier opens that template in *Property Set Templates* |
| **Save Pset As Template** | Shown instead when the set has no template. Copies the set into the active template file |
| **X** | Removes the set. Greyed out for inherited sets |
| Tick and cross (while editing) | Save or discard the changes |

When a set isn't being edited, each row shows a property and its value, with its unit if it has one. Empty properties are hidden; untick **Hide Empty Properties** in Bonsai's add-on preferences to show them. Click a value to select every element with the same value, or ++shift++-click it to remove them from the selection. ++ctrl++-click a number to also show the **Sum** of that property over the selection. A set with nothing to show reads **No Properties**.

While a set is being edited, each property row has:

- the value field: a tick box, number, text box or drop-down, depending on its data type,
- for a measured value such as a length or a U-value, a small unit drop-down,
- for a file link (URI), a **folder** button to pick the file,
- the round **null** button. Filled means the property has a value; empty means it's left out of the file,
- the **copy** button (**Copy Property To Selection**), which writes this value to every other selected element.

An enumerated property, one whose value comes from a fixed list, shows a grid of tick boxes instead of a field.

For a set without a template, a name box, a value box and **+** (**Add Proposed Prop**) at the bottom add new properties. The data type is guessed from the value: a whole number becomes an integer, a decimal a real number, `true` or `false` a boolean, `null` or nothing an empty property, and anything else text.

`EPset_Parametric` and Bonsai's other parametric sets show a red warning when you edit them. Change those values in the tool that made the element instead, such as the stair or railing settings.

**Property sets elsewhere.** The same set boxes appear wherever IFC allows property sets:

| Panel | Where | For |
| --- | --- | --- |
| **Material Property Sets** | Under *Materials*, while a material is being edited | A material ([Chapter 24](../24-materials-layers-profiles.md)) |
| **Material Set Item Property Sets** | Under *Object Materials* | One layer, profile or constituent while it's being edited. Otherwise it reads **No Material Set Item Edited.** |
| **Profile Property Sets** | Under *Profiles* | A profile |
| **Group Property Sets** and **Group Quantity Sets** | Under *Groups* | A group |
| **Zone Property Sets** | Under *Zones* | A zone ([Chapter 21](../../part-3-building-elements/21-spaces-and-zones/index.md)) |
| **Resource Property Sets** and **Resource Quantity Sets** | Under *Resources* | A construction resource |
| **Work Schedule Property Sets** and **Task Quantity Sets** | Under *Work Schedules* | A schedule or a task |

The two material panels don't appear in IFC2X3 projects. The quantity panels in that list don't offer standard `Qto_` sets. Type a name for the new set and click **+**.

## Other ways to fill in properties

- **Copy to selected.** While editing a set, the **copy** icon at the right of a property copies that property's value to every other selected element. Select several walls, make the active one editable, and click it.
- **Shared sets.** When one set is reused by several elements, a number appears in its header. Click it to give the active element its own copy before you edit it.
- **Bulk editing.** For more than a handful of elements, use the **Bulk Property Editor**, covered in [Chapter 27](../27-bulk-editing.md).

## Quantity sets

`Qto_` sets work the same way, but you'll rarely type into them. They hold measured quantities, such as a wall's length, side area and volume, and [Chapter 21](../../part-3-building-elements/21-spaces-and-zones/index.md) showed how **Perform Quantity Take-off** fills them from the geometry. Re-run it after geometry changes, because quantities don't update themselves.

The *Quantity Sets* panel sits just below *Property Sets*. It has the same search box, add row and set boxes, with sets listed under **Occurrence Quantities**, **Type Quantities** and **Inherited Type Quantities**. At its foot are three controls:

- a drop-down for the rule set, such as *IFC4 Base Quantities - Blender* (measured from the Blender mesh) or *IFC4 Base Quantities - IfcOpenShell* (measured from the IFC geometry),
- a round toggle, **Fallback To Other Calculators**, which tries the other calculator when the chosen one can't measure something,
- **Perform Quantity Take-off**, which measures the selected elements.

[Chapter 34](../../part-6-model-to-site/34-quantity-takeoff.md) covers these in depth.

## Common problems

**The property set I want isn't in the drop-down.**
: Bonsai only lists the standard sets whose applicable classes include the selected element. `Pset_WallCommon` won't appear for a slab. Check you've selected the right element, or the type rather than the occurrence.

**My custom template doesn't appear.**
: Check that the template was saved and that its **Applicable Entity** covers the selected element. `IfcElement` covers occurrences, not types; to offer a set on types as well, use a type class such as `IfcWallType`.

**I edited a value but it reverted.**
: Edits only reach the file when you click the **tick**. Clicking the **cross** throws them away.

**An inherited set can't be removed from a wall.**
: That's by design: it belongs to the type. Click **Select Type** and edit or remove it there, or add the same set to the wall to override individual values.

## Checkpoint

[`25-psets.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/25-psets.ifc): everything from Chapter 24 plus standard property sets on every wall, slab, column, beam, door and window type; the REI 120 override on the south ground-floor wall; and `KMU_Handover`, from the template, on two walls. The template file is [`project/templates/kmu-psets.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/templates/kmu-psets.ifc).

## Next

[25.1 Groups](1-groups.md) gathers elements into named sets of your own. Then [Chapter 26](../26-classification-and-bsdd.md) adds classification codes, and shows how the buildingSMART Data Dictionary can supply property definitions for you.

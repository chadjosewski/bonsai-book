---
shots:
- id: 23-01
  file: images/23-01-type-panel.png
  kind: ui
  size: [1225, 570]
  status: recipe
  checkpoint: 23-types
  crop: [3228, 452, 3840, 737]
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    import ifcopenshell.util.element as E
    t = next(t for t in tool.Ifc.get().by_type("IfcWallType") if t.Name == "EW-340")
    C.select(tool.Ifc.get_object(sorted(E.get_types(t), key=lambda e: e.GlobalId)[0]))
    C.restore_panels()
    C.tab("OBJECT")
    C.properties_width(610)
    C.pscroll(-3000)
- id: 23-02
  file: images/23-02-type-object.png
  kind: ui
  size: [1225, 740]
  status: recipe
  checkpoint: 23-types
  crop: [3228, 198, 3840, 568]
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    t = next(t for t in tool.Ifc.get().by_type("IfcWallType") if t.Name == "EW-340")
    C.select(tool.Ifc.get_object(t))
    C.restore_panels()
    C.tab("OBJECT")
    C.properties_width(610)
    C.pscroll(-3000)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [14 · Libraries, reusable types and occurrences](../v1-5-part-02/014.md) · [29 · Auditing types, occurrences and material assignments](../v1-5-part-04/029.md).

# 23. Types and occurrences

--8<-- "tested-on.md"

WAL200 is a recipe for a wall. It has a thickness, but no length, position or storey. You can check it in the **Wall Tool** under **Launch Type Manager** without drawing anything. Leave the type as it is.

## A type and its occurrences

### Who holds what

| Information | On the type | On each occurrence |
| --- | --- | --- |
| Name, description, predefined type | The type's own | The occurrence's own |
| Materials | The material set (layers, profiles) | How the set sits: the *usage* (direction, offset, cardinal point) |
| Shape | Fixed shapes (furniture, equipment), or the parameters for parametric ones (`BBIM_Door`, `BBIM_Stair`) | Its own shape for layered and profiled elements: length, height, outline |
| Properties | Property sets every occurrence shares | Property sets that differ from one occurrence to the next |
| Placement, container | — | Always on the occurrence |

### Inheritance and overrides

An occurrence inherits the type's property sets. If the occurrence has a property set with the same name, its values win for the properties it sets, and the rest still come from the type. That's IFC's rule, and Bonsai follows it.

The practical rule for modelling: put information on the type unless it really differs between occurrences. A fire rating that's the same for every wall of a type belongs on the type. A wall's position in a fire compartment boundary, which varies, belongs on the occurrence.

Keep `13-libraries.ifc` open for the [layer diagram](24-materials-layers-profiles.md#read-a-section-before-you-draw). You’ll draw the first wall in [Chapter 14](../part-3-building-elements/14-walls/index.md) and return to [the twelve-wall audit](#audit-the-completed-walls) when the building is complete.

## Audit the completed walls

Continue with your completed KMU building. If you start here, open [`22-custom-elements.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/22-custom-elements.ifc). Use **Save IFC Project As** to work in `23-types.ifc`. Check for four exterior walls on each of Ground Floor, Level 1 and Level 2. If the only wall type is WAL200 and the plan is empty, you’re still at the library checkpoint.

### The Type panel

Select any wall and open *Properties › Object Information*. The **Type** sub-panel shows the wall's type, **IfcWallType/EW-340**, with five buttons:

| Button | Does |
| --- | --- |
| **Select Type** (frame icon) | Selects the type itself, so you can edit it directly |
| **Select Similar Type** (arrow) | Selects every occurrence of the same type |
| **Duplicate Type** | Copies the type, and with it the material set |
| **Edit** (pencil) | Changes the occurrence to a different type |
| **Unassign** (×) | Removes the type, leaving an untyped element |

Below it, **Type Attributes** shows the type's own attributes, with the same controls as **Object Attributes** ([Chapter 7](../part-1-foundations/07-exploring-a-model/index.md#attributes)). Click **Edit** there to change them without selecting the type. That's how to fix the door type's `OperationType` from [Chapter 18](../part-3-building-elements/18-openings-doors-windows.md#check-the-types-attributes).

![Screenshot 23-01 · The Type sub-panel of a wall](images/23-01-type-panel.png){ width="612" }

### Select the type itself

Click **Select Type**. The Properties editor now shows the type, `IfcWallType[NOTDEFINED]`, and its **Type** sub-panel shows **12 Typed Objects**, with three buttons: select all its occurrences, duplicate it, and **Auto Rename Occurrences**.

![Screenshot 23-02 · The EW-340 type selected, with 12 typed objects](images/23-02-type-object.png){ width="612" }

Types live in the Outliner's `IfcTypeProduct` collection, which is hidden in the Viewport. Selecting one with **Select Type** works even so.

### Test one change without altering the building

1. Use **Save IFC Project As** to make `wall-test.ifc`. Record the **GlobalId**, storey and type of two neighbouring walls. Under *Geometry and Materials › Object Materials*, check that both inherit the four layers of EW-340.
2. Select only the first wall. In **Type**, click **Duplicate Type**. Change the proposed name to `EW-test` in the dialog. Leave **Assign 1 Selected Object(s) to New Type** checked and confirm. Reselect the wall and check its type. One wall should use EW-test and the other eleven should still use EW-340. If the count differs, close the trial and start again from `23-types.ifc`.
3. On the copy, change the mineral wool from 140 to 160 mm and confirm both edits as you did in [the wall lesson](../part-3-building-elements/14-walls/index.md#give-the-type-its-real-layers). The copy should total 360 mm and its neighbour 340 mm. If both change, check whether you edited a shared set. The two wall GlobalIds should be unchanged.
4. Close the trial and reopen `23-types.ifc`. Select one wall and use **Select Similar Type**. All twelve should still share EW-340. Do the cleanup in this file.

## Give the occurrences useful names

Every wall in the model is called *Wall*, every window *Window*. Those names show up in schedules, in clash reports and in other people's software, and they tell nobody anything. A common convention is to name occurrences after their type.

1. Open **Edit › Preferences › Add-ons**, expand **Bonsai**, and set **Occurrence Name Style** to **By Type**. The other options are **By Class** (the default) and **Custom**.
2. Select a wall, click **Select Type** in its **Type** sub-panel, and click **Auto Rename Occurrences** (the italic *I* icon).
3. Repeat for each type that has occurrences: SL-220, CO-300, BE-300x500, D01, W01, W02, ST01, RL01, FL-80 and RF-260.

All twelve walls are now called *EW-340*, the windows *W01* or *W02*, and so on. New elements will be named the same way from now on.

!!! note "Names aren't IDs"
    Twelve walls with the same name is fine. IFC identifies elements by their **GlobalId**, which is unique. **Name** is for people. If your project needs unique marks (D-001, D-002, and so on), add them as a property or in the **Tag** attribute, and schedule from that.

## Purge unused types

The project still holds the types it was built from but no longer uses: WAL200, FLR200, C1, B1, DT01 and WT01. Unused types clutter every type list and get exported to everyone who receives the model.

1. Activate any element tool, such as the **Wall Tool**, and click **Launch Type Manager**.
2. Click the **gear** at the top right of the Type Manager (not the gear on a card) and choose **Purge Unused Types**.

Bonsai reports *6 unused types were purged*.

Open *Quality and Coordination › Quality Control › Purge Data*. For **Material**, run **Purge Unused** to clear the discarded sets and their unused `Unknown` placeholder. Then run **Purge Unused** for **Style**. Stop if a material you need still refers to a style you planned to remove. Leave the ten construction materials in place.

### The Purge Data panel

The Type Manager's gear only purges types. *Quality and Coordination › Quality Control › Purge Data* has the full set:

| Button | What it does |
| --- | --- |
| **Purge Unused Profiles** | Deletes named profiles nothing uses |
| **Purge Unused Types** | The same as the Type Manager's gear |
| **Purge Unused Openings in Selected Objects** | Deletes openings that no longer cut the selected element, for example after the element moved away from them |
| **Purge Unused** and **Merge Identical**, for Material, Style, Organization, Application, Person, and Person and organization | **Purge Unused** deletes ones nothing uses. **Merge Identical** combines ones whose attributes all match. ++shift++-click merges by name only, including copies called *name.001*, *name.002* and so on |
| **Purge Unused Representations** | Deletes shapes no element uses |
| Class field, **Purge Orphaned** | Deletes elements of that class that nothing refers to. With the field empty, it purges a safe list of classes. ++alt++-click also saves what was removed to a file first. Use it very carefully |
| Info icon (**Print Unused Elements Stats**) | Lists every unused element in the system console, without deleting anything. Run it before **Purge Orphaned** |

!!! warning "Keep a checkpoint before purging"
    Purged types are deleted from the file. If another project or a library depends on one, append it again from the library. Purge before you share a model, not in the middle of designing.

## Change an occurrence's type

To change an element's type, for example to swap one window for another:

1. Select the element and click **Edit** (pencil) in its **Type** sub-panel.
2. Choose the new type from the list.
3. Click the **tick**.

Layered and profiled elements get their material set from the new type. Check the element afterwards: if the new type has a different thickness, joins and openings may need to be regenerated (++shift+g++ with the element selected and its tool active).

## Common problems

**Auto Rename Occurrences isn't there.**
: It's on the *type's* panel. Click **Select Type** first.

**The names changed back to *Wall*.**
: **Occurrence Name Style** is still **By Class**. Change the preference before renaming.

**A type I need was purged.**
: Reopen the pre-purge copy or append the type again from its library.

## Checkpoint

[`23-types.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/23-types.ifc): everything from Chapter 22, with occurrences named after their types, and the unused types, materials and styles purged.

Save and reopen `23-types.ifc`. Confirm twelve `EW-340` walls, eleven used element types, ten materials and no surface styles. Keep that checkpoint intact. The next exercise adds colour and physical properties.

## Next

[Chapter 24](24-materials-layers-profiles.md) gives the materials colours and physical properties.

---
shots:
- id: 52-01
  file: images/52-01-fire-door-psets.png
  checkpoint: ARC-12-psets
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
    C.open_panels(["BIM_PT_tab_object_metadata"], ["BIM_PT_tab_object_metadata", "BIM_PT_object_psets"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_object_psets"])
    C.pscroll(-3000)
  project: harbour
  kind: ui
  status: recipe
- id: 52-02
  file: images/52-02-office-space-psets.png
  checkpoint: ARC-12-psets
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
    C.select(tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type("IfcSpace") if e.Name == "01.03")))
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_tab_object_metadata"], ["BIM_PT_tab_object_metadata", "BIM_PT_object_psets"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_object_psets"])
    C.pscroll(-3000)
  project: harbour
  kind: ui
  status: recipe
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [66 · Enumerations, lists, tables and complex properties](../v1-5-part-08/066.md).

# 52. Advanced property sets: enumerations, lists, tables, complex properties

--8<-- "tested-on.md"

[Chapter 25](../part-4-data/25-property-sets/index.md) gave every property one value: a label, a number, a yes or no. Real data isn't always that shape. A door's security class is one of four fixed choices; its hardware is a list; a window's sound insulation is a curve over frequency; an office's temperature is a range; a fire door's requirements belong together. IFC has a kind of property for each. In this chapter you'll make KMU's property set templates, use the kinds Bonsai's panels support, and write the others with a few lines of IfcOpenShell. By the end you'll have the checkpoint `ARC-12-psets.ifc`.

## Concepts

### Seven kinds of property

| Kind | IFC entity | Holds | KMU uses it for |
| --- | --- | --- | --- |
| Single value | `IfcPropertySingleValue` | One value | `KMU_Door.HardwareSet`: `HS-D-100-210` |
| Enumerated | `IfcPropertyEnumeratedValue` | One or more values from a fixed list | `KMU_Door.SecurityClass`: `RC2`, from `NONE`, `RC1N`, `RC2`, `RC3` |
| List | `IfcPropertyListValue` | An ordered list of values of one type | `KMU_Door.HardwareItems`: lever handle, mortice lock, door closer… |
| Table | `IfcPropertyTableValue` | Pairs of values: a defining value and a defined one | `KMU_Window.SoundReduction`: dB at each frequency |
| Bounded | `IfcPropertyBoundedValue` | An upper and a lower bound, and optionally a set point | `KMU_Space.OperativeTemperature`: 20 to 26 °C, set to 22 |
| Reference | `IfcPropertyReferenceValue` | A link to another IFC object: a person, a material, a document | Not used here |
| Complex | `IfcComplexProperty` | A named group of properties inside a set | `KMU_Door.FireProtection`: rating, self-closing, smoke-tight |

Use the simplest kind that holds the data. An enumeration stops typing errors; a list keeps order; a table keeps pairs together. A complex property is for values that only make sense together, such as the three parts of a fire door's requirement, which are checked as one.

### What Bonsai's panels can do

Bonsai 0.9's **Property Sets** panel edits single and enumerated values, and the **Property Set Templates** panel defines them. The other kinds are read and kept, so they survive editing and saving, but you create and change them by script or with another tool. That's not a gap you'll hit often: most project data is single values, and the rest is usually set once, from a template or a schedule, by whoever owns the data.

### Templates set the kind

A template (`IfcPropertySetTemplate`) names a set's properties and gives each a kind and a measure type. An enumerated property's template also holds its list of allowed values, as an `IfcPropertyEnumeration`. When you add a set from a template, Bonsai makes each property the right kind, and an enumeration becomes a drop-down.

KMU's templates are in the standard's repository as `psets/KMU-psets.ifc` ([Chapter 50](50-office-standard.md#the-standard-is-more-than-a-document)).

### Type, occurrence and override

A set can sit on a type, on an occurrence, or on both. The template's **Template Type** says which is allowed:

| Template Type in Bonsai | IFC name | The set goes on |
| --- | --- | --- |
| *Pset - IfcTypeObject* | `PSET_TYPEDRIVENONLY` | Types only. Every occurrence shows the type's values and can't change them |
| *Pset - IfcTypeObject - Override* | `PSET_TYPEDRIVENOVERRIDE` | Types, and an occurrence may carry the same set to override some values |
| *Pset - IfcObject* | `PSET_OCCURRENCEDRIVEN` | Occurrences only: values that differ from one element to the next |
| *Not defined* | `NOTDEFINED` | Anything the **Applicable Entity** allows |

When both a type and its occurrence carry a set of the same name, the occurrence wins property by property, and the rest still comes from the type. A west core door in this chapter's checkpoint has `Pset_DoorCommon` on its type, with **IsExternal** `False`, and on itself, with **FireRating** `T30-RS`. Read together, the door has both: `{'IsExternal': False, 'FireRating': 'T30-RS'}`. The **Property Sets** panel shows the two separately, under *Occurrence Properties* and *Inherited Type Properties* (the screenshot under [Read them back](#read-them-back)).

That's why KMU's standard says "values on the type, unless they differ per occurrence": a value on the type is said once, and can't disagree with itself. `KMU_Door` is *Override* because a door's hardware occasionally differs from its type's, and `KMU_Space` is *IfcObject* because every space has its own tenant.

### Units

A value's unit comes from its measure type and the project's units. A temperature written as `IfcThermodynamicTemperatureMeasure` is in kelvin unless the project says otherwise, so 22 would be −251 °C. The project had only lengths, areas and volumes until now. Add degrees Celsius before you write temperatures: *Project Overview › Geometry › Units*, **+**, `THERMODYNAMICTEMPERATUREUNIT`, `DEGREE_CELSIUS`.

## Make the templates

1. In *Project Setup › Property Set Templates*, click **+** beside the file drop-down and name the file `KMU-psets`. Save a copy in the standard's `psets` folder too, so the office shares it.
2. Rename the first template `KMU_Door`, with **Template Type** *Pset - IfcTypeObject - Override* and **Applicable Entity** `IfcDoor,IfcDoorType`.
3. Edit its property: **Name** `SecurityClass`, **Description** "Burglar resistance to DIN EN 1627", **Measure Type** `IfcLabel`, and kind *P_ENUMERATEDVALUE*. Click **Add Enum** four times and type `NONE`, `RC1N`, `RC2` and `RC3`. Save.
4. Add a second property, `HardwareSet`, *P_SINGLEVALUE*, `IfcLabel`.
5. Add two more templates the same way:

| Template | Applicable Entity | Properties |
| --- | --- | --- |
| `KMU_Window` | `IfcWindow,IfcWindowType` | `SoundReductionIndex`, *P_SINGLEVALUE*, `IfcReal`: the weighted Rw in dB |
| `KMU_Space` | `IfcSpace` (template type *Pset - IfcObject*) | `Tenancy`, *P_SINGLEVALUE*, `IfcLabel` |

The list, the table, the bounded value and the complex property aren't in the templates: Bonsai's template editor defines only single and enumerated values. The script below adds them to the sets.

## Use the templates in the panels

If you're starting here, open `ARC-11-library.ifc`.

1. Select the door type `D-100-210` (in the Outliner's **IfcTypeProduct**). In *Property Sets*, choose `KMU_Door` and click **+**.
2. **SecurityClass** is a drop-down: choose `NONE`. Type `HS-D-100-210` in **HardwareSet**. Save.
3. Repeat for the other active door types. Leave the outgoing `D-EX-360-315` timber pair out of the hardware order.

| Type | SecurityClass | HardwareSet |
| --- | --- | --- |
| `D-135-230`, service door | `RC2` | `HS-D-135-230` |
| `D-129-230`, entrance door | `RC2` | `HS-D-129-230` |
| `D-135-250`, balcony door | `NONE` | `HS-D-135-250` |
| `DP-100-210`, door in a partition | `NONE` | `HS-DP-100-210` |
| `D-360-315`, street and quay entrances | `NONE` | `HS-D-360-315` |
| `D-220-260`, glazed bridge pair | `NONE` | `HS-D-220-260` |

4. Select `W-135-240`, the apartments' French window type, add `KMU_Window` and set **SoundReductionIndex** to `40`.
5. Add `KMU_Space` with its **Tenancy** to the ten office spaces, the ones whose long name starts with *Office*: the lobby on the ground floor, and the lobby, west and east offices on Levels 1 to 3. Use the space's own long name, such as `Office west`, for now; the letting agent replaces it with tenants' names later.

![Office 01.03's KMU_Space: the placeholder tenancy, and the bounded temperature that the panel can only show as text](images/52-02-office-space-psets.png)

## The Property Sets panel in full

*Object Information › Property Sets* shows every set on the selected element and, for an occurrence, every set inherited from its type.

**The top row.** A drop-down of set names you can add, with a search box: the templates in the project whose **Applicable Entity** fits the element's class, IFC's own `Pset_` sets for it, **Custom Pset**, a set with a name you type, and, when a bSDD dictionary is chosen ([Chapter 26](../part-4-data/26-classification-and-bsdd.md)), the dictionary's properties. **+** adds the chosen set, empty or with its template's properties. The search field to the right filters the sets shown below by name, for elements with many.

**Each set's header.** From left to right:

| Icon | What it does |
| --- | --- |
| Triangle | Folds the set |
| Name | The set's name. While editing, a field to rename it |
| Number, if shown | The set is shared: one set entity used by that many elements, usually because it was copied that way. Editing it changes all of them. Click the number to give the selected elements their own copies (**Unshare Pset**) |
| Pencil | Edits the set |
| Template icon and magnifier | The set has a template; the magnifier opens it in *Property Set Templates* |
| Template icon alone (no magnifier) | The set has no template. Click it to make one from this set (**Save Pset As Template**): a quick way to turn a custom set that works into an office standard |
| Cross | Removes the set. Greyed out on inherited sets: remove those from the type |

**Reading.** As in Object Attributes, each value is a button that selects every element with the same value, and Ctrl-click on a number shows the sum over the selection. Empty properties are hidden: switch off **Hide Empty Properties** in Bonsai's add-on preferences to see them.

**Editing.** Single values are fields. An enumeration is a grid of tick boxes, one per allowed value, because IFC allows more than one. Each property has the same unset (radio) and copy-to-selection buttons as Object Attributes. A custom set without a template has an extra row at the bottom: type a name and a value and click **+** to add a property. The value decides its kind: a whole or decimal number makes a number, `true` or `false` a yes/no, empty or `null` an empty value, anything else text. Lists, tables, bounded values and complex properties show as text and can't be edited here.

Sets whose names start `BBIM_`, such as `BBIM_Door`, hold Bonsai's own parametric data. Editing one shows a red warning, and should: change a door's size in its parametric panel ([Chapter 18](../part-3-building-elements/18-openings-doors-windows.md)), which rewrites the set and rebuilds the geometry together.

## Add the other kinds by script

Open the *Python Console* (++shift+f4++) and run:

```python
import bonsai.tool as tool
import ifcopenshell.util.element as U

model = tool.Ifc.get()
door_types = {t.Name: t for t in model.by_type("IfcDoorType")}
hardware = {
    "D-135-230": ["Lever handle", "Panic bar", "Mortice lock", "Door closer"],
    "D-129-230": ["Pull handle", "Mortice lock", "Door closer", "Electric strike"],
    "D-100-210": ["Lever handle", "Mortice lock", "Door closer", "Hold-open magnet"],
    "DP-100-210": ["Lever handle", "Latch"],
    "D-135-250": ["Lever handle", "Espagnolette lock", "Door stay"],
    "D-360-315": ["Pull handle pair", "Door closer", "Door coordinator"],
    "D-220-260": ["Pull handle", "Door closer", "Hold-open magnet", "Door coordinator"],
}
for name, items in hardware.items():
    pset = model.by_id(U.get_pset(door_types[name], "KMU_Door")["id"])
    extra = [model.createIfcPropertyListValue(
        "HardwareItems", "What the hardware set holds", [model.createIfcLabel(i) for i in items], None)]
    if name in ("D-100-210", "D-220-260"):
        extra.append(model.createIfcComplexProperty("FireProtection", "The fire door's requirements, together",
            "FireDoor", [
                model.createIfcPropertySingleValue("Rating", None, model.createIfcLabel("T30-RS"), None),
                model.createIfcPropertySingleValue("SelfClosing", None, model.createIfcBoolean(True), None),
                model.createIfcPropertySingleValue("SmokeTight", None, model.createIfcBoolean(True), None)]))
    pset.HasProperties = list(pset.HasProperties) + extra

french = next(t for t in model.by_type("IfcWindowType") if t.Name == "W-135-240")
pset = model.by_id(U.get_pset(french, "KMU_Window")["id"])
pset.HasProperties = list(pset.HasProperties) + [model.createIfcPropertyTableValue(
    "SoundReduction", "Sound reduction R by third-octave band centre",
    [model.createIfcFrequencyMeasure(f) for f in (125, 250, 500, 1000, 2000, 4000)],
    [model.createIfcReal(r) for r in (26, 31, 37, 41, 43, 45)], None, None, None, "LINEAR")]

for space in model.by_type("IfcSpace"):
    if (space.LongName or "").startswith("Office"):
        pset = model.by_id(U.get_pset(space, "KMU_Space")["id"])
        t = model.createIfcThermodynamicTemperatureMeasure
        pset.HasProperties = list(pset.HasProperties) + [model.createIfcPropertyBoundedValue(
            "OperativeTemperature", "The range the services keep the space in", t(26.0), t(20.0), None, t(22.0))]
```

Each new property is created as an entity and added to the set's **HasProperties**. Save the model.

!!! warning "Add degrees Celsius first"
    Add the `DEGREE_CELSIUS` unit (above) before the last block, or the temperatures will be read as kelvin.

## Read them back

The panels show the new properties, read-only where they can't edit them. To read them in full, use the same utility the script used:

```python
U.get_pset(door_types["D-100-210"], "KMU_Door")
```

returns the set as a dictionary: `SecurityClass` as `['NONE']` (an enumeration can hold several values, so it's a list), `HardwareItems` as a list, and `FireProtection` as a nested dictionary with its three properties. A schedule ([Chapter 64](../part-9-documentation-at-scale/64-schedules-that-round-trip.md)) or an IDS check ([Chapter 55](55-ids-for-an-eir.md)) reads them the same way.

![A core door in ARC-12: KMU_Door inherited from its type, with the list and complex properties shown as text, and the FireRating someone typed on the occurrence](images/52-01-fire-door-psets.png)

## Change them later

Data changes: a hardware set gains a door stop, a tenant asks for 21 °C. IfcOpenShell's `pset.edit_pset`, which Bonsai's panel uses, handles single and enumerated values, and removes a property you set to `None`. It can't change the other kinds yet: give it a list for a list property and it stops with `NotImplementedError: Updating 'IfcPropertyListValue' properties is not supported yet`. Change those directly on the property. In the Python Console, with the variables from the script above:

```python
import ifcopenshell.api.pset as PS

kmu_door = model.by_id(U.get_pset(door_types["DP-100-210"], "KMU_Door")["id"])
props = {p.Name: p for p in kmu_door.HasProperties}

# A list: replace its values
props["HardwareItems"].ListValues = [model.createIfcLabel(i) for i in ("Lever handle", "Latch", "Door stop")]

# An enumeration: through edit_pset, as a list, even for one value
PS.edit_pset(model, pset=kmu_door, properties={"SecurityClass": ["RC2"]})

# A single value: through edit_pset; None removes the property
PS.edit_pset(model, pset=kmu_door, properties={"HardwareSet": "HS-DP-100-210B"})

# A bounded value: its set point, on one office
office = next(s for s in model.by_type("IfcSpace") if s.Name == "01.03")
kmu_space = model.by_id(U.get_pset(office, "KMU_Space")["id"])
temp = next(p for p in kmu_space.HasProperties if p.Name == "OperativeTemperature")
temp.SetPointValue = model.createIfcThermodynamicTemperatureMeasure(21.0)
```

Two things trip people up. An enumerated value must be one of the template's allowed values, and must be passed as a list: `"RC2"` on its own fails with *not a valid value for enum property*, `["RC2"]` works. And a set may be shared by several elements (the number in its header): changing it changes them all, so unshare it first if only one should change.

A table is easiest to read as a dictionary of its pairs:

```python
french = next(t for t in model.by_type("IfcWindowType") if t.Name == "W-135-240")
table = next(p for p in model.by_id(U.get_pset(french, "KMU_Window")["id"]).HasProperties if p.Name == "SoundReduction")
dict(zip([v.wrappedValue for v in table.DefiningValues], [v.wrappedValue for v in table.DefinedValues]))
# {125.0: 26.0, 250.0: 31.0, 500.0: 37.0, 1000.0: 41.0, 2000.0: 43.0, 4000.0: 45.0}
```

These are changes for your own model, to try them; [Check your model](#check-your-model) below expects the values the first script wrote, so undo them (++ctrl+z++) or reopen the checkpoint before you go on.

## A shortcut someone took

One more change, to set up [Chapter 55](55-ids-for-an-eir.md). The core doors are fire doors, and the fire engineer asked for their rating in `Pset_DoorCommon.FireRating`. A colleague in a hurry typed it on the doors themselves rather than on their type, and only did the west core before moving on. Do the same, so your model matches the checkpoint: select the five doors in the west core (their names start *West core door*), add `Pset_DoorCommon` to them all, and set **FireRating** to `T30-RS`. Leave the eight doors in the east core without one.

Nothing in Bonsai complains. That's the point: a missing value is invisible until something checks for it.

## Check your model

| Check | Expected |
| --- | --- |
| Templates | `KMU-psets.ifc` with `KMU_Door` (SecurityClass enumerated, HardwareSet), `KMU_Window`, `KMU_Space` |
| Door types | All six active types with `KMU_Door`: an enumerated SecurityClass, a HardwareSet, a HardwareItems list; `D-100-210` and `D-220-260` also FireProtection |
| `W-135-240` | `KMU_Window` with SoundReductionIndex 40 and the SoundReduction table of six pairs |
| Office spaces | 10 with `KMU_Space`: Tenancy and OperativeTemperature 20 to 26, set point 22 |
| Units | Degrees Celsius in the project's units |
| Core doors | `Pset_DoorCommon.FireRating` `T30-RS` on the 5 west core doors only |

## Common problems

**`NotImplementedError: Updating 'IfcPropertyListValue' properties is not supported yet`.**
: `edit_pset` can't change lists, tables, bounded or complex values. Assign to the property's attribute directly, as in [Change them later](#change-them-later).

**`Value "RC2" is not a valid value for enum property`.**
: Pass enumerated values as a list, `["RC2"]`, and only values the template allows.

**Changing one door's set changed twenty doors.**
: The set was shared: its header shows how many elements use it. Undo, click the number to give the door its own copy, and change that.

**The enumeration shows as a text field.**
: The set wasn't added from the template, or the template's property isn't *P_ENUMERATEDVALUE*. Remove the set and add it again from the template.

**`TypeError` creating a list value.**
: Every item needs to be an IFC value, such as `model.createIfcLabel("Latch")`, not a plain string.

**The temperature reads 295 in another tool.**
: The tool converted from kelvin. Check the project's temperature unit is `DEGREE_CELSIUS`.

**Editing the set in the panel removed the script's properties.**
: It shouldn't: Bonsai keeps properties it can't edit. If it happened, report it upstream with the file, and add them again from the script.

## Checkpoint

`ARC-12-psets.ifc`: the office's property sets on the door and window types and the office spaces, with an enumeration, a list, a table, a bounded value and a complex property, and degrees Celsius as the project's temperature unit. It also has a mistake in it, made by someone in a hurry, that [Chapter 55](55-ids-for-an-eir.md) will find.

## Next

[Chapter 53](53-classification-systems.md) classifies the model in three systems at once.

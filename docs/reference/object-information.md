<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-09.
Using a newer release? Panels move between versions; see [This edition](../about/edition.md).
</div>

# Object Information

The **Object Information** tab describes whatever is active in the Viewport: its class, its attributes, its type, where it sits in the building, what it's made of in data terms, and every relationship it has. This page covers every panel on the tab, in every state each panel can be in, with every button, field and list.

To open the tab, click its icon (a cube) in the row of Bonsai tabs at the top of the Properties editor, or pick **Object Information** from the drop-down under the icons.

![Screenshot oi-01 · The Object Information tab for a wall, with every panel closed](images/oi-01-object-information-tab.png){ width="610" }

The tab has two groups of panels, each with a header you can fold away:

- **Object**: the element's own data and relationships. Most of its panels are open by default.
- **Misc**: less common relationships (groups, actors, library references, constraints, documents), structural analysis items, and the bulk property tools. Closed by default.

What you see depends on what's selected. A panel only appears when it applies: **Text** only for text annotations, **Structural Member** only for structural analysis members, and so on. Each section below says when its panel appears. With nothing selected, or with an object that isn't part of the IFC model, most of the tab is empty.

!!! tip "Every value is a button"
    In the read-only views on this tab (attributes, type attributes, properties and quantities), each value is also a button. Click it to **select every element with the same value**. ++shift++-click removes the matching elements from the selection instead, and for a number, ++ctrl++-click shows the sum of that value across the selected elements next to it. The hint that appears when you hover over a value says how many elements share it.

## Object

### Class

--8<-- "reference/object-information.md:object-information-object-class-about"

The first row of the tab, with no header of its own. It shows the element's IFC class and lets you change it.

**For an IFC element**, the row shows the class, with the predefined type in square brackets when there is one, such as `IfcWall` or `IfcSlab[ROOF]`:

![Screenshot oi-02 · The class row for a wall](images/oi-02-class.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Class label | The element's IFC class and predefined type. A chain icon before it means the predefined type comes from the element's type rather than the element itself |
| 2 | **Select IFC Class** (arrow) | Selects every object of the same class. ++shift++-click also matches the predefined type, so `IfcSlab[ROOF]` selects only roof slabs |
| 3 | **Unlink Object** (broken chain) | Cuts the link between the Blender object and its IFC element. A dialog asks whether to also **Delete IFC Element**, ticked by default. Untick it and the element stays in the IFC file with no object to show it, which can confuse Bonsai later: leave this to advanced users |
| 4 | **Enable Reassign IFC Class** (pencil) | Changes the class. Not offered for openings, which can only be openings |

**Changing the class.** Click the pencil and the row becomes a class picker:

![Screenshot oi-03 · Reassigning the class of a wall](images/oi-03-class-reassign.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Reassign IFC Class** (tick) | Applies the new class to the selected objects. Their attributes, properties and geometry are kept as far as the new class allows |
| 2 | Cancel (X) | Leaves the class as it was |
| 3 | **Products** | The family of classes to choose from (see the table below) |
| 4 | **Class** | The class within that family. Hover over a class for its definition from the IFC standard; the magnifying glass searches the list by name |
| 5 | **Predefined Type** | The predefined types the standard defines for the class, plus `USERDEFINED` and `NOTDEFINED`. Greyed out when the element's type already sets a predefined type, so the two can't disagree |
| 6 | **Copy Class** | Pick another object here and its class and predefined type are applied straight away, without the tick |

Choosing `USERDEFINED` adds a **Userdefined Type** field for your own type name, which becomes the element's `ObjectType`.

| Products | Contains |
| --- | --- |
| `IfcElement` | Physical elements: walls, slabs, doors, furniture, ducts and so on. Feature elements (openings, projections) aren't offered here |
| `IfcElementType` | Types of physical elements, plus `IfcTypeProduct`. In IFC2X3 and IFC4 also the old `IfcDoorStyle` and `IfcWindowStyle` |
| `IfcSpatialElement` | Sites, buildings, storeys, spaces and spatial zones (`IfcSpatialStructureElement` in IFC2X3) |
| `IfcGroup` and others | Depending on the schema: `IfcFeatureElement` (openings and projections), `IfcStructuralItem` (analysis members and connections), `IfcAnnotation`, `IfcLinearPositioningElement` (IFC4X3) and `IfcRelSpaceBoundary` |

**For an object that isn't in the IFC model yet**, such as a mesh you've just modelled in Blender, the panel offers to make it one:

![Screenshot oi-04 · Assigning a class to a plain Blender object](images/oi-04-class-assign.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Products** | As above |
| 2 | **Class** | As above |
| 3 | **Predefined Type** | As above, when the class has predefined types |
| 4 | **Contexts** | The representation context the object's geometry goes into. `Model/Body/MODEL_VIEW` is the usual 3D body; others include the plan and axis contexts and any you've added |
| 5 | **Assign IFC Class** | Turns the selected objects into IFC elements of that class, with their mesh as the body geometry. ++alt++-click also turns the object's Blender custom properties into a custom property set |

While you're editing a single item of an element's geometry (in **Item** mode), this row is empty.

If the object's IFC element has been deleted some other way, the row says *IFC Element Not Found*, with an **Unlink Object** button that clears the stale link.

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-class"

### Object Attributes

--8<-- "reference/object-information.md:object-information-object-object-attributes-about"

The element's IFC attributes: the fixed fields every element of its class has, such as `GlobalId`, `Name`, `Description`, `ObjectType` and `Tag`, and class-specific ones like `OverallHeight` on a door. Only attributes with a value are listed.

![Screenshot oi-05 · A wall's attributes](images/oi-05-object-attributes.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit** (pencil) | Opens every attribute for editing, including the empty ones. ++alt++-click to edit the attributes of every selected element together |
| 2 | Attribute values | Each value selects the elements that share it (see the tip above) |

**Editing.** All attributes are listed, each as a field of the right kind: text, number, a drop-down for enumerations, a tick box for true and false, and a date picker for dates.

![Screenshot oi-06 · Editing a wall's attributes](images/oi-06-object-attributes-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Save Attributes** (tick) | Writes your changes |
| 2 | Cancel (X) | Discards them. ++alt++-click stops editing on every selected element |
| 3 | **Regenerate GlobalId** (circular arrow) | Gives the element a new `GlobalId`. ++shift++-click does it for every selected element. Rarely needed: other people's issues and links refer to elements by this ID |
| 4 | **Search Attribute Values** (magnifying glass) | Lists the values this attribute already has on other elements of the same class, to pick one. Keeps names and tags consistent |
| 5 | Null toggle (round button) | On optional attributes only. Click it to store the attribute as having no value at all, which is different from an empty text |
| 6 | **Copy Attribute To Selection** (arrow down) | Copies this one attribute's current value to every selected element |

Attributes that point to another IFC entity, rather than holding a simple value, have a button that opens a small entity browser to pick it.

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-object-attributes"

### Type

--8<-- "reference/object-information.md:object-information-object-type-about"

The element's construction type. What the panel shows depends on whether the selected object is an occurrence or a type.

**An occurrence with a type**:

![Screenshot oi-07 · The Type panel for a wall, with Type Attributes below](images/oi-07-type.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Type name | The class and name of the type, such as `IfcWallType/EW-340` |
| 2 | **Select Type** (object icon) | Selects the type object itself, showing it if its collection is hidden |
| 3 | **Select Similar Type** (arrow) | Selects every visible occurrence of the same type. Objects without a type stay selected |
| 4 | **Duplicate Type** | Copies the type under a new name, in a dialog, and assigns the copy to the selected elements: the quick way to make a variant |
| 5 | **Enable Editing Type** (pencil) | Assigns a different type (below) |
| 6 | **Unassign Type** (X) | Removes the type from the selected elements. They keep their own geometry and data |

**Type Attributes**, a sub-panel, lists the type's own attributes the same way **Object Attributes** lists the element's, with values you can click to select:

| # | Control | What it does |
| --- | --- | --- |
| 7 | **Edit** (pencil) | Edits the type's attributes. **Save Attributes** and cancel work as in **Object Attributes** |
| 8 | **Delete Type** (bin) | Deletes the type. Its occurrences are kept but become untyped. ++shift++-click also deletes every occurrence of it in the project |

![Screenshot oi-11 · Editing the type's attributes from an occurrence](images/oi-11-type-attributes-editing.png){ width="610" }

**Assigning a type.** Click the pencil:

![Screenshot oi-08 · Choosing a type](images/oi-08-type-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Type class | The classes of type that suit this element, such as `IfcWallType` for a wall |
| 2 | Type | The types of that class in the project. Click to search; the list suggests the likeliest first |
| 3 | **Assign Type** (tick) | Assigns the type to every selected element. Elements that take their geometry from the type change shape to match |
| 4 | Cancel (X) | Leaves the type as it was |
| 5 | **Copy Type** (eyedropper field) | Pick another element here and its type is assigned straight away |

If no types of a suitable class exist, the row says *No Types Found*. Make one first, in *Geometry and Materials* or from a library ([Chapter 11](../part-2-project-setup/11-libraries.md)).

**An occurrence with no type** shows *No Relating Type* and just the pencil:

![Screenshot oi-09 · An element with no type](images/oi-09-type-none.png){ width="610" }

**A type** (select one in the Outliner's `IfcTypeProduct` collection, or with **Select Type**) shows how many occurrences it has:

![Screenshot oi-10 · The Type panel for a wall type](images/oi-10-type-of-a-type.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Count | *N Typed Objects*: the occurrences of this type in the project |
| 2 | **Select Type Objects** (arrow) | Selects all of them. Greyed out when there are none. Occurrences in hidden or excluded collections can't be selected, and Bonsai says so |
| 3 | **Duplicate Type** | Copies the type, as above, without assigning it to anything |
| 4 | **Auto Rename Occurrences** (italic *I*) | Renames every occurrence by the naming rule in Bonsai's preferences ([Chapter 2](../part-1-foundations/02-installation/index.md#model)), such as the type name plus a number |

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-type"

#### Type Attributes

--8<-- "reference/object-information.md:object-information-object-type-type-attributes-about"

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-type-type-attributes"

### Spatial Container

--8<-- "reference/object-information.md:object-information-object-spatial-container-about"

Which storey or space the element is in. Every physical element should be in exactly one container; see [Chapter 8](../part-2-project-setup/08-spatial-structure/index.md). The panel appears for physical elements, annotations and grids, not for storeys and spaces themselves, which *are* containers.

![Screenshot oi-12 · A wall's spatial container](images/oi-12-spatial-container.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Container name | The storey or space |
| 2 | **Select Container** (object icon) | Selects the container. ++shift++-click adds it to the selection, ++alt++-click removes it |
| 3 | **Select Similar Container** (arrow) | Selects everything in the same container, including what's in spaces inside it. ++ctrl++-click only goes one level deep |
| 4 | **Enable Editing Container** (pencil) | Moves the element to another container (below) |
| 5 | **Remove Container** (X) | Takes the element out of its container. Only shown when it's contained directly; parts of an aggregate get their container from the whole |
| 6 | References | *N References:* lists any other containers the element is **referenced** in, such as a column that runs through several storeys, each with an **X** to remove that reference. *No References Found* when there are none |

An element with no container shows *No Spatial Container* and the pencil.

**Moving to another container.** Click the pencil:

![Screenshot oi-13 · Choosing a new container](images/oi-13-spatial-container-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Container | Pick a storey or space. Only containers that can hold this kind of element are offered |
| 2 | **Assign Container** (tick) | Moves the selected elements there, in the IFC and in the Outliner. Parts of an aggregate are skipped: unassign them from their aggregate first |
| 3 | Cancel (X) | Leaves the container as it was |

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-spatial-container"

### Aggregates

--8<-- "reference/object-information.md:object-information-object-aggregates-about"

Whole-and-part relationships: a building made of storeys, a storey of spaces, a curtain wall of panels and mullions, an assembly of members. Closed by default. It appears for anything in the IFC model that can take part in one.

![Screenshot oi-14 · Aggregates and Linked Aggregates for a storey](images/oi-14-aggregates.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Aggregate Decorator** (eye) | While it's on, shows the aggregate of the selected element in the Viewport: a box around its parts, a cross at its origin and a dotted line between them |
| 2 | Whole | The aggregate this element is part of, with an up arrow. *No Whole Relationship Found* if none |
| 3 | **Select Aggregate** (object icon) | Selects the whole |
| 4 | **Select Aggregate and Parts** (arrow) | Selects the whole and all its parts, all the way down. ++ctrl++-click only goes one level deep |
| 5 | **Enable Editing Aggregate** (pencil) | Makes this element part of another whole, or another element part of this one (below) |
| 6 | **Add Aggregate** (+) | Creates a new aggregate around the selected elements. A dialog asks for its class (`IfcElementAssembly` by default) and name |
| 7 | **Unassign Object From Aggregation** (X) | Takes the selected elements out of their whole |
| 8 | Parts | *No Parts*, *1 Part* or *N Parts*, with a down arrow |
| 9 | **Select Parts** (arrow) | Selects this element's parts. Only shown when there are some |

**Linked Aggregates** is a sub-panel for aggregates that are copies of one another, such as a repeated stair core or bathroom pod, kept in step:

| # | Control | What it does |
| --- | --- | --- |
| 10 | Count | *N Linked Aggregates*, *Not a Linked Aggregate*, or *Not an Aggregate* for an element with no aggregate relationship at all |
| 11 | **Duplicate Linked Aggregate to 3D Cursor** | Makes a linked copy of the whole aggregate at the 3D cursor |
| 12 | **Select Linked Aggregates** | Selects every linked copy's whole. Shown when there are copies |
| 13 | **Select Linked Aggregates and Parts** | Selects every linked copy with all its parts |
| 14 | **Refresh Linked Aggregate** | Updates every copy to match the one you've changed |
| 15 | **Break Link to Other Aggregates** (X) | Makes this copy independent |

**Editing.** Click the pencil:

![Screenshot oi-15 · Choosing a whole or a part](images/oi-15-aggregates-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Whole** | Pick the aggregate this element should be part of. Assigned as soon as you pick it |
| 2 | **Or Part** | Or pick an element that should become a part of this one. Also assigned straight away |
| 3 | **Assign Object To Aggregation** (tick) | Does the same as picking, for the field you've filled. Greyed out until one is |
| 4 | Cancel (X) | Leaves the aggregate as it was |

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-aggregates"

#### Linked Aggregates

--8<-- "reference/object-information.md:object-information-object-aggregates-linked-aggregates-about"

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-aggregates-linked-aggregates"

### Nest

--8<-- "reference/object-information.md:object-information-object-nest-about"

Nesting is the other whole-and-part relationship: components attached to a host without being part of its construction, such as a door's handle and hinges, or an IFC4X3 alignment's segments. Closed by default.

![Screenshot oi-16 · Nest for a door with a nested handle](images/oi-16-nest.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Host | The element this one is nested in, with an up arrow. *No Host* if none |
| 2 | **Select Nest** (arrow) | Selects the host and its components |
| 3 | **Enable Editing Nest** (pencil) | Nests this element in another (below) |
| 4 | **Unassign Object From Nesting** (X) | Takes it out of its host. Only shown when there is one |
| 5 | Components | *No Components*, *1 Component* or *N Components*, with a down arrow |
| 6 | **Select Components** (arrow) | Selects them. Only shown when there are some |

Ports on services elements are nested too, but they aren't counted or listed here: work with them in *Services and Systems › Ports* ([Chapter 35](../part-6-analysis/35-services-and-systems/index.md)).

**Editing.** Click the pencil, then pick the **Nest Host** and click the tick. Picking an object that isn't an IFC element shows *Please select a valid Ifc Element*.

![Screenshot oi-17 · Choosing a nest host](images/oi-17-nest-editing.png){ width="610" }

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-nest"

### Property Sets

--8<-- "reference/object-information.md:object-information-object-property-sets-about"

The element's property sets, and its type's. See [Chapter 22](../part-4-data/22-property-sets/index.md) for what property sets are and how to use them.

![Screenshot oi-18 · A door's property sets](images/oi-18-property-sets.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Filter (magnifying glass, in the header) | Shows only properties whose name or value contains what you type, in every set. The sets themselves stay listed |
| 2 | Property set name | **Custom Pset**, the first entry, for a set of your own with no template; then any bSDD sets; then the sets that apply to this class: the standard `Pset_…` ones and those from your templates. The magnifying glass searches the list |
| 3 | **Add Pset** (+) | Adds the set to every selected element it applies to, opened for editing (below). A template's properties start empty; a custom set starts with no properties and a name field to fill in |
| 4 | Heading | *Occurrence Properties:* for an element, *Type Properties:* for a type |
| 5 | Expand (triangle) | Folds the set away or opens it |
| 6 | Set name | |
| 7 | **Unshare Pset** (a number) | Only when the same set is shared by several elements: the number says how many. Click to give the selected elements their own copy, so a change doesn't affect the others |
| 8 | **Enable Pset Editing** (pencil) | Edits the set |
| 9 | Template (book icon) | When the set comes from a template: shows that it does. The magnifying glass beside it opens the template in *Project Overview › Property Set Templates* |
| 10 | **Save Pset As Template** (book icon, button) | When it doesn't: saves the set's structure as a new property set template |
| 11 | **Remove Pset** (X) | Deletes the set from this element. Greyed out for inherited sets |
| 12 | Properties | Name and value of each property, with units. Each value selects similar elements. Empty properties are hidden if **Hide Empty Properties** is on in Bonsai's preferences. A set with nothing to show says *No Properties* |
| 13 | *Inherited Type Properties:* | The type's sets, shown on each occurrence for reference. Edit them on the type, or add a set of the same name to the occurrence to override them |

**Editing a property set.** Click the pencil:

![Screenshot oi-19 · Editing Pset_WallCommon](images/oi-19-property-sets-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Set name | Editable: rename the set here |
| 2 | **Edit Pset** (tick) | Saves the set. Empty properties aren't written |
| 3 | Cancel (X) | Discards the changes |
| 4 | Property fields | One per property the template defines, or per property the set has. Text, numbers, tick boxes, drop-downs and multiple-choice boxes for enumerated properties |
| 5 | Unit | For measured values: the unit, if it differs from the project's. Click to search |
| 6 | Null toggle | Stores the property with no value |
| 7 | **Copy Property To Selection** (arrow down) | Copies this property's value to every selected element |
| 8 | New property name and value | Custom sets only (not those with a template): type a name and a value, then click **+**. The value decides the type: a whole number makes an integer property, a decimal a real, `true` or `false` a boolean, an empty value or `null` an empty property, anything else text |

Sets Bonsai uses for its own parametric geometry, such as `EPset_Parametric` or `BBIM_Door`, show a warning when you edit them: change those from the element's *Parametric Geometry* panel instead, or the geometry and the data disagree.

**Adding properties from the bSDD.** Pick a bSDD set (`BBIM_BSDD`, or a set named after a bSDD dictionary's address) in the property set name field and the panel changes:

| Control | What it does |
| --- | --- |
| Mode | **Class**: properties of the bSDD classes that match this element. **Keyword**: properties found by searching |
| Filter (funnel) | Class mode: only classes related to the element's IFC class |
| **Import bSDD Classes** (circular arrow) | Class mode: loads the matching classes into a list, then their properties into a second list |
| Keyword and **Search bSDD Properties** | Keyword mode: searches the bSDD for properties |
| Selected properties | Each property you tick in the list appears as a field, to give it a value |
| **Add bSDD Properties** (+) | Adds them to the element |

The bSDD itself is set up in *Project Overview › bSDD* ([Chapter 23](../part-4-data/23-classification-and-bsdd.md)).

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-property-sets"

### Quantity Sets

--8<-- "reference/object-information.md:object-information-object-quantity-sets-about"

Quantity sets work like property sets, with lengths, areas, volumes, counts, weights and times instead of properties. See [Chapter 31](../part-6-analysis/31-quantity-takeoff.md) for calculating them.

![Screenshot oi-20 · A wall's quantity sets](images/oi-20-quantity-sets.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Filter (magnifying glass, in the header) | As for property sets, with its own filter |
| 2 | Quantity set name | **Custom Qto** for a set of your own, then the quantity sets that apply to this class: the standard `Qto_…BaseQuantities` and any from your templates |
| 3 | **Add Qto** (+) | Adds the set, opened for editing. Its quantities start empty |
| 4–13 | | As for property sets: the heading (*Occurrence Quantities:* or *Type Quantities:*, and *Inherited Type Quantities:*), expand, name, unshare, edit, template, remove and the values, each with its unit |
| 14 | Rule | The quantity take-off rule to calculate with, such as *IFC4 Base Quantities - IfcOpenShell*. Each rule says which calculator works out which quantity |
| 15 | **Fallback To Other Calculators** (round button) | When the rule's calculator can't work out a quantity for some class, tries the other calculators |
| 16 | **Perform Quantity Take-off** | Calculates the quantities of the selected elements by the rule, and writes them into their quantity sets. With nothing selected, it calculates every element in the model |

![Screenshot oi-21 · Editing a wall's base quantities](images/oi-21-quantity-sets-editing.png){ width="610" }

Editing works as for property sets. Quantities you type by hand aren't recalculated when the shape changes: click **Perform Quantity Take-off** again after changing an element, or use the take-off tools in *Costing and Scheduling › Quantity Take-off* for the whole model.

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-quantity-sets"

### Classification References

--8<-- "reference/object-information.md:object-information-object-classification-references-about"

The classification codes assigned to this element itself, such as a Uniclass or OmniClass code. Codes on its type aren't shown here: select the type to see them. Closed by default. See [Chapter 23](../part-4-data/23-classification-and-bsdd.md).

![Screenshot oi-22 · A space's classification references, adding from a file](images/oi-22-classification-references.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Source** | Where a new reference comes from: **IFC File** (a classification library you've loaded), **Manual Entry** (one you type), or, once bSDD dictionaries are active in *Project Overview › bSDD*, **All Active bSDDs** or one particular dictionary |
| 2 | Active library | File source: *Active Classification Library: …*, or *No Active Classification Library* with an import button to load one |
| 3 | **Change Classification Level** | File source: steps into the library's tree (pencil at the top level) and back up a level (arrow) |
| 4 | **Add Classification Reference** (+) | File source: adds the highlighted entry to the selected elements |
| 5 | Cancel (X) | Closes the library browser |
| 6 | Library list | File source: the entries at the current level of the library |
| 7 | Classification | Each reference: the classification system, |
| 8 | Code | its identification (*No Identification* if it has none), |
| 9 | Name | and its name |
| 10 | **Open URI** (globe) | Opens the reference's online location. Only when it has one |
| 11 | **Enable Editing Classification Reference** (pencil) | Edits the reference: its attributes and **Classification System Name**, then **Save changes** |
| 12 | **Remove Classification Reference** (X) | Removes it from the element |

*No References* means the element has none.

With **Manual Entry** as the source, pick the classification system and click **Add Reference**. The reference's attributes open: fill in at least `Identification` and `Name`, then click **Save**.

![Screenshot oi-23 · Adding a reference by hand](images/oi-23-classification-references-manual.png){ width="610" }

With a bSDD source, type a keyword and click the magnifying glass. The funnel limits the search to classes related to the element's IFC class. Pick a result and click **Add Classification Reference**. *No Search Results* means nothing matched. The bSDD needs an internet connection; [Chapter 23](../part-4-data/23-classification-and-bsdd.md) shows it in use.

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-classification-references"

### Text

--8<-- "reference/object-information.md:object-information-object-text-about"

Only for text annotations (`IfcAnnotation` of type `TEXT` or `TEXT_LEADER`) on drawings. See [Chapter 27](../part-5-documentation/27-annotation.md) for placing and using them.

![Screenshot oi-25 · A room label's text](images/oi-25-text.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Enable Editing Text** (pencil) | Edits the text (below) |
| 2 | **FontSize** | The text size. Click the value to select every text with the same size |
| 3 | **Newline_At** | Where long text wraps, in characters (0 for never). Click to select texts with the same setting |
| 4 | Literals | One box per text literal (a line or block of text): its `Literal`, the text as stored, which can include `{{…}}` placeholders for the assigned element's values and formatting functions such as `concat(round(…))`; its `BoxAlignment`; and `CurrentValue`, what it prints. Click any value to select texts that share it |

**Editing.** Click the pencil:

![Screenshot oi-26 · Editing a room label](images/oi-26-text-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Text** (tick) | Saves the changes |
| 2 | Cancel (X) | Discards them |
| 3 | **Font Size** | *1.8 – Small*, *2.5 – Regular* (the default), *3.5 – Large*, *5.0 – Header* or *7.0 – Title*, in millimetres on paper |
| 4 | **Copy Text To Selection** (arrow down, on several rows) | Copies that one setting (size, alignment, wrap, symbol, or all the literals) to the other selected texts |
| 5 | **Alignment** | Horizontal (**Left**, **Middle**, **Right**) and vertical (**Top**, **Middle**, **Bottom**) placement of the whole text against its insertion point |
| 6 | **Newline At** | Wrap length, in characters |
| 7 | **Symbol** | A symbol from the drawing style's `symbols.svg` drawn with the text, or **Custom Symbol** to name another one |
| 8 | **Add Text Literal** (+) | Adds another literal |
| 9 | Literal | The text. The magnifying glass lists texts already used |
| 10 | **Move Up** / **Move Down** (triangles) | Reorders the literals |
| 11 | **Remove Text Literal** (X) | Deletes this literal |
| 12 | **Toggle Element Values Panel** (arrow) | Opens a builder for placeholders (below) |
| 13 | *CurrentValue:* | The literal as it will print, with its placeholders filled in from the assigned element |
| 14 | **Path** and **Alignment** | Per literal: how the literal follows its path, and its own alignment |

The **element values** builder assembles a literal from an element's data, so a room label can show its space's name and area, kept up to date:

| Control | What it does |
| --- | --- |
| **Instructions** | Shows how placeholders and formatting functions work |
| **Product Used** (eyedropper) | The element to read values from. Empty means the element the text is assigned to (see **Product Assignments**) |
| *Source:* | The element being read |
| Category and **Add Element** | Adds a row for a value: **Basic**, **Attributes**, **Property Sets**, **Quantity Sets**, **Type**, **Spatial**, **Parent**, **Classification**, **Groups**, **Systems**, **Zones**, **Material**, **Styles**, **Profiles**, **Coordinates** or **Custom String** |
| Separator | Text inserted before the value when the rows are joined, ` - ` by default |
| Key | Which value, such as `Name` or `Qto_SpaceBaseQuantities.NetFloorArea`. The magnifying glass suggests keys for the category |
| **Format Element Value** | Wraps the value in a formatting function, such as rounding or units |
| Remove (X) | Deletes the row |
| **Apply to Literal** | Joins the rows into the literal's placeholders |

*Selected object has no IFC data* means the source isn't an IFC element.

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-text"

### Product Assignments

--8<-- "reference/object-information.md:object-information-object-product-assignments-about"

Only for annotations: which element the annotation describes. A door tag is assigned to its door, a room label to its space. Texts read their placeholders from this element, and **Select Assigned Product** finds it.

![Screenshot oi-27 · A room label assigned to its space](images/oi-27-product-assignments.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Product | The assigned element, or *No Relating Product* |
| 2 | **Enable Editing Assigned Product** (pencil) | Changes it (below) |
| 3 | **Select Assigned Product** (arrow) | Selects the element. Greyed out when there's none |

**Editing.** Click the pencil:

![Screenshot oi-28 · Choosing the assigned product](images/oi-28-product-assignments-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Product | Pick the element |
| 2 | **Assign Selected Object As Product** (object icon) | Uses the other selected object instead of picking |
| 3 | **Edit Text Product** (tick) | Saves the assignment |
| 4 | Cancel (X) | Leaves it as it was |

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-object-product-assignments"

## Misc

The **Misc** group is closed by default: click its header to open it. Its panels are closed too, and several only appear for particular kinds of element.

#### Bulk Rename Properties

--8<-- "reference/object-information.md:object-information-misc-bulk-property-editor-bulk-rename-properties-about"

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-bulk-property-editor-bulk-rename-properties"

#### Bulk Add / Edit Custom Properties

--8<-- "reference/object-information.md:object-information-misc-bulk-property-editor-bulk-add-edit-custom-properties-about"

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-bulk-property-editor-bulk-add-edit-custom-properties"

#### Bulk Remove Psets

--8<-- "reference/object-information.md:object-information-misc-bulk-property-editor-bulk-remove-psets-about"

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-bulk-property-editor-bulk-remove-psets"

### Groups

--8<-- "reference/object-information.md:object-information-misc-groups-about"

The groups this element belongs to: zones, systems, drawing groups, structural load groups and any `IfcGroup` you've made. Appears for any IFC element. Groups themselves are made and managed in *Project Overview › Grouping and Filtering › Groups*, zones in *Services and Systems › Zones*, systems in *Services and Systems › Systems*.

![Screenshot om-01 · A space's groups: its tenancy zone](images/om-01-groups.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Group name | One row per group |
| 2 | **Select Group Elements** (arrow) | Selects every element in that group and in any groups nested in it. ++alt++-click leaves out the nested groups |
| 3 | **Unassign Group** (X) | Takes this element out of the group. The group stays |

*No Associated Groups* when the element is in none.

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-groups"

### Actor

--8<-- "reference/object-information.md:object-information-misc-actor-about"

The people and organisations responsible for the element, as IFC actors: an owner, a facilities manager, a maintenance contractor. Actors are set up in *Project Overview › Stakeholders › Actors* ([Chapter 36](../part-6-analysis/36-facility-management/index.md)). Appears whenever a project is open.

With no actors in the project, the panel just says *No Actors Found*:

![Screenshot om-02 · No actors yet](images/om-02-actor-none.png){ width="610" }

Once there are some:

![Screenshot om-03 · A wall's actor](images/om-03-actor.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Actor | The project's actors, to pick one |
| 2 | **Assign Actor** (+) | Makes the picked actor responsible for this element |
| 3 | Assigned actor | Each actor already assigned: name and role |
| 4 | **Unassign Actor** (X) | Removes that actor from the element |

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-actor"

### Library References

--8<-- "reference/object-information.md:object-information-misc-library-references-about"

References from this element to entries in an external library, such as a manufacturer's product catalogue (`IfcLibraryReference`). Libraries and their references are made in *Project Overview › Project Setup › Libraries*; while you're browsing a library's references there, the same list appears here to assign from. Appears whenever a project is open.

![Screenshot om-04 · Library References for a wall with none](images/om-04-library-references.png){ width="610" }

| Control | What it does |
| --- | --- |
| Reference list | Only while editing a library's references: pick one to assign |
| Reference | Each assigned reference: its identification and name |
| **Unassign Library Reference** (X) | Removes the reference from the element |

*No References* when there are none.

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-library-references"

### Constraints

--8<-- "reference/object-information.md:object-information-misc-constraints-about"

Requirements the element must meet, as IFC objectives: a fire rating, a design code clause, a performance target (`IfcObjective`). Objectives are written in *Project Overview › Project Setup › Constraints*; this panel ties them to elements. Appears for any IFC element.

![Screenshot om-05 · Constraints for a wall](images/om-05-constraints.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Constraint type | The kind of constraint to assign. `IfcObjective` is the only one offered; metrics aren't implemented yet |
| 2 | **Enable Assigning Constraint** (+) | Opens the list of the project's objectives (below) |
| 3 | Constraint | Each assigned objective, with **Unassign Constraint** (X) to remove it |

*No Constraints* when there are none.

**Assigning.** Click **+**:

![Screenshot om-06 · Picking an objective to assign](images/om-06-constraints-adding.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Adding IfcObjective* | Shows what you're adding |
| 2 | Cancel (X) | Closes the list |
| 3 | Objectives | The project's objectives. Each row has a button to assign it to the selected elements |

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-constraints"

### Documents

--8<-- "reference/object-information.md:object-information-misc-documents-about"

Documents linked to this element: a product data sheet, a test certificate, a manual, a drawing (`IfcDocumentReference`). Documents themselves are added in *Project Overview › Project Setup › Documents*. Appears for any IFC element.

![Screenshot om-07 · Documents for a wall](images/om-07-documents.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Count | *N Documents Assigned* |
| 2 | **Load Object Documents** (import arrow) | Opens the list of the project's documents, to assign them (below) |

*No documents assigned* when there are none.

**Assigning.** Click the import arrow:

![Screenshot om-08 · The project's documents, ready to assign](images/om-08-documents-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Cancel (X) | Closes the list |
| 2 | **Assign Document** (brush) | Assigns the highlighted document. Only information documents can be assigned to elements, not the project's own records; a tick shows instead when it's already assigned |
| 3 | Document list | The project's documents and their references |
| 4 | *Assigned Documents* | Each assigned document: identification and name, then |
| 5 | **Open IFC Document** (eye) | For a document that is an IFC file: opens it in a new Blender window |
| 6 | **Open URI** (globe) | Opens the document's location |
| 7 | **Unassign Document** (X) | Removes it from the element |

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-documents"

### Bulk Property Editor

--8<-- "reference/object-information.md:object-information-misc-bulk-property-editor-about"

Tools for changing properties on many elements at once: rename a property, add or change a custom property, or delete whole property sets. Adding, changing and deleting work on the **selected** elements; renaming works on **every** element in the model. Appears whenever a project is open. See [Chapter 24](../part-4-data/24-bulk-editing.md) for how it fits with the other bulk tools.

![Screenshot om-09 · The three bulk tools, each with one row](images/om-09-bulk-property-editor.png){ width="610" }

**Bulk Rename Properties**:

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Property To Edit** (+) | Adds a row |
| 2 | Property set | The set the property is in |
| 3 | Existing name | The property's current name |
| 4 | New name | What to call it |
| 5 | Remove (X) | Deletes the row |
| 6 | **Rename Parameters** (tick) | Renames the property in that set on every element in the model that has it, not only the selected ones |
| 7 | **Clear List of Properties** (X) | Removes every row |

**Bulk Add / Edit Custom Properties**:

| # | Control | What it does |
| --- | --- | --- |
| 8 | **Add Property To Edit** (+) | Adds a row |
| 9 | Property set | The set to add to or change; created if the element doesn't have it. Click to search |
| 10 | Name | The property's name |
| 11 | Value | Its value (single values only) |
| 12 | Data type | The IFC measure type, such as `IfcLabel`, `IfcBoolean` or `IfcLengthMeasure`. Click to search |
| 13 | Kind | `IfcPropertySingleValue`, or `IfcPropertyEnumeratedValue` for a choice from a list. An enumerated property gets **Add Enum** to add choices, each with a tick for whether it's selected |
| 14 | Remove (X) | Deletes the row |
| 15 | **Apply Changes** (tick) | Writes every row to every selected element |
| 16 | **Clear List of Properties** (X) | Removes every row |

**Bulk Remove Psets**:

| # | Control | What it does |
| --- | --- | --- |
| 17 | **Add Property To Edit** (+) | Adds a row |
| 18 | Property set | The name of a set to delete |
| 19 | Remove (X) | Deletes the row |
| 20 | **Apply Changes** (tick) | Deletes those sets from every selected element |
| 21 | **Clear List of Properties** (X) | Removes every row |

??? info "Buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-bulk-property-editor"

### Structural panels

Four panels appear only for items of a structural analysis model ([Chapter 34](../part-6-analysis/34-structural-analysis.md)), not for physical beams and columns.

**Structural Member**, for an analysis member. For a curve member (a beam or column in the analysis model), it sets which way the member's cross-section faces:

![Screenshot om-10 · A curve member](images/om-10-structural-member.png){ width="610" }

| Control | What it does |
| --- | --- |
| **Edit Axis** (pencil) | Opens the axis angle (below) |

![Screenshot om-11 · Editing a member's axis](images/om-11-structural-member-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Axis Angle** | The rotation of the member's local axes about its length, in degrees |
| 2 | **Edit Structural Item Axis** (tick) | Saves it |
| 3 | Cancel (X) | Discards it |

Surface members show *TODO*: there's nothing to edit for them yet.

**Structural Connection**, for an analysis connection. A curve connection has **Edit Axis**, as for members. A point connection (a support or a joint) has its own coordinate system, which sets the directions its boundary condition applies in:

![Screenshot om-12 · A point connection](images/om-12-structural-connection.png){ width="610" }

![Screenshot om-13 · Editing the connection's coordinate system](images/om-13-structural-connection-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Connection CS** (pencil) | Opens the angles |
| 2 | **Edit Structural Connection CS** (tick) | Saves them |
| 3 | Cancel (X) | Discards them |
| 4 | **X Angle**, **Y Angle**, **Z Angle** | Rotations of the connection's coordinate system about each axis |

**Structural Boundary Conditions**, for a connection: how it's restrained, such as pinned or fixed, or with spring stiffnesses.

![Screenshot om-14 · A pinned support's boundary condition](images/om-14-structural-boundary-conditions.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Condition | Its kind, such as `IfcBoundaryNodeCondition`. *No Boundary Condition Found* with a **+** to add one when there's none |
| 2 | **Enable Editing Structural Boundary Condition** (pencil) | Edits it (below) |
| 3 | **Remove Structural Boundary Condition** (X) | Deletes it |
| 4 | Values | Each restraint: translation and rotation in X, Y and Z, each either fixed (true), free (false) or a stiffness |

![Screenshot om-15 · Editing the boundary condition](images/om-15-structural-boundary-conditions-editing.png){ width="610" }

While editing, each restraint has a drop-down for its kind, `IfcBoolean` (fixed or free, with a tick box) or a stiffness (with a number), and a round button to leave it empty. Save with the tick or discard with the X.

| # | Control | What it does |
|---|---|---|
| 1 | Condition | The kind being edited |
| 2 | **Edit Structural Boundary Condition** (tick) | Saves the changes |
| 3 | Cancel (X) | Discards them |
| 4 | **Name** | The condition's name, such as *Pinned* |
| 5 | Kind | One drop-down per restraint: `IfcBoolean` for fixed or free, or a stiffness type for a spring value |
| 6 | Value | The tick box for a boolean (ticked is fixed), or a number for a stiffness |
| 7 | Leave empty (round button) | Clears the value, so the restraint is left unset |

**Connected Structural Members**, for a connection: which members it joins, each with its own condition at that end.

![Screenshot om-16 · The members a node connects](images/om-16-connected-structural-members.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Member | Pick a member to connect |
| 2 | **Add Structural Member Connection** (+) | Connects it |
| 3 | *To Member #…* | Each connected member |
| 4 | **Enable Editing Structural Connection Condition** (pencil) | Edits the condition at that end, with the same fields as a boundary condition |
| 5 | **Remove Structural Connection Condition** (X) | Removes that end's condition |

??? info "Structural Member: buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-structural-member-about"

    --8<-- "reference/object-information.md:object-information-misc-structural-member"

??? info "Structural Connection: buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-structural-connection-about"

    --8<-- "reference/object-information.md:object-information-misc-structural-connection"

??? info "Structural Boundary Conditions: buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-structural-boundary-conditions-about"

    --8<-- "reference/object-information.md:object-information-misc-structural-boundary-conditions"

??? info "Connected Structural Members: buttons and settings"

    --8<-- "reference/object-information.md:object-information-misc-connected-structural-members-about"

    --8<-- "reference/object-information.md:object-information-misc-connected-structural-members"


<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-10.
Using a newer release? Panels move between versions; see [This edition](../about/edition.md).
</div>

# Facility Management

The **Facility Management** tab covers two jobs: handing the model over as asset spreadsheets (COBie and similar), and describing the building's systems for building automation with [Brick](https://brickschema.org), a vocabulary for sensors, equipment and the spaces they serve. This page covers every panel on the tab, in every state each panel can be in, with every button, field and list.

To open the tab, click its icon (a stack of boxes, eighth in the row) at the top of the Properties editor, or pick **Facility Management** from the drop-down under the icons.

![Screenshot fm-01 · The tab, with no Brick project open](images/fm-01-facility-management-tab.png){ width="610" }

The tab has two groups. **Handover** has one panel, for the spreadsheets. **Operations** has the **Brickschema Project** panel, with five panels inside it. [Chapter 36](../part-6-analysis/36-facility-management/index.md) prepares the KMU building's data and exports COBie with the first panel.

## Handover

### Facility Management

--8<-- "reference/facility-management.md:facility-management-handover-facility-management-about"

Writes the model's asset data as a spreadsheet, using [IfcFM](https://docs.ifcopenshell.org/ifcfm.html), and merges spreadsheets written that way.

![Screenshot fm-02 · Exporting files from disk](images/fm-02-facility-management.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Load from Memory** | Exports the open model. Off by default, and only shown while a model is open |
| 2 | **IFC File(s)** | With **Load from Memory** off, the files to export. With several, each gets its own spreadsheet, named after it |
| 3 | Folder | Picks the files |
| 4 | **Engine** | Which sheets and columns to write: **IFC Basic** (buildingSMART's basic asset properties), **COBie 2.4**, or **COBie 2.4 Legacy** (a port of the original COBie tool) |
| 5 | **Format** | *ods* (the default), *xlsx* or *csv*. With *csv*, the sheets are written as files in a folder named `tmp`, in Blender's working folder, not where you choose |
| 6 | **Convert To Spreadsheet** | Asks where to save, then writes the spreadsheet. Greyed out until there's a file to export |
| 7 | *N Spreadsheets Selected* | How many spreadsheets are chosen for merging |
| 8 | Folder | Chooses them |
| 9 | **Merge Spreadsheets** | Combines them into one, using the engine's sheets, as *ods* or *xlsx*. Greyed out until spreadsheets are chosen |

![Screenshot fm-03 · Exporting the open model](images/fm-03-facility-management-memory.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Load from Memory** | On: the file field goes, |
| 2 | **Convert To Spreadsheet** | and the button is ready, for the open model |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-handover-facility-management"

## Operations

### Brickschema Project

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-about"

A Brick project is a separate file, in Turtle (`.ttl`), that describes the building as a graph: equipment, the spaces it serves, the systems it belongs to, and how they connect. Bonsai can build one from the IFC model, and link the two through an IFC library, so each element knows its Brick entity.

![Screenshot fm-04 · No Brick project open](images/fm-04-brickschema.png){ width="610" }

With no Brick project open, only two of the panels inside show.

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Create Project** | Starts a Brick project in memory, with the Brick schema loaded and a namespace, `digitaltwin`, bound for new entities |
| 2 | **Load Project** | Opens a `.ttl` file |
| 3 | *No Brickschema Project Loaded* | **Brickschema References** waits for a project |

The rest of this page has a project open. Each panel is shown on its own.

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project"

#### Project Info

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-project-info-about"

![Screenshot fm-05 · A new project, not yet saved](images/fm-05-project-info.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | File | Where the project is saved: *No file* until it is |
| 2 | Saved | When it was last saved: *Not saved* until it is |
| 3 | **Save** | Saves to the same file. The first time, asks where |
| 4 | **Save As** | Saves to a new file |
| 5 | **Close Brick Project** (X) | Closes the project without saving |

![Screenshot fm-13 · Saved beside the model](images/fm-13-project-info-saved.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | File | The `.ttl` file's path |
| 2 | Saved | The date and time of the last save |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-project-info"

#### Namespaces

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-namespaces-about"

A namespace is the prefix of each entity's identifier, such as `https://example.org/digitaltwin#`. Starts closed.

![Screenshot fm-06 · The namespace new entities go in](images/fm-06-namespaces.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Active Namespace** | Where new entities are created. Every namespace the project has bound is listed |
| 2 | Alias | A short name for a new namespace, such as `kmu`, |
| 3 | URI | and its address, ending in `#` or `/` |
| 4 | **Add Brick Namespace** (+) | Binds it |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-namespaces"

#### Create Entity

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-create-entity-about"

Adds one entity to the project. Starts closed.

![Screenshot fm-07 · Nothing selected](images/fm-07-create-entity.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Class** | The top-level kind of thing: **Equipment**, **System**, **Point** and so on |
| 2 | **Type** | The Brick class within it, such as **AHU** (air handling unit) or **Damper** |
| 3 | Search | Finds a type by name |
| 4 | **Label** | The entity's name |
| 5 | **Create Entity** | Adds it, in the active namespace |

![Screenshot fm-08 · A space selected](images/fm-08-create-entity-element.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Label* | With an element selected, the label is the element's name, here space *0.01*. **Create Entity** then makes the entity for that element, and links the two when an IFC library is chosen in **Brickschema References** |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-create-entity"

#### Viewport

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-viewport-about"

Browses the project: a list of classes and entities, and the relations of the one highlighted.

![Screenshot fm-09 · The KMU building converted to Brick, browsing Location](images/fm-09-viewport.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | List root (tree) | Shows a drop-down above the list, to start it from another class (below) |
| 2 | Split screen | Shows a second list beside the first (below) |
| 3 | **Refresh Brick Viewer** | Reloads the list |
| 4 | Class | The class being browsed. Once you've gone into a class, an arrow before it goes back |
| 5 | List | Subclasses that have entities, with how many, and an arrow to go in; then the class's own entities. Here the site |
| 6 | Add relations (plug) | Shows a row for adding a relation (below) |
| 7 | Edit relations (spanner) | Shows a button to remove each relation (below) |
| 8 | **Remove Brick** (X) | Deletes the highlighted entity, and its IFC reference |
| 9 | Relations | Each relation of the highlighted entity: its label, its type, and here `hasPart`, *Building A* |
| 10 | **View Brick Item** | Goes to the related entity. A relation to an IFC GlobalId has a third button that selects that element in the viewport |

**Convert IFC To Brick** (in **Brickschema References**) made these entities from the KMU model: the site, building, storeys and spaces, linked by `hasPart`, and the supply air system. Bonsai gives the building, storeys and spaces RealEstateCore classes (`rec:Building`, `rec:Level`, `rec:Room`), which the Brick schema Bonsai loads doesn't place under **Location**, so only the site is listed here. **View Brick Item** reaches the rest through the relations.

![Screenshot fm-10 · Adding and removing relations](images/fm-10-viewport-item.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Relation type | The kind of relation. Empty here: see below |
| 2 | Object | The other entity's name in the active namespace, or the text, for a label |
| 3 | **Add Brick Relation** (+) | Adds the relation. If no such entity exists, *Failed to find this entity!* shows under the row |
| 4 | **Remove Relation** (broken link) | Removes that relation. The entity's type can't be removed |

In Bonsai 0.9.0post1 the relation type list offers only `label`, and only for an entity that has no label yet. Bonsai looks for relations the Brick schema declares as sub-properties of `brick:Relationship`, but the schema it ships declares them as instances (`brick:hasPart a brick:Relationship`), so none are found. Until that's fixed, relations such as `feeds` and `hasLocation` come from **Convert IFC To Brick**, or from a script.

![Screenshot fm-11 · Two lists: locations and systems](images/fm-11-viewport-split.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | List root | On, |
| 2 | Split screen | on, and relations on (the plug, further down): |
| 3 | Root | the class the first list starts from |
| 4 | Second root | and the second's |
| 5 | Second list | The entities of the second root. Here the supply air system |
| 6 | Relation row | With the split screen on, the add-relation row names the entity highlighted in the second list, instead of a field to type one: **Add Brick Relation** relates the first list's entity to it. *No selection* shows if nothing, or a class, is highlighted there |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-viewport"

#### Brickschema References

--8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-brickschema-references-about"

Links IFC elements to Brick entities through an IFC library that points to the `.ttl` file. Starts closed.

![Screenshot fm-12 · A project not saved yet](images/fm-12-references-unsaved.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *No IFC Libraries* | The project needs a file first, |
| 2 | Note | because the library's location is the `.ttl` file |

Once the project is saved, the first message is *No IFC Libraries* with a + to make the library.

![Screenshot fm-14 · The project saved and linked, with space 0.01 selected](images/fm-14-references.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Libraries** | The IFC library for this Brick project |
| 2 | **Convert Brick Project** (+) | Makes a new IFC library for the saved project, named after its file |
| 3 | **Assign Brick Reference** | Links the selected element to the entity highlighted in **Viewport** |
| 4 | **Convert IFC To Brick** | Makes entities for the model's spatial elements (`hasPart` from site down to spaces), its systems, and its distribution elements other than ducts, pipes and fittings: each with `hasLocation` to its space or storey, `hasPart` from its systems, and `feeds` to equipment it's connected to downstream. With a library chosen, each entity is linked to its element. Structural analysis models and zones are left out |
| 5 | References | The selected element's Brick references: the entity's identifier and name |
| 6 | **Unassign Library Reference** (X) | Removes the link |
| 7 | **View Brick Item** | Shows the entity in **Viewport** |

??? info "Buttons and settings"

    --8<-- "reference/facility-management.md:facility-management-operations-brickschema-project-brickschema-references"


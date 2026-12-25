---
shots:
- id: 13-01
  file: images/13-01-demo-library-wal200.png
  kind: ui
  status: manual
- id: 13-02
  file: images/13-02-project-library.png
  kind: ui
  size: [1224, 740]
  status: recipe
  checkpoint: 13-libraries
  crop: [3228, 1425, 3840, 1795]
  teardown: C.restore_panels()
  setup: |
    import os, bonsai
    C.restore_panels()
    library = os.path.join(os.path.dirname(bonsai.__file__), "bim", "data", "libraries", "IFC4 Demo Library.ifc")
    bpy.ops.bim.select_library_file(filepath=library)
    props = bpy.context.scene.BIMProjectProperties
    demo = [e for e in props.library_elements if e.name == "Bonsai Demo Library"][0]
    bpy.ops.bim.change_library_element(element_name=demo.name, breadcrumb_type="LIBRARY", library_id=demo.ifc_definition_id)
    for name in ("IfcTypeProduct", "IfcWallType"):
        bpy.ops.bim.change_library_element(element_name=name, breadcrumb_type="CLASS")
        print(name, [e.name for e in props.library_elements][:8])
    props.active_library_element_index = 0
    C.open_panels(["BIM_PT_project_library"], {"BIM_PT_project_library"})
    C.tab("PROJECT")
    C.properties_width(610)
    C.pscroll_end()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [14 · Libraries, reusable types and occurrences](../v1-5-part-02/014.md).

# 13. Libraries and reusable types

--8<-- "tested-on.md"

In Bonsai you rarely model a wall from nothing. You pick a wall *type*, which carries the thickness, the material layers and the properties, and place occurrences of it. This chapter brings the reference building's first types into the project from a library file: one wall, one slab, one column and one door.

## Concepts

### Why model from types

[Chapter 1](../part-1-foundations/01-bim-and-ifc.md) introduced types and occurrences. A type such as *WAL200* holds everything its occurrences share. Change the type, and every wall of that type follows. Schedules can count by type, and specifications can refer to it by name. A model built from a few well-defined types is easier to check, cost and change than one where every wall is a one-off.

### A library is an IFC file

A Bonsai library is an ordinary IFC file that holds types and the things they need: materials, profiles and styles. Libraries can group their contents into one or more `IfcProjectLibrary` entities. When you append a type, Bonsai copies it and everything it depends on into your project. After that the copy is yours: changing the library later doesn't change the project, and the other way round.

Bonsai ships with several libraries, including:

| Library | Contents |
| --- | --- |
| IFC4 Demo Library | A small set of generic walls, slabs, columns, beams, doors, windows and coverings |
| IFC4 EU Steel, IFC4 US Steel, IFC4 AU Steel | Standard steel sections |
| IFC4 Furniture Library | Furniture |
| IFC4 Entourage Library, IFC4 Landscape Library | Entourage and landscape objects |

IFC2X3 and IFC4X3 versions of the demo library are included too. The drop-down only offers libraries in the same schema as your project.

## Append types from the demo library

Carry on in your file from Chapter 12, or open [`12-georeferenced.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/12-georeferenced.ifc) if you're starting here. Either way, use **Save IFC Project As** now to save it as `13-libraries.ifc` (or a name of your own), so the Chapter 12 file stays as it was.

1. Open *Project Overview › Project Setup › Project Library*.
2. In the drop-down at the top, choose **IFC4 Demo Library**. To use a library file of your own, choose **Custom Library** instead, then click the **folder** icon beside it and browse to the file.
3. The second row shows the file that's loaded, *IFC4 Demo Library - IFC4*. The drop-down under it chooses one of the file's project libraries. This file has one: **Bonsai Demo Library**.
4. The list shows `IfcTypeProduct`. Click the **triangle** beside it to open it, and you'll see one row per type class, with a count on each.
5. Open `IfcWallType`. Click the **paperclip** (append) button on **WAL200**.
6. Click the **back** button (the arrow with a bar, above the list) to return to the classes.
7. Repeat for **FLR200** under `IfcSlabType`, **C1** under `IfcColumnType` and **DT01** under `IfcDoorType`.

![Screenshot 13-01 · The stock IFC4 Demo Library with WAL200 highlighted, then the same row after appending, with its tick](images/13-01-demo-library-wal200.png){ width="760" }

If you use a library of your own instead, the panel looks like this: **Custom Library** in the drop-down, with the **folder** button beside it to pick the file.

![Screenshot 13-02 · The custom route: Custom Library chosen, with the folder button](images/13-02-project-library.png){ width="612" }

A **tick** replaces the paperclip on types already in your project, so you can't append the same one twice by accident. The **diamond** next to it is for *declaring* a type as part of a project library, which matters when you build a library of your own. You don't need it here.

The four types are now in the project's `IfcTypeProduct` collection in the Outliner. They have no occurrences yet. You'll place walls, slabs, columns and doors from them in Part 3.

## What came with the types

Each type brought its material definition:

| Type | Class | Material |
| --- | --- | --- |
| WAL200 | `IfcWallType` | Layer set: one 200 mm layer |
| FLR200 | `IfcSlabType` | Layer set: one 200 mm layer |
| C1 | `IfcColumnType` | Profile set |
| DT01 | `IfcDoorType` | None |

The demo library's layers all use a placeholder material called *Unknown*. That's fine for learning. For a real project, you'd give each type real materials, such as concrete, masonry or insulation, with their own layers. Part 3 covers that.

## The Project Library panel in full

From the top:

| Control | What it does |
| --- | --- |
| Library drop-down | Bonsai's own libraries in your project's schema, and **Custom Library** for a file of your own |
| Folder (**Select Library File**) | Only shown for **Custom Library**. Opens a library file. ++alt++-click reloads the file that's already loaded, after you've changed it outside Blender |
| The loaded file's name and schema | Or *No Library Loaded* |
| **Append Library Element By Query** (paperclip on this row) | Appends every library element that matches a query you type, such as `IfcWallType`, in one go |
| **Save Library File** (export icon) | Writes changes you've made to the library itself, such as declarations, back to the library file |
| Project library drop-down | Which `IfcProjectLibrary` in the file to browse. A file can have several, nested inside each other |
| **+** (**Add Project Library**) | Adds a new project library inside the file. Not offered for IFC2X3 libraries |
| Pencil and **X** | Edit the selected project library's name and other attributes, and its **Parent Library**, or remove it |
| Tree icon (**Show Library Tree**) | Switches the list between the project libraries' hierarchy and a flat list of asset classes |
| Breadcrumb, such as *IfcWallType* or *Top Level Assets*, with back and refresh buttons | Where you are in the list. The back arrow goes up a level, and refresh reloads the list |

Each row of the list has:

| Control | What it does |
| --- | --- |
| Triangle | Opens a class or a sub-library |
| Name | Double-click to rename the element in the library. **Save Library File** keeps the change |
| Number | How many assets are inside |
| Diamond (**Assign Library Declaration**) | Declares the element as part of the selected project library, so other people browsing the file see it in that library. Filled means declared, and clicking again removes the declaration |
| Paperclip (**Append Library Element**) | Copies the element into your project, with everything it needs. ++alt++-click to make new copies of its materials, profiles and styles even if ones with the same name already exist |
| Tick | The element is already in your project |

## Building your own office library

The demo library is a starting point. Most offices keep their own: the wall build-ups, slab types and door types they actually specify, with their standard property sets filled in. A library file is a normal IFC project, so you can build one with everything in this book and load it with the **folder** button.

Two habits help:

- **Keep the library under version control**, like the book's own files, so you can see what changed and when.
- **Append, don't link.** Appended types are a snapshot. When the library improves, update projects on purpose, not by accident.

## Common problems

**There's a tick where the paperclip should be.**
: The type is already in the project. Look for it in the Outliner's `IfcTypeProduct` collection.

**Materials end up duplicated.**
: By default Bonsai reuses materials, profiles and styles that have the same name as ones already in the project. Holding ++alt++ while you click the paperclip turns that off and can create duplicates, so only do it on purpose.

## Checkpoint

[`13-libraries.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/13-libraries.ifc): everything from Chapter 12 plus the types WAL200, FLR200, C1 and DT01 from the IFC4 Demo Library.

Choose **File › Save IFC Project As** and keep `13-libraries.ifc` as your starting point. Expand `IfcTypeProduct` in the Outliner. You should find all four types and **zero placed walls**. An empty plan is a successful result. Keep this model open while you read about types and layers.

## Next

[Part 3 · Building elements](../part-3-building-elements/index.md) starts with [Chapter 14](../part-3-building-elements/14-walls/index.md): the exterior walls.

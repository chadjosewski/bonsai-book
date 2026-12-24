---
shots:
- id: 51-21
  file: ../images/51-21-library-bollard.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-11-library
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    import os
    C.restore_panels()
    C.properties_width(610)
    library = os.path.join(C._project_dir(), "library", "KMU-Library.ifc")
    bpy.ops.bim.select_library_file(filepath=library)
    props = bpy.context.scene.BIMProjectProperties
    kmu = [e for e in props.library_elements if e.name == "KMU Library"][0]
    bpy.ops.bim.change_library_element(element_name=kmu.name, breadcrumb_type="LIBRARY", library_id=kmu.ifc_definition_id)
    for name in ("IfcTypeProduct", "IfcFurnitureType"):
        bpy.ops.bim.change_library_element(element_name=name, breadcrumb_type="CLASS")
        print(name, [e.name for e in props.library_elements][:8])
    props.active_library_element_index = 0
    C.tab("PROJECT")
    C.open_panels(["BIM_PT_project_library"], {"BIM_PT_project_library"})
    C.solo(["BIM_PT_project_library"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()
    C.restore_panels()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [65 · Building reusable procedural assets](../../v1-5-part-08/065.md).

# 51.2 Building your own procedural assets

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-16.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Not every type comes from a manufacturer. The office's own build-ups, a bollard, a planter, a precast step: these you make yourself. This sub-chapter shows three ways, from the most Bonsai-like to the most flexible: Bonsai's own parametric generators, a type written by script with the IfcOpenShell API, and a shape from Geometry Nodes baked into a type. Each ends up in the office library.

## Concepts

### Parametric, scripted, baked

| Way | What you get | Edit it later |
| --- | --- | --- |
| **Bonsai's generators**: layer sets, profiles, doors, windows, stairs, railings | A type whose shape Bonsai rebuilds from parameters it stores in the file (`BBIM_Door`, a layer set, a profile) | In Bonsai, by its parameters |
| **A script** with the IfcOpenShell API | A type with exactly the representations you write: extrusions, mapped items, Body, Axis and Plan | By changing the script and running it again |
| **Geometry Nodes**, baked | A type with a fixed mesh, however clever the node tree was | By changing the node tree and baking again |

Prefer the first. A type Bonsai can rebuild stays editable by anyone who opens the file. Script a type when its shape follows rules Bonsai has no generator for; bake from Geometry Nodes when the shape is sculptural, or repeats in ways a script would find tedious.

### Representations a type can have

A good type has more than a body:

| Representation | Context | For |
| --- | --- | --- |
| **Body** | Model, `MODEL_VIEW` | The 3D shape |
| **Axis** | Model, `GRAPH_VIEW` | A line along the element, for walls, beams and members |
| **Plan** | Plan, `PLAN_VIEW` | A 2D symbol for drawings: a door's swing, a WC's outline |
| **Box** | Model, `MODEL_VIEW` | A simple bounding box, for coordination and fast views |

Occurrences share their type's representations as *mapped items*, so a library type's geometry is stored once however many times it's placed.

## From Bonsai's generators

The office's layered and profiled types are already this kind: `EW-385` is a layer set, `CO-400` a profile set, `D-100-210` a door whose lining and panel Bonsai builds from `BBIM_Door`. To make a new one, duplicate a similar type in the Type Manager and change its parameters, as in Part 3. The window types for the warehouse in [Chapter 46](../../part-7-a-larger-project/46-phasing.md#the-types) are an example: new types, duplicated from the 1928 windows and changed.

## By script: a bollard

A bollard is a cylinder, 150 mm across and 900 mm high. Bonsai has no tool for a cylinder type, so write one. In Blender's *Python Console*, with `KMU-Library.ifc` open:

```python
import bonsai.tool as tool
import ifcopenshell.api.root, ifcopenshell.api.geometry, ifcopenshell.api.material, ifcopenshell.api.project
import ifcopenshell.util.shape_builder, ifcopenshell.util.representation

model = tool.Ifc.get()
bollard = ifcopenshell.api.root.create_entity(model, ifc_class="IfcFurnitureType", name="BL-150",
                                              predefined_type="USERDEFINED")
bollard.ElementType = "BOLLARD"
bollard.Description = "Bollard, precast concrete, 150 diameter, 900 high"

builder = ifcopenshell.util.shape_builder.ShapeBuilder(model)
solid = builder.extrude(builder.circle(radius=0.075), magnitude=0.9)
body = ifcopenshell.util.representation.get_context(model, "Model", "Body", "MODEL_VIEW")
representation = builder.get_representation(body, [solid])
ifcopenshell.api.geometry.assign_representation(model, product=bollard, representation=representation)

concrete = next(m for m in model.by_type("IfcMaterial") if m.Name == "Concrete")
ifcopenshell.api.material.assign_material(model, products=[bollard], material=concrete)
library = model.by_type("IfcProjectLibrary")[0]
ifcopenshell.api.project.assign_declaration(model, definitions=[bollard], relating_context=library)
```

Then save the file and open it again, so Bonsai builds the new type's Blender object. The bollard is now in the library, declared and ready to append.

![Screenshot 51-21 · Project Library on KMU-Library.ifc, browsed to KMU Library › IfcFurnitureType: BL-150, the scripted bollard, listed and ready to append](../images/51-21-library-bollard.png){ width="800" } [Chapter 83](../../part-13-programming-bonsai/83-ifcopenshell-python.md) explains the API in depth, and Chapter 86, in the same part, turns scripts like this into tools with a button.

## A range of sizes by script

A product the office uses in several sizes is one script with a table, not several models. The precast concrete planters for the yard come in three: this makes all of them, each a box with a hollow for the soil, made by subtracting one extrusion from another, and keeps each type's dimensions as properties:

```python
import sys
import ifcopenshell
import ifcopenshell.api.geometry
import ifcopenshell.api.material
import ifcopenshell.api.project
import ifcopenshell.api.pset
import ifcopenshell.api.root
import ifcopenshell.util.element
import ifcopenshell.util.representation
import ifcopenshell.util.shape_builder

SIZES = {"PC-800": (0.8, 0.4, 0.45), "PC-1200": (1.2, 0.5, 0.45), "PC-1600": (1.6, 0.6, 0.6)}   # length, width, height
WALL = 0.06

def planter(model, name, length, width, height):
    """A planter type: a box with a hollow for the soil, and its sizes kept as properties."""
    builder = ifcopenshell.util.shape_builder.ShapeBuilder(model)
    outer = builder.extrude(builder.rectangle(size=(length, width)), magnitude=height,
                            position=(-length / 2, -width / 2, 0.0))
    inner = builder.extrude(builder.rectangle(size=(length - 2 * WALL, width - 2 * WALL)), magnitude=height,
                            position=(-length / 2 + WALL, -width / 2 + WALL, WALL))
    body = ifcopenshell.util.representation.get_context(model, "Model", "Body", "MODEL_VIEW")
    solid = model.createIfcBooleanResult("DIFFERENCE", outer, inner)
    representation = builder.get_representation(body, [solid])
    planter_type = ifcopenshell.api.root.create_entity(model, ifc_class="IfcFurnitureType", name=name,
                                                       predefined_type="USERDEFINED")
    planter_type.ElementType = "PLANTER"
    ifcopenshell.api.geometry.assign_representation(model, product=planter_type, representation=representation)
    pset = ifcopenshell.api.pset.add_pset(model, product=planter_type, name="KMU_Parameters")
    ifcopenshell.api.pset.edit_pset(model, pset=pset, properties={"Length": length, "Width": width,
                                                                  "Height": height, "WallThickness": WALL})
    return planter_type

library = ifcopenshell.open(sys.argv[1])
concrete = next(m for m in library.by_type("IfcMaterial") if m.Name == "Concrete")
declaration = library.by_type("IfcProjectLibrary")[0]
for name, (length, width, height) in SIZES.items():
    if any(t.Name == name for t in library.by_type("IfcFurnitureType")):
        print(name, "is already in the library")
        continue
    t = planter(library, name, length, width, height)
    ifcopenshell.api.material.assign_material(library, products=[t], material=concrete)
    ifcopenshell.api.project.assign_declaration(library, definitions=[t], relating_context=declaration)
    print("added", name, ifcopenshell.util.element.get_pset(t, "KMU_Parameters"))
library.write(sys.argv[1])
```

Run it from a terminal on the library file, `python planters.py KMU-Library.ifc`:

```text
added PC-800 {'Length': 0.8, 'Width': 0.4, 'Height': 0.45, 'WallThickness': 0.06, 'id': 808}
added PC-1200 {'Length': 1.2, 'Width': 0.5, 'Height': 0.45, 'WallThickness': 0.06, 'id': 839}
added PC-1600 {'Length': 1.6, 'Width': 0.6, 'Height': 0.6, 'WallThickness': 0.06, 'id': 870}
```

Run it again and it adds nothing: it checks for each name first, so the script can be run whenever the table grows. The 800 mm planter's concrete is 0.0697 m³, the outer box less the hollow, which a cost schedule reads from the geometry ([Chapter 56](../56-area-measurement.md) does the same for areas).

Two choices in it are worth copying:

- **The body is a boolean**, an `IfcBooleanResult` of two extrusions, not a mesh. It stays exact, small in the file, and readable by any tool, and the geometry engine works out the shape when it's drawn.
- **The parameters are kept as properties**, in `KMU_Parameters`. IFC can't store the script, but it can store its inputs. A later script can read a type's `Length`, `Width` and `Height` and make the type again, or a schedule can list the planters by size without measuring them.

## A plan symbol for the bollard

The bollard has a body and nothing else. In a plan, it's drawn by cutting its body, which gives a circle and no more: a 1:100 site plan wants a recognisable symbol. A type can carry its own, as a second representation in the **Plan** context. [`library/scripts/add_plan_symbol.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/library/scripts/add_plan_symbol.py) gives `BL-150` its outline and a cross:

```python
plan = ifcopenshell.util.representation.get_context(library, "Plan", "Body", "PLAN_VIEW")
builder = ifcopenshell.util.shape_builder.ShapeBuilder(library)
r = 0.075
items = [builder.circle(radius=r),                                         # the outline
         builder.polyline([(-r, 0.0), (r, 0.0)]), builder.polyline([(0.0, -r), (0.0, r)])]   # a cross
representation = builder.get_representation(plan, items)
ifcopenshell.api.geometry.assign_representation(library, product=bollard, representation=representation)
```

```text
[('Model', 'Body', 'SweptSolid'), ('Plan', 'Body', 'Curve2D')]
```

The type now has two representation maps: the 3D body and the 2D symbol. Tested on a copy of the library, with six bollards placed as occurrences of the type, each occurrence got both, as mapped items, and the six shared the type's **two** maps between them. The file validates without errors. That's the point of putting the symbol on the type: draw it once, and every bollard in every project that appends the type has it. Bollards placed before the symbol was added get it too: assigning a representation to a type maps it onto the type's existing occurrences, as a test with one bollard placed first showed.

## Check the library before you publish it

A library is used by people who didn't make it, so check it as they'll rely on it. [`library/scripts/check_library.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/library/scripts/check_library.py) goes through every type and reports what's missing: a declaration in the library, a description, a material, a body (unless a layer or profile set, or Bonsai's door and window parameters, make one), a plan symbol for the kinds of type drawn as symbols, and the class's common property set, such as `Pset_WallCommon`, which IFC4 lets a type carry too:

```text
$ python check_library.py KMU-Library.ifc
IfcColumnType              CO-400         no Pset_ColumnCommon
IfcDoorType                D-100-210      no material
…
IfcFurnitureType           BL-150         no plan symbol; no Pset_FurnitureCommon
…
IfcWallType                EW-385         no Pset_WallCommon
…
18 types; 6 no material, 4 no Pset_SlabCommon, 4 no Pset_WallCommon, 1 no Pset_ColumnCommon, 1 no plan symbol, 1 no Pset_FurnitureCommon, 1 no Pset_MemberCommon, 1 no Pset_PlateCommon
```

Every type is declared and described. Three findings, each a decision rather than a bug:

- **The doors and windows have no material.** Their shapes come from Bonsai's door and window parameters, which don't assign one. A schedule or carbon count that reads materials finds nothing on them. Give each type a constituent set, frame and glazing or leaf, if the project's quantities need it.
- **No type carries its common property set.** The office's practice, from [Chapter 52](../52-advanced-property-sets.md), has been to fill in `Pset_WallCommon` and the others on the project's occurrences. But some of those values belong to the build-up, not to where it's used: `EW-385` is external and has the same thermal transmittance wherever it goes. Moving such values to the type means each project inherits them instead of filling them in.
- **The bollard has no plan symbol** until the script above runs.

### Move what belongs to the type

The second finding can be fixed from the project itself. If a value is the same on every occurrence of a type, it describes the type: `EW-385` is external wherever it's placed. [`library/scripts/type_psets.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/library/scripts/type_psets.py) reads each library type's common property set on all its occurrences in a project model, writes the values that agree everywhere to the type, in a copy of the library, and lists any that differ, which stay where they are:

```text
$ python type_psets.py ../ARC-28-sustainability.ifc KMU-Library.ifc KMU-Library-psets.ifc
CO-400        142 placed  to the type: -
D-100-210      13 placed  to the type: FireRating T30-RS (already: IsExternal False)
D-135-230       4 placed  to the type: FireRating NONE (already: IsExternal True)
DP-100-210     24 placed  to the type: FireRating NONE (already: IsExternal False)
BL-150       not used in the project
…
BW-300          8 placed  to the type: IsExternal True
CW-250         67 placed  to the type: -
EW-385         26 placed  to the type: IsExternal True
IW-100         58 placed  to the type: -
W-135-120       8 placed  to the type: - (already: IsExternal True)
…
5 values moved to types; 0 left on occurrences because they differ
```

Three things to read in it:

- **It moved five values, and nothing disagreed.** The doors' fire ratings and two wall types' `IsExternal` are now on their types. Every door of `D-100-210` is T30-RS, so the next project that uses the library starts with them right, and a change of rating is one edit.
- **The windows' and doors' `IsExternal` was on the type already.** Bonsai's window and door tools put it there, which is why those types didn't appear in the check's list.
- **Most types got nothing, because the project has nothing.** No wall has a fire rating, no slab a `Pset_SlabCommon`, no column `LoadBearing`. That isn't a library problem: those values are the fire engineer's and the structural engineer's decisions, which the architecture model was never given. Run the check on the new copy and it lists two wall types fewer; what it still lists is a set of questions for the engineers, not for the script.

`SKIP` in the script keeps `Reference` and `Status` on the occurrences even when they happen to agree: a reference is each element's own, and phasing ([Chapter 46](../../part-7-a-larger-project/46-phasing.md)) is about where an element stands, not what it is. Review the copy before it replaces the library, as you would any change to the standard.

Run the check whenever the library changes. It belongs beside the library's build script, and in CI with the office's other checks ([Chapter 90](../../part-13-programming-bonsai/90-validation-in-ci.md)).

## From Geometry Nodes: a planter

A planter with a ribbed side and a rounded rim is easy in Geometry Nodes and tedious in a script. Make the node tree on an ordinary Blender object, then bake it:

1. Add a cube, give it a *Geometry Nodes* modifier, and build the planter with its parameters (length, width, height, rib spacing).
2. When it's right, apply the modifier (*Object › Apply › Visual Geometry to Mesh*), so the object is a plain mesh.
3. With it selected, **Add › IFC Element**: **Definition** **IfcElementType**, **Class** `IfcFurnitureType` (or `IfcGeographicElementType` for something planted in the ground), **Representation** **Tessellation From Object**. Name it, for example, `PL-1200`.
4. Add its material and properties, and declare it in the library.

Keep the node tree's `.blend` file in the standard's repository next to the library, so the next size is a parameter change and a bake, not a new model.

## Check your work

| Check | Expected |
| --- | --- |
| `BL-150` | In `KMU-Library.ifc`, declared in `KMU Library`, with a Body of one extruded circle and the material *Concrete* |
| Appending it | Into a project, with **Furniture Tool**, it places a 0.9 m bollard |
| A baked type | A tessellated Body only: no modifier left on the object |
| `BL-150` with a plan symbol | Two representation maps, Model Body and Plan Body; occurrences share them |
| `check_library.py` | 18 types, all declared and described; findings as listed above |

## Common problems

**The script's type doesn't appear in Bonsai.**
: Bonsai builds Blender objects when it loads a file. Save and open it again.

**`StopIteration` on `Concrete`.**
: The library has no material of that name. Append one, or create it with `ifcopenshell.api.material.add_material`.

**The baked type is huge in the file.**
: Geometry Nodes made more faces than the shape needs. Lower the resolution in the node tree before you apply it.

**The planter type is a solid block, with no hollow.**
: The inner extrusion starts below the outer one's base or doesn't overlap it, so the difference subtracts nothing. The inner box must start at the wall thickness above the base, inside the outer box.

**The size script adds the same planters twice.**
: The names in the table changed between runs, so the check didn't find them. Rename the old types, or remove them, before running with new names.

## Next

[Chapter 52](../52-advanced-property-sets.md) goes deeper into property sets.

---
shots:
- id: 51-01
  file: ../images/51-01-cycle-stands.png
  checkpoint: ARC-11-library
  crop:
  - 1100
  - 400
  - 2950
  - 1700
  wait: 3
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    stands = [tool.Ifc.get_object(e) for e in tool.Ifc.get().by_type("IfcFurniture") if (e.Name or "").startswith("Cycle stand")]
    C.select(stands[0])
    p = stands[3].matrix_world.translation
    C.view((p.x + 0.6, p.y, 0.5), azimuth=-30, elevation=25, distance=12, overlays=True)
  project: harbour
  kind: ui
  status: recipe
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [64 · Type libraries, manufacturer content and Revit families](../../v1-5-part-08/064.md).

# 51. Type libraries and manufacturer content

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-16.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Every type in the Rheinhafen Quarter was made in this project. The next project will need most of them again, and so will the colleague at the next desk. In this chapter you'll gather KMU's types into an office library, keep it with the office standard, and bring a manufacturer's product into the model from the IFC file the manufacturer publishes. By the end you'll have the checkpoint `ARC-11-library.ifc`, with eight cycle stands in front of the warehouse.

Two sub-chapters go further: [51.1](1-revit-families.md) converts products that only come as Revit families, and [51.2](2-procedural-assets.md) makes your own types, from Bonsai's generators, by script, and from Geometry Nodes.

## Concepts

### A library is an IFC file of types

An office library is an ordinary IFC file whose content is types, not a building: wall build-ups, slabs, doors, windows, columns, each with its materials, profiles, representations and property sets. An `IfcProjectLibrary` inside it groups them, and each type is *declared* in it. Bonsai's **Project Library** panel ([Chapter 13](../../part-2-project-setup/13-libraries.md#the-project-library-panel-in-full)) browses any such file and appends types from it into the open project.

Appending copies a type with everything it needs. The project then owns its copy: the library can change without touching running projects, and a project can't change the library by accident.

### What appending does, exactly

Appending isn't a link. Bonsai copies the type into the project with everything it refers to: its representation maps and their geometry, its materials and layer or profile sets, its styles and its property sets. Two rules decide what happens when the project already has something similar:

- **Materials, profiles and styles are matched by name.** Append a door whose frame is *Aluminium* into a project that has an *Aluminium* already, and the door uses the project's. That keeps a project from filling up with *Aluminium*, *Aluminium.001* and so on, but it also means the library's *Aluminium* colour doesn't come with it. ++alt++-click the paperclip to copy them regardless.
- **The type itself is matched by GlobalId.** Append a type that's already in the project, and you get back the copy the project already has, unchanged. That's the right behaviour for a running project, whose types may have been adjusted since. It also means that **appending again doesn't update a type** when the library changes: see [When the library changes](#when-the-library-changes).

### What goes in the office library

The types the office specifies again and again, not every type it has ever made. KMU's v1.0 library has 18:

| Kind | Types |
| --- | --- |
| Walls | `EW-385`, `IW-100`, `CW-250`, `BW-300` |
| Slabs | `SL-250`, `RS-280`, `RF-400`, `BS-200` |
| Columns | `CO-400` |
| Doors and windows | `D-100-210`, `DP-100-210`, `D-135-230`, `W-135-200`, `W-135-240`, `W-135-120` |
| Curtain wall | `MU-60x200`, `GL-40` |
| External works | `BL-150`, a bollard made by script ([51.2](2-procedural-assets.md)) |

Project-specific types stay in the project: the warehouse's existing walls, the car park's ramp flights, the curtain wall type with its module.

### Manufacturer content

Many manufacturers publish their products as IFC as well as Revit families. A good download has a type with the product's shape, its material, and `Pset_ManufacturerTypeInformation`: manufacturer, model, article number. Most also have one placed occurrence, at the origin, because the exporting software needed something to export.

Check what you download before it goes in a project: the class and predefined type, the units, the size, how much geometry there is, and what property sets came with it. A bicycle stand of 200,000 triangles, or one exported as `IfcBuildingElementProxy`, costs more later than it saves now.

## Build the office library

The library is a new IFC file, not the project.

1. Start a new project (*File › New › IFC Project*, or the New Project wizard with the IFC4 template), and save it as `KMU-Library.ifc` in the `library` folder of the `kmu-standard` repository ([Chapter 50](../50-office-standard.md#set-up-the-standards-repository)).
2. In *Project Setup › Project Library*, choose **Custom Library** and open the Rheinhafen Quarter's model, `ARC-10-numbered.ifc`.
3. Open `IfcTypeProduct` and append each type in the table above with its paperclip, class by class. Each comes with its materials, profiles and window or door parameters.
4. Add a project library to the library file: choose **Custom Library** again and open `KMU-Library.ifc` itself, click **+** (**Add Project Library**) and name it `KMU Library`.
5. Declare each type in it: click its **diamond**. Then click **Save Library File**.

Commit the library to the repository with the message `Type library v1.0`, and tag the repository `v1.1`.

!!! note "Why declare?"
    A file can hold types that aren't meant for others: test types, or ones you're about to delete. Declaring a type in a project library says it's published. People browsing the library by its tree see only declared types.

## Bring in a manufacturer's product

The brief asks for cycle stands in the external works. The landscape architect chose Radhaus Systeme's *Velo 2*, a galvanised hoop for two bicycles, and the manufacturer publishes it as `RAD-Velo2.ifc` (in the book's example files under `project/harbour/library/manufacturer/`).

### Check the download

Open `RAD-Velo2.ifc` in Bonsai on its own first, and look:

| Check | What you'll find |
| --- | --- |
| The type | `Velo 2`, an `IfcFurnitureType`, predefined type `USERDEFINED`, **ElementType** `BICYCLE_STAND`. IFC4 has no class for a cycle stand, so this is right |
| Units and size | Metres; 0.80 × 0.05 × 1.15 m including 0.25 m set in concrete |
| Geometry | 3 boxes, 24 vertices: light |
| Material | *Steel, hot-dip galvanised* |
| Properties | `Pset_ManufacturerTypeInformation` (article number 100-2048) and the manufacturer's own `RS_Product` |
| The occurrence | One stand at the origin, which you won't need |

### Check it by script

The table above is quicker to fill by script, and the same script works for every download. Run it in a terminal, with IfcOpenShell installed (`pip install ifcopenshell`), or in Blender's Python Console:

```python
import sys
import ifcopenshell, ifcopenshell.geom, ifcopenshell.util.element as U, ifcopenshell.util.unit as UN

f = ifcopenshell.open(sys.argv[1] if len(sys.argv) > 1 else "RAD-Velo2.ifc")
print("Schema:", f.schema, " length unit:", UN.get_project_unit(f, "LENGTHUNIT").Name,
      " scale to metres:", UN.calculate_unit_scale(f))
settings = ifcopenshell.geom.settings()
for t in f.by_type("IfcTypeProduct"):
    print(f"\n{t.is_a()} '{t.Name}', predefined type {U.get_predefined_type(t)}")
    print("  materials:", [m.Name for m in U.get_materials(t)])
    print("  property sets:", list(U.get_psets(t)))
    for rep in (t.RepresentationMaps or []):
        shape = ifcopenshell.geom.create_shape(settings, rep.MappedRepresentation)
        tris = len(shape.faces) // 3
        xs, ys, zs = shape.verts[0::3], shape.verts[1::3], shape.verts[2::3]
        print(f"  {rep.MappedRepresentation.RepresentationIdentifier}: {tris} triangles, "
              f"{max(xs)-min(xs):.3f} x {max(ys)-min(ys):.3f} x {max(zs)-min(zs):.3f} (file units)")
    print("  occurrences in the file:", len(U.get_types(t)))
print("\nProxies:", len(f.by_type("IfcBuildingElementProxy")))
```

Saved as `check_download.py` and run as `python check_download.py RAD-Velo2.ifc`, it prints:

```text
Schema: IFC4  length unit: METRE  scale to metres: 1.0

IfcFurnitureType 'Velo 2', predefined type BICYCLE_STAND
  materials: ['Steel, hot-dip galvanised']
  property sets: ['Pset_ManufacturerTypeInformation', 'RS_Product']
  Body: 36 triangles, 0.800 x 0.048 x 1.150 (file units)
  occurrences in the file: 1

Proxies: 0
```

Thirty-six triangles is about as light as a product gets. As a rule of thumb for street furniture and fittings, a few thousand triangles per type is fine; tens of thousands, repeated a hundred times, is what makes a model slow ([Chapter 95](../../part-14-specialist-domains/95-large-models.md)). The predefined type it prints is the *effective* one: `USERDEFINED` with **ElementType** `BICYCLE_STAND` reads as `BICYCLE_STAND`. Save the script in the standard's `scripts` folder, beside `numbering.py`.

### Append and place it

1. Open your model, `ARC-10-numbered.ifc`.
2. In *Project Library*, choose **Custom Library** and open `RAD-Velo2.ifc`. Open `IfcTypeProduct › IfcFurnitureType` and append `Velo 2`.
3. In *Spatial Decomposition*, set the default container to the site, **Rheinhafen Quarter**: the stands are outside the buildings.
4. Click the **Furniture Tool** (or the **Explore Tool**'s type list), choose `Velo 2`, and add one stand. Set its *Placement* to **X** `60`, **Y** `-1.6`, **Z** `0`, **Rotation Z** `90`, so the hoop runs across the pavement.
5. Add an array: **Count** `8`, **X** `1.2`, **Use Local Space** off. Apply it.
6. Name them `Cycle stand 1` to `8`, and give them **Status** `NEW` ([Chapter 46](../../part-7-a-larger-project/46-phasing.md#status-in-ifc)).

The stands stand in a row 1.6 m in front of the warehouse, between the street and its south wall, 1.2 m apart, which leaves room to wheel a bicycle between them.

![The eight cycle stands, appended from the manufacturer's IFC and placed along the street](../images/51-01-cycle-stands.png)

## When the library changes

A library is never finished. A product gets a new article number, a wall build-up gets thicker insulation, a manufacturer discontinues a door. Because appending copies and matches by GlobalId, none of that reaches a running project by itself, and that's deliberate: a change to a project's types is a design change, made on purpose. There are two kinds.

### Only the data changed

The type's shape and materials are the same, but a property is new or different: an article number, a price, a fire rating. Copy those property sets from the library to the project's type of the same class and name, in the Python Console:

```python
import ifcopenshell, ifcopenshell.api.pset as PS, ifcopenshell.util.element as U
import bonsai.tool as tool

model = tool.Ifc.get()
library = ifcopenshell.open("C:/kmu-standard/library/manufacturer/RAD-Velo2.ifc")   # the new download
NAMES = ("Pset_ManufacturerTypeInformation",)          # the sets to bring up to date

for new in library.by_type("IfcTypeProduct"):
    old = next((t for t in model.by_type(new.is_a()) if t.Name == new.Name), None)
    if old is None:
        continue
    for name in NAMES:
        values = U.get_pset(new, name)
        if not values:
            continue
        values = {k: v for k, v in values.items() if k != "id"}
        pset = U.get_pset(old, name)
        pset = model.by_id(pset["id"]) if pset else PS.add_pset(model, product=old, name=name)
        PS.edit_pset(model, pset=pset, properties=values)
        print(old.Name, name, "updated")
```

It matches by class and name rather than GlobalId, so it also works on a type that came into the project some other way, and it only touches the sets you list. Click on another object and back to see the new values in *Property Sets*.

### The type itself changed

New geometry or a new build-up is a new type, with a new name: KMU's names carry the main size (`EW-385`), so thicker insulation makes `EW-400`. Put the new type in the library beside the old one, and in the project swap the occurrences over:

1. Append `EW-400` to the project from the library.
2. Select one wall of type `EW-385`. In *Object Information › Type*, click **Select Similar Type** (the arrow icon next to the type's name): every `EW-385` wall is selected.
3. Click the **pencil**, choose `EW-400` in the list of wall types, and click the **tick**. Bonsai assigns it to all the selected walls, keeps each wall's offset and direction, and rebuilds them at the new thickness.
4. Check the junctions: a thicker wall moves its faces, so openings and joins near corners may need a look.
5. Remove the old type from the project if nothing uses it any more: *Object Information › Type › Type Attributes*, the **bin** icon. Shift-click deletes its occurrences too, so use a plain click.

If only some walls change, select just those before clicking the tick: the type is assigned to the selection, not to every occurrence.

!!! warning "Don't edit the type in the library and re-append"
    Re-appending a type the project already has gives you the project's copy back, unchanged, and nothing tells you so. Either copy the data across as above, or make a new type.

## Check your model

| Check | Expected |
| --- | --- |
| The library | `KMU-Library.ifc`: 18 types, all declared in `KMU Library`; committed and tagged |
| The stand type | `Velo 2`, with its material and both property sets, once in the model |
| The stands | 8 `IfcFurniture` contained in the site, at y = −1.6, x = 60 to 68.4 |
| No stray occurrence | The download's own stand at the origin isn't in the model |

## Common problems

**I updated the library, appended the type again, and nothing changed.**
: Appending matches the type by GlobalId, so the project kept its own copy. See [When the library changes](#when-the-library-changes).

**The door came in with the project's colour for *Aluminium*, not the library's.**
: Materials and styles are matched by name, and the project's won. That's usually what you want. If the library's look matters, ++alt++-click the paperclip to copy its materials as new ones, then rename them.

**Assigning the new type skipped some elements.**
: Bonsai assigns a type only to elements its class can type: a wall type to walls, a door type to doors. The status bar names the classes it skipped. Deselect them, or choose a type of the right class.

**The appended type came with a second *Concrete* or *Steel*.**
: Append reuses a material with the same name; ++alt++-click forces copies. If a duplicate appeared anyway, the names differ slightly. Rename one and purge the other ([Chapter 57](../57-model-quality.md)).

**The stand is 1000 times too big.**
: The download is in millimetres and your project in metres, or the other way round. Bonsai converts units when appending, so check the download's own units: a file that *says* metres but has millimetre numbers is the manufacturer's error.

**The type isn't in the Furniture Tool's list.**
: Its class is `IfcFurnitureType`, so it's under the Furniture Tool; a proxy type would be under none. Check the class in the download.

## Checkpoint

`ARC-11-library.ifc`: the model with the eight cycle stands, appended from the manufacturer's IFC. `KMU-Library.ifc` is the office library.

## Next

[51.1](1-revit-families.md) converts a product that only comes as a Revit family; [51.2](2-procedural-assets.md) makes types of your own. [Chapter 52](../52-advanced-property-sets.md) goes deeper into property sets.

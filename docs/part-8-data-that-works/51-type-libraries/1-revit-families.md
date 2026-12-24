---
shots:
- id: 51-11
  file: ../images/51-11-mesh-deviation.svg
  kind: diagram
  status: manual
  note: project/harbour/library/scripts/deviation_figure.py, on the manufacturer's OBJ and step_to_mesh.py's meshes at 10, 2 and 0.5 mm
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [64 · Type libraries, manufacturer content and Revit families](../../v1-5-part-08/064.md).

# 51.1 Converting Revit families into IFC types

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-16.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Plenty of manufacturers publish only a Revit family, an `.rfa` file. Bonsai can't open one, and nothing open-source can: the format is Autodesk's own. But a family is rarely the only thing on offer. This sub-chapter shows the two routes from a family to an IFC type in your office library: without Revit, from what's published beside the family, and with Revit, if you or a consultant have it.

## Concepts

### What a family is, and what survives

A Revit family is a small parametric program: geometry driven by parameters and formulas, with *types* that are named sets of parameter values (a door family with types 900 × 2100 and 1000 × 2100). IFC has no parametric geometry. When a family leaves Revit as IFC, each type becomes an `IfcTypeObject` with fixed geometry, and the parameters' values become properties.

| Survives into IFC | Doesn't |
| --- | --- |
| Each family type's geometry, as a fixed shape | The parameters' formulas and constraints |
| Shared parameters, as properties in the sets they're mapped to | Instance-only parameters of the unplaced family |
| Material names (not their appearance in Revit) | Visibility settings and detail levels |
| The category, mapped to an IFC class | Nested families' behaviour |

So the result is a set of fixed types, one per size. That's usually what a library needs anyway: the office specifies a few sizes, not every one.

### The routes

| Route | Needs | Use it when |
| --- | --- | --- |
| **Without Revit**, from the manufacturer's IFC | Nothing | The manufacturer publishes IFC too, as most now do. This is [Chapter 51](index.md#bring-in-a-manufacturers-product)'s route |
| **Without Revit**, from a mesh | Bonsai | Only a mesh is published: OBJ, FBX or DWG 3D |
| **Without Revit**, from STEP | FreeCAD, then Bonsai | Only CAD solids are published, as STEP: common for steel products and fittings |
| **With Revit** | Revit, or a colleague who has it | Only the family exists, and the product matters enough to convert properly |

## Without Revit: from a mesh

Radhaus Systeme also publishes the Velo 2 as `RAD-Velo2.obj`, a plain mesh with no IFC data. Make a type from it, as if the IFC didn't exist.

1. In a scratch Blender scene (or your library file), choose *File › Import › Wavefront (.obj)* and open `RAD-Velo2.obj`. Check its size in the sidebar (++n++): 0.80 × 0.05 × 1.15 m. If it's 800 × 48 × 1150, it's in millimetres: scale it by 0.001 and apply the scale (++ctrl+a++).
2. Check where its origin is: the point you'll place it by. Here it's at ground level, in the middle of the hoop, which is right. If not, set it with *Object › Set Origin*.
3. With the mesh selected, choose **Add › IFC Element**. Set **Definition** to **IfcElementType**, **Class** to **IfcFurnitureType**, **Predefined Type** to **USERDEFINED**, and **Representation** to **Tessellation From Object** with the mesh as the **Object**. **Name** it `Velo 2`. Click **OK**.
4. In *Object Attributes*, set **ElementType** to `BICYCLE_STAND`.
5. Add `Pset_ManufacturerTypeInformation` in *Property Sets*, with **Manufacturer** `Radhaus Systeme GmbH`, **ModelLabel** `Velo 2` and **ArticleNumber** `100-2048`.
6. In *Object Materials*, assign a material, *Steel, hot-dip galvanised*.

The result is the same type as the manufacturer's IFC, made by you. Save it in the office library and declare it ([Chapter 51](index.md#build-the-office-library)).

!!! tip "Cut the mesh down first"
    Manufacturers' meshes are often far too detailed: every screw, every chamfer. Before you make the type, use Blender's *Decimate* modifier, or delete the hidden parts in Edit Mode. A cycle stand needs a few hundred faces, not a hundred thousand.

### The same, by script

A manufacturer with forty products means forty meshes, and the steps above forty times. The same conversion as a script, with `trimesh` to read the mesh (`pip install trimesh`), adds the type straight into the library file:

```python
import sys
import numpy as np
import trimesh
import ifcopenshell
import ifcopenshell.api.geometry
import ifcopenshell.api.material
import ifcopenshell.api.pset
import ifcopenshell.api.root
import ifcopenshell.util.representation

mesh_path, library_path = sys.argv[1], sys.argv[2]
mesh = trimesh.load(mesh_path, force="mesh")
size = mesh.bounds[1] - mesh.bounds[0]
if size.max() > 100:                           # a cycle stand isn't 1150 m tall: it's in millimetres
    mesh.apply_scale(0.001)
    size = size / 1000
print(f"{len(mesh.faces)} triangles, {size[0]:.3f} x {size[1]:.3f} x {size[2]:.3f} m")

library = ifcopenshell.open(library_path)
body = ifcopenshell.util.representation.get_context(library, "Model", "Body", "MODEL_VIEW")
stand = ifcopenshell.api.root.create_entity(library, ifc_class="IfcFurnitureType", name="Velo 2 (from mesh)",
                                            predefined_type="USERDEFINED")
stand.ElementType = "BICYCLE_STAND"
representation = ifcopenshell.api.geometry.add_mesh_representation(
    library, context=body, vertices=[mesh.vertices.tolist()], faces=[mesh.faces.tolist()])
ifcopenshell.api.geometry.assign_representation(library, product=stand, representation=representation)
pset = ifcopenshell.api.pset.add_pset(library, product=stand, name="Pset_ManufacturerTypeInformation")
ifcopenshell.api.pset.edit_pset(library, pset=pset, properties={
    "Manufacturer": "Radhaus Systeme GmbH", "ModelLabel": "Velo 2", "ArticleNumber": "100-2048"})
steel = next((m for m in library.by_type("IfcMaterial") if m.Name.startswith("Steel")), None) \
    or ifcopenshell.api.material.add_material(library, name="Steel, hot-dip galvanised", category="steel")
ifcopenshell.api.material.assign_material(library, products=[stand], material=steel)
library.write(library_path)
print("added", stand.Name, "to", library_path)
```

```bash
python mesh_to_type.py harbour/library/manufacturer/RAD-Velo2.obj harbour/library/KMU-Library.ifc
```

```text
36 triangles, 0.800 x 0.048 x 1.150 m
added Velo 2 (from mesh) to harbour/library/KMU-Library.ifc
```

It does what the steps do, with one check of its own: a mesh more than 100 units long is taken to be in millimetres and scaled, because no product in a library is 100 m long. `add_mesh_representation` makes the same tessellated body that **Tessellation From Object** does. For a folder of meshes, loop over the files and take each product's name and article number from the manufacturer's price list, which is usually a spreadsheet.

Try it on a copy of the library: the type is added each time it runs, so running it twice gives two types.

### What detail costs, measured

"Too detailed" is worth putting numbers to. [`library/scripts/detail_cost.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/library/scripts/detail_cost.py) makes two test projects of 200 cycle stands each, one from the 36-triangle mesh and one from the same mesh subdivided four times, as a manufacturer's model often is. Both were opened in a background Blender with Bonsai 0.9, twice each:

| | Simple | Detailed |
| --- | --- | --- |
| Triangles per stand | 36 | 9,216 |
| IFC file | 0.13 MB | 0.74 MB |
| Time to load | 0.37 to 0.41 s | 0.47 to 0.49 s |
| Meshes in Blender | 1 | 1 |
| Triangles in the scene | 7,236 | 1,852,416 |

Two things don't grow with the stands. The file stores the type's body once and each stand maps it, so 200 detailed stands cost 0.6 MB more, not 200 times the mesh. And Bonsai loads the 200 stands as 200 objects sharing one mesh, so loading takes about the same time.

What grows is what has to be drawn. Every view shows each stand, and the detailed version puts 1.85 million triangles on screen, against 7,236: 256 times as many, for a stand that looks the same from five metres away. That's the cost the library check's limit of 5,000 triangles per type is there to catch, and it's paid in every view, every drawing and every render the product is in, by everyone who opens the model.

### From STEP, through FreeCAD

Makers of steel products, fixings and fittings often publish STEP: the exact solids their own CAD works in, with no faces until something makes them. Blender doesn't read STEP, but FreeCAD does, and it makes the mesh at whatever deviation from the true surface you ask for. That deviation is the decision that matters. The finer it is, the closer the mesh follows each curve, and the more triangles every view has to draw.

The Velo 2 as STEP stands in for a manufacturer's file here: [`make_velo_step.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/library/scripts/make_velo_step.py) builds it in FreeCAD as a 48 × 3 mm tube bent into the hoop, and writes `manufacturer/RAD-Velo2.step`. In FreeCAD's interface:

1. *File › Open*, and choose `RAD-Velo2.step`. Check its size: in the *Part* workbench, *Part › Check geometry* lists the bounding box under its shape content, 800 × 48 × 1150. STEP is nearly always in millimetres, and FreeCAD reads it as such.
2. Switch to the *Mesh* workbench, select the solid, and choose *Meshes › Create mesh from shape*. On the **Standard** tab, set **Surface deviation** to `2 mm` and **Angular deviation** to about `30°`. Click **OK**.
3. Select the new mesh and choose *File › Export*, as *Wavefront OBJ*.
4. In Blender, import the OBJ and make the type from it as in [*Without Revit: from a mesh*](#without-revit-from-a-mesh), scaling by 0.001; or run the script in [*The same, by script*](#the-same-by-script), which notices the millimetres itself.

The same with FreeCAD's own Python, `freecadcmd`, which also prints what each deviation would cost. [`step_to_mesh.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/library/scripts/step_to_mesh.py), from `library/scripts`:

```text
$ freecadcmd step_to_mesh.py --pass ../manufacturer/RAD-Velo2.step 2 RAD-Velo2-from-step.obj
../manufacturer/RAD-Velo2.step: 1 solid(s), 8 faces, 800 x 48 x 1150 (file units)
 Deviation (mm)  Triangles
            0.1      18430
            0.5       4680
            1.0       3432
            2.0       2496
            5.0       1768
           10.0       1664
wrote RAD-Velo2-from-step.obj: 2496 triangles at 2.0 mm
```

Arguments after `--pass` go to the script; without it, `freecadcmd` tries to open them as documents. Three things in the table are worth reading:

- **The count stops falling.** Above 2 mm the angular limit takes over: each bend is cut into segments of at most 0.5 radians, about 30°, however coarse the deviation. Raise that limit too, and a tube becomes a square section.
- **The same product, two ways.** The manufacturer's mesh was 36 triangles, a frame with square corners; the STEP at 2 mm is 2,496, about 70 times as many, and has the bend. At 0.5 mm it's 4,680, just under the library check's limit of 5,000, and at 0.1 mm almost four times the limit. Part of the cost is invisible: STEP models the tube as a tube, so the inside of a 3 mm wall is meshed as finely as the outside.
- **The mesh is inside the solid.** Every triangle lies on or inside the true surface, up to the deviation. At 2 mm the hoop measures 1148.9 mm high and the tube 47.65 mm across, not 1150 and 48; at 10 mm, 1147.1 mm high. Nobody will see 1.1 mm on a cycle stand, but on a product whose size is checked, a rail or a clearance, measure the solid in FreeCAD, not the mesh.

![Diagram 51-11 · The cycle stand's meshes in front view: the manufacturer's 36-triangle frame with square corners, and the STEP meshed at 10 mm (1,664 triangles), 2 mm (2,496) and 0.5 mm (4,680); below each STEP mesh, the top of its bend enlarged, its segments growing shorter as the deviation falls](../images/51-11-mesh-deviation.svg)

Drawn by [`deviation_figure.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/library/scripts/deviation_figure.py). The segments along the bend show what the deviation buys: at 10 mm the top of the hoop is visibly a polygon, at 2 mm only up close, and at 0.5 mm not at all at the scale of a drawing.

FreeCAD's mesh isn't closed either: each face of the solid is meshed on its own, and the seams between them aren't joined. Blender draws it the same, but a volume worked out from it is unreliable. Take quantities from the product's data sheet or from `Pset_ManufacturerTypeInformation`, not from the mesh.

!!! note "FreeCAD can write IFC too"
    FreeCAD's BIM workbench can export the solid to IFC directly. It then decides the body's representation itself, and Bonsai meshes whatever it gets at its own settings when it loads it. The mesh route above keeps the deviation in your hands, where the table shows what it costs.

### DWG, FBX and SAT

| Format | How to bring it in |
| --- | --- |
| FBX | *File › Import › FBX*, then as above |
| DWG 3D solids | Convert to an IFC or a mesh in a CAD tool first; Blender doesn't read DWG solids |
| SAT (ACIS) | Needs a CAD tool that reads ACIS; FreeCAD doesn't. Ask the manufacturer for STEP, which most can export |
| STEP | FreeCAD, as [below](#from-step-through-freecad) |

## With Revit

If you have Revit, or a consultant does, export the family properly:

1. Load the family into an empty project and place one of each type you need, in a row.
2. Check the family's **IFCExportAs** and **IFCExportType** parameters, or the category mapping in *File › Export › Options › IFC Options*: a cycle stand should export as `IfcFurnishingElement` (with Revit's IFC4 exporter, `IfcFurniture`), not as a proxy.
3. Map the shared parameters you want into property sets, with a user-defined property set file.
4. Export IFC4 Reference View or Design Transfer View, with **Export element types** on.
5. In Bonsai, open the export, check it as in [Chapter 51](index.md#check-the-download), and append the types you want into the library. Leave the placed occurrences behind.

The export brings one type per family type, each with its own geometry. A batch tool that does this for a folder of families is planned for the book's example tools.

## Check the library

Whichever route a type came by, the library should be checked as a whole before anyone uses it: every type's class, its size, how detailed it is, its material and its maker. This lists them:

```python
import sys
import numpy as np
import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as U
import ifcopenshell.util.representation as R

MAX_TRIANGLES = 5000
library = ifcopenshell.open(sys.argv[1])
settings = ifcopenshell.geom.settings()
print(f"{'Type':<24}{'Class':<22}{'Triangles':>10}  {'Size (m)':<20}{'Material':<10}Maker")
for t in sorted(library.by_type("IfcTypeProduct"), key=lambda t: t.Name or ""):
    body = R.get_representation(t, "Model", "Body", "MODEL_VIEW")
    triangles, size, warn = "", "", []
    if body is not None:
        shape = ifcopenshell.geom.create_shape(settings, body)
        n = len(shape.faces) // 3
        extent = np.ptp(np.array(shape.verts).reshape(-1, 3), axis=0)
        triangles, size = str(n), " x ".join(f"{v:.2f}" for v in extent)
        if n > MAX_TRIANGLES:
            warn.append("too detailed")
        if extent.max() > 20:
            warn.append("millimetres?")
    if t.is_a("IfcBuildingElementProxyType"):
        warn.append("proxy")
    maker = U.get_pset(t, "Pset_ManufacturerTypeInformation", "Manufacturer") or ""
    material = "yes" if U.get_material(t) else "none"
    print(f"{t.Name:<24}{t.is_a():<22}{triangles:>10}  {size:<20}{material:<10}{maker}"
          + (f"  ← {', '.join(warn)}" if warn else ""))
```

```text
Type                    Class                  Triangles  Size (m)            Material  Maker
BL-150                  IfcFurnitureType             108  0.15 x 0.15 x 0.90  yes
BS-200                  IfcSlabType                                           yes
…
D-100-210               IfcDoorType                  164  1.05 x 0.27 x 2.12  none
…
Velo 2 (from mesh)      IfcFurnitureType              36  0.80 x 0.05 x 1.15  yes       Radhaus Systeme GmbH
W-135-120               IfcWindowType                108  1.35 x 0.10 x 1.20  none
```

Read the columns, not just the warnings. The layered types, walls and slabs, have no body of their own, because their geometry comes from each occurrence's layers; they have a material, their layer set. The doors and windows have bodies but no material: Bonsai's door and window types take their look from the elements' styles, so a material schedule would miss them. That's worth adding to the office standard's library rules. And only the manufacturer's product has a maker: the office's own types, like the bollard of [51.2](2-procedural-assets.md), don't need one.

The two warnings the script gives are the ones that catch converted products: more than 5,000 triangles, which slows every view the product appears in, and a size over 20 m, which is a mesh in millimetres that wasn't scaled.

## Check your work

| Check | Expected |
| --- | --- |
| The type | `Velo 2`, `IfcFurnitureType`, **ElementType** `BICYCLE_STAND`, with a tessellated body |
| Size | 0.80 × 0.05 × 1.15 m, its origin at ground level in the middle of the hoop |
| Data | `Pset_ManufacturerTypeInformation` filled in; a material assigned |

## Common problems

**The type has no body when placed.**
: The mesh object was deleted before Bonsai used it, or **Representation** wasn't **Tessellation From Object**. Make the type again from the mesh.

**The stand appears rotated 90° about X.**
: The mesh came Y-up. Blender's OBJ importer has **Up Axis** and **Forward Axis** options: set them to match the file, here **Z** up.

**The script's type is a thousand times too big.**
: The mesh was in millimetres but under 100 units in its largest dimension, a small part such as a fixing, so the script didn't scale it. Pass the scale explicitly for such products.

**The library check lists the type twice.**
: The conversion script ran twice on the same library. Delete one in Bonsai's type manager, or remove it with `ifcopenshell.api.root.remove_product`.

## Next

[51.2](2-procedural-assets.md) makes types that aren't anyone's product: your own.

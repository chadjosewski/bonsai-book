---
shots:
- id: ew340-section
  file: images/ew340-section.svg
  kind: diagram
  status: manual
  note: EW-340 layer order and nominal thicknesses in project/kmu/14-walls.ifc
- id: 24-01
  file: images/24-01-coloured-model.png
  kind: ui
  size: [980, 720]
  status: recipe
  checkpoint: 24-materials
  crop: [1215, 539, 2731, 1653]
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
        o.hide_set(False)   # a previous shot may have hidden things
    bpy.context.view_layer.objects.active = None
    for e in tool.Ifc.get().by_type("IfcSpace"):
        o = tool.Ifc.get_object(e)
        if o:
            o.hide_set(True)
    C.restore_panels()
    C.properties_width(610)
    C.view((9, 6, 4.5), azimuth=-26, elevation=18, distance=30, overlays=True)
- id: 24-02
  file: images/24-02-material-style-and-psets.png
  kind: ui
  size: [1224, 1452]
  status: recipe
  checkpoint: 24-materials
  crop: [3228, 350, 3840, 1076]
  teardown: bpy.ops.bim.disable_editing_material()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    f = tool.Ifc.get()
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(610)
    bpy.ops.bim.load_materials()
    p = bpy.context.scene.BIMMaterialProperties
    for category in ("block", "concrete"):
        bpy.ops.bim.expand_material_category(category=category)
    mat = next(m for m in f.by_type("IfcMaterial") if m.Name == "Reinforced concrete")
    idx = next(i for i, m in enumerate(p.materials) if m.ifc_definition_id == mat.id())
    p.active_material_index = idx
    bpy.ops.bim.enable_editing_material(material=mat.id())
    C.pscroll(-3000)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [15 · Materials, layers and profiles before the first wall](../v1-5-part-02/015.md) · [29 · Auditing types, occurrences and material assignments](../v1-5-part-04/029.md).

# 24. Materials, layers and profiles

--8<-- "tested-on.md"

Stay in `13-libraries.ifc`. WAL200 has one layer, 200 mm thick, with the placeholder material `Unknown`. C1 has a 500 × 600 mm rectangular profile. Neither needs a placed object for you to read its definition.

## Read a section before you draw

### IFC materials and Blender materials

| | IFC material (`IfcMaterial`) | Blender material |
| --- | --- | --- |
| What it describes | What something is made of: concrete, mineral wool | How a surface looks when drawn or rendered |
| Saved in | The IFC file | The `.blend` file |
| Seen by other software | Yes | No |

Bonsai links the two. An IFC material can have a *surface style* (`IfcSurfaceStyle`), which records its colour and, optionally, how it renders. Bonsai shows that style in the Viewport by creating a matching Blender material. Edit the IFC style and the Blender material follows. If you edit the Blender material directly, nothing reaches the IFC.

### Material sets

Compare the two library types with the assemblies you’ll make later.

| Set | What the type gives you | What a placed element adds |
| --- | --- | --- |
| `IfcMaterialLayerSet` | WAL200 gives you one layer. EW-340 will have four. | The side of the line, direction and starting offset |
| `IfcMaterialProfileSet` | C1 defines a rectangular cross-section. | A length and a cardinal point locating the section against the axis |
| `IfcMaterialConstituentSet` | Named parts such as frame and glazing | The shape in which those parts occur |

![From the exterior reference face, render occupies 0–10 mm, mineral wool 10–150, masonry 150–325 and plaster 325–340.](images/ew340-section.svg){ width="850" }

Read from the exterior face towards the room. Render takes the first 10 mm. Add 140 mm of wool and the masonry starts at 150 mm. The 175 mm masonry ends at 325 mm. The last 15 mm is plaster. The line stays fixed while the wall grows towards the room. These are the proposed EW-340 layers. **Leave WAL200 at 200 mm.**

Now imagine looking down C1’s axis. With the centre as the cardinal point, the two pairs of faces lie 250 and 300 mm either side of the axis. Anchor a corner instead and two faces run through the axis. Changing the anchor shifts the section while its dimensions stay the same.

Keep the library checkpoint for [the first wall](../part-3-building-elements/14-walls/index.md). The [material audit](#add-surface-styles) comes after the building is modelled.

## Add surface styles

Continue from the checked [`23-types.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/23-types.ifc). Use **Save IFC Project As** to create `24-materials.ifc`. The ten named materials are ready for styles.

1. Open *Geometry and Materials › Styles* and click the **load** icon. The style type drop-down should read `IfcSurfaceStyle`.
2. Click **+**. Enter a **Name**, pick a **Colour**, and click **Save New Style**.
3. Repeat until you have one style per material:

| Style | Colour (RGB) | For material |
| --- | --- | --- |
| Render | 0.93, 0.90, 0.84 | Render |
| Mineral wool | 0.90, 0.80, 0.45 | Mineral wool |
| Masonry | 0.86, 0.84, 0.78 | Calcium silicate masonry |
| Plaster | 0.96, 0.96, 0.94 | Gypsum plaster |
| Concrete | 0.62, 0.62, 0.60 | Reinforced concrete |
| Screed | 0.70, 0.69, 0.66 | Cement screed |
| Tiles | 0.78, 0.72, 0.62 | Ceramic tiles |
| EPS | 0.95, 0.95, 0.97 | EPS insulation |
| Membrane | 0.20, 0.20, 0.22 | Bituminous membrane |
| Gravel | 0.55, 0.54, 0.50 | Gravel |

The colours are a matter of taste. Many offices have a standard palette, so drawings from different projects look alike. Use yours.

### The Styles panel in full

Collapsed, the panel lists how many styles of each kind the project has, with a load icon on each: **IfcSurfaceStyle** for surfaces, plus **IfcCurveStyle**, **IfcFillAreaStyle** and **IfcTextStyle**, which drawings use (Part 5). Loaded, it shows the list and a row of buttons for the highlighted style:

| Button | What it does |
| --- | --- |
| **+** | Starts a new style: a **Name**, for surface styles a **Class** and **Colour**, then **Save New Style** |
| Duplicate | Copies the style |
| Arrow (**Select By Style**) | Selects every element that uses it |
| Brush (**Assign Style To Selected**) | Gives the style to the selected elements' shapes directly. Usually it's better to give it to a material, as below |
| UV (**Save UV To Style**) | Stores the active object's texture coordinates with the style's texture |
| Pencil | Edits the style |
| **X** | Deletes it |

A surface style is made of up to six parts, each added and edited with its own button:

| Part | What it holds |
| --- | --- |
| **Shade** | A colour and transparency. Every viewer understands it, so give every style one |
| **Render** | Colour, transparency and how light reflects, for rendering |
| **Texture** | Image textures |
| **Lighting** and **Refract** | Lighting and refraction values for specialist software |
| **External** | A link to a material in a `.blend` file, for rendering in Blender ([Chapter 42](../part-6-model-to-site/42-visualization-in-cycles/index.md)) |

The drop-down with a refresh button at the top chooses which part the Viewport shows (**Shading** or **External**) and updates the selected elements, or every style with ++shift++-click. When a style has both, two more buttons appear: one makes a **Shade** from the external material's colour, and one switches all styles between *Flat* (the IFC colour) and *Pretty* (the external material).

## Assign the styles to the materials

1. In *Geometry and Materials › Materials*, click the **load** icon to show the materials, grouped by category. Expand the categories.
2. Click a material, for example **Reinforced concrete**, and click the **style** icon (the shaded sphere) in the toolbar above the list.
3. Choose the **Concrete** style and click **Assign Style**.
4. Repeat for the other nine materials.

The style appears under the list as a row reading *Model · Body · MODEL_VIEW · Concrete*. That's the representation context the style applies to. The number on the right of each material in the list is how many elements use it.

The Viewport updates to show the new colours.

![Screenshot 24-01 · The reference building with styled materials](images/24-01-coloured-model.png){ width="490" }

## Add physical properties

Energy, acoustic and structural calculations need to know more than a material's name. IFC has standard property sets for materials. The two most often asked for:

| Property set | Property | Unit (SI) |
| --- | --- | --- |
| `Pset_MaterialCommon` | **MassDensity** | kg/m³ |
| `Pset_MaterialThermal` | **ThermalConductivity** | W/(m·K) |

1. With a material highlighted in the list, click the **edit** icon (pencil). The **Material Property Sets** panel appears below the list.
2. Choose `Pset_MaterialCommon` in its drop-down and click **+**. Enter **MassDensity** and save.
3. Add `Pset_MaterialThermal` the same way and enter **ThermalConductivity**.

![Screenshot 24-02 · Reinforced concrete: its style and its two material property sets](images/24-02-material-style-and-psets.png){ width="612" }

The reference project uses these typical design values:

| Material | MassDensity (kg/m³) | ThermalConductivity (W/(m·K)) |
| --- | --- | --- |
| Render | 1800 | 0.87 |
| Mineral wool | 30 | 0.035 |
| Calcium silicate masonry | 1800 | 0.99 |
| Gypsum plaster | 1200 | 0.51 |
| Reinforced concrete | 2400 | 2.3 |
| Cement screed | 2000 | 1.4 |
| Ceramic tiles | 2300 | 1.3 |
| EPS insulation | 20 | 0.035 |
| Bituminous membrane | 1100 | 0.23 |
| Gravel | 1700 | 2.0 |

!!! warning "Use real values on real projects"
    These are generic textbook values, chosen to be plausible. Thermal conductivity in particular varies a lot between products and is usually set by national standards and declared values. Take real values from the product's declaration of performance or your national tables.

!!! note "Units"
    The values above are in SI units. The reference project has no mass unit, because [Chapter 9](../part-2-project-setup/09-schemas-units-templates/index.md) left **Mass Unit** at *None*. If another program misreads the densities, add kilograms in *Project Overview › Geometry › Units*.

## The Object Materials panel in full

[Chapter 7](../part-1-foundations/07-exploring-a-model/index.md) showed how to read *Properties › Geometry and Materials › Object Materials*, and Part 3 used it to build layer and profile sets. This section lists every state and button the panel has.

**When nothing is assigned.** The panel shows two drop-downs and a **+**:

- The first chooses the kind of assignment: **IfcMaterial**, **IfcMaterialConstituentSet**, **IfcMaterialLayerSet**, **IfcMaterialProfileSet** or **IfcMaterialList**. An IFC2X3 project offers only **IfcMaterial**, **IfcMaterialLayerSet** and **IfcMaterialList**.
- The second chooses the material or set to assign.
- **+** (**Assign Material**) assigns it to the selected elements.

If the project has no materials yet, the panel reads **No Materials Available**, and its **+** adds a new material.

**When the material comes from the type.** A row with a chain icon reads **Inherited Material:** and the name of the type's material. If the occurrence has a material of its own that replaces the type's, the row reads **Inherited Material Is Occurrence Overridden** instead.

**When a material is assigned.** The first row names the IFC class of the assignment, such as *IfcMaterialLayerSetUsage*. Its buttons are:

| Button | What it does |
| --- | --- |
| Magnifier | Finds the material or set in the *Materials* panel |
| Pencil | Starts editing the assignment |
| **X** (**Unassign Material**) | Removes the material from the element |

For a single material, the panel shows only its name. Click the name to select every element made of it. While you edit, the name becomes a drop-down, so you can swap the material.

**While editing a set.** The tick saves the changes and the cross discards them. The panel then shows, from top to bottom:

1. The set's attributes (**LayerSetName**, **Description** and so on) and, for a set *usage*, the usage attributes, such as **OffsetFromReferenceLine** for a layer set or **CardinalPoint** for a profile set.
2. For layer sets on walls and slabs, a **BBIM_MaterialLayer Pset** box. Tick **Use Custom Offset** to place the layers from a named reference instead of the raw offset. Then choose the **Reference** (**EXTERIOR**, **CENTER** or **INTERIOR** for walls; **TOP**, **MIDDLE** or **BOTTOM** for slabs) and type the **Custom Offset** from it.
3. A heading (**Material Layers**, **Material Profiles**, **Material Constituents** or **Material List Items**) over a box with the items. Its top row has a material drop-down and **+** to add an item. For a profile set there's also a profile drop-down. If the project has no profiles, the row reads **No Profiles Available**, and its **+** adds one.
4. Grey **Interior** and **Exterior** labels for a wall, or **Top** and **Bottom** for a slab, above and below the layers. They show which side is which.

Each item row has these buttons:

| Button | What it does |
| --- | --- |
| Up and down arrows | Move the item one place up or down in the set |
| Magnifier (profile sets) | Finds the item's profile in the *Profiles* panel |
| Italic *I* (profile sets) | Edits the profile's own attributes, such as its dimensions |
| Pencil | Edits the item: its attributes (for a layer, **LayerThickness**, **Name** and the rest), its **Material** and, for a profile set, its **Profile**. **Save Changes** keeps them |
| Duplicate (layer sets) | Copies the layer, with its material and thickness |
| **X** | Removes the item from the set |

An *IfcMaterialList* has no pencil: its items are only materials, so you add, reorder and remove them.

Edits to a set change every element that uses it. Elements whose set comes from a type change with the type.

## Properties on layers and profiles

Sometimes a property belongs to one *use* of a material, not to the material in general: the thickness tolerance of one particular screed layer, say. Bonsai lets you add property sets to individual layers, profiles and constituents in *Object Materials › Material Set Item Property Sets*. For the reference building, material-level properties are enough.

## Common problems

**The colour changed in Blender but not in other software.**
: You edited the Blender material, not the IFC style. Edit the style in *Styles* (pencil icon), and use **Shade** to change its colour.

**The Material Property Sets panel doesn't appear.**
: Click the material, then its **edit** icon. The panel only appears while you're editing a material.

## Checkpoint

[`24-materials.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/24-materials.ifc): the audited `23-types.ifc` model plus ten surface styles, one per material, and `Pset_MaterialCommon` and `Pset_MaterialThermal` on every material.

Reopen `24-materials.ifc`. Check that the same twelve walls remain on their three storeys. Pick one and follow its material usage to EW-340. Find the 140 mm mineral wool and read its conductivity of 0.035 W/(m·K). A colour in the Viewport alone cannot confirm the thermal data.

## Next

[Chapter 25](25-property-sets/index.md) adds properties to the elements and types themselves.

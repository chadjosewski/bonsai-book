---
shots:
- id: 34-01
  file: images/34-01-qto-panel.png
  kind: ui
  size: [1219, 1070]
  status: recipe
  checkpoint: 34-quantities
  crop: [3226, 290, 3836, 825]
  setup: |
    for o in bpy.context.selected_objects:
        o.select_set(False)
    bpy.context.scene.BIMQtoProperties.fallback = True
    C.tab("SCHEDULING")
    C.properties_width(610)
- id: 34-02
  file: images/34-02-quantities-by-type.png
  kind: ui
  size: [700, 220]
  status: recipe
  checkpoint: 34-quantities
  svg: schedules/quantities-by-type.svg
  px_per_mm: 5
  setup: |
    import os
    from bonsai.bim.module.drawing import scheduler
    # The export's Generate SVG step: the schedule from quantities-by-type.ods drawn as an SVG table.
    schedules = os.path.join(C._project_dir(), "schedules")
    scheduler.Scheduler().schedule(os.path.join(schedules, "quantities-by-type.ods"),
                                   os.path.join(schedules, "quantities-by-type.svg"))
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [41 · Quantity take-off and measurement rules](../v1-5-part-06/041.md).

# 34. Quantity take-off

--8<-- "tested-on.md"

A model that knows its own geometry can measure itself. In this chapter you'll calculate base quantities for every element in the reference building, see what they mean and where they can mislead, and export a quantity summary by type: the first thing a cost planner asks for.

## Concepts

### Base quantities

IFC defines a standard quantity set for most element classes, named `Qto_<Class>BaseQuantities`: `Qto_WallBaseQuantities`, `Qto_SlabBaseQuantities` and so on. Each lists the quantities that class should carry:

| Class | Main quantities |
| --- | --- |
| Wall | Length, Height, Width, Gross/Net side area, Gross/Net volume, weight |
| Slab | Width, Length, Depth, Gross/Net area, Gross/Net volume, perimeter, weight |
| Column, Beam | Length, surface areas, Gross/Net volume, weight |
| Covering | Gross/Net area, Width (thickness) |
| Space | Floor, ceiling and wall areas, perimeter, height, volume |
| Door, Window | Width, Height, Area, Perimeter |

Bonsai calculates them from the geometry with a **rule set** from IfcOpenShell's quantity engine, `ifc5d`. Like all property sets, they're stored in the IFC file, so anyone receiving the model gets them.

### Gross and net

**Gross** is the element as if it had no openings; **net** is with openings taken out. For the ground floor's front wall:

| Quantity | Value |
| --- | --- |
| GrossSideArea | 69.10 m² |
| NetSideArea | 53.44 m² |
| Difference | 15.66 m² |

The difference is exactly the openings: two windows at 2.4 × 2.4 m and the door at 1.8 × 2.3 m. Measure and price in net quantities, unless your measurement standard says otherwise.

### Weights come from materials

The weight quantities (`GrossWeight`, `NetWeight`) multiply each layer's volume by its material's `MassDensity`. That's the density you entered in [Chapter 24](../part-4-data/24-materials-layers-profiles.md#add-physical-properties). The front wall weighs 18.1 t net.

Every layer needs a density. If even one layer's material has none, the element gets no weight at all, not a smaller one: take the 1,800 kg/m³ masonry density away from EW-340 and its walls lose their weights entirely. So when a weight is missing, look for a material without **MassDensity** first. After adding one, run the take-off again with the affected elements selected, and check that **NetWeight** now appears in their `Qto_…BaseQuantities` set. A weight that's present but older than your last material change is stale: run the take-off again whenever densities change.

## Run the take-off

If you're starting here, open [`33-schedules.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/33-schedules.ifc).

1. Open the **Costing and Scheduling** tab. In **Quantity Take-off**, the panel says *Quantifying All Objects* when nothing is selected. Select elements first to quantify only those.
2. Leave the rule set at **IFC4 Base Quantities - IfcOpenShell**.
3. Click the round toggle on the right of the rule set to turn on **fallback**.
4. Leave the target units at their defaults, the project's units.
5. Click **Perform Quantity Take-off**.

![Screenshot 34-01 · The Quantity Take-off panel, with fallback on](images/34-01-qto-panel.png){ width="610" }

Bonsai reports *Quantities are calculated for 46 elements. 1 of them were not quantified*. Select any element and look at *Object Information › Quantity Sets* to see its results.

### The two rule sets, and fallback

| Rule set | Geometry engine | Notes |
| --- | --- | --- |
| **IFC4 Base Quantities - IfcOpenShell** | IfcOpenShell | The default. Leaves some quantities empty, including all door quantities and railing length |
| **IFC4 Base Quantities - Blender** | Blender | Fills those in, measuring the Blender mesh |

With fallback on, elements the first rule set can't quantify are passed to the second. Without it, the first run on the reference building leaves out the door and the railing.

The one element left is the shop counter. `IfcFurniture` has no standard base quantity set, so there's nothing to calculate. That's expected.

## Check what was measured

Quantities are measurements of geometry, and geometry isn't always what a schedule means:

| Element | Quantity | Measured | Attribute | Why |
| --- | --- | --- | --- | --- |
| Door D01 | Width | 1.85 m | `OverallWidth` 1.80 m | The measurement includes the frame |
| Door D01 | Area | 5.26 m² | 1.80 × 2.30 = 4.14 m² | The largest side face, including frame and lining |
| Window W01 | Area | 6.35 m² | 2.40 × 2.40 = 5.76 m² | As for the door |

For doors and windows, schedule the **attributes** `OverallWidth` and `OverallHeight`, as [Chapter 33](../part-5-documentation/33-schedules.md) does. Use the base quantities for walls, slabs, structure and finishes, where the geometry *is* the quantity.

!!! warning "Quantities don't update themselves"
    Base quantities are stored values, calculated when you click the button. Move a wall and its `NetSideArea` stays where it was. Run the take-off again after any geometry change, and before every cost estimate or schedule export.

## Layered elements and finishes

A wall's base quantities describe the whole wall. They don't split its 340 mm into render, insulation, masonry and plaster. To price those separately, derive the layer quantities:

- **Areas:** each layer's area equals the wall's side area. The 566 m² of external wall is also 566 m² of render and 566 m² of plaster, near enough.
- **Volumes:** a layer's volume is that area times the layer's thickness, from the layer set in [Chapter 24](../part-4-data/24-materials-layers-profiles.md).

Finishes modelled as **coverings** are different: each covering is its own element with its own quantities. That's why the reference building models its floor finishes and roof build-up as coverings in [Chapter 20](../part-3-building-elements/20-coverings-and-finishes.md): their areas come straight out.

## Export quantities by type

A cost planner wants totals per type, not 46 rows. Use the spreadsheet export from Chapter 33 with **grouping**:

1. In *Quality and Coordination › Collaboration › Spreadsheet Import/Export*, add one search group per class: `IfcWall`, `IfcSlab`, `IfcColumn`, `IfcBeam`, `IfcCovering`.
2. Add the columns, with grouping from **Show Grouping**:

    | Query | Header | Group | Formatting |
    | --- | --- | --- | --- |
    | `class` | Class | Group | |
    | `type.Name` | Type | Group | |
    | `/Qto_.*BaseQuantities/./Net(Side)?Area/` | Net area (m²) | Sum | `round({{value}}, 0.1)` |
    | `/Qto_.*BaseQuantities/.NetVolume` | Net volume (m³) | Sum | `round({{value}}, 0.01)` |
    | `/Qto_.*BaseQuantities/.NetWeight` | Net weight (kg) | Sum | `round({{value}}, 1)` |

3. Export as `schedules/quantities-by-type.ods`, with **Generate SVG** ticked.

Rows with the same value in every **Group** column are merged into one, and the **Sum** columns are added up. The patterns in the queries read whichever quantity set an element has: a wall's `NetSideArea` and a slab's `NetArea` land in the same column.

![Screenshot 34-02 · Quantities by type for the reference building](images/34-02-quantities-by-type.png){ width="560" }

The settings are in the repository as [`quantities-by-type.json`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/schedules/quantities-by-type.json); load them with **Load CSV Settings**.

Read the table with the measurement rules in mind:

- **Slabs, 856 m².** Four slabs of 18 × 12 m would be 864 m². The 8 m² difference is the stair opening in the Level 1 slab.
- **Floor finish FL-80, 580 m².** It's the net floor area of three storeys, less the stair opening on Level 1.
- **Zeros.** Columns and beams have no "net area" quantity, and coverings have no volume or weight quantities. A zero means "not measured", not "nothing there".

## The Costing and Scheduling quantity panels in full

The **Costing and Scheduling** tab has four quantity panels.

### Quantity Take-off

| Control | What it does |
| --- | --- |
| *Quantifying All Objects* / *Quantifying N Selected Objects* | Says what the take-off will measure |
| Rule set drop-down | *IFC4 Base Quantities - IfcOpenShell* or *- Blender*. An IFC4X3 project gets the IFC4X3 rule sets instead |
| Round toggle | **Fallback To Other Calculators**: try the other calculator for whatever the chosen one can't measure |
| **Target Units** | **Length**, **Area**, **Volume**, **Mass** and **Time**: write quantities in these units instead of the project's. Leave them empty to use the project's units |
| **Perform Quantity Take-off** | Measures and writes the base quantity sets |

### Manual Quantification

Writes one quantity, measured one way, to the selected elements: useful for a quantity no rule set provides.

1. Choose a **Calculator**, *IfcOpenShell* or *Blender*.
2. Choose a **Function**. *Gross* functions measure the element without its openings, *net* ones with them: for example *net_get_side_area*, *gross_get_volume* or *get_stair_length*.
3. If the function returns a measured value, a unit drop-down appears for it.
4. Type the quantity set and quantity names, such as `Qto_WallBaseQuantities` and `NetSideArea`, or your own.
5. Click **Calculate Single Quantity**.

### Simple Quantity Calculator

Quick measurements of meshes that aren't written anywhere. The answer appears in the **Results** box, ready to copy.

| Button | Measures |
| --- | --- |
| **Calculate Circle Radius** | The radius of a circle through the selected vertices, in Edit Mode |
| **Calculate Edge Lengths** | The total length of the selected edges |
| **Calculate Face Areas** | The total area of the selected faces |
| **Calculate Object Volumes** | The volume of the selected objects |
| **Calculate Formwork Area** | Every exposed surface except the top, with touching objects merged first, so their shared faces don't count |
| **Calculate Side Formwork Area** | The vertical faces only: no top or bottom |

### Parametric Cost Relationships

For the selected element, lists each cost item whose quantity is linked to it ([Chapter 35](35-cost-schedules.md)): the cost item's name, and the quantity's name, value and type. With nothing selected it reads **No Selected Object**; with no links, **No Related Cost Item**.

## Common problems

**An element has no quantities.**
: Its class may have no standard quantity set (furniture), or the rule set leaves it empty. Turn on fallback, and check the report at the bottom of the window.

**Quantities are out of date.**
: Run the take-off again. It overwrites the stored values.

**Weights are zero.**
: The materials need a `MassDensity` in `Pset_MaterialCommon` ([Chapter 24](../part-4-data/24-materials-layers-profiles.md)).

## Checkpoint

[`34-quantities.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/34-quantities.ifc): everything from Chapter 33, with base quantities on every element except the counter. The summary is in [`project/schedules/quantities-by-type.ods`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/schedules/quantities-by-type.ods).

## Next

[Chapter 35](35-cost-schedules.md) turns these quantities into money: a cost schedule whose quantities are linked to the model.

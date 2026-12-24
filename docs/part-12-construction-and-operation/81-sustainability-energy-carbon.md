---
shots:
- id: 81-01
  file: images/81-01-heat-loss-by-element.svg
  kind: diagram
  status: manual
  note: project/harbour/energy/heat_loss_chart.py, beside ARC-28-sustainability.ifc
- id: 81-02
  file: images/81-02-material-psets.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-28-sustainability
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    f = tool.Ifc.get()
    C.restore_panels()
    C.tab("GEOMETRY")
    C.properties_width(800)
    bpy.ops.bim.load_materials()
    p = bpy.context.scene.BIMMaterialProperties
    bpy.ops.bim.expand_material_category(category="", expand_all=True)
    mat = next(m for m in f.by_type("IfcMaterial") if m.Name == "Mineral wool")
    p.active_material_index = next(i for i, m in enumerate(p.materials) if m.ifc_definition_id == mat.id())
    bpy.ops.bim.enable_editing_material(material=mat.id())
    C.open_panels(["BIM_PT_materials"], {"BIM_PT_materials", "BIM_PT_material_psets"}, {"BIM_PT_material_classifications"})
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_materials", "BIM_PT_material_psets"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()
    bpy.ops.bim.disable_editing_material()
    C.restore_panels()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [91 · Energy model exchange and thermal boundaries](../v1-5-part-11/091.md) · [92 · Embodied carbon and the material ledger](../v1-5-part-11/092.md).

# 81. Sustainability: energy model exchange and embodied carbon

--8<-- "tested-on.md"

Two questions decide much of what a building costs the planet: how much heat its envelope loses, and how much carbon went into making its materials. Neither is answered in Bonsai. An energy modeller answers the first with a simulation tool, and a life cycle assessment answers the second with a carbon database. But both start from the model: its spaces and their boundaries, its layers and their materials, and the quantities of each. In this chapter you'll get the Rheinhafen Quarter's model ready for both. You'll give every material its thermal and carbon data, work out the envelope's U-values and heat loss, generate the space boundaries an energy model needs and check them, and count the embodied carbon. Along the way the numbers show up three things the model got wrong, which is the most useful thing a first pass like this can do. By the end you'll have `ARC-28-sustainability.ifc`.

## Concepts

### What an energy model needs from the design model

An energy model divides the building into **thermal zones**, rooms or groups of rooms kept at one temperature, and for each zone needs:

| What | Where it comes from |
| --- | --- |
| The zone's floor area and volume | The `IfcSpace`s and their quantities ([Chapter 56](../part-8-data-that-works/56-area-measurement.md)) |
| Each face of the zone: what it is, how big, what's on the other side | **Space boundaries**: second-level `IfcRelSpaceBoundary2ndLevel` ([Chapter 21.1](../part-3-building-elements/21-spaces-and-zones/1-space-boundaries.md)) |
| Each face's construction: its layers, their thickness and thermal conductivity | The element's type, its material layer set and each material's `Pset_MaterialThermal` |
| Which faces are external | `IsExternal` in the element's common property set (`Pset_WallCommon` and so on) |
| Windows: size, U-value, solar transmittance | The window, its type's `Pset_WindowCommon` |
| Use, occupancy, heating and ventilation | Not from the architect's model: from the brief, the services engineer and the standards the simulation follows |

The last row is the reason an energy model isn't just an export. The design model describes the building; the energy modeller adds how it's used and run, and their software works out the rest.

### Two ways to know an envelope

The full answer comes from a simulation. But the design team needs a quick answer long before that, every time the façade changes. The quick answer is the envelope's **specific transmission heat loss**, H_T: the sum over every part of the envelope of its area times its U-value, in watts per kelvin of temperature difference. Two façades can be compared on it, and it shows where the heat goes. It needs no boundaries at all, only areas and layers, which the model already has.

### Embodied carbon, and which part of it

The carbon emitted to make a building's materials is counted in **modules** (EN 15978): A1–A3 for making the products, A4–A5 for transport and construction, B for use and replacement, C for the end of life. A1–A3 is the part a model counts best, because it depends only on what's in the building and how much of it. Each material's **global warming potential** (GWP) per kilogram comes from an Environmental Product Declaration or a national database (in Germany, ÖKOBAUDAT); the model supplies the kilograms.

IFC has no standard property for GWP in IFC4, so the KMU office keeps it in a set of its own, `KMU_Carbon`, on each material, next to the standard `Pset_MaterialCommon.MassDensity`.

!!! warning "Teaching values"
    The conductivities, densities and GWP figures in this chapter are typical values, rounded for teaching. A real energy or carbon assessment takes them from the chosen products' own data sheets and declarations, and a carbon assessment is done to a method the client names (in Germany, often the QNG or DGNB rules). The scripts stay the same; only the numbers change.

## Step 28: the energy review

Open `ARC-27-programme.ifc`, or run the build step: `python3 scripts/build_project.py harbour` makes `ARC-28-sustainability.ifc` from it. The step changes four things.

**Material data.** Every material gets `Pset_MaterialThermal.ThermalConductivity`, `Pset_MaterialCommon.MassDensity` and `KMU_Carbon.GWP_A1A3`. In Bonsai each is a material property set: in *Properties › Geometry and Materials › Materials*, highlight the material, click the pencil, and add the set in the **Material Property Sets** panel, as in [Chapter 24](../part-4-data/24-materials-layers-profiles.md#add-physical-properties). For a custom set such as `KMU_Carbon`, type its name instead of choosing it.

![Screenshot 81-02 · Mineral wool in the Materials panel, with its three property sets after step 28: Pset_MaterialThermal, Pset_MaterialCommon and KMU_Carbon](images/81-02-material-psets.png){ width="800" }

| Material | λ, W/(m·K) | ρ, kg/m³ | GWP A1–A3, kg CO₂e/kg |
| --- | --- | --- | --- |
| Concrete | 2.3 | 2400 | 0.15 |
| Waterproof concrete | 2.3 | 2400 | 0.16 |
| Mineral wool | 0.035 | 30 | 1.3 |
| EPS insulation | 0.035 | 20 | 3.3 |
| Glass | 1.0 | 2500 | 1.4 |
| Aluminium | 160 | 2700 | 8.0 |
| Steel | 50 | 7850 | 1.5 |

The rest are in the office's material table, [`standard/materials.csv`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/standard/materials.csv), which the step's script, [`s28_sustainability.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/build/s28_sustainability.py), reads. [Chapter 89](../part-13-programming-bonsai/89-ifcpatch-recipes.md#recipes-for-a-practice) applies the same table to any model with a recipe.

**IsExternal.** The façade walls (`EW-385`, the warehouse's brick, the basement walls), the curtain walls and the windows get `IsExternal = True` in their common property sets. Space boundaries take their side, external or internal, from it ([Chapter 21.1](../part-3-building-elements/21-spaces-and-zones/1-space-boundaries.md#generate-the-shops-boundaries)). Select all of them with a search and set it in one go, as in [Chapter 27](../part-4-data/27-bulk-editing.md).

**The warm roof**, and **two honest stand-ins**: the scripts below explain why.

## U-values from the layers

A layer's thermal resistance is its thickness divided by its conductivity; a construction's U-value is one over the sum of its layers' resistances plus the two surface resistances DIN EN ISO 6946 gives for its direction of heat flow. With the layers in the types and the conductivities on the materials, that's a few lines:

```python
import ifcopenshell
import ifcopenshell.util.element as U

R_SURFACE = {"wall": 0.13 + 0.04, "roof": 0.10 + 0.04, "floor": 0.17 + 0.17}   # Rsi + Rse, DIN EN ISO 6946

model = ifcopenshell.open("ARC-28-sustainability.ifc")


def resistance(type_name):
    element_type = next(t for t in model.by_type("IfcTypeProduct") if t.Name == type_name)
    return sum(layer.LayerThickness / U.get_pset(layer.Material, "Pset_MaterialThermal", "ThermalConductivity")
               for layer in U.get_material(element_type).MaterialLayers)


for names, surfaces in ((["EW-385"], "wall"), (["RS-280"], "roof"), (["RS-280", "RC-250"], "roof"),
                        (["SL-250"], "floor"), (["RM-300"], "roof"), (["MW-510"], "wall")):
    u = 1 / (R_SURFACE[surfaces] + sum(resistance(n) for n in names))
    print(f"{' + '.join(names):<16} U = {u:.2f} W/(m²K)")
```

```text
EW-385           U = 0.21 W/(m²K)
RS-280           U = 3.82 W/(m²K)
RS-280 + RC-250  U = 0.14 W/(m²K)
SL-250           U = 2.23 W/(m²K)
RM-300           U = 0.14 W/(m²K)
MW-510           U = 1.25 W/(m²K)
```

The ETICS wall gives 0.21 W/(m²K). The warehouse keeps its 510 mm ground-floor brick exposed at 1.25 W/(m²K). Mark the wall, reveals and roof junction for a heat and moisture review. The calculation below covers Building A alone.

The second line is the first thing the numbers found. Until this step, Building A's roof was the bare 280 mm structural slab: Part 7 modelled the frame, and nobody went back for the roof build-up. A U-value of 3.82 is a roof with no insulation at all. Step 28 adds it the way [Chapter 20](../part-3-building-elements/20-coverings-and-finishes.md) added the KMU building's: an `IfcCovering` of type `RC-250`, predefined type `ROOFING`, with a 10 mm bitumen membrane on 240 mm of EPS. It sits on the slab inside the parapets, with a second one on the east core's housing, and the two together give 0.14. Like every type, `RC-250` is classified, in Uniclass as a flat roof and in DIN 276 as a roof covering (363), or the client's IDS would fail it at the next issue ([Chapter 57](../part-8-data-that-works/57-model-quality.md)). Keeping it a covering, not extra layers in the slab, keeps the structural slab what the structural engineer analyses ([Chapter 74](../part-11-building-disciplines/74-structural.md)).

## The envelope's heat loss

Now the areas. The walls' net areas and the curtain wall's glass areas are in their quantity sets from step 26 ([Chapter 78](78-5d-costs-and-programme.md)); the rectangular windows in Building A take their width times their height. What the model doesn't say is which way each piece faces, so the script works it out from where the piece is relative to the middle of the building:

```python
from collections import defaultdict
import numpy as np
import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as U

R_SURFACES = {"wall": 0.13 + 0.04, "roof": 0.10 + 0.04, "floor": 0.17 + 0.17}
U_WINDOW, U_CURTAIN = 0.9, 1.0         # W/(m²K), whole window and curtain wall with frames (teaching values)
F_CAR_PARK = 0.8                       # the ventilated car park is nearly as cold as outside (teaching value)

model = ifcopenshell.open("ARC-28-sustainability.ifc")
settings = ifcopenshell.geom.settings()
settings.set("use-world-coords", True)
building = next(b for b in model.by_type("IfcBuilding") if b.Name == "Building A")


def u_value(surfaces, *type_names):
    types = [next(t for t in model.by_type("IfcTypeProduct") if t.Name == n) for n in type_names]
    return 1 / (R_SURFACES[surfaces] + sum(
        l.LayerThickness / U.get_pset(l.Material, "Pset_MaterialThermal", "ThermalConductivity")
        for t in types for l in U.get_material(t).MaterialLayers))


def box(element):
    """The element's extent; for a curtain wall, its plates' and members'."""
    parts = [element] if element.Representation else [p for p in U.get_decomposition(element) if p.Representation]
    verts = np.vstack([np.array(ifcopenshell.geom.create_shape(settings, p).geometry.verts).reshape(-1, 3)
                       for p in parts])
    return verts.min(axis=0), verts.max(axis=0)


def in_building_a(element):
    storey = U.get_container(element) or U.get_container(U.get_aggregate(element))
    return storey is not None and U.get_aggregate(storey) == building


def of_type(ifc_class, name):
    return [e for e in model.by_type(ifc_class) if in_building_a(e) and U.get_type(e) and U.get_type(e).Name == name]


walls = [w for w in of_type("IfcWall", "EW-385") if not w.Name.startswith(("Parapet", "East core housing"))]
boxes = {w: box(w) for w in walls}
centre = (np.min([lo for lo, hi in boxes.values()], axis=0) + np.max([hi for lo, hi in boxes.values()], axis=0)) / 2


def facing(lo, hi):
    middle = (lo + hi) / 2
    if hi[0] - lo[0] < hi[1] - lo[1]:                          # runs north-south
        return "E" if middle[0] > centre[0] else "W"
    return "N" if middle[1] > centre[1] else "S"


areas = defaultdict(lambda: defaultdict(float))
for wall, (lo, hi) in boxes.items():
    areas[facing(lo, hi)]["wall"] += U.get_pset(wall, "Qto_WallBaseQuantities", "NetSideArea")
glazed_doors = [d for d in model.by_type("IfcDoor") if U.get_pset(d, "Pset_DoorCommon", "GlazingAreaFraction")]
for window in [*model.by_type("IfcWindow"), *glazed_doors]:   # a balcony door loses heat like a window
    if in_building_a(window):
        host = window.FillsVoids[0].RelatingOpeningElement.VoidsElements[0].RelatingBuildingElement
        areas[facing(*boxes[host])]["window"] += window.OverallWidth * window.OverallHeight
for curtain in model.by_type("IfcCurtainWall"):
    side = facing(*box(curtain))
    for plate in (p for p in U.get_decomposition(curtain) if p.is_a("IfcPlate")):
        areas[side]["curtain"] += U.get_pset(plate, "Qto_PlateBaseQuantities", "NetArea")

u_wall, h_total = u_value("wall", "EW-385"), 0.0
for side in "NESW":
    a = areas[side]
    glazed = (a["window"] + a["curtain"]) / (a["wall"] + a["window"] + a["curtain"])
    h = a["wall"] * u_wall + a["window"] * U_WINDOW + a["curtain"] * U_CURTAIN
    h_total += h
    print(f"{side}  wall {a['wall']:4.0f} m², windows {a['window']:3.0f}, curtain wall {a['curtain']:3.0f}, "
          f"{glazed:.0%} glazed, H {h:4.0f} W/K")

for label, slabs, u, factor in [
        ("Roof", of_type("IfcSlab", "RS-280"), u_value("roof", "RS-280", "RC-250"), 1.0),
        ("Car park", [s for s in of_type("IfcSlab", "SL-250") if s.Name == "Ground floor slab"],
         u_value("floor", "SL-250"), F_CAR_PARK)]:
    area = sum(U.get_pset(s, "Qto_SlabBaseQuantities", "NetArea") for s in slabs)
    h_total += area * u * factor
    print(f"{label}  {area:4.0f} m², U {u:.2f}, H {area * u * factor:4.0f} W/K")
print(f"H_T = {h_total:,.0f} W/K")
```

```text
N  wall  816 m², windows 137, curtain wall   0, 14% glazed, H  291 W/K
E  wall  216 m², windows  36, curtain wall   0, 14% glazed, H   77 W/K
S  wall  224 m², windows  79, curtain wall 779, 79% glazed, H  896 W/K
W  wall  219 m², windows  39, curtain wall   0, 15% glazed, H   80 W/K
Roof   838 m², U 0.14, H  117 W/K
Car park   773 m², U 2.23, H 1378 W/K
H_T = 2,838 W/K
```

!!! warning "A shortcut that suits this building, and where it would fail"
    `facing` decides a wall's orientation from its bounding box: which way it runs, and which side of the building's middle it's on. Building A is a rectangle square to the grid, so that's right here. On an L-shaped plan, a rotated façade, or a courtyard, a wall can be on the "wrong" side of the middle and be counted the other way, and opposite errors can cancel in the total, so a plausible H_T proves little. For such a building take orientation from each wall's own geometry (the outward normal of its outer face) or from the space boundaries of [Chapter 21.1](../part-3-building-elements/21-spaces-and-zones/1-space-boundaries.md), and check one façade against a hand schedule. Keep that geometric question apart from the material and climate assumptions: the U-values and the car park's factor of 0.8 are assumptions of the study, not results.

Two things stand out, and they're clearer drawn than listed. [`energy/heat_loss_chart.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/energy/heat_loss_chart.py) runs the script above, saved as [`energy/heat_loss.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/energy/heat_loss.py), and charts its results:

![Diagram 81-01 · Building A's transmission heat loss by element: the floor over the car park loses more than the south façade, and both more than everything else together](images/81-01-heat-loss-by-element.svg)

**The south façade is 79 % glass.** That's the shop and office curtain wall of the brief, and the energy model will want to know about it: in summer it's the overheating risk, and in winter, with a U-value five times the wall's, it loses twice as much heat as the other three façades together. It's a design decision, made with eyes open, but this table is where the design team sees its price.

**Half the heat goes into the car park.** Building A's ground floor slab, `SL-250`, is 250 mm of bare concrete over a car park that's open to the outside air for ventilation. Nobody modelled insulation under it because it isn't in the brief's type list; the floor build-up above it is the shops' fit-out. At U = 2.23 it loses 1,378 W/K, more than all four façades. 160 mm of mineral wool fixed to the car park's soffit would bring it to about 0.2 and the slab's share to about 120 W/K, cutting H_T by 44 %.

That one isn't fixed in the model, because it isn't the architect's alone to decide: it lowers the car park's clear height, which [Chapter 68](../part-10-coordination-in-practice/68-clash-detection-rules.md) found was already tight under the sprinkler mains. Raise it as a BCF topic for the design team, assigned to the architect and the services engineer, with the two numbers in its description ([Chapter 69](../part-10-coordination-in-practice/69-bcf-and-bcf-servers.md)).

!!! note "Not a GEG calculation"
    H_T here is the bare sum of U·A. A calculation for the German Buildings Energy Act (GEG), to DIN V 18599, adds thermal bridges, uses each element's own temperature correction factor and is made by a qualified person in their own software. What's here is the designer's quick check, to see where the heat goes before anyone runs the real thing.

## Space boundaries for the energy model

An energy modeller's software needs each zone's faces, and that's what second-level space boundaries are ([Chapter 21.1](../part-3-building-elements/21-spaces-and-zones/1-space-boundaries.md)). Bonsai generates them one space at a time: select a space, choose **IfcRelSpaceBoundary2ndLevel** beside **Add Boundary** in the space tool's settings, and press ++shift+b++. For a floor of a real building, a few lines in Blender's Python Console do the same for every space:

```python
import bpy
import bonsai.tool as tool
import ifcopenshell.util.element as U

model = tool.Ifc.get()
tool.Model.get_model_props().boundary_class = "IfcRelSpaceBoundary2ndLevel"
storey = next(s for s in model.by_type("IfcBuildingStorey") if s.Name == "Level 1")
for space in [e for e in U.get_decomposition(storey) if e.is_a("IfcSpace")]:
    bpy.ops.object.select_all(action="DESELECT")
    obj = tool.Ifc.get_object(space)
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.bim.add_boundary()
```

It takes about three seconds for Level 1's six spaces, and makes 115 boundaries. Save the model under a new name, such as `ARC-28-boundaries.ifc`: boundaries are for this exchange, and later chapters don't expect them in the checkpoint.

### Check them before anyone else does

Generated boundaries are a draft, and these have three faults. A short script finds them, run outside Blender on the saved file:

```python
import collections
import ifcopenshell
from shapely.geometry import Polygon

model = ifcopenshell.open("ARC-28-boundaries.ifc")


def area(boundary):
    curve = boundary.ConnectionGeometry.SurfaceOnRelatingElement.OuterBoundary
    points = curve.Points.CoordList if curve.is_a("IfcIndexedPolyCurve") else [p.Coordinates for p in curve.Points]
    return Polygon([p[:2] for p in points]).area


for space in sorted({b.RelatingSpace for b in model.by_type("IfcRelSpaceBoundary2ndLevel")}, key=lambda s: s.Name):
    boundaries = space.BoundedBy
    slivers = [b for b in boundaries if not b.ParentBoundary and area(b) < 1.0]
    on_slivers = [b for b in boundaries if b.ParentBoundary in slivers]
    seen = collections.Counter(b.RelatedBuildingElement for b in boundaries if b.ParentBoundary)
    sides = collections.Counter(b.InternalOrExternalBoundary for b in boundaries)
    print(f"{space.Name} {space.LongName:<13} {len(boundaries):>3} boundaries, {sides['EXTERNAL']:>2} external; "
          f"{len(slivers)} slivers under 1 m², {len(on_slivers)} openings on them; "
          f"openings twice: {sum(1 for n in seen.values() if n > 1)}")
print("Curtain wall boundaries:", sum(1 for b in model.by_type("IfcRelSpaceBoundary")
                                       if b.RelatedBuildingElement.is_a() in ("IfcPlate", "IfcCurtainWall", "IfcMember")))
```

```text
01.01 Office lobby   23 boundaries,  0 external; 8 slivers under 1 m², 3 openings on them; openings twice: 2
01.02 Meeting room   13 boundaries,  3 external; 3 slivers under 1 m², 1 openings on them; openings twice: 1
01.03 Office west    27 boundaries,  9 external; 9 slivers under 1 m², 4 openings on them; openings twice: 3
01.04 Office east    30 boundaries, 12 external; 7 slivers under 1 m², 4 openings on them; openings twice: 3
01.05 West core      11 boundaries,  1 external; 0 slivers under 1 m², 0 openings on them; openings twice: 0
01.06 East core      11 boundaries,  1 external; 0 slivers under 1 m², 0 openings on them; openings twice: 0
Curtain wall boundaries: 0
```

**Slivers.** Where a partition meets an office end-on, its 100 mm end face becomes a boundary of its own, about 0.16 m². Worse, a door or window can be attached both to its wall's real boundary and to a sliver, so it's counted twice. The external sides are right, though: they come from the `IsExternal` step 28 set, and before it every boundary was `NOTDEFINED`.

**The curtain wall is missing.** Bonsai's generator looks only at walls, slabs and virtual elements ([E-34](../appendices/upstream-errata.md)). The two offices run the full depth of the building, and their south faces, against the curtain wall, have no boundary at all. That's the face that loses the most heat.

Remove the slivers and the openings on them with IfcOpenShell's boundary API, at the end of the same script:

```python
import ifcopenshell.api.boundary

slivers = [b for b in model.by_type("IfcRelSpaceBoundary2ndLevel") if not b.ParentBoundary and area(b) < 1.0]
children = [b for b in model.by_type("IfcRelSpaceBoundary2ndLevel") if b.ParentBoundary in slivers]
for boundary in children + slivers:
    ifcopenshell.api.boundary.remove_boundary(model, boundary=boundary)
model.write("ARC-28-boundaries.ifc")
```

That removes 27 slivers and 12 openings, leaving 76 boundaries, none counted twice ([E-35](../appendices/upstream-errata.md)). For the curtain wall, select the office and one of the curtain wall's glass plates together and press **Add Boundary**: with a space and one element selected, Bonsai makes a boundary for that space using that element, as its tooltip says. That's one per panel, so for this exchange it's often better simply to tell the energy modeller, in the issue that carries the model, which faces are open and that they're glazed with U = 1.0. Their software will rebuild the zones from the spaces anyway; what it can't rebuild is the thermal data, which is now on every material.

### What to send

Send the energy modeller:

- the model with its spaces, boundaries and the thermal data on its materials, as IFC4: `ARC-28-boundaries.ifc`;
- the table of U-values and the H_T breakdown above, so their first run can be checked against it;
- a note of what's known to be missing (the curtain wall's boundaries) and what's undecided (the car park soffit).

What their software does with it varies. Some simulation tools import IFC with second-level boundaries directly; others need the model rebuilt in their own format, often by the modeller from the spaces, which is why the materials' data matters more than the boundaries' perfection.

## Embodied carbon

The carbon count multiplies each material's volume by its density and its GWP. For a layered element the volume is its area times each layer's thickness; for a column, beam or member, its net volume; for the coverings, which have no quantities yet, the volume of their shape:

```python
from collections import defaultdict
import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as U
import ifcopenshell.util.shape

model = ifcopenshell.open("ARC-28-sustainability.ifc")
settings = ifcopenshell.geom.settings()
AREA = {"IfcWall": ("Qto_WallBaseQuantities", "NetSideArea"), "IfcSlab": ("Qto_SlabBaseQuantities", "NetArea")}
VOLUME = {"IfcColumn": ("Qto_ColumnBaseQuantities", "NetVolume"), "IfcBeam": ("Qto_BeamBaseQuantities", "NetVolume"),
          "IfcMember": ("Qto_MemberBaseQuantities", "NetVolume"), "IfcPlate": ("Qto_PlateBaseQuantities", "NetVolume")}


def area(element):
    if element.is_a() in AREA:
        return U.get_pset(element, *AREA[element.is_a()])
    shape = ifcopenshell.geom.create_shape(settings, element)
    return ifcopenshell.util.shape.get_volume(shape.geometry) / sum(
        l.LayerThickness for l in U.get_material(U.get_type(element)).MaterialLayers)


def status(element):
    for name, properties in U.get_psets(element, psets_only=True).items():
        if name.endswith("Common") and properties.get("Status"):
            return properties["Status"][0]


def carbon(material, volume):
    return volume * U.get_pset(material, "Pset_MaterialCommon", "MassDensity") * U.get_pset(material, "KMU_Carbon", "GWP_A1A3")


by_type, missing = defaultdict(float), defaultdict(int)
for element in model.by_type("IfcElement"):
    if status(element) in ("EXISTING", "DEMOLISH"):
        continue                                          # the warehouse's kept fabric costs no new carbon
    material = U.get_material(element, should_skip_usage=True)
    key = U.get_type(element).Name if U.get_type(element) else element.is_a()
    if material is not None and material.is_a("IfcMaterialLayerSet"):
        a = area(element)
        by_type[key] += sum(carbon(l.Material, a * l.LayerThickness) for l in material.MaterialLayers)
    elif material is not None and element.is_a() in VOLUME:
        single = material if material.is_a("IfcMaterial") else material.MaterialProfiles[0].Material
        by_type[key] += carbon(single, U.get_pset(element, *VOLUME[element.is_a()]))
    else:
        missing[element.is_a()] += 1

total = sum(by_type.values())
print(f"Embodied carbon, A1-A3: {total / 1000:,.0f} t CO2e")
for name, kg in sorted(by_type.items(), key=lambda x: -x[1])[:6]:
    print(f"  {name:<12}{kg / 1000:>6,.0f} t  {kg / total:>4.0%}")
print("Not counted:", dict(missing))
```

Read the status before counting a material. The retained warehouse brick is `EXISTING`. The old timber trusses are `DEMOLISH` ([Chapter 46](../part-7-a-larger-project/46-phasing.md)). Neither adds new product-stage carbon to this exercise. The replacement roof does.

### The first run is wrong

Run against the model as it stood before step 28's last two changes, the count is about 1,880 t, and the second-largest item is the curtain wall's mullions and transoms, `MU-60x200`, at 279 t. That's more than all of Building A's ETICS walls. The fourth is the market hall's new standing-seam roof, `RM-300`, at 190 t.

Both are the model being honest about shape and wrong about mass. The mullions were modelled as solid 60 × 200 mm aluminium bars, which is right for drawings and clash checks and wrong by a factor of eight for weight: a real mullion is a hollow extrusion with walls about 3 mm thick. The roof's outer layer is 30 mm of "Steel", which is the zone the standing seam takes up, not 30 mm of solid steel; the sheet is 0.7 mm.

So step 28 fixes both without moving anything:

- The mullion profile becomes an `IfcRectangleHollowProfileDef`, 60 × 200 with 3 mm walls. The outside is the same, so nothing in the drawings changes, but the members' volumes, re-quantified, are an eighth of what they were. In Bonsai, select a mullion and, in its type's **Material Profiles** box, add a hollow rectangle profile with **+** and choose it in place of the solid one ([Chapter 24](../part-4-data/24-materials-layers-profiles.md#the-object-materials-panel-in-full)).
- `RM-300`'s outer layer gets a material of its own, `Steel standing seam`, whose density is the sheet's mass spread over the 30 mm zone: 7850 × 0.7 / 30 ≈ 183 kg/m³. Its thermal conductivity stays steel's.

### The second run

```text
Embodied carbon, A1-A3: 1,482 t CO2e
  SL-250         483 t   33%
  RF-400         236 t   16%
  EW-385         139 t    9%
  GL-40          116 t    8%
  CW-250          94 t    6%
  BW-300          89 t    6%
Not counted: {'IfcCurtainWall': 4, 'IfcDoor': 63, 'IfcRailing': 43, 'IfcRamp': 2, 'IfcRoof': 1, 'IfcStair': 11,
              'IfcStairFlight': 23, 'IfcWindow': 122, 'IfcElementAssembly': 7, 'IfcOpeningElement': 219,
              'IfcFurniture': 12, 'IfcTransportElement': 3}
```

Mullions 35 t, the market hall roof 14 t. Now the picture is the familiar one for a concrete-framed building: 81 % of it is concrete, a third in the flat slabs and a sixth in the basement's raft. That's where a carbon reduction would come from: a thinner post-tensioned slab, or cement with a lower clinker content, each a question for the structural engineer with this table in hand.

**Read the "not counted" line every time.** The script misses doors, windows, stairs and railings without layers or profiles. It also omits the four discipline models. A carbon figure needs its list of exclusions.

### Measure the round heads

Open the Chapter 81 package's `finished` directory or the project's `harbour` directory. Run `python schedules/warehouse.py --check`. Open `schedules/warehouse-windows.csv` and trace one ground-floor window from the survey to the refurbishment. The wall opening keeps its identifier. The steel window that fills it gets a new one. Follow the upper west opening as well. Its row ends at the bridge portal, leaving 35 replacements from 36 surveyed windows.

Take a lower window. Multiply its 1.60 m span by the 2.00 m straight jamb and add a semicircle of radius 0.80 m. The opening measures **4.205 m²**. Upstairs the jamb is 2.20 m. Across the 35 replacements, the openings cover **152.63 m²**. Glass inside the frames covers **134.25 m²**. The three uprights and three horizontal bars leave **122.03 m²** visible. Check which area a supplier's declaration uses before multiplying.

The two loading bays have shallower heads. Use `schedules/warehouse-entrances.csv` to identify their replacements. Keep the leaves, sidelights and fanlights separate from this window calculation. Request the two assemblies’ glazing and frame data from the door supplier.

`schedules/warehouse-materials.csv` lists the outgoing and new steel and glass separately. Read each pair of material rows as parts of the same windows. The teaching model uses solid sections for the frames. Keep its volumes and example factors separate from the total above until you have actual sections, glazing build-ups and product declarations.

## Check your work

| Check | Expected |
| --- | --- |
| `ARC-28-sustainability.ifc` | Validates without errors; every material has `Pset_MaterialThermal`, `Pset_MaterialCommon` and `KMU_Carbon`; two `RC-250` coverings on Building A's roofs; 271 elements with `IsExternal` |
| U-values | ETICS wall 0.21; roof with its covering 0.14; the slab over the car park 2.23 |
| Heat loss | South façade 79 % glazed; H_T 2,838 W/K, of which the car park 1,378 |
| Level 1 boundaries | 115 generated, 76 after removing 27 slivers and 12 openings; none on the curtain wall |
| Embodied carbon | 1,482 t CO₂e, A1–A3; concrete 81 % |

## Common problems

**Every boundary is `NOTDEFINED`.**
: The elements have no `IsExternal`. Set it on the façade's walls, curtain walls and windows, delete the boundaries and generate them again.

**`get_pset(..., "ThermalConductivity")` returns `None`.**
: The material has no `Pset_MaterialThermal`, often a material added after the data was filled in. The U-value script then fails with a division by `None`: list the materials without it and fill them in.

**`U.get_material(element)` returns a usage, not a layer set.**
: An occurrence's material is an `IfcMaterialLayerSetUsage`, which points to its type's layer set. Pass `should_skip_usage=True` to get the layer set itself.

**A covering's volume is zero.**
: It has no Body representation in its model context; check it shows in the Viewport and was made with the extrusion helper or the Covering Tool.

**The carbon total looks too high.**
: Look at the top five items for stand-ins: solid sections where the real thing is hollow, zones modelled as solid layers, or quantities counted twice because an element and its aggregate both have a material.

## Checkpoint

`project/harbour/ARC-28-sustainability.ifc`: thermal, density and carbon data on every material, `IsExternal` on the envelope, Building A's warm roof, hollow mullions and the standing seam's own material.

## Next

Chapter 82 takes the model to pictures: site context, interiors, animation and batch rendering.

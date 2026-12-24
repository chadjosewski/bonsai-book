---
shots:
- id: 77-01
  file: ../images/77-01-lighting-level-1.svg
  kind: diagram
  status: manual
  note: project/tools/scripts/plan_figure.py, ELE-02-circuits.ifc over ARC-28, Level 1
- id: 77-02
  file: ../images/77-02-circuits.png
  kind: ui
  status: recipe
  project: harbour-ele
  checkpoint: ELE-02-circuits
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 3
  setup: |
    C.restore_panels()
    import ifcopenshell.util.system
    props = bpy.context.scene.BIMSystemProperties
    props.system_class = "IfcDistributionCircuit"
    bpy.ops.bim.load_systems()
    props.active_group_index = [i for i, s in enumerate(props.systems) if s.name == "Lighting L1-E-S"][0]
    f = tool.Ifc.get()
    system = next(s for s in f.by_type("IfcDistributionCircuit") if s.Name == "Lighting L1-E-S")
    C.select(tool.Ifc.get_object(next(e for e in ifcopenshell.util.system.get_system_elements(system) if e.is_a("IfcLightFixture"))))
    C.open_panels(["BIM_PT_systems"], {"BIM_PT_systems"})
    C.tab("SERVICES")
    C.properties_width(800)
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_systems"])
  teardown: C.restore_panels(["BIM_PT_systems"])
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [108 · Boards, circuits and electrical loads](../../v1-5-part-13/108.md) · [109 · Containment, lighting, alarms and photovoltaics](../../v1-5-part-13/109.md).

# 77. Electrical: distribution, circuits, containment, lighting and PV

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Elektroplan KA's model came in badly exported and was patched in Chapter 67: its distribution boards are boards again, its light fittings share one type, each fitting has its own property set. But it still says only where things are. Nothing says which board feeds which fitting, what protects each circuit, or how much load is on it, and the roof's photovoltaic array, in the brief since the start, isn't modelled. In this chapter you'll take `ELE-01-patched.ifc` to `ELE-02-circuits.ifc`: type the boards, put every light fitting on a lighting circuit with its board and its circuit breaker, schedule the circuits with their loads and voltage drops, and model the photovoltaic array and its inverter on Building A's roof, with a first estimate of what it produces.

## Concepts

### Distribution, from the switchboard to the fitting

Power reaches a light fitting through a chain:

| Link | In the Rheinhafen Quarter | IFC |
| --- | --- | --- |
| **Main switchboard** | `MSB` in B1, where the supply enters | `IfcElectricDistributionBoard`, type *SWITCHBOARD* |
| **Sub-main** | A cable from the MSB up each core to each floor's board | `IfcCableSegment` in a `IfcCableCarrierSegment` (tray) |
| **Distribution board** | One per floor in each core | `IfcElectricDistributionBoard`, type *DISTRIBUTIONBOARD* |
| **Circuit** | The cable from one breaker in a board to the fittings it feeds | `IfcDistributionCircuit`, with the board, the breaker and the fittings in it |
| **Protective device** | A circuit breaker for each circuit, in the board | `IfcProtectiveDevice`, type *CIRCUITBREAKER*, part of the board |
| **Final element** | Light fittings, sockets | `IfcLightFixture`, `IfcOutlet` |

The cables themselves are rarely modelled one by one: a building has thousands. The model carries the **containment**, the cable trays and conduits that need space and coordination, and the **circuits** as groups, which say what's connected without drawing each wire. That's how this chapter models them.

### A circuit is a group

`IfcDistributionCircuit` is a kind of `IfcDistributionSystem`: a group of elements, with data. A lighting circuit groups its board, its breaker and its fittings; the circuits on one board, or of one kind, are grouped again in a system, *Lighting*, which they're parts of. Ports and connections can model the wiring too, element to element, but most electrical design tools exchange circuits as groups, and a schedule needs only the group.

The circuit's data is in `Pset_DistributionSystemTypeElectrical`: the earthing arrangement (`TN_S`), the number of live conductors, and the **maximum allowed voltage drop**, a fraction of the supply voltage. What isn't in a standard set, the breaker's rating and the cable's cross-section, goes in the office's own set, here `KMU_Circuit`.

### Load, current and voltage drop

The checks an engineer makes on every circuit, in a first form:

- **Load**: the sum of the fittings' wattages. 32 W per LED panel here.
- **Current**: load ÷ voltage, 230 V for a single-phase circuit. It should stay below about 80% of the breaker's rating.
- **Voltage drop**: 2 × *L* × *I* × ρ ÷ *A*, for a cable of length *L* to the farthest fitting, carrying current *I*, with copper's resistivity ρ, 0.0225 Ω·mm²/m warm, and cross-section *A*, as a fraction of 230 V. DIN VDE 0100-520 suggests no more than 3% for lighting from the board.

These are the first checks, not the design: the engineer also checks the breaker against the cable, the earth loop impedance, and how the circuits are grouped for switching and emergency lighting.

### Photovoltaics

A photovoltaic array is panels, `IfcSolarDevice` of type *SOLARPANEL*, and an inverter, which turns their direct current into the building's alternating current: in IFC4, an `IfcTransformer` of type *INVERTER*. Each panel's **peak power**, in watts at standard test conditions, adds up to the array's kWp; the energy it produces in a year is roughly the peak power times a **specific yield**, kWh per kWp, which depends on the site, the orientation and the tilt. In south-west Germany, a south-facing array at 15° yields roughly 1,000 kWh/kWp a year: a first estimate for the brief, not the engineer's yield calculation.

## Type the boards

The patch in Chapter 67 turned thirteen proxies into distribution boards, but left them without a type ([Chapter 70](../../part-10-coordination-in-practice/70-round-trips-with-other-tools.md#most-of-those-checks-in-one-script) still listed them). Open `ELE-01-patched.ifc`.

1. Add two types: `MSB`, an `IfcElectricDistributionBoardType` with predefined type *SWITCHBOARD*, and `DB-FLOOR`, type *DISTRIBUTIONBOARD*.
2. Assign `MSB` to *MSB main switchboard*, and `DB-FLOOR` to the twelve floor boards.
3. On each board, add `Pset_ElectricDistributionBoardOccurrence` with **IsMain** ticked on the MSB only.

## Put the fittings on circuits

Each floor's fittings go on circuits by board and by side of the floor: the west board feeds the fittings west of x 26, the east board the rest, and each board has one circuit for the south side and one for the north. That's twenty circuits for the five floors with fittings.

For each circuit, in *Services › Systems*:

1. Choose the class `IfcDistributionCircuit` and add a circuit. Name it by floor, board and side: `Lighting L1-E-S` is Level 1, east board, south side.
2. Select its fittings and its board, and **Assign System**.
3. Add a circuit breaker to the board: **Add Element**, `IfcProtectiveDevice`, type `MCB-B10`, predefined type *CIRCUITBREAKER*, named `L1-E-S B10`. Make it part of the board (++ctrl+p++, **Assign**, with the board active, [Chapter 17](../../part-3-building-elements/17-columns-and-beams.md#column-edit-tools)), and assign it to the circuit too.
4. On the circuit, add `Pset_DistributionSystemTypeElectrical` (**ElectricalSystemType** `TN_S`, **NumberOfLiveConductors** 2, **MaximumAllowedVoltageDrop** 0.03) and `KMU_Circuit` (**Board**, **Breaker** `B10`, **RatedCurrent** 10, **CableCrossSection** 1.5).

Then add a system `Lighting`, class `IfcDistributionSystem`, type `LIGHTING`, and make the twenty circuits its parts. And on the fitting type, `LED panel 600`, add `Pset_LightFixtureTypeCommon` with **TotalWattage** 32: the wattage belongs to the type, so every fitting reads it from there.

![Screenshot 77-02 · Services › Systems with the class IfcDistributionCircuit on ELE-02: 22 systems in the project (the twenty circuits, the Lighting system that groups them, and Photovoltaics), Lighting L1-E-S highlighted, and under Active object systems the selected fitting's circuit](../images/77-02-circuits.png){ width="800" }

The script in [`project/harbour-ele/build/s03_circuits.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour-ele/build/s03_circuits.py) does all of this, and the array below, making `ELE-02-circuits.ifc` from `ELE-01-patched`. Its circuit function is the steps above, for every fitting at once:

```python
def lighting(model):
    lighting_system = system(model, "IfcDistributionSystem", "Lighting", "LIGHTING")
    breaker_type = C.element_type(model, "IfcProtectiveDeviceType", "MCB-B10", "CIRCUITBREAKER")
    by_board = {}
    for fitting in model.by_type("IfcLightFixture"):
        level = fitting.Name.split(" luminaire")[0]
        x, y, _ = location(fitting)
        core = "west" if x < 26 else "east"
        side = "S" if y < 8 else "N"
        by_board.setdefault((level, core, side), []).append(fitting)
    for (level, core, side), fittings in sorted(by_board.items()):
        board = next(b for b in model.by_type("IfcElectricDistributionBoard") if b.Name == f"{level} DB {core}")
        code = f"{level.replace('Level ', 'L')}-{core[0].upper()}-{side}"
        circuit = system(model, "IfcDistributionCircuit", f"Lighting {code}", "LIGHTING")
        ifcopenshell.api.aggregate.assign_object(model, products=[circuit], relating_object=lighting_system)
        ifcopenshell.api.system.assign_system(model, products=fittings + [board], system=circuit)
        pset = ifcopenshell.api.pset.add_pset(model, product=circuit, name="Pset_DistributionSystemTypeElectrical")
        ifcopenshell.api.pset.edit_pset(model, pset=pset, properties={
            "ElectricalSystemType": "TN_S", "NumberOfLiveConductors": 2, "MaximumAllowedVoltageDrop": 0.03})
        own = ifcopenshell.api.pset.add_pset(model, product=circuit, name="KMU_Circuit")
        ifcopenshell.api.pset.edit_pset(model, pset=own, properties={
            "Board": board.Name, "Breaker": "B10", "RatedCurrent": 10.0, "CableCrossSection": 1.5})
        breaker = C.box(model, "IfcProtectiveDevice", breaker_type, ifcopenshell.util.element.get_container(board),
                        tuple(location(board) + (0, 0, 1.0)), (0.02, 0.07, 0.09), f"{code} B10")
        ifcopenshell.api.aggregate.assign_object(model, products=[breaker], relating_object=board)
        ifcopenshell.api.system.assign_system(model, products=[breaker], system=circuit)
    for fitting_type in model.by_type("IfcLightFixtureType"):
        pset = ifcopenshell.api.pset.add_pset(model, product=fitting_type, name="Pset_LightFixtureTypeCommon")
        ifcopenshell.api.pset.edit_pset(model, pset=pset, properties={"NumberOfSources": 1, "TotalWattage": 32.0})
```

The fittings are sorted into circuits by where they are: their floor from their name, their board and side from their position. Everything else, the circuit, its data and its breaker, follows from that.

## Schedule the circuits

From the circuits, a schedule with the checks above: each circuit's board, fittings, load, current, its share of the breaker's rating, the cable's run to the farthest fitting, and the voltage drop.

```python
import ifcopenshell
import ifcopenshell.util.element as U
import ifcopenshell.util.placement as P
import ifcopenshell.util.system as S

RHO, VOLTS = 0.0225, 230.0          # copper's resistivity in ohm mm²/m, at operating temperature; single-phase

model = ifcopenshell.open("harbour-ele/ELE-02-circuits.ifc")
lighting = next(s for s in model.by_type("IfcDistributionSystem") if s.Name == "Lighting")
circuits = [o for rel in lighting.IsDecomposedBy for o in rel.RelatedObjects]
print(f"{'Circuit':<14}{'Board':<16}{'Fittings':>9}{'Load (W)':>10}{'I (A)':>7}{'of B10':>8}{'Run (m)':>9}{'VD':>7}")
for circuit in sorted(circuits, key=lambda c: c.Name):
    elements = S.get_system_elements(circuit)
    board = next(e for e in elements if e.is_a("IfcElectricDistributionBoard"))
    fittings = [e for e in elements if e.is_a("IfcLightFixture")]
    load = sum(U.get_pset(f, "Pset_LightFixtureTypeCommon", "TotalWattage") for f in fittings)
    current = load / VOLTS
    data = U.get_pset(circuit, "KMU_Circuit")
    bx, by, _ = P.get_local_placement(board.ObjectPlacement)[:3, 3]
    # The cable runs up to the tray, along it, and down to the farthest fitting
    run = max(abs(P.get_local_placement(f.ObjectPlacement)[0, 3] - bx) + abs(P.get_local_placement(f.ObjectPlacement)[1, 3] - by)
              for f in fittings) + 6.0
    drop = 2 * run * current * RHO / data["CableCrossSection"] / VOLTS
    limit = U.get_pset(circuit, "Pset_DistributionSystemTypeElectrical", "MaximumAllowedVoltageDrop")
    flag = "  over" if drop > limit or current > 0.8 * data["RatedCurrent"] else ""
    print(f"{circuit.Name[9:]:<14}{board.Name:<16}{len(fittings):>9}{load:>10.0f}{current:>7.2f}"
          f"{current / data['RatedCurrent']:>8.0%}{run:>9.1f}{drop:>7.2%}{flag}")
```

```text
Circuit       Board            Fittings  Load (W)  I (A)  of B10  Run (m)     VD
L1-E-N        Level 1 DB east         5       160   0.70      7%     16.3  0.15%
L1-E-S        Level 1 DB east         5       160   0.70      7%     22.2  0.20%
L1-W-N        Level 1 DB west         2        64   0.28      3%     20.3  0.07%
L1-W-S        Level 1 DB west         2        64   0.28      3%     26.2  0.10%
…
L4-W-N        Level 4 DB west         6       192   0.83      8%     20.3  0.22%
L4-W-S        Level 4 DB west         6       192   0.83      8%     26.2  0.29%
…
```

The run is estimated, not routed: the distance along the floor's two axes from the board to the farthest fitting, plus 6 m to go up to the tray and down again. No circuit is over: LED lighting draws so little that a 10 A circuit could carry fifty of these fittings. What the schedule does show is that the circuits are unevenly loaded. On the office floors, the west boards feed two fittings per side and the east boards five, because the fittings, like the ventilation's diffusers ([Chapter 75](../75-hvac/index.md#rebuild-level-1s-supply-as-a-network)), start at x 18. That part is a design question, not an error: the engineer may group circuits by switching zone, by daylight, or for emergency lighting rather than by load, and the schedule is what they'd look at to decide.

The plan says more than the schedule:

![Diagram 77-01 · Level 1's lighting over the architecture: two rows of seven fittings from x 18 to x 42, a cable tray along the corridor, a board in each core; the west office's western part has no fittings](../images/77-01-lighting-level-1.svg)

The west office, 01.03, runs from x 0.2 to x 24, but its fittings start at x 18, as the diffusers do. West of x 17, 176 m² of its 216 m² on each floor has no light fitting. Both consultants laid out from the same wrong assumption about where the offices start, and the same coordination comment covers both. Drawn with [`plan_figure.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/tools/scripts/plan_figure.py), which draws any model's classes on a storey over the architecture.

## Model the photovoltaic array

The brief puts a photovoltaic array on Building A's roof, beside the plant enclosure and above the green roof.

1. Add a type `PV-400`, `IfcSolarDeviceType` with predefined type *SOLARPANEL*. Give it `Pset_SolarDeviceTypeCommon` with **CellEfficiency** 0.21, and `KMU_PV` with **PeakPower** 400.
2. Add thirty panels on the *Roof* storey: three rows of ten, 1.13 m wide and 1.72 m long, from x 18.6 at 1.2 m centres, rows 2.6 m apart from y 1.5, on frames 0.30 m above the roof. Tilt each 15° about its x axis, so it faces south (**Rotation** X 15° in the *Item* tab).
3. Add the inverter, `INV-12kW`, an `IfcTransformerType` with predefined type *INVERTER*, in the plant enclosure.
4. Add a system `Photovoltaics`, type `ELECTRICAL`, and assign the panels and the inverter.

The rows are 2.6 m apart. A panel 1.72 m long at 15° covers 1.66 m in plan and rises 0.45 m, so 0.94 m is left between one row's top edge and the next row. In December, with the sun 18° above the horizon at noon in Karlsruhe, the top edge casts a shadow about 1.4 m long: the bottom of the next row is in shade around midwinter. That's a common compromise, because a winter's yield is small and wider rows would mean fewer panels; the engineer's yield calculation counts the loss, and decides.

From the model, the array's size and a first yield:

```python
import ifcopenshell
import ifcopenshell.util.element as U
import ifcopenshell.util.system as S

SPECIFIC_YIELD = 1000      # kWh per kWp per year: a first estimate for Karlsruhe at 15° facing south

model = ifcopenshell.open("harbour-ele/ELE-02-circuits.ifc")
pv = next(s for s in model.by_type("IfcDistributionSystem") if s.Name == "Photovoltaics")
panels = [e for e in S.get_system_elements(pv) if e.is_a("IfcSolarDevice")]
inverters = [e for e in S.get_system_elements(pv) if e.is_a("IfcTransformer")]
peak = sum(U.get_pset(p, "KMU_PV", "PeakPower") for p in panels) / 1000
area = len(panels) * 1.13 * 1.72
print(f"{len(panels)} panels, {area:.1f} m², {peak:.1f} kWp, inverter {U.get_type(inverters[0]).Name}")
print(f"about {peak * SPECIFIC_YIELD:,.0f} kWh a year")
```

```text
30 panels, 58.3 m², 12.0 kWp, inverter INV-12kW
about 12,000 kWh a year
```

For comparison, the offices' lighting, 1.3 kW on three floors for about 2,500 hours a year, uses about 3,400 kWh: the array produces several times that. It's a first figure for the brief, to be checked against the energy model of Chapter 81.

## Exchange with the engineer's software

Electrical design software exchanges less through IFC than the other disciplines: circuits, protective devices and their data are often kept in the tool, and the IFC carries the equipment, the containment and the fittings for coordination. Agree with the engineer:

- **What's in the IFC.** At least the boards, the containment, the fittings, and the circuits as groups, so a coordinator can see which board feeds a room.
- **Which property sets.** `Pset_DistributionSystemTypeElectrical` for the circuits, and an agreed set, like `KMU_Circuit`, for what the standard set doesn't hold.
- **Names.** The circuit names on the boards' schedules are the names in the model, so a handover record finds the circuit an electrician sees on the board.

## Check your model

| Check | Expected in `ELE-02-circuits.ifc` |
| --- | --- |
| Boards | 13, typed: 1 `MSB` with **IsMain**, 12 `DB-FLOOR` |
| Circuits | 20 `IfcDistributionCircuit`, parts of the *Lighting* system, each with its board, its breaker and its fittings |
| Circuit breakers | 20 `IfcProtectiveDevice`, parts of their boards |
| Light fitting type | `Pset_LightFixtureTypeCommon.TotalWattage` 32 |
| Circuit schedule | Every circuit under 10% of its breaker and under 0.3% voltage drop |
| Photovoltaics | 30 panels, 12.0 kWp, and an inverter, in the *Photovoltaics* system |
| Validation | No issues |

## Common problems

**The Systems panel has no `IfcDistributionCircuit` class to choose.**
: The class list follows the schema: it's there in IFC4, not in IFC2X3, where circuits are `IfcElectricalCircuit`. Check the model's schema.

**A fitting appears on two circuits.**
: It was assigned twice. Unassign it from one: a fitting is fed by one circuit.

**The schedule's load is zero.**
: The wattage is on the occurrences' property sets, not the type's, and differs from one to the next, or is missing. Put **TotalWattage** on the type.

**The panels face north.**
: They were tilted the other way about x. A panel tilted to face south has its upper edge to the north: **Rotation** X 15°, not −15°, with its length along y.

## Checkpoint

`project/harbour-ele/ELE-02-circuits.ifc`: the electrical model with typed boards, twenty lighting circuits with their breakers and data, and the roof's photovoltaic array.

## Next

[Chapter 77.1](1-construction-issue.md) takes the electrical model to its construction issue, and checks it as a tree and room by room.

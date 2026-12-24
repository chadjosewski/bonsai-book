---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [153 · Brick, asset identity and replacement history](../v1-5-part-19/153.md) · [154 · Exporting OpenUSD with IFC identity](../v1-5-part-19/154.md) · [155 · Time, readings and state layers](../v1-5-part-19/155.md).

# 110. The model as the twin's backbone: OpenUSD with IFC identity, and a state layer

--8<-- "tested-on.md"

The platforms twins are most often built on work in OpenUSD: Omniverse is built on it, Unreal Engine reads it, and so do most of the tools around them. Some can import IFC as well (Unreal's Datasmith can), but an import gives a scene, not a model that a state layer can sit over. So the first step from Bonsai to a twin is a USD file of the model. A USD file that's only geometry and materials is a picture, though, not a twin: the twin has to know that this mesh is pressure transmitter `PT-1010`, on line `300-PG-1010-C1-N`, with this GlobalId, so a reading from the plant's control system can find it. This chapter writes USD that keeps each element's IFC identity on its prim, and then joins it to the gas plant's readings in the way OpenUSD is best at: a small layer of state over a model that's never edited. The readings are a replay: a day of plant data made for this book at 15-minute intervals, with one event in it, the same every time it's run. A live feed is the next step, in [Chapter 111](111-omniverse.md).

By the end you'll have both projects as USD with their IFC data, a day of readings from the gas plant's instruments, and the twin's state at two moments of that day as layers over the model.

## Concepts

### The GlobalId is the key

Everything a twin joins to the model, a sensor's readings, a work order, a maintenance record, a document, is joined on an identity that's meant not to change. In IFC that's the GlobalId, and it only holds if every issue keeps it. The book has kept GlobalIds stable from the start: the build scripts derive them from each element's step, class, name and count ([Chapter 57](../part-8-data-that-works/57-model-quality.md)), and the gas plant's construction issue kept every design-issue element's GlobalId while it fixed the faults ([Chapter 105.1](../part-16-process-piping/105-deliverables-and-exchange/1-construction-issue.md)). A twin built on the gas plant's P01 model would still find every element at C01. That's a decision, kept on purpose, not a property of IFC: the Rheinhafen Quarter's ventilation broke it, where a later build removed 28 diffusers and placed new ones with new GlobalIds and the same names ([Chapter 80](../part-12-construction-and-operation/80-handover-brick-digital-twins.md)). So a twin keeps more than the GlobalId: the project and issue it came from, a stable asset or point key, the time it's valid from, and a reviewed history of replacements. Tags matter too, because a control system knows `PT-1010`, not a GlobalId, and the model has both; a tag is unique only within its own namespace, the plant's instrument list, and a USD prim's path is only a place in one export.

### What USD keeps of IFC

USD has prims (the scene's objects, in a hierarchy), each with typed attributes, and any number of custom ones. So the IFC data can go on the prims as attributes in a namespace of its own, `ifc:`, where any USD tool can read it:

| Attribute | From |
| --- | --- |
| `ifc:globalId` | The element's GlobalId, also in the prim's `customData` |
| `ifc:class`, `ifc:name`, `ifc:tag`, `ifc:objectType`, `ifc:predefinedType` | Its attributes |
| `ifc:container` | Its storey or area |
| `ifc:systems` | The distribution systems it belongs to |
| `ifc:pset:<Pset>:<Property>` | Every single value in its property sets |

What USD doesn't keep is IFC's relationships as relationships: the containment becomes a name, the system a name, the connections between ports nothing at all. The USD is a view of the model for a platform that renders and simulates, like a drawing is a view for a contractor. The IFC stays the record; when the design changes, the USD is written again from it.

### Layers, and why the model is never edited

A USD stage is composed of layers: a layer can sublayer others, and its own opinions win over theirs. That's how a twin's state should sit on its model. The model is one layer, exactly as exported from the issued IFC. The state, the readings at one moment and what they mean, is a small layer of its own over it: a value and a status on each instrument's prim, and a status colour over the line or vessel it measures. Change the moment and only the small layer changes. The model layer can't drift from the IFC, because nothing writes to it.

## Export the model to USD

The export runs at the end of Chapter 109's render scripts, on the scene they've just built, so the USD has the same look and the same cameras as the renders:

```bash
blender -b --python scripts/render/render_views.py -- RHQ-federated-C01.ifc look-C01.json views-C01.json renders/ --no-render --usd RHQ-C01.usdc
blender -b --python project/gasplant/deliverables/views.py -- MBR-federated-C01.ifc C01/views-C01.json renders/ --usd MBR-C01.usdc
```

[`scripts/twin/usd_export.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/scripts/twin/usd_export.py) does it in two passes:

1. **In Blender**, it tags each rendered element's object with its IFC data as custom properties, read through Bonsai, and exports the scene with Blender's USD exporter, custom properties, materials, cameras and lights included. Blender limits a custom property's name to 63 characters, which a long property set and property name together overrun, so the property sets travel as one JSON string.
2. **With USD's own Python API**, `pxr`, which Blender ships, it opens the file and moves the IFC data from Blender's `userProperties:` into the `ifc:` namespace, spreading the property sets out into attributes of their own. It also fixes four things the export gets wrong for other platforms: cameras' lenses and sensors in millimetres, as Omniverse and Unreal read them; a daylight intensity for the sun, since Blender's sun strength is in different units; one sky dome, since Blender's world comes out as a second, grey one; and the ground coverings, which it sinks 10 mm. The gas plant's gravel pad is a `PAVING` slab with its top at 0, where the roads, the footings and the control room's floor also have theirs. A ray tracer draws the shared plane in one colour; a real-time renderer can't tell which face is in front and draws both in patches, called *z-fighting* ([Chapter 112](112-unreal-engine.md)). Ten millimetres below what sits on it, the pad can't fight anything, and nothing in a view moves.

```text
USD RHQ-C01.usdc: 0 paving slab(s) sunk 10 mm
USD RHQ-C01.usdc: 27497 IFC values on 3648 prims
USD MBR-C01.usdc: 1 paving slab(s) sunk 10 mm
USD MBR-C01.usdc: 11355 IFC values on 1008 prims
```

Find `East core lift` in the Quarter stage. Read `ifc:pset:Pset_TransportElementCommon:CapacityPeople` and `ifc:pset:Pset_TransportElementCommon:CapacityWeight`. Expect 18 and 1350. Check the mass unit in the IFC before you label that second number in a viewer. Here it is kilograms. The west core has the same design rating. On `Market hall lift` the values change to 8 and 630.

Printed with `pxr`, the gas plant's pressure transmitter on the compressor suction header, at `/root/IfcSensor_PT_1010_on_300_PG_1010_C1_N`:

```text
ifc:class = IfcSensor
ifc:container = Inlet
ifc:globalId = 2C$K0lj1fTsff_6iTYpiyR
ifc:name = PT-1010 on 300-PG-1010-C1-N
ifc:pset:MBR_Instrument:Connection = DN20 nipple, isolating valve
ifc:pset:MBR_Instrument:Tag = PT-1010
ifc:pset:MBR_Line:LineNumber = 300-PG-1010-C1-N
ifc:pset:MBR_Line:NominalDiameter = DN300
ifc:pset:MBR_Line:PipeClass = C1
ifc:pset:MBR_Line:Service = Process gas
ifc:systems = PG
ifc:tag = PT-1010
```

The prim's name is Blender's object name made safe for USD, so it can change if the element's name does; the `ifc:globalId` can't, which is why a twin joins on it, or on the tag, and never on the prim's path.

## A day of readings

There's no plant, so there's no control system to read from. [`project/gasplant/twin/simulate.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/twin/simulate.py) makes a plausible day instead: every transmitter in the C01 models, every 15 minutes, with a little noise and one event. Compressor B trips at 14:00 and restarts at 15:30. While it's down, the suction header's pressure rises, export pressure and flow fall, and the inlet separator's condensate level climbs. A fixed seed makes the day the same every time.

`sensors.json` says what each tag measures, in what unit, and its normal and alarm bands; `readings.csv` has a row per quarter hour and a column per tag. At 14:45, three quarters of an hour into the trip:

| Tag | Measures | Reading | Status |
| --- | --- | --- | --- |
| `PT-1010` | Compressor suction header pressure | 37.48 bar(g) | Outside the normal band |
| `PT-3002` | Contactor gas inlet pressure | 62.99 bar(g) | Outside the normal band |
| `FT-4004` | Export gas flow | 26.12 kSm³/h | Outside the normal band |
| `PT-5001` | Export pressure at the battery limit | 61.51 bar(g) | Outside the normal band |
| `LT-1005` | Inlet separator condensate level | 75.2 % | Outside the normal band |

The values are illustrative, like the brief's. A real twin reads the same shape of data from the plant's historian, over OPC UA or MQTT, and the next step is the same.

## The state layer

[`twin_state.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/gasplant/twin/twin_state.py) writes the twin's state at one moment:

```bash
python twin_state.py MBR-C01.usdc readings.csv sensors.json 2027-06-01T14:45:00 MBR-twin-1445.usda
```

It's a stage of its own, a few kilobytes of text, that sublayers the model and overrides it:

- **On each instrument's prim**, found by its `ifc:class` and `ifc:tag`: `twin:value`, `twin:unit`, `twin:status` and `twin:measures`.
- **A status material** over what the reading is about: for a pressure, temperature or flow transmitter, every prim on its line, found by `ifc:pset:MBR_Line:LineNumber`; for a level transmitter, the vessel named in its `MBR_Instrument`. Green is inside the normal band, amber outside it, red beyond the alarm limits. Two transmitters on one vessel show the worse. The binding is stronger than the look's own, so the status shows.

```text
PT-1010     37.48 bar(g)  warning  300-PG-1010-C1-N (11 prims)
PT-3002     62.99 bar(g)  warning  300-PG-3002-B1-N (10 prims)
FT-4004     26.12 kSm³/h  warning  300-PG-4004-B1-N (14 prims)
PT-5001     61.51 bar(g)  warning  300-PG-5001-B1-N (5 prims)
LT-1005     75.20 %       warning  V-103 (2 prims)
MBR-twin-1445.usda: 12 instruments at 2027-06-01T14:45:00
```

Before it writes anything, it checks that the replay can be trusted, and stops if it can't: no row for the moment, or two; a configured tag with no instrument in the model, or two instruments with one tag; no reading for a tag, or one that isn't a finite number (a `NaN` would otherwise fail every range test and show as an alarm); an instrument whose line or vessel has nothing in the model to colour. A missing reading is a data fault, not a state, so a published replay stops on it. For a monitoring exercise, where a gap must show rather than stop the screen, `--unknown` carries on: the instrument gets the status `unknown`, a grey material and a `twin:reason`, never a colour that claims a state.

Working folder: the commands assume `MBR-C01.usdc`, its `textures/` folder, `readings.csv`, `sensors.json` and `twin_state.py` in one folder, with the output written there too, so the layer's sublayer path is relative. In the example files they're in two: copy `usd/MBR-C01.usdc` and `usd/textures/` from `project/gasplant/twin/usd/`, and the other three from `project/gasplant/twin/`, into an empty folder, and run there. Keep the supplied `MBR-twin-1200.usda` and `MBR-twin-1445.usda` somewhere else, to compare yours with.

The 12:00 layer, before the trip, has all twelve in the normal band. Open either in any USD tool and you see the model as issued, with that moment's state over it: Chapter 111 does it in Omniverse, Chapter 112 in Unreal.

USD needs no Blender for this: `twin_state.py` runs in any Python with `pxr` (the `usd-core` package), in Kit's Python, or in Blender's, which is how the book runs it:

```bash
blender -b --factory-startup --python twin_state.py -- MBR-C01.usdc readings.csv sensors.json 2027-06-01T14:45:00 MBR-twin-1445.usda
```

## Check your results

| Check | Expected |
| --- | --- |
| Export report | The Quarter has 4,076 IFC elements. Check 3,690 tagged prims and 386 entries in `RHQ-C01-omitted.csv`. The pit opening cuts the slab and belongs in the omissions list. Confirm the three lifts, both bridge pairs, the 12 balcony doors, the south and north glazed entrances and 35 replacement windows are on the stage. Check that the two original loading pairs are in the omissions list. The gas plant has 1,008 tagged prims for 1,009 elements. |
| A sensor's prim | `ifc:class`, `ifc:tag`, its `ifc:pset:` values |
| `MBR-twin-1200.usda` | 12 instruments, all `normal` |
| `twin_state.py` with a column removed from a copy of `readings.csv` | `FAIL  …: no reading at …`, and no layer written |
| `MBR-twin-1445.usda` | 5 `warning`, the rest `normal` |
| The model layer | Unchanged by the state layers: the same file, the same hash |

## Common problems

**The IFC data isn't on the prims.**
: The exporter writes custom properties only when asked: `export_custom_properties=True`. Then it writes them as `userProperties:`, which the second pass moves.

**`the length of IDProperty names is limited to 63 characters`.**
: A property's name is too long for Blender. Send the property sets as one JSON string and spread them out in USD, as the script does.

**Everything is dark outside Blender, or the cameras see too little.**
: Blender's sun strength and its cameras' units don't carry over. Set the light's intensity and the cameras' lenses in millimetres in the USD, as the second pass does.

**A status doesn't show.**
: The look's material binding wins. Bind the status material with `strongerThanDescendants`.

## Checkpoint

No model changes. New: `scripts/twin/usd_export.py` and the `--usd` option of both render scripts; `project/gasplant/twin/` with `simulate.py`, `readings.csv`, `sensors.json` and `twin_state.py`, and in `twin/usd/` the gas plant's `MBR-C01.usdc` with its two state layers, `MBR-twin-1200.usda` and `MBR-twin-1445.usda`.

## Next

[Chapter 111](111-omniverse.md) opens the twin in NVIDIA Omniverse.

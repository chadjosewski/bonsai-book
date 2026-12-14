# Reference project checkpoints

The book follows one building from an empty file to coordinated documentation. Each chapter that changes the model saves a checkpoint here, so a reader can start any chapter without doing the ones before it.

## The building

| | |
| --- | --- |
| Use | Shops on the ground floor, offices above |
| Footprint | 18 m × 12 m |
| Grid | 01–04 at 6 m centres along X; A–C at 6 m centres along Y |
| Storeys | Ground Floor ±0.000 · Level 1 +4.000 · Level 2 +7.200 · Roof +10.400 |
| Schema and units | IFC4, metres, square metres, cubic metres |
| Location (illustrative) | Karlsruhe, Germany · ETRS89 / UTM zone 32N (EPSG:25832) |

The coordinates are made up for teaching. They are not survey data.

## Files

Naming: `NN-short-description.ifc`, where `NN` is the chapter number. Every checkpoint is saved with the Bonsai version named in `docs/about/edition.md`.

| File | State after |
| --- | --- |
| `06-first-project.ifc` | Chapter 6, a standalone exercise not used by later chapters: IFC4 in metres, the default site, building and storey, and column C-01, 2 m high, standing on the storey |
| `07-project-setup.ifc` | Chapter 7: schema, units, header and project name |
| `08-spatial-structure.ifc` | Chapter 8: site, building and four storeys |
| `09-grids.ifc` | Chapter 9: structural grid |
| `10-georeferenced.ifc` | Chapter 10: projected CRS and map conversion |
| `11-libraries.ifc` | Chapter 11: first wall, slab, column and door types |
| `12-walls.ifc` | Chapter 12: EW-340 wall type and exterior walls on three storeys |
| `13-slabs.ifc` | Chapter 13: SL-220 slab type, four slabs, walls trimmed to the slabs |
| `14-structure.ifc` | Chapter 14: column and beam types, two columns and a beam on grid B |
| `15-openings.ifc` | Chapter 15: parametric door and window types, south facade door and windows |
| `16-stair.ifc` | Chapter 16: stair flight, stairwell opening and railing |
| `17-coverings.ifc` | Chapter 17: floor finishes on three storeys and the roof build-up |
| `18-spaces.ifc` | Chapter 18: spaces with names, numbers and quantities; tenancy zones |
| `19-custom-elements.ifc` | Chapter 19: the shop counter as IfcFurniture |
| `20-types.ifc` | Chapter 20: occurrences named by type, unused types purged |
| `21-materials.ifc` | Chapter 21: surface styles and physical properties on every material |
| `22-psets.ifc` | Chapter 22: standard property sets on the wall, slab, column, beam, door and window types (the stair and railing types keep the sets their tools made; FL-80, RF-260 and SP01 have none), an occurrence override, the KMU_Handover custom set |
| `templates/kmu-psets.ifc` | Chapter 22: property set template for KMU_Handover |
| `23-classification.ifc` | Chapter 23: Uniclass on the eleven element types (not SP01) and the three spaces; DIN 277-2 room-use codes (bSDD version 2024.0.1) on the spaces |
| `24-bulk.ifc` | Chapter 24: KMU_Handover cost group and supplier on all external walls |
| `25-validated.ifc` | Chapter 25: Warranty added; passes every specification in `ids/kmu-requirements.ids` |
| `ids/kmu-requirements.ids` | Chapter 25: the reference project's IDS; `ids/make_ids.py` regenerates it with IfcTester |
| `26-drawings.ifc` | Chapter 26: ground floor and Level 1 plans, Level 1 RCP, south elevation, east section |
| `27-annotation.ifc` | Chapter 27: room label, door and window tags, stair arrow, dimensions; tidied grid and level marks |
| `28-styles.ifc` | Chapter 28: all drawings use `drawings/assets/kmu.css` |
| `drawings/assets/kmu.css` | Chapter 28: the office drawing standard, Bonsai's `default.css` plus line weights and material hatches |
| `29-sheets.ifc` | Chapter 29: sheets A-101, A-102 (A3) and A-201 (A2) at revision P01 |
| `layouts/*.svg` | Chapter 29: sheet layouts with the drawing positions used in the book |
| `30-schedules.ifc` | Chapter 30: door and window schedule, room schedule, sheet A-601 |
| `schedules/*.ods`, `schedules/*.json` | Chapter 30: the schedule spreadsheets with column widths, and their export settings |
| `31-quantities.ifc` | Chapter 31: base quantities on every element (with fallback) |
| `32-costs.ifc` | Chapter 32: EUR currency, the manual "Design-stage estimate" and the CSV-imported "design-estimate" cost schedules |
| `costs/design-estimate.csv`, `costs/design-stage-estimate.xlsx` | Chapter 32: the cost CSV for import, and the XLSX export |
| `33-work-schedule.ifc` | Chapter 33: "Construction programme" work schedule with tasks, dependencies, outputs and a 5-day calendar |
| `schedules/construction-programme.xml` | Chapter 33: the programme exported as Microsoft Project XML |
| `34-structural.ifc` | Chapter 34: force units and the analytical model of frame B, with supports and a dead load case |
| `scripts/frame_b.py` | Chapter 34: the script that adds frame B's members and connections |
| `35-services.ifc` | Chapter 35: DU-400x200 duct type, a supply air run with a bend on Level 1, system SA-01 with flow directions |
| `36-handover.ifc` | Chapter 36: numbered windows and floor finishes, manufacturer and warranty data, the facilities contact |
| `fm/kmu-cobie.xlsx` | Chapter 36: the COBie 2.4 export |
| `37-federated.ifc` | Chapter 37: the architectural model without ducts, linking `disciplines/kmu-mep.ifc` |
| `disciplines/kmu-mep.ifc` | Part 7: the mechanical consultant's model, systems SA-01 and SA-02 |
| `scripts/make_mep.py` | Part 7: how `kmu-mep.ifc` was made |
| `38-validated.ifc` | Chapter 38: Chapter 37's model cleaned until it validates without errors |
| `clash/kmu-clash-sets.json` | Chapter 39: the two clash sets, services against structure and clearance |
| `bcf/kmu-coordination.bcf` | Chapter 40: two coordination topics for the services consultant, BCF 2.1 |
| `scripts/make_tower.py` | Chapter 42: generates the 20-storey test tower (not committed; about 5 MB) |
| `city/kmu-neighbours.city.json`, `city/kmu-neighbours.ifc` | 41.1: three made-up neighbouring buildings as CityJSON, and converted to IFC (LoD 1) |
| `43-scripted.ifc` | Chapter 43: the KMU_Daylight property set on the three spaces |
| `scripts/window_report.py`, `scripts/wall_volumes.py`, `scripts/daylight.py` | Chapter 43: a CSV report, a geometry check and the daylight script |
| `recipes/DaylightCheck.py` | Chapter 44: the daylight script as an IfcPatch recipe |
| `46-render.ifc` | Chapter 46: glass and aluminium window materials, Render styles, and External styles pointing at `render/kmu-materials.blend` |
| `render/kmu-materials.blend`, `render/render_scene.py` | Chapter 46: the Cycles material library and the script that sets up the render scene |

Licence: CC BY-SA 4.0.

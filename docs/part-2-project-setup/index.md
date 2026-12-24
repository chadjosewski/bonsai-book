---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 2 · Setting up a project

Part 2 sets up the reference project properly before any walls go in. You'll choose the schema and units, build a clean spatial structure, lay out a structural grid, place the building in real-world coordinates, and bring in the first reusable element types.

None of this is glamorous, and all of it is hard to fix later. A storey at the wrong elevation, a model in the wrong units or a site in the wrong place will follow the project into every drawing, schedule and coordination meeting.

## Chapters

- [9. Schemas, units and templates](09-schemas-units-templates/index.md)
- [10. The spatial structure](10-spatial-structure/index.md)
- [11. Grids and levels](11-grids-and-levels.md)
- [12. Georeferencing](12-georeferencing.md)
- [13. Libraries and reusable types](13-libraries.md)

## The reference building

From here on, the book follows one building from an empty file to coordinated documentation.

| | |
| --- | --- |
| Use | Shops on the ground floor, offices above |
| Footprint | 18 m × 12 m |
| Grid | 01–04 at 6 m centres along X; A–C at 6 m centres along Y |
| Storeys | Ground Floor ±0.000 · Level 1 +4.000 · Level 2 +7.200 · Roof +10.400 |
| Schema and units | IFC4; metres, square metres, cubic metres |
| Location (illustrative) | Karlsruhe, Germany · ETRS89 / UTM zone 32N (EPSG:25832) |

The location and coordinates are made up for teaching. They are not survey data.

### Checkpoints

Each chapter in this part ends by saving a checkpoint. If you want to skip a chapter, download the checkpoint from the chapter before it and open it with **File › Open IFC Project**.

| After chapter | Checkpoint |
| --- | --- |
| 9 | [`09-project-setup.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/09-project-setup.ifc) |
| 10 | [`10-spatial-structure.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/10-spatial-structure.ifc) |
| 11 | [`11-grids.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/11-grids.ifc) |
| 12 | [`12-georeferenced.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/12-georeferenced.ifc) |
| 13 | [`13-libraries.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/13-libraries.ifc) |

## What you need

- Bonsai installed and working ([Chapter 2](../part-1-foundations/02-installation.md)).
- Comfort with the Properties editor and the Project Overview tab ([Chapter 5](../part-1-foundations/05-interface/index.md)).
- About two hours for the whole part.

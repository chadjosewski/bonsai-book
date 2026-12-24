---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 14 · Specialist domains

Work beyond the building model: roads and bridges in IFC4X3, the ground under the site, models far bigger than the reference building, laser scans of what's already there, and the project's place on the map.

Except for Chapter 95, which uses a generated test tower, these chapters work on the Rheinhafen Quarter, each with a model of its own beside the building models, in the same coordinates.

## Chapters

- [93. IFC4X3 and infrastructure: alignments, roads and bridges](93-infrastructure-ifc4x3.md)
- [94. Geotechnics and site: AGS boreholes and terrain](94-geotechnics-and-site.md)
- [95. Working with large models](95-large-models.md)
- [96. Point clouds and survey-to-BIM](96-point-clouds-survey-to-bim.md)
- [97. GIS integration and CityJSON](97-gis-and-cityjson.md)

## Checkpoints

| After chapter | Checkpoint |
| --- | --- |
| 93 | `project/harbour-road/RD-01-road.ifc`, IFC4X3: the access road and the bridge's first pier |
| 94 | `project/harbour-geo/GEO-01-boreholes.ifc`, IFC4X3, from the site investigation's AGS file |
| 95 | No model changes |
| 96 | `project/harbour-site/SIT-02-scan.ifc`, and the scan, `scan/RHQ-VMW-warehouse-scan.ply` |
| 97 | No model changes; GeoJSON for GIS |

## What you need

- Part 13's way of working: a Python 3 outside Blender with IfcOpenShell, and the habit of checking a script's result in Bonsai.
- For Chapter 97, pyproj (`pip install pyproj`) and, to look at the result, a GIS such as QGIS.
- Comfort running a Python script from the command line, for Chapter 95's test tower.

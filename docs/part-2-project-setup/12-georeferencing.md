---
shots:
- id: 12-03
  file: images/12-03-two-coordinate-checks.png
  kind: ui
  status: manual
- id: 12-01
  file: images/12-01-georeferencing-panel.png
  kind: ui
  size: [1225, 1280]
  status: recipe
  checkpoint: 12-georeferenced
  crop: [3228, 1200, 3840, 1840]
  teardown: C.restore_panels()
  setup: |
    C.restore_panels()
    bpy.ops.bim.enable_editing_georeferencing()
    C.open_panels(["BIM_PT_gis"], {"BIM_PT_gis"})
    C.tab("PROJECT")
    C.properties_width(610)
    C.pscroll_end()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [13 · Local coordinates, grid north and true north](../v1-5-part-02/013.md).

# 12. Georeferencing

--8<-- "tested-on.md"

So far the reference building sits at the origin of an empty world. Georeferencing tells IFC where that origin is on the earth's surface, so the model lines up with survey data, site plans, GIS layers and other consultants' models. In this chapter you'll give the reference building a coordinate reference system and a map position.

## Concepts

### Three sets of coordinates

| Coordinates | Origin | Typical values |
| --- | --- | --- |
| **Local** (project) | A point you choose on or near the building, usually a grid intersection | Small: tens of metres |
| **Map** | The origin of a map projection, such as a UTM zone | Large: hundreds of thousands of metres east, millions north |
| **Blender** | Blender's scene origin | Normally the same as local. Bonsai can offset them when a model arrives in map coordinates. |

You model in local coordinates, because small numbers keep the geometry precise and the numbers readable. Georeferencing stores the link between local and map coordinates.

### How IFC4 stores it

Two entities do the work:

- **`IfcProjectedCRS`** names the coordinate reference system (CRS). Its `Name` is an EPSG code, the standard identifier for coordinate systems. `EPSG:25832` is *ETRS89 / UTM zone 32N*, used across much of Germany.
- **`IfcMapConversion`** says where the local origin lands in that CRS. It holds:
    - **Eastings** and **Northings**: the map coordinates of the local origin.
    - **OrthogonalHeight**: its height above the vertical datum.
    - **XAxisAbscissa** and **XAxisOrdinate**: the direction of the local X axis on the map. Leave them empty when the building's grid is aligned with grid north.
    - **Scale**: the conversion factor between local and map units. Leave it at 1 when both use metres.

### True north and grid north

*Grid north* is the Y direction of the map grid. *True north* points to the geographic pole. In a UTM zone they can differ by a few degrees. The map conversion relates your model to grid north. The **True North** sub-panel records true north separately for sun studies.

The KMU office is square to the grid, so its grid rotation is zero. This exercise leaves true north unset. Before using the building for a sun study, obtain the true direction at the site and check it independently. An accurate position at the origin alone tells you nothing about rotation.

## Add georeferencing

Carry on in your file from Chapter 11, or open [`11-grids.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/11-grids.ifc) if you're starting here. Either way, use **Save IFC Project As** now to save it as `12-georeferenced.ifc` (or a name of your own), so the Chapter 11 file stays as it was.

1. Open *Project Overview › Geometry › Georeferencing*. It reads **Not Georeferenced**.
2. Leave the drop-down on `IfcMapConversion` and click **+**.
3. Click the **edit** icon (pencil) on the **Projected CRS** row.
4. Under **Projected CRS**, set:
    - **Name**: `EPSG:25832`
    - **Description**: `ETRS89 / UTM zone 32N`
    - **GeodeticDatum**: `ETRS89`
    - **MapProjection**: `UTM`
    - **MapZone**: `32N`
    - **MapUnit**: METRE
5. Under **Coordinate Operation**, set:
    - **Eastings**: `456500`
    - **Northings**: `5428500`
    - **OrthogonalHeight**: `115`
6. Leave **Angle**, **XAxis Abscissa** and **XAxis Ordinate** empty and **Scale** at 1.
7. Click the **tick** on the **Projected CRS** row.

![Screenshot 12-01 · Georeferencing the reference building](images/12-01-georeferencing-panel.png){ width="612" }

The panel now shows the values read-only. The grid intersection A/01, which is the local origin, is at 456 500 E, 5 428 500 N, 115 m above the datum.

!!! warning "Don't keep the default CRS"
    Bonsai fills in `EPSG:3857` as a starting value. That's *Web Mercator*, the projection used by online maps. It distorts distances a great deal away from the equator: around 50 % in Germany. Never use it for a building model. Replace it with the CRS your surveyor or local authority uses.

!!! note "Where do the real numbers come from?"
    The numbers above are illustrative. On a real project they come from the site survey: the surveyor gives you the map coordinates and height of a reference point you can find in the model, usually a grid intersection or a corner of the plot. Don't take them from an online map: online maps use a different CRS and are only accurate to a few metres.

## The Georeferencing panel in full

*Project Overview › Geometry › Georeferencing* has the main panel and four sub-panels, which start collapsed.

### Georeferencing

| Control | What it does |
| --- | --- |
| Eye, in the header (with **Size**) | Draws the model's coordinate axes and the north directions at the origin in the Viewport. **Size** scales the drawing. The same as *Georeference* in Bonsai Decorators ([Chapter 5](../part-1-foundations/05-interface/index.md#the-viewport-header)) |
| Drop-down and **+** | Shown while the model isn't georeferenced. Choose how to georeference and click **+**. In IFC4 the only choice is **IfcMapConversion**. IFC4X3 adds others, such as **IfcRigidOperation**, a plain shift with no scale |
| Pencil, on the **Projected CRS** row | Edits the CRS and the coordinate operation. The tick saves and the cross cancels |
| **X**, on the **Projected CRS** row | Removes the georeferencing |
| **Angle**, **XAxis Abscissa**, **XAxis Ordinate** | Three ways of entering the same thing, the direction of the model's X axis on the map. Type an angle and Bonsai fills in the other two. The round button beside them empties all three, which means "aligned with grid north" |
| ***Angle to Grid North** | Read-only. The angle Bonsai works out from the values stored |

Below the editing fields, every attribute of the CRS and the coordinate operation is listed with its unit.

### Blender Coordinates

Read-only. Where Blender's scene origin sits in the project's *local* coordinates: its **Eastings**, **Northings** and **OrthogonalHeight**, and the **Angle to Grid North**. Zeros here mean only that Blender's origin and the project's origin are the same point; they say nothing about where that point is on the map. In this chapter's file the same origin is at 456500 E, 5428500 N, 115 m on the map. The values are zero unless Bonsai moved the model near Blender's origin when it opened (see *False Origin Mode* in [Chapter 7](../part-1-foundations/07-exploring-a-model/index.md#advanced-load-settings)). Then the panel also says **Temporary Offset Is Active**. The offset is only for display, and isn't saved to the IFC.

### World Coordinate System

The project's own coordinate system. Normally it reads **No WCS Transformation**, which is what you want. If a file arrives with **Unrecommended Transformation Found**, its world coordinate system is shifted or rotated, which some software mishandles. The pencil lets you edit its **X**, **Y**, **Z** and **Rotation**. Leave it alone unless you know why it was set.

### True North

The direction of true north, for sun studies. It reads **No True North Found** until you set it. The pencil edits it as an **Angle** or as **Abscissa** and **Ordinate**, the **X** removes it, and ***Angle to True North** shows the angle Bonsai works out.

### Georeferencing Calculator

Converts single points between coordinate systems. Type **Local** coordinates and the **Map** coordinates update, or the other way round. The target button beside **Local** fills it in from the 3D cursor. If Blender's display is offset, a **Blender** row appears as well. Use it to check a point against the survey: put the 3D cursor on a grid intersection, click the target button, and compare the map coordinates with the surveyor's. If the Blender row is showing, an offset is active: the target button sits on the **Blender** row then, so read the **Local** and **Map** rows it fills in.

Check two points, not one. One point only tests the origin; a second, well away from it, also tests direction and scale. In this chapter's model:

| Grid intersection | Local (x, y, z) | Map (E, N, height) |
| --- | --- | --- |
| A/01 | 0, 0, 0 | 456500, 5428500, 115 |
| C/04 | 18, 12, 0 | 456518, 5428512, 115 |

![The Georeferencing Calculator with A/01 and C/04 typed in as local coordinates, and the map coordinates it gives](images/12-03-two-coordinate-checks.png){ width="760" }

A wrong angle would move C/04 sideways on the map, and a wrong scale would make the distance between the two points something other than 21.6 m.

## Georeferencing in IFC2X3

IFC2X3 has no `IfcMapConversion` or `IfcProjectedCRS`. Bonsai can store the same information in property sets instead, a workaround published by buildingSMART, and shows **IFC2X3 Fallback In Use** when it does. Not every program reads that workaround. If georeferencing matters, use IFC4.

## Check a model you've received

When a model arrives from someone else, look at this panel before you link it to your own:

- **Not Georeferenced** means you have to agree a shared local origin with the sender instead.
- Check that the CRS is the one your project uses, not `EPSG:3857` or a different zone.
- Check the Eastings and Northings against your own. Two models of the same site should be within metres of each other, not kilometres.

## Common problems

**There's no edit icon, only +.**
: The project isn't georeferenced yet. Click **+** first.

**My edits disappeared.**
: Click the **tick** to save. The **×** next to it discards your changes.

## Checkpoint

[`12-georeferenced.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/12-georeferenced.ifc): everything from Chapter 11 plus `IfcProjectedCRS` EPSG:25832 and an `IfcMapConversion` placing the local origin at 456 500 E, 5 428 500 N, 115 m.

## Next

[Chapter 13](13-libraries.md) brings in the first element types from a library.

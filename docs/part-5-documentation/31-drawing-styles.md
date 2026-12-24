---
shots:
- id: 31-01
  file: images/31-01-epset-drawing.png
  kind: ui
  size: [1264, 1092]
  status: recipe
  checkpoint: 31-styles
  crop: [3190, 880, 3822, 1426]
  setup: |
    C.select(C.activate_drawing("GROUND FLOOR PLAN"))
    C.tab("OBJECT")
    C.properties_width(660)
- id: 31-02
  file: images/31-02-styled-plan.png
  kind: ui
  size: [1120, 880]
  status: recipe
  checkpoint: 31-styles
  drawing: GROUND FLOOR PLAN
  setup: |
    C.create_drawing("GROUND FLOOR PLAN")
- id: 31-03
  file: images/31-03-wall-detail.png
  kind: ui
  size: [720, 336]
  status: recipe
  checkpoint: 31-styles
  drawing: GROUND FLOOR PLAN
  px_per_mm: 12
  crop: [480, 1800, 1200, 2136]
  setup: |
    C.create_drawing("GROUND FLOOR PLAN")
- id: 31-04
  file: images/31-04-styled-section.png
  kind: ui
  size: [1040, 800]
  status: recipe
  checkpoint: 31-styles
  drawing: EAST SECTION
  setup: |
    C.create_drawing("EAST SECTION")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [37 · Drawing styles and linework](../v1-5-part-05/037.md).

# 31. Drawing styles

--8<-- "tested-on.md"

Bonsai's default drawings are legible but crude: everything cut is solid black, and every projected line has the same weight. In this chapter you'll write the reference office's drawing standard as a stylesheet: a line hierarchy, and a hatch for each material in the walls and slabs. Every drawing that's set to use the stylesheet picks the standard up. New drawings pick it up too, but only once you've made it the default ([below](#use-the-stylesheet)); until then, each new drawing starts with Bonsai's own `default.css`.

## Concepts

### Drawings are styled with CSS

An SVG drawing is styled the same way as a web page, with **CSS** (Cascading Style Sheets). Each drawing names its stylesheet in `EPset_Drawing.Stylesheet`. When you create the drawing, Bonsai copies that stylesheet into the SVG. If you change the stylesheet, create the drawing again to see the change.

CSS rules pick lines by their **classes**. Bonsai gives every element in the drawing classes describing it. A wall layer cut by the plan is written like this (trimmed):

```xml
<g class="IfcWall material-EW340 IfcMaterialLayer
          layer-material-Calciumsilicatemasonry layer-material-category-block cut">
```

| Class | Means | Example |
| --- | --- | --- |
| `IfcWall`, `IfcColumn`, … | The IFC class | `IfcWall` |
| `cut` or `projection` | Cut by the camera, or seen beyond it | `cut` |
| `material-…` | The element's material set, spaces and punctuation removed | `material-EW340` |
| `IfcMaterialLayer` | One layer of a layered element (needs **Generate Material Layers**, Chapter 29) | |
| `layer-material-…` | That layer's material name | `layer-material-Mineralwool` |
| `layer-material-category-…` | That layer's material category ([Chapter 24](../part-4-data/24-materials-layers-profiles.md)) | `layer-material-category-block` |
| `PredefinedType-…` | An annotation's type | `PredefinedType-DIMENSION` |

A rule such as this one gives every cut layer of masonry a diagonal hatch:

```css
.layer-material-Calciumsilicatemasonry { fill: url(#diagonal1); }
```

`#diagonal1` is a pattern in `drawings/assets/patterns.svg`. Bonsai's default patterns include `diagonal1`–`3`, `crosshatch1`–`3`, `brick`, `concrete`, `sand`, `earth`, `glass`, `wood`, `steel` and others.

### Line weights are in millimetres

The SVG's units are paper millimetres, so `stroke-width: 0.5` is a 0.5 mm pen, whatever the drawing's scale. Bonsai's defaults are 0.35 mm for cut lines and 0.25 mm for projection.

## The office standard

The reference office's standard is in the repository as [`project/drawings/assets/kmu.css`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/drawings/assets/kmu.css). It's Bonsai's `default.css` with this block added at the end, where later rules win:

```css
/* Line hierarchy: heavy cut outlines, light projection */
.cut { fill: white; stroke: black; stroke-width: 0.5; }
.projection { stroke: #444444; stroke-width: 0.18; }

/* Spaces are volumes, so a plan cuts them too. Keep them invisible:
   without this, the white .cut fill above would cover the whole room. */
.IfcSpace.cut { fill: none; stroke: none; }

/* Layers inside a cut element: thin dividing lines */
.IfcMaterialLayer.cut { stroke-width: 0.13; }

/* Material hatches, by material name (spaces removed) */
.layer-material-Render,
.layer-material-Gypsumplaster { fill: #eeeeee; }
.layer-material-Mineralwool,
.layer-material-EPSinsulation { fill: url(#diagonal3); }
.layer-material-Calciumsilicatemasonry { fill: url(#diagonal1); }
.layer-material-Reinforcedconcrete { fill: url(#concrete); }
.layer-material-Cementscreed { fill: url(#sand); }
.layer-material-Ceramictiles { fill: #dddddd; }
.layer-material-Bituminousmembrane { fill: black; }
.layer-material-Gravel { fill: url(#earth); }

/* Columns and beams use profile sets, not layers: style by class */
.IfcColumn.cut, .IfcBeam.cut { fill: url(#concrete); }

/* Doors and windows in projection: a touch heavier than other projection */
.IfcDoor.projection, .IfcWindow.projection { stroke: black; stroke-width: 0.25; }

/* Grids lighter than the building. Don't change their stroke-width:
   the grid bubbles are SVG markers, and markers scale with it. */
.PredefinedType-GRID { stroke: #666666; }
```

Two rules are there because of mistakes made while testing them:

- **`.IfcSpace.cut`.** The default stylesheet hides spaces with a rule *before* its `.cut` rule. Adding a white `.cut` fill at the end overrode it, and the plan came out empty: the shop's space, cut by the plan, was painted white over everything inside it. When two rules are equally specific, the later one wins.
- **The grid note.** Thinner grid lines also shrank the grid bubbles, which are SVG markers sized by the line's width.

## Use the stylesheet

If you're starting here, open [`30-annotation.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/30-annotation.ifc).

There are two separate settings: each existing drawing's own **Stylesheet**, and the default that new drawings start with. Set up both, in this order:

1. Copy [`kmu.css`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/drawings/assets/kmu.css) into the `drawings/assets/` folder next to your IFC file, beside `default.css`. The path is relative to the IFC file, so the folder must be there, not anywhere else.
2. Make it the default for new drawings: in Bonsai's add-on preferences, set **Default Stylesheet** to `drawings/assets/kmu.css`. This is a preference of yours, stored with your Blender settings, not in the IFC: on another computer, or for a colleague, it's `default.css` again unless they set it too ([Per-project defaults](#drawing-preferences) shows how to put it in the file instead).

Then point the existing drawings at it:

1. Select a drawing's camera. A quick way: activate the drawing, then click its camera's frame in the Viewport.
2. In *Object Information › Property Sets*, click the **pencil** on `EPset_Drawing`, set **Stylesheet** to `drawings/assets/kmu.css`, and save.
3. Repeat for the other four drawings, then tick them all and ++shift++-click **Create Drawing**.

To check both settings, open one of the five drawings' SVGs and a new drawing's: both should show the wall layers hatched, as below. A new drawing in plain black means the default isn't set.

![Screenshot 31-01 · EPset_Drawing on the ground floor plan, pointing at kmu.css](images/31-01-epset-drawing.png){ width="610" }

`EPset_Drawing` holds the rest of the drawing's settings too: the exclude filter from Chapter 29, the scale, and the paths to markers, symbols and patterns.

![Screenshot 31-02 · The ground floor plan in the office standard](images/31-02-styled-plan.png){ width="560" }

The walls now show their build-up, the columns are hatched as concrete, and the grid sits back behind the building. Zoomed in, each layer of the external wall is visible: render, insulation, masonry and plaster.

![Screenshot 31-03 · The south-west corner of the plan, enlarged: four wall layers](images/31-03-wall-detail.png){ width="480" }

The section shows the same standard applied to slabs and the roof build-up:

![Screenshot 31-04 · The east section in the office standard](images/31-04-styled-section.png){ width="520" }

!!! note "Why two settings"
    **Default Stylesheet** is only read when a drawing is added, to fill in its `EPset_Drawing`. Drawings that already exist keep the stylesheet they were created with, which is why the five drawings above needed editing one by one.

## Test changes in a browser

Because the SVG carries a copy of the stylesheet, you can experiment without Blender. Open a drawing in a web browser, press ++f12++ for the developer tools, and edit the CSS in the `<style>` element: the browser updates the drawing as you type. When a change works, copy it into `kmu.css` and create the drawings again.

## Building your own standard

- **Name materials consistently.** Rules target material names, so `Mineral wool` in one project and `Mineralwool insulation` in the next won't match the same rule. A project library ([Chapter 13](../part-2-project-setup/13-libraries.md)) with fixed material names makes a stylesheet reusable.
- **Prefer categories for broad rules.** `layer-material-category-concrete` catches every concrete material, whatever its name. Use names for exceptions.
- **Keep the default intact.** Add your rules at the end of a copy, as `kmu.css` does, rather than editing `default.css`. Bonsai restores the default file whenever it's missing, and updates may change it.
- **Keep the assets with the project.** The `drawings/assets` folder is part of the project, like the IFC file. Put it under version control too.

## EPset_Drawing in full

Every drawing's settings live in its `EPset_Drawing`. Most are set by the *Active Drawing* panel ([Chapter 29](29-drawings-and-views/index.md#active-drawing)), but you can edit any of them on the camera's property set:

| Property | Set by | What it holds |
| --- | --- | --- |
| **TargetView** | Target View | `PLAN_VIEW`, `ELEVATION_VIEW`, `SECTION_VIEW`, `REFLECTED_PLAN_VIEW` or `MODEL_VIEW` |
| **Scale**, **HumanScale** | Scale | The ratio as a fraction (`1/100`) and as printed (`1:100`). Imperial projects start at `1/96`, printed `1/8"=1'-0"` |
| **IsNTS** | The NTS icon | Not to scale |
| **HasUnderlay**, **HasLinework**, **HasAnnotation** | The three layer toggles | Which layers to generate |
| **LineworkMode**, **FillMode**, **CutMode**, **DPI** | Active Drawing | As in Chapter 29 |
| **UseEdgeClassification**, **RenderCreases**, **RenderSharp**, **RenderFlush**, **ValleyAngleMinDegrees**, **RidgeAngleMinDegrees** | Edge classification | As in Chapter 29 |
| **Include**, **Exclude** | Element Filters | The filters, as selector queries |
| **GlobalReferencing** | — | For sections and elevations: whether their marks appear on the other drawings. On by default; turn it off for a detail section you don't want marked everywhere |
| **Stylesheet**, **Markers**, **Symbols**, **Patterns** | — | The CSS file and the three SVG libraries, relative to the IFC file |
| **ShadingStyles**, **CurrentShadingStyle** | Drawing Underlay | The JSON file of underlay styles and the one in use |
| **DecimalPlaces**, **MetricPrecision**, **ImperialPrecision** | — | Not there by default. Add them for dimension formatting ([Chapter 30](30-annotation.md#dimension-the-plan)) |

## Drawing preferences

New drawings take their file paths from Bonsai's add-on preferences (*Edit › Preferences › Add-ons › Bonsai*):

- **Drawing**: **Default Sheets Directory** (`sheets/`), **Default Layouts Directory** (`layouts/`), **Default Titleblocks Directory** (`layouts/titleblocks/`), **Default Drawings Directory** (`drawings/`), **Default Stylesheet** (`drawings/assets/default.css`), **Default Stylesheet for Schedules** (`drawings/assets/schedule.css`), **Default Markers**, **Default Symbols**, **Default Patterns**, **Default Shading Styles** and **Default Shading Style**, the **Drawing Font** (*OpenGost Type B TT*), **Imperial Precision** (`1/32`), **Classes to Wireframe** and **Classes that are not cut**.
- **Command Paths**: programs to use instead of your system's defaults: **SVG Command** (to open drawings and sheets), **Layout SVG Command**, **PDF Command**, **Spreadsheet Command**, and **SVG to PDF Command** for printing sheets to PDF ([Chapter 32](32-sheets-and-titleblocks.md)).

!!! tip "Per-project defaults"
    The preferences apply to every project on your computer. To fix the paths for one project instead, add a custom property set named `BBIM_Documentation` to the project (select the project in the Outliner, then *Property Sets › Custom Pset*). Bonsai reads `StylesheetPath`, `MarkersPath`, `SymbolsPath`, `PatternsPath`, `ShadingStylesPath`, `DrawingsDir`, `SheetsDir`, `LayoutsDir` and `TitleblocksDir` from it before falling back to the preferences. Because it's in the IFC file, the setting travels with the model.

## Common problems

**The drawing didn't change.**
: The stylesheet is copied when the drawing is created. Create it again. Also check that `EPset_Drawing.Stylesheet` names the right file, relative to the IFC file.

**Everything inside a room disappeared.**
: A `.cut` fill is covering the space. Add `.IfcSpace.cut { fill: none; stroke: none; }` after it.

**A hatch doesn't appear.**
: Check the class name in the SVG: open it in a text editor or the browser's developer tools and search for `layer-material-`. Spaces and punctuation are removed from material names, and the case must match.

**Grid bubbles or dimension arrows changed size.**
: They're markers, scaled by the line's stroke width. Leave `stroke-width` alone on grids, dimensions and level marks.

## Checkpoint

[`31-styles.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/31-styles.ifc): everything from Chapter 30, with all five drawings using `drawings/assets/kmu.css`. Put [`kmu.css`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/drawings/assets/kmu.css) in your `drawings/assets` folder before creating them.

## Next

[Chapter 32](32-sheets-and-titleblocks.md) puts the drawings on sheets with a title block, which also fills in the drawing and sheet numbers on every section and elevation mark.

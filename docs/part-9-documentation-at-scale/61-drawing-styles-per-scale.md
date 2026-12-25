---
shots:
- id: 61-01
  file: images/61-01-market-hall-existing.png
  checkpoint: ARC-21-styles
  drawing: B MARKET HALL EXISTING
  px_per_mm: 4
  setup: |
    C.create_drawing("B MARKET HALL EXISTING")
  kind: ui
  status: recipe
  project: harbour
- id: 61-02
  file: images/61-02-market-hall-demolition.png
  checkpoint: ARC-21-styles
  drawing: B MARKET HALL DEMOLITION
  px_per_mm: 4
  setup: |
    C.create_drawing("B MARKET HALL DEMOLITION")
  kind: ui
  status: recipe
  project: harbour
- id: 61-03
  file: images/61-03-market-hall-new.png
  checkpoint: ARC-21-styles
  drawing: B MARKET HALL NEW
  px_per_mm: 4
  setup: |
    C.create_drawing("B MARKET HALL NEW")
  kind: ui
  status: recipe
  project: harbour
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [75 · Office styles and phased drawings](../v1-5-part-09/075.md).

# 61. Office drawing styles per scale; demolition and new

--8<-- "tested-on.md"

A wall at 1:20 shows every layer, hatched, with a heavy outline. The same wall at 1:200 is a solid black band, and at 1:500 hardly a line. A refurbishment adds another dimension: the same wall is grey when it stays, yellow when it goes, and a new one beside it is red. In this chapter you'll extend the office stylesheet from [Chapter 31](../part-5-documentation/31-drawing-styles.md) so that every drawing styles itself by its scale, and set up the market hall's phase plans so their colours come from the model. By the end you'll have the checkpoint `ARC-21-styles.ifc`.

## Concepts

### Classes Bonsai writes for you

Every element in a Bonsai drawing is an SVG group with **classes**, and the stylesheet styles by class ([Chapter 31](../part-5-documentation/31-drawing-styles.md#drawings-are-styled-with-css)). Besides the element's class, material and layer, Bonsai writes two classes on each drawing's top group:

| Class | From | Example |
| --- | --- | --- |
| `scale-<n>` | `EPset_Drawing.Scale`, without the `1/` | `scale-100`, `scale-20` |
| `target-view-<view>` | The drawing's target view, without underscores | `target-view-PLANVIEW`, `target-view-SECTIONVIEW` |

Because every element is inside that group, a rule can depend on the scale: `.scale-200 .cut` applies to cut elements on 1:200 drawings only. One stylesheet then serves every scale, and a drawing changes style when you change its scale.

Each element's own group has classes too. On the balcony detail, for example, a cut layer of the Level 4 slab is drawn with `IfcMaterialLayer layer-material-Concrete IfcSlab material-SL250 layer-material-category-concrete 3i2qDFYifPBP8iUz0cv8jU cut`:

| Class | From | Example |
| --- | --- | --- |
| The IFC class | The element | `IfcSlab`, `IfcWall` |
| `material-<name>` | The element's material, or its layer set's name; `material-null` if it has none | `material-SL250`, `material-EW385` |
| `IfcMaterialLayer` | On each layer of a layered element, where it's cut | |
| `layer-material-<name>` | That layer's material | `layer-material-Concrete` |
| `layer-material-category-<category>` | The layer material's **Category**, if it has one | `layer-material-category-concrete` |
| The GlobalId | The element, so a rule can pick out one element | `3i2qDFYifPBP8iUz0cv8jU` |
| `cut` or `projection` | Whether this part is cut by the drawing's plane or seen beyond it | |

Names are written with everything but letters and digits removed: the material *Metal stud with gypsum board* becomes `layer-material-Metalstudwithgypsumboard`.

### Classes from the model: Metadata

A drawing can ask for more. List queries in its `EPset_Drawing.Metadata`, separated by commas, and Bonsai reads each one on every element and adds a class: the query, then a hyphen, then the value, both with everything but letters and digits removed.

| Metadata | An element's value | Class written |
| --- | --- | --- |
| `/Pset_.*Common/.Status` | `DEMOLISH` | `PsetCommonStatus-DEMOLISH` |
| `type.Name` | `EW-385` | `typeName-EW385` |
| `Pset_DoorCommon.FireRating` | `T30-RS` | `PsetDoorCommonFireRating-T30RS` |

An element without the value, or with an empty or false one, gets no class for that query.

So the phase recorded in [Chapter 46](../part-7-a-larger-project/46-phasing.md) can drive a colour, a fire rating a hatch, a type a line style. Metadata is per drawing: only drawings that ask for it get the classes, so the same stylesheet can colour phases on the phase plans and leave everything else plain.

### Phase drawings

A refurbishment is drawn three times, each from the same model:

| Drawing | Shows | Leaves out | Colours |
| --- | --- | --- | --- |
| Existing | The building as found: existing and to be demolished | New | None: it's a survey |
| Demolition | The same | New | Demolition yellow, existing grey |
| New | The building as it will be: existing and new | Demolition | Existing grey, new red |

Which elements are drawn is the **Exclude** filter; how they're coloured is **Metadata** and the stylesheet.

## Extend the office stylesheet

Start from the KMU stylesheet of Chapter 31, `kmu.css`, and add rules per scale at the end, where they override what's above. The office's agreed weights, in mm on paper:

| Scale | Cut | Projection | Fills |
| --- | --- | --- | --- |
| 1:20 | 1.0, layers 0.35 | 0.25 | Hatches by material |
| 1:50 | 0.7, layers 0.18 | as default | Hatches by material |
| 1:100 | 0.5 (Chapter 31) | 0.18 | Hatches by material |
| 1:200 | 0.35 | 0.13 | Solid black, no layer lines |
| 1:500 | 0.35 | 0.1, grey | Solid black; doors and windows hidden |

As CSS:

```css
/* 1:200 and smaller: solid cut fills, no hatches, lighter projection */
.scale-200 .cut, .scale-500 .cut { fill: black; stroke-width: 0.35; }
.scale-200 .IfcMaterialLayer.cut, .scale-500 .IfcMaterialLayer.cut { stroke: none; }
.scale-200 .projection { stroke-width: 0.13; }
.scale-500 .projection { stroke-width: 0.1; stroke: #555555; }
.scale-500 .IfcDoor, .scale-500 .IfcWindow { display: none; }

/* 1:50: heavier outlines and every layer's dividing line */
.scale-50 .cut { stroke-width: 0.7; }
.scale-50 .IfcMaterialLayer.cut { stroke-width: 0.18; }

/* 1:20 and 1:10 details: full line weights */
.scale-10 .cut, .scale-20 .cut { stroke-width: 1.0; }
.scale-10 .IfcMaterialLayer.cut, .scale-20 .IfcMaterialLayer.cut { stroke-width: 0.35; }
.scale-10 .projection, .scale-20 .projection { stroke-width: 0.25; }

/* Railings of upright bars: two lines per bar, 110 mm apart, close up to solid black at 1:200 */
.scale-100 .IfcRailing.projection { stroke: #666666; stroke-width: 0.1; }
.scale-200 .IfcRailing.projection { stroke: #888888; stroke-width: 0.05; }
```

The last two rules are for one kind of element. A balcony railing has a 12 mm bar every 110 mm, which is 0.55 mm on paper at 1:200, and each bar is two lines. At the projection weight the railings merge into black bands and read as cut. Drawn lighter, they read as railings. Look for the same effect wherever a design repeats something small: louvres, gratings, slats.

The 1:100 weights are the stylesheet's own, so they need no rule. The finished file is [`project/harbour/drawings/assets/kmu.css`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/drawings/assets/kmu.css); keep the office's copy in the standard's `drawings` folder ([Chapter 50](../part-8-data-that-works/50-office-standard.md)).

!!! warning "Rules for a scale need its exact value"
    `scale-200` comes from `1/200`. A drawing at a custom scale such as `1/250` gets `scale-250`, which no rule mentions, and falls back to the default weights. Add a rule for every scale the office uses, or stick to the standard ones.

## Use it on every drawing

Every drawing names its stylesheet in `EPset_Drawing.Stylesheet`. Point them all at the office's, in the Python Console:

```python
import bonsai.tool as tool
import ifcopenshell.api.pset
import ifcopenshell.util.element as U

model = tool.Ifc.get()
for camera in model.by_type("IfcAnnotation"):
    if camera.ObjectType == "DRAWING":
        pset = U.get_pset(camera, "EPset_Drawing")
        ifcopenshell.api.pset.edit_pset(model, pset=model.by_id(pset["id"]),
                                        properties={"Stylesheet": "drawings/assets/kmu.css"})
```

Create the plans at 1:100, the elevations at 1:200 and the details at 1:20, and compare: the same walls, three weights.

## Check the stylesheet against the drawings

Create the ground floor plan and the balcony detail with `kmu.css`, and look closely: the plaster and insulation are hatched, but the concrete slab, the brick and the calcium silicate walls are plain white. The stylesheet's hatches were written for the KMU building, whose concrete is called *Reinforced concrete* and whose blocks are *Calcium silicate masonry*. The Rheinhafen Quarter's materials are *Concrete*, *Brick* and *Calcium silicate*, so their classes match no rule.

That's the stylesheet's weak point: a rule that matches nothing is silent. This script compares the material classes in the drawings with the ones `kmu.css` styles. Run it with the project's `drawings` folder, after creating a few drawings:

```python
import pathlib
import re
import sys

def css_classes(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)   # drop comments
    selectors = " ".join(re.findall(r"([^{}]+)\{", css))
    return set(re.findall(r"\.([A-Za-z_][\w-]*)", selectors))

def svg_classes(svg):
    svg = re.sub(r"<style.*?</style>", "", svg, flags=re.S)   # the stylesheet copied into each drawing
    found = set()
    for value in re.findall(r'class="([^"]*)"', svg):
        found.update(value.split())
    return found

drawings = pathlib.Path(sys.argv[1])
styled = css_classes((drawings / "assets" / "kmu.css").read_text(encoding="utf-8"))
drawn = set()
for svg in drawings.glob("*.svg"):
    drawn |= svg_classes(svg.read_text(encoding="utf-8"))

prefix = "layer-material-"
styled = {c for c in styled if c.startswith(prefix) and c != prefix + "category"}
drawn = {c for c in drawn if c.startswith(prefix) and not c.startswith(prefix + "category")}
for name in sorted(drawn - styled):
    print("drawn, no rule:  ", name)
for name in sorted(styled - drawn):
    print("rule, not drawn: ", name)
print(f"{len(drawn & styled)} of {len(drawn)} materials drawn have a rule")
```

```bash
python check_styles.py drawings
```

Before the fix, on the six drawings of Chapters 58 to 60, it prints:

```text
drawn, no rule:   layer-material-Brick
drawn, no rule:   layer-material-Calciumsilicate
drawn, no rule:   layer-material-Concrete
drawn, no rule:   layer-material-Glass
drawn, no rule:   layer-material-Metalstudwithgypsumboard
rule, not drawn:  layer-material-Bituminousmembrane
rule, not drawn:  layer-material-Calciumsilicatemasonry
rule, not drawn:  layer-material-Cementscreed
rule, not drawn:  layer-material-Ceramictiles
rule, not drawn:  layer-material-EPSinsulation
rule, not drawn:  layer-material-Gravel
rule, not drawn:  layer-material-Reinforcedconcrete
3 of 8 materials drawn have a rule
```

The first five lines are the problem. Add rules for the project's names after the KMU ones, with the same hatches:

```css
/* The Rheinhafen Quarter's own material names */
.layer-material-Concrete,
.layer-material-Waterproofconcrete { fill: url(#concrete); }
.layer-material-Brick { fill: url(#brick); }
.layer-material-Calciumsilicate { fill: url(#diagonal1); }
.layer-material-Screed { fill: url(#sand); }
.layer-material-XPSinsulation { fill: url(#diagonal3); }
.layer-material-Metalstudwithgypsumboard { fill: #eeeeee; }
.layer-material-Claytiles { fill: #dddddd; }
.layer-material-Glass { fill: url(#glass); }
```

Run it again and it ends `8 of 8 materials drawn have a rule`. The *rule, not drawn* lines remain: they're the KMU building's materials, and the office keeps them for its other projects. A misspelt rule would show there too, so read the list rather than ignoring it.

!!! tip "Style by category, not by name"
    Material names differ from project to project; categories don't have to. Bonsai also writes `layer-material-category-<category>` from each material's **Category**, so one rule, `.layer-material-category-concrete { fill: url(#concrete); }`, hatches every concrete in every project. It works only if every material has a category: the Rheinhafen Quarter's *Concrete*, *Screed* and *Waterproof concrete* have `concrete`, but *Render*, *Mineral wool* and *XPS insulation* have none. Make **Category** part of the office standard's material rules ([Chapter 50](../part-8-data-that-works/50-office-standard.md)), and move the stylesheet to categories once the library has them.

## The market hall's phase plans

If you're starting here, open `ARC-20-annotation.ifc`.

1. Activate `B MARKET HALL PLAN` and **Duplicate Drawing** three times. Name the copies `B MARKET HALL EXISTING`, `B MARKET HALL DEMOLITION` and `B MARKET HALL NEW`.
2. Set each copy's **Exclude Filter** (*Element Filters*): keep the class filters it inherited, `IfcSpace` and `IfcFurniture`, and add a third search group with a **Property** filter:

    | Drawing | Property filter |
    | --- | --- |
    | Existing | `/Pset_.*Common/`, `Status`, *equal to*, `NEW` |
    | Demolition | `/Pset_.*Common/`, `Status`, *equal to*, `NEW` |
    | New | `/Pset_.*Common/`, `Status`, *equal to*, `DEMOLISH` |

    The set name is a pattern between slashes, so it matches `Pset_WallCommon`, `Pset_WindowCommon` and the rest. Separate groups mean "or", as in [Chapter 27](../part-4-data/27-bulk-editing.md).
3. On the demolition and new plans only, select the camera and edit its `EPset_Drawing` in *Property Sets* (its **pencil**). **Metadata** is one of the set's properties, empty by default: type `/Pset_.*Common/.Status` and save.
4. Add the phase colours to `kmu.css`:

```css
.PsetCommonStatus-EXISTING.cut { fill: #a0a0a0; }
.PsetCommonStatus-DEMOLISH.cut { fill: #ffd400; stroke-dasharray: 2, 1; }
.PsetCommonStatus-DEMOLISH.projection { stroke: #b39500; stroke-dasharray: 2, 1; }
.PsetCommonStatus-NEW.cut { fill: #e2001a; }
```

5. Create the three drawings.

The existing plan shows the warehouse as the survey found it, in the office's plain style, the shed included. The demolition plan shows the same, with the shed, the old windows, the two loading pairs and the cross walls being removed in dashed yellow, and the rest grey. The new plan shows the kept walls grey and the new columns red, with the new windows, both glazed entrances, the stair and the lift in place, and nothing of what's demolished.

!!! tip "Building A has no phase"
    Building A's elements have no **Status**: it's all new, and the phase plans don't include it. A query on a value an element doesn't have simply doesn't match, so its elements are drawn, and get no phase class. If a drawing should show only the warehouse, use an **Include** filter instead.

![Existing: the market hall as found](images/61-01-market-hall-existing.png)

![Demolition: what comes out, in yellow](images/61-02-market-hall-demolition.png)

![New: the result, with the new columns in red](images/61-03-market-hall-new.png)

## A fire plan from the same model

The phase plans used **Metadata** to colour by a property. Any property works, so the fire engineer's plan, showing each door's rating, is the same idea. The doors have `Pset_DoorCommon.FireRating`: `T30-RS` on the core doors, `NONE` on the rest.

1. Duplicate `A GROUND FLOOR PLAN` and name the copy `A GROUND FLOOR FIRE PLAN`.
2. Set its **Metadata** to `Pset_DoorCommon.FireRating`.
3. Add to `kmu.css`:

```css
/* Fire plans: rated doors heavy red, unrated grey */
.PsetDoorCommonFireRating-T30RS.projection,
.PsetDoorCommonFireRating-T30RS.cut { stroke: #e2001a; stroke-width: 0.35; }
.PsetDoorCommonFireRating-NONE.projection { stroke: #999999; }
```

4. Create it.

The class is the query and the value with everything but letters and digits removed: `Pset_DoorCommon.FireRating` and `T30-RS` give `PsetDoorCommonFireRating-T30RS`. Only the fire plan has the Metadata, so the other plans draw every door alike. The fire plan is a variation, not part of the checkpoint.

## Check your model

| Check | Expected |
| --- | --- |
| Stylesheet | Every drawing's `EPset_Drawing.Stylesheet` is `drawings/assets/kmu.css` |
| `kmu.css` | Rules for scales 20, 50, 200 and 500, for the Rheinhafen Quarter's material names, and for the three phases |
| Phase plans | Three copies of the market hall plan: existing and demolition exclude `NEW`, new excludes `DEMOLISH`; demolition and new have **Metadata** `/Pset_.*Common/.Status` |

## Common problems

**A scale rule has no effect.**
: Check the drawing's `Scale`: the class is `scale-` and the number after `1/`. Open the SVG in a browser's developer tools and look at the top group's classes.

**No phase colours.**
: The drawing has no **Metadata**, or the rule's class doesn't match what Bonsai wrote. Look at an element's group in the SVG: its classes show exactly what to write in the rule.

**Demolished elements still appear on the new plan.**
: The **Exclude Filter** wasn't saved, or the property filter is in the same search group as the class filters, which means "and". Put it in its own group.

**Colours appear but the hatches have gone.**
: The phase rule's `fill` replaces the material's hatch. That's intended for phase plans; for a hatched phase plan, colour the stroke instead of the fill.

**Concrete and brick are white on the drawings, but plaster is hatched.**
: The stylesheet has rules for other material names. Run the [style check](#check-the-stylesheet-against-the-drawings) and add rules for the names it lists as *drawn, no rule*.

**A Metadata query on a yes/no property makes no class for "no".**
: Only values that are set, and not empty or false, become classes. Style the absence instead: give every element a default rule, and the "yes" class its own.

## Checkpoint

`ARC-21-styles.ifc`: every drawing on the office stylesheet, styled by its scale, and the market hall's three phase plans.

## Next

[Chapter 62](62-title-blocks-and-revisions.md) builds the office's title block, with a revision register.

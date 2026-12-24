---
shots:
- id: 58-01
  file: images/58-01-level-1-plan.png
  checkpoint: ARC-18-views
  drawing: A LEVEL 1 PLAN
  px_per_mm: 3
  setup: |
    C.create_drawing("A LEVEL 1 PLAN")
  kind: ui
  status: recipe
  project: harbour
- id: 58-02
  file: images/58-02-south-elevation.png
  checkpoint: ARC-18-views
  drawing: SOUTH ELEVATION
  px_per_mm: 3
  setup: |
    C.create_drawing("SOUTH ELEVATION")
  kind: ui
  status: recipe
  project: harbour
- id: 58-03
  file: images/58-03-section-a-a.png
  checkpoint: ARC-18-views
  drawing: SECTION A-A
  px_per_mm: 3
  setup: |
    C.create_drawing("SECTION A-A")
  kind: ui
  status: recipe
  project: harbour
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [72 · View templates, underlays and shading](../v1-5-part-09/072.md).

# 58. View templates, underlays and shading

--8<-- "tested-on.md"

The KMU building had five drawings. The Rheinhafen Quarter's design issue needs sixteen views before a single detail: a plan of every storey of both buildings, four elevations and two sections. Set each up by hand and no two will agree on their scale, filters or look. In this chapter you'll set up one view of each kind properly, copy it to make the rest, give the elevations a shaded underlay, and keep the settings consistent as the set grows. By the end you'll have the checkpoint `ARC-18-views.ifc`.

## Concepts

### Bonsai has no view templates; it has copies

Some BIM programs have *view templates*: a named set of view settings that many views follow, so changing the template changes them all. Bonsai doesn't. A drawing's settings live on its own camera, in its `EPset_Drawing` ([Chapter 31](../part-5-documentation/31-drawing-styles.md#epset_drawing-in-full)): scale, target view, filters, stylesheet, shading style, layers.

What Bonsai has instead is **Duplicate Drawing**, which copies a drawing with all of those settings, and a stylesheet that every drawing shares. So the office way is:

1. Set up one drawing of each kind as the *pattern*, and check it.
2. Duplicate it for every other view of that kind, and only move and rename the copies.
3. Put anything that should look the same everywhere in the stylesheet, not in the drawings ([Chapter 61](61-drawing-styles-per-scale.md)).

When a setting must change on many drawings at once, a short script does it ([below](#change-a-setting-on-every-plan)).

### Layers: linework, annotation and underlay

A Bonsai drawing is up to three layers, each turned on in the *Active Drawing* panel:

| Layer | What it is | Good for |
| --- | --- | --- |
| Linework | Vector lines cut and projected from the model, styled by the stylesheet | Every technical drawing |
| Annotation | Grids, levels, dimensions, text and tags | Every technical drawing |
| Underlay | A raster image of the model, rendered with a **shading style** | Elevations and presentation views, where shade and colour help |

The underlay is a picture, so it doesn't scale cleanly and can't be styled by CSS. Keep it for elevations and presentation views, and keep plans and sections to linework.

!!! note "An underlay isn't another storey"
    In some programs an *underlay* means the storey below, drawn faintly behind the plan. Bonsai's underlay is a rendered picture of the same view. To show what's below a plan, increase the drawing's depth so it sees further down, and style the far elements lighter ([Chapter 61](61-drawing-styles-per-scale.md)).

### Shading styles

A **shading style** is a saved set of render settings for the underlay: lighting, colours, shadows, outlines. Bonsai comes with three: *Technical* (flat, single colour, no shadows), *Shaded* (studio light, material colours, cavity shading and shadows) and *Blender Default*. They're kept in `drawings/assets/shading_styles.json`, which every drawing refers to, so an office can add its own and share the file ([below](#make-an-office-shading-style)).

### The Active Drawing panel in full

Every setting that makes one drawing differ from another is in *Active Drawing*, in the *Drawings* tab of the Properties editor's *Scene* tab, with the drawing active. Most of them are saved in the drawing's `EPset_Drawing`, so they travel with the IFC and are copied by **Duplicate Drawing**. A few are global: they're Blender settings for the whole session, and apply to every drawing you create.

| Setting | What it does | Stored |
| --- | --- | --- |
| **Underlay**, **Linework**, **Annotation** | The three layers. Each can be turned off without losing what's in it | `HasUnderlay`, `HasLinework`, `HasAnnotation` |
| The refresh icon beside each layer | *Use … Cache*: reuse the layer from the last time the drawing was created, instead of making it again. Fast when you've changed only the annotation | Global |
| **Draw Linked Projects** | Includes the linked models you've loaded, each with its own tick ([Chapter 65](65-drawing-linked-models.md)) | Global |
| **Target View** | Plan, reflected ceiling plan, elevation, section or model view. Changing it turns the camera to match | `TargetView` |
| **Linework Mode** | *OpenCASCADE*, slower and more accurate, with fills; or *Freestyle*, faster, with no fills | `LineworkMode` |
| **Generate Material Layers** | Draws the boundaries between a layered wall's or slab's layers where they're cut | Not saved in the IFC |
| **Fill Mode** | How areas seen in projection are filled: *None*, *Shapely* (recommended) or *SVGFill* (experimental) | `FillMode` |
| **Cut Mode** | *Bisect*, faster and more forgiving of bad geometry; or *OpenCASCADE*, more correct | `CutMode` |
| **Use Edge Classification** | Sorts projected edges into kinds, so creases (concave), sharp edges (convex) and flush edges can be drawn or left out, with angle thresholds for each | `UseEdgeClassification` and the settings under it |
| **Width**, **Height** | The size of the camera's view, in metres | The camera's shape |
| **Depth** | How far the camera sees: below the cut for a plan, beyond the cut for a section or elevation | The camera's shape |
| **Scale**, and the *NTS* toggle beside it | The drawing scale, or a custom one; *NTS* prints "not to scale" instead of the scale | `Scale`, `HumanScale`, `IsNTS` |
| **DPI** | Shown only with the underlay on: the resolution the underlay is rendered at. Default 75 | `DPI` |

The defaults suit almost every drawing. Change **Cut Mode** to *OpenCASCADE* only if a cut looks wrong, and **Linework Mode** to *Freestyle* only for a quick study of a big model, since Freestyle can't fill.

## Plan the set

Write the list first. The Rheinhafen Quarter's design set:

| Views | Target view | Scale | Underlay | Storey or position |
| --- | --- | --- | --- | --- |
| A B1, Ground floor, Levels 1–5, Roof plans | Plan | 1:100 | No | Each storey of Building A, cut 1.6 m above it |
| B Market hall and Gallery plans | Plan | 1:100 | No | Building B's two storeys |
| North, South, East and West elevations | Elevation | 1:200 | *Shaded* | The whole site, from 25 m outside it |
| Section A-A | Section | 1:100 | No | Across Building A at x 34.5, through the east core, looking east |
| Section B-B | Section | 1:200 | No | Along the corridor at y 8.4, through both buildings and the bridge, looking north |

Names follow the office standard: building letter first for plans, and capitals, because the name is printed under the view.

## Set up the pattern plan

If you're starting here, open `ARC-17-issue.ifc`.

1. In *Drawings and Documents › Drawings*, add a **Plan** drawing as in [Chapter 29](../part-5-documentation/29-drawings-and-views/index.md#add-the-ground-floor-plan), with the 3D cursor on Building A's ground floor at x 24, y 8.4. Name it `A GROUND FLOOR PLAN`.
2. In *Active Drawing*, set the scale to **1:100**, the camera's width and height to 64 × 36 m and its **Depth** to 5 m.
3. In *Element Filters*, add an **Exclude Filter**: **Class** `IfcSpace`. Spaces are drawn by the room tags in [Chapter 60](60-annotation-at-scale.md), not as linework.
4. In *Drawing Underlay*, leave the underlay off, and choose **Technical** as the current shading style, so that if anyone turns the underlay on, it matches the linework.
5. Create the drawing and open it. Check it before copying it: the cut walls, the columns, the doors swinging, the grids, the section and elevation marks once they exist.

## Duplicate it for every plan

1. With `A GROUND FLOOR PLAN` active in the list, click **Duplicate Drawing**. Leave **Should Duplicate Annotations** unticked: a new storey gets its own annotations.
2. The copy is called `A GROUND FLOOR PLAN-X`: Bonsai adds `-X` until the name is unique. Rename it `A LEVEL 1 PLAN` (double-click its name in the list).
3. Activate it, select its camera, and move it up by the storey height: in the sidebar's *Item* tab, set **Location Z** to the storey's elevation plus 1.6 m, 6.1 for Level 1.
4. Repeat for B1 (−1.8), Levels 2–5 (9.5, 12.9, 16.3, 19.7) and the roof (23.1).

For Building B, duplicate once more, move the copy to x 73, y 7, set the width and height to 44 × 30 m, and name it `B MARKET HALL PLAN`; then duplicate that for the gallery at 5.8.

Every plan now has the same scale, depth, filters and shading style, because they were never set separately.

![Level 1 of building A, created from the pattern plan](images/58-01-level-1-plan.png)

### What Duplicate Drawing copies

The copy is a new camera with:

- **Everything in `EPset_Drawing`**: scale, target view, layers, filters, stylesheet, shading style, DPI.
- **The same shape**: width, height and depth.
- **The same position**, which is why it must be moved.
- **A drawing group and document of its own**, with a new SVG path from its new name, and the identification `X` until you put it on a sheet ([Chapter 63](63-sheet-sets-and-batch-issue.md)).

It doesn't copy the original's annotations unless you tick **Should Duplicate Annotations**, and it isn't on any sheet. Ticking the option is right when the copy shows the same thing, such as a second version of the same storey at another scale. For a different storey, the dimensions and tags would be in the wrong places.

To copy only some annotations, select them in the original drawing and use **Copy Annotation to Drawing** (the paste icon above the list). It asks which drawing to copy them to, and leaves the originals where they are.

### The other way: a storey as the location hint

When you add a plan, the box beside **Target View** at the top of the *Drawings* panel is the *location hint*. For a plan it lists the storeys. Choose one, and the new camera is placed 1.6 m above that storey, at the 3D cursor's x and y. For an elevation it lists *North*, *South*, *East* and *West*, and turns the camera to look the right way.

The storey hint is quicker than moving a copy, but the new plan starts with the default settings, not the pattern's. Use it for a one-off view, and duplicate the pattern for anything in the set.

## Elevations with an underlay

1. Add an **Elevation** drawing for the south, with the camera 25 m south of the site at x 45, looking north, 9 m up. Name it `SOUTH ELEVATION`. Width 104 m, height 34 m, depth 70 m: deep enough to see the warehouse behind the block.
2. Scale **1:200**.
3. Tick the **underlay** layer, and choose **Shaded** in *Drawing Underlay*.
4. Create it. The underlay renders first, then the linework is laid over it.

Duplicate it for the north, east and west, and turn each copy round: select its camera and rotate it 180° (north) or 90° (east and west) about Z, then move it to the far side. The camera rows in the table above give the positions.

!!! warning "Underlays need the graphics card"
    The underlay is rendered with Blender, like a Viewport render, at the drawing's DPI. A large elevation at a high DPI needs a lot of graphics memory, and *Active Drawing* warns that the render might crash if it runs out. Keep the DPI at the default for design drawings, and create one underlay at a time.

![The south elevation with its shaded underlay](images/58-02-south-elevation.png)

## Make an office shading style

*Shaded* is a studio look, with grey shadows. The office wants its design elevations a little warmer and without shadows, so that every elevation in every project looks the same. That's a new shading style.

The *Drawing Underlay* panel shows the drawing's **Current Shading Style** and the list of styles from the JSON file. A style holds two things: its **Render Type**, and the render settings it was saved with.

- **Viewport** renders what the 3D viewport shows in *Rendered* shading. It's the usual choice: what you see is what you get.
- **Default** renders with Blender's render engine and the scene's render settings, like **F12**. Choose it only if the office's style is a proper render.

To make the style:

1. Activate `SOUTH ELEVATION`, and in the 3D viewport look through its camera (**Numpad 0**), with the viewport's shading set to *Rendered*.
2. In the viewport's *Shading* popover, set the look: lighting, colours, shadows off, cavity on. In *Viewport Overlays*, turn off anything that shouldn't be in a drawing, such as the grid floor.
3. In *Drawing Underlay*, click **+** (*Add Drawing Style*). Name the new style `KMU Elevation`, leave the render type as *Viewport*, and click **Save Drawing Style**. It records the scene's render, colour and display settings and the viewport's shading and overlays, and writes them to `shading_styles.json`.
4. With `KMU Elevation` selected, click **Activate Drawing Style**. It sets those render settings again, and records `KMU Elevation` as the drawing's `CurrentShadingStyle`.
5. Create the drawing to see the result. Then activate each of the other three elevations, select `KMU Elevation` and click **Activate Drawing Style** for each.

Activating a drawing also activates its shading style, which is why the viewport's look changes as you move between drawings: a plan brings back *Technical*, an elevation `KMU Elevation`.

**Save Drawing Style** overwrites the selected style with whatever the viewport is showing now, so select the right style before you click it. To start again from the file, click the refresh icon (*Reload Drawing Styles*).

The JSON file is the office's: keep a copy in the office template ([Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md)) and copy it into each project's `drawings/assets` folder. If a drawing's `ShadingStyles` path points to a file that isn't there, Bonsai copies its own default file to that path the next time the styles are loaded, so a missing office file quietly becomes the three default styles.

## Sections

Add `SECTION A-A` across Building A at x 34.5, looking east, 1:100, depth 8 m: it cuts through the east core's stair and sees the core walls beyond. Add `SECTION B-B` along the corridor, at y 8.4, looking north, 1:200, depth 9 m: it runs through both buildings and the bridge between them.

Once both exist, every plan shows their section marks, and every section shows the storey levels and grids, because Bonsai adds those references automatically ([Chapter 29](../part-5-documentation/29-drawings-and-views/index.md)).

![Section A-A through building A's east core](images/58-03-section-a-a.png)

## Change a setting on every plan

Weeks later, the office decides design plans should leave out furniture too, such as the cycle stands in front of the warehouse: it goes on the fit-out plans. Ten plans, one property. The exclude filter is stored in `EPset_Drawing`, so the Python Console can change it on every plan at once:

```python
import bonsai.tool as tool
import ifcopenshell.api.pset
import ifcopenshell.util.element as U

model = tool.Ifc.get()
for camera in model.by_type("IfcAnnotation"):
    if camera.ObjectType == "DRAWING" and U.get_pset(camera, "EPset_Drawing", "TargetView") == "PLAN_VIEW":
        pset = U.get_pset(camera, "EPset_Drawing")
        ifcopenshell.api.pset.edit_pset(model, pset=model.by_id(pset["id"]),
                                        properties={"Exclude": "IfcSpace + IfcFurniture"})
        print(camera.Name)
```

`+` joins two queries: elements of either class. Create the plans again to see the change.

Not every setting can be changed this way. The camera's width, height and depth are the size of its shape, not properties; Bonsai updates the shape when you change them in *Active Drawing* with the drawing active. Change those drawing by drawing, or correct the pattern and duplicate it again.

!!! tip "Keep a pattern drawing"
    Keep one drawing of each kind as the pattern, such as `A GROUND FLOOR PLAN`, and change it first. When a setting changes, decide whether to copy it to the others by script, or to duplicate the corrected pattern again and move the copies into place. The second is slower but leaves nothing behind.

## Create the whole set at once

Sixteen drawings, one at a time, is a slow afternoon. In the *Drawings* panel:

1. Click **Select All Drawings** (the checkbox icon above the list). Every drawing in the list is ticked. Shift-click the icon to untick them all, then tick only the ones you want.
2. **Shift-click Create Drawing**. Bonsai creates every ticked drawing in turn, without opening them. Add **Ctrl** to open each one as it's finished.

Tick **Show Drawings on Sheets Only**, under the list, to see and select only the drawings that are on a sheet, such as everything in an issue ([Chapter 63](63-sheet-sets-and-batch-issue.md)).

The cache toggles in *Active Drawing* save more time. When you've changed only annotation, such as moving a tag, turn on *Use Linework Cache* and *Use Underlay Cache*, and only the annotation is made again. Turn them off again afterwards: they're global, so a cached plan won't show a wall you moved since.

## Check the set against its patterns

Drawings drift. Someone fixes one plan's depth by hand, another changes a scale for a quick print and forgets to change it back. Before an issue, check every drawing against its pattern. This script, run in Blender's Python Console or from a terminal, prints every setting that differs:

```python
import ifcopenshell
import ifcopenshell.util.element as U

PATTERNS = {"PLAN_VIEW": "A GROUND FLOOR PLAN",
            "ELEVATION_VIEW": "SOUTH ELEVATION",
            "SECTION_VIEW": "SECTION A-A"}
KEYS = ("Scale", "HasUnderlay", "CurrentShadingStyle", "Include", "Exclude", "Stylesheet")

def pattern_for(name, view):
    if view == "PLAN_VIEW" and name.startswith("B "):
        return "B MARKET HALL PLAN"  # Building B's plans are smaller
    return PATTERNS.get(view)

def settings(camera):
    pset = U.get_pset(camera, "EPset_Drawing")
    values = {key: pset.get(key) for key in KEYS}
    block = camera.Representation.Representations[0].Items[0].TreeRootExpression
    values["Size"] = (block.XLength, block.YLength, block.ZLength)
    return values

def audit(model):
    drawings = {c.Name: c for c in model.by_type("IfcAnnotation") if c.ObjectType == "DRAWING"}
    problems = 0
    for name, camera in sorted(drawings.items()):
        view = U.get_pset(camera, "EPset_Drawing", "TargetView")
        pattern = pattern_for(name, view)
        if pattern is None or name == pattern:
            continue
        mine, theirs = settings(camera), settings(drawings[pattern])
        for key in mine:
            if key == "Size" and view != "PLAN_VIEW":
                continue  # elevations and sections are sized to what they look at
            if key == "Scale" and view == "SECTION_VIEW":
                continue  # sections are 1:100 or 1:200 on purpose
            if mine[key] != theirs[key]:
                print(f"{name}: {key} is {mine[key]}, {pattern} has {theirs[key]}")
                problems += 1
    print(f"{len(drawings)} drawings, {problems} differences")

audit(ifcopenshell.open("ARC-18-views.ifc"))
```

In Blender, replace the last line with `import bonsai.tool as tool` and `audit(tool.Ifc.get())`. The camera's size is read from its shape, an `IfcBlock` whose three lengths are the width, height and depth.

On `ARC-18-views.ifc` it prints `16 drawings, 0 differences`. Change Level 3's scale to 1:50, its exclude filter back to `IfcSpace` and its depth to 3 m, and it prints:

```text
A LEVEL 3 PLAN: Scale is 1/50, A GROUND FLOOR PLAN has 1/100
A LEVEL 3 PLAN: Exclude is IfcSpace, A GROUND FLOOR PLAN has IfcSpace + IfcFurniture
A LEVEL 3 PLAN: Size is (64.0, 36.0, 3.0), A GROUND FLOOR PLAN has (64.0, 36.0, 5.0)
16 drawings, 3 differences
```

The exceptions are written into the script, where the next person can read them: Building B's plans have their own pattern, elevations and sections are sized to what they look at, and the two sections have different scales on purpose. Add a check like this to the issue check in [Chapter 57](../part-8-data-that-works/57-model-quality.md#add-a-check-of-your-own), and a drifted drawing stops the issue.

## Check your model

| Check | Expected |
| --- | --- |
| Drawings | 16: 10 plans, 4 elevations, 2 sections |
| Plans | 1:100, depth 5 m, exclude `IfcSpace + IfcFurniture`, shading style *Technical*, underlay off |
| Elevations | 1:200, underlay on, shading style *Shaded* |
| Sections | A-A at 1:100, B-B at 1:200 |
| References | Each plan shows the grids and both section marks; each section and elevation the storey levels |

## Common problems

**The duplicate is empty when created.**
: Its camera is where the original was, on the original's storey. Move it before creating it.

**The underlay is black or the drawing fails while rendering it.**
: The graphics card ran out of memory. Lower the DPI in *Active Drawing*, close other programs, or create the drawing without the underlay.

**The roof plan shows nothing but the parapet.**
: At 1.6 m above the roof, the cut is in the air. That's right for a roof plan: everything is in projection. Increase the depth if you want to see the roof's falls and upstands.

**A section mark is missing from one plan.**
: The plan was created before the section existed. Create the plan again.

**A wall you moved is still in its old place on the drawing.**
: A layer cache is on, so the linework was reused. Turn off *Use Linework Cache* (and *Use Underlay Cache*) in *Active Drawing* and create the drawing again.

**The office shading style has gone; only Technical, Shaded and Blender Default are listed.**
: The project's `drawings/assets/shading_styles.json` was missing, so Bonsai copied its default file there. Copy the office's file over it and click *Reload Drawing Styles*.

**The elevation's underlay looks different every time it's created.**
: Its render settings were changed in the viewport after the style was activated, or someone saved the style from the wrong view. Select the style and click **Activate Drawing Style** before creating the drawing; if the saved style itself is wrong, set the viewport up again and click **Save Drawing Style**.

**A duplicated plan prints the original's dimensions.**
: **Should Duplicate Annotations** was ticked. Delete the copied annotations, or duplicate the pattern again with the option unticked.

## Checkpoint

`ARC-18-views.ifc`: sixteen drawings for the design set, set up from three patterns, with their automatic references.

## Next

[Chapter 59](59-interior-elevations-details-site.md) adds the views at other scales: interior elevations, details and the site plan.

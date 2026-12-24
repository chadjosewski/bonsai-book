---
shots:
- id: 29-05
  file: ../images/29-05-exclude-coverings.png
  kind: ui
  status: manual
- id: 29-01
  file: ../images/29-01-drawings-panel.png
  kind: ui
  size: [1219, 750]
  status: recipe
  checkpoint: 29-drawings
  setup: |
    bpy.ops.bim.load_drawings()
    camera = [a for a in tool.Ifc.get().by_type("IfcAnnotation") if a.ObjectType == "DRAWING" and a.Name == "GROUND FLOOR PLAN"][0]
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.activate_drawing(drawing=camera.id())
    for view in ("PLAN_VIEW", "SECTION_VIEW"):
        bpy.ops.bim.toggle_target_view(target_view=view, option="EXPAND")
    props = bpy.context.scene.DocProperties
    props.target_view = "PLAN_VIEW"
    props.location_hint = str([s for s in tool.Ifc.get().by_type("IfcBuildingStorey") if s.Name == "Ground Floor"][0].id())
    props.active_drawing_index = [i for i, d in enumerate(props.drawings) if d.name == "GROUND FLOOR PLAN"][0]
    C.tab("DRAWINGS")
    C.properties_width(610)
  crop: [3226, 288, 3836, 663]
- id: 29-02
  file: ../images/29-02-active-drawing.png
  kind: ui
  size: [1219, 1340]
  status: recipe
  checkpoint: 29-drawings
  setup_from: 29-01
  crop: [3226, 667, 3836, 1337]
- id: 29-03
  file: ../images/29-03-plan-in-viewport.png
  kind: ui
  size: [1100, 966]
  status: recipe
  checkpoint: 29-drawings
  setup_from: 29-01
  crop: [1408, 594, 2508, 1560]
- id: 29-04
  file: ../images/29-04-ground-floor-plan.png
  kind: ui
  size: [1120, 880]
  status: recipe
  checkpoint: 29-drawings
  drawing: GROUND FLOOR PLAN
  setup: |
    C.create_drawing("GROUND FLOOR PLAN")
- id: 29-06
  file: ../images/29-06-south-elevation.png
  kind: ui
  size: [1120, 800]
  status: recipe
  checkpoint: 29-drawings
  drawing: SOUTH ELEVATION
  setup: |
    C.create_drawing("SOUTH ELEVATION")
- id: 29-07
  file: ../images/29-07-east-section.png
  kind: ui
  size: [1040, 800]
  status: recipe
  checkpoint: 29-drawings
  drawing: EAST SECTION
  setup: |
    C.create_drawing("EAST SECTION")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [35 · Drawing cameras, views and presentation layers](../../v1-5-part-05/035.md).

# 29. Drawings and views

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Up to now the reference building has existed only as a 3D model. Contractors still build from drawings. In this chapter you'll set up the building's first drawings: two floor plans, a reflected ceiling plan, an elevation and a section. You'll generate each one as a scale drawing, and learn what to do when the model changes.

## Concepts

### A drawing is part of the model

In Bonsai, a drawing isn't a separate file you draw on. It's a **view of the model**, stored in the IFC file itself:

- Each drawing is an `IfcAnnotation` with the object type `DRAWING`. In Blender it appears as a **camera**, placed and pointed where the drawing looks.
- Its settings (target view, scale, stylesheet, filters) are in the property set `EPset_Drawing` on that annotation.
- Annotations you add to it later, such as dimensions and tags ([Chapter 30](../30-annotation.md)), are also `IfcAnnotation` elements, grouped with the drawing.

Because drawings are in the IFC file, anyone who opens your model gets your drawing setup with it.

### Target views

| Target view | Looks | Cut | Typical use |
| --- | --- | --- | --- |
| **Plan** | Down | Horizontally, 1.6 m above the storey | Floor plans |
| **Reflected Plan** (RCP) | Up | Horizontally | Ceiling plans |
| **Elevation** | Sideways, from outside | Not at all | Facades |
| **Section** | Sideways | Vertically, where the camera is | Sections |

Everything in front of the camera, up to its **depth**, is drawn. What the camera plane cuts through is drawn as *cut* (heavy, filled); what's beyond it is drawn as *projection* (thin lines).

### SVG: the drawing as a file

When you **create** a drawing, Bonsai computes the linework from the model and writes it as an **SVG** file, a standard vector format that any web browser can open. The SVG goes in a `drawings` folder next to your IFC file. It's generated, not edited: whenever the model changes, you create it again.

An SVG drawing has three optional layers, switched on per drawing:

| Layer | What it is | Default |
| --- | --- | --- |
| **Linework** | Vector lines from the model geometry | On |
| **Annotation** | Grids, levels, section marks, and anything you add in Chapter 30 | On |
| **Underlay** | A rendered image behind the lines, for colour or shading | Off |

Because every line in the SVG carries the IFC class, material and GlobalId of the element it came from, a stylesheet can style lines by what they *are*. That's what Chapter 31 is about.

## Before you start

Drawings need a saved IFC file, because the SVGs are written next to it. If you're starting here, open [`28-validated.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/28-validated.ifc), save it to its own folder, and keep that folder for the rest of Part 5.

## Add the ground floor plan

1. Put the 3D cursor in the middle of the building: ++shift+s++ › **Cursor to Selected** with the whole building selected, or type the cursor location in the sidebar's **View** tab. The reference building's centre is X 9 m, Y 6 m. New plan cameras are placed at the cursor.
2. Open the **Drawings and Documents** tab of the Properties editor. Under **Drawings**, click the **import** icon to load the drawing list.
3. Set the first drop-down to **Plan** and the second to **Ground Floor**, and click **+**.

Bonsai creates `GROUND FLOOR PLAN`, activates it, and switches the Viewport to look through its camera.

![Screenshot 29-01 · The Drawings panel: drawings grouped by target view](../images/29-01-drawings-panel.png){ width="610" }

Drawings are grouped by target view. The **camera** icon on a row activates that drawing. The tick boxes select drawings for batch operations.

### Set the extents and scale

Scroll down to **Active Drawing**:

![Screenshot 29-02 · Active Drawing settings for the ground floor plan](../images/29-02-active-drawing.png){ width="610" }

| Setting | Reference value | What it does |
| --- | --- | --- |
| **Width**, **Height** | 28 m, 22 m | The area the drawing covers, in model units. At 1:100 that's 280 × 220 mm on paper |
| **Depth** | 10 m | How far the camera sees past its cut plane |
| **Scale** | 1:100 | The drawing scale. The list follows your project's unit system, metric or imperial, and has a **Custom** option |
| **Generate Material Layers** | Ticked | Draws each material layer of a cut wall or slab separately, so Chapter 31 can style them |

To move the drawing, select its camera like any object and move it in X and Y (++g++, then ++x++ or ++y++), or type its **Location** in the sidebar's **Item** tab. Don't change its Z: for a plan, the camera height *is* the cut height, 1.6 m above the storey's elevation.

![Screenshot 29-03 · The ground floor plan in the Viewport, seen through the drawing's camera](../images/29-03-plan-in-viewport.png){ width="550" }

The Viewport shows the drawing area as the camera frame, with the grid bubbles and the door swings already in place. Click the **3D Viewport** icon in the Drawings panel (**Activate Model**) to get back to the normal view.

### Create the drawing

In the Drawings panel, click **Create Drawing** (the printer icon). Bonsai writes `drawings/GROUND FLOOR PLAN.svg` next to your IFC file and opens it in your system's SVG viewer, usually a web browser. Creation takes under a second for the reference building.

![Screenshot 29-04 · GROUND FLOOR PLAN.svg as generated, at 1:100](../images/29-04-ground-floor-plan.png){ width="560" }

The first time, Bonsai also creates `drawings/assets/` with the default stylesheet, markers, symbols and hatch patterns, copied from its own installation. You'll customise those in Chapter 31.

You get a lot for free: cut walls filled black, the grid with bubbles at both ends, the columns, the door and its swing, the windows, the counter, and the stair in projection.

!!! warning "Floor finishes hide door swings"
    The first time you create this plan, the door swing is missing. The swing is a 2D line on the floor, at the storey's elevation. The floor covering from [Chapter 20](../../part-3-building-elements/20-coverings-and-finishes.md) sits 80 mm above it, and hides it, as it should hide anything beneath. Most offices draw finishes separately anyway, so exclude coverings from general plans:

    1. Open **Active Drawing › Element Filters**, and click **+** next to *No Exclude Filter Found*.
    2. Click **Add Search Group**, then **Add Filter** with **Class** selected, and type `IfcCovering`.
    3. Click **Save Exclude Filter**, then **Create Drawing** again.

    ![Screenshot 29-05 · The first plan without the swing, the exclude filter, and the plan created again](../images/29-05-exclude-coverings.png){ width="900" }

    The filter uses the search syntax from [Chapter 27](../../part-4-data/27-bulk-editing.md#selector-queries), so it can exclude anything a search can find.

## Add the other views

### Level 1 plan and reflected ceiling plan

Repeat the steps for **Plan › Level 1**, with the same width, height and exclude filter. Then add **RCP › Level 1**. A reflected ceiling plan looks up from the cut plane, drawn as if reflected in a mirror on the floor, so it lines up with the plan below it. The reference building has no suspended ceilings yet, so its RCP shows only the walls and the slab soffit above.

### South elevation

1. Set the drop-downs to **Elevation** and **South**, and click **+**. The camera looks north at the south facade.
2. Move the camera outside the building: the reference project uses X 9 m, Y −4 m, Z 5.2 m.
3. Set **Width** 28 m, **Height** 20 m and **Depth** 20 m, so the camera sees right through the building.
4. Click **Create Drawing**.

![Screenshot 29-06 · SOUTH ELEVATION.svg: facade, storey levels and grid lines](../images/29-06-south-elevation.png){ width="560" }

### Section through the stair

1. Set the drop-downs to **Section** and **East**, and click **+**. A section camera cuts where it stands and looks in the direction you chose.
2. Place it to cut through the stair: X 16.4 m, Y 6 m, Z 5.2 m.
3. Set **Width** 26 m, **Height** 20 m and **Depth** 4 m. The short depth keeps the drawing to what's just behind the cut.
4. Click **Create Drawing**.

![Screenshot 29-07 · EAST SECTION.svg: slabs, walls, the beam and the stair opening, cut](../images/29-07-east-section.png){ width="520" }

Look back at the plans and the elevation: Bonsai has added section and elevation marks to them automatically, pointing the way each view looks. Their labels read `-` until the drawings are placed on sheets ([Chapter 32](../32-sheets-and-titleblocks.md)), which gives them drawing and sheet numbers.

!!! note "Half bubbles at the edges"
    In elevations and sections, the grid lines and level lines run the full height and width of the view, so their bubbles and labels sit on the edge and get cut in half. [Chapter 30](../30-annotation.md) shows how to trim them.

## Update drawings after model changes

Drawings don't update themselves. After any change to the model, create the affected drawings again:

- **One drawing:** activate it and click **Create Drawing**.
- **Several:** tick them in the list and ++shift++-click **Create Drawing**. Bonsai creates every ticked drawing without opening them.

The SVGs are overwritten each time, so don't edit them by hand: anything you change in an SVG is lost at the next update. Change the model, the drawing settings or the stylesheet instead.

!!! tip "Keep the drawings folder with the model"
    The `drawings` folder belongs with the IFC file. If you move the IFC file, move `drawings` too, or Bonsai will copy fresh default assets and lose your customisations from Chapter 31.

## The drawing panels in full

### Drawings

*Drawings and Documents › Drawings* starts collapsed as *N Drawings Found* with an **import** icon (**Load Drawings**). Once loaded:

**The add row.** The first drop-down is the target view: **Plan**, **Elevation**, **Section**, **RCP** or **Model** (a 3D view). The second depends on it: for plans and RCPs, **Origin** or a storey; for elevations and sections, **North**, **South**, **East** or **West**; for model views, **Orthographic** or **Perspective**. **+** adds the drawing and the cross closes the list.

**The tool row**, for the highlighted drawing:

| Button | What it does |
| --- | --- |
| **X** (**Remove Drawing**) | Deletes the drawing. ++shift++-click deletes every ticked drawing |
| **Duplicate Drawing** | Copies the drawing with its settings |
| 3D Viewport (**Activate Model**) | Leaves the drawing: shows the model again and hides annotations |
| Paste (**Copy Annotation To Drawing**) | Copies the selected annotations into another drawing, which you pick from a list. The originals stay where they are |
| Tick box (**Select All Drawings**) | Ticks every drawing. ++shift++-click unticks them |
| Printer (**Create Drawing**) | Generates the SVG and opens it. ++shift++-click creates every ticked drawing without opening them; add ++ctrl++ to open them too |
| **Convert SVG to DXF** | Writes the SVG's linework as a `.dxf` beside it, for CAD users. Create the drawing first. ++shift++-click converts every ticked drawing |
| Eye (**Open Drawing**) | Opens the existing SVG without regenerating it. ++shift++-click opens every ticked drawing |

**The list.** Drawings are grouped under a header per target view. A header's triangle folds the group, and its tick box ticks the whole group. Each drawing row has a tick box, its name (double-click to rename) and a **camera** icon (**Activate Drawing**). The camera icon also takes modifier keys:

- ++alt++-click keeps your current Viewport position instead of jumping to the camera.
- ++shift++-click loads a quick preview of the view.
- ++shift+ctrl++-click loads the annotations of every ticked drawing without switching views, and selects their cameras. Add ++alt++ to select the annotations too.

**Show Only Drawings on Sheets** hides drawings not yet placed on a sheet ([Chapter 32](../32-sheets-and-titleblocks.md)).

### Active Drawing

*Active Drawing* shows the drawing whose camera is active. With none, it reads **No Active Drawing**.

| Setting | What it does |
| --- | --- |
| **Underlay**, **Linework**, **Annotation** | Turn the drawing's three layers on and off. The refresh icon beside each reuses the last result instead of recomputing it, for all drawings. Leave them off unless a drawing is slow and you know that layer hasn't changed |
| **Draw Linked Projects** | Includes linked IFC models ([Chapter 40](../../part-6-model-to-site/40-linking-and-coordinating/index.md)) in every drawing. When on, a *Linked Projects to Draw* list lets you leave individual links out |
| **Target View** | Changes the kind of view after the drawing exists |
| **Camera Type** | Model views only: **Orthographic** or **Perspective**. A perspective view also has **Camera Shift X/Y**, and supports only Freestyle linework and the underlay |
| **Linework Mode** | **OpenCASCADE** (default: slower, more accurate, supports fills) or **Freestyle** (faster, no fills) |
| **Generate Material Layers** | Draws each layer of a cut wall or slab |
| **Fill Mode** | OpenCASCADE only. Fills areas seen in projection: **None** (default), **Shapely** (recommended) or **SVGFill** (experimental) |
| **Cut Mode** | OpenCASCADE only. **Bisect** (default: faster, forgives bad geometry) or **OpenCASCADE** (more exact) |
| **Use Edge Classification** | Sorts projection lines into kinds, so the stylesheet can draw them differently. When on: **Render Creases** with **Valley Angle Minimum** (12°), **Render Sharp** with **Ridge Angle Minimum** (45°), and **Render Flush**, off by default |
| **Width**, **Height**, **Depth** | The area and how far the camera sees past the cut |
| **Scale** | The scale, or **Custom** with a numerator and denominator. The icon beside it marks the drawing *not to scale* (NTS): its labels then say NTS instead of a scale |
| **DPI** | Underlay only: the resolution of the rendered image (75 by default) |

With the underlay on, a warning appears if the render would be over 50 megapixels, which can run out of graphics memory.

### Element Filters

*Active Drawing › Element Filters* decides which elements the drawing shows. It has two rows:

- **Include Filter** (or *No Include Filter Found*): only matching elements are drawn.
- **Exclude Filter** (or *No Exclude Filter Found*): matching elements are left out.

The **+** or **pencil** on a row opens the same search editor as *Search* ([Chapter 27](../../part-4-data/27-bulk-editing.md#search)), with **Save Include Filter** or **Save Exclude Filter** to keep it. The minus on the exclude row (**Exclude Annotation**) removes the selected automatic annotations, such as a grid line or a section mark, from this drawing only.

### Drawing Underlay

*Active Drawing › Drawing Underlay* sets how the underlay image is rendered. Its top row shows **Current Shading Style** (or *Current style is not set.*), with **+** to add a style, **X** to remove the highlighted one, and a refresh icon to reload the styles. Each style has a **Name** and a **Render Type**: **Viewport**, which uses the Viewport's *Rendered* shading, or **Default**, Blender's normal render. **Save Drawing Style** stores the current render settings in the style; **Activate Drawing Style** applies it.

## Common problems

**The Drawings panel says *Project Not Yet Saved*.**
: Save the IFC file first. Drawings are written next to it.

**The plan is empty, or shows the wrong storey.**
: Check the camera's Z. A plan camera must sit 1.6 m (or your chosen cut height) above the storey's elevation. If you moved it in Z by accident, set it back in the sidebar.

**The elevation is empty.**
: The camera is probably inside the building, with too little depth to see the facade. Move it outside and increase **Depth**.

**The drawing opens in the wrong program.**
: Bonsai uses your system's default program for `.svg` files. Change that in your operating system, or set an SVG viewer command in Bonsai's preferences.

## Checkpoint

[`29-drawings.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/29-drawings.ifc): everything from Chapter 28 plus five drawings: the ground floor and Level 1 plans (both excluding coverings), the Level 1 RCP, the south elevation and the east section through the stair. Open it, save it to its own folder, and create the drawings to get the SVGs.

!!! note "What validation says now"
    The supplied checkpoint validates clean (*Quality and Coordination › Quality Control › Debug › Validate IFC File*). Yours may not: if your railing type is `USERDEFINED` with no **ElementType**, or creating drawings left annotation shapes that no element uses, validation lists them. They're harmless while you work. [Chapter 67.1](../../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md#check-your-own-model-first) finds and removes both kinds, on an exercise file that has them on purpose.

## Next

[29.1 Presentation layers](1-presentation-layers.md) covers IFC's CAD-style layers, for models going to software that uses them. Then [Chapter 30](../30-annotation.md) adds what a drawing needs beyond linework: dimensions, room labels, door and window tags, and tidy grid and level marks.

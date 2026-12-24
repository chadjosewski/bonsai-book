---
shots:
- id: 30-03
  file: images/30-03-stair-arrow-assigned.png
  kind: ui
  status: manual
- id: 30-01
  file: images/30-01-annotation-tool.png
  kind: ui
  size: [1918, 62]
  status: recipe
  checkpoint: 30-annotation
  crop: [683, 82, 1642, 113]
  teardown: "win, area, region = C.v3()\nwith bpy.context.temp_override(window=win, area=area, region=region):\n\
    \    bpy.ops.wm.tool_set_by_id(name=\"builtin.select_box\")"
  setup: |
    C.activate_drawing("GROUND FLOOR PLAN")
    win, area, region = C.v3()
    area.spaces[0].show_region_tool_header = True
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.wm.tool_set_by_id(name="bim.annotation_tool")
    bpy.context.scene.BIMAnnotationProperties.object_type = "TEXT"
- id: 30-02
  file: images/30-02-text-literals.png
  kind: ui
  size: [1219, 1470]
  status: recipe
  checkpoint: 30-annotation
  crop: [3241, 196, 3836, 913]
  setup: |
    C.activate_drawing("GROUND FLOOR PLAN")
    shop = [a for a in tool.Ifc.get().by_type("IfcAnnotation") if a.ObjectType == "TEXT"
            and any(r.RelatingProduct.is_a("IfcSpace") for r in a.HasAssignments if r.is_a("IfcRelAssignsToProduct"))][0]
    obj = tool.Ifc.get_object(shop)
    C.select(obj)
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region, active_object=obj, object=obj):
        bpy.ops.bim.enable_editing_text()
    C.tab("OBJECT")
    C.properties_width(610)
- id: 30-04
  file: images/30-04-annotated-plan.png
  kind: ui
  size: [1120, 880]
  status: recipe
  checkpoint: 30-annotation
  drawing: GROUND FLOOR PLAN
  setup: |
    C.create_drawing("GROUND FLOOR PLAN")
- id: 30-05
  file: images/30-05-tidy-elevation.png
  kind: ui
  size: [1120, 800]
  status: recipe
  checkpoint: 30-annotation
  drawing: SOUTH ELEVATION
  setup: |
    C.create_drawing("SOUTH ELEVATION")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [36 · Dimensions, tags, symbols and notes](../v1-5-part-05/036.md).

# 30. Annotation

--8<-- "tested-on.md"

The drawings from [Chapter 29](29-drawings-and-views/index.md) show the building, but don't yet explain it. In this chapter you'll add the annotation a general arrangement plan needs: a room label with its area, door and window tags, a stair arrow and dimensions. You'll also tidy the grid and level marks on the elevation and section. Every label is read from the model, so it stays right when the model changes.

## Concepts

### Annotations are IFC elements

Each annotation is an `IfcAnnotation`, with an object type such as `TEXT` or `DIMENSION`, grouped with the drawing it belongs to. It's drawn only on that drawing, and saved in the IFC file with it.

Bonsai offers these annotation types:

| Type | For |
| --- | --- |
| **Text** | Labels, tags, notes. Can show values read from the model |
| **Leader** | Text with a leader line |
| **Dimension**, **Angle**, **Radius**, **Diameter** | Measurements |
| **Stair Arrow** | Direction of travel on a stair |
| **Level (Plan)**, **Level (Section)** | Level marks |
| **Breakline**, **Line**, **Batting**, **Fill Area**, **Revision Cloud**, **Fall** | Linework, hatches and marks drawn by hand |
| **Symbol**, **Multi-Symbol**, **Image** | Symbols from the symbol library, and pictures |

### Labels read the model

A text annotation can be **assigned to a product**, such as a space or a door. Its text can then contain placeholders that are filled in from that product when the drawing is created:

| You write | You get |
| --- | --- |
| `{{Name}}` | An attribute: the space's number, `0.01` |
| `{{LongName}}` | The space's name, `Shop` |
| `{{type.Name}}` | An attribute of its type: the door type, `D01` |
| `{{Pset_DoorCommon.FireRating}}` | A property: `EI 30` |
| ``` ``round({{Qto_SpaceBaseQuantities.NetFloorArea}}, 0.1)`` ``` | A calculated value: `196.1` |

The placeholders use the selector syntax from [Chapter 27](../part-4-data/27-bulk-editing.md#selector-queries). The double-backtick form wraps a *formatting* expression; `round` and `concat` are the ones you'll use most.

## The Annotation tool

Activate the ground floor plan, and pick the **Annotation Tool** in the Viewport's toolbar. Its settings appear in the tool header:

![Screenshot 30-01 · The Annotation tool's header: annotation type, annotation type library, Add and Bulk Tag](images/30-01-annotation-tool.png){ width="700" }

- The first drop-down is the annotation type.
- The second is an *annotation type*, a reusable preset like a wall type. *Untyped* is fine for now.
- **Add** (++shift+a++) adds one annotation to the active drawing.
- **Bulk Tag** (++shift+t++) adds one annotation for each selected element, assigned to it and placed at its centre. It's offered for Text, Stair Arrow, Fill Area and Revision Cloud.

## Label the room

1. Spaces are hidden, so turn them on: *Spatial Decomposition*'s **eye** icon, as in [Chapter 21](../part-3-building-elements/21-spaces-and-zones/index.md).
2. Select space **0.01**.
3. In the Annotation tool, choose **Text** and click **Bulk Tag**. A text annotation appears at the space's centre, assigned to it, reading `TEXT`.
4. With the text selected, open *Object Information › Text* and click the **pencil** to edit it.
5. Set the first literal to `{{Name}} {{LongName}}`.
6. Click **+** next to *Literals* to add a second line, and set it to:

    ```text
    ``concat(round({{Qto_SpaceBaseQuantities.NetFloorArea}}, 0.1), " m²")``
    ```

7. Set **Font Size** to *3.5 – Large*, and both alignments to the middle buttons.
8. Click **Edit Text** to save.

![Screenshot 30-02 · The room label's two literals, with their current values](images/30-02-text-literals.png){ width="610" }

**CurrentValue** under each literal shows what it will print, so you can check a placeholder before you create the drawing. Move the label where you want it with ++g++; the reference project uses X 9, Y 3.4. Hide the spaces again when you're done.

!!! note "Where the area comes from"
    `NetFloorArea` comes from the space's quantity set, calculated in [Chapter 21](../part-3-building-elements/21-spaces-and-zones/index.md) with **Perform Quantity Take-off**. If you change the space, recalculate it, or the label will show the old area.

## Tag the doors and windows

1. Select the ground-floor door and both windows.
2. With **Text** still chosen, click **Bulk Tag**. You get three text annotations, each assigned to its element.
3. For each tag, edit the text: literal `{{type.Name}}`, and **Symbol** *door-tag* for the door or *window-tag* for the windows.
4. Move the tags outside the wall. The reference project puts them 1.3 m outside the facade (Y −1.3).

The tag reads its own element's type, so selecting all three and copying the literal is safe: use the **copy** icon next to *Literals* to apply the active tag's literals to every selected tag.

## Add the stair arrow

The stair arrow shows the direction of travel. The quick way is to select the stair flight and **Bulk Tag** with **Stair Arrow**. In 0.9.0post1 that stops with an error (see [errata](../appendices/upstream-errata.md) E-9), so add it by hand:

1. Choose **Stair Arrow** and click **Add** with nothing selected.
2. Move its two points to run along the flight, from the bottom step to the top. On the reference stair that's from X 17.3 to X 11.8, at Y 11.06.
3. Press ++tab++ to leave Edit Mode. Select the stair flight first, then ++shift++-click the arrow, so the arrow is selected last and *active*. The **Product Assignments** panel only shows for an annotation that's active.
4. In *Object Information › Product Assignments*, click the **pencil**, then **Assign Selected Object As Product**. The panel now names the flight.
5. Save, reopen the file, select the arrow and check that **Product Assignments** still names the flight, and that the arrow still runs west over the flight, from X 17.3 to X 11.8.

Bonsai draws the arrow with *UP* at its start.

![Screenshot 30-03 · The arrow assigned to the flight, and the plan created from the reopened file](images/30-03-stair-arrow-assigned.png){ width="900" }

## Dimension the plan

1. Choose **Dimension** and click **Add**. Bonsai creates a two-point dimension and puts you straight into edit mode.
2. Move the two points to grids 01 and 02 along the south side, 3 m outside the facade (Y −3.0). Turn on snapping to place them exactly.
3. Select the end point and press ++e++ to extrude a third point to grid 03, and again to grid 04. Each segment gets its own value: a chain dimension.
4. Press ++tab++ to finish. Bonsai saves the dimension.
5. Add an overall dimension, 0 to 18 m, 1.1 m further out (Y −4.1), and a chain on the west side through grids A, B and C, 2.8 m outside the facade (X −2.8).

![Screenshot 30-04 · The annotated ground floor plan](images/30-04-annotated-plan.png){ width="560" }

A dimension stores its own points. Snapping put them on the grid lines, but it doesn't tie them there: move a grid and the dimension's points stay where they were. The value written on the drawing is recalculated from those points each time the drawing is created, so it's always the true distance between them, which may no longer be the distance between the grids. After moving a grid or a wall, edit the affected dimensions (++tab++), snap their points to the new positions, and create the drawing again. They're written in the project's length unit, metres for the reference project, with three decimal places. To change that for one drawing, add a **DecimalPlaces** property to the drawing's `EPset_Drawing` (select the drawing's camera, then *Object Information › Property Sets*). With **DecimalPlaces** set to 2, the plan's dimensions read `6.00` and `18.00`. **MetricPrecision** rounds values, for example to the nearest 0.005 m.

## Tidy grids and levels

Bonsai generates the grid lines, level lines and section marks on each drawing from the model, as annotations you can edit. In elevations and sections they span the whole view, so their bubbles sit on the edge, half cut off (see screenshot 29-06). Shorten them:

1. Activate the south elevation and select a grid line, such as `01`.
2. Press ++tab++ to edit it, select its top point, and move it down to 12.6 m. Move the bottom point up to −1.2 m.
3. Do the same for the other grid lines and the section mark.
4. Shorten each level line from both ends, so its label sits just outside the building on the right.
5. Repeat in the section, and for the section mark on the plans.

![Screenshot 30-05 · The south elevation with trimmed grid and level marks](images/30-05-tidy-elevation.png){ width="560" }

The level marks now show their names and levels, such as *Level 1 RL +4.000*. That text comes from the storeys, so it updates if a storey moves. Elevation and section marks still read `-` until the drawings are on sheets ([Chapter 32](32-sheets-and-titleblocks.md)).

!!! tip "Annotations survive regeneration"
    Creating a drawing again doesn't reset annotations you've moved or edited. Only the linework is regenerated. That's why you can tidy once and keep the result.

## The annotation controls in full

### The Annotation tool header

With no drawing active, the header reads **No Active Drawing**. Otherwise:

| Control | What it does |
| --- | --- |
| Annotation type drop-down | One of the 18 kinds in the table at the top of this chapter |
| Type drop-down | An annotation type for it, or *Untyped* |
| Type manager icon | Opens the annotation type manager (below) |
| **Add** (++shift+a++) | Adds one annotation to the active drawing. With a stair flight selected, a stair arrow uses it as its reference |
| Rotation drop-down | For Text, Stair Arrow, Fill Area and Revision Cloud: how bulk tags are turned. **No Rotation**, **Local X Axis**, **Local Y Axis**, **Local Z Axis** (follow the tagged element), **Camera Horizontal** or **Camera Vertical** |
| **Bulk Tag** (++shift+t++) | One annotation per selected element, assigned to it and placed on it |
| **Readjust** (++shift+g++) | Moves the selected tags back to the elements they're assigned to, after those elements have moved |
| **Filter by Camera** | Deselects everything the active drawing's camera doesn't see. Do this before **Bulk Tag**, so you don't tag elements on other storeys |
| **Edit Text** (++shift+e++) | Shown when a text is selected. Opens its text settings in a pop-up |
| **Copy To Drawing** | Shown when annotations are selected. Copies them to another drawing |
| **Viewport Annotations** | Shows annotation text, dimensions and symbols in the Viewport. Untick it if the Viewport gets slow |

**Annotation types.** The type manager lists the annotation types in the project, each with **Select** (its occurrences), a **pencil** to rename it, **Duplicate** and **X**. **Create New Type** asks for a **Name** and whether it's a **Geometric Type**: a type with its own shape, which every occurrence shares, such as a standard north arrow drawn once. **Save New Type** creates it, for the annotation kind chosen in the header.

### Text

*Object Information › Text* appears when a text or leader is selected. While you're not editing, it lists **FontSize**, **Newline_At** and each literal's values. Click a value to select every text with the same value.

The **pencil** (**Enable Editing Text**) opens the settings. **Edit Text** saves them and the cross discards them. Most rows have a **copy** icon that copies that setting to every selected text.

| Setting | What it does |
| --- | --- |
| **Font Size** | Size on paper in mm: *1.8 – Small*, *2.5 – Regular* (default), *3.5 – Large*, *5.0 – Header* or *7.0 – Title* |
| **Alignment** | Three horizontal and three vertical buttons for the whole text |
| **Newline At** | Wraps the text onto a new line after about that many characters, between words. *0* means no wrapping |
| **Symbol** | Draws a symbol around or beside the text: *NO SYMBOL*, a tag (*rectangle-tag*, *circle-tag*, *door-tag*, *window-tag*, *space-tag* and others) or *CUSTOM SYMBOL*, which asks for the name of a symbol in your `symbols.svg` |
| **Literals** | The lines of text. **+** adds one |

Each literal is a box with:

- the text, with a **magnifying glass** that suggests placeholders,
- arrows to move it up or down, and an **X** to remove it,
- **CurrentValue**, what it prints now,
- **Path**, the text's direction (*RIGHT* for normal text),
- its own **Alignment**, for that line only.

The arrow at the end of the text row opens **Element Values**, a placeholder builder. It reads from the assigned product, or from another object you pick with the **eyedropper**. Choose a category (attributes, property sets, quantity sets, type, spatial, material, classification and more), click **Add Element**, and pick a key with the **magnifying glass**. Each row has a separator box, and a **format** button that wraps the value in a function such as `round`. **Apply to Literal** writes the result into the literal. **Instructions** explains the syntax.

### Product Assignments

*Object Information › Product Assignments* appears for any annotation. It names the element the annotation reads from (or **No Relating Product**), with an **arrow** to select that element. The **pencil** opens a drop-down to pick another; the **object** icon (**Assign Selected Object As Product**) uses the selected object instead, and the tick saves.

## Common problems

**A label shows `None`.**
: The placeholder didn't find a value. Check the spelling and capitalisation of the property set and property, and that the text is assigned to a product: *Product Assignments* should name it.

**A label shows the placeholder itself, such as `{{Name}}`.**
: The text isn't assigned to a product, so there's nothing to read from. Assign one in *Product Assignments*.

**The dimension doesn't appear in the drawing.**
: It's on another drawing. Annotations belong to the drawing that was active when you added them. Use **Copy To Drawing** in the Annotation tool's header to copy one to the active drawing.

**My edits to a dimension were lost.**
: Press ++tab++ to leave edit mode before doing anything else. Bonsai saves the shape when you leave edit mode.

## Checkpoint

[`30-annotation.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/30-annotation.ifc): everything from Chapter 29 plus, on the ground floor plan, a room label, three door and window tags, a stair arrow and three dimensions, with tidied grid, level and section marks on the elevation and section.

## Next

The drawings carry the right information, but they all look the same: heavy black cuts, thin lines. [Chapter 31](31-drawing-styles.md) gives them a proper line hierarchy and material hatches.

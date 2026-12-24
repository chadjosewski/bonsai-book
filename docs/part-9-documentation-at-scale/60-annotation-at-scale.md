---
shots:
- id: 60-01
  file: images/60-01-tagged-ground-floor.png
  checkpoint: ARC-20-annotation
  drawing: A GROUND FLOOR PLAN
  px_per_mm: 3
  setup: |
    C.create_drawing("A GROUND FLOOR PLAN")
  kind: ui
  status: recipe
  project: harbour
- id: 60-02
  file: images/60-02-site-plan-revision-cloud.png
  checkpoint: ARC-20-annotation
  drawing: SITE PLAN
  px_per_mm: 8
  setup: |
    C.create_drawing("SITE PLAN")
  kind: ui
  status: recipe
  project: harbour
- id: 60-03
  file: images/60-03-door-tag-text.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-20-annotation
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(800)
    C.activate_drawing("A GROUND FLOOR PLAN")
    import ifcopenshell.util.element as U
    f = tool.Ifc.get()
    tag = next(a for a in f.by_type("IfcAnnotation") if a.ObjectType == "TEXT"
               and (U.get_pset(a, "EPset_Annotation", "Symbol") == "door-tag")
               and any(r.is_a("IfcRelAssignsToProduct") and r.RelatingProduct.Name.startswith("West core door Ground")
                       for r in a.HasAssignments))
    C.select(tool.Ifc.get_object(tag))
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_tab_object_metadata"], ["BIM_PT_tab_object_metadata", "BIM_PT_text"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_text"])
    C.pscroll(-3000)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [74 · Annotation presets, revision clouds and spot levels](../v1-5-part-09/074.md).

# 60. Annotation presets, revision clouds and spot levels

--8<-- "tested-on.md"

[Chapter 30](../part-5-documentation/30-annotation.md) tagged one door and two windows by hand. The Rheinhafen Quarter's ten plans hold about 180 marked doors and windows and 45 spaces, and every tag must read the same way on every sheet. In this chapter you'll tag a whole storey at once, make every tag on a plan match one you've set up, copy annotations between drawings, and add the marks that come with revisions and levels: a detail callout, a revision cloud and spot levels. By the end you'll have the checkpoint `ARC-20-annotation.ifc`.

## Concepts

### Tags read the model

A tag is a **Text** annotation assigned to an element. Its text is a template: `{{Tag}}` prints the element's mark, `{{Name}} {{LongName}}` a space's number and use. So a tag never needs retyping: renumber the doors ([Chapter 50](../part-8-data-that-works/50-office-standard.md)), create the drawing again, and every tag shows the new mark. What you set up once is the template and its look: the text, its size, and the **symbol** drawn round it.

### Presets: set up one, copy to the rest

Bonsai has two ways to make many annotations alike:

| Way | How | Use it for |
| --- | --- | --- |
| **Copy to selection** | Set up one annotation, select the rest with it active, and click a setting's **copy** icon in *Object Information › Text* | Tags: text, symbol, size and alignment |
| **Annotation types** | A named type in the *Annotation Type Manager*. A *geometric* type has its own shape, which every occurrence shares | Symbols drawn the same everywhere: a north arrow, a scale bar, the office's detail callout |

A copied setting is copied once: change the pattern later and you copy again. A geometric type is shared, so changing the type changes every occurrence.

### What a literal can read

A tag's text is one or more **literals**, printed one under the other. Inside a literal, two kinds of placeholder read the element the tag is assigned to:

| Placeholder | Reads | Example on the west core door, ground floor | Prints |
| --- | --- | --- | --- |
| `{{Attribute}}` | An attribute | `{{Tag}}` | `A00-D008` |
| `{{Pset.Property}}` | A property, from the occurrence or its type | `{{Pset_DoorCommon.FireRating}}` | `T30-RS` |
| `{{type.…}}` | The same, read from the type | `{{type.Name}}` | `D-100-210` |
| `{{container.…}}` | The same, read from the storey or space it's in | `{{container.Name}}` | `Ground floor` |
| ` ``…`` ` | A formula, in the same language as schedules and search ([Chapter 27](../part-4-data/27-bulk-editing.md)) | ` ``{{OverallWidth}} * 1000`` x ``{{OverallHeight}} * 1000`` ` | `1000 x 2100` |
| | | ` ``upper({{container.Name}})`` ` | `GROUND FLOOR` |
| | | ` ``concat({{Tag}}, " / ", {{Pset_DoorCommon.FireRating}})`` ` | `A00-D008 / T30-RS` |

Text outside the placeholders prints as written, so `{{Tag}} {{Pset_DoorCommon.FireRating}}` prints the mark, a space and the rating. A list property, such as the hardware items in `KMU_Door`, prints its values separated by commas.

A value that isn't there prints as `None`, not as nothing. `{{Qto_DoorBaseQuantities.Width}}` on a door that hasn't been quantified prints `None`, and a tag full of them is the first sign that the data the drawing relies on hasn't been added. A formula is worse: arithmetic on a missing value treats it as zero, so ` ``{{Qto_DoorBaseQuantities.Width}} * 1000`` ` prints `0`, which looks like data. A formula that can't be worked out at all prints nothing. The *Text* panel shows each literal's **CurrentValue** under it, so check one tag before copying it to a hundred.

### The Text panel in full

Select a tag and click the **pencil** in *Object Information › Text*. Each setting has a **copy** icon that copies it from the active tag to every other selected one.

| Setting | What it does |
| --- | --- |
| **Font Size** | 1.8 Small, 2.5 Regular, 3.5 Large, 5.0 Header, 7.0 Title: millimetres on paper, at every scale |
| **Alignment** | Left, middle or right, and top, middle or bottom: which point of the text sits on the tag's position |
| **Newline At** | Wraps the text at a space after this many characters; 0 never wraps. Useful for long notes |
| **Symbol** | The shape drawn round the text, from the project's `symbols.svg`: rectangle, triangle, hexagon, capsule and circle tags, door, window and space tags, section and elevation tags and arrows, set-out and control points. *Custom Symbol* takes the name of one you've added to the file |
| **Literals** | The lines of text, each with its placeholders. Add, remove and reorder them; the arrow beside a literal opens *Element Values*, which lists what the assigned element has, to click into the literal instead of typing |

The symbols are in the project's `drawings/assets/symbols.svg`, so an office can redraw them, or add its own, and every tag that uses one changes when the drawings are created again.

### Revisions on drawings

When a drawing changes after it's been issued, the change is marked where it happened, with a **revision cloud**, and listed in the sheet's revision register ([Chapter 62](62-title-blocks-and-revisions.md)). The cloud's **Description** holds the revision code, `P02`, so a reader can match it to the register.

### Levels

Bonsai draws two kinds of level mark:

| Mark | Drawn on | Prints |
| --- | --- | --- |
| **Level (Section)** | Sections and elevations; added automatically for every storey | `RL +4.500` and the storey's name |
| **Level (Plan)** | Plans, placed by hand: a spot level | The height of the point it's placed on, relative to its storey if it's in one, otherwise to the project's ±0.00; then its **Description** |

## Tag a storey at once

If you're starting here, open `ARC-19-more-views.ifc`.

1. Activate `A GROUND FLOOR PLAN`.
2. Select every door and window on the ground floor. With the Outliner's storey collection, right-click *Ground floor* and choose **Select Objects**, then deselect everything but the doors and windows; or use *Search* with **Class** `IfcDoor`, `IfcWindow` in two groups.
3. Pick the **Annotation Tool**, with **Text** as the annotation type. Click **Filter by Camera**: it deselects anything the drawing can't see.
4. Click **Bulk Tag** (++shift+t++). One text is added on each selected element, assigned to it.

!!! warning "The entrance doors are parts of the curtain wall"
    Building A's six shop and lobby entrance doors are parts of the ground floor's curtain wall, not elements of the storey in their own right. A selection that takes only what the storey contains misses them. With *Search*, they're found by class wherever they are; with the Outliner, expand the curtain wall and select its doors too. The check [below](#check-every-opening-is-tagged) finds any that are missed.

Now set up one tag properly:

5. Select one of the new door tags. In *Object Information › Text*, click the **pencil**. Set the literal to `{{Tag}}`, **Symbol** to *door-tag*, **Font Size** *2.5 – Regular*, and save.
6. Select all the door tags, with the one you set up active (click it last). Click the **copy** icon next to **Literals** and next to **Symbol**. Every door tag now reads its own door's mark in a door symbol.
7. Do the same for the windows with *window-tag*.

![Screenshot 60-03 · A door tag's Text panel, before editing: font size 2.5, one literal, {{Tag}}, and its current value, A00-D008, the mark of the door it's assigned to](images/60-03-door-tag-text.png){ width="800" }

Tag the spaces the same way: select the storey's spaces (turn them on first), **Bulk Tag**, set one up with two literals, `{{Name}} {{LongName}}` and the area from [Chapter 30](../part-5-documentation/30-annotation.md#label-the-room), class `large`, and copy it to the others.

Repeat for every plan. On the upper storeys the windows are many but alike, so the copy step does most of the work.

!!! tip "Demolished elements have no mark"
    The warehouse's demolished windows have no **Tag** (Chapter 50), so a `{{Tag}}` tag on one would be an empty symbol. Leave them out of the selection: in *Search*, add a **Property** filter on `Pset_WindowCommon`, `Status`, *not equal to*, `DEMOLISH`.

![The ground floor plan of building A with its doors, windows and spaces tagged](images/60-01-tagged-ground-floor.png)

## Check every opening is tagged

Ten plans, about 180 marked doors and windows: by eye, one or two will be missed. The tags are in the model, each assigned to its element and grouped with its drawing, so a script can check them. It finds the storey each plan is cut above, and lists every marked door and window on that storey, parts of curtain walls included, that has no tag on the plan. Demolished ones are skipped, since they have no mark to show:

```python
import ifcopenshell
import ifcopenshell.util.element as U
import ifcopenshell.util.placement as P

def plan_storeys(model):
    """Each plan's drawing, and the storey it is cut 1.6 m above."""
    storeys = model.by_type("IfcBuildingStorey")
    for camera in model.by_type("IfcAnnotation"):
        if camera.ObjectType != "DRAWING" or U.get_pset(camera, "EPset_Drawing", "TargetView") != "PLAN_VIEW":
            continue
        z = P.get_local_placement(camera.ObjectPlacement)[2, 3] - 1.6
        building = camera.Name.split()[0]  # "A" or "B"
        for storey in storeys:
            if (abs(P.get_local_placement(storey.ObjectPlacement)[2, 3] - z) < 0.05
                    and U.get_aggregate(storey).Name.startswith(f"Building {building}")):
                yield camera, storey

def tagged_products(camera):
    group = next(r.RelatingGroup for r in camera.HasAssignments if r.is_a("IfcRelAssignsToGroup"))
    products = set()
    for annotation in next(iter(group.IsGroupedBy)).RelatedObjects:
        if annotation.is_a("IfcAnnotation") and annotation.ObjectType == "TEXT":
            products |= {r.RelatingProduct for r in annotation.HasAssignments if r.is_a("IfcRelAssignsToProduct")}
    return products

def check_tags(model):
    missing = 0
    for camera, storey in plan_storeys(model):
        tagged = tagged_products(camera)
        for element in U.get_decomposition(storey):
            if not (element.is_a("IfcDoor") or element.is_a("IfcWindow")) or not element.Tag:
                continue
            common = "Pset_DoorCommon" if element.is_a("IfcDoor") else "Pset_WindowCommon"
            if U.get_pset(element, common, "Status") == "DEMOLISH":
                continue
            if element not in tagged:
                print(f"{camera.Name}: {element.Tag} ({element.Name}) has no tag")
                missing += 1
    print(f"{missing} marked doors and windows without a tag")

check_tags(ifcopenshell.open("ARC-20-annotation.ifc"))
```

`U.get_decomposition` is what finds the curtain wall's doors: it returns everything in the storey, and the parts of everything in it. On `ARC-20-annotation.ifc` it prints `0 marked doors and windows without a tag`. Tag the ground floor from the storey's own elements only, and it prints:

```text
A GROUND FLOOR PLAN: A00-D001 (West shop entrance) has no tag
A GROUND FLOOR PLAN: A00-D002 (Office lobby entrance) has no tag
A GROUND FLOOR PLAN: A00-D003 (Double shop 1 entrance) has no tag
A GROUND FLOOR PLAN: A00-D004 (Double shop 2 entrance) has no tag
A GROUND FLOOR PLAN: A00-D005 (Apartment lobby entrance) has no tag
A GROUND FLOOR PLAN: A00-D006 (East shop entrance) has no tag
6 marked doors and windows without a tag
```

The plans are matched to storeys by height and by building, which works because the office names plans with the building letter first ([Chapter 58](58-view-setup.md#plan-the-set)). Like the drawing check in Chapter 58, it belongs in the issue check ([Chapter 57](../part-8-data-that-works/57-model-quality.md#add-a-check-of-your-own)).

## Refer to a detail

Details don't mark themselves on other drawings ([Chapter 59](59-interior-elevations-details-site.md#detail-drawings-and-references)), so put a callout on the plan where the reader needs it.

1. Activate `A LEVEL 4 PLAN`, and add a **Text** at the balcony of the west 3-room apartment, just outside its edge.
2. Give it two literals, the detail's number and the sheet it's on: `1` and `A-501`. Set **Symbol** to *circle-tag*.
3. In its attributes, set **Description** to *Detail 1, balcony edge*, so anyone selecting it knows what it points to.

!!! note "A callout the office reuses"
    Every detail callout looks like this one. Make it an annotation type: in the Annotation tool's header, open the **type manager**, **Create New Type** for **Text**, name it `KMU DETAIL CALLOUT`, and tick **Geometric Type** if you want its symbol drawn once and shared. New callouts are then added from the type, and look alike without copying.

## Copy annotations to other drawings

Some annotations belong on several drawings: a north arrow on every plan, a general note on every detail. Select them, and in the Annotation tool's header click **Copy To Drawing**: choose the target drawing, and the copies are added to it, in the same place. Repeat for each plan, or copy once to each storey's plan as you finish it.

## Mark a revision

After issue P01, the client asked for more cycle parking (their comment C-07). The design change is small: four more stands next to the eight in front of the warehouse, from the manufacturer's type already in the model ([Chapter 51](../part-8-data-that-works/51-type-libraries/index.md)). Add them at x 69.6 to 73.2, 1.2 m apart, like the others.

The change shows on the site plan (the building plans exclude furniture). Mark it there:

1. Activate `SITE PLAN` and pick the Annotation tool with **Revision Cloud**.
2. Click **Add**. Edit the cloud's outline (++tab++) to a rectangle round the four new stands, about x 59 to 74, y −3.2 to −0.2. A cloud is a closed outline: Bonsai draws the bubbles along it.
3. Set its **Description** to `P02`.

The bubbles are drawn 15 mm wide on paper whatever the drawing's scale. To change that, add a property set `BBIM_RevisionCloud` with **BubbleSize** in millimetres.

## Spot levels

The site plan should say how high the entrances are above sea level, because that's the number the landscape architect and the road engineer work to.

1. On `SITE PLAN`, pick **Level (Plan)** and click **Add** at the office lobby's entrance, x 10.6, y −0.4.
2. Leave it at height 0: the mark prints the height of its own point. It's on the site plan and in no storey, so it prints the height above the project's ±0.00: `+0.000`.
3. Set its **Description** to `107.50 NHN`, the ±0.00's height above sea level from [Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md). Bonsai prints the description beside the value.

Add a second at the apartment lobby's entrance, x 36.6.

A spot level placed in a storey prints its height above that storey: use those on plans for steps, ramps and falls, such as the foot of the car park ramp on the B1 plan.

![The site plan with the revision cloud round the new cycle stands and the spot levels](images/60-02-site-plan-revision-cloud.png)

## Check your model

| Check | Expected |
| --- | --- |
| Plans | Every marked door and window tagged with `{{Tag}}` in its symbol; every space with its number, use and area |
| `A LEVEL 4 PLAN` | A callout, `1 / A-501`, at the west 3-room apartment's balcony |
| Cycle stands | 12 |
| `SITE PLAN` | A revision cloud `P02` round the four new stands; spot levels at both entrances, `107.50 NHN` |

## Common problems

**Bulk Tag tagged things on other storeys.**
: Click **Filter by Camera** before **Bulk Tag**, with the drawing active.

**A tag shows `{{Tag}}` literally.**
: The tag isn't assigned to an element, so there's nothing to read. Check *Product Assignments*, or tag with **Bulk Tag**, which assigns.

**Copying a setting changed only one tag.**
: The copy goes from the *active* object to the other *selected* ones. Click the set-up tag last, so it's active.

**The revision cloud has no bubbles.**
: Its outline isn't closed. Edit it so the last point meets the first.

**A tag prints `None`.**
: The element hasn't got the attribute or property the literal reads. Check the literal's **CurrentValue** in the *Text* panel, and add the data to the element or its type ([What a literal can read](#what-a-literal-can-read)).

**The shop entrances on the ground floor plan have no tags.**
: They're parts of the curtain wall, and weren't selected. Select them by class with *Search*, tag them, and run the [check](#check-every-opening-is-tagged) again.

**A tag's symbol is the wrong size, or drawn far from the text.**
: The symbol in `symbols.svg` was changed or replaced. Compare the project's file with the office's, and create the drawing again.

**Tags overlap at 1:200.**
: A 2.5 mm tag covers half a metre at 1:200. Move tags clear by hand on the busy storeys, or leave the window tags off the 1:200 views and show them on the 1:100 plans only.

## Checkpoint

`ARC-20-annotation.ifc`: the plans tagged, a detail callout, four more cycle stands for revision P02, marked with a cloud on the site plan, and spot levels at the entrances.

## Next

[Chapter 61](61-drawing-styles-per-scale.md) styles the set: line weights per scale, and the phases of the warehouse.

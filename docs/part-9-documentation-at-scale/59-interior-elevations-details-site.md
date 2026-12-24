---
shots:
- id: 59-01
  file: images/59-01-market-hall-north-wall.png
  checkpoint: ARC-19-more-views
  drawing: MARKET HALL NORTH WALL
  px_per_mm: 3
  setup: |
    C.create_drawing("MARKET HALL NORTH WALL")
  kind: ui
  status: recipe
  project: harbour
- id: 59-02
  file: images/59-02-detail-balcony-edge.png
  checkpoint: ARC-19-more-views
  drawing: DETAIL 1 BALCONY EDGE
  px_per_mm: 8
  setup: |
    C.create_drawing("DETAIL 1 BALCONY EDGE")
  kind: ui
  status: recipe
  project: harbour
- id: 59-03
  file: images/59-03-site-plan.png
  checkpoint: ARC-19-more-views
  drawing: SITE PLAN
  px_per_mm: 8
  setup: |
    C.create_drawing("SITE PLAN")
  kind: ui
  status: recipe
  project: harbour
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [73 · Interior elevations, details and site plans](../v1-5-part-09/073.md).

# 59. Interior elevations, details and site plans

--8<-- "tested-on.md"

The views in [Chapter 58](58-view-setup.md) show the building at 1:100 and 1:200. A design set also needs views at other scales: interior elevations to show a wall's openings and finishes at 1:50, details at 1:20 to show how two parts meet, and a site plan at 1:500 to show the building on its plot. They're made with the same cameras, placed and sized for the job. In this chapter you'll add two interior elevations of the market hall, two details and the site plan. By the end you'll have the checkpoint `ARC-19-more-views.ifc`.

## Concepts

### A camera for every job

Every Bonsai drawing is a camera: a box in the model with a cut plane at its front and a depth behind it. Only three things change between a building elevation, an interior elevation and a detail:

| View | Camera stands | Looks | Size and depth | Scale |
| --- | --- | --- | --- | --- |
| Building elevation | Outside the building | At a façade | The whole façade; deep enough to reach it | 1:100–1:200 |
| Interior elevation | Inside a room | At one wall, from inside | The wall; the room's depth | 1:50 |
| Section | Anywhere | Along the cut | The building; a few metres past the cut | 1:100–1:200 |
| Detail | At the junction | Along the cut | A few metres square; a few centimetres to a few tenths deep | 1:20–1:5 |
| Site plan | High above the roofs | Down | The plot; down to the ground | 1:500–1:1000 |

An interior elevation is an **Elevation** drawing, so it's styled and referenced like one; a detail is a **Section**, because it cuts.

### Which way the location hint looks

The location hint beside **Target View** ([Chapter 58](58-view-setup.md#the-other-way-a-storey-as-the-location-hint)) turns a new elevation or section for you, but the two kinds read it differently:

| Target view | *North* | *South* | *East* | *West* |
| --- | --- | --- | --- | --- |
| Elevation: the hint names the façade drawn | Looks south, at a north face | Looks north | Looks west | Looks east |
| Section: the hint names the direction it looks | Looks north | Looks south | Looks east | Looks west |

An interior elevation is an elevation drawn from inside, so it's the wrong way round: to draw a room's north wall you look north, which is the *South* hint. Choose the hint that looks the right way, and you won't need to rotate the camera by hand.

### Reflected ceiling plans and model views

Two more target views complete the set. A **Reflected Ceiling Plan** is a plan camera turned to look up, 1.6 m above the storey: it draws the ceiling as if reflected in a mirror on the floor, so it lines up with the plan below. Use it once the ceilings, lights and diffusers are modelled; the Rheinhafen Quarter's design set has none yet. A **Model View** is any view: its camera takes the 3D viewport's position and direction when you add it, with the hint *Orthographic* for an axonometric or *Perspective* for a perspective. Use it for the 3D views that explain a building on a design sheet ([below](#an-axonometric-of-the-junction)).

### Detail drawings and references

By default, every section and elevation is marked on every other drawing it crosses: that's **GlobalReferencing** in its `EPset_Drawing`. A detail, though, cuts through one junction of one storey. Marked everywhere, it would put a section line through every plan and elevation it happens to cross. Turn **GlobalReferencing** off for details, and refer to them with a callout where they matter ([Chapter 60](60-annotation-at-scale.md)).

### Scale and the depth of what's drawn

The smaller the scale, the less detail a reader can see, so the more you leave out. At 1:500 a site plan shows the buildings' outlines, the roads and the boundary; at 1:20 a detail shows every layer of a wall. Bonsai draws what's in the model, the same way at every scale. What changes between scales is the stylesheet: line weights, hatches and what's hidden ([Chapter 61](61-drawing-styles-per-scale.md)).

## Interior elevations of the market hall

The market hall's north wall is the one worth drawing: the existing brick, the new steel windows in the old openings, and the gallery in front.

If you're starting here, open `ARC-18-views.ifc`.

1. Place the 3D cursor inside the market hall, near its south wall: x 73, y 1, z 5.
2. Add an **Elevation** drawing with the location hint *South*, so that it looks north, and name it `MARKET HALL NORTH WALL`.
3. Check its camera in the sidebar's *Item* tab: **Rotation** X 90°, Y 0°, Z 0°. A Bonsai camera looks along its local −Z, so turning it 90° about X makes it look along +Y, north. If you added it with another hint, set this rotation by hand.
4. In *Active Drawing*: width 34 m, height 12 m, depth 13.5 m, scale **1:50**.
5. Create it. The north wall fills the drawing: the brick in projection, the windows, the gallery's edge and columns in front of it.

Duplicate it for the south wall: move the copy to y 13, turn it to face south (Z 180°), and rename it `MARKET HALL SOUTH WALL`.

!!! tip "Interior elevations of every wall"
    For a room drawn on all four walls, put the four cameras back to back in the room's centre, each looking at one wall, with the depth set to reach it. Name them by room and direction (`03.03 NORTH`), so the set sorts by room.

### Set out a room's four walls from its space

Four cameras per room, each placed, turned and sized by hand, is where mistakes creep in. The room's space already knows its extent, so a short script can work out where each camera goes. Run it from a terminal next to the checkpoint:

```python
import numpy as np
import ifcopenshell
import ifcopenshell.geom

def interior_elevations(model, room_name, margin=0.5, offset=0.1):
    space = next(s for s in model.by_type("IfcSpace") if s.Name == room_name)
    settings = ifcopenshell.geom.settings()
    settings.set("use-world-coords", True)
    verts = np.array(ifcopenshell.geom.create_shape(settings, space).geometry.verts).reshape(-1, 3)
    (x0, y0, z0), (x1, y1, z1) = verts.min(axis=0), verts.max(axis=0)
    xm, ym, zm = (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2
    height = z1 - z0 + 2 * margin
    # name, camera position, rotation about Z, width, depth
    walls = [
        ("NORTH", (xm, y0 + offset), 0, x1 - x0, y1 - y0),
        ("SOUTH", (xm, y1 - offset), 180, x1 - x0, y1 - y0),
        ("EAST", (x0 + offset, ym), -90, y1 - y0, x1 - x0),
        ("WEST", (x1 - offset, ym), 90, y1 - y0, x1 - x0),
    ]
    print(f"{'Drawing':<14}{'X':>8}{'Y':>8}{'Z':>7}{'Rot Z':>7}{'Width':>7}{'Height':>7}{'Depth':>7}")
    for wall, (x, y), rot, width, depth in walls:
        print(f"{room_name + ' ' + wall:<14}{x:8.2f}{y:8.2f}{zm:7.2f}{rot:7}"
              f"{width + 2 * margin:7.2f}{height:7.2f}{depth:7.2f}")

interior_elevations(ifcopenshell.open("ARC-19-more-views.ifc"), "01.02")
```

For the Level 1 meeting room it prints:

```text
Drawing              X       Y      Z  Rot Z  Width Height  Depth
01.02 NORTH      20.00   10.90   6.08      0   9.00   4.15   5.61
01.02 SOUTH      20.00   16.31   6.08    180   9.00   4.15   5.61
01.02 EAST       16.10   13.61   6.08    -90   6.61   4.15   8.00
01.02 WEST       23.90   13.61   6.08     90   6.61   4.15   8.00
```

Each camera stands 10 cm inside the wall opposite the one it draws, so its depth reaches across the room; the width and height add half a metre all round, so the wall's edges, floor and ceiling are in the frame. Add the first elevation, set it up at 1:50, then duplicate it three times and type each row into the copy: the location in the *Item* tab, **Rotation** X 90° with the row's Z, and the size in *Active Drawing*.

The meeting room's four elevations aren't in the checkpoint; the design set draws only the market hall. The space's box is only right for a rectangular room. For an L-shaped room, the script's cameras see past the corner; draw those rooms wall by wall.

![The market hall's north wall, an interior elevation](images/59-01-market-hall-north-wall.png)

## Details at 1:20

Two junctions need drawing for the design issue: where the precast balcony meets the Level 4 slab, with its thermal break, and the curtain wall's base at the ground floor.

1. Place the 3D cursor at x 20, y −0.4, z 14.7: the middle of the 3-room apartment's balcony, at the balcony's edge.
2. Add a **Section** drawing named `DETAIL 1 BALCONY EDGE`, looking east.
3. In *Active Drawing*: width 3.6 m, height 2.0 m, depth 0.3 m, scale **1:20**.
4. In the camera's `EPset_Drawing` (*Object Information › Property Sets*), set **GlobalReferencing** to false.
5. Create it.

Add `DETAIL 2 CURTAIN WALL BASE` the same way at x 12, y 0, z 0.2: width 3.0 m, height 2.0 m.

The details show what the model knows: the slab's and the balcony's thicknesses, the wall's layers, the curtain wall's mullion section. They don't show the thermal break's connectors, the membranes or the fixings, because those aren't modelled. That's normal at the design stage. The detail drawing's job now is to set out the junction, and [Chapter 60](60-annotation-at-scale.md) adds the notes and lines the model doesn't have.

!!! note "Model it or draw it?"
    At 1:20, model what's coordinated with others or quantified: layers, slabs, profiles. Draw the rest as 2D annotation on the detail: fixings, tapes, sealants (Bonsai's **Line**, **Batting** and **Fill Area** annotations). Modelling every screw makes the model slow and adds nothing anyone checks.

![Detail 1, the balcony edge, at 1:20](images/59-02-detail-balcony-edge.png)

### How deep a detail should be

A detail's depth decides how much of what's behind the cut is drawn. Too deep, and the next balcony's brackets and the wall beyond are drawn in projection over the junction; too shallow, and things that pass through the cut at an angle are clipped.

| Detail | Depth | Why |
| --- | --- | --- |
| A junction in a continuous element (a slab edge, a wall base) | 0.1–0.3 m | Only the cut matters; nothing behind it helps |
| A junction with something that changes along it (a balcony bracket, a mullion) | Up to the next one | So the reader sees one bracket in projection, not five |
| A corner | Past the corner | So the return is seen |

Keep the width and height small, too. Bonsai cuts everything inside the camera's box; a detail camera sized like a section takes almost as long to create as one.

## An axonometric of the junction

A detail section shows how the balcony meets the slab in one plane. An axonometric next to it shows the same junction in 3D, which is often what makes a detail clear to a client or a contractor. It's a variation, not in the checkpoint: delete it afterwards if you want your model to match.

1. In the 3D viewport, turn the view to look at the balcony junction at x 20 from below and outside, the way you want it drawn.
2. Switch the viewport to orthographic (**Numpad 5**).
3. In *Drawings*, choose **Model View** as the target view, and *Orthographic* as the location hint. Add the drawing and name it `DETAIL 1 BALCONY AXONOMETRIC`. Its camera takes the viewport's position and direction.
4. Width 4 m, height 3 m, depth 20 m, scale **1:20**, and turn **GlobalReferencing** off as for the details.
5. Create it.

A model view is drawn with the same linework as the other drawings, and styled by the same stylesheet. Keep its camera outside the elements, so nothing is cut. For a perspective instead, choose *Perspective*: the camera's **Camera Shift X/Y** in *Active Drawing* moves the picture without changing the perspective, as a photographer's shift lens does.

## The site plan

1. Place the 3D cursor above the middle of the plot, at x 47.5, y 20, z 30, above every roof.
2. Add a **Plan** drawing named `SITE PLAN`. Leave its Z where it is: a site plan looks down from above, so nothing is cut.
3. In *Active Drawing*: width 110 m, height 58 m, depth 40 m, scale **1:500**.
4. Exclude spaces, as on the plans.
5. Create it.

It shows both roofs, the bridge, the balconies, the ramps' walls in the yard and the cycle stands, and the grids. It doesn't show the plot boundary, the terrain, the trees or the quay wall: they're in the surveyor's site model, `SIT-01-survey.ifc`, not in the architecture. [Chapter 65](65-drawing-linked-models.md) draws them from the linked model.

![The site plan, before the survey is linked](images/59-03-site-plan.png)

## Check your model

| Check | Expected |
| --- | --- |
| Drawings | 21: the 16 from Chapter 58, 2 interior elevations, 2 details and the site plan |
| Interior elevations | 1:50, inside the market hall, looking north and south |
| Details | 1:20, **GlobalReferencing** false, so they're not marked on other drawings |
| Site plan | 1:500, from 30 m above the ground |

## Common problems

**The interior elevation shows the outside of the wall.**
: The camera is outside the room, or looking the wrong way. It must stand inside, looking at the wall: check its rotation, and that its location is inside the room.

**The interior elevation is blank.**
: The camera is inside the wall it should see, so the wall is behind the cut plane. Move it into the room.

**A detail's section line appears on all the plans.**
: **GlobalReferencing** is still on. Turn it off, then create the plans again: the marks are removed as each drawing is created.

**The site plan shows nothing.**
: Its depth doesn't reach down to the buildings. It needs to reach from the camera to the lowest thing you want to see.

**An interior elevation drawn with the *North* hint shows the wall behind the camera.**
: The elevation hints name the façade, not the direction the camera looks ([above](#which-way-the-location-hint-looks)). Turn the camera 180° about Z, or add it again with the *South* hint.

**The detail takes as long to create as a whole section.**
: Its camera is too big. Bonsai cuts everything in the box, so keep a detail's width, height and depth to the junction.

**The axonometric is empty or shows the whole building.**
: A model view takes the viewport's position when it's added. If the viewport was in perspective or far away, delete the drawing, set the view up again and add it once more. To keep the rest of the building out, size the camera's box to the junction, or add an include filter for the balcony and the slab.

**The site plan's roofs are drawn as cut.**
: Its camera is below a roof's top, so the cut passes through it. Raise the camera above the highest roof, and increase the depth to match.

## Checkpoint

`ARC-19-more-views.ifc`: two interior elevations, two details and the site plan, added to the design set.

## Next

[Chapter 60](60-annotation-at-scale.md) annotates the set: tags, levels, callouts and revision clouds across many drawings.

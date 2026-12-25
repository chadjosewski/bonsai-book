---
shots:
- id: 73-01
  file: images/73-01-option-level-5.svg
  kind: diagram
  status: manual
  note: project/harbour/design/scripts/option_figure.py, on ARC-25-linked.ifc
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [88 · Testing design options against the brief](../v1-5-part-10/088.md).

# 73. Design options and studies

--8<-- "tested-on.md"

The developer asks: could Level 5's two 2-room apartments, facing north over the quay, become one larger apartment instead? Answering takes a model of the alternative, its areas against the brief, and a way to show both side by side, without disturbing the model everyone else is coordinating against. In this chapter you'll set up an option with a Git branch, measure and compare it, present the two side by side, and record the decision. There's no new checkpoint: the option lives on a branch, and the main model is unchanged.

## Concepts

### Three ways to hold an option

Bonsai has no *design options* tool that keeps alternatives inside one model and switches between them. There are three ways to work instead, each good for something:

| Way | How | Good for | Watch out for |
| --- | --- | --- | --- |
| **A branch** | The option is a Git branch of the model ([Chapter 71](71-git-and-revisions.md#branches-and-merging)) | A real alternative that may replace part of the design | Only one option is open at a time; compare with IfcDiff or the Viewer |
| **A separate file, linked** | The option's elements are modelled in a file of their own and linked in | A study that adds something, such as a canopy or an extension, without replacing anything | Elements the option *removes* can't be hidden by linking |
| **Groups in one model** | Both options' elements in the model, each in an `IfcGroup` named for its option, and every drawing filtered to one option | Small variants that must be drawn side by side, such as two door layouts in one room | Every schedule, quantity and check sees both options unless filtered: easy to get wrong |

For the apartment question, an option that *replaces* part of the design and might be adopted, a branch is right. It keeps *main* clean for the consultants, and if the developer says yes, merging the branch makes it the design.

### What a study must answer

Before modelling anything, write down what the option has to show, so the comparison is fair:

| Question | Measured by |
| --- | --- |
| How big is the new apartment, and is it a sensible size? | Net floor area, DIN 277 ([Chapter 56](../part-8-data-that-works/56-area-measurement.md)) |
| What happens to the floor's total? | Sum of NUF 1 on Level 5 |
| Does the mix still fit the brief? | Count of each size |
| What does it cost to change? | What the option changes: IfcDiff ([Chapter 72](72-comparing-issues-with-ifcdiff.md)) |

## A first answer before modelling

Some of those questions can be answered from the design model before anyone draws a line, which tells you whether the option is worth modelling at all. The merged apartment is the two apartments plus the partition between them; the mix is a count of the spaces' names. This reads both from `ARC-25-linked.ifc`, changing nothing:

```python
import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as U
import numpy as np

model = ifcopenshell.open("ARC-25-linked.ifc")
area = lambda s: U.get_pset(s, "Qto_SpaceBaseQuantities", "NetFloorArea") or 0
spaces = {s.Name: s for s in model.by_type("IfcSpace")}
merge, partition = ("05.05", "05.06"), "Level 5 partition 2-room 1"

settings = ifcopenshell.geom.settings()
settings.set("use-world-coords", True)
wall = next(w for w in model.by_type("IfcWall") if w.Name == partition)
verts = np.array(ifcopenshell.geom.create_shape(settings, wall).geometry.verts).reshape(-1, 3)
(x0, y0, _), (x1, y1, _) = verts.min(axis=0), verts.max(axis=0)
merged = sum(area(spaces[n]) for n in merge) + (x1 - x0) * (y1 - y0)   # the partition's footprint
print(f"Merged apartment: {merged:.1f} m2")

def mix(rooms):
    sizes = [r.split("-room")[0][-1] for r in rooms if "-room apartment" in r]
    return {f"{n}-room": sizes.count(n) for n in sorted(set(sizes))}

design = [s.LongName for s in spaces.values() if s.LongName]
option = [s.LongName for n, s in spaces.items() if n not in merge and s.LongName] + ["4-room apartment north"]
print("Design mix:", mix(design))
print("Option mix:", mix(option))
```

```text
Merged apartment: 132.1 m2
Design mix: {'2-room': 4, '3-room': 4, '4-room': 4}
Option mix: {'2-room': 2, '3-room': 4, '4-room': 5}
```

That's already the comparison's main rows, in a second. The modelled option confirms it and adds what a calculation can't: the plan, the windows, whether the depth works. For a question with five variants, such as which pair of apartments to merge on which floor, run the script for each and model only the one or two worth showing.

## Model the option on a branch

If you're starting here, open `ARC-25-linked.ifc`, in a repository ([Chapter 71](71-git-and-revisions.md#start-a-repository)).

1. In the Git panel, make sure there's nothing uncommitted. Type `option-level5-north` in **Optionally create a branch**: the next commit starts the branch.
2. On Level 5, select the partition between the two 2-room apartments, `Level 5 partition 2-room 1` on x 20, and delete it.
3. Select space 05.05 and regenerate it from its walls ([Chapter 56](../part-8-data-that-works/56-area-measurement.md#fix-the-two-spaces)): it now fills both apartments, between the corridor and the north façade, from grid 2 to the east core.
4. Delete space 05.06. Set 05.05's **LongName** to `4-room apartment north`.
5. Run **Perform Quantity Take-off** on 05.05, save, and **Commit changes** with the message *Option: Level 5 north as one apartment*.

## Compare

Measure the option the same way as the design, with the area script from [Chapter 56](../part-8-data-that-works/56-area-measurement.md#compare-with-the-brief):

| | Design (*main*) | Option (*option-level5-north*) |
| --- | --- | --- |
| Level 5 north | 05.05 2-room, 65.6 m²; 05.06 2-room, 65.9 m² | 05.05 4-room, about 132 m² |
| Apartments on Level 5 | 6 | 5 |
| Mix in the building | 4 × 2-room, 4 × 3-room, 4 × 4-room | 2 × 2-room, 4 × 3-room, 5 × 4-room |
| NUF 1 on Level 5 | the same, give or take the partition | |

The floor's total hardly changes: the developer gains one large apartment and loses two small ones. Area and mix are only half of what makes an apartment, though. [`design/scripts/option_study.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/design/scripts/option_study.py) reads each Level 5 apartment's outline from its space, finds the windows in the walls around it (a glazed balcony door counts as one), and reports its shape, its windows and which way they face, and its window area against its floor area. For the option, it joins the two spaces' outlines and the partition's, without changing the model:

```text
$ python option_study.py ARC-25-linked.ifc
As designed
05.01  4-room apartment west       121.3 m²   7.6 x 16.0 m  7 windows, north/south/west 18.8%
05.02  3-room apartment west        88.6 m²  16.0 x  5.6 m  4 windows, south            14.8%
…
05.05  2-room apartment west        65.6 m²  11.9 x  5.5 m  3 windows, north            15.0%
05.06  2-room apartment east        65.9 m²  11.9 x  5.6 m  3 windows, north            14.9%
Option
…
05.05  4-room apartment north      132.1 m²  23.9 x  5.6 m  6 windows, north            14.9%
```

Drawn from the same outlines by [`option_figure.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/design/scripts/option_figure.py), the two plans side by side make the point before any number does:

![Diagram 73-01 · Level 5 as designed and with the option: the merged apartment is a long strip on the north façade, between the west 4-room apartment and the east core](images/73-01-option-level-5.svg)

That changes the conversation. The merged apartment is 132.1 m², 12 m² more than the other 4-room apartments, and it isn't shaped like them. They're 7.6 m wide and 16 m deep, at the building's ends, with windows on three sides. This one is a strip 24 m long and 5.6 m deep, along the north façade, with all six windows facing north. Its ratio of window to floor area, 14.9 %, is close to both 2-rooms' ratios, because it's the two of them joined, and below the corner apartments' 18.8 %. It would also inherit both 2-rooms' balconies, so one of the two would have to go or be shared out. Every room would be lit from the north, and getting from one end to the other means 24 m of corridor or rooms you walk through.

The numbers don't decide it, but they let the developer decide with the right picture: not "one more large apartment", but a large apartment unlike the building's others, on its least sunny side. The script took a second, and it would have been worth running before modelling the option at all.

### Sunlight at the windows

"Every room lit from the north" can be measured too. EN 17037, the European standard for daylight in buildings, asks that a dwelling get at least 1.5 hours of possible direct sunlight in one habitable room on a chosen day between 1 February and 21 March, assessed at the inside centre of the window; times when different windows have sun count once. Its national annexes set the lowest sun altitude that counts. [`design/scripts/sun_hours.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/design/scripts/sun_hours.py) does that check from the model alone:

1. **Where and which way.** The site's latitude and longitude come from the model's map conversion, 451 560 E, 5 429 027.5 N in UTM zone 32, converted to 49.0122° N, 8.3376° E; north comes from the context's `TrueNorth`, 1.8° from the grid ([Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md#georeference-on-the-rotated-grid)).
2. **The sun.** Its altitude and azimuth every 5 minutes, from NOAA's approximation, good to a fraction of a degree.
3. **The building.** Every element's triangles from the geometry iterator, except the windows' glass, the balcony doors and the openings, about 64,000 triangles.
4. **Each window.** A point just inside the frame, at the centre of the opening, and which way it faces, from its name. For each time the sun is in front of the façade and above the minimum altitude, a ray from the point towards the sun: if it reaches the sky, the window has sun. The reveal, the floor above and the warehouse all count.

```text
$ python sun_hours.py ARC-25-linked.ifc --date 2027-02-01 --date 2027-03-21 --date 2027-06-21
Site at 49.0122 N, 8.3376 E (EPSG:25832); true north 1.8° from the grid
Building: 63,934 triangles

21 March 2027: sun above 0° for 11.9 h; hours of possible sun at the windows
As designed
  05.01    4-room apartment west        7 windows   9.9 h  (best window 8.2 h)
  05.02    3-room apartment west        4 windows   8.2 h  (best window 8.2 h)
  …
  05.05    2-room apartment west        3 windows   0.0 h  (best window 0.0 h)
  05.06    2-room apartment east        3 windows   0.0 h  (best window 0.0 h)
Option
  …
  05.05+06 4-room apartment north       6 windows   0.0 h  (best window 0.0 h)
```

| Apartment | 1 February | 21 March | 21 June | 21 June, sun above 10° |
| --- | --- | --- | --- | --- |
| 05.01, 4-room west, three sides | 9.2 h | 9.9 h | 12.2 h | 9.8 h |
| 05.02, 3-room west, south | 9.2 h | 8.2 h | 5.6 h | 5.6 h |
| 05.05 and 05.06, 2-room, north | 0.0 h | 0.0 h | 2.7 h | 0.3 h |
| Option: 05.05+06, 4-room, north | 0.0 h | 0.0 h | 2.7 h | 0.3 h |

On any day from February to March the north apartments get no sun at all: the sun rises and sets south of east and west, or on the equinox due east and west, so it never gets in front of a north façade. On 1 February the south windows have sun from sunrise to sunset, all 9.2 hours of it; by 21 March the sun rises far enough round that the reveals shade them at either end of the day. In June it reaches them for 2.7 hours, early in the morning and late in the evening, and almost all of it with the sun less than 10° up. The south and corner apartments have 8 to 10 hours in March.

So the study's answer sharpens. The option doesn't make Level 5 worse by this measure: the two 2-room apartments it replaces already fail EN 17037's minimum, and so would the 4-room apartment. But it puts the building's largest home, for the household that will spend most time in it, on the façade with no winter sun. If the developer wants the larger apartment, the script says where to look for it: one of the south apartments, or a plan that reaches through to the south, such as a corner. Run it for any option before modelling it; it takes ten seconds.

The script is deliberately simple. It ignores the buildings round the site, which on the quay's north side are across the water; for a site among neighbours, add their massing, such as Chapter 82's context, to the triangles. And it counts geometry, not weather: possible sunlight, as the standard does, not hours of sunshine.

To see exactly what the option changes, compare the two in the Diff panel: *main*'s latest model against the branch's ([Chapter 72](72-comparing-issues-with-ifcdiff.md)). It lists one partition deleted, one space deleted and one space changed. That's what merging would do to *main*: small, and easy to check.

## Present both

For the meeting, both options side by side:

- **Plans.** On the branch, create `A LEVEL 5 PLAN` and save the SVG as `A LEVEL 5 PLAN option.svg`; switch to *main* and create it again. Put both on one study sheet, or show them in a browser.
- **In 3D.** In Bonsai Viewer, add both files to a study project: the design model, and a copy of the option model saved from the branch. Hide one, show the other.

Keep study sheets out of the issued set: number them in a series of their own, such as `SK-01`, and don't add them to the register ([Chapter 62](../part-9-documentation-at-scale/62-title-blocks-and-revisions.md)).

## Two variants in one model: groups

A branch shows one option at a time. When a sheet must show two variants side by side, such as two layouts of the market hall's stalls, keep both in the model, each in a group, and filter each drawing to one.

1. Model both layouts. Select variant A's stalls, and in *Object Information › Groups*, add a group `Option A` and assign them. Do the same for variant B.
2. Duplicate `B MARKET HALL PLAN` twice, as `B MARKET HALL OPTION A` and `B MARKET HALL OPTION B`.
3. On the *A* plan, set the **Exclude** filter to `IfcSpace + IfcFurniture, group="Option B"`, and on the *B* plan, `IfcSpace + IfcFurniture, group="Option A"`. Each plan leaves out the other option.
4. The design's own plans already exclude all furniture. If the variants include walls or other elements, exclude both groups there too: add `+ IfcElement, group="Option A" + IfcElement, group="Option B"` to their filters, until one option is chosen.

The query `IfcWall, group="Option B"` selects the elements in that group, and the filters use the same language as search ([Chapter 27](../part-4-data/27-bulk-editing.md)). When the decision is made, delete the rejected group's elements and the group, and take the filters off.

Use groups for small variants that live in the model for a few weeks. For anything bigger, the two options' elements in one model get in the way of everyone else's work, and a branch is better.

## Record the decision

The developer keeps the design: two 2-room apartments, for the mix. Record it:

1. On the branch, commit nothing more. Tag its last commit `study-level5-north-rejected` (*Tag selected revision* in the Git history), so it can be found again.
2. Switch back to *main*. Don't merge.
3. Write the decision where the project keeps them, the brief's decision log, with the date, who decided, and the tag: *2027-01-08, Level 5 north stays as two 2-room apartments (developer). Study: tag study-level5-north-rejected.*

Had the developer said yes, you'd merge the branch into *main* ([Chapter 71](71-git-and-revisions.md#branches-and-merging)), check the model ([Chapter 57](../part-8-data-that-works/57-model-quality.md)), revise the affected sheets and the register, and tell the consultants: the MVHR unit and the light fittings in 05.06 would need moving.

!!! tip "Studies that add, not replace"
    For a study that adds something without changing the design, such as a canopy over the market hall's entrance, model it in a separate file and link it ([Chapter 65](../part-9-documentation-at-scale/65-drawing-linked-models.md)). Turn the link on for the study drawings and off for everything else. Nothing in the design model changes, so there's nothing to undo.

## Check your work

| Check | Expected |
| --- | --- |
| `main` | Unchanged: 6 apartments on Level 5 |
| `option_study.py` | Option 05.05: 132.1 m², 23.9 × 5.6 m, 6 windows, all north, 14.9 % |
| `sun_hours.py` | 21 March: 0.0 h for the north apartments, as designed and with the option; 8.2 to 10.2 h for the others |
| Branch `option-level5-north` | One commit: the partition deleted, 05.05 regenerated as `4-room apartment north`, 05.06 deleted |
| Tag | `study-level5-north-rejected` on the branch |
| Decision | Recorded with its date, who decided, and the tag |

## Common problems

**The option's changes appear on main.**
: The change was committed before the branch was named: the branch starts with the *next* commit. Switch to *main*, revert the commit, and start again with the branch name typed first.

**Regenerating the space includes the corridor.**
: A wall or door between the apartment and the corridor is missing on Level 5. Check the corridor partition is there.

**The option and the design can't both be open.**
: A Git branch is one state at a time. Save a copy of the option's file outside the repository to compare side by side, and don't edit it.

**An option's elements appear on every plan.**
: They're in the model, and the design's plans don't exclude their groups. Add the groups to the plans' **Exclude** filters, as in step 4.

**The study counts a window twice, or in the wrong apartment.**
: It takes the windows in the walls within half a metre of an apartment's outline. Where a window is close to a party wall, it can land in both. Check the counts against the plan.

**The script's merged area differs from the regenerated space's.**
: The regenerated space follows the walls' faces, and may also take in a door recess or a column. A difference of under a square metre is that; more means a wall is missing around the new space.

## Next

That completes Part 10. [Part 11](../part-11-building-disciplines/index.md) turns to the consultants' own disciplines, starting with the structure.

---
shots:
- id: 101-03
  file: images/101-03-hall-revised.png
  kind: render
  size: [1200, 800]
  status: manual
  note: ARC-28-sustainability.ifc with project/visual/render/market_hall.py and look.json, 48 samples, exposure +0.3.
- id: 101-01
  file: images/101-01-concept-and-render.jpg
  kind: render
  size: [1820, 600]
  status: manual
  note: Left, the round 3 concept image (project/visual/gpt-round3); right, round 3 of the look (project/visual/render/rounds), joined side by side.
- id: 101-02
  file: images/101-02-look-rounds.jpg
  kind: render
  size: [1840, 400]
  status: manual
  note: Rounds 1 to 3 of project/visual/render/market_hall.py, from project/visual/render/rounds.
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [142 · Matching a concept to a model](../v1-5-part-18/142.md).


# 101. From concept images to matched renders: an AI-assisted design loop

--8<-- "tested-on.md"

Image models can make a convincing picture of a building that doesn't exist yet in a couple of minutes, with people, light and life in it. They're also unreliable about the design: they add storeys, move buildings and drop structure, and they don't know the brief. This chapter shows a loop that uses both the strength and the weakness. Concept images help explore and communicate the design early, and reviewing them against the brief finds gaps in the brief. Then the model, rendered in Blender, carries anything that has to be true. The worked example is the Rheinhafen Quarter's own concept images, made for this book in December 2026, and a render of the market hall from the model, matched to its concept by an agent that may change the light and materials but never the building. By the end you'll have the loop, its prompts and review checklist, and a render script with a guard that keeps the model out of the agent's reach.

## Concepts

### Images propose, the brief decides

The design brief, [`project/harbour/BRIEF.md`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/BRIEF.md), was written before any image existed, and it stays the source of truth. An image can do three things to it:

- **Show an error**, which you correct in the next prompt.
- **Suggest an idea worth adopting**, which you write into the brief, dated, so every later image and the model follow it.
- **Expose a gap or a contradiction in the brief itself**, which you resolve in the brief, often with an answer neither the image nor the brief had.

Never change the brief only to match an image you've settled for.

### Image models for mood, the model for truth

A render from the model can't put six storeys where there are five, or swap east and west, because it shows what's modelled. An image model can do both, and did. What the image model does better is everything the model leaves out: people, produce, light, life, and all of it before there's a model. So the two do different jobs, and the chapter's loop ends by handing over from one to the other.

### What the agent may touch

The second half of the loop gives an agent a render to match to a concept. It's allowed to change what a render director would: the camera, the sun, the sky, the exposure, and how materials look. It isn't allowed to change the design, so it never edits the IFC. The render script below enforces that, rather than trusting the agent to behave.

## The loop

1. **Brief.** Write the design down first: dimensions, storeys, materials, uses.
2. **Reference sketches.** Draw plans, elevations and a massing view to dimension from the brief, labelled. Image models follow a layout far better from a picture than from words.
3. **Image brief.** Purpose, shared style rules, negative guidance, a plain-language description of each building, and one prompt per view naming the sketches to attach.
4. **Generate**, with the sketches attached in the same message.
5. **Review against the brief**: for each deviation, an error, an idea or a contradiction.
6. **Decide and record** in the brief, dated.
7. **Update the sketches** to match the decisions.
8. **Repeat** until the images and the brief agree, or the image model stops improving.
9. **Model from the brief, render from the model**, and match the renders to the concepts.

The whole record of the Rheinhafen Quarter's rounds, with every prompt as first written and as revised, is in [`project/visual/CONCEPT-LOOP-GUIDE.md`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/CONCEPT-LOOP-GUIDE.md); the images of each round and their review notes are in `project/visual/gpt-round1/` to `gpt-round3/`. What follows is what it taught.

### Sketches first, and check them

[`project/visual/sketches.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/sketches.py) draws six reference sketches with matplotlib, every dimension from the brief: the site plan, Building A's south and north elevations, the warehouse's south elevation, a massing view and the KMU office. They're plain labelled line drawings, because their job is to be unambiguous. The first versions had a north arrow pointing the wrong way, overlapping labels and trees drawn in front of the building they stand behind, and an image model would have copied every one. Check the sketches as carefully as the images: errors in them propagate.

### The image brief

[`project/visual/IMAGE-BRIEF.md`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/IMAGE-BRIEF.md) starts by saying what the images are for, because that sets how strict the review is: they're illustrations for the book's part openers and cover, so they have to agree with the model. Then come style rules that apply to every prompt (late-morning light, early autumn, a few ordinary people, eye level or a believable drone height, verticals kept vertical, no legible text), a negative-guidance paragraph appended to every prompt, and a description of each building in plain words. A prompt fills in a template from the brief:

> Realistic architectural visualisation of [project, one line], seen [viewpoint: eye level / drone height, from where, looking which way]. [The main building: size, storeys, what each part of each visible façade is made of, in the order the eye meets it.] Follow the attached [sketch names] exactly for [what the sketch fixes]. [Second building, links, landscape.] [People and activity: few, small, ordinary.] [Light, season.] Calm, believable, client-presentation quality.

Every image that might pass for a render or a screenshot is captioned *Illustration — not produced from the model*.

### Reviewing the rounds

The first round (4 December) made five images: the KMU office, an aerial view, the street view, the view from the quay and the bridge from below. The KMU office was almost exact. The quay view had five storeys and a set-back top floor with balconies: a different building, regenerated. And three of the images, without being asked, wrapped Building A's glass base round its corners and added corner balconies.

That repeated "error" became the first decision: **adopt it.** The glass base now turns both south corners and returns 6 m along the ends, with an all-glass corner, and the corner balconies wrap round. It became the running example of Part 13, where [Chapter 84](../part-13-programming-bonsai/84-corner-curtain-wall.md) builds the tool Bonsai doesn't have for it. When an image model keeps doing the same "wrong" thing, consider whether it's right.

The second and third rounds (5 December) found the brief's own faults:

| Found by | The problem | Decision, recorded in the brief |
| --- | --- | --- |
| The sketches | The warehouse had no heights | Eaves +8.40, ridge +11.40, ridge east–west |
| Round 1's quay view | The rear façade had no window layout at all | Two 1.35 m windows per 8 m bay, aligned on every floor |
| Round 2's market hall | A double-height hall, which the brief, keeping the whole 1928 first floor, didn't allow | Adopt the double-height hall |
| The author, looking at that | A double-height hall leaves the bridge nowhere to land | Keep the 1928 floor in the three west bays as a café gallery the bridge lands on; demolish the rest |

The last is the loop at its best: the image was wrong about the brief, and the brief was wrong about itself. It had kept the first floor *and* added a "mezzanine café" without saying how they fitted. The image made the contradiction visible, and the answer was neither version. It's also the phasing exercise of [Chapter 46](../part-7-a-larger-project/46-phasing.md).

### Let the image model review the brief too

Before round 2, the revised image brief, the sketches and round 1's images went to the image model with a request to check the brief first. It listed the decisions now in the brief, gave a verdict per image, and caught two orientation errors in a prompt that the human review had missed: looking south from the quay, the warehouse is on the left and the plane trees on the right, and the prompt said the opposite. The sketches were right, and the model had trusted them over the words. Review in both directions.

### The review checklist

For every image, against the brief and the sketches:

1. **Storey count and heights.** The most common error. Count the floors.
2. **What's on which façade**, including round the corners.
3. **Orientation.** Looking south, east is on the left.
4. **Structure that has to exist.** Floors, stairs, the bridge's landing: could the building in the image be built?
5. **Rhythm.** Window pairs per bay, alignment floor to floor.
6. **Materials and colours.**
7. **Text.** None legible; no brands.
8. **Proportions, not just presence.** Round 3's market hall had every element the prompt asked for, and a gallery a quarter of its depth.
9. **A verdict per deviation**: error, idea or contradiction.

The same checks work as a review prompt for a language model, with the image, the brief and the sketches attached; `CONCEPT-LOOP-GUIDE.md` has it.

### When words stop working, draw; when drawing stops working, stop

After two near misses on the market hall, three interior sketches were drawn to dimension (a plan, a long section and a cross-section composed like the view), and the prompt attached them. The image model returned the same picture again. It was accepted as a mood image, with its deviations recorded: a gallery 3–4 m deep where the brief has 12 m, and the stair and lift on other sides than the sketch's. Image models plateau, and past that point more prompting costs more than it gains. That's where the loop hands over to the model.

### The licence of a generated image

The terms of image services change, so read the current ones before you publish. Two things to check. First, what the service's terms say about who owns the output and how you may use it. Second, whether anyone owns it at all. In the United States, the Copyright Office's [report on the copyrightability of AI outputs](https://www.copyright.gov/ai/) (January 2025) concludes that material generated by AI without enough human control over its expression isn't protected, and that writing the prompt isn't enough control; a larger work that includes such material, arranged and written by people, still is. Other countries differ. So this book keeps its concept images apart from its CC-licensed text, captions them as illustrations, and records where each came from. A practice showing concept images to a client should do the same, and ask its own lawyer; this book isn't legal advice.

## Rendering the model, matched to the concept

The market hall is the test, because it's where the image model got furthest from the design. [`project/visual/render/market_hall.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/render/market_hall.py) opens the model in Bonsai in a background Blender, shows only what's designed (no demolished elements, spaces or openings), applies a *look* and renders in Cycles. From the root of a working copy of the examples, keep the shared material code in `scripts/render/` and run the following command.

```
blender -b --python project/visual/render/market_hall.py -- project/harbour/ARC-28-sustainability.ifc project/visual/render/look.json market-hall.png
```

The look is a JSON file, [`look.json`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/render/look.json): the camera, the sun, the sky, the exposure, the render settings, and a Blender material for each IFC material:

```json
{
 "camera": {"location": [86.0, 7.0, 1.6], "target": [57.0, 7.0, 1.6], "lens": 20, "shift_y": 0.15},
 "sun": {"azimuth": 135, "elevation": 22, "energy": 5.0, "color": [1.0, 0.82, 0.6]},
 "sky": {"strength": 0.6},
 "exposure": 0.3,
 "materials": {
  "Glass": {"base_color": [0.9, 0.95, 0.95], "roughness": 0.0, "transmission": 1.0},
  "Screed": {"base_color": [0.58, 0.53, 0.47], "roughness": 0.3},
  "Timber": {"base_color": [0.62, 0.42, 0.24], "roughness": 0.6},
  "Brick": {"base_color": [0.42, 0.17, 0.10], "roughness": 0.85, "brick": {…}},
  "Dark steel": {"base_color": [0.035, 0.047, 0.062], "roughness": 0.4, "metallic": 0.42},
  …
 },
 "styles": {"Market hall window steel": "Dark steel", "Market hall window glass": "Glass", …},
 "unmaterialled": {"IfcWindow": "Glass", "IfcRailing": "Dark steel", "IfcStairFlight": "Steel", …}
}
```

Inspect a window before you tune the light. The steel and glass have separate [surface styles](../part-9-documentation-at-scale/61-drawing-styles-per-scale.md). `ifc_looks.py` assigns each slot its own material. The same rule keeps the glazed lift enclosure distinct from its steel frame. For a layered element the first matching material in the look wins. The hall roof shows timber from inside and the floor shows screed. `unmaterialled` supplies a fallback by class.

### The guard

The script's first and last lines are the guard:

```python
ALLOWED = {"camera", "sun", "sky", "exposure", "samples", "resolution", "materials", "unmaterialled", "styles", "note"}
look = json.load(open(LOOK, encoding="utf-8"))
if extra := set(look) - ALLOWED:
    sys.exit(f"look.json may only set {sorted(ALLOWED)}; not {sorted(extra)}")
before = sha256(MODEL)
# … load, apply the look, render …
if sha256(MODEL) != before:
    sys.exit("The model changed during the render.")
```

The agent gets one file to edit, `look.json`, and one command to run. It has no way to move a wall, and if anything in the render changed the IFC, the run fails. That's the same principle as [Chapter 88](../part-13-programming-bonsai/88-mcp-server.md)'s server, which offers an agent a few safe tools rather than Python: decide what the agent may change, and make the rest impossible rather than forbidden.

### A number to aim at

An agent tuning a look needs a measure, not just a picture. [`match.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/visual/render/match.py) compares a render with its concept in three horizontal bands (roof, walls and gallery, floor), by brightness and by warmth (red minus blue):

```python
BANDS = {"top": (0.0, 0.35), "middle": (0.35, 0.7), "bottom": (0.7, 1.0)}

def measure(path, size=(600, 400)):
    image = np.asarray(Image.open(path).convert("RGB").resize(size), dtype=float)
    result = {}
    for band, (a, b) in BANDS.items():
        part = image[int(a * size[1]):int(b * size[1])]
        r, g, bl = part[..., 0], part[..., 1], part[..., 2]
        result[band] = (float((0.2126 * r + 0.7152 * g + 0.0722 * bl).mean()), float((r - bl).mean()))
    return result
```

It measures light and colour, never geometry, because geometry isn't the look's to change.

### Three rounds in the earlier scheme

These numbers belong to the earlier pale-lined hall. The revised brief keeps exposed brick and the [original round heads](../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md#the-windows). Keep the historical comparison for diagnosing the two faults. For the new test, frame the same view, mark the spring line and reveal, and check the [centred bridge opening](../part-7-a-larger-project/46-phasing.md#what-changes-at-the-bridge) in section before changing the exposure.

The agent here was Claude, working on `look.json` and nothing else; the rounds, each look and each render, are kept in [`project/visual/render/rounds/`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/visual/render/rounds), with the reasoning in each look's `note`.

![Rounds 1 to 3 of the market hall render](images/101-02-look-rounds.jpg)

*Rounds 1, 2 and 3, from the model.*

```text
Round 1: first guess from the concept.
band                brightness                warmth
          concept render  diff  concept render  diff
top          93     57    -36      68     20    -48
middle      103     82    -21      52     11    -41
bottom      128    101    -27      48      3    -45
```

Darker by 21–36 and cooler by 41–48 everywhere. Round 2 raised the exposure and the sky, warmed and lowered the sun, warmed the timber deck, and made the guard rail frameless glass, which is what the model's railing type is:

```text
top          93    115    +22      68     42    -26
middle      103    140    +37      52     23    -29
bottom      128    161    +32      48      7    -40
```

Too far. Round 3 brought the exposure back and warmed the polished floor:

```text
top          93     97     +4      68     41    -27
middle      103    124    +22      52     24    -28
bottom      128    142    +13      48     13    -35
```

The agent stopped here. The earlier design covered the brick with 80 mm of pale calcium silicate. Changing the colour of that lining would have made the numbers look better and concealed the design decision. **Check the wall section before you adjust the material.**

![The concept image and the matched render](images/101-01-concept-and-render.jpg)

*Left, the original illustration. Right, the third Cycles render of the earlier ARC-28 with the lining and rectangular heads.*

Read the two images from the gallery down. The model settled the gallery depth at 12 m and put the stair on the north side and the lift on the south. The difference at the windows called for a decision. The revised [1928 survey](../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md#the-windows) now records round brick arches from the outset.

### What the render found in the model

The first render of that earlier scheme came out black. The window holes stopped at the brick, leaving unbroken boards across the glass. The team cut the lining at every opening. In the current model the brick itself forms the inside face. Trace the curved reveal from frame to room.

The next two renders showed a replacement window in the bridge doorway. Removing it changed the [cost plan](../part-12-construction-and-operation/78-5d-costs-and-programme.md), the [tender check](../part-15-running-bim-in-a-practice/98-bim-execution-plan.md) and the [carbon calculation](../part-12-construction-and-operation/81-sustainability-energy-carbon.md). The count alone cannot tell you which window is missing. Stand on the bridge and check the portal from both directions.

### Repeat the test with exposed brick

![ARC-28 looking west. The upper and lower arches have full round heads, the glazed lift is on the left, the steel stair and rails on the right. The gallery door is clear.](images/101-03-hall-revised.png){ width="840" }

*Revised ARC-28, 48 samples at 1200 × 800. Use daylight for this test. The four interior lamps in [Chapter 109](../part-17-detailing-for-visualisation/109-rendering-the-finished-projects.md) belong to a later view of the federated model.*

Run the same comparison against the round 3 concept. Use the same camera, exposure and image bands as before.

```console
python project/visual/render/match.py project/visual/gpt-round3/harbour-market-hall.png market-hall.png
```

| Band | Brightness difference | Warmth difference |
| --- | ---: | ---: |
| Roof | −18 | −19 |
| Walls and gallery | −24 | −7 |
| Floor | −17 | −21 |

The middle band is now much closer in warmth, yet it is darker than the illustration. Look at how much of the bare floor the stalls will cover before proposing another lighting pass. A colour reading cannot tell you whether the steel bars continue into each arch or whether the handrail reaches the landing. Check those in the image and in section.

## Props: what goes in the model and what doesn't

The concept is full of things the model doesn't have: stalls, produce, people, pendant lights, plants. A matched render needs them, or it looks like an empty model beside a lived-in picture. The rule:

| Prop | In the IFC? | Why |
| --- | --- | --- |
| Market stalls, café tables and chairs, counters | Yes, as `IfcFurniture` with a type | They're design: scheduled, counted and placed by the architect |
| Trees on the quay | Yes, as `IfcGeographicElement` with simple geometry | Their positions are design decisions |
| People, produce, crates, bicycles, clutter | No | Render dressing, in a separate Blender collection, never exported |

Where a prop is a design decision, the IFC holds a simple stand-in and the render swaps in a detailed mesh at its placement, so moving the stall in Bonsai moves the rendered stall. Props come from Blender's asset libraries, CC0 libraries such as Poly Haven, or marketplaces with per-asset licences; record each one's licence and credit before it goes into anything published, and prefer glTF for imports. Some are faster to build: a fruit stall is a few bevelled cubes with instanced spheres for the fruit, and Geometry Nodes scatters fruit, leaves or people from a seed. The dressing obeys the same guard as the look: it may add things around the design, never move it.

## Common problems

**The render is black.**
: Light can't get in. Check that the windows cut everything in front of them, including linings and coverings, and that the glass doesn't cast shadows: Cycles traces no caustics, so a refractive pane blocks the sun completely. `market_hall.py` turns off shadow casting for transmissive materials.

**The look keeps trying to fix a difference that won't go.**
: Read the difference before chasing it. If it's a material the design specifies (the lining in the earlier scheme, the exposed brick now), it isn't the look's to change. Record it as a finding.

**The image model repeats the same picture.**
: It has plateaued. Accept the mood image with its deviations recorded, or draw a sketch of exactly what you want; more words rarely help.

**A prompt and a sketch disagree about left and right.**
: The model usually follows the sketch. Fix the prompt, and say which way the viewer is looking.

## Checkpoint

Keep `market-hall.png`, the look you used and the comparison table with the model revision. Look through the glazing on the left. You should see the car at floor level, with the gallery landing closed above it. Check the exposed reveals, 35 replacement windows, matching steel and glass entrance pairs facing the street and quay, open bridge portal, glazed lift, steel stair and gallery guard. Keep the earlier three rounds in `project/visual/render/rounds/` as a separate record.

## Next

[Part 16](../part-16-process-piping/index.md) leaves buildings for a plant: [Chapter 102](../part-16-process-piping/102-gas-plant-brief.md) sets up a small gas processing plant from its brief.

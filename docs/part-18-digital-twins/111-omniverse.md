---
shots:
- id: 111-01
  file: images/111-01-plant-1200-and-1445.jpg
  kind: render
  size: [1930, 540]
  status: manual
  note: scripts/twin/omniverse_capture.py in the Kit App Template's USD Composer, MBR-twin-1200.usda (left) and MBR-twin-1445.usda (right), camera 01-plant-from-the-south-west, joined side by side
- id: 111-02
  file: images/111-02-compression-1445.jpg
  kind: render
  size: [1920, 1080]
  status: manual
  note: scripts/twin/omniverse_capture.py, MBR-twin-1445.usda, camera 02-compression-and-the-rack
- id: 111-03
  file: images/111-03-slug-catcher-1200.jpg
  kind: render
  size: [1920, 1080]
  status: manual
  note: scripts/twin/omniverse_capture.py, MBR-twin-1200.usda, camera 06-slug-catcher-relief
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [158 · Reviewing a stage in NVIDIA Omniverse](../v1-5-part-19/158.md).


# 111. The twin in NVIDIA Omniverse

--8<-- "tested-on.md"

NVIDIA Omniverse is a platform for building applications on OpenUSD: viewers, editors, simulators and twins, with NVIDIA's RTX renderer. It reads USD natively, so Chapter 110's files open in it as they are, with every prim's IFC data in its property panel, and its Python can drive the stage like any other USD tool. This chapter builds USD Composer, Omniverse's scene editor, from NVIDIA's template, opens the gas plant's twin in it at two moments of its day, and captures the views from a script.

By the end you'll have USD Composer built on your machine, a script that opens a twin's stage and captures its views without a window, and the two moments side by side.

## Concepts

### Omniverse is built, not installed

Omniverse used to have a launcher that installed its apps. NVIDIA retired it, and the apps are now templates you build with the Kit SDK: the [Kit App Template](https://github.com/NVIDIA-Omniverse/kit-app-template) repository has USD Composer, USD Explorer, USD Viewer and a bare editor among them. Building one makes an app of your own, named as you choose, from NVIDIA's extensions. That's more steps than an installer, and it's the point: a twin is usually an app of its own, with its owner's extensions for its own data, and the template is where it starts.

### Kit runs without a window

A Kit app is extensions loaded by the Kit kernel, and it can run without a window: `--no-window` with `--exec` runs a Python script inside it, with the full stage, the renderer and the viewport's capture, and no interface. That's how the book captures its figures, the way it runs Bonsai in a background Blender.

## Build USD Composer

You need Git, Git LFS, an RTX card and several gigabytes free. From a command prompt:

```bat
git clone https://github.com/NVIDIA-Omniverse/kit-app-template.git
cd kit-app-template
repo.bat template new
```

`template new` asks which template, its name and version, and whether to add layers such as streaming: choose **USD Composer**, a name such as `bonsai_book.usd_composer`, and no layers. The first time, it asks you to accept NVIDIA's licence terms. For a script or CI, it can record the answers with `--generate-playback` and replay them with `repo.bat template replay`; the book's are in a ten-line TOML file. Then build:

```bat
repo.bat build
```

The build downloads the Kit kernel and every extension the app uses, a few gigabytes, the first time, and takes about nine minutes on a fast connection. It ends with `BUILD (RELEASE) SUCCEEDED`, and the app is a batch file in `_build\windows-x86_64\release\`.

```bat
_build\windows-x86_64\release\bonsai_book.usd_composer.kit.bat
```

Open `MBR-twin-1445.usda` with **File › Open**. The plant loads in the model layer's look, with the state layer over it; select a transmitter, and its `ifc:` and `twin:` attributes are in the **Property** panel, its reading among them.

## Capture the views from a script

[`scripts/twin/omniverse_capture.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/scripts/twin/omniverse_capture.py) opens a stage, waits for it to load and for RTX to be ready, and for each camera it's given, makes it the viewport's camera, lets the renderer settle, and writes a PNG:

```bat
bonsai_book.usd_composer.kit.bat --no-window --exec "omniverse_capture.py MBR-twin-1445.usda ov\1445 01-plant-from-the-south-west 02-compression-and-the-rack 06-slug-catcher-relief"
```

The first run takes a few minutes, compiling shaders; after that, about two. Two details took a test each to find. Kit draws a gizmo for every camera in the stage, sized for a stage in centimetres; this one's in metres, so they're a hundred times too big, and the first capture was the inside of one. The script hides the cameras it isn't looking through, in the stage's session layer, which is never saved. And a windowless Kit can stay running after it's asked to quit, so the script leaves once its captures are written.

## The two moments

At noon, before the trip, and at 14:45, three quarters of an hour into it: the state layer colours the five readings outside their normal band amber, and the lines and vessel they measure with them.

![The gas plant from the south-west in USD Composer at 12:00 (left), every measured line and vessel green, and at 14:45 (right), with the inlet separator V-103, the compressor suction header and the export lines amber](images/111-01-plant-1200-and-1445.jpg)

Closer, at 14:45: the suction header to the compressors, `300-PG-1010-C1-N`, and the inlet separator `V-103`, whose condensate level is rising while compressor B is down:

![The compression area at 14:45: the suction header and the inlet separator amber, the rest of the plant in its look](images/111-02-compression-1445.jpg)

And the slug catcher at noon, its level and inlet green, its new relief line in the flare's red:

![The slug catcher V-102 at 12:00 in USD Composer, green, with RTX shadows from the rack](images/111-03-slug-catcher-1200.jpg)

Nothing in the model layer changed between the two: only the few kilobytes of state over it.

## From pictures to a twin

The captures are two still moments. A running twin replaces `readings.csv` with a live feed and writes the state continuously: an extension of the app that subscribes to the plant's historian, over OPC UA or MQTT, and updates the state layer's attributes and bindings as readings arrive, in the session layer or a live layer, never the model's. The joins are the ones Chapter 110 built: tag to prim by `ifc:tag`, prim to line by `ifc:pset:MBR_Line:LineNumber`, and everything back to the IFC by `ifc:globalId`, checked against the model issue the layer was made from. The prim path belongs to one export. A device that has been replaced has a new GlobalId: resolve it through the approved replacement history, as [Chapter 80](../part-12-construction-and-operation/80-handover-brick-digital-twins.md) does for the diffusers, and treat an identical name as a reason to look, not a match. That extension is your own code; the template's extension templates are where it starts, and the book's scripts show every join it needs.

## Check your results

| Check | Expected |
| --- | --- |
| `repo.bat build` | `BUILD (RELEASE) SUCCEEDED` |
| A transmitter's prim in USD Composer | Its `ifc:` attributes and the moment's `twin:value`, `twin:unit` and `twin:status` |
| The capture's log | `TWIN: captured` once per camera |
| The 12:00 and 14:45 captures | The same plant, with the 14:45 lines and vessel amber |

## Common problems

**The sky renders black.**
: Blender exports its world as a dome light too, textured with a flat grey EXR, beside the sky dome the export adds; with two domes, Omniverse can pick the textured one, a fifth of a nit. `usd_export.py` deactivates every dome but `Sky`.

**`template new` stops at a prompt in a script.**
: It's interactive. Record a run with `--generate-playback` and use `template replay`, after accepting the licence once.

**The capture shows a huge grey object.**
: Another camera's gizmo, sized for centimetres. Hide the other cameras in the session layer.

**Kit doesn't quit after the captures.**
: A windowless Kit can linger after `post_quit`. Leave the process once the files are written.

**The stage is dark, or overexposed.**
: The light intensities came from Blender. Set them in the USD, as Chapter 110's export does, or adjust the app's exposure.

## Checkpoint

No model changes. New: `scripts/twin/omniverse_capture.py`.

## Next

[Chapter 112](112-unreal-engine.md) opens the same twin in Unreal Engine.

---
shots:
- id: 112-01
  file: images/112-01-plant-1200-and-1445.jpg
  kind: render
  size: [1930, 540]
  status: manual
  note: scripts/twin/unreal_capture.py in Unreal Engine 5.8, MBR-twin-1200.usda (left) and MBR-twin-1445.usda (right), view 01-plant-from-the-south-west, joined side by side
- id: 112-02
  file: images/112-02-compression-1445.jpg
  kind: render
  size: [1920, 1080]
  status: manual
  note: scripts/twin/unreal_capture.py, MBR-twin-1445.usda, view 02-compression-and-the-rack
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [159 · Reviewing the same state in Unreal Engine](../v1-5-part-19/159.md).


# 112. The twin in Unreal Engine

--8<-- "tested-on.md"

Unreal Engine is where many twins are built when the twin is something people walk through: operator training, a control room's 3D view, a site visit before the site exists. It reads USD through its USD Importer plugin, either importing it into Unreal assets or keeping it live as a USD stage in the level. This chapter opens Chapter 110's twin the second way, captures the same views and moments as Chapter 111, and sets out what each platform is good at.

By the end you'll have a small Unreal project that opens any of the twin's moments from a script, and the two platforms' pictures to compare.

## Concepts

### Keep the stage live, don't import it

Unreal can import a USD file: every mesh becomes a static mesh asset, every material a material asset, and the link to the USD is gone. For a twin that's the wrong way round. A **USD Stage Actor** instead keeps the stage as USD, and makes the level's actors and components from it as it loads, so a change to the stage, a new state layer, shows the next time it loads. The prims' `ifc:` and `twin:` attributes stay in the stage, where Unreal's USD Python can read them.

### Units and hands

USD's stage is in metres, Z up, right-handed; Unreal works in centimetres, Z up, left-handed. The Stage Actor converts the geometry, so the plant lands in the right place at the right size. Anything placed by a script has to do the same: multiply by 100, and change the sign of y.

## The project

A twin project needs very little: the [`BonsaiTwin.uproject`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/gasplant/twin/unreal/BonsaiTwin.uproject) file, with three plugins enabled (USD Importer, Python Editor Script Plugin, Editor Scripting Utilities), and a `Config/DefaultEngine.ini` whose startup script line points at your copy of the capture script. That line, as supplied, is the author's path; change it to yours before you open the project:

```ini
[/Script/PythonScriptPlugin.PythonScriptPluginSettings]
+StartupScripts=D:/twin/unreal_capture.py
```

Open it with Unreal Engine 5.8, and it creates the rest the first time. Keep the twin's files in a writable folder of their own, `D:/twin` here: the stage, its layers and `textures/` from `project/gasplant/twin/usd/`, the views file, and the capture script.

## Capture the views from a script

[`scripts/twin/unreal_capture.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/scripts/twin/unreal_capture.py) opens an empty level, spawns a USD Stage Actor on the twin's stage, waits for it to load, and for each view takes a 1920 × 1080 high-resolution screenshot:

In a Windows Command Prompt (not PowerShell: `set` works differently there), in the folder with `BonsaiTwin.uproject`:

```bat
set TWIN_STAGE=D:/twin/MBR-twin-1445.usda
set TWIN_OUT=D:/twin/ue/run-1/1445
set TWIN_TIME=2027-06-01T14:45:00
set TWIN_VIEWS=D:/twin/views-C01.json
set TWIN_CAMERAS=01-plant-from-the-south-west,02-compression-and-the-rack,06-slug-catcher-relief
UnrealEditor.exe BonsaiTwin.uproject -nosplash -RenderOffscreen
```

The views file is the gas plant's, `project/gasplant/deliverables/C01/views-C01.json` (the Rheinhafen Quarter has one of the same name). Give each run and each moment a folder of its own: the images are named by camera, so a second run into the same folder would replace the first's evidence.

The `set` lines are also in [`scripts/twin/capture-1445.bat`](https://github.com/chadjosewski/bonsai-book-development/blob/main/scripts/twin/capture-1445.bat), to copy from rather than this page: the camera list is one line, and split across two it asks for different cameras.

The editor starts, runs the script, writes the screenshots and quits: about a minute a moment, after the first time. Before it captures anything, it checks what it was asked to do, and refuses with `TWIN: FAILED, nothing captured` if any of the five variables is missing, if a camera is named twice, if the output folder already has files in it, or if the stage's state layer holds a different moment from `TWIN_TIME`. `twin_state.py` writes the moment into the layer, so a noon stage can't be captured and labelled 14:45.

The script doesn't take a request for a result. After each screenshot it waits, up to 600 editor ticks, for the file. It then checks the file was written by this run, has stopped growing, and decodes all the way through as a 1920 × 1080 PNG: every chunk's checksum, and the image data inflated to the size its header gives. Only then does it log `TWIN: captured`. A file with a valid PNG header and nothing after it, which the first version of this check accepted, fails here. A camera that isn't in the views file, or an image that doesn't pass, is logged as `TWIN: FAILED` with the reason, and the queue goes on. At the end it writes `manifest.json` beside the images: the stage, its moment and its SHA-256, the views file and its SHA-256, and for each camera its file, the check and the SHA-256 of the bytes that were decoded. `"complete"` is true only if every camera asked for has a decoded image. It logs `TWIN: 3 of 3 captured and checked`.

A decoded image is still only an image: it can be the right size and show a white sky or the wrong view. So look at each one against the table in [Check your results](#check-your-results), and keep the manifest with the images. The decoding check was tested on files outside Unreal (a whole PNG, its first 24 bytes, an empty file, a corrupted one, an old one and a small one); this revision of the script hasn't yet been run in Unreal by the author. If the log, the manifest and the folder disagree, keep all three as evidence and treat the run as inconclusive until the difference is explained. Try it once with a camera name misspelt, and once with `TWIN_TIME` set to the other moment. Six things in it each took a failed run to find:

- **The script is a startup script.** The project's `DefaultEngine.ini` names it in `[/Script/PythonScriptPlugin.PythonScriptPluginSettings]`, and it reads the stage and views from environment variables. `-ExecutePythonScript` would run it too, but Unreal 5.8 then quits the editor as soon as the script returns, before the stage has loaded. Opened by hand, with no `TWIN_STAGE` set, the script does nothing.
- **Forward slashes in paths.** Unreal's command line reads `\t` in `D:\twin` as a tab.
- **The cameras come from the views file.** The Stage Actor doesn't make the stage's USD cameras into actors you can screenshot through, so the script makes a CineCameraActor for each view from the views file the renders used, converting metres to centimetres and right hand to left, with the same lens and a 36 mm sensor.
- **A fixed exposure.** Chapter 110 gave the stage a daylight sun and sky in physical units. Unreal's auto exposure, left to itself, rendered white; the script adds an unbound post-process volume with manual exposure, so every moment is exposed the same way and two moments can be compared.
- **A layer of Unreal's own for the sky.** The stage's sky dome is 700 nits, which is what Omniverse needs. The USD Importer makes a dome light into a sky light and takes the 700 as the sky light's intensity, a multiplier that's about 1 in daylight, and every view comes out white. The script writes a small layer beside the stage, `MBR-twin-1445.unreal.usda`, which sublayers the stage and turns the dome down to 0.2, and opens that instead. The stage and the model aren't touched, and Omniverse never sees the layer. The sublayer's path has to be relative (`./MBR-twin-1445.usda`): with an absolute Windows path the Stage Actor opened nothing and every view was black.
- **The landscape goes down a metre.** The empty level is Unreal's open-world template, whose landscape surface is at z 0, the plane of the plant's pad. Two surfaces in one plane fight in the depth buffer, *z-fighting*, and the first captures showed the pad and roads in camouflage patches. The script moves the landscape 1 m down; it still reaches the horizon. The pad itself sits 10 mm below the roads and footings in the USD, for the same reason ([Chapter 110](110-usd-and-the-state-layer.md#export-the-model-to-usd)).

## The two moments

The same views as Chapter 111, at the same moments, from the same stage:

![The gas plant in Unreal Engine 5.8 at 12:00 (left) and 14:45 (right): the same state layers as in Omniverse, the inlet separator and the suction and export lines amber at 14:45](images/112-01-plant-1200-and-1445.jpg)

![The compression area at 14:45 in Unreal: the suction header and the inlet separator amber](images/112-02-compression-1445.jpg)

The state is the same, because it's the same few kilobytes of USD over the same model. The pictures differ where the platforms do. The sky and the distant landscape come from the level the editor opened, not from the plant: the open-world template's checkered ground, which a real twin would replace with the site's terrain.

## Omniverse or Unreal

Both read the same twin, so the choice is about what the twin is for:

| | NVIDIA Omniverse | Unreal Engine |
| --- | --- | --- |
| Native format | OpenUSD: the stage is the scene | Its own; USD through the USD Importer, live or imported |
| The `ifc:` data | On every prim, in the Property panel and to Python | In the stage, to Unreal's USD Python; not in Unreal's own details panels |
| A live state layer | Edited in place, in the session layer or a live layer | Shows when the stage reloads |
| Strengths | Physically based rendering, simulation (physics, sensors), many users on one stage | Real-time experiences: walk-throughs, training, game-engine interaction, VR, wide deployment |
| Building an app | Kit extensions, in Python or C++, from NVIDIA's templates | Blueprints and C++; Python in the editor |

For an engineering twin that's mostly about data and state, Omniverse keeps the USD as it is and keeps the joins visible. For one that people will use in real time, Unreal is the established engine. Either way, the twin starts from the same place: an IFC model with stable identities, exported to USD with them, and a state layer over it that's never confused with the model.

## Check your results

| Check | Expected |
| --- | --- |
| The editor's log | The script's own line `TWIN: stage …, 3 cameras`, then `TWIN: captured …` once per view and `TWIN: 3 of 3 captured and checked`. Unreal's own lines about the stage loading vary by version |
| `manifest.json` | `"complete": true`, the moment `2027-06-01T14:45:00`, the stage's and views file's SHA-256, three images, each `"ok": true` with its SHA-256 |
| A run with `TWIN_TIME=2027-06-01T12:00:00` on the 14:45 stage | `TWIN: FAILED, nothing captured: the stage holds 2027-06-01T14:45:00…` |
| The screenshots | The plant in the views' framing, at 12:00 all green, at 14:45 with the separator and lines amber |
| `MBR-C01.usdc` | Unchanged: Unreal only reads the stage |

## Common problems

**The editor quits as soon as the script has run.**
: It was run with `-ExecutePythonScript`. Make it a startup script of the project instead.

**`Failed to open USD stage 'D:/BonsaiCapture'`.**
: Backslashes in the path were read as escapes. Use forward slashes.

**`no camera` for every view.**
: The stage's cameras aren't actors. Make the cameras from the views file.

**Everything is white.**
: Auto exposure can't reach the stage's physical daylight: fix the exposure with a post-process volume. If it's still white, the sky dome came in as a sky light at its nits: turn it down in a layer over the stage.

**Everything is black.**
: The Stage Actor opened nothing. A layer of your own over the stage must name the stage by a relative path.

**The ground is in patches.**
: Two surfaces share a plane: the level's landscape and the pad, or the pad and the roads. Move one of them.

## Checkpoint

No model changes. New: `scripts/twin/unreal_capture.py`; `project/gasplant/twin/unreal/` with `BonsaiTwin.uproject` and `Config/DefaultEngine.ini`.

## Next

That's the end of the book's projects. Both went from a brief to a construction issue, were drawn and rendered, and were exported to USD with their IFC identity. They weren't handed over the same way: the Rheinhafen Quarter's ventilation got a Brick model and a week of building management data at handover ([Chapter 80](../part-12-construction-and-operation/80-handover-brick-digital-twins.md)), and the gas plant got the instrument replay and the two-engine comparison of Chapters 110 to 112. The [reference](../reference/index.md) is the place to look things up from here.

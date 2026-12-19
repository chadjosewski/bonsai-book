# How to read this book

## Three projects, and where their files are

The book follows three reference projects, one per tier:

| Tier | Project | Where its brief is |
| --- | --- | --- |
| Foundations | The KMU office: a small, three-storey, mixed-use building in one model | [Part 2](../part-2-project-setup/index.md#the-reference-building) |
| Intermediate | The Rheinhafen Quarter: two buildings and a market hall, in six models from five firms | [Chapter 43](../part-7-a-larger-project/43-rheinhafen-quarter-brief.md) |
| Advanced | The Rheinhafen Quarter carried into construction and operation, and the Moorbrück gas plant | [Part 16](../part-16-process-piping/index.md) |

Each chapter that changes a model ends with a **checkpoint**, an IFC file saved at that point. You can download a checkpoint and start a chapter without doing the earlier ones: an Intermediate or Advanced chapter that works on a model names the file it starts from near its start (some start from a script, data or a scene instead, and a chapter about concepts needs no file), and the [model history](../appendices/model-history.md) lists every Rheinhafen Quarter checkpoint in build order. All the files are in the [example files repository](https://github.com/chadjosewski/bonsai-book-v2-examples), `project/kmu`, `project/harbour*` and `project/gasplant`, with a `MANIFEST.json` that names the book build each file belongs to and its SHA-256 checksum; the first edition's `project/` folder is for the first edition only.

The building is deliberately generic. It uses metric units, with imperial values in brackets where it matters. It isn't tied to any one country's codes. Where a step depends on local practice, such as concrete grades, brick sizes or classification systems, the book says so and shows how to swap in your own.

## Working with an AI partner

Try giving a colleague or an AI assistant a finding from your model. “There are five doors in this house.” What would they need to know before ordering them? [Try the count yourself](../part-1-foundations/07-exploring-a-model/index.md#which-doors-did-you-count).

You can work through the book with the supplied alternatives and a pencil. If you use an assistant, share only what the project allows. A sketch or two measurements may be enough. Ask what could disprove its suggestion, then check the drawing or reopen the model. Someone who has seen only your sketch can suggest what to look for. To report a finding from an IFC, identify the file, revision, selection and result.

Keep the decision and the evidence beside the drawing. Agreeing to discuss a change gives nobody permission to edit the project.

## Conventions

| You'll see | It means |
| --- | --- |
| **Open IFC Project** | A button, menu item or field label, exactly as it appears on screen |
| *Properties › Object Information › Attributes* | A path through panels, from the outside in |
| ++ctrl+s++ | A key or key combination |
| ++middle-button++ | The middle mouse button, usually the scroll wheel |
| `IfcWall`, `Pset_WallCommon` | IFC names. Type them exactly, including capitals |

Blender's hotkeys depend on where the mouse pointer is. A key pressed over the 3D Viewport does something different from the same key pressed over the Outliner. Unless a step says otherwise, **hotkeys assume the pointer is over the 3D Viewport.**

## Admonitions

!!! tip
    A faster or better way to do something.

!!! warning
    Something that can damage your model or lose work.

!!! note "Why it works this way"
    Background on IFC or Bonsai design. Safe to skip on a first read.

## The "Tested on" banner

The banner identifies the software and the date of the last full check. Read the notes in the chapter for the scope of each check. A supplied model can demonstrate a result even when nobody has repeated the steps by hand on your platform. Check the build in the examples manifest against the edition you're following before comparing results. [This edition](edition.md) lists what has changed.

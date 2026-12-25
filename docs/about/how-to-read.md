# How to read this book

## Start from a task

Use the [command and symptom index](../v1-5-part-01/008.md#find-a-command-by-the-problem-it-solves) for a specific fault or the [five-minute entries](../v1-5-part-01/008.md#five-minutes-to-enter-a-specialist-part) to join a later project. The [drawing atlas](../appendices/teaching-plates.md) collects the working sections, plans and legends. Keep study downloads separate from the numbered project checkpoints.

## Three projects, and where their files are

Three projects carry the exercises across the volumes.

| Tier | Project | Where its brief is |
| --- | --- | --- |
| Foundations | The KMU office: a small, three-storey, mixed-use building in one model | [Part 2](../v1-5-part-02/index.md#the-reference-building) |
| Intermediate | The Rheinhafen Quarter: two buildings and a market hall, in six models from five firms | [Chapter 52](../v1-5-part-07/052.md) |
| Advanced | The Rheinhafen Quarter carried into construction and operation, and the Moorbrück gas plant | [Part 16](../v1-5-part-16/index.md) |

**Starting mid-book.** Use the [workshop manifest](../downloads/workshops/MANIFEST.json) and the 19 chapter packs in `downloads/workshops/` alongside these PDFs. Choose the filename ending in the build code on the copyright page. If you have only the PDF, open the corresponding chapter in the same preview and download its pack. Compare the file’s SHA-256 with the complete value in the manifest before extracting. In PowerShell use `Get-FileHash` with the path. On macOS or Linux use `shasum -a 256` with that path. Keep the original ZIP untouched. The rendering kit travels separately.

Log scripted results, author walkthroughs, unassisted reader reproduction and external recipient acceptance separately. Record the date, platform, versions, input digest, first divergence, help, output, failed test and recovery in `replay.csv`. Retest on a fresh copy. A hint leaves a reader trial pending. In Chapter 98 operator checks cover only the operations indicated there.

A **checkpoint** is a model saved at a named stage. Several lessons may use the same checkpoint. You can download a checkpoint and start a chapter without doing the earlier ones: an Intermediate or Advanced chapter that works on a model names the file it starts from near its start (some start from a script, data or a scene instead, and a chapter about concepts needs no file), and the [model history](../appendices/model-history.md) lists every Rheinhafen Quarter checkpoint in build order. All the files are in the [example files repository](https://github.com/chadjosewski/bonsai-book-development), `project/kmu`, `project/harbour*` and `project/gasplant`, with a `MANIFEST.json` that names the book build each file belongs to and its SHA-256 checksum; the first edition's `project/` folder is for the first edition only.

The building is deliberately generic. It uses metric units, with imperial values in brackets where it matters. It isn't tied to any one country's codes. Where a step depends on local practice, such as concrete grades, brick sizes or classification systems, the book says so and shows how to swap in your own.

## Read a procedure

Identify the starting file, revision, active tool, mode and container. Record the action, the result to look for and where you saved it. Close the copy and check the result in a fresh session. If it differs, return to the last verified input before repeating the step. A supplied checkpoint lets you compare work. Keep your own result under a separate name.

## Project and drawing key

KMU uses numbered checkpoints. The Quarter uses ARC, STR, MEC, PLU and ELE for discipline models. Its drawing numbers identify sheets within a set, and grid north differs from map north. Moorbrück uses equipment tags, line numbers and isometrics. Check the north arrow and issue on the sheet you actually opened.

Start in [the Quarter register](../appendices/drawing-sets.md), [the plant register](../appendices/drawing-sets-gas-plant.md) or [the teaching plates](../appendices/teaching-plates.md). Use the plate numbers as exercise references only.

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

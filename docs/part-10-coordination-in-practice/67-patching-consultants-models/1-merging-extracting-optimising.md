---
shots:
- id: 67-02
  file: ../images/67-02-validation-before-after.png
  kind: ui
  status: manual
- id: 67-03
  file: ../images/67-03-patch-merge.png
  kind: ui
  size: [1300, 328]
  status: recipe
  checkpoint: 58-validated
  crop: [2545, 370, 3835, 696]
  teardown: C.restore_panels()
  setup: |
    import os
    root = C._project_dir()
    props = bpy.context.scene.BIMPatchProperties
    props.ifc_patch_recipes = "MergeProjects"
    bpy.ops.bim.update_ifc_patch_arguments(recipe="MergeProjects")
    props.ifc_patch_input = os.path.join(root, "58-validated.ifc")
    props.ifc_patch_output = os.path.join(root, "patches", "kmu-merged.ifc")
    argument = [a for a in props.ifc_patch_args_attr if a.name == "Filepaths"][0]
    argument.filepath_value.single_file = os.path.join(root, "disciplines", "kmu-mep.ifc")
    C.restore_panels()
    C.open_panels(["BIM_PT_patch"], {"BIM_PT_patch"})
    C.tab("QUALITY")
    C.properties_width(1300)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [82 · Merging, extracting and optimising IFC](../../v1-5-part-10/082.md).

# 67.1 Merging, extracting and optimising

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

!!! note "On the KMU building"
    This sub-chapter is carried over from the first edition and still works on the Foundations tier's KMU building and its services model. The files are in the example files' `project/kmu` folder:

    | File | What it is | Validation with rules |
    | --- | --- | --- |
    | `validation/42-validation-exercise.ifc` | The planted fixture: Chapter 42's model with two faults added on purpose by `validation/make_exercise.py` | 25 issues |
    | `42-render.ifc` | Chapter 42's model as the book builds it, already clean: the control | 0 issues |
    | `58-validated.ifc` | The published answer: the exercise repaired | 0 issues |
    | `disciplines/kmu-mep.ifc` | The services consultant's model. It was started from the architect's file, so it shares the project's, the site's, the building's and two storeys' GlobalIds with all three files above | 0 issues |

    **Before you open the exercise**, copy it up one folder, into `project/kmu` beside `42-render.ifc`, and open the copy. The model links `disciplines/kmu-mep.ifc` by a path relative to its own folder, and `validation/` has no `disciplines/` folder of its own. Keep the original in `validation/` untouched, to compare with.

    The exercise, the control and the answer all come from one build, with the same GlobalIds. Repairing the exercise yourself and starting from the supplied `58-validated.ifc` lead to the same results later in this chapter: both routes were run, and gave the same errors. If you validate your own Chapter 42 file and get no issues, that's the clean branch: your model never had these faults, and there's nothing to repair. Use the exercise to practise the repair.

Sometimes you need to change a whole IFC file rather than elements in it: split part of it out for a subcontractor, combine models into one deliverable, shrink a bloated file, or fix a systematic fault in a model someone sent you. IfcOpenShell's **IfcPatch** does these jobs with *recipes*, and Bonsai runs them from a panel. In this chapter you'll validate and clean the reference model, extract its ground floor, merge it with the services model, see why that merge needs care, and optimise the result.

## Concepts

A recipe takes an input IFC and some arguments, and writes an output IFC. It's a batch job: there's no undo inside it, but the input file is never touched unless you overwrite it yourself. Some of the recipes at this version:

| Recipe | Does | Typical use |
| --- | --- | --- |
| **ExtractElements** | Copies the elements matching a query, with everything they need, into a new file | A package for one trade; a lighter model for review |
| **MergeProjects** | Combines several models into one project | A single file for a viewer, an authority or an archive |
| **SplitByBuildingStorey** | One file per storey | Very large buildings |
| **Optimise** | Removes duplicate geometry, styles and other repeated data | Files that have grown through editing |
| **OffsetObjectPlacements**, **SetFalseOrigin**, **ResetAbsoluteCoordinates** | Move a model's coordinates | Models delivered in the wrong place, or with huge coordinates |
| **MergeDuplicateTypes**, **MergeStyles** | Clean up duplicated types and styles | Models from other software |
| **PurgeData** | Removes properties, materials, types and classifications, leaving mainly geometry. It doesn't remove everything: see the warning below | A lighter copy for viewing. Not, on its own, a way to make a model safe to share |
| **Migrate** | Convert between IFC versions | Delivering IFC2X3 ([Chapter 41](../../part-6-model-to-site/41-interoperability/index.md)) |
| **Fix…** recipes | Repair known faults from specific software | Revit and Archicad exports |

!!! danger "PurgeData doesn't make a model confidential"
    Run on the reference model, PurgeData removed the property sets and materials but kept the people and organisations, the owner history, the map coordinates, the GlobalIds, all 13 cost items and the 11 construction tasks, and the author and organisation in the file header. If you're sharing a model to keep information back, treat PurgeData as a first pass on a copy. Then open the output and check the header, the stakeholders, the georeferencing, the cost and work schedules and any remaining text before you send it, and validate it.

The full list, with each recipe's arguments, is in the recipe dropdown and the [IfcPatch documentation](https://docs.ifcopenshell.org/ifcpatch.html).

## Check your own model first

Before you send a model anywhere, or combine it with others, make sure it's valid. Open your copy of the exercise, `project/kmu/42-validation-exercise.ifc`, the model with the faults in it (see the note above).

1. Open **Quality and Coordination › Quality Control › Debug** and click the tick icon (**Validate IFC File**).
2. Bonsai checks the model open in Bonsai against the IFC schema and its rules, and reports *Check validation results in the system console*. On Windows, open it with **Window › Toggle System Console**. On macOS and Linux, the results go to the terminal Blender was started from, so start Blender from a terminal to see them.

The exercise model has 25 errors:

| Errors | Rule broken | Cause |
| --- | --- | --- |
| 24 | A shape representation must belong to exactly one product or type | Annotation shapes no element uses. The exercise recreates on purpose a defect the first edition's drawings left behind: `make_exercise.py` adds 24 unused annotation representations. The book's current Chapter 29 file doesn't have them |
| 1 | A `USERDEFINED` railing type needs an `ElementType` | The stair balustrade type RL01 from [Chapter 19](../../part-3-building-elements/19-stairs-and-railings.md) |

Both are easy to fix inside Bonsai:

1. In **Quality and Coordination › Quality Control › Purge Data**, click **Purge Unused Representations**. Bonsai reports *24 representations were purged*.
2. Select the type `IfcRailingType/RL01` in the Outliner's `IfcTypeProduct` collection. In *Object Information › Object › Attributes*, set **ElementType** to `Balustrade`.
3. Validate again: *No validation issues found*.

![Screenshot 67-02 · The 25 findings (console output, shortened) and the clean result after the two repairs](../images/67-02-validation-before-after.png){ width="900" }

Save it as `58-validated.ifc` in `project/kmu`, over the supplied answer or under a name of your own such as `58-mine.ifc`, so that its link to `disciplines/kmu-mep.ifc` still resolves. The number 58 is the file's place in the book's numbering, not a chapter you need to have read. It's the architectural model alone, validated; it has no ductwork. The merge with the services model comes later in this chapter, into a file of its own, `patches/kmu-merged.ifc`. Patching starts from here.

## The Debug panel in full

*Quality and Coordination › Quality Control › Debug* collects tools for checking files and finding faults. Most are for troubleshooting, but a few are useful every day.

**Files and validation**

| Control | What it does |
| --- | --- |
| File path, tick and folder | **Validate IFC File**: checks the model open in Bonsai against the schema and its rules, whatever the box says. To check another file, such as a patch result, open it first and check the title bar shows its name. Results go to the system console |
| EXPRESS path, import and folder | **Parse Express**: loads a custom IFC schema from an EXPRESS file. For schema developers |
| Package name and **Pip Install** | Installs a Python package from PyPI into Blender, such as `scikit-learn` for Smart Clash Manager |
| **Validate IFC Assets** | Checks Bonsai's own conventions: profiles, materials and styles should have unique names |
| **Incrementally Reload Changes** | Asks for an updated version of the open IFC file, compares the two, and reloads only the elements that were deleted, added or whose geometry changed |
| **Print IFC File** | Prints the whole file to the system console |
| **Copy Debug Information** | Copies Blender, Bonsai and system versions to the clipboard, for bug reports |

**Geometry**

| Control | What it does |
| --- | --- |
| **Manually Save Representation** | Writes the selected objects' Blender meshes back to IFC. ++alt++-click also cuts the openings into the mesh |
| **Convert To Blender File** | Removes all IFC data, leaving plain Blender objects. Can't be undone |
| Geometry library and **Test All Shapes** | Tries to create every shape in the file with the chosen geometry library, and lists failures in the console |
| **Profile Import IFC** | Reloads the project while timing it, and saves the statistics to a file |
| **Search Active Drawing For Failing Elements** | Narrows down which visible element makes a drawing fail to generate |
| **Create Shape From STEP ID** | Recreates the mesh of one entity, by its STEP ID (the `#123` number in the file) |
| **Select High Polygon Meshes** | Selects objects with more than the given number of polygons |
| **Select Highest Polygon Meshes** | Selects the objects above the given percentile of polygon count (90 by default) |
| Display type and **Override Display Type** | Sets the selected objects to display as *Bounds*, *Wire*, *Solid* or *Textured*, for speed |

**Logging**: **Toggle Detailed IfcOpenShell Logs** (++alt++-click to turn off), a log level and **Change Log Level**, and **Restart Blender**, which restarts immediately: save first.

**Inspector**: type a STEP ID and click **Inspect From STEP ID**, or select an object and click **Inspect From Object**. The panel lists the entity's **Direct attributes**, **Inverse attributes** and **Inverse references**. Each reference has a button to inspect it in turn, GlobalIds have a select button, and placements a button to print them. The back arrow (**Rewind Inspector**) returns to the previous entity. It's the quickest way to see exactly what's in the file behind an element.

## The Patch panel

Open **Quality and Coordination › Quality Control › Patch**:

![Screenshot 67-03 · The Patch panel, set up to merge the services model into the architectural one](../images/67-03-patch-merge.png)

| Field | Meaning |
| --- | --- |
| **Recipes** | The recipe to run |
| **Load from Memory** | Use the model open in Bonsai as the input, instead of a file |
| **IFC Patch Input IFC** | The input file, when not loading from memory |
| **IFC Patch Output IFC** | Where to write the result. **If you leave it empty, the result overwrites the input file** |
| **Preset** | Save and reuse a recipe's settings |
| Recipe arguments | Below the preset: one field per argument |

Every result in this chapter goes to a new file in a `patches/` folder.

!!! danger "Give every patch its own output file"
    Before you click **Execute IFCPatch**, check that the output box holds a new file name, different from the input. If it's empty, Bonsai writes the result over the input file, and a recipe that removes data, such as PurgeData, then removes it from your only copy. Work on a copy of the input, and open the result on its own afterwards to check it, and to check the input is unchanged.

!!! danger "Load from Memory can change your open model"
    With **Load from Memory**, the recipe works on the model you have open. Recipes that build a new file, such as ExtractElements, leave it alone. Recipes that edit their input, such as MergeProjects, change your open model too, but Bonsai doesn't show the change in the Viewport, and saving would write it. Run those on files, not from memory. If it happens, reopen the model without saving. Listed as [E-16](../../appendices/upstream-errata.md).

## Extract the ground floor

The shop fitter only needs the ground floor.

1. Choose **ExtractElements**, and tick **Load from Memory**: this recipe is safe from memory.
2. Set **Query** to `IfcElement, location = "Ground Floor"`. It's the query syntax from [Chapter 27](../../part-4-data/27-bulk-editing.md); the eyedropper next to the field fills it from the selected elements instead.
3. Set the output to `patches/kmu-ground-floor.ifc` and click **Execute IFCPatch**.

The new file has the four ground floor walls, two columns, the beam, the ground floor slab and floor finish, two windows, the door, the stair flight and the counter, with their openings, types, materials and property sets, and only the **Ground Floor** storey. It's 107 KB, against 230 KB for the whole model (`58-validated.ifc`), and it validates without errors.

## Merge the services model

Some recipients want one file. Merge the consultant's model into yours:

1. Choose **MergeProjects**, and untick **Load from Memory**.
2. Set the input to `58-validated.ifc` (or your own repaired file), **Filepaths** to `disciplines/kmu-mep.ifc`, and the output to `patches/kmu-merged.ifc`.
3. Click **Execute IFCPatch**.

The result has everything from both models in one project, including the services elements themselves. It also keeps the link to `disciplines/kmu-mep.ifc` from [Chapter 40](../../part-6-model-to-site/40-linking-and-coordinating/index.md), which is now redundant: open with the link loaded, the services would show twice. And because the merged file is in `patches/`, the link's relative path now points to `patches/disciplines/kmu-mep.ifc`, which doesn't exist. Open `patches/kmu-merged.ifc`, remove the link in *Project Overview › Project Setup › Links* with **Unlink IFC**, and save.

Now validate it, as above, with the merged file open. Both inputs were valid, but the merge has six errors:

- **Four duplicate GlobalIds**: the site, the building and two storeys exist twice. The consultant's model was made from the architect's, so it reused their GlobalIds, and MergeProjects merges *projects* but not their spatial structures. The merged file has two sites, two buildings and six storeys.
- **Two duplicate applications**: both models were written by Bonsai, and IFC allows each application to appear once.

Duplicate GlobalIds break software that relies on them to identify elements, which is most of it. So merging is something to plan, not a quick fix:

- Agree up front whether models will be merged. If they will, each discipline should use its own GlobalIds for its spatial elements, or the merge should be followed by moving the elements into one spatial structure.
- For coordination, link ([Chapter 40](../../part-6-model-to-site/40-linking-and-coordinating/index.md)). Linking never creates duplicates.

## Optimise

Run **Optimise** on the merged file, with input `patches/kmu-merged.ifc` and output `patches/kmu-merged-optimised.ifc`:

| | Before | After |
| --- | --- | --- |
| File size | 249 KB | 155 KB |
| IFC entities | 4,234 | 2,227 |
| Validation errors | 6 | 7 |

These are the figures from the supplied `58-validated.ifc`. Your own repaired exercise gives the same errors, within an entity or two. [`validation/run_both_routes.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/validation/run_both_routes.py) runs both routes, the repair and the supplied answer, through the merge and Optimise; its output is in [`validation/routes-log.txt`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/kmu/validation/routes-log.txt).

Optimise finds repeated points, directions, colours, styles and representations, and keeps one of each. That merged the two identical application records, removing two errors. The four duplicate GlobalIds stay. But it also made two shape representations shared by several elements, which IFC's rules don't allow, and merged the two models' identical *Render* materials into one that now has two style definitions, where IFC allows one: three new errors. Most viewers won't mind; strict checkers will.

Use Optimise for files that only need to be viewed, such as an archive copy or a model for a web viewer, and validate the result. Don't optimise a model you'll keep editing or hand over for data. Listed as [E-17](../../appendices/upstream-errata.md).

## Common problems

**Execute IFCPatch is greyed out.**
: Choose a recipe, and an input file or **Load from Memory**.

**The output is empty.**
: For ExtractElements, test the query first with Bonsai's search ([Chapter 27](../../part-4-data/27-bulk-editing.md)). A query that selects nothing extracts nothing.

**The merged model has two of everything spatial.**
: That's what MergeProjects does. See above.

## Checkpoint

[`58-validated.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/58-validated.ifc): Chapter 42's model with the unused representations purged and the railing type completed. It validates without errors and still links `disciplines/kmu-mep.ifc`. The patched files in `patches/` aren't in the repository: they're quick to make again.

## Next

[Chapter 68](../68-clash-detection-rules.md) runs the clash checks across the Rheinhafen Quarter's five disciplines.

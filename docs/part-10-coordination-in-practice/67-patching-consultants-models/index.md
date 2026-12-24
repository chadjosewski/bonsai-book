---
shots:
- id: 67-01
  file: ../images/67-01-merge-duplicate-types.png
  project: harbour-ele
  checkpoint: ELE-01-electrical
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    import os
    root = C._project_dir()
    props = bpy.context.scene.BIMPatchProperties
    props.ifc_patch_recipes = "MergeDuplicateTypes"
    bpy.ops.bim.update_ifc_patch_arguments(recipe="MergeDuplicateTypes")
    props.should_load_from_memory = True
    props.ifc_patch_output = os.path.join(root, "ELE-01-merged.ifc")
    for a in props.ifc_patch_args_attr:
        if a.name == "Attribute":
            a.string_value = "Name"
    C.tab("QUALITY")
    C.open_panels(["BIM_PT_tab_quality_control"], ["BIM_PT_tab_quality_control", "BIM_PT_patch"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_patch"])
    C.pscroll(-3000)
  kind: ui
  status: recipe
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [81 · Patching a consultant model or requesting a reissue](../../v1-5-part-10/081.md).

# 67. Patching consultants' models: the Fix recipes in practice

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-16.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

The plumbing model in [Chapter 66](../66-federating-in-the-viewer.md) was in the wrong place. The electrical model is in the right place but badly made: its distribution boards are anonymous proxies, its light fitting type appears five times, and editing one fitting's wattage changes every fitting on its floor. None of that stops you looking at it, but all of it gets in the way of schedules, clash rules and IDS checks. In this chapter you'll diagnose an export like that, repair a working copy with IfcPatch recipes and Bonsai, and send the consultant a list of what to fix at the source. By the end you'll have `ELE-01-patched.ifc`.

## Concepts

### Three common export faults

| Fault | What you see | Why it matters | Repair |
| --- | --- | --- | --- |
| **Proxies** | `IfcBuildingElementProxy` with an **ObjectType** such as *Distribution board* | Rules, filters and schedules by class can't find them; the IDS's EIR-4.5 forbids them | Bonsai: **Reassign IFC Class** |
| **Duplicated types** | The same type, identical, several times | A type schedule has five rows for one product; changing the type changes a fifth of the fittings | IfcPatch: **MergeDuplicateTypes** |
| **Shared property sets** | One property set related to many elements | Editing one element's property edits them all | IfcPatch: **UnsharePsets** |

A shared property set isn't invalid IFC: the standard allows it, and some software exports that way to save space. But in Bonsai a property set belongs to what it's edited on, so shared sets surprise everyone who edits one.

### Patch a copy; fix at the source

A patched file is yours, not the consultant's. Their next issue will have the same faults unless they change how they export. So:

1. Patch a copy, named so nobody mistakes it for theirs: `ELE-01-patched.ifc`.
2. Use the copy for coordination until their next issue.
3. Tell them, specifically, what to change in their export, and check the next issue.

### IfcPatch recipes

IfcPatch ([Chapter 67.1](1-merging-extracting-optimising.md#the-patch-panel) has the panel in full) comes with recipes for the faults common exporters make:

| Recipe | Repairs |
| --- | --- |
| **MergeDuplicateTypes** | Types duplicated on export, matched by an attribute: by default **Tag**, where Revit writes its element ID |
| **UnsharePsets** | Property sets shared by several elements |
| **FixRevitTINs**, **FixRevit2025TINs** | Triangulated geometry from Revit that other tools draw wrongly |
| **FixRevitClassificationCodeTypes**, **RemoveRevitUniformatClassification** | Classification references written in ways other tools misread |
| **FixArchiCADToRevitSpaces**, **FixArchiCADToRevitDoorSwings** | Archicad exports meant for Revit |
| **OffsetObjectPlacements**, **SetFalseOrigin**, **ResetAbsoluteCoordinates** | A model in the wrong place: but see [Chapter 66](../66-federating-in-the-viewer.md#correct-it-for-now-and-tell-its-author) |
| **ConvertLengthUnit**, **Migrate** | Millimetres to metres, IFC2X3 to IFC4 |

Their descriptions in the *Patch* panel, and the [IfcPatch documentation](https://docs.ifcopenshell.org/ifcpatch.html), say what each does.

## Diagnose

Open `ELE-01-electrical.ifc` in Bonsai on its own, and look for each fault:

1. **Proxies.** In the Outliner, the *IfcBuildingElementProxy* collection holds 13 objects. Select one: its **ObjectType** is *Distribution board*. *Search* for **Class** `IfcBuildingElementProxy` to see them all.
2. **Duplicated types.** Open the type manager (the **Multi Object Tool**'s type list, or the Outliner's *IfcTypeProduct* collection): `LED panel 600` appears five times. Their attributes are identical. Each has the fittings of one storey.
3. **Shared property sets.** Select a fitting on Level 2 and edit its `Pset_LightFixtureTypeCommon`: change **TotalWattage** from 32 to 36, save, and select another fitting on Level 2. It reads 36 too. Undo (++ctrl+z++).

Also run the client's IDS ([Chapter 55](../../part-8-data-that-works/55-ids-for-an-eir.md)): EIR-4.5, *No proxy elements*, fails with 13.

## Repair a copy

1. Save the model as `ELE-01-patched.ifc`, beside the original, and keep working in the copy.
2. Open *Quality and Coordination › Quality Control › Patch*. Choose the recipe **MergeDuplicateTypes**, tick **Load from Memory**, set the output to a new file, `ELE-01-merged.ifc`, and set its **Attribute** argument to `Name`: this exporter didn't write Tags, but the duplicates share a name. Execute.
3. Open `ELE-01-merged.ifc`. `LED panel 600` appears once, with all 86 fittings.
4. Run **UnsharePsets** on it the same way, leaving its **Query** empty to unshare every set, with the output `ELE-01-patched.ifc`. It creates 81 new property sets: each fitting now has its own.
5. Open `ELE-01-patched.ifc`. Select the 13 proxies (*Search*, **Class** `IfcBuildingElementProxy`). With one of them active, click the **pencil** beside its class at the top of *Object Information*, choose `IfcElectricDistributionBoard` with predefined type *DISTRIBUTIONBOARD*, and click **Reassign IFC Class**. It applies to every selected object.
6. Clear the boards' **ObjectType**, which only repeated what the class now says, and save.

Run the IDS again: EIR-4.5 passes. Repeat step 3 of the diagnosis: changing one fitting's wattage changes only that fitting.

!!! danger "Never patch over the original"
    Each recipe run here writes a new file. If you run a recipe with the output box empty, IfcPatch overwrites the input ([Chapter 67.1](1-merging-extracting-optimising.md#the-patch-panel)). The consultant's original is the evidence of what they issued: keep it as received.

![The Patch panel set up for MergeDuplicateTypes on the electrical model](../images/67-01-merge-duplicate-types.png)

## The same patch as a script

A patch done by hand once is fine. The same consultant's next issue will need it again, until their export is fixed, and so will the one after. Written as a script, the patch is repeatable, reviewable, and the same every time:

```python
import sys
import ifcopenshell
import ifcopenshell.api.root
import ifcpatch

source, target = sys.argv[1], sys.argv[2]
model = ifcopenshell.open(source)
model = ifcpatch.execute({"input": source, "file": model, "recipe": "MergeDuplicateTypes", "arguments": ["Name"]})
model = ifcpatch.execute({"input": source, "file": model, "recipe": "UnsharePsets", "arguments": [""]})
for proxy in list(model.by_type("IfcBuildingElementProxy")):
    if proxy.ObjectType == "Distribution board":
        board = ifcopenshell.api.root.reassign_class(model, product=proxy, ifc_class="IfcElectricDistributionBoard",
                                                     predefined_type="DISTRIBUTIONBOARD")
        board.ObjectType = None
model.write(target)
print(f"{len(model.by_type('IfcBuildingElementProxy'))} proxies, "
      f"{len([t for t in model.by_type('IfcLightFixtureType')])} light fitting types, "
      f"{len(model.by_type('IfcElectricDistributionBoard'))} boards")
```

```bash
python patch_ele.py harbour-ele/ELE-01-electrical.ifc harbour-ele/ELE-01-patched.ifc
```

```text
81 new psets were created.
0 proxies, 1 light fitting types, 13 boards
```

The script is the panel's three steps in order: `ifcpatch.execute` runs a recipe on a model already open and returns the patched model, so the recipes chain without writing a file between them, and `reassign_class` is what **Reassign IFC Class** calls. It reads the original and writes a new file; it never touches the input.

### Check the patch changed only what it should

A patch is an edit to someone else's model, so check it did no more than you meant. The GlobalId comparison from [Chapter 70](../70-round-trips-with-other-tools.md#are-globalids-stable) answers it:

```text
120 kept, 4 gone, 0 new
  gone: IfcLightFixtureType LED panel 600
  …
```

Every element kept its GlobalId, including the thirteen boards, which were proxies before: **Reassign IFC Class** keeps the identity, so BCF topics about a board still find it. The only things gone are the four duplicate types, which is the point of the merge. And the model check from the same chapter now finds one fault less than before the patch, but not none: `13 elements without a type`. The boards were proxies, so they never had a type; the patch can't invent one. That's left for the consultant, or for the coordinator's next step ([Chapter 77](../../part-11-building-disciplines/77-electrical/index.md#type-the-boards)).

### Patch, or send it back?

Not every faulty model should be patched. Patch when:

- the fault is in **how it was exported**, not in the design: proxies, duplicate types, shared sets, units, coordinates;
- the fix is **mechanical** and the same every time, so a script can do it;
- the consultant **can't reissue in time** for the coordination it's needed for.

Send it back, and don't patch, when the fault is in the design (a duct through a beam, a model on the wrong datum), when patching would mean guessing what the consultant meant, or when the patched model would be used for anything beyond coordination: a patched model is the coordinator's working copy, never a deliverable. In every case, raise the fault with the firm, so the patch is temporary.

## Ask for it to be fixed at the source

Send Elektroplan KA what you found, and what their export should do instead:

| Fault | Ask |
| --- | --- |
| 13 distribution boards exported as proxies | Map their distribution board category to `IfcElectricDistributionBoard` in the export settings |
| `LED panel 600` exported once per storey | Export types once per family and type, not per level |
| Light fitting property sets shared by all fittings of a storey | Export one property set per element |

Most exporters have an option for each; the consultant will know theirs. Track the request as a BCF topic ([Chapter 69](../69-bcf-and-bcf-servers.md)), and close it when an issue arrives that passes the IDS without patching.

In the coordination project, replace `ELE-01-electrical.ifc` with `ELE-01-patched.ifc` until then, in the same *Services* group, and note in the project's model name that it's patched (right-click › **Rename**).

## Check your model

| Check | Expected |
| --- | --- |
| `ELE-01-patched.ifc` | 13 `IfcElectricDistributionBoard`, no proxies; one `LED panel 600` type; 86 property sets, one per fitting |
| IDS | EIR-4.5 passes |
| `ELE-01-electrical.ifc` | Unchanged, as received |

## Common problems

**MergeDuplicateTypes merged nothing.**
: It matched on **Tag**, which this exporter left empty. Set the attribute to `Name`, or whichever attribute the duplicates share.

**MergeDuplicateTypes merged types that differ.**
: Two genuinely different types shared the matched attribute. Undo by going back to the original, and match on something more specific.

**Reassign IFC Class changed only one object.**
: Only the selected objects are reassigned. Select them all, with one active.

**The patch script fails with `No recipe named`.**
: The recipe's name is spelled differently in your IfcPatch version. The *Patch* panel's list has them all, or list them in Python: `python -c "import ifcpatch.recipes, pkgutil; print([m.name for m in pkgutil.iter_modules(ifcpatch.recipes.__path__)])"`.

**After the patch, BCF topics about the boards open on nothing.**
: The boards were deleted and recreated rather than reassigned, so their GlobalIds changed. Use **Reassign IFC Class** or `reassign_class`, which keep them.

## Checkpoint

`ELE-01-patched.ifc`, in `project/harbour-ele/`: the electrical model with its boards classed, its types merged and its property sets unshared.

## In this chapter

- [67.1 Merging, extracting and optimising](1-merging-extracting-optimising.md): the Patch panel in full, and merging, extracting and optimising files, on the KMU building.

## Next

For the KMU validation exercise, take [Chapter 67.1](1-merging-extracting-optimising.md) first. Then [Chapter 68](../68-clash-detection-rules.md) runs the clash checks across all five disciplines.

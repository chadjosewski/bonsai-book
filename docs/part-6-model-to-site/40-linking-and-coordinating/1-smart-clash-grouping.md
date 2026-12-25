---
shots:
- id: 40-1-01
  file: ../images/40-1-01-smart-groups.png
  kind: ui
  status: recipe
  checkpoint: 40-federated
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    from pathlib import Path
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    props = bpy.context.scene.BIMClashProperties
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
    cs = props.clash_sets.add()
    cs.name = "Services clearance"
    props.active_clash_set_index = 0
    props.clash_results_path = str(Path("scratch/clash/kmu-clearance-clashes.json").resolve())
    props.smart_grouped_clashes_path = str(Path("scratch/clash/kmu-smart-groups.json").resolve())
    props.smart_clash_grouping_max_distance = 3
    bpy.ops.bim.load_smart_groups_for_active_clash_set()
    props.active_smart_group_index = 1
    C.tab("QUALITY")
    C.open_panels(["BIM_PT_tab_clash_detection"], ["BIM_PT_tab_clash_detection", "BIM_PT_clash_manager", "BIM_PT_smart_clash_manager"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_smart_clash_manager"])
    C.pscroll(-3000)
  teardown: |
    props = bpy.context.scene.BIMClashProperties
    props.clash_results_path = ""
    props.smart_grouped_clashes_path = ""
    props.smart_clash_groups.clear()
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
    win, area, region = C.v3()
    area.spaces[0].shading.show_xray = False
    for o in bpy.context.view_layer.objects:
        o.hide_set(False)
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [48 · Linking models and grouping clashes](../../v1-5-part-06/048.md).


# 40.1 Smart clash grouping

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Chapter 40's clash check found seven clashes, few enough to review one at a time. A real project finds hundreds, and most of them are the same problem many times over: one duct run under one beam clashes once per segment and fitting. **Smart Clash Manager** groups clashes that lie close together, so each group can become one issue.

This sub-chapter explains how the grouping works, how to make it run, and two limits to know about. Its result comes from the reference building's clearance check in Chapter 40.

## How grouping works

Each clash has two points, `p1` and `p2`, where the two elements are closest or overlap most. Smart grouping takes the point halfway between them as the clash's location and clusters the locations with a method called OPTICS, from the Python package *scikit-learn*:

- Clashes closer together than **Smart Clash Grouping Max Distance** (in metres, 3 by default) can share a group, as long as a group ends up with at least two clashes.
- A clash with no neighbour within that distance gets a group of its own.
- Grouping is done for each clash set separately; a group never mixes clash sets.

So the distance is the knob. Too small, and every clash is a group of one; too large, and clashes in different rooms end up together.

## Make it run: install scikit-learn

Bonsai doesn't install scikit-learn, and without it **Smart Group Clashes** fails with `ModuleNotFoundError: No module named 'sklearn'` ([E-18](../../appendices/upstream-errata.md)). Install it into the folder Bonsai's own Python packages are in, so Blender finds it. In Blender's *Scripting* workspace, in the Python Console, run:

```python
import os, subprocess, sys, bonsai
target = os.path.dirname(os.path.dirname(bonsai.__file__))
subprocess.run([sys.executable, "-m", "ensurepip"], check=True)
subprocess.run([sys.executable, "-m", "pip", "install", "--target", target, "scikit-learn"], check=True)
```

Then restart Blender. pip also fetches what scikit-learn needs, such as SciPy, if Blender doesn't have it already.

!!! warning "Not tested on this edition's test machine"
    The book's screenshots are taken in a Blender without scikit-learn, so this install wasn't run there. The grouping result below was computed with the same IfcClash code and scikit-learn outside Blender, and loaded into Bonsai.

## Group the clearance clashes

1. Run the clash check as in [Chapter 40](index.md#run-the-check), so a results file exists.
2. In *Clash Detection › Clash Manager › Smart Clash Manager*, set the first path to the results file, `clash/kmu-clashes.json`, and the second to where the groups should go, for example `clash/kmu-clashes-grouped.json`.
3. Leave **Smart Clash Grouping Max Distance** at 3.
4. Highlight *Services clearance* in *Clash Sets*, and click **Smart Group Clashes**.

At this version, step 4 fails for the reference building with `ValueError: min_samples must be no greater than the number of samples (1)`. The *Services vs structure* set has a single clash, and a set with one clash can't be clustered. The whole grouping stops, not just that set ([E-24](../../appendices/upstream-errata.md)). Until it's fixed, group a results file that holds only sets with two clashes or more: in *Clash Sets*, remove the one-clash set (or save the sets and keep a copy with it removed), run the check again, and group that.

!!! warning "Put the one-clash set back before you go on"
    The workaround changes your clash sets, and the next chapter needs both, in their original order. Do the grouping on a copy of the clash sets (export them first with the export icon next to **Add Clash Set**). When you've finished, import [`kmu-clash-sets.json`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/clash/kmu-clash-sets.json) again, point its sources at your two files, and run the check. *Services vs structure* should be first, with one intersection, and *Services clearance* second, with six results.

The six clearance clashes become five groups:

![Screenshot 40-1-01 · The clearance clashes in five smart groups, with group 2 highlighted](../images/40-1-01-smart-groups.png){ width="610" }

| Group | Clashes | Where |
| --- | --- | --- |
| 1 | SA-02's main run under the Level 1 slab | Near grid 01 |
| 2 | SA-02's branch under the Level 1 slab, and the same branch through the beam | Near grids 02–03/B, 2.8 m apart |
| 3, 4, 5 | SA-01's two duct segments and its bend under the Level 2 slab | Each more than 3 m from the others |

Group 2 is the useful one: two clashes, one cause, the SA-02 branch, and one conversation with the consultant. Groups 3, 4 and 5 are one cause too, SA-01 running too high under the Level 2 slab, but the clashes are nearly 6 m and more apart. With **Max Distance** set to 10, they pair up differently and the six clashes make three groups. There's no distance that matches "one duct run" exactly: clustering knows positions, not systems.

**Load Smart Groups for Active Clash Set** reads a saved groups file again, for the clash set highlighted in *Clash Sets*. **Select Smart Group** selects the highlighted group's elements in your model and zooms to them; elements of a linked model can't be selected one by one, as in Chapter 40.

## From groups to issues

The groups file is JSON: for each clash set, each group's name and the GlobalId pairs of its clashes. Bonsai doesn't turn groups into BCF topics by itself. Make one topic per group in [Chapter 40](index.md), with a viewpoint from **Select Smart Group**, and name the topic after the group's cause rather than its number.

## Common problems

**`No module named 'sklearn'`.** scikit-learn isn't installed where Blender looks. Install it as above and restart Blender.

**`min_samples must be no greater than the number of samples`.** A clash set in the results has a single clash. Leave that set out of the results file you group.

**Every clash is its own group.** The distance is smaller than the spacing of the clashes. Raise it.

**Select Smart Group selects only half of each clash.** It selects the elements that are in the open model; the other side of each clash is in the linked file.

Next: [Chapter 41](../41-interoperability/index.md) looks at exchanging models with Revit, Archicad and other tools: what IFC carries between them, and what it doesn't.

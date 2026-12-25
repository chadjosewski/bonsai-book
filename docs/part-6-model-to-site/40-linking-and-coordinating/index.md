---
shots:
- id: 40-08
  file: ../images/40-08-two-viewpoint-routes.png
  kind: ui
  status: manual
- id: 40-02
  file: ../images/40-02-portable-link-folder.png
  kind: ui
  status: manual
- id: 40-01
  file: ../images/40-01-linked-services.png
  kind: ui
  size: [900, 536]
  status: recipe
  checkpoint: 40-federated
  crop: [1172, 470, 2972, 1542]
  setup: |
    C.link("disciplines/kmu-mep.ifc")
    C.show_only(["IfcBeam", "IfcColumn", "IfcStair", "IfcStairFlight", "IfcFurniture", "IfcRailing"])
    for o in bpy.context.selected_objects:
        o.select_set(False)
    C.properties_width(610)
    C.view((9, 6, 3.5), azimuth=35, elevation=36, distance=23)
- id: 40-03
  file: ../images/40-03-links-query.png
  kind: ui
  size: [1200, 1340]
  status: recipe
  checkpoint: 40-federated
  crop: [3236, 845, 3836, 1515]
  teardown: C.restore_panels()
  setup: |
    import os, ifcopenshell
    C.restore_panels()
    C.link("disciplines/kmu-mep.ifc")
    # What the Explore tool's right-click does, without the mouse: query the SA-02 branch.
    mep = ifcopenshell.open(os.path.join(C._project_dir(), "disciplines", "kmu-mep.ifc"))
    guid = [e for e in mep.by_type("IfcDuctSegment") if e.Name == "SA-02 branch"][0].GlobalId
    handle = [o for o in bpy.context.view_layer.objects if o.instance_type == "COLLECTION" and "kmu-mep" in o.name][0]
    chunk = [o for o in handle.instance_collection.all_objects if o.type == "MESH"][0]
    from bonsai.bim.module.project.decorator import ProjectDecorator
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        tool.Project.Link.select_linked_element(bpy.context, chunk, guid)
        ProjectDecorator.install(bpy.context)
    C.open_panels(["BIM_PT_links"], {"BIM_PT_links"})
    C.tab("PROJECT")
    C.properties_width(610)
    C.pscroll_end()
- id: 40-04
  file: ../images/40-04-clash-set.png
  kind: ui
  size: [1200, 795]
  status: recipe
  checkpoint: 40-federated
  crop: [2645, 527, 3835, 1316]
  teardown: C.restore_panels()
  setup: |
    import os
    root = C._project_dir()
    props = bpy.context.scene.BIMClashProperties
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
    bpy.ops.bim.import_clash_sets(filepath=os.path.join(root, "clash", "kmu-clash-sets.json"))
    print([(s.name, [a.name for a in s.a], [b.name for b in s.b]) for s in props.clash_sets])
    for clash_set in props.clash_sets:
        for source in list(clash_set.a) + list(clash_set.b):
            source.name = os.path.join(root, source.name)
    props.active_clash_set_index = 0
    props.export_path = os.path.join(root, "clash", "kmu-clashes.json")
    C.restore_panels()
    C.open_panels(["BIM_PT_ifcclash"], {"BIM_PT_ifcclash"})
    C.tab("QUALITY")
    C.properties_width(1200)
- id: 40-05
  file: ../images/40-05-clash-results.png
  kind: ui
  size: [1200, 309]
  status: recipe
  checkpoint: 40-federated
  crop: [2645, 1266, 3835, 1573]
  teardown: C.restore_panels()
  setup: |
    import os
    root = C._project_dir()
    props = bpy.context.scene.BIMClashProperties
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
    bpy.ops.bim.import_clash_sets(filepath=os.path.join(root, "clash", "kmu-clash-sets.json"))
    for clash_set in props.clash_sets:
        for source in list(clash_set.a) + list(clash_set.b):
            source.name = os.path.join(root, source.name)
    props.export_path = os.path.join(root, "clash", "kmu-clashes.json")
    props.should_create_clash_snapshots = False
    # Execute IFC Clash loads results into the active set only.
    props.active_clash_set_index = [i for i, s in enumerate(props.clash_sets) if s.name == "Services clearance"][0]
    bpy.ops.bim.execute_ifc_clash(filepath=props.export_path)
    props.active_clash_index = 0
    C.restore_panels()
    C.open_panels(["BIM_PT_ifcclash"], {"BIM_PT_ifcclash"})
    C.tab("QUALITY")
    C.properties_width(1200)
- id: 40-06
  file: ../images/40-06-clash-in-view.png
  kind: ui
  size: [900, 591]
  status: recipe
  checkpoint: 40-federated
  crop: [1079, 418, 2879, 1600]
  setup: |
    C.link("disciplines/kmu-mep.ifc")
    C.properties_width(610)
    import os
    root = C._project_dir()
    props = bpy.context.scene.BIMClashProperties
    while props.clash_sets:
        bpy.ops.bim.remove_clash_set(index=0)
    bpy.ops.bim.import_clash_sets(filepath=os.path.join(root, "clash", "kmu-clash-sets.json"))
    for clash_set in props.clash_sets:
        for source in list(clash_set.a) + list(clash_set.b):
            source.name = os.path.join(root, source.name)
    props.export_path = os.path.join(root, "clash", "kmu-clashes.json")
    props.should_create_clash_snapshots = False
    # Execute IFC Clash loads results into the active set only.
    props.active_clash_set_index = [i for i, s in enumerate(props.clash_sets) if s.name == "Services vs structure"][0]
    bpy.ops.bim.execute_ifc_clash(filepath=props.export_path)
    props.active_clash_index = 0
    C.view((9, 6, 3.5), azimuth=35, elevation=30, distance=20, overlays=True, xray=True)   # Select Clash then frames the clash
    win, area, region = C.v3()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.bim.select_clash()
- id: 40-07
  file: ../images/40-07-bcf-topic.png
  kind: ui
  size: [1200, 712]
  status: recipe
  checkpoint: 40-federated
  crop: [2645, 665, 3835, 1371]
  teardown: C.restore_panels()
  setup: |
    import os
    root = C._project_dir()
    bpy.ops.bim.load_bcf_project(filepath=os.path.join(root, "bcf", "kmu-coordination.bcf"))
    props = bpy.context.scene.BCFProperties
    # As at the screenshot: the clash set's one topic, edited, before the project was renamed and the
    # second topic raised. Remove Topic removes the active topic.
    props.name = "Services vs structure"
    props.author = "architect@example.com"
    while len(props.topics) > 1:
        props.active_topic_index = [i for i, t in enumerate(props.topics) if t.title != "SA-02 branch through beam BE-300x500"][0]
        bpy.ops.bim.remove_bcf_topic(guid=props.topics[props.active_topic_index].name)
    props.active_topic_index = 0
    C.restore_panels()
    C.open_panels(["BIM_PT_bcf"], {"BIM_PT_bcf", "BIM_PT_bcf_metadata"})
    C.tab("QUALITY")
    C.properties_width(1200)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [48 · Linking models and grouping clashes](../../v1-5-part-06/048.md).

# 40. Linking and coordinating models

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

On a real project, nobody models everything in one file. The architect, the structural engineer and the services consultant each keep their own model, and each is the authority for its own elements. Coordination brings those models together without anyone editing anyone else's work: you **link** the other models in, **check** where they collide, and **track** each problem as an issue until it's fixed. In this chapter you'll do one round of that with the services consultant: replace Chapter 38's practice duct with their linked model, run a clash check against the structure, and send them the issues as BCF. Then you'll open the same set in **Bonsai Viewer** ([Chapter 3](../../part-1-foundations/03-bonsai-viewer.md)), the application built for this kind of review.

## Concepts

### Linking, not merging

| | Linking | Merging |
| --- | --- | --- |
| What happens | The other model is shown alongside yours, read-only | The other model's elements are copied into your file |
| Who owns the elements | Their author | You, from now on |
| When they update their model | Reload the link | Merge again, and remove the old copy |
| Use for | Day-to-day coordination | One-off handovers, or combining models for a deliverable ([Chapter 67.1](../../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md)) |

Link by default. A merged copy goes stale the moment its author saves a new version.

### True coordinates

Linked models line up only if they share coordinates. The reference building is georeferenced ([Chapter 12](../../part-2-project-setup/12-georeferencing.md)): its local origin sits at easting 456 500, northing 5 428 500 in EPSG:25832. The consultant's model uses the same map conversion and the same local origin, so both land in the same place. Agree on this before anyone starts modelling. Fixing coordinates afterwards is a patching job ([Chapter 67.1](../../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md)).

### Clash sets

A **clash set** compares two groups of elements, **A** and **B**. Each group is one or more IFC files, optionally filtered to some elements. Bonsai's clash engine, IfcClash, checks every element in A against every element in B.

| Mode | Finds | Setting |
| --- | --- | --- |
| **Intersection** | Elements that pierce or protrude into each other | **Tolerance**: ignore overlaps smaller than this |
| **Collision** | Elements that touch or overlap at all | **Allow Touching**: ignore surfaces that only touch |
| **Clearance** | Elements closer than a distance, even if they don't touch | **Clearance**: the minimum gap |

Intersection is the everyday check. Clearance catches what intersection can't: a duct with 20 mm to spare under a slab is not a clash, but nobody can install, insulate or maintain it. Clash sources are **files on disk**, read fresh by IfcClash, so save your model before you run a check.

### BCF

A clash list says *where*. It doesn't say who will fix a problem, by when, or what was agreed. **BCF**, the BIM Collaboration Format, carries that conversation, and every major BIM tool reads and writes it:

| BCF part | What it holds |
| --- | --- |
| Project | A name, and the list of topics |
| Topic | Title, description, type, status, priority, assignee, due date, labels, author and dates |
| Viewpoint | A camera position, the selected and visible elements by GlobalId, and a snapshot image |
| Comment | Text, author and date, optionally tied to a viewpoint |

A `.bcf` file is a zip of XML files and PNG snapshots. It doesn't contain the model: viewpoints refer to elements by GlobalId, so the recipient needs the same models, and stable GlobalIds matter. Bonsai reads and writes **BCF 2.1**, the most widely supported version, and **BCF 3.0**. Use 2.1 unless the whole team's tools support 3.0.

## The consultant's model

[`kmu-mep.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/disciplines/kmu-mep.ifc) is the mechanical consultant's model. It has two supply air systems:

| System | Storey | Elements |
| --- | --- | --- |
| SA-01 Supply air | Level 1 | The run from Chapter 38: two segments and a bend |
| SA-02 Supply air | Ground Floor | A main run along the north of the shop at +3.600, and a branch running south across grid line B |

It's made from the architectural model by a script, [`make_mep.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/scripts/make_mep.py), using the extraction you'll meet in [Chapter 67.1](../../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md). On a real project it would arrive from the consultant. Save it in a `disciplines/` folder next to your IFC.

It's a geometry and systems exchange. Each duct has its ports (twelve in all), but the ports aren't connected to each other: the file has no port connections, so software can't trace the air from one segment to the next, even though the segments belong to the same system and look continuous. Belonging to a system isn't the same as being connected. If you need to trace or size the network, ask the consultant for connected ports, and check a delivered file by following one route from end to end.

## Link the services model

### Remove the architect's duct

If you're starting here, open [`39-handover.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/39-handover.ifc).

The services are the consultant's now, so the duct you modelled in Chapter 38 has to go, or it would appear twice.

1. Select the two duct segments and the bend, and delete them with ++x++.
2. In **Services and Systems › Systems**, remove **SA-01 Supply air** with its **X**.
3. In **Quality and Coordination › Purge Data**, click **Purge Unused Types**. Bonsai removes the duct and bend types, which no element uses any more.

### Link it

1. In **Project Overview › Links**, click **Link IFC**.
2. Choose `disciplines/kmu-mep.ifc`. In the file browser's sidebar, tick **Use Relative Path**, and leave **Use Cache** on and **False Origin Mode** at *Automatic*.
3. Click **Link IFC**.
4. Save your model as `40-federated.ifc`.

The ducts appear in the Viewport, in place: SA-01 under the Level 2 slab, SA-02 in the ground floor ceiling. The SA-02 branch runs straight through the beam on grid line B: the clash check below finds it properly.

![Screenshot 40-01 · The linked ducts with the architectural structure, walls and slabs hidden](../images/40-01-linked-services.png){ width="560" }

Linking stores two things:

- **In your IFC**, a document reference: an `IfcDocumentInformation` whose **Scope** is `LINKED_MODEL`, and an `IfcDocumentReference` under it whose **Location** holds the path, `disciplines/kmu-mep.ifc`. If you look in the file for the path, look at the reference, not the document information. Anyone opening your file in Bonsai gets the link too, if the linked file is where the path says. The path is relative to your IFC, so if you move or copy your IFC without its `disciplines/` folder, the link breaks.
- **Next to the linked file**, a cache: `kmu-mep.ifc.cache.blend` with the geometry, plus `.json` and `.sqlite` files with its placement and data, so the next load is fast. Don't commit the cache to version control; the reference project's `.gitignore` excludes it.

![Screenshot 40-02 · The model and its disciplines folder copied to a new place, and the link loading from there](../images/40-02-portable-link-folder.png){ width="900" }

### Work with the link

The links list has a row per model, with toggles for selectability, wireframe and visibility. Above it, for the highlighted link:

| Icon | Does |
| --- | --- |
| Pencil | Move the linked model, by editing its location |
| Magnifier | Find an element of the linked model by its GlobalId |
| Object | Select the link's handle, the empty that places the whole model |
| Unlink chain | Unload it, keeping the link |
| Refresh | Reload, after the consultant sends a new version |
| X | Remove the link |

Linked elements aren't Blender objects you can select and edit: the whole model is one block of geometry. To find out what something is, choose the **Explore Tool** and right-click it. The Links panel lists the element's attributes and properties, and its type's. The append icon above them copies the element into your model, should you need one.

![Screenshot 40-03 · The queried SA-02 branch: class, name and material](../images/40-03-links-query.png){ width="610" }

!!! note "The georeferencing indicator"
    The icon at the start of the link's row is meant to show whether the linked model's coordinate system matches yours. With **Use Relative Path**, it shows *No Georef* even when both models are georeferenced: Bonsai looks for the cache relative to Blender's working folder rather than your IFC. The model is still placed correctly. Listed as [E-15](../../appendices/upstream-errata.md).

## Check for clashes

Open **Quality and Coordination › Clash Detection › Clash Sets**.

### Services against structure

1. Click **Add Clash Set**. Name it `Services vs structure`, with mode **Intersection** and **Tolerance** `0.002` m.
2. Next to **Group A**, click **+**. Choose `40-federated.ifc` with the folder icon, and set the mode to **Include**.
3. Expand **Filter** and add a filter for the classes `IfcBeam, IfcColumn, IfcSlab, IfcWall`, as you would in a search ([Chapter 27](../../part-4-data/27-bulk-editing.md)).
4. Next to **Group B**, click **+**, choose `disciplines/kmu-mep.ifc`, and leave it on **All Elements**.

![Screenshot 40-04 · The intersection clash set: structure in group A, the services model in group B](../images/40-04-clash-set.png){ width="610" }

**Include** keeps only the filtered elements; **Exclude** keeps everything except them. **All Elements** isn't literally everything: it takes every `IfcElement` except openings and other features, so spaces, which aren't elements, are never included, and neither are openings. What it does include is coverings, furniture, doors, windows and the like. For this building, group A unfiltered happens to give the same single clash, but on a real project it would bring in floor finishes, ceilings and furniture that you don't want to coordinate against services. Filter group A to the disciplines you mean to check.

### Clearance under the structure

Add a second set, `Services clearance`, with mode **Clearance** and **Clearance** `0.1` m. Group A is `40-federated.ifc` including `IfcBeam, IfcSlab`; group B is the services model, all elements. A 100 mm clearance is a common allowance for hangers, insulation and access; your project's services brief will say what yours is.

The import and export icons next to **Add Clash Set** save the clash sets themselves, without results, as a JSON file. Keep one in the project folder, so every check runs the same way.

### Run the check

1. Set **Export Path** to `clash/kmu-clashes.json`.
2. Click **Execute IFC Clash**.

Both sets run in a fraction of a second for the reference building. Bonsai saves the results and lists them at the bottom of *Clash Sets*, for the highlighted clash set.

| Clash set | Clashes | What they are |
| --- | --- | --- |
| Services vs structure | 1 | The SA-02 branch through beam BE-300x500: a pierce of 200 mm |
| Services clearance | 6 | Every duct run is 80 mm below a slab, less than 100 mm: SA-01's two segments and bend under the Level 2 slab, SA-02's main run and branch under the Level 1 slab. And the branch passes through the beam |

That's seven results, but only six problems: the branch and the beam appear in both sets. These figures are with **Tolerance** at 2 mm and **Check All** off, the defaults. With **Check All** on, Bonsai keeps looking for the worst point of each clash, and the same branch reports a pierce of 300 mm instead of 200 mm. Compare depths only between runs with the same settings.

![Screenshot 40-05 · The clearance results under Clash Sets](../images/40-05-clash-results.png)

The clearance result is the more useful one here. The consultant ran the ducts as high as possible, which is usually right, but left no room for hangers. Either the ducts drop by 20 mm, or the team agrees that 80 mm is enough for this duct size.

### Review a clash

In *Clash Sets*, highlight the clash set, select a clash in the results list, and click **Select Clash**: the element from your model is selected and the view zooms to the clash point, with the clash type and depth drawn in the Viewport, here *Pierce 200mm*. The linked model is selected as a whole, because its elements aren't separate objects. The icon next to **Select Clash** hides the marker again; the tick box on each row is a reviewed flag for your own use, and isn't saved.

![Screenshot 40-06 · Select Clash on the beam and the SA-02 branch, in X-ray](../images/40-06-clash-in-view.png){ width="560" }

### Grouping

On a real project, one duct run can cause hundreds of clashes. **Smart Clash Manager**, in the *Clash Manager* panel, groups nearby clashes into one issue each. At this version it needs the Python package *scikit-learn*, which isn't installed with Bonsai, and fails with `No module named 'sklearn'` without it. Listed as [E-18](../../appendices/upstream-errata.md). [40.1 Smart clash grouping](1-smart-clash-grouping.md) shows how to install it, and what the grouping makes of the reference building's clashes.

## Track the issues with BCF

### Clashes to topics

1. In *Clash Detection › Clash Sets*, tick **Create Snapshots**.
2. Set **Export Path** to `clash/kmu-clashes.bcf`, and click **Execute IFC Clash**.

Each clash becomes a topic, with a viewpoint looking at the clash point and a 480 × 270 snapshot. Bonsai writes one BCF file per clash set: `kmu-clashes.bcf` for the first set, and `kmu-clashes.bcf.1` for the second. Rename the second to `kmu-clashes-clearance.bcf` if you want to open it elsewhere.

!!! note "Snapshots change your scene"
    To render the snapshots, Bonsai adds a camera named *IFC Clash Camera*, makes it the scene camera, turns X-ray on and sets the render resolution to 480 × 270. Afterwards, switch the Viewport back from the camera view (++numpad-0++), and reset the resolution in *Output Properties* if you render.

### Edit a topic

1. Open **Quality and Coordination › Collaboration › BCF Project** and click **Load Project**. Choose `clash/kmu-clashes.bcf`.
2. Set **Author Email** to your address, here `architect@example.com`. Bonsai uses it for every topic and comment you add.

The clash set's one topic is titled with the two elements: *IfcBeam/BE-300x500 and IfcDuctSegment/SA-02 branch*. Make it an issue someone can act on: click the topic's pencil, fill in the fields below, and click the tick to save.

| Field | Value |
| --- | --- |
| Title | SA-02 branch through beam BE-300x500 |
| Description | The SA-02 branch crosses grid line B through the beam at +3.600. Reroute it below the beam, or agree a penetration with the structural engineer. |
| Type | Clash |
| Status | Open |
| Priority | High |
| Assigned To | mep@example.com |
| Due Date | 2027-01-15 |

![Screenshot 40-07 · The edited topic, with its viewpoint](../images/40-07-bcf-topic.png){ width="610" }

Type, status and priority are free text in BCF 2.1. Agree a short list with the team, such as *Open*, *In progress*, *Resolved*, *Closed*, so everyone's tools can filter on them.

To comment, expand **BCF Comments**, type a comment and click **Add Comment**. Tick **Has Related Viewpoint** first to tie it to the current viewpoint:

> Beam soffit is +3.280. Can the branch drop below it here, or split into two branches from the main run?

To go to the problem, choose the topic's viewpoint in **BCF Viewpoints** and click the scene icon (**Activate BCF Viewpoint**). Bonsai creates a camera named *Viewpoint* at the saved position, looks through it, and selects the beam. This is how the consultant will see the issue in their own tool.

### Raise your own topic

Not every issue comes from a clash check, and the six clearance results deserve one topic, not six:

!!! bug "Add Viewpoint fails with grids or links visible"
    **Add Viewpoint**, in step 3 below, stores the GlobalIds of every visible element, and fails with an `AttributeError` on visible grid axes and on a linked model, neither of which has a GlobalId. The viewpoint is still added, with its camera, snapshot and selection, but without the visibility list. So hide the grid axes and unload the link *before* step 3, and show them again afterwards. Listed as [E-19](../../appendices/upstream-errata.md).

1. Set up the view: orbit to the ground floor ceiling, and select the Level 1 slab. Hide the grid axes and unload the services link.
2. Click **+** next to the topics list. Edit the new topic: title *Ducts 80 mm below slabs, 100 mm required*, type *Request*, status *Open*, priority *Normal*, assigned to `mep@example.com`, due date `2027-01-15`, and this description:

    > All supply air runs on the ground floor and Level 1 are 80 mm below the slab soffit. The services brief asks for 100 mm for hangers and insulation.

3. Click the **+** next to **BCF Viewpoints** to save the current view, selection and a full-size snapshot as a viewpoint.
4. Show the grid axes again, and reload the link.

### Save and send

Give the BCF project a name first: in *BCF Project*, set **Name** to *KMU coordination*. Then click **Save Project As...**, choose `bcf/kmu-coordination.bcf`, and send it to the consultant with the models it refers to. The file is in the repository: [`kmu-coordination.bcf`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/bcf/kmu-coordination.bcf). Reloaded, it has the project name *KMU coordination* and both topics, with their title, description, status, priority, assignee, due date, the comment and one viewpoint each. To check the viewpoints, start a new session, open the IFC with the services link, load the BCF and activate each topic's viewpoint: the camera should move and the beam, or the slab, should be selected. The comment's viewpoint should do the same.

![Screenshot 40-08 · In a new session, the topic's viewpoint and the comment's viewpoint restore the same camera and selection](../images/40-08-two-viewpoint-routes.png){ width="900" }

The consultant opens the BCF in their tool (BIMcollab Zoom, Solibri, Navisworks and Revit add-ins all read BCF 2.1), replies, changes the status, and sends it back, or pushes it to a shared issue server that speaks the BCF API. Load their file in Bonsai to see the replies. Topics keep their GUIDs throughout, so the same issue stays the same issue. Three rules keep round trips working:

- **One BCF file per exchange**, named with the date, such as `kmu-coordination-2027-01-08.bcf`.
- **Don't renumber or regenerate GlobalIds** in either model between exchanges, or the viewpoints stop finding their elements.
- **Close topics, don't delete them**, so the history of decisions survives.

## Review the set in Bonsai Viewer

Studio is the right place to link a model you're designing against, run the clash check and write the BCF. For looking at the whole set, in a meeting or on a model too big to edit, use the Viewer: it opens every discipline's model as is, without turning each element into a Blender object, and never changes a file.

1. In Studio, save your model with **Save IFC Project As** as `40-federated.ifc`, in the folder that has `disciplines/` in it. The Viewer reads files from disk, so unsaved changes don't reach it.
2. Start Bonsai Viewer and click **New Project**.
3. Click **Add Model › Add IFC File** and choose `40-federated.ifc`. Then click **Add Model › Add IFC File** again and choose `disciplines/kmu-mep.ifc`.
4. Both models land in the same place without any adjustment, because both carry the same map conversion. Open **Model Settings** (the gear on the Models panel) and, on the **Model** tab, select each model in turn: both show the same **Easting** and **Northing**. If a consultant's model ever arrives somewhere else, this is where you see why.
5. On the **Federation** tab, look at **Federated False Origin**. The Viewer filled it in when the first model loaded, with a point of that model in map coordinates and the rotation of grid north, so the view stays precise. Change it to the agreed origin, X `456500` and Y `5428500` (metres), so measurements and the view are relative to a round point everyone knows.
6. In the Models panel, right-click empty space, **Add Group**, and make two groups, *Architecture* and *Services*. Drag each model into its group.
7. Find the clearance problem: click the SA-02 main duct and press ++f++ to frame it. To see it in section, press ++k++, click a wall that runs across the duct, and press ++esc++.
8. Press ++l++ and click once on the top of the duct: the laser measure shows the gap to the slab above, 80 mm.
9. Frame a view that shows both duct runs, click **Set Home**, then **Save Project** › **Save Local** as `kmu-coordination.ifcfed` in the project folder.

The project file holds the two model paths, the groups, the false origin and the home view, so anyone with the same folder opens the same review. Keep it with the BCF file you sent: next round, replace the models, open the project and check each topic against the new versions.

!!! note "Clashes and BCF in the Viewer"
    The Viewer's **Clash** and **Issues** panels are placeholders in 0.9.0post1. When they arrive, the clash check and the BCF round trip in this chapter will be possible in the Viewer too, and this section will cover them.

## The coordination panels in full

### Links

**Link IFC** opens a file browser with these options in its sidebar:

| Option | What it does |
| --- | --- |
| **Use Relative Path** | Stores the path relative to your IFC file. Off by default |
| **Use Cache** | Keeps a `.cache.blend` next to the linked file, so it loads faster next time. On by default |
| **False Origin Mode** | As when opening a file ([Chapter 12](../../part-2-project-setup/12-georeferencing.md)): *Automatic*, *Manual* (with **False Origin** and **Project North**) or *Disabled* |
| **Query** | Which elements to load, as a selector query. Empty means `IfcElement`, minus proxies, spatial elements and openings |

Each link row has the **georeferencing indicator**, the file path, and toggles for **selectability** (arrow), **wireframe** (cube) and **visibility** (eye). While a link is unloaded, the row has a **chain** icon to load it again. *Object Culling Enabled* appears when Bonsai is hiding small linked objects to keep the Viewport fast.

Below the list, after an **Explore Tool** right-click: the element's attributes, its property sets, its type's property sets, and the **append** icon. Before that, it reads *No Object Queried with Explore Tool*.

### Clash Sets

| Control | What it does |
| --- | --- |
| **Add Clash Set**, import, export | Adds a set; loads or saves all sets as JSON |
| The list | The clash sets. Click one to edit it |
| **Name** and **X** | Renames or removes the set |
| **Mode** | **Intersection** (protrusions and pierces), **Collision** (any contact) or **Clearance** (closer than a distance) |
| **Tolerance** | Intersection only: overlaps smaller than this are ignored. 2 mm by default |
| **Allow Touching** | Collision only: surfaces that only touch don't count |
| **Clearance** | Clearance only: the minimum distance. 10 mm by default |
| **Check All** | Intersection and clearance: keeps checking every triangle to report the worst point of each clash, instead of stopping at the first. Slower |
| **Group A**, **Group B** | **+** adds a source: a file path (or the folder icon) and a mode, **All Elements**, **Include** or **Exclude**. Include and exclude show a **Filter** with search groups. **X** removes the source |
| **Create Snapshots** | Writes a BCF file with a viewpoint and snapshot per clash |
| **Export Path** | Where to save results: `.json` for Bonsai's results, `.bcf` for BCF |
| **Execute IFC Clash** | Runs every clash set |

**The results**, at the bottom of the panel, for the highlighted clash set: *N Clashes Found*, with a **trash** icon that unloads them (*Clashes Are Not Loaded*). The list shows **#**, **Group A Element**, **Group B Element**, **Type** (protrusion, pierce, collision or clearance) and a tick box you can use to mark clashes as reviewed; it isn't saved. **Select Clash** selects and zooms to the highlighted clash; the eye icon hides its marker.

### Clash Manager

The panel itself is empty at this version. **Smart Clash Manager**, inside it, groups a results file's clashes by distance: choose the results file and an output file, set **Smart Clash Grouping Max Distance** (3 m), and click **Smart Group Clashes**. **Load Smart Groups for Active Clash Set** lists the groups; **Select Smart Group** selects a group's elements. It needs *scikit-learn* (see above).

### BCF Project

With no project loaded: **New Project**, **Load Project** and **BCF Version** (*v3.0*, the default for new projects, or *v2.1*). Once loaded:

- **Save Current Project**, **Save Project As...** and the cross to close it.
- **BCF Version** of the loaded project, **Project Name** and **Author Email**.
- The **topics** list, with **+** and minus. The pencil on the highlighted topic makes it editable: **Description**, **Type**, **Status**, **Priority**, **Stage**, **Assigned To** and **Due Date**. Below them, the creation (or last modified) date and author.
- **BCF Viewpoints**: a drop-down of the topic's viewpoints, with the scene icon (**Activate BCF Viewpoint**), **+** (adds the current view) and **X**.

### BCF Metadata

The topic's links to other files and topics, each with **+** fields at the bottom and an **X** on each item:

- **Header Files**: the IFC files the topic refers to, with date, IFC project and spatial element. A globe opens a URL; refresh loads an IFC file from the BCF; folder extracts a file stored inside the BCF.
- **Reference Links**: web links.
- **Labels**: free-text tags.
- **BIM Snippet**: a file with part of a model or data, its type and schema.
- **Document References**: documents, stored in the BCF or linked, with descriptions.
- **Related Topics**: other topics in the project. *No topics to add as related.* if there are none.

### BCF Comments

**Comment Text Width** sets where comments wrap. Each comment shows its author and date (an asterisk if modified), a scene icon if it has a viewpoint, a **pencil** to edit and **X** to delete. At the bottom: the comment box, **Has Related Viewpoint** and **Add Comment**.

## Common problems

**The linked model is far away, or in the wrong place.**
: The two models don't share coordinates. Check both models' georeferencing and local origins.

**The link is missing when someone else opens your IFC.**
: The linked file isn't at the stored path for them. Keep both models in one project folder and link with relative paths.

**The linked model looks out of date.**
: Click **Reload**, then check an object you know has changed. **Use Cache** is an option of **Link IFC**, used when you first link; it isn't offered on reload. If a reload still shows the old geometry, the cache next to the linked file is stale: delete `kmu-mep.ifc.cache.blend` and its `.json` and `.sqlite` files, and reload.

**Every element clashes with everything.**
: The groups aren't filtered, so coverings, furniture and other non-structural elements are being checked. (Spaces and openings never are.) Include only what matters in group A.

**Execute IFC Clash says a source doesn't exist, or ignores your latest change.**
: Clash sources are absolute file paths, read from disk. Save the model, check the path, and run the check again.

**Activate BCF Viewpoint shows nothing selected.**
: The model doesn't contain the GlobalIds in the viewpoint: it's a different model, or the elements are in a linked file.

**The other tool can't open the second clash file.**
: It's named `.bcf.1`. Rename it to end in `.bcf`.

## Checkpoint

[`40-federated.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/40-federated.ifc): everything from Chapter 39 without the ducts, with a relative link to [`disciplines/kmu-mep.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/disciplines/kmu-mep.ifc). Keep the two files in the same arrangement for the link to work. The clash setup is in [`clash/kmu-clash-sets.json`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/kmu/clash/kmu-clash-sets.json): import it, then point the sources at your copies of the two files, as Bonsai needs absolute paths. The issues are in [`bcf/kmu-coordination.bcf`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/bcf/kmu-coordination.bcf).

## Next

[40.1 Smart clash grouping](1-smart-clash-grouping.md) groups nearby clashes into issues. Then [Chapter 41](../41-interoperability/index.md) looks at exchanging models with Revit, Archicad and other tools: what IFC carries between them, and what it doesn't.

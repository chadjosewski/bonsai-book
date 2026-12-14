# 37. Federating models

--8<-- "tested-on.md"

On a real project, nobody models everything in one file. The architect, the structural engineer and the services consultant each keep their own model, and each is the authority for its own elements. Coordination happens by bringing those models together, *federating* them, without anyone editing anyone else's work. In this chapter you'll swap Chapter 35's practice duct for the services consultant's model, linked into the architectural model as a read-only reference.

## Concepts

### Linking, not merging

| | Linking | Merging |
| --- | --- | --- |
| What happens | The other model is shown alongside yours, read-only | The other model's elements are copied into your file |
| Who owns the elements | Their author | You, from now on |
| When they update their model | Reload the link | Merge again, and remove the old copy |
| Use for | Day-to-day coordination | One-off handovers, or combining models for a deliverable ([Chapter 38](38-merging-and-patching.md)) |

Link by default. A merged copy goes stale the moment its author saves a new version.

### True coordinates

Linked models line up only if they share coordinates. The reference building is georeferenced ([Chapter 10](../part-2-project-setup/10-georeferencing.md)): its local origin sits at easting 456 500, northing 5 428 500 in EPSG:25832. The consultant's model uses the same map conversion and the same local origin, so both land in the same place. Agree on this before anyone starts modelling. Fixing coordinates afterwards is a patching job ([Chapter 38](38-merging-and-patching.md)).

## The consultant's model

[`kmu-mep.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/disciplines/kmu-mep.ifc) is the mechanical consultant's model. It has two supply air systems:

| System | Storey | Elements |
| --- | --- | --- |
| SA-01 Supply air | Level 1 | The run from Chapter 35: two segments and a bend |
| SA-02 Supply air | Ground Floor | A main run along the north of the shop at +3.600, and a branch running south across grid line B |

It's made from the architectural model by a script, [`make_mep.py`](https://github.com/cjosewski/bonsai-book/blob/main/project/scripts/make_mep.py), using the extraction you'll meet in [Chapter 38](38-merging-and-patching.md). On a real project it would arrive from the consultant.

Save it in a `disciplines/` folder next to your IFC.

It's a geometry and systems exchange. Each duct has its ports (twelve in all), but the ports aren't connected to each other: the file has no port connections, so software can't trace the air from one segment to the next, even though the segments belong to the same system and look continuous. Belonging to a system isn't the same as being connected. If you need to trace or size the network, ask the consultant for connected ports, and check a delivered file by following one route from end to end.

## Remove the architect's duct

If you're starting here, open [`36-handover.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/36-handover.ifc).

The services are the consultant's now, so the duct you modelled in Chapter 35 has to go, or it would appear twice.

1. Select the two duct segments and the bend, and delete them with ++x++.
2. In **Services and Systems › Systems**, remove **SA-01 Supply air** with its **X**.
3. In **Quality and Coordination › Purge Data**, click **Purge Unused Types**. Bonsai removes the duct and bend types, which no element uses any more.

## Link the model

1. In **Project Overview › Links**, click **Link IFC**.
2. Choose `disciplines/kmu-mep.ifc`. In the file browser's sidebar, tick **Use Relative Path**, and leave **Use Cache** on and **False Origin Mode** at *Automatic*.
3. Click **Link IFC**.

The ducts appear in the Viewport, in place: SA-01 under the Level 2 slab, SA-02 in the ground floor ceiling.

![Screenshot 37-01 · The linked ducts with the architectural structure, walls and slabs hidden](images/37-01-linked-services.png){ width="560" }

The SA-02 branch runs straight through the beam on grid line B. That's the clash you'll find properly in [Chapter 39](39-clash-detection/index.md).

### What linking stores

- **In your IFC**, the link is a document reference: an `IfcDocumentInformation` whose **Scope** is `LINKED_MODEL`, and an `IfcDocumentReference` under it whose **Location** holds the path, `disciplines/kmu-mep.ifc`. If you look in the file for the path, look at the reference, not the document information. Anyone opening your file in Bonsai gets the link too, if the linked file is where the path says. The path is relative to your IFC, so if you move or copy your IFC without its `disciplines/` folder, the link breaks.
- **Next to the linked file**, Bonsai writes a cache: `kmu-mep.ifc.cache.blend` with the geometry, plus `.json` and `.sqlite` files with its placement and data. The next load is fast. Don't commit the cache to version control; the reference project's `.gitignore` excludes it.

![Screenshot 37-03 · The model and its disciplines folder copied to a new place, and the link loading from there](images/37-03-portable-link-folder.png){ width="900" }

## Work with the link

The links list has a row per model, with toggles for selectability, wireframe and visibility. Above it, for the highlighted link:

| Icon | Does |
| --- | --- |
| Pencil | Move the linked model, by editing its location |
| Magnifier | Find an element of the linked model by its GlobalId |
| Object | Select the link's handle, the empty that places the whole model |
| Unlink chain | Unload it, keeping the link |
| Refresh | Reload, after the consultant sends a new version |
| X | Remove the link |

Linked elements aren't Blender objects you can select and edit: the whole model is one block of geometry. To find out what something is, **query** it:

1. Choose the **Explore Tool** in the toolbar.
2. Right-click the SA-02 branch.

The Links panel lists the element's attributes and properties, and its type's:

![Screenshot 37-02 · The queried SA-02 branch: class, name and material](images/37-02-links-query.png){ width="610" }

The append icon above the attributes copies the queried element into your model, should you need one.

!!! note "The georeferencing indicator"
    The icon at the start of the link's row is meant to show whether the linked model's coordinate system matches yours. With **Use Relative Path**, it shows *No Georef* even when both models are georeferenced: Bonsai looks for the cache relative to Blender's working folder rather than your IFC. The model is still placed correctly. Listed as [E-15](../appendices/upstream-errata.md).

## Review the set in Bonsai Viewer

Studio is the right place to link a model you're designing against. For looking at the whole set, in a meeting or on a model too big to edit, use **Bonsai Viewer** ([Chapter 2.1](../part-1-foundations/02-installation/1-bonsai-viewer.md)): it opens every discipline's model as is, without turning each element into a Blender object, and never changes a file.

1. In Studio, save your model with **Save IFC Project As** as `37-federated.ifc`, in the folder that has `disciplines/` in it. The Viewer reads files from disk, so unsaved changes don't reach it.
2. Start Bonsai Viewer and click **New Project**.
3. Click **Add Model › Add IFC File** and choose `37-federated.ifc`. Then click **Add Model › Add IFC File** again and choose `disciplines/kmu-mep.ifc`.
4. Both models land in the same place without any adjustment, because both carry the same map conversion. Open **Model Settings** (the gear on the Models panel) and, on the **Model** tab, select each model in turn: both show the same **Easting** and **Northing**. If a consultant's model ever arrives somewhere else, this is where you see why.
5. On the **Federation** tab, look at **Federated False Origin**. The Viewer filled it in when the first model loaded, with a point of that model in map coordinates and the rotation of grid north, so the view stays precise. Change it to the agreed origin, X `456500` and Y `5428500` (metres), so measurements and the view are relative to a round point everyone knows.
6. In the Models panel, right-click empty space, **Add Group**, and make two groups, *Architecture* and *Services*. Drag each model into its group.
7. Click the SA-02 branch and press ++f++ to frame it: it runs straight through the beam on grid line B, the clash [Chapter 39](39-clash-detection/index.md) finds.
8. Press ++l++ and click once on the top of the SA-02 main run: the laser measure shows the gap to the slab above, 80 mm, which Chapter 39's clearance check flags.
9. Frame a view that shows both duct runs, click **Set Home**, then **Save Project** › **Save Local** as `kmu-coordination.ifcfed` in the project folder.

The project file holds the two model paths, the groups, the false origin and the home view, so anyone with the same folder opens the same review. Next round, replace the models and open the project again.

!!! note "Clashes and BCF in the Viewer"
    The Viewer's **Clash** and **Issues** panels are placeholders in 0.9.0post1. Until they arrive, run the clash check ([Chapter 39](39-clash-detection/index.md)) and the BCF round trip ([Chapter 40](40-bcf.md)) in Studio.

## The Links panel in full

**Link IFC** opens a file browser with these options in its sidebar:

| Option | What it does |
| --- | --- |
| **Use Relative Path** | Stores the path relative to your IFC file. Off by default |
| **Use Cache** | Keeps a `.cache.blend` next to the linked file, so it loads faster next time. On by default |
| **False Origin Mode** | As when opening a file ([Chapter 10](../part-2-project-setup/10-georeferencing.md)): *Automatic*, *Manual* (with **False Origin** and **Project North**) or *Disabled* |
| **Query** | Which elements to load, as a selector query. Empty means `IfcElement`, minus proxies, spatial elements and openings |

Each link row has the **georeferencing indicator**, the file path, and toggles for **selectability** (arrow), **wireframe** (cube) and **visibility** (eye). While a link is unloaded, the row has a **chain** icon to load it again. *Object Culling Enabled* appears when Bonsai is hiding small linked objects to keep the Viewport fast.

Below the list, after an **Explore Tool** right-click: the element's attributes, its property sets, its type's property sets, and the **append** icon. Before that, it reads *No Object Queried with Explore Tool*.

## Common problems

**The linked model is far away, or in the wrong place.**
: The two models don't share coordinates. Check both models' georeferencing and local origins.

**The link is missing when someone else opens your IFC.**
: The linked file isn't at the stored path for them. Keep both models in one project folder and link with relative paths.

**The linked model looks out of date.**
: Click **Reload**, then check an object you know has changed. **Use Cache** is an option of **Link IFC**, used when you first link; it isn't offered on reload. If a reload still shows the old geometry, the cache next to the linked file is stale: delete `kmu-mep.ifc.cache.blend` and its `.json` and `.sqlite` files, and reload.

## Checkpoint

[`37-federated.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/37-federated.ifc): everything from Chapter 36 without the ducts, with a relative link to [`disciplines/kmu-mep.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/disciplines/kmu-mep.ifc). Keep the two files in the same arrangement for the link to work.

## Next

[Chapter 38](38-merging-and-patching.md) goes the other way: combining models into one file, and fixing files with IfcPatch.

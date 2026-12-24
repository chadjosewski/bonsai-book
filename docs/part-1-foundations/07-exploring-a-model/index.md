---
shots:
- id: 07-01
  file: ../images/07-01-fzk-haus-opened.png
  kind: ui
  size: [1920, 1027]
  status: recipe
  checkpoint: 09-project-setup
  crop: [0, 0, 3840, 2054]
  wait: 5
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        C.restore_panels()
        C.tab("PROJECT")
        C.properties_width(610)
        C.pscroll(-3000)
        C.view((6, 5, 2), azimuth=33, elevation=35, distance=21, overlays=True)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 07-02
  file: ../images/07-02-project-info.png
  kind: ui
  size: [1224, 770]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 205, 3840, 590]
  wait: 5
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        C.restore_panels()
        C.tab("PROJECT")
        C.properties_width(610)
        C.pscroll(-3000)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 07-03
  file: ../images/07-03-spatial-decomposition-with-a-storey-active.png
  kind: ui
  size: [612, 840]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 600, 3840, 1440]
  annotate:
    items:
    - box: [349, 556, 387, 592]
  wait: 5
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        import ifcopenshell.util.element as E
        for element in tool.Ifc.get().by_type("IfcElement"):
            obj = tool.Ifc.get_object(element)
            container = E.get_container(element)
            if obj and (not container or container.Name != "Erdgeschoss"):
                obj.hide_set(True)
        for space in tool.Ifc.get().by_type("IfcSpace"):
            obj = tool.Ifc.get_object(space)
            if obj:
                obj.hide_set(True)
        C.select(by_name("IfcWindow", "EG-Fenster-1"))
        p = bpy.context.scene.BIMSpatialDecompositionProperties
        storey = next(e for e in tool.Ifc.get().by_type("IfcBuildingStorey") if e.Name == "Erdgeschoss")
        p.active_container_index = next(i for i, c in enumerate(p.containers) if c.ifc_definition_id == storey.id())
        C.restore_panels()
        C.tab("PROJECT")
        C.properties_width(610)
        C.pscroll(-3000)
        C.view((6, 5, 1), azimuth=20, elevation=40, distance=24, overlays=True)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 07-04
  file: ../images/07-04-ground-floor-isolated.png
  kind: ui
  size: [760, 550]
  status: recipe
  checkpoint: 09-project-setup
  crop: [1240, 580, 2760, 1680]
  wait: 5
  setup_from: 07-03
- id: 07-06
  file: ../images/07-06-attributes.png
  kind: ui
  size: [1224, 686]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 205, 3840, 548]
  wait: 5
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        C.select(by_name("IfcWindow", "EG-Fenster-1"))
        C.restore_panels()
        C.tab("OBJECT")
        C.properties_width(610)
        C.pscroll(-3000)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 07-09
  file: ../images/07-09-property-sets-of-an-external-wall.png
  kind: ui
  size: [1224, 570]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 1010, 3840, 1295]
  wait: 5
  teardown: 'import bonsai.bim.module.pset.data as D

    D.is_expanded.clear()   # pset ids are per file'
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        import ifcopenshell.util.element as E
        wall = by_name("IfcWall", "Wand-Ext-ERDG-1")
        C.select(wall)
        sets = E.get_psets(tool.Ifc.get_entity(wall))
        import bonsai.bim.module.pset.data as D
        for name, expanded in {'AC_Pset_Name': False, 'ArchiCADProperties': False, 'Pset_WallCommon': True}.items():
            D.is_expanded[sets[name]["id"]] = expanded
        C.restore_panels()
        C.tab("OBJECT")
        C.properties_width(610)
        C.pscroll(-3000)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 07-10
  file: ../images/07-10-quantity-sets.png
  kind: ui
  size: [1224, 1186]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 1285, 3840, 1878]
  wait: 5
  teardown: 'import bonsai.bim.module.pset.data as D

    D.is_expanded.clear()   # pset ids are per file'
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        import ifcopenshell.util.element as E
        wall = by_name("IfcWall", "Wand-Ext-ERDG-1")
        C.select(wall)
        sets = E.get_psets(tool.Ifc.get_entity(wall))
        import bonsai.bim.module.pset.data as D
        for name, expanded in {'AC_Pset_Name': False, 'ArchiCADProperties': False, 'Pset_WallCommon': False, 'ArchiCADQuantities': False, 'BaseQuantities': True}.items():
            D.is_expanded[sets[name]["id"]] = expanded
        C.restore_panels()
        C.tab("OBJECT")
        C.properties_width(610)
        C.pscroll(-3000)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 07-08
  file: ../images/07-08-spatial-container.png
  kind: ui
  size: [1224, 210]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 813, 3840, 918]
  wait: 5
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        C.select(by_name("IfcWall", "Wand-Ext-ERDG-1"))
        C.restore_panels()
        C.tab("OBJECT")
        C.properties_width(610)
        C.pscroll(-3000)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 07-07
  file: ../images/07-07-a-type-in-local-view.png
  kind: ui
  size: [1300, 1027]
  status: recipe
  checkpoint: 09-project-setup
  crop: [0, 0, 2600, 2054]
  wait: 5
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        door_type = by_name("IfcDoorType", "Eingangstür")
        # Show the IfcTypeProduct collection, as clicking its eye does.
        def layer(parent, name):
            if parent.name == name:
                return parent
            return next((found for child in parent.children if (found := layer(child, name))), None)
        layer(bpy.context.view_layer.layer_collection, "IfcTypeProduct").hide_viewport = False
        C.select(door_type)
        C.restore_panels()
        C.tab("OBJECT")
        C.properties_width(610)
        win, area, region = C.v3()
        with bpy.context.temp_override(window=win, area=area, region=region):
            bpy.ops.view3d.localview(frame_selected=True)
        outliner = C._area("OUTLINER")
        with bpy.context.temp_override(window=win, area=outliner, region=C._region(outliner)):
            bpy.ops.outliner.show_active()
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 07-11
  file: ../images/07-11-materials-list.png
  kind: ui
  size: [1224, 566]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 357, 3840, 640]
  wait: 5
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        for obj in bpy.context.view_layer.objects:
            obj.select_set(False)
        bpy.context.view_layer.objects.active = None   # no Placement or Object Materials panels
        C.restore_panels()
        C.tab("GEOMETRY")
        C.properties_width(610)
        bpy.ops.bim.load_materials()
        p = bpy.context.scene.BIMMaterialProperties
        bpy.ops.bim.expand_material_category(category="Uncategorised")
        material = next(m for m in tool.Ifc.get().by_type("IfcMaterial") if m.Name.startswith("Leichtbeton"))
        p.active_material_index = next(i for i, m in enumerate(p.materials) if m.ifc_definition_id == material.id())
        C.pscroll(-3000)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 07-12
  file: ../images/07-12-derived-coordinates.png
  kind: ui
  size: [1224, 568]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 546, 3840, 830]
  wait: 5
  teardown: C.restore_panels()
  setup: |
    import os, urllib.request
    # AC20-FZK-Haus, downloaded as chapter 7 does. Load Project replaces the screen, so the rest
    # of the setup runs in after(), once the new session is in place.
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def by_name(ifc_class, name):
        return tool.Ifc.get_object(next(e for e in tool.Ifc.get().by_type(ifc_class) if e.Name == name))


    def after():
        C.select(by_name("IfcWall", "Wand-Ext-ERDG-1"))
        C.restore_panels()
        C.open_panels(["BIM_PT_derived_coordinates"], {"BIM_PT_derived_coordinates"})
        C.tab("GEOMETRY")
        C.properties_width(610)
        C.pscroll(-3000)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [4 · Inspecting a building in plan, section and 3D](../../v1-5-part-01/004.md).

# 7. Exploring an IFC model

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Before you build a model, learn to read one. This is also the skill you'll use most if you coordinate or check other people's work. In this chapter you'll open a real IFC model, find out what schema it uses, move around its spatial structure, and look up any element's class, attributes, properties, quantities, location, type and material.

Along the way, every button in the panels you visit is described, including the ones that change the model. You won't press those yet, but you'll know what they are when later chapters use them.

## Get the sample model

We'll use **AC20-FZK-Haus**, a small two-storey house published by the Karlsruhe Institute of Technology and widely used as an IFC test file. Its names and properties are in German, which is good practice, because real projects often arrive in languages you don't read.

[Download AC20-FZK-Haus.ifc](../../downloads/AC20-FZK-Haus.ifc){ .md-button .md-button--primary download="AC20-FZK-Haus.ifc" }

The button downloads the file (about 2.5 MB) straight from this book. Save it somewhere you'll find it again, such as a `Bonsai samples` folder in your Documents. The model is published by KIT on the IFC Wiki, where you can also [get the original](https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc).

For more sample files, see the [OSArch AEC Open Data directory](https://wiki.osarch.org/aec-open-data-directory/).

## Open the model

1. Start Blender with Bonsai installed.
2. Choose **File › Open IFC Project**.
3. Browse to `AC20-FZK-Haus.ifc` and click **Open IFC Project**.

The house appears in the 3D Viewport. If it's off-screen, hover over the Viewport and press ++home++.

![Screenshot 07-01 · AC20-FZK-Haus just opened in Bonsai](../images/07-01-fzk-haus-opened.png)

### Options in the Open dialog

The file browser's right-hand sidebar has three options above the file details from [Chapter 5](../05-interface/index.md#the-open-ifc-project-file-browser). You won't need them for FZK-Haus, but they matter for large or awkward files:

| Option | Default | What it does |
| --- | --- | --- |
| **Enable Advanced Mode** | Off | Instead of loading the file straight away, shows the advanced load settings below, so you can choose what to load and how |
| **Should Start Fresh Session** | On | Clears the current Blender scene before loading. Turn it off to load an IFC into the scene you already have. It can't be combined with **Use Relative Path** |
| **Import Without IFC Data** | Off | Loads shapes only, as plain Blender objects, the same as **File › Import › IFC (Geometry Only)** |

### Advanced load settings

With **Enable Advanced Mode** on, the file isn't loaded yet. Instead, *Project Overview › Project Info* shows these settings, and nothing happens until you click **Load Project Elements** at the bottom:

| Setting | Default | What it does |
| --- | --- | --- |
| **Filter Mode** | None | Loads only part of the model. **Decomposition**, **IFC Class** and **IFC Type** show a checklist of storeys, classes or types to tick, with buttons to tick or untick them all. **Whitelist** and **Blacklist** take a query that elements must, or mustn't, match |
| **Filter Spatial Elements** | Off | When filtering, also leaves out storeys and spaces that hold none of the loaded elements |
| **CPU Multiprocessing** | On | Uses all your processor's cores to build the geometry |
| **Clean Meshes** | Off | Merges the triangles that geometry is loaded as into four-sided faces where it can |
| **Load Geometry** | On | Turn off to load only the data, with no shapes |
| **Merge Materials by Colour** | Off | Combines Blender materials that have the same colour into one |
| **Load Indexed Maps** | Off | Loads texture coordinates and vertex colours stored in the file. Slow |
| **Geometry Library** | Hybrid CGAL-OCC | The geometry engine. **OpenCASCADE** is the most stable and accurate, **CGAL** the fastest, **CGAL Simple** skips Boolean cuts, and the default tries CGAL first and falls back to OpenCASCADE |
| **Deflection Tolerance** and **Angular Tolerance** | 0.05 and 0.5 | How finely curved surfaces are divided into flat faces. Smaller is smoother and slower |
| **Void Limit** | 30 | Elements with more openings than this are loaded without them, and listed in the *Opening Cuts Skipped* warning from [Chapter 5](../05-interface/index.md#warnings-at-the-top-of-properties) |
| **Style Limit** | 300 | If the file has more surface styles than this, they're merged |
| **Distance Limit** | 1000 m | Coordinates further than this from the origin count as "far away" when Bonsai decides whether a false origin is needed |
| **False Origin Mode** | Automatic | How Bonsai deals with models far from the origin. **Automatic** detects large coordinates and shifts the model near the origin for display. **Manual** lets you type the **False Origin** and **Angle to Grid North** yourself. **Disabled** shows the model at its real coordinates. [Chapter 12](../../part-2-project-setup/12-georeferencing.md) explains why this matters |
| **Element limit** | Load Everything | **Load Subset of Elements** loads only a range of elements, set by an offset and a count. Useful for opening part of a very large file to look at it |

Files with more than 30,000 elements show a **Large Model** warning here. [Chapter 95](../../part-14-specialist-domains/95-large-models.md) covers working with them.

## Check the schema first

Open *Properties › Project Overview › Project Info*. The **Current Project** panel describes the open file.

![Screenshot 07-02 · Project Info showing the IFC4 schema](../images/07-02-project-info.png){ width="607" }

From the top:

| Row | What it shows |
| --- | --- |
| File name, with a pencil | The `.ifc` file's name. The pencil (**Enable Editing Header**) lets you edit the header fields below. A tick saves them and a cross cancels |
| **IFC Schema** | The schema version: IFC2X3, IFC4 or IFC4X3 |
| **MVD** | The model view definition, which says what the file was exported for, such as coordination or quantity take-off |
| **Author**, **Author Email**, **Organisation**, **Organisation Email**, **Authoriser** | Who made the file. Empty fields are left out until you edit the header |
| **Saved** | When the file was last saved. It reads **Saved\*** when you have unsaved changes |
| File path, with a folder icon | Where the file is. The folder button (**Select IFC File**) points the project at a different file on disk |

Always check the schema first. It decides what the model *can* contain. An IFC2X3 model lacks many IFC4 features, such as proper georeferencing, so if something seems to be missing, the schema may be why. Note which schema FZK-Haus uses. You'll need it for the exercise at the end of this chapter.

Under the current project is the **Git** panel, for keeping versions of the file. [Chapter 71](../../part-10-coordination-in-practice/71-git-and-revisions.md) covers it.

## The spatial structure

Open *Project Overview › Spatial › Spatial Decomposition*. It has three parts: a list of **containers** (the spatial tree), a row of tools, and a list of the **elements** in the highlighted container.

![Screenshot 07-03 · Spatial Decomposition with the ground floor active. The Isolate button is outlined](../images/07-03-spatial-decomposition-with-a-storey-active.png){ width="612" }

### The container list

The upper list is the spatial tree, the hierarchy of places from [Chapter 1](../01-bim-and-ifc.md#the-spatial-structure): project, site, building, storeys and spaces. Click a row to make it the **active container**. Each row shows:

- a triangle to expand or collapse it (++alt++-click to expand or collapse everything below it),
- an icon for its class (a globe for a site, a house for a building and so on),
- its **name**, and its **long name** if it has one,
- its **elevation**, for storeys.

The name, long name and elevation are live fields: double-click one to change it in the model. Changing a storey's elevation moves the storey. Leave them alone for now.

The magnifying glass at the bottom of the list filters it by name, long name or class.

The panel's header has two buttons of its own: an **eye**, which shows or hides the spatial elements' own shapes (such as space volumes), and a **padlock**, which locks all spatial elements so they can't be edited, removed or duplicated by accident.

### The controls above the container list

| Control | What it does |
| --- | --- |
| **Default: …** | The container that new elements are placed in. If none is set, it says *Warning: No Default Container* |
| Refresh (circling arrows) | Reloads the container list, if it's out of date |
| Class drop-down and **+** | Adds a new spatial element inside the active container, such as a storey inside a building. It asks for a name |
| **Set Default** | Makes the active container the default for new elements |
| Object icon (**Select Container**) | Selects the container itself in the Viewport. ++shift++-click adds it to the selection, ++alt++-click removes it |
| **X** (**Delete Container**) | Deletes the active container. You can't delete the project |

If **Container hide/show/isolate** is turned on in Bonsai's preferences ([Chapter 2](../02-installation.md#extras)), three more buttons appear here to isolate, show or hide whole containers.

### The element list and its tools

Below the container list, a line such as *IfcBuildingStorey > 38 Elements* tells you how many elements the active container holds.

Above the element list is a row of tools in three groups:

| Tools | What they do |
| --- | --- |
| **Isolate**, **Show**, **Hide** (two inward corners, open eye, closed eye) | Isolate, show or hide the elements of the highlighted row in the element list. ++alt++-click to act on everything listed |
| **Assign Container** (folder with arrow) | Moves the selected elements into the active container. Parts of an assembly are skipped |
| **Reference from Provided Structure** (chain links) | Records that the selected elements *serve* the active container without being contained in it, such as a stair that serves several storeys. ++alt++-click removes the reference |
| **Copy to Container** | Copies the selected elements into the active container, at the matching height. Useful for copying a wall to several storeys |
| **Select** (object icon) | Selects the element on the highlighted row |
| **Select Elements** (arrow) | Selects everything on the highlighted row: a whole class, a whole type, or one element. ++alt++-click selects everything listed, ++ctrl++-click only goes one level deep |

The two buttons under the tools change how the element list is arranged:

- The **grouping** drop-down chooses **Class > Type > Occurrence** (by class, then type, then each element), **Element Decomposition** (assemblies and their parts) or **Element Classification** (by classification reference).
- The **include children** toggle (a tree icon) decides whether elements in containers *inside* this one are counted too. With it on, a storey's count includes what's in its spaces.

Each row in the element list has a count on the right. Click a triangle to expand a row, or ++alt++-click to expand everything below it. The magnifying glass filters the list by name.

Try this:

1. Click the ground-floor storey ("Erdgeschoss") in the container list.
2. In the element list, click the `IfcDoor` row and note the count on it.
3. Click **Isolate**, the first button in the row of tools (outlined in Screenshot 07-03). Only the ground floor's doors are left in the Viewport.
4. Hold ++alt++ and click **Isolate** again. Now everything on the ground floor is shown, and everything else, including the attic storey and the roof, is hidden. You can see into the rooms from above, as in Screenshot 07-04.
5. Press ++alt+h++ over the Viewport to bring everything back.

![Screenshot 07-04 · The ground floor isolated: the attic and roof are hidden](../images/07-04-ground-floor-isolated.png){ width="760" }
6. Use the magnifying glass under the element list to filter it by name.

!!! tip
    **Select Elements** (the arrow) on the `IfcDoor` row selects every door on the storey. Combine it with ++shift+h++ over the Viewport (hide everything else) for the same view as Isolate.

## Look up an element

Click any wall in the Viewport. Its name shows at the top left of the Viewport, and the *Object Information* tab now describes it. The panels below are in the order they appear in the tab's *Object* sub-tab.

### Class and predefined type

The first panel has no header. It shows the element's **class**, for example `IfcWallStandardCase`, followed in square brackets by the **predefined type** if one is set. Click a roof and you'll see `IfcSlab[ROOF]`: a slab classified as a roof. A small chain icon before the class means the predefined type comes from the element's type rather than the element itself.

![Screenshot 07-05 · The roof's Object panel showing IfcSlab[ROOF]](../images/07-05-class-and-predefined-type-of-the-roof.png){ width="607" }

The buttons on the right:

| Button | What it does |
| --- | --- |
| **Select IFC Class** (arrow) | Selects every element of the same class. ++shift++-click also matches the predefined type |
| **Unlink Object** (broken chain) | Cuts the link between the Blender object and its IFC element. For advanced use only |
| **Enable Reassign IFC Class** (pencil) | Changes the class, for example from `IfcBuildingElementProxy` to `IfcFurniture`. Only offered where a change is possible |

Ask yourself whether the class is right. In a well-made model, a chair is `IfcFurniture`, not `IfcWall`, and there are very few `IfcBuildingElementProxy` elements. A quick class check tells you a lot about a model's quality.

### Attributes

The **Object Attributes** panel lists the fixed IFC fields: `GlobalId`, `Name`, `Description`, `Tag` and so on, plus a few that depend on the class, such as `OverallHeight` and `OverallWidth` for a window. Only attributes that have a value are listed. Check that `Name` holds something a person would use. A window's name should match the window mark on the drawings. If every window is called "Window", the data isn't much use.

![Screenshot 07-06 · A window's Object Attributes](../images/07-06-attributes.png){ width="607" }

Each value is also a button: click it to **select every element with the same value**. Click the `Name` of a window and every window with that name is selected. ++shift++-click removes matching elements from the selection instead, and for numbers, ++ctrl++-click shows the sum of that value across the selected elements.

**Edit** opens every attribute for editing, including the empty ones. In edit mode:

- **Save Attributes** writes your changes, and the **X** beside it cancels. ++alt++-click **Edit** or the **X** to start or stop editing on all selected elements at once.
- A magnifying glass beside a field lists the values already used in the model, to pick from.
- A round button beside an optional attribute empties it, so it's stored as having no value at all.
- A copy button beside a field copies that value to every selected element.
- Beside `GlobalId`, a refresh button generates a new ID. ++shift++-click does it for every selected element. You rarely need this.

### Type

The **Type** panel, just below Object Attributes, shows the element's construction type, such as `IfcWallType/Leichtbeton 102890359 300`.

| Button | What it does |
| --- | --- |
| **Select Type** (object icon) | Selects the type itself, showing it first if it's hidden |
| **Select Similar Type** (arrow) | Selects every visible occurrence of the same type, and copies a search query for them to the clipboard |
| **Duplicate Type** | Makes a copy of the type under a new name and assigns it to the selected elements |
| **Enable Editing Type** (pencil) | Assigns a different type. Pick a class and a type, then the tick |
| **Unassign Type** (X) | Removes the type from the selected elements. Their own data and shape stay |

If the element has no type, the panel says *No Relating Type*, with just the pencil to assign one. When the selected object is itself a type, the panel shows how many occurrences it has, with buttons to select them all, duplicate the type, and rename every occurrence by the [occurrence naming rule](../02-installation.md#model).

Types are kept in a collection called **`IfcTypeProduct`** in the Outliner, which is hidden in the Viewport by default. To look at a type on its own:

1. In the Outliner, click the eye icon on the **`IfcTypeProduct`** collection to show it.
2. Click a type in the Outliner.
3. Press ++numpad-slash++ for local view. Press it again to go back.

![Screenshot 07-07 · The entrance-door type in local view, with the IfcTypeProduct collection in the Outliner](../images/07-07-a-type-in-local-view.png)

Types whose occurrences vary in size, like most wall and slab types, usually have no geometry of their own (see [Chapter 1](../01-bim-and-ifc.md#types-and-occurrences)), so there may be nothing to see.

### Location

The **Spatial Container** panel, just below **Type** in the same *Object* sub-tab, shows which storey (or space) the element belongs to. It's only there for physical elements, annotations and grids: select a storey or a space and the panel disappears, because those *are* containers. Their place in the tree is in *Project Overview › Spatial › Spatial Decomposition*.

![Screenshot 07-08 · The wall's spatial container](../images/07-08-spatial-container.png){ width="607" }

| Button | What it does |
| --- | --- |
| **Select Container** (object icon) | Selects the storey or space itself |
| **Select Similar Container** (arrow) | Selects everything in the same container, including what's in spaces inside it. ++ctrl++-click only goes one level deep |
| **Enable Editing Container** (pencil) | Moves the element to a different container |
| **Remove Container** (X) | Takes the element out of its container. Only offered when it's contained directly |

Below, the panel lists any containers the element is **referenced** in, with an **X** to remove each reference, or says *No References Found*.

### Properties

Scroll down to **Property Sets**. Under *Occurrence Properties*, each set is a box with its name and properties.

- Sets starting `Pset_` are **standard** sets defined by IFC. Look for `Pset_WallCommon` on a wall. The standard defines properties such as `IsExternal` and `LoadBearing` for it, but a model only contains what its author filled in. On this wall in FZK-Haus, `Pset_WallCommon` holds just `ThermalTransmittance`.
- Any other name means a **custom** set defined by whoever made the model. FZK-Haus was exported from Archicad, so you'll also see sets like `ArchiCADProperties`.

![Screenshot 07-09 · Property sets of an external wall, with Pset_WallCommon expanded](../images/07-09-property-sets-of-an-external-wall.png){ width="607" }

The panel can have up to three groups:

- **Occurrence Properties**: sets on this element. If you've selected a type, this reads **Type Properties**.
- **Inherited Type Properties**, with a chain icon: sets on the element's type, which apply to every occurrence. You can't remove them from here. Change them on the type.

Each set's box has these controls:

| Control | What it does |
| --- | --- |
| Triangle | Expands or collapses the set |
| A number (only on shared sets) | How many elements share this exact set. Changing a shared set changes it for all of them. Click the number to give the selected elements their own copy first (**Unshare Pset**) |
| Pencil (**Enable Pset Editing**) | Edits the set's values. While editing, there's a field to add a new property to custom sets, a copy button beside each value to copy it to the selected elements, and a tick and a cross to save or cancel |
| Library icon | Shows the set follows a property set template. The magnifier beside it opens that template in *Project Setup › Property Set Templates*. A set with no template has a **Save Pset As Template** button instead |
| **X** | Removes the set |

As with attributes, each value is a button that **selects every element with the same value**, with ++shift++-click to deselect and ++ctrl++-click to sum numbers.

Above the sets, a drop-down and **+** add a new property set. The drop-down offers the standard sets that apply to this class, any templates in the project, and **bSDD** entries for adding properties from the buildingSMART Data Dictionary ([Chapter 26](../../part-4-data/26-classification-and-bsdd.md)). The magnifying glass in the panel header filters the shown properties by name or value.

!!! note "Some properties are hidden"
    By default, properties with no value aren't shown. To see them, turn off **Hide Empty Properties** in Bonsai's preferences ([Chapter 2](../02-installation.md#interface)).

### Quantities

Below Property Sets is **Quantity Sets**, which works the same way for measurements. In current IFC4 models the standard sets start with `Qto_`, such as `Qto_WallBaseQuantities`. Older exports, including this one, use the earlier name `BaseQuantities`, so recognise both. Whether a model has quantities, and whether they're current, depends on the software and person who made it.

![Screenshot 07-10 · Quantity sets, with BaseQuantities expanded](../images/07-10-quantity-sets.png){ width="607" }

At the bottom of the panel are the tools for recalculating them:

| Control | What it does |
| --- | --- |
| Rule drop-down | Which set of rules to calculate with, such as IFC4 base quantities |
| Round button (**Fallback To Other Calculators**) | If the chosen calculator can't work out a quantity, try the others |
| **Perform Quantity Take-off** | Calculates quantities for the selected elements, or for every element if none is selected |

[Chapter 34](../../part-6-model-to-site/34-quantity-takeoff.md) covers quantity take-off properly.

The rest of the *Object* sub-tab holds **Aggregates** and **Nest** (assemblies and their parts), **Classification References** ([Chapter 26](../../part-4-data/26-classification-and-bsdd.md)) and **Product Assignments**.

### Material

Open the *Geometry and Materials* tab.

**Object Materials** shows how the selected element uses materials. Its first row names the kind of material assignment: a single material, or a **layer set**, **profile set**, **constituent set** or **list**. The FZK-Haus wall uses a material layer set: one 300 mm layer of *Leichtbeton* (lightweight concrete). If the material comes from the element's type, the panel says **Inherited Material** with a chain icon.

For a layer set, the panel lists:

- the set's **Name** and **Description**,
- **Total Thickness\***, the sum of all the layers,
- the **Offset From Reference Line**, which says where the layers sit relative to the line the wall was drawn along,
- each layer, with its name and material. Click a material's name to select every element made of it.

The buttons beside the first row are a magnifier that finds the material set in the *Materials* panel, a pencil to edit it, and an **X** (**Unassign Material**) to remove it. Part 4 covers layer sets in depth.

Further down, the **Materials** panel lists every material in the project. It starts collapsed as a summary, such as *6 Materials*, with a drop-down to choose which kind to list (**IfcMaterial**, **IfcMaterialConstituentSet**, **IfcMaterialLayerSet**, **IfcMaterialProfileSet** or **IfcMaterialList**). Click the load icon beside it to show the list. Each row shows the material and the number of elements that use it.

![Screenshot 07-11 · Materials list with one material selected](../images/07-11-materials-list.png){ width="607" }

Click a material, and a row of tools appears above the list:

| Button | What it does |
| --- | --- |
| **+** | Adds a new material or set |
| **Duplicate Material** | Copies the material (materials only) |
| **Select By Material** (arrow) | Selects every element made of it |
| **Assign Material To Selected** (brush) | Gives it to the selected elements. Layer and profile sets get set up to fit each element. ++alt++-click to skip that |
| Pencil | Edits the material's attributes (materials only) |
| Shaded sphere | Assigns a surface style to the material (materials only) |
| **X** | Deletes it |

Under the list, each style assigned to the highlighted material is shown with its context, a magnifier to find it in *Styles*, and an **X** to remove it. The cross at the top right closes the list again.

!!! tip
    Right-click a material's name and Bonsai offers **Rename Material**.

## Counting and measuring

- **Counting:** right-click the Status Bar and enable **Scene Statistics**. Select by class or type, and the Status Bar shows *Objects selected/total*.
- **Summing:** ++ctrl++-click a numeric value in *Property Sets* or *Quantity Sets* to see its total across the selected elements.
- **Overall size:** see *Placement* below.
- **Point to point:** use the **Measure** tool with snapping on ([Chapter 6](../06-blender-for-cad-users.md#measuring)), or the Explore tool's measure (++shift+m++, [Chapter 5](../05-interface/index.md#the-toolbar)).

### Placement and Derived Coordinates

*Geometry and Materials › Placement* has two panels.

**Placement** shows the element's **Location** (X, Y, Z) and **Rotation** (X, Y, Z) in the project's coordinates. In an imperial project, each location value also shows in feet and inches. If the model was shifted near the origin when it loaded (see *False Origin Mode* above), a **Blender Offset** row shows the type of shift and the element's original coordinates.

**Derived Coordinates** starts collapsed. Expand it to see values Bonsai works out from the shape:

| Row | What it shows |
| --- | --- |
| **Edit Object Placement** | Writes the element's position in Blender back to the IFC. A star (*Edit Object Placement\**) means the two are out of step |
| **XYZ Dimensions** | The element's overall size. The FZK-Haus wall reads 10 m × 0.3 m × 2.7 m |
| **Min Global Z** and **Max Global Z** | The lowest and highest points of the element |
| **Min Decomposed Z** and **Max Decomposed Z** | The same for everything inside it, for containers and assemblies |
| **Storey Height** | For a storey, the distance up to the next storey. *N/A* for the top one |

![Screenshot 07-12 · Derived Coordinates showing the wall's XYZ dimensions](../images/07-12-derived-coordinates.png){ width="607" }

## Exercise: audit the house

Answer these questions using only the techniques in this chapter. Answers are at the end.

1. Which IFC schema is the model?
2. How many storeys does the building have?
3. How many doors are on the ground floor?
4. What class and predefined type is the roof?
5. Which standard property set does the external wall have, and what does it contain?
6. How many different wall types are there?

!!! tip "Don't save over the sample"
    You haven't changed anything, but if you do experiment, use **File › Revert IFC Project** to discard your changes. Or just close Blender without saving.

??? success "Answers"
    Checked against AC20-FZK-Haus.ifc in Bonsai 0.9.0post1.

    1. **IFC4**, shown in *Project Overview › Project Info*.
    2. **Two**: *Erdgeschoss* (ground floor) and *Dachgeschoss* (attic), under the building in *Spatial Decomposition*. The numbered entries beneath them are spaces (rooms), not storeys.
    3. **Five.** Activate *Erdgeschoss* and read the count on the `IfcDoor` row of the element list.
    4. **`IfcSlab` with predefined type `ROOF`**, shown as `IfcSlab[ROOF]` at the top of the *Object* sub-tab.
    5. **`Pset_WallCommon`**, containing only `ThermalTransmittance` (0.4). The rest of the wall's data is in Archicad's custom sets.
    6. **Two**: show the `IfcTypeProduct` collection in the Outliner and count the `IfcWallType` entries (*Leichtbeton … 240* and *Leichtbeton … 300*).

### Which doors did you count?

“There are five doors in the house.” You got the number right. Could the sentence still be wrong?

1. In *Spatial Decomposition*, activate *Erdgeschoss*. Write the file name, storey, class and count from the `IfcDoor` row on the same line.
2. Activate *Dachgeschoss* and repeat the count. If the list has no `IfcDoor` row, check the active storey and any filters before recording zero.
3. Reopen the sample and repeat the two selections. If a count differs, check the file and the scope before changing your answer.

Ask a colleague or an assistant what the person pricing the doors still needs. Working alone, try this objection. “What about doors assigned somewhere other than those two storeys?” Compare the two lists with a whole-model selection of `IfcDoor` before reporting a house total.

??? success "Why the count happened to work"
    The supplied house has five doors on *Erdgeschoss*, none on *Dachgeschoss* and five in the file. The first count happens to equal the house total. Only the wider check established that.

## Summary

You can now open any IFC model and, for any element, answer *what is it, where is it, what type is it, what is it made of, and what data does it carry*. That's the core of model checking, and everything in Part 4 and in the coordination chapters builds on it.

Next: [7.1 Clip boxes and section cutaways](1-clip-boxes-and-section-cutaways.md), then [Your first native IFC project](../08-first-project.md).

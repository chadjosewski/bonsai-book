---
shots:
- id: 08-06
  file: images/08-06-recover-autosaved.png
  kind: ui
  status: manual
- id: 08-01
  file: images/08-01-new-ifc-project-submenu.png
  kind: ui
  size: [1136, 420]
  status: recipe
  checkpoint: 09-project-setup
  crop: [272, 290, 840, 500]
  wait: 2
  teardown: C.close_popups()
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    C.popup("TOPBAR_MT_file", 500, 1700)   # File menu, with New IFC Project's submenu open
- id: 08-02
  file: images/08-02-the-starting-spatial-tree.png
  kind: ui
  size: [1900, 1203]
  status: recipe
  checkpoint: 09-project-setup
  crop: [0, 39, 1297, 860]
  wait: 5
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    # New Metric (m) Project, as chapter 8 does. It starts a fresh session, so the rest of the
    # setup runs in after(), once the new screen is in place.
    bpy.ops.bim.new_project(preset="metric_m")


    def add_cube():
        win, area, region = C.v3()
        with bpy.context.temp_override(window=win, area=area, region=region):
            bpy.ops.mesh.primitive_cube_add()
        return bpy.context.active_object


    def after():
        C.restore_panels()
        C.wide("PROJECT")   # the Viewport becomes a Properties editor beside the Outliner
        bpy.app.timers.register(lambda: C.properties_width(3840 - 1300) and None, first_interval=0.5)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 08-03
  file: images/08-03-assigning-an-ifc-class.png
  kind: ui
  size: [1224, 430]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 205, 3840, 420]
  wait: 5
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    # New Metric (m) Project, as chapter 8 does. It starts a fresh session, so the rest of the
    # setup runs in after(), once the new screen is in place.
    bpy.ops.bim.new_project(preset="metric_m")


    def add_cube():
        win, area, region = C.v3()
        with bpy.context.temp_override(window=win, area=area, region=region):
            bpy.ops.mesh.primitive_cube_add()
        return bpy.context.active_object


    def after():
        cube = add_cube()
        C.select(cube)
        root = bpy.context.scene.BIMRootProperties
        root.ifc_product = "IfcElement"
        root.ifc_class = "IfcColumn"
        root.ifc_predefined_type = "COLUMN"
        C.restore_panels()
        C.tab("OBJECT")
        C.properties_width(610)
        C.pscroll(-3000)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 08-04
  file: images/08-04-editing-the-name-attribute.png
  kind: ui
  size: [1224, 746]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 205, 3840, 578]
  wait: 5
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    # New Metric (m) Project, as chapter 8 does. It starts a fresh session, so the rest of the
    # setup runs in after(), once the new screen is in place.
    bpy.ops.bim.new_project(preset="metric_m")


    def add_cube():
        win, area, region = C.v3()
        with bpy.context.temp_override(window=win, area=area, region=region):
            bpy.ops.mesh.primitive_cube_add()
        return bpy.context.active_object


    def after():
        cube = add_cube()
        C.select(cube)
        root = bpy.context.scene.BIMRootProperties
        root.ifc_product = "IfcElement"
        root.ifc_class = "IfcColumn"
        root.ifc_predefined_type = "COLUMN"
        bpy.ops.bim.assign_class(ifc_class="IfcColumn", predefined_type="COLUMN")
        column = bpy.context.active_object
        bpy.ops.bim.enable_editing_attributes(obj=column.name)
        for attribute in column.BIMAttributeProperties.attributes:
            if attribute.name == "Name":
                attribute.string_value = "C-01"
        C.restore_panels()
        C.tab("OBJECT")
        C.properties_width(610)
        C.pscroll(-3000)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 08-05
  file: images/08-05-the-column-in-another-viewer.png
  kind: ui
  size: [1920, 1127]
  status: manual
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [5 · Your first native IFC project](../v1-5-part-01/005.md).

# 8. Your first native IFC project

--8<-- "tested-on.md"

In this chapter you'll create a new IFC project, turn a plain Blender shape into an IFC element, save it, and confirm that another program reads it correctly. You'll also learn the most important habit in Bonsai: **save the IFC, not the `.blend`.**

The model you make here is a throwaway. The book's reference project starts properly in Part 2, once you've made deliberate choices about schema, units and structure.

## Start from a fresh session

!!! warning "Save the project you already have open"
    Before closing Blender or starting a new project, save any IFC changes you want to keep with **File › Save IFC Project**. Use **Save IFC Project As** for a separate working IFC and check its path. Save any Blender-only work in its own `.blend` file too.

Close Blender and start it again before creating a new project. A fresh session means nothing from a previous file is still loaded.

## Create the project

Choose **File › New IFC Project**. The submenu offers:

| Option | Creates |
| --- | --- |
| **New Metric (m) Project** | A blank IFC4 project in metres |
| **New Metric (mm) Project** | A blank IFC4 project in millimetres |
| **New Imperial (ft) Project** | A blank IFC4 project in feet |
| **New Demo Project** | An IFC4 project in millimetres with ready-made demo types, good for experimenting |
| **New Project Wizard** | Starts a fresh session and opens *Project Overview › New Project Wizard*, so you can choose the schema, units and template yourself |

![Screenshot 08-01 · The New IFC Project submenu](images/08-01-new-ifc-project-submenu.png){ width="550" }

Choose **New Metric (m) Project**.

!!! note "Ctrl+N and the File menu"
    The File menu prints *Ctrl N* next to Blender's own **New**, not next to **New IFC Project**. With Bonsai installed, the key is reassigned: ++ctrl+n++ opens a menu called **New Project**, with the same choices under shorter names (**Metric (m) Project**, **Metric (mm) Project** and so on) as well as Blender's own new-file templates. **Metric (m) Project** there makes the same project as **New Metric (m) Project** here. ++ctrl+s++ saves the IFC.

!!! note "Metres or millimetres?"
    Both are valid IFC, and other software converts between them. Many architectural offices work in millimetres. This book uses metres because the numbers are easier to read in Blender's interface. [Chapter 9](../part-2-project-setup/09-schemas-units-templates/index.md) covers the choice properly.

??? info "What's in the New Project Wizard"
    You won't use the wizard in this chapter, but it's worth knowing what's in it. Each field sets something the presets decide for you:

    | Field | What it sets |
    | --- | --- |
    | **IFC Schema** | IFC2X3, IFC4 or IFC4X3 |
    | **Unit System** and **Length** | Metric or imperial, and the length unit |
    | **Area Unit**, **Volume Unit**, **Mass Unit**, **Time Unit** | The other units the project uses |
    | **Template** | An IFC file to start from, such as the demo template, instead of an empty project |
    | **Create Project** | Makes the project with these settings |

    If Git is installed on your computer, a box below offers **Clone a remote Git repository**: type a **Remote URL** and a **Local Folder** and click **Clone repository** to fetch a project someone else has shared ([Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md)). [Chapter 9](../part-2-project-setup/09-schemas-units-templates/index.md) explains how to choose each setting.

Bonsai creates the project and a starting spatial structure. Open *Project Overview › Spatial Decomposition* to see it:

```text
IfcProject
└── IfcSite
    └── IfcBuilding
        └── IfcBuildingStorey
```

If Blender's default cube, camera and light were in the scene, Bonsai clears them away.

![Screenshot 08-02 · The Outliner and Spatial Decomposition straight after New Metric (m) Project](images/08-02-the-starting-spatial-tree.png)

## Make an IFC element

Any Blender object becomes part of the IFC model once you give it an **IFC class**. Usually you'd create elements from a type library with the Wall, Slab or Column tools, and Part 3 does exactly that. Here we'll do it by hand once, so you can see what happens underneath.

1. Hover over the Viewport and choose **Add › Mesh › Cube**. It's just a Blender object for now, not part of the IFC.
2. Make sure only the cube is selected (outlined in orange).
3. Open *Properties › Object Information*.
4. At the top of the *Object* sub-tab, change the **Products** drop-down from its default (`IfcElementType`, which is for types) to `IfcElement`.
5. Set the **Class** drop-down to `IfcColumn`. Bonsai fills in **Predefined Type** (`COLUMN`) and **Contexts** (`Model/Body/MODEL_VIEW`, the 3D body) for you.
6. Click **Assign IFC Class**.

![Screenshot 08-03 · Products IfcElement, Class IfcColumn, ready to assign](images/08-03-assigning-an-ifc-class.png){ width="607" }

The fields in the panel, from the top:

| Field | What it's for |
| --- | --- |
| **Products** | The broad group the class belongs to: **IfcElement** (physical building elements), **IfcElementType** (types), **IfcFeatureElement** (openings and other features), **IfcSpatialElement** and **IfcSpatialElementType** (sites, buildings, storeys, spaces and their types), **IfcStructuralItem** (structural analysis), **IfcAnnotation** (drawing annotation) and **IfcRelSpaceBoundary** (space boundaries). It filters the Class list |
| **Class** | The IFC class itself. Type to search |
| **Predefined Type** | The more specific kind, where the class has them. Choose **USERDEFINED** to type your own in **Userdefined Type** |
| **Contexts** | Which kind of shape the object's geometry becomes: usually *Model/Body/MODEL_VIEW*, the 3D shape |
| **Assign IFC Class** | Makes the object an IFC element |

Once a class is assigned, the panel changes to show it, with the buttons described in [Chapter 7](07-exploring-a-model/index.md#class-and-predefined-type).

The cube is now an `IfcColumn`: the Object panel shows `IfcColumn[COLUMN]`, and the object is renamed `IfcColumn/Cube` in the Outliner. Look at the **Spatial Container** panel: Bonsai has already placed it in *My Storey*, because every IFC element needs a location.

!!! tip
    IFC doesn't care what an element looks like. You can make a cube-shaped door or a sphere-shaped wall, and the class still decides how other software treats it. Choosing the right class is your responsibility. The [IFC class search tool](https://bonsaibim.org/search-ifc-class.html) helps.

Fill in a little data to make it real:

1. In *Object Information › Object Attributes*, click **Edit** (the pencil icon), set **Name** to `C-01`, and click **Save Attributes** (the check mark).
2. Move the column up so it sits on the storey: hover over the Viewport and type ++g++ ++z++ `1` ++enter++ (the cube is 2 m tall and centred on its origin).

![Screenshot 08-04 · Editing the Name attribute before Save Attributes](images/08-04-editing-the-name-attribute.png){ width="607" }

## Save the IFC

Choose **File › Save IFC Project** (++ctrl+s++). The first time, Bonsai asks where to save. Call the file `first-project.ifc`.

That's it. You've authored a native IFC file.

## Saving: IFC vs .blend { #saving-ifc-vs-blend }

This is the habit that catches out almost every new Bonsai user.

| File | Contains | Save with | Open with |
| --- | --- | --- | --- |
| `.ifc` | **Your model.** All BIM data, the spatial structure, types, properties and geometry definitions. | **File › Save IFC Project** (++ctrl+s++) | **File › Open IFC Project** |
| `.blend` | Blender's own scene: how things are displayed, extra non-IFC objects such as render cameras, workspace layout. **Not your model.** | Blender's **File › Save** / **Save As** | Blender's **File › Open** |

Rules to work by:

1. **Open with *Open IFC Project*. Save with *Save IFC Project*.** The IFC is the single source of truth.
2. **Don't use a `.blend` as your model.** If you open a `.blend` from last week, you're looking at Blender's copy of how the model *looked* then. The IFC may have changed since, and editing that stale copy can lead to errors (such as messages that an IFC instance "was not found") and lost work.
3. **If you need a `.blend` at all**, use it only for Blender-side setup, such as a rendering scene, and treat it as disposable.

!!! note "Mixed messages in the official docs"
    One official Bonsai page suggests saving a `.blend` alongside the IFC to keep visual settings. The troubleshooting page warns against opening and saving `.blend` files at all. Both agree the IFC is what matters. Until you know exactly why you need a `.blend`, leave it out. See [upstream errata](../appendices/upstream-errata.md).

The undo history is also lost when you close Blender. If you want to be able to go back to earlier versions of your model, keep copies or use Git, which works well with IFC files ([Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md)).

## Check it in another program

The point of IFC is that anyone can read it. Check your file:

1. Open one of these free IFC viewers:
    - **Bonsai Viewer** ([Chapter 3](03-bonsai-viewer.md)), on Windows, macOS or Linux: click **New Project**, then **Add Model › Add IFC File**. It reads the file on your own computer.
    - [IfcOpenShell viewer](https://view.ifcopenshell.org): drop the file on the page and click **Submit**. It uploads the file to the viewer's server, so don't use it for a client's model.
    - [FZKViewer](https://www.iai.kit.edu/english/1266_2990.php), a free desktop viewer for Windows from the Karlsruhe Institute of Technology. It reads the file on your own computer.
2. Load `first-project.ifc`.
3. Find the cube. It should be `C-01`, an `IfcColumn`, in *My Storey*, inside *My Building* and *My Site*. In Bonsai Viewer, the **Spatial** panel shows *My Site › My Building › My Storey*; click the cube and the **Properties** panel shows `IfcColumn` at the top, `C-01` under **Attributes** and *My Storey* as its **Container** under **Relationships**. The IfcOpenShell viewer lists the cube under *My Storey* with a column icon; FZKViewer's property list names its class, `IfcColumn`.

![Screenshot 08-05 · first-project.ifc in Bonsai Viewer: the Spatial panel shows My Site › My Building › My Storey, and Properties shows IfcColumn C-01 contained in My Storey](images/08-05-the-column-in-another-viewer.png)

If it shows up correctly, a second program reads the column's class, name and storey as you made them. That's what native IFC means: the file is the data, not an export of it. It's a check of three things, not proof that everything survived: comparing the reopened file's GlobalIds and dimensions with yours is a separate check, which [Chapter 72](../part-10-coordination-in-practice/72-comparing-issues-with-ifcdiff.md) automates.

!!! note "Not every viewer reads the data"
    General 3D viewers that open IFC files, such as [3D Viewer](https://3dviewer.net/), show only the geometry: the cube appears as a numbered mesh, with no class or name. That's a limit of the viewer, not a problem with your file. To check IFC data, use a viewer built for IFC.

## Reopen it

1. Close Blender (don't save the `.blend` if asked).
2. Start Blender, choose **File › Open IFC Project**, and open `first-project.ifc`.
3. Select the column. Check for `IfcColumn`, `C-01` and *My Storey* in the reopened IFC. If the name is missing, check the active path before saving anything.

## What can go wrong

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Changes vanished after reopening | You saved the `.blend`, not the IFC, or didn't save at all | Don't press ++ctrl+s++ now: with the older file open, that saves the older state. If the session with your changes is still open, save it with **Save IFC Project As** under a new name. Otherwise see [Don't lose your work](#dont-lose-your-work) |
| Object isn't in the IFC file at all | You never assigned an IFC class, so it's still a plain Blender object | *Object Information* › assign a class |
| "Instance not found" errors | A `.blend` that's out of step with the IFC | Close it. Reopen the `.ifc` with **Open IFC Project** |
| A wall or column looks squashed after editing | It was scaled with ++s++ | Undo, and change its parameters instead (Part 3) |

## Don't lose your work

- **Name the file early.** Use **Save IFC Project As** as soon as you start, then ++ctrl+s++ often. Until the project has a file name, nothing protects it.
- **Turn on Bonsai's autosave if you want a safety net.** It's off by default. In Bonsai's preferences ([Chapter 2](02-installation.md)), tick **Enable IFC Autosave Timer** and set **Autosave Mode** to **Automatic Backup**: every few minutes Bonsai saves a copy next to your file, as `yourfile_autosaved.ifc`. It only works for a project that has been saved under a name.
- **After a crash, keep both files.** Copy the original and the `_autosaved` copy somewhere safe before anything else. When you next open the original, Bonsai finds the newer copy and asks **Recover Autosaved File**: **Yes** loads the backup, **Cancel** loads the original.

    ![The original and its newer autosaved copy, and the prompt Bonsai shows when you open the original](images/08-06-recover-autosaved.png){ width="640" }

    A recovered backup is set to save over the original, so check it first and then use **Save IFC Project As** with a new name; compare the two before you replace anything.
- **After a normal exit, there's no backup.** When Blender closes normally, Bonsai deletes the autosave copy. Autosave is a safety net for crashes, not a history of your work: keep earlier versions yourself, or use version control.

## Checkpoint

[`08-first-project.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/first/08-first-project.ifc): the project as this chapter leaves it, for comparing with your own. IFC4, metric units, the default *My Site*, *My Building* and *My Storey*, and one `IfcColumn` named *C-01*, 2 m tall, standing on the storey.

## Part 1 complete

You can now install and update Bonsai, find your way around the interface, navigate and select in Blender, read any IFC model, and create and save a native IFC project. Part 2 starts the reference building with deliberate choices of schema, units, spatial structure, grids and location.

Next: [Part 2 · Project setup](../part-2-project-setup/index.md).

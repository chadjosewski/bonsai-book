---
shots:
- id: 09-01
  file: ../images/09-01-new-project-wizard.png
  kind: ui
  size: [1225, 750]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 198, 3840, 573]
  wait: 3
  setup: |
    # File > New > IFC Project with the wizard: a fresh session with no project open.
    bpy.ops.bim.new_project(preset="wizard")


    def after():
        # Runs once the new session is in place.
        C.tab("PROJECT")
        C.properties_width(610)


    bpy.app.timers.register(after, first_interval=1.0)
- id: 09-02
  file: ../images/09-02-editing-the-file-header.png
  kind: ui
  size: [1225, 850]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 198, 3840, 623]
  wait: 3
  setup: |
    # A new project, not yet saved, with its file header being edited as the chapter does.
    bpy.ops.bim.new_project(preset="wizard")


    def after():
        # Runs once the new session is in place.
        bpy.ops.bim.create_project()
        bpy.ops.bim.enable_editing_header()
        props = bpy.context.scene.BIMProjectProperties
        props.author_name = "Your Name"
        props.author_email = "you@example.com"
        props.organisation_name = "Your Practice"
        props.organisation_email = "office@example.com"
        props.authorisation = "Your Name"
        C.tab("PROJECT")
        C.properties_width(610)


    bpy.app.timers.register(after, first_interval=1.0)
- id: 09-03
  file: ../images/09-03-naming-the-project.png
  kind: ui
  size: [1225, 780]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3228, 198, 3840, 588]
  setup: |
    project = tool.Ifc.get().by_type("IfcProject")[0]
    obj = tool.Ifc.get_object(project)
    C.select(obj)
    bpy.ops.bim.enable_editing_attributes(obj=obj.name)
    C.tab("OBJECT")
    C.properties_width(610)
- id: 09-04
  file: ../images/09-04-patch-migrate.png
  kind: ui
  size: [1225, 591]
  status: recipe
  checkpoint: 09-project-setup
  crop: [3232, 380, 3837, 672]
  teardown: C.restore_panels()
  setup: |
    import os
    root = C._project_dir()
    props = bpy.context.scene.BIMPatchProperties
    props.should_load_from_memory = False
    props.ifc_patch_recipes = "Migrate"
    bpy.ops.bim.update_ifc_patch_arguments(recipe="Migrate")
    props.ifc_patch_args_attr[0].enum_value = "IFC4"
    props.ifc_patch_input = os.path.join(root, "received", "bike-shed-ifc2x3.ifc")
    props.ifc_patch_output = os.path.join(root, "received", "bike-shed-ifc4.ifc")
    C.restore_panels()
    C.open_panels(["BIM_PT_patch"], {"BIM_PT_patch"})
    C.tab("QUALITY")
    C.properties_width(610)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [9 · Schemas, templates, units and project records](../../v1-5-part-02/009.md).

# 9. Schemas, units and templates

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-04.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

In [Chapter 8](../../part-1-foundations/08-first-project.md) you took the quick route: one click, a metric project, done. This chapter takes the deliberate route for the reference building. You'll choose the schema and units in the New Project Wizard, fill in who wrote the file, and give the project a proper name.

## Choosing a schema

The schema is the version of IFC the file follows. It decides which classes and attributes exist, so it limits what the model can say. Bonsai offers three:

| Schema | Use it for |
| --- | --- |
| **IFC4** | Buildings. This is the default and the one this book uses. Current software reads it well, and it supports georeferencing, the newer element classes and a cleaner geometry model. |
| **IFC2X3** | Only when someone downstream can't read anything newer. It's older and smaller: for example, it can only store a map location through a property-set workaround (see [Chapter 12](../12-georeferencing.md#georeferencing-in-ifc2x3)). |
| **IFC4X3** | Infrastructure: roads, railways, bridges, ports, and alignments. It's IFC4 extended for civil works. The wizard lists it as **IFC4X3**; the file says `IFC4X3_ADD2`. |

!!! note "Why the schema is hard to change later"
    A schema isn't a file format setting like a PDF version. Classes and attributes differ between schemas, so converting a model means mapping one set onto another, and anything without a match is lost or approximated. Bonsai can migrate a file to another schema (see [Changing the schema or units later](#changing-the-schema-or-units-later)), but treat it as a repair, not a workflow. Pick the schema at the start.

If you're unsure, choose IFC4. Ask the people receiving your model before you choose anything else, and write their answer into the project's BIM execution plan if it has one.

## Units

IFC stores a unit for each kind of quantity: length, area, volume, and so on. Every number in the file is read in those units, so a wall 3.5 long is 3.5 m in a metric file and 3.5 ft in an imperial one.

The reference building uses metres for length, square metres for area and cubic metres for volume. Many architects model in millimetres instead. Both are fine. What matters is that you choose once, before you model, and that you tell your collaborators.

Changing units after modelling has started is possible, and covered at the end of this chapter, but it rewrites every length in the file. Set them now.

## Create the project with the wizard

1. Close Blender and start it again, so nothing from an earlier file is loaded.
2. Choose **File › New IFC Project › New Project Wizard**.
3. Open *Properties › Project Overview*. The **New Project Wizard** panel is at the top.
4. Set the fields as in the screenshot:
    - **IFC Schema**: IFC4
    - **Unit System**: Metric
    - **Length Unit**: Meters
    - **Area Unit**: Square Metre
    - **Volume Unit**: Cubic Metre
    - **Mass Unit** and **Time Unit**: None
    - **Template**: Blank Project
5. Click **Create Project**.

![Screenshot 09-01 · The New Project Wizard set up for the reference building](../images/09-01-new-project-wizard.png){ width="612" }

Bonsai creates the same starting structure you saw in Chapter 8: a project, a site, a building and one storey, called *My Project*, *My Site*, *My Building* and *My Storey*. You'll rename them in [Chapter 10](../10-spatial-structure/index.md).

### Blank project or template?

The **Template** list has two entries for each schema: **Blank Project** and a demo template (**IFC4 Demo Template** for IFC4). The demo template starts the project with ready-made element types and materials, which is handy for experimenting.

For real work, start blank and bring in exactly the types you want from a library ([Chapter 13](../13-libraries.md)). Types you didn't choose tend to end up in models and schedules by accident.

## Fill in the file header

Every IFC file starts with a header that records who made it, with which software, and for what purpose. Bonsai fills in the software. You fill in the people.

1. In *Project Overview › Project Info*, click the **edit** icon (pencil) on the right of the first row.
2. Fill in the fields:
    - **MVD**: leave as *DesignTransferView*. (The model view definition says which subset of IFC the file is meant to satisfy. Design Transfer View is the usual choice for IFC4 design models.)
    - **Author** and **Author Email**: you.
    - **Organisation** and **Organisation Email**: your practice.
    - **Authoriser**: the person who signs off the file. On a small project that's often you again.
3. Click the **tick** to save.

![Screenshot 09-02 · Editing the file header in Project Info](../images/09-02-editing-the-file-header.png){ width="612" }

The screenshot uses placeholder names. Use real ones: when a model comes back to you months later with a question in it, the header is how people find you.

## Name the project

The project's default name, *My Project*, will appear in every file you export and every viewer that opens the model. Change it now.

1. In the Outliner, click **IfcProject/My Project**.
2. Open *Properties › Object Information*. The **Object** panel shows `IfcProject`.
3. In **Object Attributes**, click **Edit**.
4. Set:
    - **Name**: `KMU`. A short code works best here, because many tools show only this field.
    - **LongName**: `Karlsruhe mixed-use building`.
    - **Phase**: `Design`.
5. Click **Save Attributes**.

![Screenshot 09-03 · Naming the project in Object Attributes](../images/09-03-naming-the-project.png){ width="612" }

The circle beside each attribute shows whether it has a value. A filled circle means it's set. A highlighted, empty circle means it's empty (*null* in IFC terms). Clicking the circle switches between the two.

## Check the units: the Units panel

The wizard has set the units, but it's worth knowing where to see and change them. Open *Project Overview › Geometry › Units*. It starts collapsed. Expand it and you'll see a summary:

- **N Units Found**: how many units the file actually assigns. A project made with the wizard's metric template has three: metre, square metre and cubic metre, so expect **3 Units Found**. That's complete, not a fault. IFC has many more kinds of unit (plane angle, mass, time, temperature and so on), but a file only assigns the ones it needs; you add others when a later exercise uses them.
- **Length Unit**, **Area Unit** and **Volume Unit**: the three the model uses most.

Two buttons sit on the summary row:

| Button | What it does |
| --- | --- |
| Pencil (**Load Units**) | Opens the full list of units for editing |
| Spanner (**Assign Scene Units**, in the full list) | Creates units from Blender's own scene unit settings and makes them the project's defaults. Only useful if you've set Blender's units up first |

The full list has one row per unit, with its kind (such as *LENGTHUNIT*) and its name (such as *METRE*). On each row:

| Control | What it does |
| --- | --- |
| Diamond | Filled: this is the project's default unit for its kind. Empty: it's defined but not used. Click to switch. Only one unit of each kind can be the default |
| Pencil | Edits the unit's attributes, such as an SI prefix (*MILLI*) or a name. Tick to save, cross to cancel |
| **X** | Removes the unit |

Above the list, a drop-down and **+** add a new unit. Choose the kind of unit first:

- **IfcSIUnit**: a metric unit, such as millimetres or kilograms. Pick which quantity it measures.
- **IfcConversionBasedUnit**: a unit defined by conversion from an SI unit, such as feet, inches, square feet or degrees. Pick it from the second list.
- **IfcMonetaryUnit**: a currency, for cost schedules ([Chapter 35](../../part-6-model-to-site/35-cost-schedules.md)).
- **IfcContextDependentUnit**: a unit that only makes sense on this project, such as "pallets".

The cross on the summary row closes the full list.

!!! warning "Editing a unit relabels, it doesn't convert"
    Changing the default length unit here only changes the label. Every number stays the same, so a 6 m wall becomes a 6 mm wall. To convert a model to another unit, use the **ConvertLengthUnit** recipe described [later in this chapter](#convert-the-length-unit).

## Representation contexts

IFC can store several shapes for one element: a 3D body, a centre line, a 2D plan symbol and so on ([Chapter 1](../../part-1-foundations/01-bim-and-ifc.md#representations-and-contexts)). Each shape belongs to a **representation context**, which says what kind of shape it is. A new Bonsai project starts with the contexts most projects need. You'll see them in *Project Overview › Geometry › Geometric Representation Contexts*.

There are two top-level contexts, each in a box of its own:

- **Model**, for 3D shapes. Its sub-contexts are *Body* (the 3D shape you see), *Axis* (centre lines of walls, beams and so on), *Box* (a bounding box), *Profile*, and *Annotation* sub-contexts for sections, elevations, plans and 3D views.
- **Plan**, for 2D shapes drawn on plans. Its sub-contexts are *Axis*, *Body* and *Annotation* for plans and reflected ceiling plans.

Each sub-context row shows three things: the **context identifier** (such as *Body*), the **target view** (such as *MODEL_VIEW* or *PLAN_VIEW*), and, if set, the **scale** it's meant for (such as 1:100). The buttons:

| Control | What it does |
| --- | --- |
| Drop-down and **+** at the top | Adds a new top-level context: **Model** or **Plan** |
| Two drop-downs and **+** inside a box | Adds a sub-context: pick an identifier (such as *Body*, *Axis*, *Box*, *FootPrint*, *Reference*, *Clearance*, *CoG*, *Profile*, *SurveyPoints* or *Lighting*) and a target view (such as *MODEL_VIEW*, *PLAN_VIEW*, *SECTION_VIEW* or *ELEVATION_VIEW*) |
| Pencil | Edits the context's attributes, such as its scale |
| **X** | Removes the context, its sub-contexts, and every shape stored in them |

Leave the defaults alone for now. Later chapters add to them where they need to, such as a coarser plan symbol for a door at 1:100.

## Save the file

Choose **File › Save IFC Project** (++ctrl+s++) and save as `09-project-setup.ifc`.

!!! tip "Look inside"
    IFC is a text file. Open `09-project-setup.ifc` in any text editor. Near the top you'll find your names in the `FILE_NAME` line, and further down an `IFCPROJECT` line with `'KMU'` and `'Karlsruhe mixed-use building'`. It's worth doing once, so the file stops being a black box.

## Changing the schema or units later

Sometimes you have to change them after all. A consultant sends a model in IFC2X3 and millimetres, or a client asks for your model in millimetres. Bonsai runs two IfcOpenShell recipes for this from the **Patch** panel: **Migrate** changes the schema, and **ConvertLengthUnit** changes the length unit. [Chapter 67.1](../../part-10-coordination-in-practice/67-patching-consultants-models/1-merging-extracting-optimising.md) covers the Patch panel in full; this section uses only these two recipes.

Try them on a file you won't need afterwards, such as `bike-shed-ifc2x3.ifc`: a bike shed at the back of the plot as older software exports it, in IFC2X3, with lengths in millimetres and four brick walls. It isn't part of the reference building, and nothing here changes `09-project-setup.ifc`.

[Download bike-shed-ifc2x3.ifc](../../downloads/bike-shed-ifc2x3.ifc){ .md-button .md-button--primary download="bike-shed-ifc2x3.ifc" }

### The Patch panel

The **Patch** panel is in *Properties › Quality and Coordination › Quality Control*. Its controls, from the top:

| Control | What it does |
| --- | --- |
| **Recipes** | Which recipe to run. Type to search the list |
| **Load from Memory** | Only shown when a project is open. Ticked, the recipe works on the open model instead of a file |
| **IFC Patch Input IFC**, with a folder button | The file to read. Hidden when **Load from Memory** is ticked |
| **IFC Patch Output IFC**, with a folder button | The file to write. Only shown for recipes that write a file |
| **Preset**, with **+** and **−** | Saves the recipe's current settings under a name so you can reuse them, or removes the selected preset |
| The recipe's own settings | Depend on the recipe. For Migrate, **Schema**. For ConvertLengthUnit, **Unit** |
| **Execute IFCPatch** | Runs the recipe |

### Migrate the schema

1. Open *Properties › Quality and Coordination*, and expand **Patch** in the **Quality Control** sub-tab.
2. Set **Recipes** to **Migrate**. Leave **Load from Memory** unticked, so the recipe reads and writes files rather than the open model.
3. Set **IFC Patch Input IFC** to `bike-shed-ifc2x3.ifc`, and **IFC Patch Output IFC** to a new file, `bike-shed-ifc4.ifc`. Never write over the input.
4. Set **Schema** to **IFC4** and click **Execute IFCPatch**.

![Screenshot 09-04 · The Patch panel set to migrate the bike shed to IFC4](../images/09-04-patch-migrate.png){ width="612" }

The status bar reports *Migrate patch executed successfully*. The system console lists attributes it couldn't fill, such as *Unable to find equivalent attribute of Category*: those are attributes IFC4 added, left empty because IFC2X3 had nothing to put in them. They're information, not errors.

### Convert the length unit

1. Set **Recipes** to **ConvertLengthUnit**.
2. Set the input to `bike-shed-ifc4.ifc` and the output to `bike-shed-ifc4-m.ifc`.
3. Set **Unit** to **METER** and click **Execute IFCPatch**.
4. Open `bike-shed-ifc4-m.ifc` with **File › Open IFC Project**.

*Project Info* now reads IFC4, and a wall's *Derived Coordinates* read 6 m × 0.24 m × 2.4 m, the same walls as before in the new unit.

### What to check after a conversion

- **ConvertLengthUnit rewrites every length**: geometry, placements, storey elevations, layer thicknesses and length quantities. Areas and volumes have their own units and are left alone. With a map conversion ([Chapter 12](../12-georeferencing.md)), it adjusts the scale between the model and the map, so the model stays in the right place. If the model has drawings, regenerate them and check their scales before you issue anything.
- **Don't change the unit itself to convert.** As the [Units panel](#check-the-units-the-units-panel) section warns, that only relabels the numbers. Use ConvertLengthUnit, which rescales them.
- **Upgrading usually works; downgrading loses data.** IFC4 has an equivalent for nearly everything in IFC2X3, and the bike shed in this section upgrades cleanly. Nearly isn't always, though: a valid IFC2X3 file with documents attached to a wall was found to stop with entities the recipe couldn't migrate. So always migrate a copy, then compare it with the original: linked documents, relationships, classifications, geometry, and the result of your rules ([Chapter 28](../../part-4-data/28-ids-validation.md)). The other way round, IFC4 to IFC2X3, loses what IFC2X3 can't hold. Migrating the reference building from Chapter 18 to IFC2X3 stops with a list of what couldn't be converted: the column and beam profile sets and the map conversion. Keep your own model in IFC4, and if someone insists on IFC2X3, deliver a migrated copy and check it in their software.
- **Check the result.** Open it, and validate it with *Quality and Coordination › Debug › Validate IFC File* before you rely on it. Both files in this section validate without errors. A clean validation means the file is well-formed; it doesn't prove nothing was lost, which is what the comparison is for.

The bike shed was a side trip. Close it, and before Chapter 10 reopen your own project from this chapter.

## Common problems

**The New Project Wizard panel isn't there.**
: It only shows when no IFC project is loaded. If you already created or opened a project in this session, restart Blender and choose **New Project Wizard** again.

**Project Info has no edit icon.**
: You're still in the wizard; click **Create Project** first.

**The project name didn't change in the Outliner.**
: Click **Save Attributes**. Until you do, edits in the attribute fields aren't written to the IFC.

**Execute IFCPatch does nothing, or the output file isn't there.**
: Check that the output path is a new file in a folder that exists, and that **Load from Memory** is unticked.

## Checkpoint

[`09-project-setup.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/09-project-setup.ifc): IFC4, metric units, file header filled in, project named *KMU*. The storey is still the default *My Storey*.

## Next

[9.1 Project metadata](1-project-metadata.md) records the organisations, people and roles on the project, and who changed what. Then [Chapter 10](../10-spatial-structure/index.md) builds the spatial structure: the site, the building and four storeys.

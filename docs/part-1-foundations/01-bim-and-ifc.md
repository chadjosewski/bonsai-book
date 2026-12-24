---
shots:
- id: 01-00
  file: images/01-00-wall-opening-door.svg
  kind: diagram
  status: manual
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [1 · BIM, IFC and native authoring](../v1-5-part-01/001.md).


# 1. BIM and IFC: what Bonsai works with

--8<-- "tested-on.md"

By the end of this chapter you'll understand what an IFC model contains, how it's organised, and why Bonsai treats the IFC file as the model itself rather than as an export format. You won't touch the software yet. Everything else in the book builds on these ideas.

## BIM is data, not drawings

**Building Information Modelling (BIM)** describes a built asset so that a computer can reason about it. A wall in a BIM model isn't a set of lines or a 3D shape. It's an object that knows it is a wall, what type of wall it is, what it's made of, which storey it belongs to, how much of it there is, what it costs, and when it will be built.

BIM can describe far more than physical things. Alongside products like walls, doors and pumps, a model can hold:

| Kind of thing | Examples |
| --- | --- |
| Products | walls, slabs, doors, ducts, furniture |
| Processes | construction tasks, maintenance procedures |
| Resources | labour, materials, plant |
| Controls | costs, permits, orders, calendars |
| Actors | clients, designers, occupants |
| Groups | systems, zones, inventories |

!!! note "Why it works this way"
    Geometry is optional in BIM. A model can hold a full cost plan or an asset register with no 3D shapes at all. That's why you can't take an arbitrary 3D model, press "save as IFC" and expect a useful result. A shape with no meaning attached is still just a shape.

## IFC is the open language for that data

**Industry Foundation Classes (IFC)** is the international open standard for BIM data, published by buildingSMART and adopted as ISO 16739. Almost every BIM application can read and write it, which makes it the common language between architects, engineers, contractors and owners who use different software. IFC models are usually shared as `.ifc` files.

Most BIM tools store your work in their own private format and translate it to IFC when you export. Something is always lost or changed in that translation, and the IFC is a second-class copy.

**Bonsai works differently. It reads and writes IFC directly. The `.ifc` file *is* your model.** There is no export step and no translation. When you save, you're saving IFC. This has practical consequences that come up throughout the book:

- What you see in Bonsai is what everyone else receives. No export settings silently change your data.
- You can open an IFC from any other tool and edit it properly, not just look at it.
- Anything IFC can't express, Bonsai can't store. Blender features with no IFC equivalent, such as modifiers, sculpting and animation keyframes, don't belong in a Bonsai model (see [Chapter 6](06-blender-for-cad-users.md)).
- The Blender `.blend` file is **not** your model. More on that in [Chapter 8](08-first-project.md).

## openBIM: IFC and the standards around it

**openBIM** is buildingSMART's name for working with BIM through open, vendor-neutral standards instead of one vendor's file formats. IFC is the best known of them, but a project uses several, and Bonsai supports each of the ones in this table:

| Standard | What it carries | Where this book uses it |
| --- | --- | --- |
| **IFC** | The model itself: elements, types, properties, geometry, spatial structure | Every chapter |
| **bSDD** (buildingSMART Data Dictionary) | Shared definitions of classes and properties, such as a national classification system | [Chapter 26](../part-4-data/26-classification-and-bsdd.md) |
| **IDS** (Information Delivery Specification) | A checkable list of what a model must contain, such as "every door has a fire rating" | [Chapter 28](../part-4-data/28-ids-validation.md) |
| **BCF** (BIM Collaboration Format) | Issues about a model: a comment, a camera view and the elements involved | [Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md) |

The value of these standards is that they work between tools. A consultant can write an IDS in one program, you can check your model against it in Bonsai, and the issues can go back to them as BCF for their own software to open.

## The building blocks of an IFC model

You'll meet these terms on almost every page of this book.

### Class and predefined type

Every IFC element has a **class**, which says what kind of thing it is: `IfcWall`, `IfcSlab`, `IfcDoor`, `IfcColumn`. There are hundreds of classes, and IFC defines them all. You don't make up your own.

Many classes can be refined with a **predefined type**, a second level of classification. An `IfcSlab` might be a `FLOOR`, a `ROOF` or a `LANDING`. An `IfcWall` might be `PARTITIONING` or `SHEAR`. Predefined types are optional.

The class matters for more than sorting. It decides which properties and relationships an element is allowed to have. A wall can carry a fire rating, a grid can't. Get the class wrong and the data that should follow it can't be attached properly.

!!! warning "Watch out for proxies"
    `IfcBuildingElementProxy` is the class used when the author couldn't find, or didn't bother to find, the right one. A model full of proxies is usually a low-quality model. The [IFC class search tool](https://bonsaibim.org/search-ifc-class.html) helps you choose correctly.

### Attributes

**Attributes** are the small, fixed set of fields that every element of a class has, defined by the standard. The ones you'll use most:

| Attribute | What it's for |
| --- | --- |
| `GlobalId` | A unique identifier that stays the same for the life of the element. Software uses it to track elements between versions. |
| `Name` | The short label a person would use, such as the door mark `D-01` or the pump tag `P-10-A`. If it would appear on a drawing or schedule, it belongs here. |
| `Description` | A longer human-readable description. |
| `Tag` | Often the element's ID in the software that created it, such as a Revit element ID. |
| `PredefinedType` | The second level of classification described above. |

### Property sets and quantity sets

Everything else about an element lives in **properties**: name–value pairs grouped into **property sets**.

- **Standard property sets** are defined by IFC and start with `Pset_`, for example `Pset_WallCommon` with properties such as `FireRating`, `LoadBearing` and `IsExternal`. Using them means any IFC tool knows where to look.
- **Custom property sets** are anything else, defined by a project or organisation for its own needs. They should *not* start with `Pset_`.

**Quantities** work the same way but hold measurements, grouped into **quantity sets**. The standard ones start with `Qto_` ("quantity take-off"), for example `Qto_WallBaseQuantities` with length, height and net volume.

!!! tip
    Use a standard property before inventing a custom one. If `Pset_WallCommon.LoadBearing` exists, a custom `MyCompany.IsStructural` only makes the model harder to query.

### Types and occurrences

Most building elements come from a **type**, the thing an architect would put in a schedule: wall type WT-01, door type D-A, pump model X. The individual walls, doors and pumps in the building are **occurrences** of those types.

Anything defined on the type is shared by every occurrence: properties, materials, and sometimes geometry. Change the fire rating on the type and every door of that type changes. The exception is an occurrence that sets its own value for a property: its own value wins, and changing the type doesn't touch it ([Chapter 25](../part-4-data/25-property-sets/index.md#override-a-value-on-one-occurrence) shows how and when to do that).

There are two kinds of type geometry:

- **Fixed geometry.** A door type or a pump type usually defines one shape, and every occurrence uses it, like instancing in other 3D software.
- **Parametric rules.** A wall type usually has no fixed shape, because every wall is a different length. Instead it defines a rule, such as "these material layers, at these thicknesses", and each occurrence is generated from its own axis and height.

### The spatial structure

Every physical element sits in a hierarchy of places, called the **spatial structure** or spatial tree:

```text
IfcProject
└── IfcSite
    └── IfcBuilding
        └── IfcBuildingStorey   (Ground Floor, Level 1, …)
            └── IfcSpace        (rooms; optional)
```

An element has at most one **spatial container**, its primary location. A wall is usually contained in a storey, and a chair in a space. Some elements correctly have none: an opening takes its place from the wall it cuts, and a part of an assembly from the assembly.

![How a wall, an opening and a door are related: the storey contains the wall and the door, the opening voids the wall, the door fills the opening, and each element is typed by its type](images/01-00-wall-opening-door.svg){ width="760" }

Each arrow in the picture is a relationship of its own, with its own name in the file. That's why a door can't just be "in" a wall: it fills an opening, the opening voids the wall, and the door has its own container, like the wall. An element that genuinely belongs to several places, such as a column running through three storeys, still has one container but can also *reference* the others.

### Representations and contexts

An IFC element can have no geometry, one geometry or several. Each geometry is a **representation**, and each representation belongs to a **context** that says what it's for. The most common is the 3D *Body* context, the physical shape. An element might also have a 2D *Plan* representation for drawings or an *Axis* line for a wall.

Representations come in two families:

- **Mesh-like:** triangles and faces. Flexible, but it's just a shape.
- **Solid modelling:** extrusions, sweeps, Booleans. These carry intent. "This 200 mm wall extruded 3 m along this line" can be edited parametrically and gives exact quantities.

Bonsai creates walls, slabs, columns and beams as parametric solids. You'll see the difference when you edit them in Part 3.

### Where each of these lives in Bonsai

You'll meet every one of these ideas in Bonsai's Properties panel. [Chapter 5](05-interface/index.md) explains the panel, and [Chapter 7](07-exploring-a-model/index.md) uses each of these places on a real model.

| Idea | Where Bonsai shows it |
| --- | --- |
| Class and predefined type | *Object Information*, at the top of the *Object* sub-tab |
| Attributes | *Object Information › Object Attributes* |
| Property sets and quantity sets | *Object Information › Property Sets* and *Quantity Sets* |
| Types and occurrences | *Object Information › Type*, and the `IfcTypeProduct` collection in the Outliner |
| Spatial structure | *Project Overview › Spatial › Spatial Decomposition*, and *Object Information › Spatial Container* for one element |
| Representations and contexts | *Geometry and Materials › Representations*, and *Project Overview › Geometry › Geometric Representation Contexts* |

## Which IFC version?

Three versions of the IFC schema are in common use:

| Schema | Use it for |
| --- | --- |
| **IFC2X3** | Reading older models. It has fewer capabilities; for example, it can only place a model on a map through a property-set workaround. Don't start new work in it. |
| **IFC4** | Buildings. This is the default for every new project in Bonsai and the best-supported choice for exchanging building models today. |
| **IFC4X3** | Infrastructure (roads, rail, bridges, ports) and projects that need its new features. It's the latest published standard (ISO 16739-1:2024), but support in other software is still uneven. |

**This book uses IFC4.** If you've read elsewhere that you should always choose IFC4X3 because it's newest, that's reasonable for infrastructure. For a building model you'll exchange with other tools, IFC4 is the safer choice today and is what Bonsai itself defaults to. [Chapter 9](../part-2-project-setup/09-schemas-units-templates/index.md) covers the trade-offs in depth. A further version, IFC5, is in development at buildingSMART, but it isn't a published standard yet.

## Bonsai is three applications

"Bonsai" is the name of a family of free, open-source applications from the IfcOpenShell project, all reading and writing IFC with the same engine:

| Application | What it does | Covered in |
| --- | --- | --- |
| **Bonsai Studio** | Authors native IFC models inside Blender: modelling, data, drawings, schedules and handover | Almost every chapter of this book |
| **Bonsai Viewer** | A fast desktop viewer for opening, federating and reviewing large models, without Blender | [Chapter 3](03-bonsai-viewer.md), and the coordination chapters |
| **Bonsai Web** | A viewer in the browser, for sharing models by link. Announced, not yet released | [Chapter 4](04-bonsai-web.md) |

Studio is where models are made and changed. The Viewer exists for the other half of BIM work: coordination, where you open everyone's models together, check them against each other and raise issues, often on models far too big to edit. When this book says "Bonsai" on its own, it means Studio.

## Summary

- BIM is structured data about a built asset. Geometry is optional.
- IFC is the open standard for that data, and in Bonsai the `.ifc` file *is* the model.
- IFC is one of a family of openBIM standards: bSDD for definitions, IDS for requirements and BCF for issues.
- Every element has a **class**, optionally a **predefined type**, fixed **attributes**, and **property** and **quantity sets**.
- Elements are **occurrences** of **types**, and live in a **spatial structure** from project down to space.
- Use IFC4 for buildings unless you have a reason not to.
- Bonsai is three applications: **Studio** to author, **Viewer** to review and coordinate, **Web** (coming) to share in a browser.

Next: [Installing and maintaining Bonsai](02-installation.md).

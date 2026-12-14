# 40. BCF issue management

--8<-- "tested-on.md"

A clash list tells you where the problems are. It doesn't say who will fix them, by when, or what was agreed. **BCF**, the BIM Collaboration Format, carries that conversation: each issue is a *topic* with a title, status, assignee and comments, plus *viewpoints* that put the camera and the selection back where the problem is. Every major BIM tool reads and writes BCF, so the architect in Bonsai and the consultant in their own software can work the same issue list. In this chapter you'll turn the clash from Chapter 39 into a BCF topic, add one of your own, and save the file for the consultant.

## Concepts

| BCF part | What it holds |
| --- | --- |
| Project | A name, and the list of topics |
| Topic | Title, description, type, status, priority, assignee, due date, labels, author and dates |
| Viewpoint | A camera position, the selected and visible elements by GlobalId, and a snapshot image |
| Comment | Text, author and date, optionally tied to a viewpoint |

A `.bcf` file is a zip of XML files and PNG snapshots. It doesn't contain the model: viewpoints refer to elements by GlobalId, so the recipient needs the same models. That's why stable GlobalIds matter ([Chapter 38](38-merging-and-patching.md)).

Two versions are in use: **BCF 2.1**, the most widely supported, and **BCF 3.0**. Bonsai reads and writes both. Use 2.1 unless the whole team's tools support 3.0.

## Clashes to topics

If you're starting here, open [`38-validated.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/38-validated.ifc), with `disciplines/kmu-mep.ifc` beside it as in [Chapter 37](37-federation.md). The file already links the services model: check that *Project Overview › Links* has one row for it, and don't link it again. Then set up the clash sets from [Chapter 39](39-clash-detection/index.md). If you did the smart grouping in [39.1](39-clash-detection/1-smart-clash-grouping.md), restore both clash sets first: *Services vs structure* first, then *Services clearance*.

1. In *Clash Detection › Clash Sets*, tick **Create Snapshots**.
2. Set **Export Path** to `clash/kmu-clashes.bcf`, and click **Execute IFC Clash**.

Each clash becomes a topic, with a viewpoint looking at the clash point and a 480 × 270 snapshot. Bonsai writes one BCF file per clash set: `kmu-clashes.bcf` for the first set, and `kmu-clashes.bcf.1` for the second. Rename the second to `kmu-clashes-clearance.bcf` if you want to open it elsewhere.

!!! note "Snapshots change your scene"
    To render the snapshots, Bonsai adds a camera named *IFC Clash Camera*, makes it the scene camera, turns X-ray on and sets the render resolution to 480 × 270. Afterwards, switch the Viewport back from the camera view (++numpad-0++), and reset the resolution in *Output Properties* if you render.

## Load and edit topics

1. Open **Quality and Coordination › Collaboration › BCF Project** and click **Load Project**. Choose `clash/kmu-clashes.bcf`.
2. Set **Author Email** to your address, here `architect@example.com`. Bonsai uses it for every topic and comment you add.

The clash set's one topic is titled with the two elements: *IfcBeam/BE-300x500 and IfcDuctSegment/SA-02 branch*. Make it an issue someone can act on:

1. Click the topic's pencil to edit it.
2. Fill in:

    | Field | Value |
    | --- | --- |
    | Title | SA-02 branch through beam BE-300x500 |
    | Description | The SA-02 branch crosses grid line B through the beam at +3.600. Reroute it below the beam, or agree a penetration with the structural engineer. |
    | Type | Clash |
    | Status | Open |
    | Priority | High |
    | Assigned To | mep@example.com |
    | Due Date | 2027-01-15 |

3. Click the tick to save the changes.

![Screenshot 40-01 · The edited topic, with its viewpoint](images/40-01-bcf-topic.png){ width="610" }

Type, status and priority are free text in BCF 2.1. Agree a short list with the team, such as *Open*, *In progress*, *Resolved*, *Closed*, so everyone's tools can filter on them.

### Comment

Expand **BCF Comments**, type a comment and click **Add Comment**:

> Beam soffit is +3.280. Can the branch drop below it here, or split into two branches from the main run?

Tick **Has Related Viewpoint** first to tie the comment to the current viewpoint.

### Go to the problem

Choose the topic's viewpoint in **BCF Viewpoints** and click the scene icon (**Activate Viewpoint**). Bonsai creates a camera named *Viewpoint* at the saved position, looks through it, and selects the beam. This is how the consultant will see the issue in their own tool.

## Raise your own topic

Not every issue comes from a clash check. The clearance results from Chapter 39 deserve one topic, not six:

!!! bug "Add Viewpoint fails with grids or links visible"
    **Add Viewpoint**, in step 3 below, stores the GlobalIds of every visible element, and fails with an `AttributeError` on visible grid axes and on a linked model, neither of which has a GlobalId. The viewpoint is still added, with its camera, snapshot and selection, but without the visibility list. So hide the grid axes and unload the link *before* step 3, and show them again afterwards. Listed as [E-19](../appendices/upstream-errata.md).

1. Set up the view: orbit to the ground floor ceiling, and select the Level 1 slab. Hide the grid axes and unload the services link.
2. Click **+** next to the topics list. Edit the new topic: title *Ducts 80 mm below slabs, 100 mm required*, type *Request*, status *Open*, priority *Normal*, assigned to `mep@example.com`, due date `2027-01-15`, and this description:

    > All supply air runs on the ground floor and Level 1 are 80 mm below the slab soffit. The services brief asks for 100 mm for hangers and insulation.

3. Click the **+** next to **BCF Viewpoints** to save the current view, selection and a full-size snapshot as a viewpoint.
4. Show the grid axes again, and reload the link.

## Save and send

Give the BCF project a name first: in *BCF Project*, set **Name** to *KMU coordination*. Then click **Save Project As...**, choose `bcf/kmu-coordination.bcf`, and send it to the consultant with the models it refers to. The file is in the repository: [`kmu-coordination.bcf`](https://github.com/cjosewski/bonsai-book/raw/main/project/bcf/kmu-coordination.bcf).

Reloaded, it has the project name *KMU coordination* and both topics, with their title, description, status, priority, assignee, due date, the comment and one viewpoint each. To check the viewpoints, start a new session, open the IFC with the services link, load the BCF and activate each topic's viewpoint: the camera should move and the beam, or the slab, should be selected. The comment's viewpoint should do the same. (In release 1.4 of the book, the sample file's comment pointed at its viewpoint wrongly and wouldn't open it; use the topic's viewpoint if you have that copy.)

![Screenshot 40-02 · In a new session, the topic's viewpoint and the comment's viewpoint restore the same camera and selection](images/40-02-two-viewpoint-routes.png){ width="900" }

### Round trips

The consultant opens the BCF in their tool: BIMcollab Zoom, Solibri, Navisworks or a Revit add-in all read BCF 2.1. They reply with a comment, change the status, and send the BCF back, or push it to a shared issue server that speaks the BCF API. Load their file in Bonsai to see the replies. Topics keep their GUIDs throughout, so the same issue stays the same issue.

Practical rules that make round trips work:

- **One BCF file per exchange**, named with the date, such as `kmu-coordination-2027-01-08.bcf`.
- **Don't renumber or regenerate GlobalIds** in either model between exchanges, or the viewpoints stop finding their elements.
- **Close topics, don't delete them**, so the history of decisions survives.

## The BCF panels in full

### BCF Project

With no project loaded: **New Project**, **Load Project** and **BCF Version** (*v3.0*, the default for new projects, or *v2.1*). Once loaded:

- **Save Current Project**, **Save Project As...** and the cross to close it.
- **BCF Version** of the loaded project, **Project Name** and **Author Email**.
- The **topics** list, with **+** and minus. The pencil on the highlighted topic makes it editable: **Description**, **Type**, **Status**, **Priority**, **Stage**, **Assigned To** and **Due Date**. Below them, the creation (or last modified) date and author.
- **BCF Viewpoints**: a drop-down of the topic's viewpoints, with the scene icon (**Activate Viewpoint**), **+** (adds the current view) and **X**.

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

**Activate Viewpoint shows nothing selected.**
: The model doesn't contain the GlobalIds in the viewpoint: it's a different model, or the elements are in a linked file.

**The snapshot is blank or from inside a wall.**
: Snapshots are taken from the camera position. For clash topics, move the camera after activating the viewpoint and add a new viewpoint.

**The other tool can't open the second clash file.**
: It's named `.bcf.1`. Rename it to end in `.bcf`.

## Checkpoint

No model changes. The issues are in [`project/bcf/kmu-coordination.bcf`](https://github.com/cjosewski/bonsai-book/raw/main/project/bcf/kmu-coordination.bcf).

## Next

[Chapter 41](41-interoperability/index.md) looks at exchanging models with Revit, Archicad and other tools: what IFC carries between them, and what it doesn't.

<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · checked against the `bonsai-0.9.0post1` source, 2026-12-09.
Using a newer release? Panels move between versions; see [This edition](../about/edition.md).
</div>

# Structural Analysis

The **Structural Analysis** tab builds the analytical model an engineer's software needs: an analysis model, the loads and load cases on it, and a library of support conditions. The members and nodes themselves, and the conditions at each node, are edited on the selected element, in **Object Information › Misc** (see [Object Information](object-information.md)). Bonsai describes the analytical model; it doesn't analyse it. This page covers every panel on the tab, in every state each panel can be in, with every button, field and list.

To open the tab, click its icon (a beam with a load, sixth in the row) at the top of the Properties editor, or pick **Structural Analysis** from the drop-down under the icons.

![Screenshot st-01 · The tab, with a beam member selected](images/st-01-structural-analysis-tab.png){ width="610" }

The tab has one group, **Structural**, with five panels: analysis models, **Show Loads**, load cases, loads and boundary conditions. None of them appears in an IFC2X3 project. [Chapter 34](../part-6-analysis/34-structural-analysis.md) builds the frame, loads and supports shown on this page.

## Structural Analysis Models

--8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-analysis-models-about"

An analysis model groups the members, connections and loads that are analysed together, such as one frame or one floor.

![Screenshot st-02 · Before loading](images/st-02-analysis-models.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Structural Analysis Models Found* | How many analysis models the project has |
| 2 | **Load Structural Analysis Models** (pencil) | Opens the list (below) |

![Screenshot st-03 · The models, with a beam member selected](images/st-03-analysis-models-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Structural Analysis Model** (+) | Adds a model |
| 2 | Close (X) | Closes the list |
| 3 | Assign or unassign (diamond) | Shown when an object is selected. Hollow: the selected element isn't in this model; click to add the selected objects to it. Filled: it is; click to take them out |
| 4 | **Enable Editing Structural Analysis Model** (pencil) | Edits its attributes (below) |
| 5 | **Remove Structural Analysis Model** (X) | Deletes the model. Its members and connections stay |
| 6 | Model list | The analysis models |

Here the diamond is filled: the selected beam member is in the analysis model. These pages are illustrated from the model as the second edition builds it, where all eleven structural items are in the analysis model; at the end of [Chapter 34](../part-6-analysis/34-structural-analysis.md#add-members-and-connections-with-a-script) in this edition, only S-B3 is.

![Screenshot st-04 · Editing the model](images/st-04-analysis-models-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | Attributes | The model's **GlobalId**, **Name**, **Description** and **ObjectType** |
| 2 | **PredefinedType** | The kind of analysis: `LOADING_3D` (a 3D frame), `IN_PLANE_LOADING_2D`, `OUT_PLANE_LOADING_2D` or `USERDEFINED` |
| 3 | **Edit Structural Analysis Model** (tick) | Saves the attributes |
| 4 | Cancel (X) | Discards the changes |

??? info "Buttons and settings"

    --8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-analysis-models"

## Show Loads

--8<-- "reference/structural-analysis.md:structural-analysis-structural-show-loads-about"

Draws the loads, or analysis results, on the members in the Viewport.

![Screenshot st-05 · Ready to show the dead load](images/st-05-show-loads.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Show Loads** | Draws them as arrows along the members. Press ++esc++ in the Viewport to hide them. It needs force units in the project and a load case linked to the analysis model ([E-13](../appendices/upstream-errata.md)) |
| 2 | **Reference Frame** | **Global**: arrows in the project's axes. **Local**: in each member's own axes |
| 3 | **Activity Type** | What to draw: **Actions** (the applied loads), **External Reactions** (at the supports) or **Internal Reactions** (in the members). Reactions come from analysis results brought back from the engineer's software |
| 4 | **Load Groups** | Which case, combination or group to draw, marked *L.Case*, *L.Comb* or *L.Gr* |

??? info "Buttons and settings"

    --8<-- "reference/structural-analysis.md:structural-analysis-structural-show-loads"

## Structural Load Cases

--8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-load-cases-about"

A load case is a set of loads analysed together, such as dead load or imposed load. Its loads are organised in load groups, and in each group an **activity** applies a load to a member.

![Screenshot st-06 · The dead load case](images/st-06-load-cases.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Structural Load Case** | Adds a load case |
| 2 | Load case | Each case, by name |
| 3 | **Enable Editing Structural Load Case Groups** (ghost) | Opens its load groups (below) |
| 4 | **Enable Editing Structural Load Case** (pencil) | Edits its attributes (below) |
| 5 | **Remove Structural Load Case** (X) | Deletes it |

![Screenshot st-07 · Editing the load case](images/st-07-load-cases-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Structural Load Case** (tick) | Saves the attributes |
| 2 | Cancel (X) | Discards the changes |
| 3 | **GlobalId**, **Name**, **Description**, **ObjectType** | |
| 4 | **PredefinedType** | `LOAD_CASE` for a case |
| 5 | **ActionType** | How the load acts over time, as the Eurocodes classify it: permanent (`PERMANENT_G`), variable (`VARIABLE_Q`) or accidental (`EXTRAORDINARY_A`) |
| 6 | **ActionSource** | Where it comes from: `DEAD_LOAD_G`, `LIVE_LOAD_Q`, `SNOW_S`, `WIND_W` and many others |
| 7 | **Coefficient** | A factor applied to the whole case, for a combination |
| 8 | **Purpose** | A free-text note on what it's for |

![Screenshot st-08 · The case's load group, with its activities open](images/st-08-load-cases-groups.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Add Structural Load Group** (+) | Adds a load group to the case |
| 2 | Cancel (X) | Closes the groups |
| 3 | Load group | Each group in the case, or *No Load Groups Found* |
| 4 | **Enable Editing Structural Load Group Activities** (ghost) | Opens its activities: the controls below |
| 5 | **Remove Structural Load Group** (X) | Deletes the group |
| 6 | Load class | The kind of load to apply. The list depends on what's selected: a temperature load always; a linear force for a curve member; a planar force for a surface member; a single force or displacement for a point connection |
| 7 | Load | A load of that class from the [Structural Loads](#structural-loads) library |
| 8 | **Add Structural Activity** (+) | Applies the load to each selected member, as an activity in this group |
| 9 | Activity list | Each activity, with its member and load class |

!!! bug "Opening a group that has activities shows an error"
    Opening the activities of a group that already has some fails with an `AttributeError`, and the list shows a blank row instead of the activities. They're in the model regardless. The same error follows **Add Structural Activity**. Listed as [E-12](../appendices/upstream-errata.md).

??? info "Buttons and settings"

    --8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-load-cases"

## Structural Loads

--8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-loads-about"

The load library: each load is a set of values (a force per metre, a point force, a temperature) defined once and applied by any number of activities.

![Screenshot st-09 · Before loading](images/st-09-loads.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Structural Loads Found* | How many loads the project has |
| 2 | **Load Structural Loads** (pencil) | Opens the list (below) |

![Screenshot st-10 · The 36 kN/m line load](images/st-10-loads-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Toggle Filter Structural Loads** | **FILTER - ON** hides duplicates: loads with the same name as another that nothing uses. Imported models often have many |
| 2 | Close (X) | Closes the list |
| 3 | Load class | The kind of load **Add** makes: `IfcStructuralLoadLinearForce`, `IfcStructuralLoadPlanarForce`, `IfcStructuralLoadSingleForce`, `IfcStructuralLoadSingleDisplacement` or `IfcStructuralLoadTemperature` |
| 4 | **Add Structural Load** (+) | Adds a load of that class |
| 5 | Load list | Each load: its name, in brackets how many times it's referenced, and its class |
| 6 | **Enable Editing Structural Load** (pencil) | Edits its values (below) |
| 7 | **Remove Structural Load** (X) | Deletes it |

![Screenshot st-11 · Editing the line load](images/st-11-loads-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Structural Load** (tick) | Saves the values |
| 2 | Cancel (X) | Discards the changes |
| 3 | **Name** | |
| 4 | **LinearForceX**, **Y**, **Z** | Force per metre along each axis, in the project's units. Here −36 000 N/m: downwards |
| 5 | **LinearMomentX**, **Y**, **Z** | Moment per metre about each axis |

The fields depend on the class: a temperature load has temperature differences, a planar force has force per square metre, and so on.

??? info "Buttons and settings"

    --8<-- "reference/structural-analysis.md:structural-analysis-structural-structural-loads"

## Boundary Conditions

--8<-- "reference/structural-analysis.md:structural-analysis-structural-boundary-conditions-about"

A library of named support conditions, such as *Fixed* or *Pinned*, that connections can share. A connection's own condition is set on the connection itself, in **Object Information › Misc › Structural Boundary Conditions**.

![Screenshot st-12 · Before loading](images/st-12-boundary-conditions.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | *Boundary Conditions Found* | How many boundary conditions the project has |
| 2 | **Load Boundary Conditions** (pencil) | Opens the list (below) |

![Screenshot st-13 · The KMU frame's four supports](images/st-13-boundary-conditions-loaded.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Toggle Filter Boundary Conditions** | **FILTER - ON** hides duplicates: conditions with the same name as another that nothing uses |
| 2 | Close (X) | Closes the list |
| 3 | Condition class | The kind **Add** makes: `IfcBoundaryNodeCondition` for a point, `IfcBoundaryEdgeCondition` for an edge or `IfcBoundaryFaceCondition` for a face |
| 4 | **Add Boundary Condition** (+) | Adds one of that class |
| 5 | Condition list | Each condition: its name, how many times it's referenced, and its class. Here each support has its own, made on its connection |
| 6 | **Enable Editing Boundary Condition** (pencil) | Edits it (below) |
| 7 | **Remove Boundary Condition** (X) | Deletes it |

![Screenshot st-14 · Editing a fixed support](images/st-14-boundary-conditions-editing.png){ width="610" }

| # | Control | What it does |
| --- | --- | --- |
| 1 | **Edit Boundary Condition** (tick) | Saves it |
| 2 | Cancel (X) | Discards the changes |
| 3 | **Name** | |
| 4 | **TranslationalStiffnessX**, **Y**, **Z** | Restraint against movement along each axis |
| 5 | **RotationalStiffnessX**, **Y**, **Z** | Restraint against rotation about each axis |
| 6 | Value | For `IfcBoolean`, a tick: ticked is rigid, unticked is free. Switch the drop-down to a stiffness measure to enter a spring stiffness instead |
| 7 | Null (round button) | Leaves the value unset |

A fixed support has all six ticked; a pinned one has the three translations only.

??? info "Buttons and settings"

    --8<-- "reference/structural-analysis.md:structural-analysis-structural-boundary-conditions"


---
shots:
- id: 09-1-06
  file: ../images/09-1-06-actor-assigned.png
  kind: ui
  status: manual
- id: 09-1-01
  file: ../images/09-1-01-organisations.png
  kind: ui
  status: recipe
  checkpoint: 09-project-setup
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.owner as O
    f = tool.Ifc.get()
    practice = O.add_organisation(f, identification="PBM", name="Planungsbüro Muster")
    practice.Description = "Architects"
    O.add_role(f, assigned_object=practice, role="ARCHITECT")
    client = O.add_organisation(f, identification="KMU-IMMO", name="KMU Immobilien GmbH")
    O.add_role(f, assigned_object=client, role="CLIENT")
    anna = O.add_person(f, identification="AB", family_name="Becker", given_name="Anna")
    O.add_role(f, assigned_object=anna, role="ARCHITECT")
    mail = O.add_address(f, assigned_object=anna, ifc_class="IfcTelecomAddress")
    O.edit_address(f, address=mail, attributes={"Purpose": "OFFICE", "ElectronicMailAddresses": ["a.becker@example.com"]})
    jonas = O.add_person(f, identification="JW", family_name="Weber", given_name="Jonas")
    O.add_role(f, assigned_object=jonas, role="CLIENT")
    user = O.add_person_and_organisation(f, person=anna, organisation=practice)
    O.add_person_and_organisation(f, person=jonas, organisation=client)
    bpy.ops.bim.set_user(user=user.id())
    actor = O.add_actor(f, actor=client)
    actor.Name = "Client"
    C.tab("PROJECT")
    C.open_panels(["BIM_PT_tab_stakeholders"], ["BIM_PT_tab_stakeholders", "BIM_PT_organisations"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_organisations"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 09-1-02
  file: ../images/09-1-02-people.png
  kind: ui
  status: recipe
  checkpoint: 09-project-setup
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.owner as O
    f = tool.Ifc.get()
    practice = O.add_organisation(f, identification="PBM", name="Planungsbüro Muster")
    practice.Description = "Architects"
    O.add_role(f, assigned_object=practice, role="ARCHITECT")
    client = O.add_organisation(f, identification="KMU-IMMO", name="KMU Immobilien GmbH")
    O.add_role(f, assigned_object=client, role="CLIENT")
    anna = O.add_person(f, identification="AB", family_name="Becker", given_name="Anna")
    O.add_role(f, assigned_object=anna, role="ARCHITECT")
    mail = O.add_address(f, assigned_object=anna, ifc_class="IfcTelecomAddress")
    O.edit_address(f, address=mail, attributes={"Purpose": "OFFICE", "ElectronicMailAddresses": ["a.becker@example.com"]})
    jonas = O.add_person(f, identification="JW", family_name="Weber", given_name="Jonas")
    O.add_role(f, assigned_object=jonas, role="CLIENT")
    user = O.add_person_and_organisation(f, person=anna, organisation=practice)
    O.add_person_and_organisation(f, person=jonas, organisation=client)
    bpy.ops.bim.set_user(user=user.id())
    actor = O.add_actor(f, actor=client)
    actor.Name = "Client"
    C.tab("PROJECT")
    C.open_panels(["BIM_PT_tab_stakeholders"], ["BIM_PT_tab_stakeholders", "BIM_PT_people"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_people"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 09-1-03
  file: ../images/09-1-03-person-editing.png
  kind: ui
  status: recipe
  checkpoint: 09-project-setup
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.owner as O
    f = tool.Ifc.get()
    practice = O.add_organisation(f, identification="PBM", name="Planungsbüro Muster")
    practice.Description = "Architects"
    O.add_role(f, assigned_object=practice, role="ARCHITECT")
    client = O.add_organisation(f, identification="KMU-IMMO", name="KMU Immobilien GmbH")
    O.add_role(f, assigned_object=client, role="CLIENT")
    anna = O.add_person(f, identification="AB", family_name="Becker", given_name="Anna")
    O.add_role(f, assigned_object=anna, role="ARCHITECT")
    mail = O.add_address(f, assigned_object=anna, ifc_class="IfcTelecomAddress")
    O.edit_address(f, address=mail, attributes={"Purpose": "OFFICE", "ElectronicMailAddresses": ["a.becker@example.com"]})
    jonas = O.add_person(f, identification="JW", family_name="Weber", given_name="Jonas")
    O.add_role(f, assigned_object=jonas, role="CLIENT")
    user = O.add_person_and_organisation(f, person=anna, organisation=practice)
    O.add_person_and_organisation(f, person=jonas, organisation=client)
    bpy.ops.bim.set_user(user=user.id())
    actor = O.add_actor(f, actor=client)
    actor.Name = "Client"
    C.tab("PROJECT")
    bpy.ops.bim.enable_editing_person(person=anna.id())
    C.open_panels(["BIM_PT_tab_stakeholders"], ["BIM_PT_tab_stakeholders", "BIM_PT_people"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_people"])
    C.pscroll(-3000)
  teardown: |
    try:
        bpy.ops.bim.disable_editing_person()
    except Exception:
        pass
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 09-1-04
  file: ../images/09-1-04-users.png
  kind: ui
  status: recipe
  checkpoint: 09-project-setup
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.owner as O
    f = tool.Ifc.get()
    practice = O.add_organisation(f, identification="PBM", name="Planungsbüro Muster")
    practice.Description = "Architects"
    O.add_role(f, assigned_object=practice, role="ARCHITECT")
    client = O.add_organisation(f, identification="KMU-IMMO", name="KMU Immobilien GmbH")
    O.add_role(f, assigned_object=client, role="CLIENT")
    anna = O.add_person(f, identification="AB", family_name="Becker", given_name="Anna")
    O.add_role(f, assigned_object=anna, role="ARCHITECT")
    mail = O.add_address(f, assigned_object=anna, ifc_class="IfcTelecomAddress")
    O.edit_address(f, address=mail, attributes={"Purpose": "OFFICE", "ElectronicMailAddresses": ["a.becker@example.com"]})
    jonas = O.add_person(f, identification="JW", family_name="Weber", given_name="Jonas")
    O.add_role(f, assigned_object=jonas, role="CLIENT")
    user = O.add_person_and_organisation(f, person=anna, organisation=practice)
    O.add_person_and_organisation(f, person=jonas, organisation=client)
    bpy.ops.bim.set_user(user=user.id())
    actor = O.add_actor(f, actor=client)
    actor.Name = "Client"
    C.tab("PROJECT")
    C.open_panels(["BIM_PT_tab_stakeholders"], ["BIM_PT_tab_stakeholders", "BIM_PT_owner"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_owner"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
- id: 09-1-05
  file: ../images/09-1-05-actors.png
  kind: ui
  status: recipe
  checkpoint: 09-project-setup
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    C.restore_panels()
    C.properties_width(610)
    import ifcopenshell.api.owner as O
    f = tool.Ifc.get()
    practice = O.add_organisation(f, identification="PBM", name="Planungsbüro Muster")
    practice.Description = "Architects"
    O.add_role(f, assigned_object=practice, role="ARCHITECT")
    client = O.add_organisation(f, identification="KMU-IMMO", name="KMU Immobilien GmbH")
    O.add_role(f, assigned_object=client, role="CLIENT")
    anna = O.add_person(f, identification="AB", family_name="Becker", given_name="Anna")
    O.add_role(f, assigned_object=anna, role="ARCHITECT")
    mail = O.add_address(f, assigned_object=anna, ifc_class="IfcTelecomAddress")
    O.edit_address(f, address=mail, attributes={"Purpose": "OFFICE", "ElectronicMailAddresses": ["a.becker@example.com"]})
    jonas = O.add_person(f, identification="JW", family_name="Weber", given_name="Jonas")
    O.add_role(f, assigned_object=jonas, role="CLIENT")
    user = O.add_person_and_organisation(f, person=anna, organisation=practice)
    O.add_person_and_organisation(f, person=jonas, organisation=client)
    bpy.ops.bim.set_user(user=user.id())
    actor = O.add_actor(f, actor=client)
    actor.Name = "Client"
    C.tab("PROJECT")
    C.open_panels(["BIM_PT_tab_stakeholders"], ["BIM_PT_tab_stakeholders", "BIM_PT_actor"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_actor"])
    C.pscroll(-3000)
  teardown: |
    C.unsolo()          # before the new project: loading a file loses solo()'s record of what it hid
    C.restore_panels()
    # Leave a new, unsaved project open: the runner then reopens the checkpoint for the next shot.
    bpy.ops.bim.new_project(preset="metric_m")
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [9 · Schemas, templates, units and project records](../../v1-5-part-02/009.md).


# 9.1 Project metadata

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

Chapter 9 filled in the file header and named the project. An IFC model can say much more about who is involved: the organisations and people on the project, their roles, who changed each element and with which software, and who is responsible for what. This sub-chapter sets that up for the reference building, and explains two things that don't work as the panels suggest at this version.

Open [`09-project-setup.ifc`](https://github.com/chadjosewski/bonsai-book-development/raw/main/project/kmu/09-project-setup.ifc). The names below are made up; use your own. Save under another name: the later checkpoints don't have these people.

## The pieces

| IFC | Is | Bonsai panel |
| --- | --- | --- |
| `IfcOrganization` | A company or body, with roles and addresses | *Stakeholders › Organisations* |
| `IfcPerson` | A person, with roles and addresses | *Stakeholders › People* |
| `IfcPersonAndOrganization` | A person working for an organisation: a **user** | *Stakeholders › Owner History* |
| `IfcOwnerHistory` | On an element: which user and application created or last changed it, how, and when | Written by Bonsai, not shown |
| `IfcApplication` | The software that wrote the file | *Stakeholders › Applications* |
| `IfcActor` | A person, organisation or user in a role on the project, which elements can be assigned to | *Stakeholders › Actors* |

All the panels are on the *Project Overview* tab, under **Stakeholders**. The file header from Chapter 9 is separate: it's plain text at the top of the file, read by people and by software before the model is.

## Organisations

1. Open *Project Overview › Stakeholders › Organisations* and click **Add Organisation**.
2. Click its pencil and set **Identification** *PBM*, **Name** *Planungsbüro Muster*, **Description** *Architects*.
3. Under **Roles**, click **+** and set the role to *ARCHITECT*. Click the tick.
4. Add the client in the same way: *KMU-IMMO*, *KMU Immobilien GmbH*, role *CLIENT*.

![Screenshot 09-1-01 · The two organisations, and IfcOpenShell](../images/09-1-01-organisations.png){ width="610" }

The third organisation, *IfcOpenShell*, is added by Bonsai as the developer of the Bonsai application once Bonsai records owner history (below). It can't be removed while the application refers to it, so it has no X.

IFC has a fixed list of roles: architect, client, structural engineer, mechanical engineer, contractor, owner, facilities manager and more. For anything else, choose *USERDEFINED* and type the role.

## People

1. In *People*, click **Add Person**, then its pencil.
2. Set **Identification** *AB*, **FamilyName** *Becker*, **GivenName** *Anna*.
3. Add the role *ARCHITECT*, and under **Addresses** choose *IfcTelecomAddress* and click **+**. Edit the address to give her email, with **Purpose** *OFFICE*.
4. Click the tick, and add the client's contact, *JW*, *Jonas Weber*, role *CLIENT*.

![Screenshot 09-1-03 · Anna Becker, being edited: her role and her email address](../images/09-1-03-person-editing.png){ width="610" }

![Screenshot 09-1-02 · The two people](../images/09-1-02-people.png){ width="610" }

**MiddleNames**, **PrefixTitles** and **SuffixTitles** are lists: **+** adds an entry. A person needs at least a family or a given name.

## Users and owner history

A **user** is a person working for an organisation. Once a file has a user, Bonsai records an `IfcOwnerHistory` on every element you create or change: the user, the application, whether it was added or modified, and when. Software that reads the model can then say who last touched a wall.

1. In *Owner History*, choose **Person** *AB* and **Organisation** *PBM*, and click **Add Person And Organisation**.
2. Do the same for *JW* at *KMU-IMMO*.
3. Click the diamond beside *AB (PBM)* (**Set User**). The user icon marks her as the active user.

![Screenshot 09-1-04 · Two users, with Anna Becker at Planungsbüro Muster active](../images/09-1-04-users.png){ width="610" }

For an IFC4 file, owner history is optional and Bonsai records none until there's a user. IFC2X3 requires it on every element, so for an IFC2X3 file Bonsai makes a user from the first person and organisation, or blank ones, if there's none.

!!! warning "Two owner history bugs at this version"
    **The active user is ignored.** Bonsai records the *first* user in the file as the author of every change, whichever user is active. Here that's Anna, because she was added first, so the result is right; with *JW* active it would still be Anna ([E-29](../../appendices/upstream-errata.md)). Until it's fixed, make sure the first user you add is the one who should be recorded.

    **A stale application after opening another file.** Bonsai remembers the ID of the application it recorded in the first file you work on, and reuses that ID in the next file you open in the same Blender session. In the second file the ID belongs to something else, often a representation context, so its owner history names the wrong thing as the application, and the file no longer validates ([E-28](../../appendices/upstream-errata.md)). If you use owner history, restart Blender before working on another file, or run this in the Python Console after opening it:

    ```python
    from bonsai.bim.handler import SettingsCache
    SettingsCache.APPLICATION_ID = None
    ```

## Actors

An actor gives a person, organisation or user a role on the project that elements can point to: *the client*, *the facilities manager*, *the tenant of unit 2*. (A COBie contact, such as the facilities contact in Chapter 39, is a different record: a user, not an actor.)

1. In *Actors*, choose **Actor** and **Organisation**, pick *KMU-IMMO*, and click **+**.
2. Click its pencil and set **Name** to *Client*.

![Screenshot 09-1-05 · The client as an actor](../images/09-1-05-actors.png){ width="610" }

To say who is responsible for an element, assign the actor to it. Try it on a copy of the file:

1. Select *My Building* in the Outliner.
2. In *Object Information › Misc › Actor*, choose *Client* and click **+** (**Assign Actor**). The client appears in the panel's list.

    ![The Actor panel with My Building selected: Client chosen, then assigned with +](../images/09-1-06-actor-assigned.png){ width="760" }

3. Save, reopen the file and select the building again: the assignment is still there. **X** beside it removes it.

The other class, **Occupant**, is an actor who occupies a space, such as a tenant or an owner-occupier, with a predefined type to say which.

## Applications

*Stakeholders › Applications* lists the software that wrote the file. Bonsai adds itself, as *Bonsai 0.9.0*, the first time it records owner history. A model that has been through other tools lists them too, which is useful when tracking down where a problem came from. Unused entries show *(unused)* and can be removed.

## Common problems

**Elements have no owner history.** It's an IFC4 file with no user. Add one.

**The wrong person is recorded as the author.** The first user in the file is always used ([E-29](../../appendices/upstream-errata.md)). Don't remove users to fix it: removing a user also deletes every owner history that names it, so the elements lose their record of who created and changed them, and an IFC2X3 file, where owner history is mandatory, then fails validation. In a new file, add the right user first, before you model anything. In an existing model, work on a copy: add the right user, make one test edit, and check which user its owner history records. Adding a user doesn't change earlier records.

**Validation reports an owner history whose application isn't an `IfcApplication`.** The stale application ID ([E-28](../../appendices/upstream-errata.md)). Fix the file with a short script that points each such owner history at the Bonsai application, or redo the changes after restarting Blender.

**A person or organisation can't be removed.** Something refers to it: a user, an actor or an application. Remove that first, but keep the warning above in mind: removing a user also deletes the owner histories that name it.

Next: [Chapter 10](../10-spatial-structure/index.md) builds the spatial structure: the site, the building and four storeys.

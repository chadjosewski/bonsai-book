---
shots:
- id: 71-00
  file: images/71-00-branch-history.svg
  kind: diagram
  status: manual
- id: 71-01
  file: images/71-01-uncommitted.png
  kind: ui
  size: [1400, 1032]
  status: recipe
  checkpoint: 58-validated
  crop: [1070, 443, 3070, 1917]
  wait: 6
  setup: |
    import os, shutil, subprocess
    import ifcopenshell, ifcopenshell.api.pset, ifcopenshell.util.element as E, ifcopenshell.util.placement


    def git_demo(history=True, moved=False):
        """Chapter 71's repository, made the way the chapter makes it: kmu-office.ifc, the counter
        moved, daylight ratios on a branch, the shop door to EI 60, and the branch merged. Fixed
        author and dates, so the commits come out the same every time."""
        root = C._project_dir()
        root = os.path.dirname(os.path.dirname(root)) if os.path.basename(os.path.dirname(root)) == "scratch" else root
        repo = os.path.join(root, "scratch", "gitdemo")
        try:   # let go of the repository Bonsai may have open from an earlier shot
            from bonsai.tool.ifcgit import IfcGitRepo
            if IfcGitRepo.repo is not None:
                IfcGitRepo.repo.close()
                IfcGitRepo.repo = None
        except ImportError:
            pass
        os.makedirs(repo, exist_ok=True)
        for name in os.listdir(repo):   # empty it (the folder itself may be some shell's current one)
            item = os.path.join(repo, name)
            if os.path.isdir(item):
                shutil.rmtree(item, onerror=lambda f, p, e: (os.chmod(p, 0o700), f(p)))
            else:
                os.remove(item)
        path = os.path.join(repo, "kmu-office.ifc")
        shutil.copyfile(os.path.join(root, "58-validated.ifc"), path)
        env = dict(os.environ, GIT_AUTHOR_NAME="KMU Architects", GIT_AUTHOR_EMAIL="studio@example.com",
                   GIT_COMMITTER_NAME="KMU Architects", GIT_COMMITTER_EMAIL="studio@example.com")

        def git(*args, when=None):
            e = dict(env, GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when) if when else env
            subprocess.run(["git", *args], cwd=repo, env=e, check=True, capture_output=True)

        def move_counter(f):
            # As Bonsai moves an object: a new placement, which Git then shows as the counter's change.
            import ifcopenshell.api.geometry
            counter = next(e for e in f.by_type("IfcFurniture") if e.Name == "Shop counter")
            matrix = ifcopenshell.util.placement.get_local_placement(counter.ObjectPlacement)
            matrix[0][3] += 2
            ifcopenshell.api.geometry.edit_object_placement(f, product=counter, matrix=matrix, is_si=True)

        def daylight(f):
            for space in f.by_type("IfcSpace"):
                storey = E.get_aggregate(space)
                windows = [e for e in E.get_contained(storey) if e.is_a("IfcWindow")] if storey else []
                area = sum((w.OverallWidth or 0) * (w.OverallHeight or 0) for w in windows)
                floor = E.get_pset(space, "Qto_SpaceBaseQuantities", "NetFloorArea") or 1
                pset = ifcopenshell.api.pset.add_pset(f, product=space, name="KMU_Daylight")
                ifcopenshell.api.pset.edit_pset(f, pset=pset, properties={
                    "WindowArea": round(area, 2), "WindowToFloorRatio": round(area / floor, 3), "MeetsTarget": area / floor >= 0.1})

        def door(f):
            d = next(e for e in f.by_type("IfcDoor") if e.Name == "D01")
            pset = E.get_pset(d, "Pset_DoorCommon")
            pset = f.by_id(pset["id"]) if pset else ifcopenshell.api.pset.add_pset(f, product=d, name="Pset_DoorCommon")
            ifcopenshell.api.pset.edit_pset(f, pset=pset, properties={"FireRating": "EI 60"})

        def change(*edits):
            f = ifcopenshell.open(path)
            for edit in edits:
                edit(f)
            f.write(path)

        git("init", "-b", "master")
        git("add", "kmu-office.ifc")
        git("commit", "-m", "Added kmu-office.ifc", when="2026-12-04T18:06:22")
        if not history:
            if moved:
                change(move_counter)   # saved, not committed
            return path
        change(move_counter)
        git("commit", "-am", "Move the shop counter 2 m east", when="2026-12-04T18:07:58")
        git("checkout", "-b", "daylight")
        change(daylight)
        git("commit", "-am", "Record daylight ratios in KMU_Daylight", when="2026-12-04T18:08:00")
        git("checkout", "master")
        change(door)
        git("commit", "-am", "Shop door to EI 60, per fire engineer", when="2026-12-04T18:08:15")
        # The merge: both changes in one file, as Bonsai's merge tool leaves it.
        git("merge", "--no-commit", "-s", "ours", "daylight")
        change(daylight)
        git("commit", "-am", "Merge branch 'daylight'\n\n# Conflicts:\n#\tkmu-office.ifc", when="2026-12-04T18:08:56")
        return path


    bpy.ops.bim.load_project(filepath=git_demo(history=False, moved=True))


    def after():
        for o in bpy.context.view_layer.objects:
            o.select_set(False)
        bpy.context.view_layer.objects.active = None
        C.restore_panels()
        C.properties_width(610)
        import ifcopenshell.util.element as E
        for element in tool.Ifc.get().by_type("IfcProduct"):   # the ground floor, as in the chapter's view
            obj = tool.Ifc.get_object(element)
            container = E.get_container(element)
            if obj and (element.is_a("IfcSpace") or (container and container.Name != "Ground Floor")):
                obj.hide_set(True)
        bpy.ops.ifcgit.refresh()
        win, area, region = C.v3()
        with bpy.context.temp_override(window=win, area=area, region=region):
            bpy.ops.ifcgit.display_uncommitted()   # Show uncommitted changes
        C.view((9, 6, 1.5), azimuth=-25, elevation=35, distance=22)

        def object_colours():   # Bonsai sets object colours; show them once it has settled
            win, area, region = C.v3()
            area.spaces[0].shading.color_type = "OBJECT"

        bpy.app.timers.register(object_colours, first_interval=0.5)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
- id: 71-02
  file: images/71-02-git-history.png
  kind: ui
  size: [1400, 609]
  status: recipe
  checkpoint: 58-validated
  crop: [2545, 474, 3835, 1035]
  wait: 6
  teardown: C.restore_panels()
  setup: |
    import os, shutil, subprocess
    import ifcopenshell, ifcopenshell.api.pset, ifcopenshell.util.element as E, ifcopenshell.util.placement


    def git_demo(history=True, moved=False):
        """Chapter 71's repository, made the way the chapter makes it: kmu-office.ifc, the counter
        moved, daylight ratios on a branch, the shop door to EI 60, and the branch merged. Fixed
        author and dates, so the commits come out the same every time."""
        root = C._project_dir()
        root = os.path.dirname(os.path.dirname(root)) if os.path.basename(os.path.dirname(root)) == "scratch" else root
        repo = os.path.join(root, "scratch", "gitdemo")
        try:   # let go of the repository Bonsai may have open from an earlier shot
            from bonsai.tool.ifcgit import IfcGitRepo
            if IfcGitRepo.repo is not None:
                IfcGitRepo.repo.close()
                IfcGitRepo.repo = None
        except ImportError:
            pass
        os.makedirs(repo, exist_ok=True)
        for name in os.listdir(repo):   # empty it (the folder itself may be some shell's current one)
            item = os.path.join(repo, name)
            if os.path.isdir(item):
                shutil.rmtree(item, onerror=lambda f, p, e: (os.chmod(p, 0o700), f(p)))
            else:
                os.remove(item)
        path = os.path.join(repo, "kmu-office.ifc")
        shutil.copyfile(os.path.join(root, "58-validated.ifc"), path)
        env = dict(os.environ, GIT_AUTHOR_NAME="KMU Architects", GIT_AUTHOR_EMAIL="studio@example.com",
                   GIT_COMMITTER_NAME="KMU Architects", GIT_COMMITTER_EMAIL="studio@example.com")

        def git(*args, when=None):
            e = dict(env, GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when) if when else env
            subprocess.run(["git", *args], cwd=repo, env=e, check=True, capture_output=True)

        def move_counter(f):
            # As Bonsai moves an object: a new placement, which Git then shows as the counter's change.
            import ifcopenshell.api.geometry
            counter = next(e for e in f.by_type("IfcFurniture") if e.Name == "Shop counter")
            matrix = ifcopenshell.util.placement.get_local_placement(counter.ObjectPlacement)
            matrix[0][3] += 2
            ifcopenshell.api.geometry.edit_object_placement(f, product=counter, matrix=matrix, is_si=True)

        def daylight(f):
            for space in f.by_type("IfcSpace"):
                storey = E.get_aggregate(space)
                windows = [e for e in E.get_contained(storey) if e.is_a("IfcWindow")] if storey else []
                area = sum((w.OverallWidth or 0) * (w.OverallHeight or 0) for w in windows)
                floor = E.get_pset(space, "Qto_SpaceBaseQuantities", "NetFloorArea") or 1
                pset = ifcopenshell.api.pset.add_pset(f, product=space, name="KMU_Daylight")
                ifcopenshell.api.pset.edit_pset(f, pset=pset, properties={
                    "WindowArea": round(area, 2), "WindowToFloorRatio": round(area / floor, 3), "MeetsTarget": area / floor >= 0.1})

        def door(f):
            d = next(e for e in f.by_type("IfcDoor") if e.Name == "D01")
            pset = E.get_pset(d, "Pset_DoorCommon")
            pset = f.by_id(pset["id"]) if pset else ifcopenshell.api.pset.add_pset(f, product=d, name="Pset_DoorCommon")
            ifcopenshell.api.pset.edit_pset(f, pset=pset, properties={"FireRating": "EI 60"})

        def change(*edits):
            f = ifcopenshell.open(path)
            for edit in edits:
                edit(f)
            f.write(path)

        git("init", "-b", "master")
        git("add", "kmu-office.ifc")
        git("commit", "-m", "Added kmu-office.ifc", when="2026-12-04T18:06:22")
        if not history:
            if moved:
                change(move_counter)   # saved, not committed
            return path
        change(move_counter)
        git("commit", "-am", "Move the shop counter 2 m east", when="2026-12-04T18:07:58")
        git("checkout", "-b", "daylight")
        change(daylight)
        git("commit", "-am", "Record daylight ratios in KMU_Daylight", when="2026-12-04T18:08:00")
        git("checkout", "master")
        change(door)
        git("commit", "-am", "Shop door to EI 60, per fire engineer", when="2026-12-04T18:08:15")
        # The merge: both changes in one file, as Bonsai's merge tool leaves it.
        git("merge", "--no-commit", "-s", "ours", "daylight")
        change(daylight)
        git("commit", "-am", "Merge branch 'daylight'\n\n# Conflicts:\n#\tkmu-office.ifc", when="2026-12-04T18:08:56")
        return path


    bpy.ops.bim.load_project(filepath=git_demo())


    def after():
        for o in bpy.context.view_layer.objects:
            o.select_set(False)
        bpy.context.view_layer.objects.active = None
        bpy.context.scene.IfcGitProperties.display_branch = "master"
        bpy.ops.ifcgit.refresh()
        bpy.context.scene.IfcGitProperties.commit_index = 0   # the merge commit
        C.restore_panels()
        C.open_panels(["IFCGIT_PT_panel"], {"IFCGIT_PT_panel"})
        C.tab("PROJECT")
        C.properties_width(1300)
        C.pscroll(-3000)
        return None


    bpy.app.timers.register(after, first_interval=1.0)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [86 · Team version control and Git](../v1-5-part-10/086.md).

# 71. Version control for a team: Git and revision tracking

--8<-- "tested-on.md"

Architectural practice tracks revisions with file names: `model-v7-final-REALLY.ifc`. Software development solved the same problem decades ago with version control. IFC files suit it unusually well, and Bonsai has Git built in. This chapter puts the reference model under Git, records changes, compares versions and merges two lines of work, then sets out how a team works this way on the Rheinhafen Quarter.

## Concepts

### Why IFC works in Git

Git stores the history of text files and shows what changed line by line. An IFC file is text: one entity per line, each with a number.

```
#2481=IFCFURNITURE('0GRpT6cH1TEO$_rUw9DJiN',$,'Shop counter',$,'COUNTER',#2486,#2496,$,.USERDEFINED.);
```

What makes it work is that **Bonsai keeps those numbers**. When you save, unchanged entities keep their `#` numbers and stay on the same lines. Moving the shop counter 2 m changed a handful of the reference model's 3,900 lines (Git counts 8 added and 7 removed): the counter itself, its old and new placement, and the file's header. A tool that renumbers on every export rewrites the whole file, and Git can only say that everything changed.

### Words you'll need

| Term | Meaning |
| --- | --- |
| **Repository** | A folder whose history Git keeps, in a hidden `.git` folder |
| **Commit** | A saved point in the history, with a message saying what changed and why |
| **Branch** | A separate line of commits, for work you're not ready to share: an option, a study, a consultant's change |
| **Merge** | Bringing one branch's changes into another |
| **Remote** | A copy of the repository on a server (GitHub, GitLab, a company server), for sharing |

Git must be installed: [git-scm.com](https://git-scm.com/downloads). On Windows, Bonsai's Git panel offers **Install Git** if it can't find it.

## Start a repository

Start from a clean base: a copy of [`58-validated.ifc`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/kmu/58-validated.ifc), not your file from Chapter 83, which may already have the daylight data that the branch exercise below adds.

1. Every commit records an author, so tell Git who you are first, once, in a terminal:

    ```
    git config --global user.name "Your Name"
    git config --global user.email "you@example.com"
    ```

    `git config user.name` with no value shows what's set.
2. Make a new, empty folder, copy `58-validated.ifc` into it, and rename it `kmu-office.ifc`. Git tracks the folder, so keep each project separate. Open it in Bonsai.
3. In *Project Overview › Project Info*, open the **Git** panel.
4. Click **Create '<folder>' repository**, then **Add '<file>' to repository**.

Bonsai makes the first commit, *Added kmu-office.ifc*, on the branch Git creates by default. Depending on your Git settings it's called *master* or *main*; this chapter says *master*, so read *main* if that's yours. The Git panel also needs IfcMerge for merging, which Bonsai ships ([below](#branches-and-merging)): if the panel reports it missing, update Bonsai before the merge step.

## Record changes

Make a change to try it: select the shop counter, move it 2 m east (*Object Properties › Transform*: **Location X** from 4 to 6), and save with ++ctrl+s++. The Git panel then says *Saved changes have not been committed*, with three tools:

- **Show uncommitted changes** colours the Viewport: changed elements blue, new ones green, deleted ones red, the rest translucent white.
- **Discard uncommitted changes** throws the saved changes away and reloads the last commit.
- **Commit changes** records them, with the **Commit message** you type above it.

![Screenshot 71-01 · Show uncommitted changes: the moved shop counter in blue](images/71-01-uncommitted.png)

Write messages that a colleague will understand in a year: *Shop door to EI 60, per fire engineer*, not *update*. The message is the only place the *why* is kept.

**Save** and **commit** are different steps. Saving writes the file; committing records it in the history. Commit when a change is complete and makes sense on its own.

Commit the counter move now, with a message such as *Shop counter moved 2 m east*, before you go on. The branch exercise below starts from it.

## Browse the history

The list in the Git panel shows the commits on the branch chosen in **Browse branch**. Select one to see its author, date and message.

![Screenshot 71-02 · The history after a merge, with the merge commit selected](images/71-02-git-history.png)

- **Colourise Revision** colours the elements that differ between the selected commit and the one you have open.
- **Switch Revision** opens the model as it was at that commit. Switching to the newest commit of a branch puts you back on that branch.
- **Tag selected revision**, further down, names a commit: *Planning submission*, *Tender issue*. Tags are how you find a drawing set's model three years later.

The **Git History** panel below it has **Selected Object History**: the commits that changed the selected element's own line in the file. That catches a new name or a move, but not a changed property value, which lives on other lines.

## Branches and merging

The office wants to try the daylight check from [Chapter 83](../part-13-programming-bonsai/83-ifcopenshell-python.md) without disturbing the main model, while the fire engineer's changes carry on.

Before each step, check that the Git panel doesn't say *Saved changes have not been committed*: switching branch or merging with uncommitted changes would mix them in or lose them.

1. **Branch.** Run the daylight script and save. Before committing, type `daylight` in **Optionally create a branch**, then **Commit changes**. The commit goes onto a new branch, *daylight*, and you're now on it.
2. **Go back.** Choose *master* (or *main*) in **Browse branch**, select its newest commit and click **Switch Revision**. The model reloads without the daylight data.
3. **Carry on.** Change the shop door's fire rating to *EI 60*, save and commit, on *master*.
4. **Merge.** Choose *daylight* in **Browse branch** and click **Merge this branch**.

Bonsai merges, commits, and reloads the model with both changes: the door is *EI 60* and every space has `KMU_Daylight`. The merged file validates without errors.

Behind the scenes, Git saw both branches change the same file and reported a conflict; that's why the merge commit lists *Conflicts: kmu-office.ifc*. Bonsai then ran **IfcMerge**, which understands IFC rather than lines of text. It kept both sets of changes and renumbered the daylight branch's new entities so they couldn't clash with the door commit's. Bonsai ships IfcMerge and sets it up in the repository itself.

IfcMerge stops if both branches changed the **same attribute of the same entity**, such as both moving the same wall. The Git panel then lists each conflict with the base, local and remote values, and the merge is cancelled. Decide which change wins, make it on one branch, and merge again.

!!! tip "Ctrl+click to preview"
    ++ctrl++-click **Merge this branch** to try the merge without committing it.

After a merge, Git can leave a `kmu-office.ifc.orig` backup beside the model. Delete it, or stop Git making them with `git config mergetool.keepBackup false`.

## Compare any two files

Git compares versions in one repository. To compare two IFC files from anywhere, such as two issues from a consultant, use **IfcDiff**. It matches elements by GlobalId, so it works even when the files were renumbered.

In Bonsai: *Quality and Coordination › Quality Control › Diff*. Choose the old and new files and the kinds of change to look for, click **Execute IFC Diff**, then use the eye button to colour the changed elements.

From the command line:

```
python -m ifcdiff 58-validated.ifc kmu-office.ifc -o diff.json -r "attributes geometry property"
```

```
 - 44 item(s) are common to both models
 - 5 item(s) were changed
```

`diff.json` lists each changed element by GlobalId, down to the value:

```json
"1G2aZkrA1QBxNHAL7SstZs": {
    "properties_changed": {
        "values_changed": {
            "root['Pset_DoorCommon']['FireRating']": {"new_value": "EI 60", "old_value": "EI 30"}
        }
    }
}
```

![The history: the base, the counter move, the daylight branch, the EI 60 commit on master (or main), and the merge; IfcDiff of the base checkpoint against the merged file finds five changes](images/71-00-branch-history.svg){ width="800" }

The five are the door, the three spaces, which gained `KMU_Daylight`, and the counter, which shows as *attributes changed*: its placement. If you didn't move and commit the counter, expect four. To check the five by GlobalId, look for the door and the counter in `diff.json`. In the supplied `58-validated.ifc` they're `1G2aZkrA1QBxNHAL7SstZs` and `0GRpT6cH1TEO$_rUw9DJiN`. A model you built yourself has its own: find them with *Object Information* or `model.by_type("IfcDoor")`.

## Sharing through a remote

To share with colleagues, create an empty repository on a Git server, paste its URL in **Git URL**, give it a name such as `origin` and click **Add Remote**. **Push working branch** sends your commits; **Fetch from remote** brings in theirs, which you can browse and merge like any branch.

GitHub refuses single files over 100 MB. Git LFS gets around that, but stores files whole, so you lose line-by-line history and IfcMerge. Split big projects into linked models instead ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md)), each in its own repository.

## A team on the Rheinhafen Quarter

The exercise above is one person on a small model. On the Rheinhafen Quarter, five people at KMU work on the architecture, four firms send models every week, and the client asks what changed between issues. The same Git, with a few rules.

**One repository per model.** The brief puts each discipline model in its own repository ([brief § 7](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/BRIEF.md)): `rhq-arc` for KMU's architecture with its drawings and schedules, and one per consultant's model, which KMU only ever commits as received. A job repository, `rhq-coordination`, holds the Viewer project, the clash sets and the issue log ([Chapters 66](66-federating-in-the-viewer.md) to [69](69-bcf-and-bcf-servers.md)), and brings the others in as Git submodules, or simply sits beside them in the job folder.

**Received models are never edited.** A consultant's file is committed exactly as it arrived, with the firm's issue reference in the message: *STR-01 from Statik Rhein, issue of 18 December*. A patched copy ([Chapter 67](67-patching-consultants-models/index.md)) is a separate file, committed separately, so the history shows both.

**A branch per task.** Each piece of work on the architecture, such as *apartment layouts level 5* or *P02 cycle parking*, is a branch, named after the task. It's merged into *main* when it's done and checked, and *main* is always the model the team would issue today.

**Review before merging.** On a shared server, merging happens through a pull request (or merge request): the branch's author asks, a colleague looks, then it's merged. The reviewer looks at three things: the IfcDiff of the branch against *main* ([Chapter 72](72-comparing-issues-with-ifcdiff.md)), whether it does what the task said and nothing else, and whether the office's checks pass ([Chapter 57](../part-8-data-that-works/57-model-quality.md)). A server can run the checks itself on every pull request, with the same `check_issue.py`.

**Conflicts are a planning problem.** IfcMerge combines changes to different entities without help. When two branches change the same wall, it stops, as above. On a team, that means two people were working on the same thing: divide work by area or by element, such as one person on the cores, another on the apartments, and it rarely happens.

**Tags at every issue.** Every issued state is tagged: `design-issue-1`, and later `tender-issue-1` ([Chapter 57](../part-8-data-that-works/57-model-quality.md#issue-it)). A tag is how you find, months later, exactly what someone was sent.

**Keep generated files out.** Add to every repository's `.gitignore`: Bonsai's link caches (`*.cache.blend`, `*.ifc.cache.json`, `*.ifc.cache.sqlite`), the Viewer's (`*.ifcview`), and anything Bonsai rebuilds, such as `drawings/*.svg` and `sheets/`, unless the office decides to keep each issue's sheets in the repository, which is reasonable, because they're what was sent.

## The Git and Diff panels in full

### Git

*Project Overview › Project Info › Git*, from the top:

- *Git is not installed*, with **Install Git** on Windows; or the repository folder and file, with **Create '<folder>' repository** and **Add '<file>' to repository** when they aren't tracked yet. With no saved IFC file: *No Git repository found* and *No IFC project saved*, and **Clone repository** with a **Remote URL** and **Local folder**.
- When the saved file differs from the last commit: *Saved changes have not been committed*, **Show uncommitted changes**, **Discard uncommitted changes**, the **Commit message** box, **Optionally create a branch** (or *HEAD is detached, commit will create a branch* when you're on an old revision) and **Commit changes**.
- **Working branch**, with a pencil (**Rename Branch**).
- **Browse branch** and **Filter revisions**: *All*, *Tagged* or *Relevant* (only revisions of this project).
- The revision list: each commit's message (*[HEAD]* marks the one you're on) and date. At the bottom, a name filter and buttons to invert and reverse the list.
- **Refresh**, and for the selected revision **Colourise Revision**, **Switch Revision** and **Merge this branch**.
- If a merge fails, a red box lists each conflict: the entity, what clashed, and for attribute conflicts the **Base**, **Local** and **Remote** values, with an arrow to select the entity. *Revision unrelated to current IFC project* warns that a commit belongs to a different file.
- The selected commit's hash, author, message and tags. Each tag has an **X** (**Delete tag**); **Tag name**, **Tag message** and **Tag selected revision** add one.
- Remotes: **Select remote** with its URL and **X**, **Push working branch** and **Fetch from remote**. **Remote name**, **Remote URL** and **Add Remote** add one.

### Git History

**Selected Object History** lists the commits that changed the selected element. **Git Diff** runs `git diff` on the IFC file and prints the text differences to the system console; ++alt++-click saves them to a file instead.

### Diff

*Quality and Coordination › Quality Control › Diff*:

| Control | What it does |
| --- | --- |
| **Active File** | Whether the open model is the *Old* or *New* file, or *N/A* to compare two other files. The other file goes in **Old IFC File** or **New IFC File** |
| **Load Changed Elements** | When the open model is one of the two, also loads the other file's versions of the changed and deleted (or added) elements, into collections such as *IfcDiff Changed Elements*, so you can see both side by side |
| **Relationships** | **+** adds a kind of relationship to compare as well: *Type*, *Property*, *Container*, *Aggregate* or *Classification* |
| Search groups | Limit the comparison to the elements a query finds |
| **Execute IFC Diff** | Compares and saves a JSON report |
| **JSON Output** and eye (**Visualise Diff**) | The report to show; the eye colours the changes in the Viewport |
| **Select N Added**, **Select N Deleted**, **Select N Changed** | Select those elements |

*Active Object Changes* lists what changed on the selected element.

## Common problems

**The panel says Git is not installed.**
: Install it from git-scm.com and restart Blender. On Windows, use **Install Git**.

**Commit fails with "Please tell me who you are".**
: Set `git config --global user.name` and `user.email` in a terminal.

**Every line of the file shows as changed.**
: The file was last saved by another program that renumbered it, or its line endings changed. Commit that once; later Bonsai saves will diff cleanly.

**Merge this branch is greyed out.**
: You're on a detached revision, not a branch. Switch to a branch's newest commit first.

## Checkpoint

No changes to the reference model. Try the steps on a copy in a folder of its own.

## Next

[Chapter 72](72-comparing-issues-with-ifcdiff.md) compares two issues of a model, element by element.

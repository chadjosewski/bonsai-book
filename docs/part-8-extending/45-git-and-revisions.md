# 45. Git and revision tracking

--8<-- "tested-on.md"

Architectural practice tracks revisions with file names: `model-v7-final-REALLY.ifc`. Software development solved the same problem decades ago with version control. IFC files suit it unusually well, and Bonsai has Git built in. This chapter puts the reference model under Git, records changes, compares versions and merges two lines of work.

## Concepts

### Why IFC works in Git

Git stores the history of text files and shows what changed line by line. An IFC file is text: one entity per line, each with a number.

```
#6197=IFCFURNITURE('0iOZZNF0jEeeQ4QxAinrFK',$,'Shop counter',$,'COUNTER',#6203,#6198,$,.USERDEFINED.);
#6199=IFCCARTESIANPOINT((4.,8.5,0.5799999833106995));
```

What makes it work is that **Bonsai keeps those numbers**. When you save, unchanged entities keep their `#` numbers and stay on the same lines. Moving the shop counter 2 m changed a handful of the reference model's 4,200 lines (Git counts 8 added and 7 removed): the counter itself, its old and new placement, and the file's header. A tool that renumbers on every export rewrites the whole file, and Git can only say that everything changed.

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

Start from a clean base: a copy of [`38-validated.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/38-validated.ifc), not your file from Chapter 43, which may already have the daylight data that the branch exercise below adds.

1. Every commit records an author, so tell Git who you are first, once, in a terminal:

    ```
    git config --global user.name "Your Name"
    git config --global user.email "you@example.com"
    ```

    `git config user.name` with no value shows what's set.
2. Make a new, empty folder, copy `38-validated.ifc` into it, and rename it `kmu-office.ifc`. Git tracks the folder, so keep each project separate. Open it in Bonsai.
3. In *Project Overview › Project Info*, open the **Git** panel.
4. Click **Create '<folder>' repository**, then **Add '<file>' to repository**.

Bonsai makes the first commit, *Added kmu-office.ifc*, on the branch Git creates by default. Depending on your Git settings it's called *master* or *main*; this chapter says *master*, so read *main* if that's yours. The Git panel also needs IfcMerge for merging, which Bonsai ships ([below](#branches-and-merging)): if the panel reports it missing, update Bonsai before the merge step.

## Record changes

Make a change to try it: select the shop counter, move it 2 m east (*Object Properties › Transform*: **Location X** from 4 to 6), and save with ++ctrl+s++. The Git panel then says *Saved changes have not been committed*, with three tools:

- **Show uncommitted changes** colours the Viewport: changed elements blue, new ones green, deleted ones red, the rest translucent white.
- **Discard uncommitted changes** throws the saved changes away and reloads the last commit.
- **Commit changes** records them, with the **Commit message** you type above it.

![Screenshot 45-02 · Show uncommitted changes: the moved shop counter in blue](images/45-02-uncommitted.png)

Write messages that a colleague will understand in a year: *Shop door to EI 60, per fire engineer*, not *update*. The message is the only place the *why* is kept.

**Save** and **commit** are different steps. Saving writes the file; committing records it in the history. Commit when a change is complete and makes sense on its own.

Commit the counter move now, with a message such as *Shop counter moved 2 m east*, before you go on. The branch exercise below starts from it.

## Browse the history

The list in the Git panel shows the commits on the branch chosen in **Browse branch**. Select one to see its author, date and message.

![Screenshot 45-01 · The history after a merge, with the merge commit selected](images/45-01-git-history.png)

- **Colourise Revision** colours the elements that differ between the selected commit and the one you have open.
- **Switch Revision** opens the model as it was at that commit. Switching to the newest commit of a branch puts you back on that branch.
- **Tag selected revision**, further down, names a commit: *Planning submission*, *Tender issue*. Tags are how you find a drawing set's model three years later.

The **Git History** panel below it has **Selected Object History**: the commits that changed the selected element's own line in the file. That catches a new name or a move, but not a changed property value, which lives on other lines.

## Branches and merging

The office wants to try the daylight check from [Chapter 43](43-ifcopenshell-python.md) without disturbing the main model, while the fire engineer's changes carry on.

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
python -m ifcdiff 38-validated.ifc kmu-office.ifc -o diff.json -r "attributes geometry property"
```

```
 - 44 item(s) are common to both models
 - 5 item(s) were changed
```

`diff.json` lists each changed element by GlobalId, down to the value:

```json
"3h0lM$NJz609UxOc3cGysa": {
    "properties_changed": {
        "values_changed": {
            "root['Pset_DoorCommon']['FireRating']": {"new_value": "EI 60", "old_value": "EI 30"}
        }
    }
}
```

![The history: the base, the counter move, the daylight branch, the EI 60 commit on master (or main), and the merge; IfcDiff of the base checkpoint against the merged file finds five changes](images/45-00-branch-history.svg){ width="800" }

The five are the door, the three spaces, which gained `KMU_Daylight`, and the counter, which shows as *attributes changed*: its placement. If you didn't move and commit the counter, expect four. To check the five by GlobalId, look for the door, `3h0lM$NJz609UxOc3cGysa`, and the counter, `0iOZZNF0jEeeQ4QxAinrFK`, in `diff.json`.

## Sharing through a remote

To share with colleagues, create an empty repository on a Git server, paste its URL in **Git URL**, give it a name such as `origin` and click **Add Remote**. **Push working branch** sends your commits; **Fetch from remote** brings in theirs, which you can browse and merge like any branch.

GitHub refuses single files over 100 MB. Git LFS gets around that, but stores files whole, so you lose line-by-line history and IfcMerge. Split big projects into linked models instead ([Chapter 37](../part-7-coordination/37-federation.md)), each in its own repository.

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

[Chapter 46](46-visualization-in-cycles/index.md) turns the model into presentation renders without losing any of its IFC data.

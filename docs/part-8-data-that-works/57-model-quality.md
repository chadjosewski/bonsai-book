---
shots:
- id: 57-01
  file: images/57-01-issue-record.png
  checkpoint: ARC-17-issue
  crop: properties
  wait: 4
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    C.select(tool.Ifc.get_object(tool.Ifc.get().by_type("IfcProject")[0]))
    C.tab("OBJECT")
    C.open_panels(["BIM_PT_tab_object_metadata"], ["BIM_PT_tab_object_metadata", "BIM_PT_object_psets"])
    import bonsai.bim.handler as H
    H.refresh_ui_data()
    C.solo(["BIM_PT_object_psets"])
    C.pscroll(-3000)
  project: harbour
  kind: ui
  status: recipe
- id: 57-02
  file: images/57-02-purge-data.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-17-issue
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 4
  setup: |
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    C.restore_panels()
    C.properties_width(610)
    C.tab("QUALITY")
    C.open_panels(["BIM_PT_tab_quality_control"], {"BIM_PT_tab_quality_control", "BIM_PT_purge"})
    C.solo(["BIM_PT_purge"])
    C.pscroll(-3000)
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [71 · The design issue check](../v1-5-part-08/071.md).

# 57. Model quality checking before every issue

--8<-- "tested-on.md"

Every chapter in this part ended with a check: the marks are complete, the classifications are there, the IDS passes, the areas match the brief. Done one at a time, by memory, the day before an issue, one gets forgotten. In this chapter you'll put them into one routine: a few steps in Bonsai, then one script that runs every check and says *pass* or *fail*, which you can also make Git run before every commit. By the end you'll have issued the design model, as the checkpoint `ARC-17-issue.ifc`.

## Concepts

### What's checked, and why

The office standard ([Chapter 50](50-office-standard.md)) lists what every issued model must pass. Each check catches a kind of problem the others can't:

| Check | Catches | Made in |
| --- | --- | --- |
| IFC schema and rules | A file other software may refuse or misread | This chapter |
| The client's IDS | Missing or wrong information the client asked for | [Chapter 55](55-ids-for-an-eir.md) |
| Marks | Doors and windows without a number, or two with the same one | [Chapter 50](50-office-standard.md) |
| Unused types | Clutter that ends up in the recipient's type list and schedules | This chapter |
| Containment | Elements outside the storeys, invisible in storey-based views and schedules | This chapter |
| Georeferencing | A model that has moved, and won't line up with the others | [Chapter 45](../part-7-a-larger-project/45-survey-site-levels-existing-warehouse.md) |
| Areas against the brief | A design that no longer does what the client asked | [Chapter 56](56-area-measurement.md) |
| File name | A file the client's document system rejects or files in the wrong place | [Chapter 50](50-office-standard.md) |

None of these checks geometry: whether things clash, or are where they should be. That's coordination, in [Part 10](../part-10-coordination-in-practice/index.md).

### Refresh, then check

Some data in the model isn't live. Marks are written by the numbering script; areas by the quantity take-off. Change the design and they're out of date until you run them again, and a check of stale data passes when it shouldn't. So the routine always refreshes first, then checks.

### One script, one answer

The office keeps its checks as one script in the standard, [`check_issue.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/standard/check_issue.py), and each project keeps its own values (which IDS files, which georeferencing, which areas) in `issue-checks.json` beside its model. The script prints one line per check and ends with a result a computer can read too: it exits with an error if anything failed. That's what lets Git refuse a commit, or a server refuse an upload.

## Before every issue: in Bonsai

If you're starting here, open `ARC-16-areas.ifc`.

1. **Marks.** Run the numbering script from [Chapter 50](50-office-standard.md#number-the-doors-and-windows) in the *Text Editor*. This is the first issue, so renumbering is still allowed; from the next issue on, run the second script, [Marks after the first issue](50-office-standard.md#marks-after-the-first-issue), which leaves issued marks alone.
2. **Areas.** Select the spaces (*Search*, **Class** `IfcSpace`) and click **Perform Quantity Take-off** in *Costing and Scheduling › Quantity Take-off*.
3. **Unused data.** In *Quality and Coordination › Quality Control › Purge Data*, click **Purge Unused Types** and **Purge Unused Profiles**, the **Purge Unused** button on the *Material* and *Style* rows, and **Purge Unused Representations**. The model has nothing to purge now, but a model edited for a few weeks usually has some.
4. **Validate.** In *Quality and Coordination › Quality Control › Debug*, click the tick icon, **Validate IFC File**. On Windows, open *Window › Toggle System Console* for the result: *No validation issues found*.
5. **IDS.** In *Quality Control › IFC Tester*, run `ids/RHQ-EIR-design.ids`. All five specifications pass.
6. **Record the issue.** Select the project in the Outliner (`IfcProject/Rheinhafen Quarter`) and add a property set `KMU_Issue` with **Revision** `P01`, **Suitability** `S2`, **Purpose** *Design issue 1, for information*, **IssueDate** `2026-12-18` and **IssuedAs** `RHQ-KMU-ZZ-ZZ-M3-ARC-0001.ifc`.
7. Save.

Revision and suitability codes follow ISO 19650's UK annex: `P01` is the first preliminary revision, `S2` means *suitable for information*. Use whatever codes your client's information standard sets.

![The project's KMU_Issue property set: revision P01, its suitability, purpose, date and issued file name](images/57-01-issue-record.png)

## Purge Data in full

*Quality and Coordination › Quality Control › Purge Data* removes what nothing uses. Each button works on the whole model, and each is undoable.

| Button | Removes |
| --- | --- |
| **Purge Unused Profiles** | Profiles no profile set, column, beam or member uses |
| **Purge Unused Types** | Types with no occurrences. Run it after the library is settled: a type you appended for next week counts as unused today |
| **Purge Unused Openings in Selected Objects** | Openings that no longer cut through their wall, for the selected walls: left behind when a wall moved and its window didn't |
| *Material*, *Style*, *Organization*, *Application*, *Person*, *Person and organization*: **Purge Unused** | That kind of entity, when nothing refers to it |
| The same rows: **Merge Identical** | Duplicates of it that match in every attribute, replaced by one. Shift-click merges by name alone, and treats `Concrete.001` and `Concrete.002` as copies of `Concrete`: the usual leftovers of appending and copying in Blender |
| **Purge Unused Representations** | Shapes no element or type uses |
| Class field and **Purge Orphaned** | Entities of the class named in the field (or of a built-in safe list, with the field empty) that nothing refers to. The **i** icon only reports how many there are. Use it carefully: Alt-click saves what it removes to a separate file first |

![Screenshot 57-02 · Purge Data: the profile, type and opening buttons, a Purge Unused and Merge Identical pair for each kind of shared entity, representations, and Purge Orphaned with its class field](images/57-02-purge-data.png)

**Merge Identical** on *Material* is the one to run before an issue that follows a lot of appending: two *Steel* materials look the same in the panels, and schedule as two.

## Run every check

Put `issue-checks.json` and the `ids/` folder from the repository in your project's folder, beside your model, and `check_issue.py` in the project's `standard/` folder (the hook below expects that layout). The checker reads `issue-checks.json` beside the model unless you give `--config`, and finds the IDS files relative to it. In a terminal, with a Python that has IfcOpenShell and IfcTester (`pip install ifcopenshell ifctester`):

```bash
python standard/check_issue.py ARC-17-issue.ifc --as RHQ-KMU-ZZ-ZZ-M3-ARC-0001.ifc
```

```text
PASS  The file follows IFC's schema and its rules.
PASS  The client's IDS files pass.
PASS  Doors and windows have a mark, unique, in the office's format; demolished ones have none.
PASS  No unused types.
PASS  Every element is in the spatial structure, directly or through what it's part of.
PASS  The map conversion is the one agreed for the project.
PASS  Spaces whose use the brief sizes are within its tolerance.
PASS  The file's name follows the office's pattern.

8 of 8 checks passed.
```

`--as` checks the name the file will go out under; the working file keeps its own. It takes a few seconds.

Now see what it's for: run it on an earlier model, before this part's chapters, such as `ARC-12-psets.ifc`. Four checks fail: the IDS (nothing classified, most doors without a fire rating, the spaces not classified), the areas (nothing measured yet), and the file name. Each line says what failed and where, so it's a to-do list.

## How each check works

`check_issue.py` is about 150 lines, one function per check. Each returns a list of problems; an empty list is a pass. What they look at:

| Check | How |
| --- | --- |
| Schema and rules | IfcOpenShell's validator, with IFC's own rules (`express_rules=True`), the same as **Validate IFC File** in *Debug* |
| IDS | IfcTester, with every IDS file listed in `issue-checks.json` |
| Marks | Every door and window's **Tag** against the office's pattern, `A00-D001`; no mark used twice; none on demolished ones |
| Unused types | Types nothing is typed by: the same test as **Purge Unused Types** |
| Containment | Every element is in a storey, or part of something that is (a stair's flight), or fills an opening, or is nested in something. Openings themselves are skipped |
| Georeferencing | Exactly one map conversion, with the values and CRS in `issue-checks.json` to six decimal places |
| Areas | The brief's sizes and tolerance from `issue-checks.json`, against each space's measured **NetFloorArea**; an unmeasured space fails |
| File name | The ISO 19650 pattern of the standard's section 1 |

The project's values live in `issue-checks.json`, not in the script, so the script is the office's and stays the same for every project, while each project says what its own IDS, coordinates and brief are.

## Add a check of your own

Offices add checks as they learn what goes wrong. Two that KMU added after its first issues, appended to `check_issue.py` above the `CHECKS` list:

```python
def check_names(model, config):
    """Elements are named, and not with a Blender copy's suffix."""
    return [f"{e.is_a()} #{e.id()} {e.Name!r}" for e in model.by_type("IfcElement")
            if not e.Name or re.search(r"\.[0-9]{3}$", e.Name)]


def check_standard(model, config):
    """The project records the release of the office standard it follows."""
    description = model.by_type("IfcProject")[0].Description or ""
    return [] if re.match(r"^KMU office standard v[0-9]+\.[0-9]+$", description) else [f"Description is {description!r}"]
```

and added to the list: `CHECKS = [check_schema, …, check_name, check_names, check_standard]`. The function's first line, its docstring, is what the script prints, so write it as the rule it checks. On `ARC-17-issue.ifc` the result is now *10 of 10 checks passed*. On `ARC-09-warehouse-phases.ifc`, from before [Chapter 50](50-office-standard.md#set-up-the-standards-repository) recorded the standard's release, the new one fails:

```text
FAIL  The project records the release of the office standard it follows.
        Description is ''
```

The first catches a Blender habit: duplicating an element outside Bonsai's tools names it `Level 1 door 3.001`. The second makes the standard's own rule (section 6) checkable. A rule that matters is a rule with a check.

## Issue it

1. *File › Save As* a copy named `RHQ-KMU-ZZ-ZZ-M3-ARC-0001.ifc` in the project's `issue` folder. That's the file that goes out; keep working in your own.
2. Commit both, and tag the commit `design-issue-1`, as the brief's § 8 asks. In a terminal in the project's folder: `git tag design-issue-1`.

The tag is how you'll find exactly what was issued when someone asks about it in six months, and what [Chapter 72](../part-10-coordination-in-practice/72-comparing-issues-with-ifcdiff.md) compares the next issue against.

## Make Git check every commit

A check you have to remember to run is a check that gets skipped. Git can run it for you: a **pre-commit hook** is a script in the repository's `.git/hooks` folder that runs before every commit and can refuse it.

Download the office's hook, [`standard/pre-commit`](https://github.com/chadjosewski/bonsai-book-v2-examples/raw/main/project/harbour/standard/pre-commit), rather than copying it from this page: the file is the one that's tested. Save it as `.git/hooks/pre-commit`, with no extension; on macOS and Linux, also run `chmod +x .git/hooks/pre-commit`. It runs `python`, the one on your PATH; set `PYTHON` to use another. It expects this layout, the project's own:

| Path | What |
| --- | --- |
| `issue/` | The issued models, `*.ifc` in lower case, in subfolders too; nothing else |
| `issue-checks.json` | The project's policy |
| `ids/` | The IDS files the policy names |
| `standard/check_issue.py` | The office's checker |

That's the layout of a project's own repository, with the project's folder at the top. In the book's example files the project is in `project/harbour/`, below the top: set `ISSUE_ROOT=project/harbour` and the hook looks there ([Chapter 90](../part-13-programming-bonsai/90-validation-in-ci.md) does this for you).

This is what it does:

```sh
--8<-- "project/harbour/standard/pre-commit"
```

What matters, and how it was tested, by [`standard/test_pre_commit.sh`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/standard/test_pre_commit.sh) in a scratch repository, with `ARC-17-issue.ifc` as the good model and `ARC-09-warehouse-phases.ifc` as a bad one. The script runs every case in this table, and the same cases again in the example files' layout with Chapter 90's hooks folder:

| Case | Result |
| --- | --- |
| A valid model staged, then a bad edit on disk not staged | Passes: the staged model is the one committed, so it's the one checked |
| A bad model staged, then a valid one on disk not staged | Refused |
| A bad model in `issue/north wing/`: a subfolder, and a space in the name | Refused: names are read NUL-separated, and subfolders are included |
| A valid model renamed | Passes, checked under its new name |
| `issue/other.IFC` staged, or a model renamed to `.ifx` | Refused: only `*.ifc` belongs in `issue/`, so an upper-case or other suffix can't slip past unchecked |
| An issued model deleted | Refused, until you commit with `--no-verify` and say why |
| The IDS file the policy names removed | Refused: the policy and IDS files are copied from what's staged, so a missing one fails the check |
| `issue-checks.json` not valid JSON | Refused |
| No `issue-checks.json` at all | Refused before anything is checked |

It copies the staged policy, IDS files and checker with the models, because the checker reads `issue-checks.json` and the IDS files beside the model it checks; a model copied alone would fail for the wrong reason, and pointing the check at the files on disk would check against rules you haven't staged. If the policy, an IDS file or the checker is what changed, every issued model is checked again. It counts the models it selected and the ones it checked, and refuses the commit if they differ.

It only checks files in `issue/`, so everyday commits of the working model aren't slowed down. Git for Windows runs hooks with its own shell, so this works there too. A hook isn't copied when someone clones the repository, and anyone can skip it with `--no-verify`. So the office's setup notes say to install it, and a server checks the same files again on every push ([On a server](#on-a-server), and for the office's own repository, the `issue` job of [Chapter 90](../part-13-programming-bonsai/90-validation-in-ci.md)'s workflow).

!!! warning "One hooks folder per clone"
    Git runs hooks from one folder: `.git/hooks`, or the folder that `core.hooksPath` names. Chapter 90 sets `core.hooksPath` for its pre-push hook, and from then on Git ignores `.git/hooks/pre-commit`. Keep both hooks in the same folder; the example files' `project/tools/hooks/` has both. Check which folder is in use with `git config core.hooksPath` (no output means `.git/hooks`).

!!! tip "Exceptions are part of the standard"
    Sometimes a model must go out with a known failure: a consultant's late change, an IDS clause the client has agreed to waive. Don't edit the check to make it pass. Issue it with the failure listed in the issue's covering note, as the standard says: "every issue passes them, or lists why not".

## The checks over the project

The same checks can be run on every version of the model, to see when each started to pass. [`checks/issue_history.py`](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/main/project/harbour/checks/issue_history.py) imports the checks from `check_issue.py` unchanged and runs all but the file-name check on the 28 architecture checkpoints. A dot is a pass; a number is how many problems the check found:

```text
$ python issue_history.py
                                schema     IDS   marks   types spatial  georef   areas
ARC-01-setup.ifc                     .       4       .      20       .       .       .
ARC-02-basement.ifc                  .       4       .      16       .       .       .
…
ARC-05-envelope.ifc                  .       4       .      11       .       .       .
ARC-06-openings.ifc                  .       4     123       5       .       .       .
ARC-07-interiors.ifc                 .       4     147       2       .       .      12
ARC-08-warehouse-existing.ifc        .       4     185       .       .       .      12
ARC-09-warehouse-phases.ifc          .       4     185       .       .       .      12
ARC-10-numbered.ifc                  .       4       .       .       .       .      12
…
ARC-13-classified.ifc                .       1       .       .       .       .      12
ARC-15-requirements.ifc              .       .       .       .       .       .      12
ARC-16-areas.ifc                     .       .       .       .       .       .       .
…
ARC-28-sustainability.ifc            .       .       .       .       .       .       .
139 s
```

Each column tells part of the project's story, and each failure has a step that fixes it:

- **Schema, spatial and georeferencing** pass from the first file. They're set up once, at the start ([Chapter 44](../part-7-a-larger-project/44-multi-building-project-setup.md)), and nothing later broke them.
- **Types** start with 20 unused: the office's types are all made at the start, and each is unused until something is placed with it. By ARC-08 every one is in use.
- **Marks** fail from the first windows and doors, 123 at ARC-06, until step 10 numbers them all ([Chapter 50](50-office-standard.md)). Between, the warehouse's windows add more.
- **IDS** fails four specifications until classification (step 13) fixes two of them and the spaces, and one until the door ratings (step 15).
- **Areas** fail from the first spaces, at ARC-07, until step 16 measures them ([Chapter 56](56-area-measurement.md)).

From ARC-16 on, all seven pass, and they stay passing through twelve more steps. That last part is what the checks are for: not proving the model was right once, but noticing the first version that isn't. Run on every commit ([Make Git check every commit](#make-git-check-every-commit)), the table is never longer than one line.

## On a server

The hook checks one person's commits. When several people push to a shared repository, run the same script on the server, on every push that changes an issued model. On GitHub, save this as `.github/workflows/issue-check.yml` in the project's repository:

```yaml
name: issue-check
on:
  workflow_dispatch:
  push:
    paths: ["issue/**", "issue-checks.json", "ids/**", "standard/check_issue.py"]
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
      - run: pip install ifcopenshell ifctester
      - shell: bash
        run: |
          status=0
          odd=$(find issue -type f ! -name '*.ifc')
          if [ -n "$odd" ]; then echo "Not a model name: $odd"; status=1; fi
          while IFS= read -r -d '' model; do
            python standard/check_issue.py "$model" --config issue-checks.json || status=1
          done < <(find issue -type f -name '*.ifc' -print0)
          exit $status
```

It checks every model, in subfolders too, and reports every failure before it stops: the same scope as the hook. `workflow_dispatch` lets you run it by hand from the repository's *Actions* tab.

It needs the office's script in the repository, here in a `standard` folder: copy it in, or add the standard's repository as a Git submodule so each project pins the release it uses. A failed check shows as a red cross on the commit, with the script's output in the log. GitLab, Gitea and Azure DevOps run the same steps in their own syntax.

## Check your model

| Check | Expected |
| --- | --- |
| `check_issue.py` | 8 of 8 checks pass on `ARC-17-issue.ifc`, issued as `RHQ-KMU-ZZ-ZZ-M3-ARC-0001.ifc` |
| The project | `KMU_Issue`: P01, S2, 2026-12-18 |
| Git | The issued copy committed in `issue/`, tagged `design-issue-1` |

## Common problems

**Merge Identical merged two materials that should have stayed apart.**
: With Shift held, it merged by name. Undo, and run it without Shift, which merges only entities identical in every attribute.

**A check I added is never printed.**
: It isn't in the `CHECKS` list. Defining the function isn't enough.

**`ModuleNotFoundError: No module named 'ifctester'`.**
: The Python you ran isn't the one you installed into. Run `python -m pip install ifcopenshell ifctester` with the same `python`.

**The IDS check fails in the script but passes in Bonsai.**
: The script reads the saved file; Bonsai's IfcTester with **Load from Memory** checks the model as it is in Bonsai. Save, then run the script again.

**The marks check lists elements you just added.**
: Run the numbering script, save, and check again.

**The hook doesn't run.**
: On macOS and Linux, make it executable: `chmod +x .git/hooks/pre-commit`. Check its name has no extension. If `git config core.hooksPath` prints a folder, Git runs the hooks in that folder and not in `.git/hooks`: put the hook there.

## Checkpoint

`ARC-17-issue.ifc`: the design model, refreshed, checked and recorded as issue P01. It passes every check in the office's script.

## Next

[Part 9](../part-9-documentation-at-scale/index.md) turns the model into a full drawing set, starting with [Chapter 58](../part-9-documentation-at-scale/58-view-setup.md).

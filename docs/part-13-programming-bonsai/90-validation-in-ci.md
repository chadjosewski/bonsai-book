---
shots:
- id: 90-01
  file: images/90-01-where-tests-run.svg
  kind: diagram
  status: manual
  note: script project/tools/scripts/ci_diagram.py
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [140 · Continuous integration for models and deliverables](../v1-5-part-17/140.md).

# 90. Validation and checking in CI

--8<-- "tested-on.md"

By now the office has code people depend on: the corner curtain wall tool of Chapters 85 to 88, the recipes of [Chapter 89](89-ifcpatch-recipes.md), and the issue checks of [Chapter 57](../part-8-data-that-works/57-model-quality.md). Each was tested when it was written. **Continuous integration** (CI) keeps it that way: on every change, a clean machine installs exactly the pinned versions, runs every test and check, and says so in red or green before anyone else is affected. This chapter sets that up with GitHub Actions for the tools, the recipes and the model, and packages the extension on every release. By the end you'll have a workflow that runs 37 tests on Linux and Windows, checks the Rheinhafen Quarter's latest model as if it were being issued, and attaches a tested package to each tagged release.

## Concepts

### What runs where

Not everything can run on a CI machine. A GitHub-hosted runner has Python but no Blender, and installing Blender with Bonsai on it for every push is slow and fragile. So the tests are split by what they need:

| Test | Needs | Runs |
| --- | --- | --- |
| The curtain wall function: shapes, refusals, overlaps, Building A rebuilt exactly | IfcOpenShell, trimesh | CI, every push |
| The extension's version pin | Nothing | CI |
| The MCP server and bridge, end to end, with stand-in commands | Python | CI |
| Packaging: the same files as Blender's own build | Python | CI |
| The office's recipes on the Rheinhafen Quarter | IfcOpenShell, IfcPatch | CI |
| The latest model's issue checks | IfcOpenShell, IfcTester | CI |
| The operator, panel and undo in Bonsai | Blender with Bonsai | Before each release, on a test machine |
| The installed extension and a full agent session | Blender with Bonsai | Before each release |

This is why Chapter 85 kept Blender out of `core.py`, and Chapter 88 put the bridge's logic in a file with no Blender in it: everything that can be tested without Blender is, on every push. The Blender tests are the same scripts used in Chapters 86 to 88, run with `blender -b`.

![Figure 90-01 · Where each test runs: the pre-push hook in your clone, the test and package jobs on GitHub on every push, a release on a tag, and the Blender tests on a test machine before tagging](images/90-01-where-tests-run.svg)

The figure is drawn by [`scripts/ci_diagram.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/scripts/ci_diagram.py). Two of its boxes are dashed: they run only where someone runs them. Everything solid runs whoever pushes.

### Pins

CI is only as reproducible as its versions. The workflow installs exact versions, `ifcopenshell==0.9.0.post1` and so on, the same ones the book is tested with. When a new release comes out, change the pins in one commit, and CI says whether anything broke. Without pins, a library update on a Tuesday breaks a build nobody touched.

## The workflow

[`.github/workflows/tools.yml`](https://github.com/chadjosewski/bonsai-book-development/blob/main/ci/tools.yml). In the example files' repository it's kept at `ci/tools.yml`, out of `.github/`, so it doesn't run there; in your repository it goes in `.github/workflows/`. Try changes to it in a test repository with releasing turned off, not in the office's. The `test` job checks the design issue, `ARC-28`, against the design IDS. The `issue` job does what [Chapter 57](../part-8-data-that-works/57-model-quality.md#make-git-check-every-commit)'s pre-commit hook does, on what was pushed: every model in `issue/` against the design policy, and the construction issue, `ARC-33`, against its own policy, `issue-checks-construction.json`. It runs whenever an issued model, an IDS file, a policy or the checker changes, so a commit made with `--no-verify` is still checked:

*Hosted CI · workflow source · inspect the commands before running locally*

```yaml
--8<-- ".github/workflows/tools.yml"
```

**When it runs.** On pushes to `main` and on pull requests, but only when something it checks has changed: the tools, the office standard (which holds the recipes, their table and the issue checks), the models the checks run on, the issued models, the IDS files or the policies. `workflow_dispatch` adds a **Run workflow** button to the repository's *Actions* tab, to run it by hand on any branch. The book's other workflow builds the site; this one shouldn't run because a chapter's wording changed.

**Two operating systems.** The office works on Windows and its CI server runs Linux. Running both catches the problems that only show on one: paths, line endings, file permissions, how a subprocess is started. The MCP test starts the server as a separate process, which is exactly the kind of thing that differs.

**Least privilege.** The workflow can only read the repository, except the packaging job, which needs to write to attach files to a release, and gets that permission alone.

### The tests

*Terminal · checkout root · external pytest*

```text
$ python -m pytest project/tools project/harbour/standard/recipes/tests project/harbour/standard/training/tests -q -p no:cacheprovider
.....................................                                    [100%]
37 passed in 23.31s
```

The training tests check the exercises of [Chapter 100](../part-15-running-bim-in-a-practice/100-training-a-team.md): that each exercise's solution passes its IDS and its starting model doesn't.

The recipe tests, in [`recipes/tests/test_recipes.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/standard/recipes/tests/test_recipes.py), run `ApplyMaterialData` on the Rheinhafen Quarter's models:

*External Python · test helper · use only with the fixture*

```python
def apply(model, *arguments):
    return ifcpatch.execute({"input": "model.ifc", "file": model, "recipe": "ApplyMaterialData",
                             "arguments": [str(STANDARD / "materials.csv"), *arguments]})


def values(model):
    return {(m.Name, s, k): U.get_pset(m, s, k) for m in model.by_type("IfcMaterial") for s, k in SETS}


def test_matches_step_28():
    """The recipe on the model before step 28 gives every material the values step 28 gives it."""
    patched = apply(ifcopenshell.open(HARBOUR / "ARC-27-programme.ifc"))
    expected = values(ifcopenshell.open(HARBOUR / "ARC-28-sustainability.ifc"))
    got = values(patched)
    assert all(got[key] == expected[key] for key in got), [k for k in got if got[k] != expected[k]]
    assert None not in got.values()
```

The recipe and build step 28 both read the office's table, so they should agree, and this test is what makes sure they do. Two more check that a second run changes nothing and that existing values are kept unless **Overwrite** is set; a fourth, that the structural model's unknown material is reported.

`-p no:cacheprovider` stops pytest writing a cache folder into the repository on every run.

### The model check

The second step runs the office's issue checks ([Chapter 57](../part-8-data-that-works/57-model-quality.md)) on the latest architecture model, under the name it would be issued as:

*Terminal · checkout root · external Python, report output*

```text
$ python project/harbour/standard/check_issue.py project/harbour/ARC-28-sustainability.ifc --as RHQ-KMU-A-ZZ-M3-ARC-0001.ifc
PASS  The file follows IFC's schema and its rules.
PASS  The client's IDS files pass.
…
8 of 8 checks passed.
```

It earned its place straight away. Its first run on `ARC-28-sustainability.ifc` failed: *Building elements are classified in Uniclass: 2 failed* and *Building elements have a DIN 276 cost group: 2 failed*. The two failures were the warm roof coverings that build step 28 had added in [Chapter 81](../part-12-construction-and-operation/81-sustainability-energy-carbon.md): their type, `RC-250`, was new and nobody had classified it. Step 28 now classifies it as step 13 classified every other type, and the check passes. Without the check, the model would have failed the client's IDS at the next issue, in front of the client.

A model check in CI changes when such problems are found: on the commit that caused them, by the person who made it, while they still remember why.

### Results a reviewer can read

A failed check in CI ends as a red cross and a log. The log says *Building elements are classified in Uniclass: 344 failed*, which tells the person who broke it that something is wrong, but not what, and nobody else looks at logs. Two more steps put the results where people work: a table on the job's summary page, which GitHub shows on the run and links from the pull request, and, when the check fails, a BCF file of the failures to open in Bonsai.

[`standard/ids_report.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/standard/ids_report.py) does both. IfcTester has a BCF reporter of its own, but it makes one topic per failing element, and a failure that matters usually comes in hundreds. The structural model, run against the design-stage IDS as [Chapter 98](../part-15-running-bim-in-a-practice/98-bim-execution-plan.md#check-the-register) runs it, shows why, and what grouping does instead. From `project/harbour`:

*Terminal · project/harbour · external Python, IDS report*

```text
$ python standard/ids_report.py ../harbour-str/STR-02-analysis.ifc ids/RHQ-EIR-design.ids --bcf str.bcf
### IDS check: `STR-02-analysis.ifc`

| IDS | Specification | Applies to | Failed |
| --- | --- | ---: | ---: |
| RHQ-EIR-design.ids | Building elements are classified in Uniclass | 344 | **344** |
| RHQ-EIR-design.ids | Building elements have a DIN 276 cost group | 344 | **344** |
| RHQ-EIR-design.ids | Doors have a fire rating | 0 | 0 |
| RHQ-EIR-design.ids | Spaces are numbered, named, classified and on a storey | 0 | 0 |
| RHQ-EIR-design.ids | No proxy elements | 0 | 0 |

688 failures in 56 groups, by type:

| Specification | Type | Elements |
| --- | --- | ---: |
| Building elements are classified in Uniclass | CO-400 | 142 |
| Building elements have a DIN 276 cost group | CO-400 | 142 |
| Building elements are classified in Uniclass | CW-250 | 67 |
…
wrote str.bcf: 56 topics for 688 failures
```

The output is Markdown, so on GitHub's summary page it's two tables. The second is the useful one: 688 failures are 27 types left unclassified, and one plate with no type at all. Classifying the 27 types, as build step 13 classified the architecture's, clears 686 of them, because an occurrence inherits its type's classification. The same holds for the BCF file: IfcTester's reporter would make 688 topics, and this one makes 56, one per specification and type, each with a viewpoint that selects every element of that type that failed. Load it in *BCF* ([Chapter 69](../part-10-coordination-in-practice/69-bcf-and-bcf-servers.md)), open a topic, and the 142 columns of `CO-400` are selected in the model.

In the workflow, the report runs after the issue check, `if: always()`, so it runs whether the check passed or not: a passing run gets a table of zeros on its summary page, which is the record that the check ran. The BCF file is uploaded only when the job failed. `$GITHUB_STEP_SUMMARY` is the file GitHub collects each step's Markdown in, which is why the script appends to it rather than overwriting.

### Packaging

The `package` job builds the extension's zip and its repository listing with [`build_extension.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/scripts/build_extension.py), a short script that does what `blender --command extension build` and `server-generate` do ([Chapter 87](87-packaging-an-extension.md)), without Blender. Its test checks it puts exactly the files in the zip that Blender's own build put in version 1.1.0's.

Every run keeps the package as a downloadable artifact for 14 days, so a reviewer can install exactly what a pull request would release. On a tag such as `corner-curtain-wall-v1.1.0`, the job also checks the tag against the manifest's version, refusing to release a package whose version disagrees with its tag, and attaches the zip and `index.json` to a GitHub release. Copy them to the office's extension repository, and every Blender following it offers the update.

## Releasing a new version

1. Change the code and its tests on a branch; open a pull request. CI runs on both systems.
2. Run the Blender tests from Chapters 86 to 88 on the test machine with `blender -b`, against the package the pull request built.
3. Raise the version in `blender_manifest.toml`: the third number for a fix, the second for a feature.
4. Merge, then tag the merge commit `corner-curtain-wall-v<version>` and push the tag.
5. Copy the release's zip and `index.json` to the office's extension repository.

## Every fix gets a test

When a bug is found, the fix comes with a test that would have caught it, so it can't come back unnoticed. [Chapter 84](84-corner-curtain-wall.md#what-a-curtain-wall-is-in-ifc) found one in the tool: it asked IfcOpenShell for transoms of type `TRANSOM`, which IFC doesn't have.

Writing the test showed the bug had never reached the model. A part whose type defines its predefined type shouldn't repeat it, so assigning the type clears the part's own value, and every transom came out a `MULLION` because its type was one. The fix was still worth making, and the test still worth adding: it checks the property that matters, not the line that was wrong:

*External Python · pytest · inspect types on a clean fixture*

```python
def test_parts_take_their_kind_from_their_type(setup):
    """No part overrides its type's predefined type, or carries an object type of its own."""
    model, storey, mullion, glass = setup
    wall = add_corner_curtain_wall(model, storey, [(0, 6), (0, 0), (12, 0)], 3.4, mullion, glass)
    kinds = {(p.is_a(), p.PredefinedType, p.ObjectType, U.get_type(p).PredefinedType)
             for p in U.get_decomposition(wall)}
    assert kinds == {("IfcMember", None, None, "MULLION"), ("IfcPlate", None, None, "CURTAIN_PANEL")}
```

If a later change makes parts without types, or gives them their own kind, this fails. The fix went out as version 1.1.1: a fix, so the third number.

## Running it before you push

Everything CI runs, you can run first. A Git **pre-push hook** makes it automatic: Git runs it before each push and stops the push if it fails. [`project/tools/hooks/pre-push`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/hooks/pre-push) runs the tool and recipe tests, but only when the commits being pushed change the tools or the standard:

*Shell · local hook source · external tests before push*

```sh
while read local_ref local_sha remote_ref remote_sha; do
    [ "$local_sha" = "$zero" ] && continue                       # deleting a branch
    if [ "$remote_sha" = "$zero" ]; then range="$local_sha"; else range="$remote_sha..$local_sha"; fi
    if git diff --name-only $range -- project/tools project/harbour/standard | grep -q .; then
        echo "pre-push: testing the tools and recipes..."
        python -m pytest project/tools project/harbour/standard/recipes/tests -q -p no:cacheprovider -x \
            || { echo "pre-push: tests failed, push stopped (git push --no-verify to skip)"; exit 1; }
    fi
done
```

Hooks aren't copied with a clone, so each person turns it on once in their clone:

*Terminal · disposable checkout · record the previous hooks path and restore it after testing*

```text
git config core.hooksPath project/tools/hooks
```

That setting moves *all* of the clone's hooks to `project/tools/hooks/`: from then on Git ignores `.git/hooks`, including Chapter 57's pre-commit hook if you installed it there. So the folder has both. [`project/tools/hooks/pre-commit`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/hooks/pre-commit) runs Chapter 57's hook with `ISSUE_ROOT=project/harbour`, the project's folder in this repository. Check that both fire before you rely on them: a bad model staged in `project/harbour/issue/` is refused at commit, and a push that breaks a tool test is refused at push. [`test_pre_commit.sh`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/standard/test_pre_commit.sh) tests the commit side in both layouts.

Tested in a clone pushing to a scratch repository, a push that changed only a chapter went straight through, in a twentieth of a second. A push that moved the curtain wall's bottom transom up **half a millimetre** was stopped:

```text
pre-push: testing the tools and recipes...
FAILED project/tools/corner_curtain_wall/tests/test_core.py::test_matches_the_harbour_curtain_wall
1 failed, 9 passed in 21.76s
pre-push: tests failed, push stopped (git push --no-verify to skip)
error: failed to push some refs
```

It's the regression test of [Chapter 85](85-geometry-from-code.md#tests) that caught it: the rebuilt Level 1 wall no longer matched build step 5's to a tenth of a millimetre. `-x` stops at the first failure, so a broken push is refused quickly.

The hook is a convenience, not a gate: `--no-verify` skips it, and it only runs where someone has turned it on. CI is the gate. Keep the hook to the tests that take seconds, and leave the slow ones, such as the model check, to CI.

## Common problems

**CI fails, and it passes on my machine.**
: A version differs: compare `pip list` with the workflow's pins. Or a file the test needs isn't committed: CI checks out only what's in Git.

**Only Windows fails.**
: Usually a path written with `/` by hand, a file opened without `encoding="utf-8"`, or a subprocess started without the environment variables Windows needs, such as `SYSTEMROOT`.

**The release job says the tag doesn't match the manifest's version.**
: As intended. Raise the version in `blender_manifest.toml` in a commit, and tag that.

**The pre-push hook doesn't run.**
: Hooks are per clone: run `git config core.hooksPath project/tools/hooks` in this one. On Windows, Git for Windows runs it with its own `sh`; `python` must be on the `PATH` that Git sees.

**The workflow didn't run.**
: The change didn't touch any of the paths it watches. Run it by hand with **Run workflow** on the repository's *Actions* tab (the `workflow_dispatch` trigger), or widen `paths`.

**Chapter 57's pre-commit hook stopped running.**
: `core.hooksPath` is set, so Git only looks in that folder. Use the `pre-commit` in `project/tools/hooks/`, or copy your hook there.

## Checkpoint

`ARC-28-sustainability.ifc` now classifies `RC-250`, and passes all eight issue checks. New: `.github/workflows/tools.yml`, the recipe tests, `project/tools/scripts/build_extension.py` with its tests, and the hooks `project/tools/hooks/pre-push` and `project/tools/hooks/pre-commit`.

## Next

[Chapter 91](91-ifc-data-outside-blender.md) works with the Rheinhafen Quarter's data outside Blender: SQL, pandas and notebooks.

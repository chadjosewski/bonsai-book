---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [141 · Contributing the tool upstream](../v1-5-part-17/141.md).

# 92. Contributing to Bonsai and IfcOpenShell: offering the corner tool upstream

--8<-- "tested-on.md"

The corner curtain wall tool works, is tested, and is packaged for the office. But every office using Bonsai has the same missing tool, and an extension maintained by one office is a tool that ends when that office stops maintaining it. The lasting fix is upstream: in Bonsai itself, maintained with it, tested with every release. This chapter is about how to get there. That turns out to be less "write a pull request" than "find out what's already happening, and help it". By the end you'll know how the IfcOpenShell project takes contributions, what it already has in progress for curtain walls, and what the Rheinhafen Quarter's tool can usefully offer it.

## Concepts

### Where the code would live

IfcOpenShell is one repository with many packages. Two matter here, and they have different licences:

| Package | What goes there | Licence |
| --- | --- | --- |
| `src/ifcopenshell-python` | The library: `ifcopenshell.api` (one authoring function per file, such as `api/geometry/add_slab_representation.py`), `ifcopenshell.util` (pure helpers), their tests in `test/api` and `test/util` | LGPL-3.0-or-later |
| `src/bonsai` | The add-on: `core` (logic, written against interfaces), `tool` (those interfaces, implemented for Blender), `bim/module/<name>` (operators, properties, panels), tests in `test/core`, `test/tool` and `test/bim` | GPL-3.0-or-later |

The tool's three layers map onto those. `core.py`'s function is library material: an `ifcopenshell.util` layout solver with no IFC in it, and an `ifcopenshell.api` function that writes the parts. The operator, properties and panel are Bonsai's. The bridge and MCP server of [Chapter 88](88-mcp-server.md) are the office's own, and stay out of it.

The office's code is GPL. Offering the function to the library means licensing it LGPL, which the office can do because it wrote it.

### How the project takes contributions

The repository's `AGENTS.md` sets out the rules for pull requests, for people and AI tools alike. As of December 2026, in summary:

- **Search for existing work first.** If a pull request already addresses the problem, review or test it rather than submit a competing one.
- **One issue or feature per pull request**, small and focused, in commits that are each easy to review.
- **No extras**: no features beyond the need, no unrelated tidying, no reformatting of code you didn't change.
- **Tests**: changes that can be tested come with tests, with pytest, beside the package's own.
- **Style**: `ruff format` and `ruff`, 120 characters a line, run before submitting.
- **Say when code was written with an AI tool**: in the commit body, in a header comment on new files, and in the pull request's description.

The last one applies here. The tool in this part was written with the assistance of an AI coding tool, like much of this book's code, and anything offered from it has to say so.

Discussion happens in the project's GitHub issues and pull requests, and on the OSArch community forum. A design question, such as "how should Bonsai model curtain walls?", belongs in an issue or on the forum before anyone writes code for it.

## Search first

Searching the IfcOpenShell repository's pull requests for "curtain wall", on 15 December 2026, finds the answer to whether the tool should be offered as it is:

| | What it is | State |
| --- | --- | --- |
| Issue #10044 | *Bonsai: parametric framing systems for railings, curtain walls, storefronts and more*: the approach and roadmap | Open, under discussion |
| Pull request #10045 | *Add parametric framing systems (railings, curtain walls, storefronts)*: about 10,500 lines in 24 files | Open since 23 October 2026, updated 5 December |
| Pull request #8596 | Lets curtain walls bound spaces when Bonsai generates them, and adds them to **Add Boundary**'s automatic mode ([E-34](../appendices/upstream-errata.md)) | Open |

Pull request #10045 is a far more general version of what this part built. By its own description, it adds a **framing system** to the library and to Bonsai: profiled members repeated along a path and up from it, with infill panels between them, held on a type and built for each occurrence from its own path and height, like a wall. It covers railings, storefronts, curtain walls, screens and stud walls; it has spacing modes, modules, openings, corners where verticals butt and horizontals are mitred or butted; and it comes with 314 tests. Its description says it was written with the assistance of an AI coding tool, and names the parts.

So the project's own rule decides it: **don't submit the corner tool as a competing pull request.** Help the framing system instead.

## Read it against the specification

Before testing anything, read what the pull request says it does, and set that beside [Chapter 84's specification](84-corner-curtain-wall.md#what-the-tool-has-to-do). The pull request carries its own design notes, `docs/dev-notes/framing-system.md`. Read at its latest commit on 15 December 2026 (`63d60d7`, from 5 December), they answer most of the specification's points. This is a reading, not a test: the code hasn't been run for this chapter.

| The specification asks for | The pull request, by its design notes |
| --- | --- |
| One `IfcCurtainWall`, its parts **aggregated** into it | Phase 1 writes the members and panels as shape items in the host's **own body**, grouped by material. Writing them as aggregated `IfcMember` and `IfcPlate` parts is planned as a switch, but deferred |
| Every part typed, its shape from its type's profile | The system lives on the host's type as JSON in a `BBIM_Framing` property set, which names a profile for each member entry. Materials come from a constituent set, one constituent per entry |
| Panels on a 1.35 m module, an equal make-up panel at each end | A `FIXED` spacing with the remainder split between both ends is close. Whether it gives Building A's widths, with the three-quarter-module minimum, is what the test would show |
| A glazed corner without a post: the shorter run's glass and transoms through to the outer face | Corner members are optional. Verticals can **butt** at a corner (one member per leg) and horizontals can butt with either leg running through. The notes don't describe glass running through a corner with no member there |
| Each part schedulable: glass sizes, mullion lengths | Not in phase 1. The notes themselves say parts output is what will make glass sizes schedulable |
| No two parts sharing volume | Tested in its own suite, for its own cases |

That changes what a review should say. The first question for this curtain wall isn't the corner. It's the output: a curtain wall that's one element with one body can't yet be scheduled pane by pane, or carry the six ground-floor doors of [Chapter 84's survey](84-corner-curtain-wall.md#survey-whats-there) as doors. The notes already say so and plan for it, so a review can be short on that point: one more real project that needs parts output, and why.

## What to offer instead

The Rheinhafen Quarter's curtain wall is a good test case for the framing system, because it has the one thing the pull request's description doesn't mention: a **glazed corner without a post**, where the shorter run's glass and transoms run through to the outer face and the longer run's stop against them. It also has a precise acceptance test: [Chapter 85](85-geometry-from-code.md)'s regression test, which knows where every one of Level 1's 93 parts should be, to a tenth of a millimetre.

What's worth offering, in order:

1. **A test of the pull request on a real case.** It has to be run where the pull request's own instructions say: its notes give the setup it was tested with. Check out the pull request's branch in a clone of IfcOpenShell (`gh pr checkout 10045`), build the Level 1 curtain wall as a framing system, and compare each member and pane in its body with Chapter 85's 93 boxes. In phase 1 they're items of one body, not parts, so compare the items' extents. Either it matches, which is evidence for the pull request; or it differs, and the differences are specific and reproducible.
2. **A review comment with what you found.** Facts first: what was built, with which settings, what matched and what didn't, and the model and script to reproduce it. A review that says "here's a real project's curtain wall, here's what happened" is the kind maintainers can act on.
3. **If the post-less glazed corner isn't covered, a feature request** on issue #10044, with the rule from [Chapter 84](84-corner-curtain-wall.md#what-the-tool-has-to-do) and the test that checks it. Not code yet: the framing system's design should decide how a glazed corner is expressed in it.
4. **Only then, if the maintainers want it, a small pull request** that adds the glazed corner to the framing system, after #10045 is merged, with its test adapted from Chapter 85's and the AI-assistance note.

The same goes for [E-34](../appendices/upstream-errata.md), the missing curtain-wall boundaries of [Chapter 81](../part-12-construction-and-operation/81-sustainability-energy-carbon.md). Pull request #8596 is already open. The Rheinhafen Quarter's offices, whose curtain wall is made of members and plates rather than one standalone element, are a useful test of whether it covers that case too, and a comment saying so is a contribution.

!!! note "Nothing has been posted"
    This chapter describes the steps; it doesn't take them on the project's behalf. A review, comment or pull request goes to a public project under someone's name, so it's that person's to write and send.

## A draft review comment

Something like this, filled in with real results once the test has been run:

```text
Tested #10045 at <commit> on a real project's curtain wall: four storeys, 1.35 m
module, 60 x 200 mullions, 40 mm glass, returns at both ends with glazed corners
(no corner post; the shorter return's glass runs through to the outer face).

Model and script: <link>. The script builds Level 1's wall as a framing system and
compares each part's bounding box with the reference, built by hand (93 parts).

Result: <n> of 93 parts match to 0.1 mm. The differences are <…>.

The glazed corner: <covered by …> / <not expressible: verticals butt at corners,
and there's no option for infill-to-infill>. Happy to open a feature request on
#10044 with the rule and a test if that's useful.

The test script was written with the assistance of an AI coding tool.
```

## Keeping the extension until then

Until the framing system is released in a Bonsai the office uses, the extension stays: pinned to Bonsai 0.9 ([Chapter 87](87-packaging-an-extension.md)), tested in CI ([Chapter 90](90-validation-in-ci.md)). When a Bonsai release ships framing systems, the pin refuses to load the extension on it, and that's the prompt to try the office's curtain walls with Bonsai's own tool. If it does what the extension did, retire the extension, and keep its regression test as a check on the real thing.

## A small fix, start to finish

The curtain wall tool was a feature, and the right move was not to send it. A bug fix is the opposite case: small, testable, and wanted. This book found one in [Chapter 95](../part-14-specialist-domains/95-large-models.md#splitting-by-storey-on-windows): IfcPatch's SplitByBuildingStorey fails on Windows ([E-40](../appendices/upstream-errata.md)). Here it is taken as far as a contribution goes before someone presses *Submit*. The files are in [`project/tools/upstream/`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project/tools/upstream).

### Search first, again

`gh search issues` and `gh search prs` on the recipe's name, in December 2026, find three things that matter:

- **Issue #4721**, closed in 2024: a user's problems with the recipe, and a maintainer's view that its code is old and could be rewritten. Nobody has rewritten it.
- **Pull request #9141**, open since July 2026: it removes a dead branch in the same function and adds the recipe's **first tests**. It doesn't touch the temporary file.
- **Pull request #2749**, merged long ago: the output folder argument.

So nobody has reported or fixed the Windows failure, but an open pull request is changing the next line and adding the test file a fix would add to. Sending a competing pull request now would make two reviews where one would do, and the second to merge would have to be rebased. The project's rules say to review or test existing work first, and that settles the order: comment on #9141, then send the fix after it.

### Reproduce it, on both systems

A fix you can't show working isn't one. [`check_e40.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/upstream/check_e40.py) applies the diff to the installed recipe *in memory*, so it never edits Bonsai's copy, splits a model with it, or with `--unfixed` uses the recipe as installed, and checks four things: it runs, it leaves no temporary IFC file behind, there is a file per storey, and each file holds the elements contained in that storey. Run in a background Blender, it uses the IfcOpenShell Bonsai ships:

*Terminal · background Blender · temporary recipe regression test, preserve the original installation*

```text
$ blender -b --python check_e40.py -- ARC-07-interiors.ifc out-fixed
win32, IfcOpenShell 0.9.0.post1, fixed: PASS
$ blender -b --python check_e40.py -- ARC-07-interiors.ifc out-unfixed --unfixed
win32, IfcOpenShell 0.9.0.post1, unfixed: FAIL: raised RuntimeError: Failed to write to path:
'C:\Users\…\AppData\Local\Temp\tmpxw_8fi7g.ifc', could not replace the existing file.; left 1 temporary file(s) behind
```

On Linux both pass: the failure is Windows'. That matters for the review comment: #9141's new tests will pass on the Linux machines most contributors use, and fail on Windows.

### The fix

[`E-40.diff`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/upstream/E-40.diff) is 49 lines, most of them context:

```diff
-        temp_file = tempfile.NamedTemporaryFile(suffix=".ifc", delete=False)
-        self.file.write(temp_file.name)
+        # Close the handle before writing to the path: Windows can't replace a file that is open.
+        handle, temp_path = tempfile.mkstemp(suffix=".ifc")
+        os.close(handle)
+        try:
+            self.file.write(temp_path)
+            self.split(temp_path, output_dir)
+        finally:
+            os.unlink(temp_path)
+
+    def split(self, temp_path: str, output_dir: Path) -> None:
+        from shutil import copyfile
```

Three choices in it follow the project's rules. It fixes one thing: the temporary file. The loop that does the splitting moves into `split()` unchanged, so the diff doesn't re-indent forty lines and the reviewer sees only what changed. And it drops the two imports the move made unused, and nothing else, which `ruff check` would have asked for anyway.

### What the test found besides

Checking each file's contents found something the fix doesn't touch. The recipe keeps only elements *directly* contained in a storey. A curtain wall's members and panels, a ramp's flights, and every opening belong to their storey through another element, so they're dropped, and the relationships that pointed at the openings stay, pointing at nothing. On `ARC-07`, across the ten files: 429 parts of aggregates and 164 openings missing, and 305 voids and fills relationships left empty. Walls in the split files lose their openings, and geometry fails on them. ExtractElements, which Chapter 95 uses instead, keeps all of them, though not the fills and wall joins between them ([E-42](../appendices/upstream-errata.md)), which Chapter 95's script puts back.

That's errata [E-41](../appendices/upstream-errata.md), and it is **not** part of this fix. It's a different problem, with a larger answer, likely the rewrite #4721 talked about. It goes in an issue of its own, with the numbers, so the Windows fix stays small enough to review in a minute.

### What's ready, and what isn't sent

| File | For | Sent? |
| --- | --- | --- |
| `E-40-review-comment.md` | Pull request #9141: its tests will meet E-40 on Windows; offers the fix as a follow-up or to fold in | Posted 17 December 2026 |
| `E-40.diff`, `E-40-pull-request.md` | The fix, and its description with the before-and-after table, after #9141 | Not yet |
| `E-41-issue.md` | The missing parts and openings, as an issue | Posted 17 December 2026, as issue #10580 |
| `E-42-issue.md`, `E-42.diff`, `E-42-pull-request.md` | ExtractElements' lost fills and wall joins: the issue, and the fix with three tests | Posted 18 December 2026, as issue #10593 and pull request #10594 |
| `E-41-correction-comment.md` | #10580 said ExtractElements keeps everything; it doesn't quite | Posted 18 December 2026 |

Each says it was prepared with an AI tool's assistance, as `AGENTS.md` asks. None is sent from a script or by an agent on its own: a person who can answer the reviewer's questions reads each one, checks it against the repository's main branch on the day, and decides to post it. On 17 December main still had both problems and nobody had reported them since, so the comment and the issue went out; the pull request waits for #9141. Until it's merged, the office's work-around stands: ExtractElements per storey, with the fills and joins put back.

## Common problems

**A pull request sits for weeks without review.**
: Large ones especially. Smaller, focused ones, with tests and a clear description, get reviewed sooner; a review of someone else's pull request is often the quickest way to learn what maintainers look for.

**CI fails on formatting.**
: Run `ruff format` and `ruff check` on the files you changed, with the repository's `pyproject.toml`, before pushing.

**The change touches both the library and Bonsai.**
: Split it: the library part first, with its tests, and Bonsai's after it, in a separate pull request that uses it.

**The pull request's description and its code disagree.**
: Code moves faster than descriptions. Read the design notes and tests at the commit you're reviewing, and name that commit in your review, as this chapter does.

**Your office's code can't be relicensed.**
: Then it can't go into the library. Describe the behaviour and the test in an issue, and let someone write it afresh.

## Checkpoint

No changes to the models or the tool. A draft review comment for the curtain wall work, and in `project/tools/upstream/` the E-40 fix, its test, a review comment, a pull request description and an E-41 issue, none of them sent.

## Next

Part 14 turns to specialist domains, starting with [Chapter 93](../part-14-specialist-domains/93-infrastructure-ifc4x3.md).

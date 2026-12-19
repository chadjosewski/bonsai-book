# Bonsai for Blender: In Practice

## Adversarial review and revision plan for v1.5.0

**Chad Josewski · 19 December 2026 · Four volumes**

[Chapter map and old numbers](contents.md) · [Reader exercise](manuscript/brief.md) · [Teaching plates](manuscript/atlas.md) · [Evidence and answer key](companion.md)

**The first decision belongs to the reader.** Ask where the office bridge lands before disclosing how much of the warehouse floor the architects kept. Let a reader save a different scheme, return to it with a cost plan or a section and change their mind. The shared model still follows one agreed brief.

**Scope.** This revision integrates *AI as a design partner in Bonsai for Blender* into the 19 December review of v1.4.3, build `5de6418`. The observations, PDF pages, numbered findings and original tests refer to that build. The public source at [`2871db8`](https://github.com/chadjosewski/bonsai-book/tree/2871db892cee639646b35882a063ee070850a4e8) publishes Foundations v1.4.2. Its matching exercises are edited in place. The linked manuscript passages are for the later volumes and the atlas. They do not change an issued drawing, IFC, production scene or release tag.

**Numbering.** Use the [20-part, 165-chapter order](contents.md#contents-at-a-glance) for new work. The 140 source lessons, including decimal chapters, keep their existing identifiers. The [reverse lookup](contents.md#old-chapter-lookup) joins the two. Below, bare chapter numbers in observations and source tables refer to v1.4.3. The linked destinations, new lesson text and rows labelled v1.5.0 use the new order. Shot `109-04` still means the market hall even though its manual procedure moves to 146.

### The warehouse in v1.5.0

**Design revision · 19 December 2026.** The fictional 1928 warehouse starts with round-headed brick arches. The refurbishment preserves the visible interior brick and replaces the windows within those arches. The first-floor west gable at the bridge is the single change of use. No new arches are being cut into a rectangular survey. The rectangular heads and continuous 80 mm calcium-silicate lining in the reviewed build belong to the design history.

| Where the change lands | What to do before accepting the revision |
|---|---|
| [21 · Door and window types](../../docs/part-3-building-elements/18-openings-doors-windows.md#when-a-standard-type-is-not-enough) and [26 · Canopy](../../docs/part-3-building-elements/22-custom-elements/index.md#make-a-canopy-from-separate-parts) | Move F565–569 and its repeated copies into the body of the book. Use the glazed balcony door, draw the curved profile and matching void, then transfer the method to a steel and glass canopy. Appendix E becomes a file and test index. |
| [52–53](manuscript/brief.md) and [61–62](manuscript/quarter.md#heads) | Change the survey premise in the brief, reference sketches, type library, ARC-08 and the refurbishment sequence. Retain 37 arched masonry positions. Separate removed assemblies from retained openings. Resolve the west portal head, support and infill before issuing it. |
| [75](manuscript/quarter.md#overlay), [89–92](manuscript/quarter.md#estimate) and [T-02](manuscript/atlas.md#hall) | Regenerate the three phase views, elevations, wall details, window schedules, estimate, programme and material ledger. Reassess the glazing fraction, wall performance, daylight and moisture strategy. Neither an old rate nor an old thermal result carries forward automatically. |
| [142–151](manuscript/advanced.md#light) and [154](manuscript/advanced.md#column) | Preserve the old dark render as a diagnostic case. Replace the current view, wall materials, references and export from revised geometry. Check the brick reveal, spring line and clear entrance before accepting the new control. Reconcile changed and retained IDs. |

**What can be inspected now.** The [existing](../../docs/downloads/custom-parts/warehouse-1928.ifc) and [proposed](../../docs/downloads/custom-parts/warehouse-reuse.ifc) wall studies, [door and canopy model](../../docs/downloads/custom-parts/glazed-doors.ifc), [source](../../docs/downloads/custom-parts/custom_parts.py) and [tests](../../docs/downloads/custom-parts/test_custom_parts.py) accompany the main lessons. They demonstrate the design independently of the unreleased full build. The [warehouse change record](companion.md#warehouse) separates the scripted checks from the outstanding project revisions.

### The design decisions in this revision

There are five main encounters with AI. Each has a complete route using a sketch, a colleague or the supplied comparison. Short checks elsewhere follow a change into another deliverable. Routine commands need no extra prompts.

| v1.5.0 | What the reader decides | Evidence to keep | Where a wrong answer shows up |
|---|---|---|---|
| [53 · Where does the bridge land?](manuscript/brief.md#bridge) | Which bays to retain, how far to turn the glass and which part of a convincing view to reject | Two sections, a marked view and a decision note, written before the [project answer](manuscript/agreed-brief.md) | [62 and 75](manuscript/quarter.md#gable) expose a window in the wrong place. R03, R04b and I03–I05 apply. |
| [88 · Defend the alternative](manuscript/quarter.md#options) | What new evidence could overturn the reader’s first choice? | The strongest argument against the preferred scheme and one test on a branch | [89](manuscript/quarter.md#estimate) checks the assignment behind item 334. See I12 and R01. |
| [138 · Permit one operation](manuscript/advanced.md#permission) | Which corner rule is repeatable and which actions may an agent take? | Reversed-order and equal-run tests, a refusal, one accepted result and a reopened copy | A repeated call doubles geometry or an unrelated object changes. See R01 and R05. |
| [142 · Revisit the view](manuscript/advanced.md#light) | Which differences are lighting, which are deliberate design and which are model faults? | Marked concept, ARC-28 comparison, measured bands and a section through the arch | A rectangular void surrounds an arched frame, or a replacement blocks the bridge. See R03 and V03–V04. |
| [151 · Repeat the manual shot](manuscript/advanced.md#assisted) | Whether an assisted result matches the approved manual brief | [146](manuscript/advanced.md#manual) control, lamps-off and restored images, authorised changes, scene comparison and unchanged IFC | The image improves only by hiding a column, moving a wall or altering a source. See V01–V05 and T02. |

**A second decision belongs to another profession.** Keep the west-core shaft as the cross-discipline change in §2. [95, 103 and 104](manuscript/services.md) ask what the architect could keep and what the mechanical designer must still resolve. [112, 114 and 115](manuscript/services.md#schedules) turn the answer into an issue check and a client reply. [Atlas A and T-02, T-03 and T-05](manuscript/atlas.md) give the reviewer a way to challenge both stories on paper.

**Start with evidence.** Survey observations establish existing fabric. A dated brief records design approval. A named IFC, selection and section show what was modelled. The final sheet or priced selection establishes what a recipient sees. Only the operator can settle the closing arrangements. A reader can accept the quality of light in an image, reject its stair position and still discover an error in the model.

**Publication status.** The new text and exercises are drafts for reader testing. Keep the release hold on the mismatched examples and outputs. [The pilot and checks](companion.md#pilot) separate completed comparisons from work that still needs a reader, model author or issuer.

**Editorial decision** — Hold the definitive-manual designation until a reader can reproduce the examples from the public release and trust the printed checks. Keep the four volumes. The most valuable addition is a continuous worked path through a change, from the original IFC to every affected deliverable. Several chapters already teach how a plausible result can conceal a mistake. Applying their own tests to the book exposes some of its biggest defects.

### Review index

1. [Release blockers](#1-release-blockers) — missing dependencies, a failed printed exercise, demolition in the finished hall, a displaced site diagram, reversed coordinate advice, unsafe file forks and an HVAC test that can read the wrong file.
2. [Order and consolidation](#2-order-and-consolidation) — a revised reading order and a place for each specialist subject.
3. [Detailed corrections](#3-detailed-corrections) — errors, ambiguities, confidence and reader tests.
4. [HVAC and building services](#4-hvac-and-building-services) — a proposed full part and exercises.
5. [Georeferencing and GIS](#5-georeferencing-and-gis) — a survey-to-city workflow.
6. [Visualization](#6-visualization) — what to keep, finish, move and illustrate.
7. [Digital twins](#7-digital-twins) — identity, replay, failure and handover.
8. [Drawing and image audit](#8-drawing-and-image-audit) — evidence by page and a prioritized shot list.
9. [Coverage by part](#9-coverage-by-part) — additional depth and exercises throughout the manual.
10. [Production and acceptance](#10-production-and-acceptance) — release tests, scope boundaries and sequence.
11. [Evidence and limitations](#11-evidence-and-limitations) — coverage, external sources and reproducibility.

**Page key** — F = Volume 1, Foundations. I = Volume 2, Intermediate. A = Volume 3, Advanced. D = Volume 4, Drawings. Numbers are one-based PDF pages, including front matter. Thus I465 means page 465 of Intermediate. Sheet numbers such as A-601 identify drawings. Chapter numbers include the decimal lessons. The separate seven-page file `Bonsai-5de6418-Visual-Review.pdf` reproduces the principal visual comparisons. All findings needed to act on them are also below.

**Priority** — P0 blocks a published path, risks the source model or produces a materially misleading result. P1 can give a reader a wrong conclusion or leave a substantial procedure incomplete. P2 improves depth, teaching or retrieval. “Observed” describes the supplied pages, calculations or files inspected. “Public snapshot” refers to a different build of the examples. “Retest” means the symptom needs a controlled run before prescribing the exact UI or output. A proposed exercise is an editorial recommendation.

### First corrections to put on the editor's desk

| Location | Immediate action |
|---|---|
| I18–19 and I46–48 | Replace the site diagram's origin, which is 1.78 km out. Redraw the true-north arrow and correct the sign in the recovery step. |
| I465, D18 and D38 | Restore the nine missing or clipped door marks. Repeat the exercise on the issued PDF. |
| D26–30, A246–248 and A391 | Resolve whether the demolished walls and shed belong in each deliverable. |
| I202 and I404–411 | Fork the IFC explicitly and run both the broken and repaired airflow checks on that working copy. |
| A391–424 | Finish or reclassify all 19 placeholder results before advertising a completed production workflow. |
| A429–432 | Resolve the 4,094 versus 4,102 population conflict against one frozen export. |
| All four volumes | Publish and verify an edition-specific examples package. The public files sampled match a different build. |

### What should change most

| Subject | Decision for v1.5.0 | What would make it worth the pages |
|---|---|---|
| HVAC | **Give it a full part. Highest priority for new teaching.** | Author, size, break, repair and issue one system by hand. Show the boundary between modeled geometry, assigned systems, connected flow and engineer approval. |
| Visualization | **Consolidate into a full production workflow.** Finish the existing draft first. | One reproducible manual still, a comparison to an issued plan, an animation and a portable handoff. Make agent prompts optional. |
| GIS | **Give it a coherent multi-chapter part** with an early compulsory coordinate lesson. | Carry real control points through federation, phase-filtered extraction and independent GIS readback. Include a wrong result that looks geographically plausible. |
| Digital twins | **Move source Part 18 to Part 19 and expand the operational middle.** | Show a recorded data stream, stale and missing values, changed identity and recovery before adding a third engine. |
| Drawing production | **Give the issued set its own acceptance chapter.** | Prove that every schedule row, tag and section reference survives the last crop and the final print. |
| Design judgement | **Use the five linked encounters above.** | Defend an alternative, reject a plausible suggestion and find an error by inspecting the issued result. Give equal credit on the manual route. |
| Practice and data | **Move small parts earlier.** | Set naming, tolerances, issue state, responsibility and evidence requirements before the first cross-discipline exchange. |

Preserve the KMU → Rheinhafen → Moorbrück progression, the deliberate faults, the candid limitations in the later services chapters, and the separate vector drawings. The best pattern in the book is I478. A light belongs on one floor, the next floor must lack it at that location, and the next floor can still legitimately contain another symbol elsewhere. That is a far better check than comparing two totals. Use that pattern across all four volumes.

## 1. Release blockers

### R01 · P0 · The release cannot be reconstructed from the printed links

**Observed in the public snapshot.** F7 promises a manifest tying files to the build. All four p9 edition pages link to an edition-specific change log. A392 and A398 explicitly instruct the reader to avoid the default branch and use `edition-2026-12-18`. At review time the named release and change log did not resolve publicly. The published tag list I could retrieve contained `v2-preview`, pointing to `87c59ceb`. I could not obtain the corresponding manifest there. The public default branch I inspected had 885 paths in its manifest and reported book build **`6766098`**, different from **`5de6418`**.

Of 399 distinct external URL targets in the PDFs, 322 point to the examples repository. Of those, **316 contain `/main/`**, five use the named edition and one points to the repository root. A reader can download a plausible file, execute the right procedure and get a different answer. The discrepancies below are visible examples. A public file mismatch alone does not establish an error in the author's private build.

| Reader entry point | What goes wrong | Required repair |
|---|---|---|
| F9, I9, A9, D9 | The dated `CHANGELOG.md` target was unavailable. | Publish the frozen change log, manifest and compatibility matrix before building the PDFs. |
| A392, A398, notes 199–202 | The required tag, `kits/chapter-109/`, `chapter-109-kit.zip` and the Agent Bridge route cannot be followed as printed. | Fetch a fresh anonymous copy of the release. Open each scene and verify the manuscript, production JSON and prompt file against that exact copy. |
| A139–150, especially A149 | The separate `project/tools/agent_bridge` path could not be obtained. The corner-curtain-wall teaching extension and the bridge are distinct dependencies. | Identify which tool each lesson needs. Supply a versioned package, installation proof, refusal example and uninstall path for each. |
| I465, note 108 | `project/harbour/checks/marks_on_sheets.py` was absent from the public manifest and the referenced path did not resolve. | Ship the script **and** the actual sheet inputs or a tested recipe to produce the right folder from a clean release. |
| F565–570, especially F566, F568–569, repeated in I and A | The referenced custom-parts script and its test were unavailable at the checked paths under `project/tools/`. | Move the teaching into 21 and 26. The studies linked above supersede the standalone appendix examples. Confirm the production generator, rebuild path and opening checks separately in the full issue. |
| F360–361, F400, F411, F426, F435 | Some body paths abbreviate `project/ids`, `drawings`, `layouts` or `schedules` where the linked destination includes `project/kmu/`. | Declare the current directory in every procedure. Print the path a reader can actually enter. |

**Acceptance test.** Assemble the release from a machine without the author's checkout. Download the exact archive a reader sees. Verify file hashes, extract sidecars, open sample IFC and Blender scenes, locate a sheet, run a check and follow every referenced release path. A passing HTTP status can still deliver HTML, a login page, a pointer file or another edition. Test the content. Allow one explicitly labeled “latest” link for errata. A redirect that lands on the correct public resource is not a defect.

**v1.5.0 dependency.** Bundle the unmarked exercise and the agreed section separately. Match the original concepts, phase files, tender cost assignments, construction sheets, shot settings and answer key to the candidate manifest. The [case history](companion.md#history) pins historical evidence independently. A historical prompt or image can predate the current survey.

### R02 · P0 · The book's signature drawing test fails on its own schedule

**I465, D18 A-100 and D38 A-601. Visual appendix 1.** The text describes recovering a basement door that fell outside the plan and tells the reader to locate `AU1-D008` first in the schedule, then on the plan. The door is visible on the plan. **The schedule is clipped.** The last complete line in the door-mark column ends at `A05-D032`. Only the tops of `A05-D033` through `A05-D035` remain. `AU1-D003` through `AU1-D008` do not appear in the visible table. `AU1-D001` and `AU1-D002` are already listed under another type.

I found **109 unique door marks and 128 window marks** on D18–27. Only **100 complete door marks** could be recovered in the readable schedule on D38. A successful plan-tag test cannot catch the missing schedule tail. The observed fault is in the issued page. It does not prove that nine doors are absent from the IFC.

**Fix the output, then the lesson.** Give the schedule enough vertical space or split it across sheets with repeated headers, type labels and a continuation reference. Move the title clear. Check the rendered bottom row at final sheet scale. Generate a list of distinct IDs from the issue model, the schedule source, the placed table inside its visible boundary and the issued plans. Compare the sets in both directions and report duplicates independently. Include a test with three additional marks and a long type description to trigger wrapping. Recheck the 46-row A-000 register after any sheet split.

**Public snapshot warning.** The downloadable A-601 I checked contains `AU1-D008`, but I counted only **101** distinct door marks there. The eight balcony-door IDs grouped under `D-135-250` on D38 are absent from that public schedule and the DP grouping differs. The public ARC-33 and schedule evidence reflect a different population, with 101 doors and 174 windows including 38 demolition windows, compared with the book's 109 and 166 before that exclusion. Replacing just D38 from the public branch would create a different failure. Regenerate from one approved issue.

**v1.5.0 consequence.** [T-05](manuscript/atlas.md#last-row) uses the clipped sheet as a failure specimen. A visible zone area on A-601 cannot clear the door list. Chapter 114 needs final-page evidence before a positive issue verdict.

### R03 · P0 · The reusable market hall has incompatible phase states

**I21, I63–70, I248–251, D26–30, A391 and A395. Visual appendix 2.** A-111 on D26 still draws the two transverse walls and the lean-to. A-121 documents the existing condition. A-122 marks those features for removal. A-123 shows the reopened hall without them. The design narrative removes the cross walls at x = 69 and 81 m. A391 directs the reader to A-111 and A-112 to decide where stalls can stand. The control view for the hall depends on an open aisle and the retained support.

**Consequence.** Following the site plan, demolition plan and rendering directions can produce different stalls and circulation. A plan can be accurately drawn from the wrong subset. Neither the presence of a C01 stamp nor a visually convincing render resolves this.

**Fix.** Declare the intended phase and include rules on A-111 and A-112. For a finished layout show retained and new work, exclude demolition, and inspect fills in retained openings. If the overlaid state is intentional, label it as such and direct the furnishing exercise to a dedicated finished plan. Add stair, lift, entrance, gallery edge, bridge landing and retained-column callouts. Match the camera footprint to the plan. Confirm the two walls and shed are absent, the retained column is present and the openings remain accessible. Use the same test for the GIS export in §5. The pages establish a conflict. They do not isolate the exact filter, cache or generation step responsible.

**v1.5.0 consequence.** [T-02](manuscript/atlas.md#hall) tests the phase first. Use a checked finished pair or independently checked teaching views for the two guest routes in 149. The old A-111 alone cannot establish either route. The deliberately swapped window belongs only on an overlay. Keep the operator’s decision open even if both paths are physically clear.

### R04a · P0 · The georeferencing recovery instruction makes the error worse

**I46–48, confirmed against the I47 screenshot, the printed coordinates and the pinned source. Visual appendix 3.** The setup gives **+2.3°** in Angle to Grid North. The screenshot shows XAxisAbscissa = 0.999194395 and XAxisOrdinate = −0.040131793. I48 tells a reader whose northing rises to type **−2.3**. In this input field the implementation already negates the sine. Entering −2.3 reverses the correct ordinate.

For a unit-scale model in metres, let `a` and `b` be those stored axis values. Then `E = E₀ + ax − by` and `N = N₀ + bx + ay`. At x = 48 m, `48b = −1.926326 m`. The negative input would give N = 5,429,029.426, about **3.853 m** from the intended result using unrounded numbers. The origin still passes.

**Suggested replacement for the last paragraph before “Building A's grid”**

> If A/7 is farther north than A/1, return to Angle to Grid North and enter **+2.3°**. Save the edit. The X-axis ordinate should be approximately **−0.040132**. Check A/7 again. Its northing should be **5,429,025.574 m**. Then test D/1. Keep the separately specified True North value unchanged.

| Point | Local XY (m) | Expected easting (m) | Expected northing (m) | Exposes |
|---|---|---:|---:|---|
| A/1 | 0, 0 | 451,560.000 | 5,429,027.500 | Translation |
| A/7 | 48, 0 | 451,607.961 | 5,429,025.574 | Sign and scale along X |
| D/1 | 0, 16.8 | 451,560.674 | 5,429,044.286 | Second axis and axis interchange |

### R04b · P0 · The opening site diagram gives a second origin 1.78 km away

**I18–19 versus I27, I46–50 and A245. Visual appendix 7.** The red A/1 label on the site plan reads **452,800 E, 5,430,300 N**. The specified origin is **451,560 E, 5,429,027.5 N**. The discrepancies are +1,240 m east and +1,272.5 m north, or **1,776.75 m** in plan. The figure also draws and labels **11.51°** between project and true north. The text immediately beneath it says **1.80°** to true north and **2.30°** to grid north. A reader who follows the figure can be far outside the terrain crop on A72 before encountering the later lesson.

**Correction.** Regenerate the figure from the approved site record. Change both numerical labels and the direction of the true-north arrow. Use a separate exaggerated angle inset if the correct separation is hard to see. Give the location of A/1 in large text below the diagram. Search the generated PDF for obsolete coordinates and angles, and project the marked corner back through the calculator. This is independent of the I48 recovery error.

**v1.5.0 consequence.** Keep the early quay illustrations as dated evidence of a prompt error. [The Chapter 52 orientation sketch](manuscript/brief.md#commission) uses project directions and dimensions only. The survey check in [55](manuscript/quarter.md#levels) controls setting out. The sketch cannot replace the corrected survey drawing.

### R05 · P0 · Two procedures can leave the reader editing the wrong file

**F55, F126–128, I49 versus I202 and I406.** F126 correctly distinguishes the IFC project from the Blender scene. I202 says `File › Save As` for the named IFC issue. I406 uses the same wording immediately before deleting the main, branches and fourteen diffusers. A392 legitimately uses Blender Save As to fork a `.blend`. Readers need the distinction most where the consequences are greatest.

**Use this before the first system assignment at I404 and repeat a short checkpoint at I406.**

> Save any changes you intend to keep. Choose **File › Save IFC Project As**. Save the working IFC as `MEC-01-network.ifc` in your exercise folder. Confirm that this is now the active IFC path. Open the working copy again and check that the expected equipment and systems are present. Leave `MEC-01-mechanical.ifc` untouched. If you need to restart, reopen the source and make a fresh working copy.

Apply the analogous instruction at I202, including the real issue filename. Clarify whether the release is created by copying a closed validated file or by making a new active working file. Recheck the original and issue independently. Do not rely on an undo history as the recovery procedure. Retest the specific undo-after-save statement in the named build.

### R06 · P0 · The broken-junction experiment can test a healthy reference file

**I403–411.** I407 asks readers to reverse the inlet of junction 1, then test their file. The airflow values needed for the result are assigned on I409. The printed code opens `harbour-mec/MEC-02-systems.ifc`, even though the reader changed `MEC-01-network.ifc`. A reader could receive apparently perfect output from a different file.

**Repair in this order.**

1. Make the working copy. Build the network. Restore assignments on newly placed objects. Save and reload.
2. Set all fourteen terminal flows to `250/3600` m³/s and check the stored unit and occurrence values.
3. Accept the IFC path as input. Print the resolved path, file fingerprint, terminal count, number reaching the designated endpoint and any unknown values. Show precisely where to run the command.
4. On the working file demonstrate 3,500 m³/h at the riser and 3,000 downstream of the first two takeoffs.
5. Reverse the inlet in that same file, save and rerun. Show the stop location, the absent upstream contribution and the unchanged downstream total. A segment missing from the report is different from a measured zero.
6. Repair, save, reopen and recover the baseline. Only now compare the independent supplied MEC-02 result.

Require one fresh manual replay. I407 is commendably explicit that the supplied network was built by script and the hand path has not been retraced on this release. Move that qualification above the first operation and narrow the chapter's verification banner.

**v1.5.0 placement.** [98 and 99](manuscript/services.md#network) make the active file and the fault explicit. The classroom alternative in 103 comes after the flow test. An assistant’s description of a junction cannot stand in for running the check on the saved file.

## 2. Order and consolidation

### Read in chapter order or follow the files

Use the [v1.5.0 project sequence](contents.md#project-sequence) when building. Start with the [commission in 52](manuscript/brief.md), then make the decisions in 53. A returning reader can [skip to the agreed scheme](manuscript/agreed-brief.md). Record responsibilities in 54 and establish the spatial trees in 55. Show an opening comparison on paper in 53 and introduce the full ARC-09 filter only in 62. Keep the reader’s alternative separate from the common checkpoints.

### Source routes for readers of v1.4.3

The existing order works for readers who open a chapter at a time, especially when a newly supplied checkpoint is part of the exercise. It is easy for a reader building along to overwrite a later state with an earlier one. I25 and I503 explain the reversals. That page needs to become a foldout near I17 and a visible route at the top of every affected chapter.

| Reader's goal | Recommended route using current chapter numbers | Why |
|---|---|---|
| First safe edit | 1 → 2 → small part of 5 and 6 → 7 → 8 → save, close and reopen → rest of 5/5.1 and 6 | Make one visible change and recover it before the detailed interface tour. Put Viewer and Web on a parallel inspection route. |
| Author a native model | 9–13 → short preview of 23–25 → 14–22.2 → full data chapters | A new wall type already implicates material layers, inheritance and the impact on every occurrence. Show that before duplicating it. |
| First issue | 28 → 29–33 → 34 → small subset of 40 and 41 | Publish one plan and one schedule, change a door and reissue. Save advanced drawings, analysis and disciplines for separate paths. |
| Build the Quarter in dependency order | Read 43 and the survey context of 45. Build 44 → 48 → **load ARC-03** → 49 → **load ARC-05/06** → 47 → 45 → 46 | ARC-03, 05 and 06 are supplied transitions. Label where the reader inherits work. Split the shed exercise out of 47 and put it beside ARC-08. |
| Run a small office | Extract decisions from 98–99 and 50 before 44. Follow 50–57, 58–65, 66–73. Return to 98–100 for governance and training. | Names, permitted exchanges, responsibility for shared coordinates, revisions and evidence are inputs to the work. |
| Take design to site | After Chapter 65 and coordination, run the tender path through 78–81 using ARC-25–28. Then move through 74–77.3 into ARC-29–33. | Part 11 currently reaches construction and Part 12 rewinds. Divide Chapter 80 into tender requirements and verified handover where its inputs require it. |
| Use code for an existing lesson | Short environment and read-only inspection primer from 83 before the first required script. Keep full 83–92 as the development track. | Let a reader run a validation check before learning to write an extension. |
| Publish visuals and operations data | 42/42.1 → 82 → 101 → 106–109 for images. 39/39.1 → 80 → 110 → 111 or 112 for operations. | Rendering and operational identity share model preparation but have different acceptance criteria. Let a reader finish either route independently. |

**Consolidate instructions, retain local warnings.** Put the authoritative directions for each repeatable action in one place. Keep a short reminder when the consequence is destructive or easily missed. Keep published URLs, source IDs and file names in place. Use the chapter map for new display numbers and test the redirects and edition selector before switching the public navigation.

- **One project-state register.** Expand I503–505 and its F/A equivalents to a row per input, output, source step, manual or supplied operation, phase, sidecar directory and check. The phrase “every checkpoint once” is stronger than the grouped ARC-10–17 and ARC-18–24 rows deliver.
- **One reference for file state.** Link F126 from saving, patching, federation, scripting, agent workflows and rendering. Cover the active IFC path, scene path, references, caches and generated outputs individually.
- **One reference for identity.** Join type, occurrence, tag, GlobalId, STEP number, cost/schedule keys, Brick URI and USD path in a worked example. Show what survives Save As, a new export, a re-created element and a replacement. Reuse one air terminal across volumes.
- **One reference for visual state.** Separate IFC material and style, viewport display, drawing style, render override, analysis false color and live state. Give each a row naming where it is stored and whether it survives reopening an IFC alone.
- **One set of shared appendices, built into each standalone volume.** F555–586, I485–516 and A449–480 repeat the same 32-page structure. Generate once with local references. In a combined edition use one copy. Keep the most-used hotkeys and recovery instructions in each standalone download.

### Follow one change across the books

Build a two-page change history around **the west-core riser**. Start with I418's fast ducts and the shaft that passes through a living room. Show the architectural opening and fire-separation question, coordination issue and approved change. Recompute 04.05, adjust the heating loop, regenerate the schedule, check the view crop, update cost and carbon, and export a new visualization and twin. Give each downstream discipline a box with “old value → new value → evidence → owner”. Allow “unchanged” only with a reason. The assets and much of the story already exist. The editorial work is to make the dependencies visible.

Carry the [gallery decision](companion.md#records) beside the riser history. At each return add a consequence. The section fixes the landing, paired openings prove the phase, the estimate names the priced elements, the render tests the exposed brick reveal, the guest view identifies a door, and the export gives the column a stable reference. Leave a question open when the available evidence cannot answer it.

## 3. Detailed corrections

These findings supplement R01–R06. Entries labeled **clarify** cover potentially legitimate differences that currently invite a wrong inference.

### Foundations and conventions

| ID | Priority and location | Finding and proposed edit |
|---|---|---|
| F01 | P1 · all p5–10, p13, F37, F51, I403/407, A391 | The front matter describes dated checks for written chapters. Source review, preview, a scripted checkpoint, a tested scene and a fully replayed UI path represent different evidence. Print separate fields for UI replay, script run, source inspection and output inspection. Mark the last untested step, date, OS and version for each. Retain the overall last-full-check date. |
| F02 | P2 · all p5–8 and p13, especially D6 | The descriptions of tiers, tabs, edit controls and site navigation carry into the PDFs. Label browser-only features. Introduce Volume 4 as a companion with sheet lookup, and give an offline route to report a defect by build, volume and page. |
| F03 | P1 · F121, F126–128, F134 | Move the preserve-current-work warning before a project reset. Add a short test with a deliberately distinctive wall name. Save IFC, close, reopen IFC alone, inspect name and placement, then compare with the scene-only result. Include a wrong-file recovery path before asking for another fresh start. |
| F04 | P1 · F7, F133–134 | “Metric” does not identify the length unit. A raw length of 3.5 represents 3.5 m in a metre-based file and 3.5 mm in a millimetre-based file. The 3.5 ft example likewise requires feet. Show the same physical wall as 3.5 m and 3500 mm, plus an imperial input. Distinguish display, stored measure and the units expected by a script. |
| F05 | P1 · F174–178 | The definitions of grid and true north are useful. Being square to grid north alone does not establish the solar direction. Mark the second default as a KMU simplification and require verification before the solar study. Add an off-origin point and a height check here. |
| F06 | P1 · F190, visual appendix 4 | The screenshot reads **Delete Type**. The control table says **Remove Type**. Resolve against the pinned menu. Explain the difference between removing an assignment and deleting a definition. The image still shows WAL200. Add a second view of the new duplicate before renaming it EW-340 and verify that the source kept its name. |
| F07 | P2 · F266–268, F555–558 | The regeneration and creation keys change with the active tool and selection. Show the tool, mode, selected elements, active element and expected result beside the shortcut. Explain why Shift+G in one context and Shift+A or G in another can both be correct. |
| F08 | P1 · F317–332, F359–368, I173–184 | Put unset, explicit false, numeric zero, blank text and inherited values in a five-row example. Export, reimport and validate each. Include an applicability selection with zero matching elements. Require a population check before presenting a green report as coverage. |
| F09 | P2 · F268, F422, F433 | The rounding explanation is sound. Show the three quantities side by side. Three stored 196.0624 m² values give 588.1872 → 588.2 m², displayed rows sum to 588.3, and the finish quantity excludes stair openings. One 7.992 m² deduction gives 580.1952 m², or 580.2 to one decimal. Name exactly which faces each quantity includes. Use the same convention on the Quarter schedule. |

**v1.5.0 · Chapters 4 and 40.** In [the house audit](../../docs/part-1-foundations/07-exploring-a-model/index.md#which-doors-did-you-count), repeat the selection on both storeys. In [the KMU reissue](../../docs/part-5-documentation/33-schedules.md#would-you-issue-this-sheet-again), separate a position change from a value the schedule actually displays. Require the old sheet to fail even with the same row count. Use the [sharing note](../../docs/about/how-to-read.md#working-with-an-ai-partner) once per volume.

### Rheinhafen and coordination

| ID | Priority and location | Finding and proposed edit |
|---|---|---|
| I01 | P1 · I24, I26, I302, I503–505 | The brief's approximately 7,700 design and 22,400 tender counts need a “planned versus supplied” table. The five incoming disciplines on I302 total 806 elements using one plumbing revision (105 + 111 + 136 + 6 + 448), excluding architecture. These are different populations. Identify counting class, stage, exclusions and issue. Never sum both PLU deliveries. |
| I02 | P1 · I26, I463–468 | “28 checkpoints” and “geometry is done” at ARC-09 describe the early exercise. ARC-29 through ARC-33 change room subdivision, basement, hall and shaft conditions. Qualify the first statement as the tender sequence and the second as the initial design envelope. |
| I03 | P1 · I69–70, A430 | The visual count reports 77 demolition, 14 existing, 71 new = 162. The displayed volume rows add to 76, 14, 70 = 160. The script header says 169. The public ARC-09 includes two roof containers without bodies and seven truss assemblies. Explain the two roofs and seven trusses explicitly. Amend the “aside” language if roofs are being counted. List total occurrences, body-bearing items, assemblies and omissions separately. This also explains why a later export can omit 76 demolition items. The same page lists 60 + 63 + 32 = 155 m³ against a 156.1 m³ slab total. Show the unrounded parts to distinguish rounding from omission. |
| I04 | P1 · I73, I78 | The file switch is warned about on I73 but the reader is still working on ARC-06/07 when instructed to select “Shed wall east”. Repeat the disposable ARC-08 copy step at the point of action, then direct the reader to close it and return to ARC-07. Undoing two edits is a poor way to identify the active file. |
| I05 | P1 · I78, I421, I468 | “Four per floor, one per apartment” conflicts with six flats per floor. Say four balcony-served flats, identify the four bays and show which openings get guards instead. “Every room as a space” also anticipates ARC-29. At ARC-07 each apartment is still represented as a single space. |
| I06 | P1 · I201–202 | The failed ARC-12 example says four checks fail but describes three top-level categories, IDS, areas and filename. Print the complete failing invocation and eight status lines. State whether `--as` was passed. One IDS check can report several failed requirements. Count top-level failures separately and correct the number from the transcript. |
| I07 | P1 · I299–305 | The WC measurement starts at a “base”, compares it with a 400 mm pan height, then expects a wall-hung WC “on the floor”. Use one labeled point on the fixture throughout. With the stated datum, 900 − 500 = 400 mm. Draw the slab top, fixture reference and correction. Repeat at two distant levels, then remove the temporary link offset before checking PLU-02. |
| I08 | P1 · I301–303 | The incoming-storey loop checks received keys against ours. A missing expected storey needs the reverse difference too. The text acknowledges coverage limits. Supply a per-discipline required-storeys list, allow the survey exception and report missing, unexpected and shifted storeys separately. Check map units, vertical datum and coordinate-operation semantics as well as the numeric tuple. |
| I09 | P1 · I466–468, D23, D38 | The displayed “yes” rows on A-601 add to about **6,494.1 m²** across 56 of 77 rows. The chapter gives **6,495.2 m²**. The difference is compatible with row rounding and needs an unrounded reconciliation before anyone changes the total. Publish the raw sum, count and rounding policy. The 21 bays have 262.5 m² of nominal inventory, while 254 m² is described as overlap. Keep those measures separate. |
| I10 | P1 · I468, public issue checker | The approved change from a 66 m² brief to 58.4 m² deserves a precise policy. In the public checker an alternative ±5% test can accept 55.48–61.32 or 62.70–69.30 m². Is approval for a measured result, a new target with tolerance, or either range? Name the authority, issue, duration and treatment of a further reduction. Test 55.5, 62.0 and 65.6 explicitly. |
| I11 | P1 · I471–475, I480, D15 | The earlier services sets have ten sheets apiece. The annotated sets gain two sections each. The working count is 64 sheets, the later issue 70. Links to changing PDF names undermine the before/after lesson. Freeze both stages or mark the former as an intermediate build and link only to a clearly identified final register. |

**I12 · P1 · A25, item 334 and v1.5.0 Chapter 89.** The reviewed estimate prices 128 windows at €1,450 (€185,600). The separate Chapter 109 test archive assigns 136 (€197,200). The €11,600 gap is eight units. The single change of use at the bridge explains one warehouse opening. It cannot settle the eight-unit gap. [Reconcile the assigned occurrences](manuscript/quarter.md#estimate), then regenerate the subtotal and all dependent results from the approved ARC-26. Keep both observations in the [editor’s key](companion.md#cost) until R01 is closed.

**Keep this example and expand it.** I468's apartment 04.05 moves from 65.6 m² in ARC-28 to 64.2 after subdivision and 58.4 after the shaft. The affected room 04.54 moves from 35.58 to 29.78, displayed as 29.8. Show the D23 plan beside the D38 zone row. Highlight which portions are room, zone, shaft and enclosing wall. Have the reader deliberately retain the earlier schedule. A schedule-to-model equality check should fail even if a brief tolerance passes. This is one of the strongest opportunities to explain why two correct tests can reach different conclusions.

## 4. HVAC and building services

### Make HVAC a full part

F477–484 introduces services. I403–424 gives HVAC **22 pages** across 75 and 75.1. It already has a credible story, from disconnected geometry through flow checks to the cost of making a shaft. The hurried transition occurs where a novice must turn lines and objects into a network. There is also much more emphasis on supply air than on return paths, hydronics, plant, controls and the evidence required at handover.

**v1.5.0 placement.** H1–H8 below describe teaching tasks within [Part 12, Chapters 96–104](contents.md#part-12-hvac-from-first-port-to-coordinated-plant). Establish the apartment baseline in 95. In [103](manuscript/services.md#shaft), require two marked options before revealing the approved shaft. Keep the plant duty with the named engineer through 104. Give a reader only the endpoints at the start of [115](manuscript/services.md#reply) and wait for the request for a comparable pre-shaft measurement.

| Unit | Reader builds or inspects | Proof to print beside the steps |
|---|---|---|
| H1 · Design intent and model scope | A room, its use, an air terminal, equipment and a named system. Explain which values came from the brief and which need an engineer. | Room-to-terminal-to-system table with flow unit, source, revision and owner. Show one omitted room. |
| H2 · Equipment and ports | A small two-terminal supply branch, assembled from a blank project before the large exercise. Add a fitting type, place it, expose ports, align, connect, set directions and save. | Three enlarged states of the same junction. Coincident unconnected, connected in the wrong direction, connected correctly. Include the properties visible on reopen. |
| H3 · One complete floor | Rebuild Level 1 including the riser takeoff, bend, repeated junctions, last junction and terminal drops. | A dimensioned plan and vertical section plus a count of fittings, branches, terminal assignments, reachable paths and unexpected endpoints. |
| H4 · Flow and size | Assign demand, walk the network, compare section sources and flag velocity. Introduce round as well as rectangular examples. | A manual calculation, a script result and a deliberately invalid case. Publish a row for every excluded branch and reason. |
| H5 · Extract, ventilation and balance | Follow extract back to plant. Trace intake, supply, extract and exhaust for apartment 04.01. | Before and after values including the louvres. Keep the I421–422 demonstration where an apparently balanced subset hides the fault. |
| H6 · Water systems and plant | One heating supply and return, pump, valve, terminal, branch and isolation point. Coordinate a chilled-water crossing and a shaft section. | Trace both paths. Show missing return, wrong system and clearance conflict as distinct failures. Give the calculation handoff to an engineer. |
| H7 · Coordination and construction | Move the shaft through architecture, plumbing and structure. Identify who owns penetrations, insulation allowances, access and the fire-separation decision. | Before/after overlay, issue record, section with levels, opening schedule, affected quantities and unresolved items. |
| H8 · Controls and handover | Link one unit, point, room and service to Chapter 80. Compare proposed, scheduled, submitted and measured values. | A legible equipment schedule, control-point table, unresolved duty question and an asset-replacement test. |

### Specific mechanical edits

- **H01 · P1 · I405.** Change “ten MVHR units” to **twelve** for the supplied design population. A46 and I421 support twelve. I also counted six per residential level in the public MEC-01 and MEC-02 examples. Add the expected count to the selection step before Assign System. Verify that AHU-01 appears in both intended systems.
- **H02 · P1 · I406–407.** The table asks one junction type to serve a two-port takeoff, four-port through junctions and a three-port end. Its count column and flow columns are easy to confuse. Show one takeoff with 1 in + 1 out, one bend with 1 + 1, six through fittings each with 1 + 3 and the last with 1 + 2. Identify which ports arrive automatically, which the reader adds, which element is active and which port is nearest. Demonstrate a wrong nearest match and its repair. Check that each new fitting and replacement terminal belongs to the intended system after the original objects were deleted.
- **H03 · P1 · I409–411 and I417.** Keep the helpful precision example. In the printed routine a missing flow is recorded and skipped. Every affected upstream subtotal is therefore **partial**. Flag it at the segment, withhold any final pass and identify the unserved terminals. Guard against a missing type, absent name, a length supplied in millimetres, stale property versus name, a reversed but connected pair and a component with no route to the chosen root. The display slices the name with `[8:]` even when the properties supplied the size. Print the dimensions actually used, their units and the source. Keep the short rectangular teaching version explicitly separate from the fuller checked implementation.
- **H04 · P1 · I415–420.** Bind “686” to the relevant issue. The narrative introduces it as the whole construction scope. I416 already describes a 15-panel reduction. In the public snapshot the selected occurrence counts progress from **701** at MEC-04 to **686** at MEC-05 and **729** at MEC-06 through MEC-08. The last number sums 14 unitary equipment items, 2 fans, 251 ducts, 42 duct fittings, 172 terminals, 182 space heaters, 50 pipe segments, 1 heat exchanger, 2 pumps, 1 chiller and 12 valves. Rerun for the frozen build and print the class filter, excluded ports/types and file beside every count.
- **H05 · P1 · I420–422.** Promote the limitations paragraph to a coverage table beside the “0 over” result. Only **97/251 ducts (38.6%)** carry flow in the check and **57/172 terminals (33.1%)** reach the riser. The other 154 ducts and 115 terminals lack ports. The 390 modeled ports can all be paired while no complete port path reaches the AHU. Preserve the distinction between missing, unconnected, paired, directed and reachable.
- **H06 · P1 · I418–422.** Keep the unresolved AHU duty visible through the issue drawing and equipment schedule. The name suggests 12,000 m³/h. The traced demand is 14,250, an excess of 2,250 or 18.75%. The book correctly identifies the uncertainty. Add a mock query with three possible responses and show which evidence would permit closure. Do not silently resize equipment based on a type name.

**Small independent answer key.** Fourteen terminals at 250 m³/h require 3,500 m³/h or 0.9722 m³/s. In a 0.5 × 0.3 m section, mean velocity is 6.48 m/s. After two branches the flow is 3,000 m³/h. For the larger riser, 14,250/3,600 divided by 0.8 × 0.5 gives 9.90 m/s. At 1.4 × 0.5 it gives 5.65 m/s. These reproduce the displayed rounded speeds. They test the book's example assumptions. They do not establish pressure losses, noise, diversity, fan selection, installed performance or compliance.

**Related disciplines.** Retain plumbing, yard drainage and electrical as distinct chapters. Give each one equivalent end-to-end example. For plumbing trace a fixture to the receiving point with invert levels, slope convention, crossings and a reversed segment. For sprinklers show modeling scope and the handoff for specialist design. For electrical trace a board, circuit, device and containment route, identify a disconnected device, compare the panel schedule with a plan and show how a floor assignment changes the symbol. Separate containment geometry from the electrical connection.

## 5. Georeferencing and GIS

### Consolidate the specialist material while keeping setup early

F173–178, F533–538, I41–62, I297–308, I435–440, A71–82 and A199–254 collectively cover more territory than Chapter 97's title suggests. Keep a short compulsory lesson before any linked survey. Build the later part around coordinates, captured reality, infrastructure and exchange. Place the large-model techniques in a reusable reference accessed from that part and from federation.

1. **Coordinate contract.** Define the local origin, axis convention, length and map units, horizontal CRS, vertical datum, project zero, grid north, solar direction, scale, agreed tolerances and responsible survey party. Reuse R04a as the worked failure.
2. **Survey intake.** Read point codes and units, preserve the original, identify outliers, check three distributed non-collinear points and an independent vertical reference. Show plan and section residuals. Add a second file with swapped axes or a height offset.
3. **Existing conditions.** Tie point clouds, terrain, boreholes, alignment and road to those controls. Distinguish registration quality, survey accuracy, displayed point density and how accurately an IFC object follows the surveyed feature. Reserve check points not used for alignment.
4. **Civil and building coordination.** Join the threshold, yard, drain, road and site model. Show spot levels along a route and a profile through a conflict. Use a deliberate metre/millimetre mismatch to teach diagnosis before moving geometry.
5. **Two-dimensional exchange.** Define footprint purpose, issue, date and phase before extracting geometry. Produce projected layers and web data from the same approved geometry. Check attributes, units, axis order, multipart handling and nulls.
6. **Three-dimensional exchange.** Produce a city block with an explicit base, top, height and identity. Reopen in a second application. Test a courtyard, detached wing, bridge, sloped site and raised podium. Compare with the source definition and document any simplification.

**v1.5.0 transfer.** In [122](manuscript/advanced.md#footprint), let a colleague argue that three correct control points prove the footprint is ready. Reopen both layers and inspect the shed. Correct location and correct inclusion are independent results. Carry the hall phase rule from T-02 into the city delivery.

### GIS corrections and stronger tests

**G01 · P1 · I53–54.** Point 1233 is a good numerical check. The screenshot and text agree for local (57, 0, −0.017) → (451,616.954, 5,429,025.212, 107.483). Replace the inference that a match at this point establishes a shared coordinate system. A rotation about the test point preserves it. Keep it as the first check and add two distant horizontal controls, a height reference and explicit metadata comparison. Separate numerical precision from survey accuracy. A round discrepancy is a clue with multiple possible causes.

**G02 · P1 · I301–305 and A245.** I302 and A245 already discuss 0.999629 versus a conversion scale of 1.0, about 37 mm over 100 m. Move this decision into the written brief before federation. Explain when the project retains a unit-scale local model, who specifies any ground-to-grid adjustment, and how an independent check detects double scaling. Include the 2.30° grid, 1.80° true direction and −0.50° convergence together. Keep the PLU example where correct metadata hides incorrect physical elevation.

**G03 · P1 · A246–248 and A253.** The footprint routine selects represented geometry by class and storey, excludes names beginning with “Bridge ” and unions projected triangles. It does not first apply the building's phase requirements. A248 expressly includes the lean-to in Building B's **549.2 m²**. A253 gives a single height of **11.68 m**. This can extrude the removed low shed to full hall height. A successful geometry round trip can preserve this mistake perfectly.

- Publish separate existing and proposed outputs. For this example, retained + demolition describes the former and retained + new the latter. Audit unclassified items separately. Do not assume every project's status system has those meanings.
- Define whether a client wants a roof projection, exterior wall footprint or ground contact. The nominal 32 × 14 m hall rectangle is 448 m², a useful comparison only. Roof overhangs and the requested definition affect the correct answer. Qualify the claim that the overhead outline is universally the GIS footprint.
- Replace the bridge-name convention with an explicit inclusion rule or at least reject unmapped exceptions. Rename the bridge as a test. Record what `buffer(0.01).buffer(-0.01)` closes, with units and area change. Report dropped components and filled holes.
- Compute height per retained feature. The listing collects the maximum before selecting the largest polygon. A detached tall component can supply the height of a shorter retained component. Test two disjoint blocks of different heights and an elevated base.
- Preserve the honest limitations box on A248. Turn its second-site challenge into a supplied small fixture with expected areas, part counts, holes, height and bounds.

**G04 · P1 · A247 and A250–253.** A252 describes a projected GeoPackage with no WGS84 round trip. The illustrated pipeline writes longitude/latitude GeoJSON, then the public `qgis_map.py` transforms layer geometry into the projected CRS. Distinguish a recipient receiving native projected coordinates from the transformations the producer actually performed. Write both outputs from a projected master if avoiding that round trip is the goal. Report coordinate residuals at the original control points.

**G05 · P2 · A247.** Taking every tenth alignment vertex and appending the last point is a sampling shortcut. It may repeat the last point and has no stated maximum deviation on tight curves. Give a chord-deviation or station-based acceptance check. Compare length, endpoints, curvature and one deliberately tight turn.

**End-of-part acceptance card.** Reopen the GeoPackage from another folder with the layers intact. Expect the exercise's two buildings, one road feature, four boreholes and 212 survey points. Then check the shed, bridge, borehole elevations, CRS and three controls. A valid feature count alone will miss every one of those errors.

## 6. Visualization

### A full route with one independently repeatable result

F539–552 establishes Cycles and Radiance. A71–82 adds context and batch rendering. A287–296 connects concepts to models. A361–390 addresses detail and A391–424 attempts the finished production. Those pieces are substantial. The missing piece is a finished, portable result that a reader can reproduce without access to a particular assistant, account or asset library.

**Recommended order** — visual intent and evidence → camera matching → IFC style and material mapping → daylight, artificial light and exposure → render-only detail → context and entourage → batch and comparison → camera motion → delivery. Keep Radiance adjacent with its own input assumptions, units and interpretation. A plausible image and a lighting study answer different questions. Keep the model-changing junctions of Chapter 108 cross-linked from construction detailing.

**v1.5.0 sequence.** Put the [ARC-28 comparison](manuscript/advanced.md#light) before production. Keep the original measurement method, versioned settings and negative results. In the later C01 scene, [146](manuscript/advanced.md#manual) establishes the manual control. [147](manuscript/advanced.md#close-up) asks the reader to follow a relief line independently. [149](manuscript/advanced.md#walk) returns to the guest’s first uncertain door. Handover in 150 precedes any [assisted repeat](manuscript/advanced.md#assisted). Accept the same geometry and output tests on both routes.

### Chapter 109 needs an editorial release decision

**V01 · P0 if advertised as complete.** A391 honestly labels the chapter a draft. A393–397 supply **nine control views**. A405–417 still contain **19 explicit placeholders**, one for every still 109-01 to 109-15 and all four moves F01–F04. These are separate populations. The controls demonstrate where the camera is and what the scene contains. They cannot verify the promised dressing, final lighting, movement or handoff.

| Group | Evidence to complete | Failure worth showing |
|---|---|---|
| 04, 15 · hall and counter | Same hall model and lighting, wide and close, with an adjacent plan indicating camera, retained column, stall and clear aisle | A crate floating, a hidden doorway, a column removed to mimic the concept, or a brick texture masking an obsolete lining |
| 02, 10, 13, 14 · street, bookshop, forecourt, bridge | Street-level sequence with shop entrance, true threshold, landing and clearance visible | A shop display behind a wall or a bridge meeting a window |
| 11, 12, 01, 03 · quay and overall | Opposed site views, north arrow, camera plan, water edge, two roof profiles and context ownership | Reflected site, duplicated context or a concept-only extra floor |
| 05, 06 · basement and services | Vehicle-height view and a cropped coordinated section showing pipe, duct, soffit and structure | A render-only object masking a real clash or a fixture appearing on the wrong storey |
| 07, 08, 09 · plant | Plant overview, trace from PSV-1021 to the rack and close view under the shelter | Wrong relief line or mistaken spool/support identity |
| F01–F04 · motion | Start, middle and end frames, path on plan and actual clip or downloadable image sequence | A camera collision between the sampled frames, moving shadows from interpolated light or a missing frame after restart |

**V02 · P1 · A398–422.** Keep the technical content of the twenty prompts available as an optional companion. Put instructions executable with Blender and the supplied files in the main lesson. A398 runs steps 3 and 4 into the preceding text. Reflow the list, show success after connecting, and identify which optional capabilities are required for each stage. Document a manual path for a reader lacking the named model or bridge. Preserve the “IFC editing off” boundary. Give all production tests a source fingerprint, copy location, allowed outputs and a check that the original model is unchanged. Do not describe an untried automation as a verified production run.

**V03 · P1 · A399–401.** The table is excellent but depends on more than camera choice. Photograph the actual render-visibility columns and color management beside the render. Camera 01 uses 35 mm, −0.3 exposure and no view lamps. Camera 04 uses 20 mm, Shift Y +0.15, +1 exposure, four 400 W lamps and the hall sun. The 21 car-park lamps should be off. Show a deliberate wrong result with the correct camera and the wrong lighting state. Explain that reopening the scripted scene selects the first view. Display the active output path separately.

**V04 · P1 · A295 and A369.** Replace “Cycles traces no caustics” with the actual settings and limitations of the demonstration. The Blender light-path documentation describes caustics controls. Confirm labels and defaults in the target 5.2 build. Replace “only Cycles can be trusted” with a comparison of this shadowed corner under the two documented setups. Pair a dark patch with a section or geometry inspection. A render artifact alone cannot diagnose coincident geometry.

**V05 · P2 · A416–419.** Preserve the timing. Travel of 8 m over 199 intervals at 25 fps gives about 1.005 m/s. The still starts at y = 7 m, the walk at y = 6 m. Explain the sidestep with a top-down sketch. Four moves total 1,050 frames, 42 s and 8 h 45 min at 30 s per frame. Add one deliberate interruption, restart without replacing approved frames, verify no holes or duplicate numbering, and compare a decoded movie frame to its approved PNG. Keep the warning about a second view transform.

### A minimum publishable example

Start with 109-04. On a clean machine open the frozen scene, resolve paths and identify the correct IFC. Save the scene copy. Render the delivered control at low resolution. Restore the hall light settings. Render the same crop with lamps off and on. Add a single stall to a render-only collection. Record its position on the checked phase plan. Repeat at print resolution. Compare the column, gallery, stair, lift, openings and aisle with the control. Send the package through a second-machine test including fonts, textures, links, scene, output settings, color settings and asset permissions. Reopen with the original root folder unavailable. Check the IFC fingerprint and publish both the control and the result.

If only a subset can be finished, publish that worked result, one plant trace and one walk as the core chapter. Move unproduced shots into a clearly labeled production brief. Do not leave empty “final” plates in the instructional path.

## 7. Digital twins

**Enlarge the source Part 18 in v1.5.0 Part 19.** A425–446 already supplies a dedicated part. F491–504 and A43–54 contain much of its asset groundwork. The strongest idea is a stable model layer plus small state layers. The missing lesson is how the join behaves over time, across faults and through a model revision.

**v1.5.0 identity check.** [153–157](manuscript/advanced.md#mapping) distinguish two opposite cases. Turning a camera does not change the column. Replacing a sensor can change the asset behind an unchanged tag. Require a dated mapping and demonstrate an unresolved join before showing recovery.

### Corrections to the current lessons

**T01 · P1 · A425, A430–432, A438, A444–445.** The introduction says the chapters join the models to live data. The reproducible task simulates a day, writes two moments and displays them. A438 explicitly leaves the live subscriber to the reader. Describe the present outcome as **a replayable, identity-linked twin demonstrator**. Label live integration as an extension. Remove the unsupported market-ranking claim about the two platforms or provide a dated source and defined audience.

**T02 · P1 · A429–432, visual appendix 5.** A430 and the export report support **4,102** Quarter elements. A432 says **4,094**. The arithmetic is unambiguous for the stated snapshot.

| Population | Rendered | Omitted | Accounted for |
|---|---:|---:|---:|
| Quarter | 3,652 | 344 openings + 76 demolition items + 29 aggregates + 1 named exclusion = 450 | **4,102** |
| Plant | 1,008 | 1 assembly | **1,009** |

**Evidence of revision drift.** I separately summed the 48 concrete IFC element classes present in the public `RHQ-federated-C01.ifc`, excluding spaces, annotations, ports, types and relationships. They give **4,094**. The smaller number therefore has a plausible source in an actual different file. It cannot be reconciled with the printed 3,652 and 450 in one export. The eight-count difference alone does not identify which objects changed.

Change A432 to 4,102 if the frozen export confirms A429–430. If 4,094 belongs to a different revision, regenerate **all** the numbers and name it. For this exercise compare the actual source identity set with rendered identities plus documented omissions. Require no unexplained missing IDs, no unexpected extras and no overlap. State how to handle multiple prims for one element in a future export.

**T03 · P1 · A430 and A438.** Carry A427's excellent example of 28 replaced diffusers into the later instructions. Qualify the absolute statement that a GlobalId cannot change. A retained occurrence should preserve its identifier. A replacement, split, merge or re-authoring can require a new association. A tag may be reused. A prim path belongs to an export. Show a crosswalk with source model, revision, asset ID, effective dates, occurrence GlobalId, point ID and prim path. Resolve replacements through explicit history. Reject ambiguous matches.

**T04 · P1 · A431–432.** The strict missing-reading failure and optional `--unknown` path are good. Show both from the same changed CSV and include the output from the optional path. Explain what happens to a previously valid state file when a new export fails. The viewer must make the time of the last valid state conspicuous.

**T05 · P1 · A437–438 and A444–445, visual appendix 6.** The overview pairs support a change in color. They do not let a reader identify five instruments or tell whether the flare's red is a service color or an alarm. A445's “all green” applies to the twelve monitored statuses. Add timestamps, units, a service legend and a state legend. Use glyphs or labels as well as color. Keep the noon close-up with its introductory sentence. Print the same enlarged crop of V-103 in both engines with the underlying LT-1005 reading.

### What to verify independently

The public reading and state examples reviewed support **12 normal at noon** and **7 normal, 5 warning at 14:45** on the simulated day. No alarm is required for this example. The values below give the visual comparison an answer key.

| ID | 14:45 reading | What to highlight |
|---|---:|---|
| PT-1010 | 37.48 bar(g) | Suction header, 300-PG-1010-C1-N |
| PT-3002 | 62.99 bar(g) | Contactor gas inlet |
| FT-4004 | 26.12 kSm³/h | Export flow path |
| PT-5001 | 61.51 bar(g) | Export pressure at battery limit |
| LT-1005 | 75.20% | V-103, both affected prims |

### Add a platform-independent exercise between 110 and 111

1. **Establish identity.** Starting with one Quarter asset and one plant point, traverse IFC → asset or instrument register → semantic relationship → exported prim → state value. Include a reader who can inspect the data without either rendering engine.
2. **Replay time.** Step the recorded data through 13:45, trip at 14:00, 14:45 and restart at 15:30. Record timestamp convention, ingest time, value, unit, validity, threshold version and source revision. Inspect the actual post-restart values before promising recovery.
3. **Break the input.** Delete a reading, duplicate a tag, supply an out-of-order sample, change the unit and pause the feed. Define when a value becomes stale. Show last good, stale, unknown and warning as distinct states. Demonstrate the rule for two sensors on one vessel.
4. **Break identity.** Rename a retained object, replace a transmitter while reusing a tag, and reload a second export. Old history must stay associated with the old device. An unresolved change must be visible before applying fresh status.
5. **Compare engines.** Establish the same timestamp, readings, target IDs and statuses in a small table. Compare screenshots with matched camera records separately. Inspect model hashes before and after. An engine can differ visually while the data agrees.
6. **Hand over.** Supply a mock read-only feed or local replay, outage and restart log, owner, retention rule, rollback and a small acceptance sheet. Keep control-system writeback outside the exercise. A live deployment should be described only to the extent actually demonstrated.

## 8. Drawing and image audit

### Do the images correspond to the text?

**Often at the level of subject and composition. Less consistently at the level of the claim a reader is asked to prove.** The high-value changes are to correct contradictory evidence, show invisible state changes and add enlarged proof of the finished result. A new generic beauty image would contribute less than a crop of the selected port, the property that changed or the bottom of the issued schedule.

| Pages | Verdict | Evidence and action |
|---|---|---|
| F190 | Conflicting | The menu says Delete Type, the table says Remove Type. Show selection before and after duplication. See F06. |
| F268 | Keep | The plan and inset distinguish a space's generated area and height from the finish and soffit. Add a direct link from the later schedule and quantity exercises. |
| I18–19 | Wrong diagram | The A/1 annotation is 1,776.75 m from the stated origin. The 11.51° angle also contradicts the written 1.80°. See R04b. |
| I47–48 | Image correct, recovery text wrong | Keep the screenshot. Call out the positive input and negative ordinate, then correct I48. |
| I53–54 | Image supports only part of the claim | The coordinate readout agrees at the nominated point. The shared-CRS inference requires further controls. |
| I77 | Keep and enlarge | The junction drawing and discussion of a T mistakenly recorded as a corner are valuable. Add a Connections-panel crop for the very same numbered joint. |
| I408, I416, I419 | Useful network context | The plan and network graphics locate the exercise. Add an enlarged port and direction sequence at the first junction and one aligned section through the original and revised shaft. |
| I465, D18, D38 | Exercise fails | The basement door is present in plan and missing from the clipped schedule. Reissue the paired outputs together. |
| I466–468, D23, D38 | Strong worked example | Print an enlarged apartment plan with its room tags and the zone row. A number-only room label can be intentional in a crowded plan. The chapter itself proposes a 1:50 view. Supply it. |
| I478, D79–80 | Strong comparison | Same crop and explicit location make the missing roof light meaningful. Keep the legitimate roof call point elsewhere and retain the negative test. |
| A293–294 | Retain as historical comparison | The earlier ARC-28 render shows rectangles and a pale lining. The revised brief calls for original arches and exposed interior brick. Require a new model-derived view and a section through the actual opening. The old render cannot pass as the revised hall. |
| A295 versus A403–405 | Clarify authority | A295 treats designed stalls as scheduled IfcFurniture. A403 builds a trial counter in Dress-Hall. Label it as a temporary proposal. If approved, show promotion to a scheduled stand-in and the subsequent render replacement. Avoid a second coincident stall. |
| A353–354, D96–97 | Corresponds | The six support details and distinguishing notes are valuable. Enlarge one post and one hanger next to their originating plan marks. Keep the modeled limits on plates, bolts and welds. |
| A391, A395, D26–30 | Phase conflict | The hall control is usable for the open design. The plan route needs R03. Give the control a matching phase-approved camera plan. |
| A397, D138 | Corresponds | The circled PSV-1021 and line 80-FL-7010-A1-N lead to the correct isometric. Trace four straight portions and three bends. Explain S1–S3 as spool IDs and distinguish PS support marks. |
| A405–417 | Unfinished | The text labels proposed shots and moves. The 19 placeholders cannot be approved as examples of final output. |
| A437–438, A444–445 | Limited proof | Overview comparisons support a broad state change. A reader needs an enlarged matched instrument, timestamp, units and legend to verify the actual warnings. |

### Volume 4 as a working drawing set

**D01 · P1 · D3, D15, D87.** The printed contents offer two destinations, pp15 and 87. The PDF has much richer bookmarks, including 134 level-three entries. Give print users a sheet index, revision and reverse chapter lookup. The even-page “Appendices” running head should identify the set. A one-page guide can begin with the following ranges.

| D pages | What the reader can find | Best companion |
|---|---|---|
| 16–38 | Architectural register, site, plans, phased hall, elevations, sections, details and schedules | I463–474, Chapters 58–64 |
| 39–48 | Structural set | I391–402 and coordination |
| 49–60 | Mechanical plans and sections | I403–424, I475–482 |
| 61–72 | Plumbing plans and sections | I425–446, I475–482 |
| 73–84 | Electrical plans and sections | I447–462, I475–482 |
| 85 | External works | I435–440 |
| 88–97 | Plant plot, layouts, sections and six support details | A339–358 |
| 98–152 | 55 line isometrics | A329–358 and A397 |

**D02 · P1 · I475–480.** “A size tag on every run” overstates the actual placement rule. I476 excludes runs under 2.5 m on the plan and suppresses placements with no clear location. I480 expects every long run to be tagged. Publish a count of eligible, placed, deliberately skipped, collision-suppressed and manually resolved runs. An unresolved long run should lead to a detail, leader or issue. Add a test with collinear runs of the same type and height separated by a gap below 1.5 m but belonging to different systems. Geometry alone can group unrelated runs.

**D03 · P1 · D49–84.** The plan checks support **187 mechanical tags, 351 plumbing tags and 30 electrical containment tags** across their respective plan ranges. These are distinct from electrical fitting symbols. The section-reference pattern agrees with I479, with marks on 24 Building A plans and none on six hall/gallery plans. This is useful evidence. It does not establish that every label is readable or points to the correct element. Check one tag per system back to its type, one per vertical transition, and all omitted runs.

**D04 · P1 · D59–60, D71–72, D83–84.** I could identify the grids and level indicators but could not read corresponding storey names and elevations on the six reduced service sections. I479–480 asks for whole bubbles. A reader also needs to find B1, Level 4 and the roof without counting bands. Inspect the native sheets and make level text explicit in the issued output. Add one 1:20 or 1:25 coordinated riser detail showing shaft boundary, object IDs, services, structure, clearances and the continuation above. Give the corridor section a keyed ceiling-void enlargement. The residual print-size issue requires a full-size proof.

**D05 · P1 · D87–152, A357, public snapshot.** The book has the A3 plot on D88 followed by nine A1 sheets. The public layout PDF inspected contained nine A1 pages without that plot. The 55 isometric line IDs matched the public set, but their ordinal positions differed throughout. The D138 relief line is page **47** of that public isometric file. Refer first to the line ID and revision, then each edition's page. Generate the book and external index from the same register. Distinguish nine generated layout sheets from ten pages after binding in the plot.

**D06 · P2 · D138 and A355–357.** The schedule shows 19.1 m pipe. Displayed spool lengths 4.4 + 7.2 + 7.6 give 19.2. The corresponding public spool values 4.40 + 7.17 + 7.56 give 19.13 and round to 19.1. This is a useful rounding lesson, not evidence of missing pipe. Print two decimals or add a note. Distinguish 136 spools from the 49 loose pups in the companion list. Match by line and spool key, then compare the unrounded total.

**D07 · P2 · D15–16, D38, D59 and D87.** Keep the clear teaching-only warnings. A detached sheet carries the realistic “A1 For construction” suitability and can lose its context. Add a discreet teaching-example line to the distributed frames. Use a consistent display date instead of `2027-01-15T00:00:00`. Label the fictional project dates separately from the edition and test dates. A-000's 46 revision entries describe 23 sheets, not 46 separate drawings.

**v1.5.0 atlas.** Keep the issue set intact. Use [the facing pages](manuscript/atlas.md) for a phase and evening route check (T-02), the room and zone reconciliation (T-03) and the clipping failure (T-05). Trace the plant line by its key in [130 and 147](manuscript/advanced.md#relief). Separate the teaching series from the 70 Quarter sheets and 65 plant plates. Return any source error to the issuer and repeat acceptance after regeneration.

### Image commission in order of value

First fix R02–R04b, F06, the A432 table and Chapter 109's missing results. The following are **additional** commissions. A “panel” means one comparison or annotated view, which can reuse a crop from a drawing already present.

| Priority | Insert at | Image brief and acceptance condition |
|---|---|---|
| 1 | F121–128 | Three panels with the same named wall. Show the active IFC, the scene-only save and the reopened IFC. Both paths must be readable. |
| 1 | F187–200, F303–332 | A type tree with two instances and a duplicate. Highlight exactly which occurrences change after editing a layer and an occurrence property. |
| 1 | F239–248 | Exploded host, void and filling beside an unfilled opening. Show the relationships after removing a filling and after removing the void. |
| 1 | I46–54 | Local plan with grid, two north arrows, three checks and vertical datum. Include a sign-reversed overlay. |
| 1 | I63–70, I249 and D26–30 | Identical crops of existing, demolition and new. Mark cross walls, shed, retained column, lift and bridge. Use patterns as well as color. |
| 1 | I299–305 | Two same-scale sections through the WC, fixture point to slab top. Label 900, 500 and 400 mm and identify which model moved. |
| 1 | I406–411 | Four panels of the first junction. Show the active fitting, paired ports, reversed inlet and repaired path, with the checked filename visible. |
| 1 | I418–422 and I468 | Riser before and after plus the 04.05 room crop and schedule row. One annotated dimension must explain the 5.8 m² loss. |
| 1 | I465–468 | Repaired last schedule row, basement door and printed crop, plus a redline of the former overflow. |
| 2 | F359–368 and I173–184 | Same IDS result with zero applicable objects, a real failure and a verified pass. Display denominators. |
| 2 | I325–348 | Clash pair in model, assigned BCF issue and the same viewpoint after a new revision. Include a closed item and a stale one. |
| 2 | A243–254 | GIS overlay with and without the lean-to. Include a detached component and podium section with separate base and top. |
| 2 | A293–295, A399–405 | Concept, IFC control, lights-off test and approved image from the same camera. Call out which geometry cannot change. |
| 2 | A427–445 | Identity trace, two matched V-103 crops and a third missing-reading view. Label service color and status independently. |

**Caption standard** — give each illustration a stable number, file and issue, view or active tool, what changed, where to look and what would constitute failure. A reader should be able to interpret a detached crop. At final page size, print the smallest label that matters, inspect it without zoom and supply an enlargement where necessary. Give comparisons identical extents. Use a marker, pattern or text alongside color and provide a concise description in the accessible edition.

## 9. Coverage by part

This table audits **all 18 source parts**. The [destination map](contents.md) distributes them across 20 parts and preserves the atlas separately. The proposed tests extend existing material. An entry is not a claim that every concept in it is absent. The standard is whether a reader could complete the work, explain why the output is trustworthy and recover without starting the book over.

### Volume 1 · Foundations

| Part and location | Keep and consolidate | Additional exercise or reference to commission |
|---|---|---|
| 1 · F15–130, Chapters 1–8 | Keep Viewer, Studio, Web and Blender distinctions. Move previews out of the compulsory installation path. The numbered interface tour works better as a return reference after a short first success. | Give a 15-minute route through a supplied IFC, inspect one object, change a name, save a new IFC and reopen. Add a decision table for read-only inspection, native authoring, a linked model and a render scene. Include a failed extension load, missing panel, wrong mode, upgrade rollback and a clean preferences test. |
| 2 · F131–184, Chapters 9–13 | Preserve the standalone setup project. Put the unit, schema, naming, storey and coordinate decisions on one setup sheet. | Make one duplicate storey name, one wrong placement and one wrong Elevation attribute. Demonstrate how to locate the difference in section, in the tree and in a second reader. Transfer one type with materials into a blank project and compare a conflicting local name. |
| 3 · F185–300, Chapters 14–22.2 | Keep the progression from simple objects through representation editing. Promote a short geometry troubleshooting spread before the freeform chapter. | For a wall and opening show axis, layer direction, offset, host, filling and regenerated shape. Then mirror a door, move a joined wall, cut a pitched roof, alter a stair rise and edit one array member. For each, state which relations should survive. Supply a repair exercise for an apparent Blender edit that fails to persist after IFC reopen. |
| 4 · F301–368, Chapters 23–28 | Bring forward a short type/occurrence lesson. Keep the complete reference here. Build on F321's explicit treatment of false versus empty. | One table with two doors sharing a type, a local override, a genuinely shared property set and a copied set. Predict which values change, then inspect after saving. Include duplicate GlobalIds in an exchange exercise, a missing classification, a locale decimal mismatch and an IDS test with no applicable items. |
| 5 · F369–426, Chapters 29–33 | Treat drawings and schedules as one issue process. Keep the per-control tables for lookup. | Supply a small plan, section, tag, schedule, title block and final paper PDF. Change an opening after issue. Show which caches, drawings, schedules and sheets must be regenerated. Add a missing font, stale reference and paper-size failure with an actual output crop. |
| 6 · F427–552, Chapters 34–42.1 | This is a survey of several professions. Keep the breadth, but divide the reading routes into cost/time, engineering, coordination, operations and visual communication. | Give one tested handoff in each route. Start with net/gross and measured/unknown, pass one quantity to cost and work, add a stale activity assignment, compare a physical member to its analytical axis, then show one received issue and its BCF reply. Send larger services and GIS cases to their full parts. |

### Volume 2 · Intermediate

| Part and location | Keep and consolidate | Additional exercise or reference to commission |
|---|---|---|
| 7 · I15–102, Chapters 43–49 | The two-building brief is strong. Separate its creative history in 43.1 from the building instructions, link it to 101 and offer the dependency route in §2. | Supply a reduced manual equivalent of one scripted bay of frame, envelope and openings. Draw a longitudinal bridge section from +4.50 to +4.20, a 0.30 m change over 9 m, about 3.33%. Label support, landing, structural depth and which model owns the steel. Compare sloped ramp length to horizontal projection. |
| 8 · I103–210, Chapters 50–57 | Make the office standard the parent document of the library, classification, spreadsheet, IDS and issue checks. | Run one incoming manufacturer family through simplification, origin correction, classification, type mapping and a schedule. Import a workbook with a missing row, unexpected extra row and two users editing one property. Provide a reject list and a reversible correction. Identify when a quantity is a fallback. |
| 9 · I211–294, Chapters 58–65 | Keep scales, title block and revision register together. Consolidate repeated setup for viewport, drawing, layout and sheet assets. | Show the same linked floor at two scales, one dimension and a lineweight calibration strip. Deliver PDF and DWG to a second reader. Document units, fonts, layers, clipping and which dynamic information does not survive. Verify a moved link and a missing underlay. Show I469's background-render limitation before a long batch. |
| 10 · I295–388, Chapters 66–73 | The temporary plumbing correction and reissue make a useful continuing case. Keep federation distinct from permanent patching and merging. | Create a three-way decision for link, patch a copy or request reissue. Test a wrongly transformed file, changed GUID and false clash. Carry one BCF viewpoint through a revision, compare contexts, then resolve a same-object edit by ownership and a reviewed new issue. Add restore practice for an incorrect merge. |
| 11 · I389–482, Chapters 74–77.3 | Give HVAC the depth in §4. Keep discipline chapters independently usable. Move 77.2–77.3 into a cross-discipline issue section after all the design revisions they display. | For structure compare modeled solid, analytical member, release, eccentricity, load case and result identifier. Deliberately leave two analytical nodes nearly coincident. Pair one reinforcement detail with a bar mark and quantity. For services require one trace to an endpoint and a matching printed detail per discipline. |

### Volume 3 · Advanced

| Part and location | Keep and consolidate | Additional exercise or reference to commission |
|---|---|---|
| 12 · A15–82, Chapters 78–82 | Separate tender economics and programme from operational handover and from visualization. Retain the same project state labels in all three. | Take one priced element through a quantity change, rate change and revised task. Show calendars, float, baseline, actual progress and double-count prevention. For sustainability, give an input ledger with material source, factor version, units, exclusions, scope and sensitivity. Trace one boundary or missing material to its effect on the result. |
| 13 · A83–196, Chapters 83–92 | Keep the corner curtain wall as a complete development story. Extract a small “run a supplied check” primer and a route for readers who only want data analysis. | Give a known-good environment record for external Python and Blender Python. Explain working directory, dependencies and expected files for each. Demonstrate failure halfway through an operation, undo, reload and repeat without duplicate geometry. Include a small test fixture and a CI log with exit status. Separate the teaching tool from the bridge used for rendering. |
| 14 · A197–254, Chapters 93–97 | Treat survey, infrastructure and city exchange as the full GIS path. Make large-file advice a reusable technical reference. | Benchmark one supplied file in Viewer and Studio on a declared machine. Give cold/warm open time, peak memory, cache size, representation exclusions, selection response and export fidelity. Prove an omitted class is absent by choice. Add corridor station, terrain sample and cross-section checks. |
| 15 · A255–296, Chapters 98–101 | Put a small execution-plan template at the first exchange. Keep full CDE, change control and training here. Move the matched-render exercise into visualization. | Demonstrate one rejected submission and one accepted resubmission with status, owner, revision, evidence and archive path. Add a teach-back assessment where an unfamiliar reader must find and explain a seeded defect. |
| 16 · A297–358, Chapters 102–105.2 | Keep the plant as a second specialist project. Its line numbers make unusually good cross-volume keys. | Trace one line from process intent to equipment nozzle, connections, plan, isometric, spool list, exchange file and monitored point. Reverse one connection and omit one loose item. Check continuity, identifiers and unrounded reconciliation. Keep typical geometry separate from approved fabrication design. |
| 17 · A359–424, Chapters 106–109 | Separate permanent modeled details, replacements and dressing. Finish the manual image workflow in §6 before adding further prompts. | Show one changed design object propagating into its detailed substitute while all independent dressing stays put. Include before/after object counts, file size and a missing-library fallback. Reopen on another machine. |
| 18 · A425–446, Chapters 110–112 | Retain the shared USD path and let the reader choose either engine. Add the common replay exercise before platform setup. | Trace one asset through replacement, one invalid reading and one recovery. Confirm the same state in both engines independently of rendering quality. Make the recorded/live boundary explicit. |

### Reference material a definitive manual needs

- **An offline subject and error index.** The short glossaries at F571–572, I501–502 and A465–466 do not do the same job as an index. A446 already points to a web reference. Add PDF lookup by task, exact UI label, IFC class, script/operation, old BlenderBIM terminology, error text and symptom. Start with “greyed out”, “element disappeared”, “wrong storey”, “shifted model”, “opening filled twice”, “tag prints raw text” and “schedule is stale”.
- **A responsibility and persistence matrix.** For each common item indicate who owns it, which file holds it, how it is saved and what is regenerated. Cover IFC, Blender scene, linked models, drawing assets, CSS, layout, schedule source, revision register, BCF, external classification, Brick and USD. A reader should know what to copy before a project moves.
- **A troubleshooting tree based on symptoms.** Example for a missing object — verify active project and issue, visibility and selection, storey/collection, phase, representation, linked versus native status, view range, generated drawing and final crop. Give the least invasive check first and a point at which to restore the original.
- **A release-specific compatibility appendix.** Keep book errata separate from upstream errata at F577 onward. Distinguish observed on the pinned build, tested on another build, source-only, preview and pending. Carry forward a short migration table when one version changes an interface label or operator.
- **A small independent transfer project.** The main examples use controlled files made by the author. Add a short anonymous incoming model with different units, names, incomplete property sets and a shifted link. Give the reader a delivery brief and separate answer key. This tests whether the procedures work outside the house conventions.

## 10. Production and acceptance

### A page pattern for procedures

Use this where a task has several independent ways of failing. Small reference entries need only the parts that apply.

| Field | Required information | Example for the first junction |
|---|---|---|
| Start | Exact input, issue, product, active workspace, tool and working folder | MEC-01 working copy, Studio, Level 1, Duct Tool |
| Protect | What changes and how to restore it | Fork the IFC before assigning systems or deleting the old main |
| Act | One operation per step, active object last when relevant | Select fitting and segment, connect intended pair and inspect directions |
| Observe | One visible cue and one independent check | Arrows agree and every selected terminal reaches the nominated riser |
| Break | A small deliberate fault with a predicted symptom | Reverse the inlet. The upstream contribution disappears while the downstream total remains |
| Repair | Reversible route and expected recovered result | Restore direction, save, reopen, 3,500 m³/h at the riser |
| Deliver | Files, dependencies, issue, exceptions and next valid step | Working IFC and report, separate reference comparison, roof connection still open |

### Release sequence

**Pass 1 — correct contradictions before expanding the book.** Freeze one dated candidate and generate its file inventory. Fix the site diagram and angle recovery, make both IFC forks explicit, repair the network experiment, reconcile counts, regenerate the market hall views and split or enlarge A-601. Resolve the Chapter 109 release status. Retain the old broken outputs only when labeled as teaching failures.

**Pass 2 — replay the reader's paths.** Have a reader with an empty working directory follow only the published instructions. Separately have a knowledgeable reviewer start from supplied checkpoints. Record every time the second reader supplies missing expertise, changes the path, infers a selection or repairs a script silently. Add the missing step or narrow the stated scope. Record Windows, macOS and Linux results separately, in keeping with the book's own p10 distinction between draft and reviewed.

**Pass 3 — deepen the manual.** Prioritize the first-junction and shaft exercises, one completed render, the survey-to-GIS acceptance test and the platform-independent twin replay. Next complete the structural, water, electrical and handover exercises. Finish the combined task index and role-specific reading routes after pagination stabilizes.

**Reader pilot.** Start with 52–53, 62 and 142. Then test the shaft in 103 and 115. Use [the same assessment](companion.md#pilot) with a reader working from the supplied options and another using an assistant. Ask both to locate an error at a different opening. Repeat the exercise after any change to its inputs. Finish with [165](manuscript/advanced.md#transfer) on an unfamiliar project.

### Release tests with explicit pass conditions

| Test | Pass condition | Keep as evidence |
|---|---|---|
| 01 · Edition integrity | All cover/build IDs, tag, manifest and change log describe the same release. Every required path is anonymously retrievable and matches the intended file. | Download log, file list and verified hashes |
| 02 · Navigation | All numeric chapter destinations resolve, semantic destinations match the task, every sheet index entry reaches the named sheet and no production placeholder is presented as finished. | Generated link table and exception report |
| 03 · Safe restart | From a saved IFC and a scene-only file, a new reader can identify, recover and fork the correct model without changing the source. | Original and working file checks, reopen proof |
| 04 · Position | I18, I19, I46–48, survey, federation and GIS agree. A wrong-sign test fails off origin and the correct sign passes. A vertical offset also fails. | Three controls, height residuals, corrected arrow drawing |
| 05 · Phase | Removed objects are absent in finished plan, camera view and proposed GIS layer. Required retained structure is present. | Named inclusion and exclusion list with matched crops |
| 06 · Services | The manual junction route reproduces baseline, fault and restoration on its own file. Coverage and unknowns are visible and unresolved duty stays open. | Before/fault/after transcripts and port screenshot |
| 07 · Printed issue | Plan and schedule IDs reconcile after the final crop. The last schedule row is readable. One wrong-floor symbol, one longer schedule and one missing layout are detected. | Actual final PDFs, marked crops, register and exception list |
| 08 · Change propagation | 04.05 is reconciled across rooms, zone, shaft, check result, approval and published drawing. The stale schedule fails. | Linked model revisions, raw values and issued row |
| 09 · Plant | 10 layout pages including plot, 55 line keys, 136 spools and 49 loose pups for the documented issue. Reconcile unrounded lengths, PCF and CSV. | Register keyed by line, spool and drawing revision |
| 10 · Render portability | A clean copy reproduces one camera, one lighting comparison and a restarted sequence without the original author folder or chat. | Scene, output, approved reference, dependencies and comparison |
| 11 · Twin integrity | Rendered plus explained omissions equal source identities. Noon and 14:45 match the point ledger. Missing data and replaced devices never appear silently healthy. | Mapping, source revision, replay log and identical asset crops |
| 12 · Publication proof | Every teaching image's claim is legible at its intended size or has a usable enlargement. Warnings survive extraction of standalone sheets. | Paper proof, PDF zoom proof and completed image register |
| 13 · Independent decision | Both routes identify the idea from the concept, the dimension from the survey, the alternative, the decision owner and a misplaced replacement with unchanged totals. | Annotated sections, independent opening test, no required transcript |
| 14 · Cost and responsibility | The priced population reconciles by building, phase and revision. The area reply separates subdivision from shaft loss. Operator access and equipment duty stay open without authority. | Item 334 ledger, two-sentence reply, dated queries |
| 15 · Delegation and transfer | The corner tool refuses an out-of-scope edit. The assisted shot matches the approved manual scope. An ambiguous asset join stays unresolved. Both routes use the same criteria on the independent model. | Before and after records, refusal, asset evidence and marked assessment |
| 16 · Warehouse and custom parts | A native curved opening survives removal of the filling. All 37 retained window positions match the survey. The portal is clear and its head detail is resolved. The visible brick, wall specification, schedule and render agree. Two glazed doors keep their IDs when resized and their openings follow. | IFC validation, elevation and section, changed door test, issued detail, approved envelope review and regenerated quantities |

### What to remove or compress

- Keep the thirty-second reminder about file state. Remove repeated full descriptions of generic installation, command launching and interface navigation once a stable local reference exists.
- Keep the complete operator and control inventory as reference material. Put the minimum controls needed to finish the active procedure first. A reader facing a failed command needs preconditions, effects, persistence, undo behavior and the most likely cause.
- Move quickly aging product previews, provider-specific setup and long alternative prompts into versioned companions. Retain the manual procedure and a clear description of what the automation did to it.
- Do not increase screenshot count uniformly. Spend that space on a small selection of comparisons a reader can actually use at print size. Add an illustration only when it shows state, direction, geometry, scale, ownership, an error or the expected deliverable.

## 11. Evidence and limitations

### Source and scope of the integration

The original review below reports its own coverage. The new passages draw on the 19 December design-partner proposal, the v1.5.0 table of contents, the Chapter 43.1 draft and its production notes. The [companion](companion.md) identifies the historical snapshots, teaching inventions and unresolved dependencies. The new exercises have not undergone the two-reader pilot. No earlier review finding is closed by writing a replacement paragraph.

### Review coverage

| Volume | PDF pages | Numbered chapter entries | Raster placements | Pages carrying raster images |
|---|---:|---:|---:|---:|
| Foundations | 586 | 58 | 214 | 201 |
| Intermediate | 516 | 45 | 71 | 69 |
| Advanced | 480 | 37 | 56 | 47 |
| Drawings | 152 | — | 0 | 0 |
| **Total** | **1,734** | **140** | **341** | **317** |

- I inventoried the text, outlines, image placements and link structure across all pages. The chapter count includes 112 integer chapters and 28 decimal lessons. Image placements include repeats. I screened the raster images in contact sheets, inspected thumbnails of all **135 drawing plates** at D16–85 and D88–152, and enlarged selected pages, controls, diagrams, crops and outputs for comparison. D is predominantly vector content. A zero in the raster column does not mean a page is unillustrated. I77 and the services graphics are other examples of useful vector illustrations.
- I checked **800 mechanically recognizable chapter-and-page pairs** of the form “Chapter N (p. M)” against the destination chapter ranges in the PDF outlines. The split was F334, I285, A181. No range mismatch surfaced in that subset. This is a real strength. It does not check every “above”, “below”, cross-volume reference, body path or meaning of the destination.
- I compared plan marks, schedule contents, sheet populations, phase depictions, instrument readings, example-file records, selected scripts and arithmetic. For the public companion check, **51 downloaded files matched their SHA-256 entries** in the available manifest, including IFC checkpoints, schedules, register data, drawings and twin records. I also consulted selected companion source files. This confirms the sampled public files belong to that manifest. It does not authenticate them as the original `5de6418` package.
- This was a document, visual and artifact audit with targeted technical verification. I did not execute the complete procedures in Bonsai, Blender, QGIS, the two twin engines or the agent bridge, run the book's full build, or make physical A1 proofs. I did not inspect every tiny mark at full resolution, validate every external link, or certify compliance with design standards or regulations. Script observations are static unless explicitly described as independent calculations or file comparisons. The original matching example release was unavailable at the checked public location. UI behavior, device-dependent outputs and public-branch discrepancies should be retested on the frozen release.
- Page references throughout apply to these exact four supplied volumes. The visual appendix contains seven comparisons drawn from them. The review concerns this build alone and does not imply any earlier defect persists in an unseen revision.

### Reproducible source trail

The printed pages are the primary evidence. The following links isolate external checks and point to relevant sources for the editor. Repository visibility and tag availability can change.

| Source | Use in review |
|---|---|
| [Public examples manifest at the reviewed snapshot](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/MANIFEST.json) and [published tags](https://github.com/chadjosewski/bonsai-book-v2-examples/tags) | Distinguish examples commit `ceae2733…`, its reported book build `6766098` and the supplied `5de6418`. |
| [Edition location printed in the book](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/edition-2026-12-18) and [its change log](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/edition-2026-12-18/CHANGELOG.md) | These are deliberately included as failed public targets at review time. Recheck them from a signed-out browser after publishing. |
| [Pinned Bonsai georeference properties](https://github.com/IfcOpenShell/IfcOpenShell/blob/bonsai-0.9.0post1/src/bonsai/bonsai/bim/module/georeference/prop.py) and [IfcOpenShell geolocation functions](https://github.com/IfcOpenShell/IfcOpenShell/blob/bonsai-0.9.0post1/src/ifcopenshell-python/ifcopenshell/util/geolocation.py) | Follow `update_grid_north_angle` to `angle2xaxis`. The UI value gives the cosine and negative sine used in R04a. |
| [Issue checker](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/harbour/standard/check_issue.py) and [construction configuration](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/harbour/issue-checks-construction.json) | Area tolerances, approved values and independent coordinate constants. |
| [Mechanical airflow checker](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/harbour-mec/checks/airflow.py) and [GIS map writer](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/harbour/gis/qgis_map.py) | Compare the instructional listings with the implementation and trace the layer transformations. |
| [Quarter federation](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/harbour/render/RHQ-federated-C01.ifc), [architecture issue](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/harbour/ARC-33-construction-issue.ifc) and [public drawing sets](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/ceae27337633e33fc727ae671b89310a433b9e16/drawings/C01) | Compare the other snapshot's 4,094 elements, door population, plot inclusion and line ordering. Large files may need raw download. |
| [Plant spool list](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/gasplant/deliverables/C01/MBR-spool-list-C01.csv) and [twin inputs and states](https://github.com/chadjosewski/bonsai-book-v2-examples/tree/ceae27337633e33fc727ae671b89310a433b9e16/project/gasplant/twin) | D138 length comparison and the noon/14:45 answer key. |
| [Blender 5.1 light paths](https://docs.blender.org/manual/en/5.1/render/cycles/render_settings/light_paths.html) | Adjacent-version documentation for the caustics wording. Check the exact scene and controls in the book's target version before publishing. |

**Bottom line.** The most convincing argument for this manual is already in the manuscript. It teaches readers to compare what a model contains with what another person can see, calculate or reopen. Make the final PDF, the files readers can actually download and the independent reader's results pass that same test.

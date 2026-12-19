# Testing the design in another view

*Selected lessons for Chapters 122–165. Work on a separate copy of the stated issue. The historical views document the earlier model. They must be replaced for acceptance of the new warehouse design.*

<a name="footprint"></a>

## 122 · Right place, wrong building

The two footprints line up with the quay. Is the map ready for the city?

1. Write the requested boundary on the drawing. A roof projection, outside wall line and ground contact describe different things. Set the issue, coordinate reference, height datum and phase before exporting.
2. Keep an existing layer and a proposed layer. In a phased model, use retained plus demolition for the earlier state, retained plus new for the proposal. List elements without a usable phase separately. Check the bridge inclusion rule by identity, even if somebody renames it.
3. Reopen the export from another folder. Compare A/1, A/7, D/1 and the height benchmark with [the survey controls](quarter.md#levels). Then colour the lean-to on the north wall. It belongs in the existing layer only. Look for the same error in [T-02](atlas.md#hall).
4. Test a deliberately wrong copy with the shed included in both layers. The control points can all pass. Report which boundary, issue and selection rule actually failed.

The nominal 32 × 14 m rectangle gives 448 m² for a quick comparison. An area near 448 m² cannot tell you which fabric was included.

<a name="relief"></a>

## 130 · Follow a relief line without a colour key

Start at **PSV-1021** on the coordinated plant. Follow the outlet until you can identify line `80-FL-7010-A1-N`. Locate the matching isometric by the full key and revision. D138 is its page in the reviewed issue. Mark four straight portions and three bends. Match each spool to its record, then account for loose items separately.

Try adding the displayed 4.4, 7.2 and 7.6 m lengths. The sum is 19.2 m. The recorded values 4.40, 7.17 and 7.56 m sum to 19.13 m, which displays as 19.1 m. Keep the raw values alongside the issue ID before reporting a missing piece. Use this tracing again in [147](#close-up).

<a name="corner"></a>

## 134 · Which pane runs through?

Bring back the [shop corner](quarter.md#bay). Draw the glass as two strips with thickness. Extend both to the outside face and shade the little square that both pieces occupy. Now stop both short and look for daylight. Specify a joint in words before you let a tool draw it.

The [reference corner tool](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/tools/corner_curtain_wall/core.py) lets the shorter run continue and stops the longer one against it. A tie within its tolerance goes to the outgoing run. That last choice depends on the drawing direction. Decide whether the office wants that behaviour or a fixed physical priority.

<a name="tests"></a>

## 135 · Reverse the order

| Test | What to inspect on a section through the glass |
|---|---|
| Long street run followed by a short return | The short pane continues. The other meets it without a gap or double thickness. |
| Same physical corner, opposite drawing order | The short pane still continues. Compare world positions, even if indices have changed. |
| Equal lengths, then reversed | The outgoing rule can change which physical pane continues. Record the tie rule and the result for each direction. |

Reopen a trial IFC outside the editing session. Inspect the two glass solids, transoms, clear outer corner, material assignments and host level. If a job requires the same physical winner for equal runs, reject the order-dependent result until the design team specifies a stable reference. Do not quietly change the rule to make a test pass.

<a name="permission"></a>

## 138 · What can the assistant actually do?

Use the corner extension on an isolated working IFC. It is separate from the rendering bridge in [151](#assisted). Record the source path and fingerprint, working file, selected level, two runs and expected corner rule. Without an agent, have a colleague review the same instruction and perform the permitted operation manually.

> Inspect the chosen test corner. Report the file, storey and dimensions. Create one agreed corner on this copy only. Stop if a run is missing, if the corner already exists or if the requested change touches another object. Do not save over the source.

Before enabling an edit, test an out-of-scope request such as moving the stair. Require a refusal or a stop with no change. Permit the single corner only after the proposed inputs match your drawing. Inspect the new identities, reopen the result and repeat the geometry tests. A second request must stop for review if it would duplicate the wall. If the tool cannot enforce the boundary, keep the exercise manual. Restore the clean copy to repeat the test.

<a name="light"></a>

## 142 · What can you keep from the picture?

The client liked the light on the market floor and wanted to see the old brick. Mark the patch of sunlight on one tracing. On another, mark the stair, the gallery edge and the window above the bridge. Which marks should affect the lighting? Which require the architect?

![Historical pair with the concept on the left and a pale-walled model render on the right.](https://raw.githubusercontent.com/chadjosewski/bonsai-book-v2-examples/ceae27337633e33fc727ae671b89310a433b9e16/project/visual/render/rounds/side-by-side.jpg)

*Historical comparison, v1.4.3, A294. Left, ChatGPT concept illustration. Right, Cycles, earlier ARC-28, third pass. The right-hand image predates the decision to retain visible brick and original arched openings.*

### A picture can expose a model error

The first interior render came out black. A section showed that the brick was cut for windows while the then-proposed 80 mm calcium-silicate lining crossed the openings. With light admitted, a second fault was visible. A new window stood across the bridge. Both required a model correction. Another exposure adjustment would have hidden the question.

In the old comparison, the renderer could change the camera, sun, sky, exposure, sampling, resolution and appearance settings in [the look file](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/visual/render/look.json). Geometry stayed fixed. The [comparison routine](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/visual/render/match.py) measured brightness and red minus blue in three horizontal bands. The table gives signed differences from the concept, in the order roof, middle, floor.

| Earlier pass | Brightness differences | Warmth differences | What the team tried |
|---|---|---|---|
| 1 | −36, −21, −27 | −48, −41, −45 | Raise exposure and sky, lower and warm the sun, adjust timber. |
| 2 | +22, +37, +32 | −26, −29, −40 | Reduce exposure and revisit the floor finish. |
| 3 | +4, +22, +13 | −27, −28, −35 | Stop. The pale lining explained much of the remaining difference. |

### Now change the brief

For the revised warehouse the brick is visible on the inside and the arches are original. Inspect the [new wall studies](../../../docs/part-3-building-elements/18-openings-doors-windows.md#build-a-window-for-a-brick-arch) at a jamb, spring and crown. A brick texture applied over a flat lining would still give the wrong reveal. Confirm the revised assembly and the absence of a false rectangular cut above the frame. The existing and replacement frames must fit the same retained curve.

Make a new render from the revised ARC-28 when it is available. Keep the camera, image bands, measurement method and control settings fixed. Report the new readings separately. The historical differences above are evidence about a different wall. Looking west, confirm the 12 m gallery, stair to the right, lift to the left and a clear doorway. Send a geometry discrepancy back to the model author with the opening ID and a section. Keep the versioned prompt and review record in the [companion](../companion.md#history).

<a name="manual"></a>

## 146 · Make the market hall view by hand

Use shot **`109-04`**. Take the coordinated C01 scene, its matching IFC and [camera record](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/harbour/render/views-C01.json) from one package. The earlier package can rehearse the camera. Approval of the revised image needs the new envelope, the verified [finished plan](atlas.md#hall) and a matching reference. A phase conflict stops furnishing.

1. Record the source IFC path and SHA-256. Open the scene copy and verify the active IFC. Use Blender **Save As** for a separate `.blend`. Keep its linked IFC read-only. Record the original scene settings and render a small untouched control.
2. Choose **04-market-hall** as the scene camera. Look west from (86, 7, 1.60) m towards (57, 7, 1.60) m. Set 20 mm, level, **Shift Y** +0.15. The aerial’s −0.3 exposure does not belong to this view.
3. Restore **AgX**, exposure +1.0, sun azimuth 135°, elevation 22°, sun strength 4.0 and world strength 0.45. In this project the sun’s XYZ Euler rotation is 68°, 0°, 45°. Match the sky direction and visibility list in the camera setup.
4. Enable the four hall lights for rendering, 400 W each at x = 62, 70, 78 and 86 m, y = 7 m, z = 6.5 m. Keep the 21 car park lamps off. Check the render switches separately from viewport visibility.
5. Save a 640 × 360, 8-sample control. Switch off just the four lamps. Compare the shadow under the gallery. Restore them, then try an exposure change by itself and reset it. Save each result under a distinct name.
6. In a separate trial collection, place a 2.00 × 0.90 m counter, 0.90 m high, centred at (79, 3.15) m on the floor. Keep the middle aisle clear. Check that it does not duplicate scheduled furniture. Inspect at the intended output size, then reopen the saved scene and reproduce the view.

Save the settings, the plan with the camera arrow, the control and both light tests. The column at (69, 7, 0) m stays. A change to the source fingerprint or geometry invalidates the comparison. The separate wall studies do not contain the full scene.

<a name="close-up"></a>

## 147 · Can you prove the pipe is the right one?

Start the plant close-up at [the valve in 130](#relief). Cover the colour legend. Trace the line to the rack and pick out the three bends on the same revision of the isometric. Match the support mark to its detail separately. Reject a view that shows a similar line or relies on colour alone. A plant service colour has a different meaning from a warning on a live point.

<a name="walk"></a>

## 149 · Stand on the guest’s side

Reopen the evening request. Use [T-02](atlas.md#hall) to trace a stair route and a lift route from the street without assuming access through the offices. Put a camera **before** the first door whose operation is uncertain on each route. Record its position, target, door mark, issue and next visible destination.

If a trial stall masks the stair, compare a second arrangement. If the wall masks it, keep the view and ask the designer. Only the market manager can say which doors are locked. A route on paper cannot authorise an evening booking.

Key the walk along the checked route. Inspect the intermediate frames where the view passes a jamb, stall or support. Interrupt the sequence, resume into a separate output folder and compare the first, last and intervening frame numbers, cameras and lighting. Look for collisions, missing frames and flicker after restart.

<a name="assisted"></a>

## 151 · Repeat one approved shot

Begin with the manual control and the reopened handover copy from 150. Use the same test if you work alone. Write the allowed changes on the camera sheet first.

> Repeat `109-04` on this working scene. Report the active scene, resolved IFC, revision and camera before changing anything. Use only the agreed camera and lighting settings, exposure and a new test output. Keep all building geometry, dressing, visibility and materials fixed. Stop if the paths disagree, a dependency is missing or you need to move a wall, stair or column.

Compare the change list with the instruction, then compare framing, brick reveals, lighting, guest sightline and the column against the manual result. Check the source hash and scene objects independently. An unchanged IFC cannot detect a wall hidden in a scene. Reject a run outside scope and reopen the clean working copy. Keep one manual route and one optional assisted route to the same acceptance decision.

<a name="mapping"></a>

## 153 · Who owned yesterday’s readings?

Follow one of the 28 replaced diffusers across two issues. Record the old occurrence, the new occurrence, the service tag, asset key, Brick URI and installation dates. Ask which record a reading belongs to just before replacement and which it belongs to afterwards. Preserve the old history. A reused tag is a reason to investigate.

<a name="column"></a>

## 154 · Which column did you mean?

Select *Market hall column, gallery edge* in the exported scene. Read `ifc:globalId`. Look up that value in the IFC revision used for the export. The historical control is `35P4L0ZuzMMu9D9SRr4CGv`, an `IfcColumn` at (69, 7, 0) m. Verify the actual revision before reusing it.

Turn the camera round. Ask a partner to select “the column in front of the café”, then give them the ID, source revision and prim path. Compare the selections. Keep the verified identity with the camera record. Reconcile distinct source IDs against visible identities plus explained omissions, with no double counting. Never combine the earlier 4,094 population with the other issue’s 3,652 rendered plus 450 omitted.

<a name="readings"></a>

## 155 · Find the time and the target

Open the simulated point ledger for the plant. Check the unit, timestamp, threshold and target before reading colour. At noon the historical example has twelve normal readings. At 14:45 it has seven normal and five warnings. Identify both V-103 targets for LT-1005 at 75.20%. Keep plant service colours independent of state.

<a name="replay"></a>

## 156 · Replay the trip

Step from 13:45 to the 14:00 trip, then 14:45 and the 15:30 restart. At each stop record the time basis, reading, unit, status and target IDs. Use the same ledger for a manual or assisted review. Compare the actual state layers before comparing screenshots.

<a name="replacement"></a>

## 157 · Break the join

Duplicate a tag in a practice register, remove one reading and change the unit on another. Pause the feed beyond its stated freshness limit. First reject invalid input, then use the documented unknown-state route. A stale or ambiguous match must remain visible as unresolved. Restore the sample and replace a sensor while retaining its tag. Require a dated owner-confirmed mapping before the new occurrence inherits future readings. Do not move the old history.

<a name="transfer"></a>

## 165 · Defend a decision on an unfamiliar project

Take a model with different units, unfamiliar names, missing information and a shifted link. Identify the source issue, check the units and establish two off-origin controls before making a proposal. Record an alternative, one suggestion you rejected, the evidence that ruled it out, your decision and one question for the owner. Deliver a reopened model or view, a marked output and the exception list. Another person must be able to reproduce the finding without access to your conversation. [Both routes use the same assessment](../companion.md#pilot).

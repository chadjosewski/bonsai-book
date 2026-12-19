# From the agreed brief to the estimate

*Rheinhafen Quarter · Selected lessons for Chapters 54–89. Use the checkpoints from one edition. The checks below follow the reviewed manuscript and the [comparison files](../companion.md#snapshots). A manual replay on the release candidate is still due.*

<a name="agreement"></a>

## 54 · Who can change the brief?

You have a sketch that makes the café work. Can you send it straight to the model author?

Put the [reference decision](agreed-brief.md) beside your alternative. Agree who can propose a change, who can author it and who can accept it. For this exercise use the responsibilities below. Record the decision date, revision, origin, exchange folder and permitted recipients on the same page.

| Question | Who provides the evidence? | Who acts? |
|---|---|---|
| Can the bridge meet both floors? | The surveyor gives the existing level. The architect gives the office level. | KMU coordinates the enclosure with the structural engineer, who owns the bearing and steel design. |
| Can we remove another bay? | Architect and structural engineer supply the section and consequences. | The client accepts or rejects the change to the brief. The model author waits for that decision. |
| Can guests get in after six? | The market manager supplies the locking arrangements. | The operator confirms access. Any change to the building goes back to the design team. |

Keep one exchange rule in sight. A sketch can travel only where the project permits. If an assistant reports a clash, ask for the file, revision, two occurrences and the view. If it received only a sketch, log a question to check.

<a name="levels"></a>

## 55 · Would you make the levels agree?

Before creating ARC-01, open the survey record for SIT-01. Record its units, the project zero of 107.50 m NHN and the projected coordinate system ETRS89 / UTM zone 32N (EPSG:25832). Work locally in metres. Keep the model near its local origin.

Use **+2.3°** in **Angle to Grid North** for this Quarter example. Check the stored X-axis values, approximately 0.999194395 and −0.040131793. True north is a separate direction, 1.80° west of project north. Keep it separate from the 2.30° grid angle. Test the following points at the book’s unit scale before anyone uses the setup.

| Grid point | Local x, y (m) | Easting (m) | Northing (m) |
|---|---|---:|---:|
| A/1 | 0, 0 | 451,560.000 | 5,429,027.500 |
| A/7 | 48, 0 | 451,607.961 | 5,429,025.574 |
| D/1 | 0, 16.8 | 451,560.674 | 5,429,044.286 |

If the northing rises from A/1 to A/7, correct **Angle to Grid North** to **+2.3°** and save the edit. Look for a **negative** X-axis ordinate. Retest A/7, D/1 and a height benchmark. A reversed rotation still passes at A/1. Record any difference between ground and grid distances with the surveyor before extending the check to the site.

Now put *Level 1* in Building A at +4.50 m and *Gallery* in Building B at +4.20 m. A clean-up routine offers to align the two first floors. Stop it. In the [section](../figures/agreed.svg), mark the 300 mm fall over 9 m. Check both storeys, the slab surfaces at both ends and the supports separately. Save, close and reopen ARC-01. Both values must survive.

<a name="bay"></a>

## 59 · Turn one shop corner

Follow the [build sequence](../contents.md#project-sequence) through ARC-04. Keep your trial corner separate from the supplied ARC-05 envelope and ARC-06 openings.

Take one 6 m return from grid A to grid B. Sketch it with the 1.35 m module. Two full modules leave 3.30 m, or 1.65 m at each end in the reference layout. On the 48 m street run, 34 modules leave 2.10 m. Mark the two 1.05 m end panels. Inspect the corner in plan at a scale that shows both panes. Can you see daylight through a joint, glass occupying the same space twice, or a post outside the corner?

Compare with `ARC-05-envelope.ifc`. In `ARC-06-openings.ifc`, choose one neighbouring punched window. Follow its filling to the opening and the opening to its host wall. Keep a record of the three occurrences. A picture of a pane in the right place cannot establish those relationships. Save your corner detail for [134](advanced.md#corner).

<a name="flats"></a>

## 60 · Who gets the balconies?

Start from ARC-06. Put a mark on the west and east ends of Levels 4 and 5. The original list had two four-room flats. Give one to each end of Level 4. What can you now put on Level 5?

Check the reference layout at ARC-07 on **each** storey. There are two four-room end flats, two south-facing three-room flats and two north-facing two-room flats. Four of the six have balconies. Identify the openings with guard rails instead. Twelve flats in the building give four of each size. At this stage an apartment is one space. Save the room-by-room comparison for [95](services.md#baseline).

<a name="heads"></a>

## 61 · Which window head did the surveyor see?

Use SIT-01 and ARC-07 to reach the revised ARC-08. The original 1928 warehouse has round brick arches on both storeys. The [existing wall study](../../../docs/downloads/custom-parts/warehouse-1928.ifc) is available now. Older ARC-08 files with square heads belong to the previous design. Record that mismatch before using a file.

Give each opening a source, wall face, storey, centre, sill, spring level and crown. Check the 1.60 m span and 0.80 m rise in the [custom window lesson](../../../docs/part-3-building-elements/18-openings-doors-windows.md#build-a-window-for-a-brick-arch). The masonry opening stays in place when the old steel filling comes out. In a trial copy remove a filling and inspect the head. Look for a curved hole through the whole thickness. A rectangular gap above the curved frame fails.

Before the shed-wall clipping experiment, save the work you intend to keep. Use **File › Save IFC Project As** for a disposable copy of `ARC-08-warehouse-existing.ifc`. Check its path before selecting *Shed wall east*. When you have seen the result, close the experiment. Reopen the unchanged ARC-08 for the next lesson. If you started before reaching the warehouse, return to your own ARC-07 first.

<a name="gable"></a>

## 62 · Which opening has changed use?

Use `ARC-09-warehouse-phases.ifc` after completing the refurbishment, or open that supplied checkpoint for a read-only comparison. Record its revision. Stay in Building B. When you compare the first floor, view the **west gable** from the bridge. A view from the other end can put the wrong opening in the middle of your picture.

For the revised window comparison, use the [original](../../../docs/downloads/custom-parts/warehouse-1928.ifc) and [reuse](../../../docs/downloads/custom-parts/warehouse-reuse.ifc) studies side by side until the complete ARC-09 has been regenerated. They isolate the wall geometry and show two separate states. The earlier ARC-09 can demonstrate the following status controls, but cannot verify the new arches or finishes. The roof, gallery, shed and circulation checks require a full checkpoint.

1. In *Scheduling › Status*, select **Enable Status Filters** if necessary. Use the eye icons and refresh after each change. For this inspection, leave the brushes alone.
2. Show **EXISTING** and **DEMOLISH**. Mark the old floor and the first-floor window in the west gable. On a second tracing mark the two cross walls and the shed.
3. Show **EXISTING** and **NEW**. Check the edge three bays from the west, the open bridge entrance and the retained column. Check that the transverse walls at local x = 69 and 81 m and the lean-to have gone. The column stays even though the wall on its grid line goes.
4. Cut a section through the doorway and a neighbouring window. Check the masonry reveals and the frame at the spring line and crown. Keep the brick visible inside. The original west arch rose to +7.00 m. The old bridge portal stops at +6.80 m. Mark the 200 mm difference and refer the wider opening and head treatment to the architect and structural engineer. Keep the landing clear.
5. Restore all three statuses. Select *Warehouse first floor, gallery* and *Warehouse first floor, east* in turn. The first is **EXISTING**, the second **DEMOLISH**. They once formed one floor.
6. Make an opening list for each state. Include building, wall face, storey, centre in common coordinates, old and new IDs, phase and proposed use. Compare centres within the agreed survey tolerance. Flag duplicate matches and check the unmatched positions in both directions. A new filling can have a different identity from the old one.

| Building B | Outgoing windows | New windows | What to check |
|---|---:|---:|---|
| Market hall level | 20 | 20 | Each surveyed position has one replacement. |
| Gallery level | 18 | 17 | The first-floor west opening now admits the bridge. |
| Both levels | 38 | 37 | No replacement closes the doorway and no other opening is left empty. |

An exercise partner asks, “Should we order one more?” Circle the doorway before you answer. A status total can tell you how many. Only the position test tells you which one. Keep the count of windows separate from the count of all elements, assemblies or objects with measurable volume.

In the revised issue the 38 outgoing records describe window assemblies. The masonry arches at the 37 replacement positions stay. Give the new steel fillings their own IDs. Check the opening identity and position before and after. Keep the bridge alteration on a separate detail.

### 71 · Keep the checked model recoverable

Before issuing the passing `ARC-17-issue.ifc`, save it. Use **File › Save IFC Project As** to create `RHQ-KMU-ZZ-ZZ-M3-ARC-0001.ifc` in the issue folder. Check the active IFC path. Reopen the new file, rerun the issue checks there and compare it with the preserved checkpoint. A Blender scene copy alone cannot create that issue. Return to the working model for the next edit.

<a name="overlay"></a>

## 75 · Try to fool the count

Place the existing, demolition and proposed crops side by side at one scale. Use the same extent and an identifiable corner as your registration mark. Mark what stays, goes and is added with different line patterns.

On the [T-02 teaching overlay](atlas.md#hall) somebody has put a new window at the bridge and left out the first upper window on the long wall around the corner. Remove one mark and add one. How many windows are there now? Run the position check from 62. Name **both** errors. Keep the marked overlay separate from all issued sheets and the source IFC.

<a name="options"></a>

## 88 · Argue for the scheme you set aside

Put your saved section from 53 by the ARC-25 design issue. Cover your decision note. Ask someone to make the strongest case for the option you ranked second.

> Defend the other gallery depth. Which operation works better there? Give me one observation that would make you withdraw your recommendation.

Working alone, try the café manager’s queue on the shorter gallery, then trace a stallholder’s sightline under the longer one. A dimensioned queue that obstructs the landing would count against the shorter option. A sightline that loses the roof could count against the longer one. Record which observation would reverse **your** choice. Keep the shared ARC-25 unchanged.

Now apply the same test to the apartment merger. Save a separate working IFC, identify the two flats, record their areas and entrances and mark the household that benefits. Check the revised mix, corner balconies and remaining access against the brief. Keep one reason to reject the merger. Return to ARC-25 before the common cost exercise.

<a name="estimate"></a>

## 89 · What did the estimate buy?

A contractor offers to add a window for €1,450. Before accepting the quote, find the opening. Then find the cost item.

1. Open the agreed `ARC-26-costs.ifc`. Record the build, file fingerprint, currency and issue. In the cost schedule start with the occurrences actually assigned to **334**, the window item. Export their IDs and identify duplicate assignments.
2. For each occurrence, check its containing building and storey, class, type and effective `Pset_WindowCommon.Status`. Check type inheritance as well as occurrence values. Keep missing and ambiguous statuses visible.
3. Isolate Building B. Look for 37 replacements and **no** demolition windows. Compare the assigned IDs with the eligible positions in 62, allowing for re-created objects. Confirm the bridge doorway is clear.
4. Split Building A into ground and upper floors. Verify how the pricing rule handles its unphased windows. A filter for **NEW** alone can lose an entire building. Compare the eligible and assigned sets in both directions.
5. Multiply the agreed quantity by the rate. Compare the item with the printed line, the estimate total and the period spend. If the release files disagree, return the exception to the estimator and hold the total.

[Compare the two recorded estimates](../companion.md#cost) only after making your own list. An extra window in the doorway would have a price. It would also block the way into the café.

### 91 and 92 · What changed in the wall?

Keep €1,450 as the historical exercise rate. Request a current allowance for the curved steelwork and glazing, the masonry repairs and the portal separately. Use the actual pane profiles for daylight and the opening areas for the net wall. Recheck heat loss, moisture, junctions, insulation strategy, quantities and carbon with the responsible specialists. Do not count the old continuous internal lining in the exposed-brick scheme. Record the performance decision before approving the new assembly.

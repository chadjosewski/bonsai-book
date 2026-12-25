# Part 7 · The brief, the site and the two buildings

Decide how much of the warehouse floor to keep before looking at the agreed section. Set out the new building from the same origin and check where the two structures meet.

## Project sequence

Follow the checkpoint order when rebuilding the models. Keep each supplied issue intact so you can return to it after a design trial.

Read the brief and agree the rules in Chapters 52–54. The two practice bays are separate studies. The filenames below omit `.ifc`.

| Checkpoint | Made from | Taught in | Notes |
| --- | --- | --- | --- |
| `ARC-01-setup` | Nothing | [55](../v1-5-part-07/055.md) | Set up both buildings. Check the grid against SIT-01 before modelling. |
| `ARC-02-basement` | ARC-01 | [56](../v1-5-part-07/056.md) | Build the basement and ramps. Keep a copy for the structural bay. |
| `ARC-03-frame` | ARC-02 | [57](../v1-5-part-07/057.md) | Practise one bay. Open the complete supplied frame for Chapter 58. |
| `ARC-04-cores` | ARC-03 | [58](../v1-5-part-07/058.md) | Add both cores. Keep a separate copy for the façade trial. |
| `ARC-05-envelope` | ARC-04 | [59](../v1-5-part-07/059.md) | Compare the trial corner with the complete supplied envelope. |
| `ARC-06-openings` | ARC-05 | [59](../v1-5-part-07/059.md) | Inspect the supplied openings. Use the full file for Chapter 60. |
| `ARC-07-interiors` | ARC-06 | [60](../v1-5-part-07/060.md) | Finish Building A, including partitions, spaces and balconies. |
| `ARC-08-warehouse-existing` | ARC-07 | [61](../v1-5-part-07/061.md) | Link SIT-01 and model the warehouse. Test clipping on a copy. |
| `ARC-09-warehouse-phases` | ARC-08 | [62](../v1-5-part-07/062.md) | Reopen the unaltered ARC-08 before phasing and adding the bridge. |
| `ARC-10-numbered` | ARC-09 | [63](../v1-5-part-08/063.md) | Number the doors and windows. |
| `ARC-11-library` | ARC-10 | [64](../v1-5-part-08/064.md) | Add the cycle stands. Practise on a copy of `KMU-Library.ifc` in Chapter 65. |
| `ARC-12-psets` | ARC-11 | [66](../v1-5-part-08/066.md) | Set the type and space properties. |
| `ARC-13-classified` | ARC-12 | [67](../v1-5-part-08/067.md) | Classify types and spaces. |
| `ARC-14-tenancies` | ARC-13 | [68](../v1-5-part-08/068.md) | Import the tenancy schedule. |
| `ARC-15-requirements` | ARC-14 | [69](../v1-5-part-08/069.md) | Repair the missing fire ratings and rerun the requirements check. |
| `ARC-16-areas` | ARC-15 | [70](../v1-5-part-08/070.md) | Measure the spaces and reconcile the accommodation brief. |
| `ARC-17-issue` | ARC-16 | [71](../v1-5-part-08/071.md) | Check and record the design issue before starting drawings. |

### Drawings and later work

| v1.5.0 chapters | Input and output | Where the reader changes course |
|---|---|---|
| 72–79 | ARC-17 → ARC-18 through ARC-25 | Preserve the drawings. Link the survey and leave its geometry in the source model. |
| 80–88 | ARC-25 with consultant revisions | Preserve PLU-01 and PLU-02 separately. Keep ELE-01 and its patched derivative. The design option is a branch. |
| 89–95 | ARC-25 → ARC-26 → ARC-27 → ARC-28 → ARC-29 through ARC-31 | Retain ARC-28 for the tender and GIS exercises. The structural branch creates STR-02 from STR-01. |
| 96–100 | MEC-01 → working network → MEC-02 → MEC-03 | Test the fault on the working file. Add asset data before the construction branch depends on it. |
| 101–107 | MEC-04/05, ARC-32, MEC-06 and PLU-03 through PLU-06 | The HVAC route opens supplied PLU-05. The build-it-yourself alternative is given below. |
| 108–110 | Patched ELE-01 → ELE-02 through ELE-05 | Finish with ARC-32, MEC-06, PLU-06 and STR-02 available together. |
| 111–115 | ARC-33 and drawing branches | Pair each IFC with its own layouts. Check STR-03, MEC-07/08, PLU-07/08, ELE-06/07 and SIT-04 against the issue register. |
| 116–123 | Survey, ARC-08, ARC-28, road and borehole models | Chapter 117 produces SIT-02. Chapter 106 can use that supplied file before reaching the survey lesson. Keep the proposed GIS issue distinct from the earlier tender example. |
| 124–130 | Plant model → coordinated piping issue → drawing issue | Use the drawing issue for the atlas. Use the coordinated geometry for images and USD. |
| 142–161 | Approved geometry, cameras, asset register and readings | Distinguish the earlier ARC-28 concept comparison from the construction render. Use ARC-33 with MEC-06, PLU-06, ELE-05 and SIT-03 for the Quarter’s render and USD package. Keep the later drawing-only revisions with their layouts. |

**For a reader rebuilding the services models.** Finish the architecture through 95. Complete 96–100, then do 105 and the early plumbing steps in 106–107 through PLU-05. Use supplied SIT-02 or do 117 for the survey branch before generating SIT-03. Return to 101–104 for the coordinated shaft, ARC-32 and MEC-06. Finish PLU-06 in 107, then proceed through 108–115.

**For a reader choosing a specialist route.** Start GIS at 116, plant at 124, development at 131, visualisation at 142 or handover at 152. The two engine lessons at 158 and 159 are alternatives after 157. The cross-engine comparison in 161 can use supplied captures if only one engine is installed.

<div class="reading-list" markdown>

- [52. The Rheinhafen Quarter brief](052.md)
- [53. AI as a design partner from the first brief](053.md)
- [54. Agreeing the project rules before modelling](054.md)
- [55. Establishing the common origin and two spatial trees](055.md)
- [56. Basements, ramps and below-grade work](056.md)
- [57. One structural bay by hand](057.md)
- [58. Cores, lifts and vertical circulation](058.md)
- [59. One façade bay, its types and openings](059.md)
- [60. Partitions, junctions and apartment layouts](060.md)
- [61. Surveying the existing warehouse](061.md)
- [62. Existing fabric, demolition, new work and the bridge](062.md)

</div>

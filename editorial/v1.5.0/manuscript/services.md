# What did the shaft cost the flat?

*Selected lessons for Chapters 95–115. Keep tender, construction and drawing issues separate. The example quantities and the scripted replay are recorded in the [companion](../companion.md#snapshots). The manual construction sequence still needs an independent replay.*

<a name="baseline"></a>

## 95 · Measure before moving anything

A couple who saw the tender plan for 04.05 remember a flat of 65.6 m². The construction team needs the area of each room. Before anyone draws a shaft, put these three records side by side.

| Checkpoint | Find 04.05 | What to save |
|---|---|---|
| `ARC-28-sustainability.ifc` | One apartment space | Its net area and boundary |
| `ARC-29-fitout.ifc` | A zone containing rooms | The room IDs and the sum of their unrounded net areas |
| `ARC-31-basement-and-hall.ifc` | The same zone immediately before the shaft | The sum again, plus the living room and kitchen, 04.54 |

Select the rooms assigned to 04.05. Check for an omitted room, a duplicate membership and a balcony included by mistake. Record the measurement convention. Sum once at full precision, then round for the schedule. Adding the zone figure to its rooms counts the same floor twice.

Keep the ARC-29 and ARC-31 results in a separate envelope or file for [the client exercise](#reply). If the two room totals differ, find the intervening change before attributing anything to a shaft. Repeat for 05.05 upstairs.

<a name="network"></a>

## 98 · Make the copy before changing the system

The supplied MEC-02 is a scripted comparison. These steps describe the working network you will check. A pass on the supplied example cannot verify what you built.

1. Save any work you want to keep. Open `MEC-01-mechanical.ifc` in the project’s mechanical folder. Choose **File › Save IFC Project As**. Save `MEC-01-network.ifc` in your exercise copy of `project/harbour-mec/`.
2. Reopen the new IFC. Check the active path, the equipment, systems and Level 1 before assigning anything. Stop if the file name still ends in `mechanical.ifc`.
3. Before removing the old main, branches or diffusers, check the working path again. Rebuild the Level 1 supply. Restore system assignments to the replacement elements. Inspect the direction and connected neighbour at every fitting.
4. Check the takeoff and bend for one inlet and one outlet each. The first six through junctions each need one inlet and three outlets. The last needs one inlet and two outlets. Follow a branch to its actual terminal to rule out a connection to the wrong nearby port.
5. Set the demand on each of the fourteen Level 1 supply occurrences before testing. The example uses **250 m³/h per diffuser**, stored as `250/3600` m³/s. Check the project unit and the occurrence values. Save and reopen the working network.

<a name="fault"></a>

## 99 · Can the check fail?

From the root of your **working example package**, use the interpreter and dependencies proved in Chapter 34. In PowerShell, record the path and fingerprint on every run. Match the resolved path to the IFC you just saved. The package supplies [the checker](https://github.com/chadjosewski/bonsai-book-v2-examples/blob/ceae27337633e33fc727ae671b89310a433b9e16/project/harbour-mec/checks/airflow.py).

```powershell
$network = (Resolve-Path -LiteralPath .\project\harbour-mec\MEC-01-network.ifc).Path
Get-FileHash -LiteralPath $network -Algorithm SHA256 | Format-List Path, Hash
python .\project\harbour-mec\checks\airflow.py $network --top 100
```

Do all three runs on that file. At the first junction, record the connected inlet’s identity so you can restore it. Change only its direction on the disposable network. Save and reopen after each change.

| Run | Upstream result for the fourteen paths | Main beyond the first two takeoffs |
|---|---|---:|
| Connected inlet, **SINK** | All fourteen reach the supply riser, 3,500 m³/h | 3,000 m³/h |
| Junction 1 inlet changed to **SOURCE** | All fourteen paths stop at junction 1. The riser contribution disappears. | 3,000 m³/h |
| Restore that inlet to **SINK** | All fourteen again reach the riser, 3,500 m³/h | 3,000 m³/h |

If the riser row disappears, trace a supply terminal back through the connected inlet ports in the model. A missing row does not measure zero flow. If a demand is missing, every affected upstream subtotal is incomplete. Count the terminals reaching the intended endpoint separately from all terminals in the file. The supplied MEC-02 contains terminals on other floors too.

If you cannot recover the baseline, preserve the failing copy and reopen the last known working revision. Compare `MEC-02-systems.ifc` only after you have recorded your own result. A fully connected example still leaves equipment sizing to the responsible designer.

<a name="shaft"></a>

## 103 · Can we keep both living rooms?

Trace the office risers through the west core on Level 3. Put Levels 4 and 5 on the same grid. The core ends, but the ducts need to reach the roof. Mark the space occupied by the ducts on **both** plans. Open ARC-31 with the coordinated services references for this stage, including MEC-05 and PLU-05.

> Keep the two living rooms. Where else could the air go? Name the room, equipment or route that would have to move. Which drawing would let the team reject the idea?

Try at least two of these alternatives before reading the project answer. You can use a colleague, an assistant or the questions in the right column.

| Sketch | Try to disprove it |
|---|---|
| Put a shaft beside the core | Draw the insulated sections, walls, access and openings on every floor. What do the two living rooms lose? |
| Redesign the core | Keep the lift and stair clear. Where can the runs continue above Level 3? What happens to the structure? |
| Move the air handling unit to the basement | End the office riser at Level 3. Find the basement space, intake and exhaust routes, replacement path and conflicts. |

For each option, finish “We could keep this room if we gave up …”. Keep a section with the affected rooms, clearance, opening owner and unresolved fire-separation question marked. Record one detail that could change your recommendation.

### The project choice

The client chose a shaft against the north façade just east of the west core. Compare `ARC-32-riser-shaft.ifc` and `MEC-06-riser-shaft.ifc` with the previous issues. Check the 3.60 × 1.17 m internal space, both 1,400 × 500 mm risers, the enclosing walls and each slab penetration. The internal clear rectangle alone cannot tell you how much area the rooms lost.

Trace a heating branch around the change. Check service access, structural review and clearance at each crossing. Keep the BCF viewpoint and the model revisions. A drawing of a hole does not record the engineer’s acceptance.

<a name="duty"></a>

## 104 · What remains for the engineer?

The reported check visits 97 of 251 ducts. Of 172 terminals, 57 reach the riser. The other 154 ducts and 115 terminals lack ports in this example. Record those exclusions even if every tested velocity passes. A connected riser is still short of a verified route to the air handling unit.

The unit name suggests 12,000 m³/h. The traced demand is 14,250 m³/h, a difference of 2,250 m³/h or 18.75% of the named figure. Send the mechanical designer the endpoint, coverage, revision and demand basis.

> Please confirm the selected duty and the basis for simultaneous demand. If the name is obsolete, identify the current selection. If the operating assumptions differ, supply the calculation. If the unit must change, issue the revised selection and coordination requirements.

Leave the query open until the designer provides the applicable evidence. Keep proposed duty, selected equipment and measured commissioning performance separate.

<a name="schedules"></a>

## 112 · Can the client find the change?

Use `ARC-33-construction-issue.ifc` with its own layouts. Trace room 04.54 from A-105 to the room membership of zone 04.05. Repeat for 05.54 and 05.05 on A-106. Rebuild the schedules, then find both apartment rows on A-601. The room and the whole flat have different areas. Compare like with like, using the same issue, boundary rule and rounding.

On a training copy, substitute the tender schedule. Compare each printed value against the construction model. A check against a client’s area allowance might accept an earlier value. A current-issue schedule must still report the current area. Use [T-03](atlas.md#area) to keep the two decisions separate.

<a name="issue"></a>

## 114 · Read the last line

Find `AU1-D008` on A-100. Now point to its entire row on the **final placed** A-601, including any continuation. If the register or spreadsheet lists it but the page cuts it off, reject the issue. In the reviewed print the plan passes and the schedule fails. Use [T-05](atlas.md#last-row) before relying on any reissue.

Check the phase of A-111 and A-112 against the hall sequence on A-121 to A-123. Require a matching, verified finished plan before approving stall locations or tracing guest routes. Keep the earlier sheets as evidence of a conflict.

<a name="reply"></a>

## 115 · What would you tell the client?

*For a paired exercise, give your partner just this paragraph first.* “The flat used to be 65.6 m². Now it’s 58.4 m². Did the shaft cost us 7.2 m²?” Ask for a two-sentence reply. What comparison would let you attribute the loss?

Ask for the last room-based measurement before the shaft. Retrieve the [baseline](#baseline) only now. Compare ARC-29 with ARC-31, then ARC-31 with ARC-32. Repeat the second subtraction for room 04.54 alone. Check the sum against ARC-33 and the visible schedule row. [Compare your reply with the worked answer](../companion.md#area-key).

| Carry the decision into | Evidence to return |
|---|---|
| Architecture and client brief | The two affected flats, approved exception, date, authorising party, validity and raw net areas |
| Structure, services and BCF | The openings, coordination viewpoint, heating loop and revised duct route, with the unresolved equipment query attached |
| Tender, current cost and carbon | Changed quantities and factors on the correct issue, with a reason for each unchanged line. Keep the tender baseline frozen. |
| Drawing issue | Checked A-105, A-106 and A-601 with matching revision, final crop and visible room and zone evidence |
| Images and handover | The coordinated geometry revision, camera record and updated identity mapping. Keep drawing-only revisions out of the render source. |

An unresolved item needs an owner and the evidence that would close it. A tidy drawing cannot answer the mechanical query or tell you which doors the market manager will lock.

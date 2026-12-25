# Part 11 · Tender, engineering and the start of construction

Follow an apartment from the tender estimate to construction rooms. Record the measurement basis before deciding whether a changed figure represents lost floor space.

## The models

| Chapter | Starts from | Checkpoint |
| --- | --- | --- |
| 74 | `harbour-str/STR-01-structure.ifc` | `harbour-str/STR-02-analysis.ifc` |
| 75 | `harbour-mec/MEC-01-mechanical.ifc` | `harbour-mec/MEC-02-systems.ifc` |
| 75.1 | `harbour-mec/MEC-03-handover.ifc` | `harbour-mec/MEC-06-riser-shaft.ifc` |
| 76 | `harbour-plu/PLU-02-plumbing.ifc` | `harbour-plu/PLU-03-systems.ifc` |
| 76.1 | `harbour-site/SIT-02-scan.ifc` | `harbour-site/SIT-03-external-works.ifc` |
| 76.2 | `harbour-plu/PLU-03-systems.ifc` | `harbour-plu/PLU-06-car-park-sprinklers.ifc` |
| 77 | `harbour-ele/ELE-01-patched.ifc` | `harbour-ele/ELE-02-circuits.ifc` |
| 77.1 | `harbour-ele/ELE-02-circuits.ifc` | `harbour-ele/ELE-05-riser-shaft.ifc` |
| 77.2 | The construction issues of 75.1 to 77.1 | `ARC-33`, `STR-03`, `MEC-07`, `PLU-07`, `ELE-06`, `SIT-04` |
| 77.3 | `MEC-07`, `PLU-07`, `ELE-06` and the sets of 77.2 | `MEC-08-annotation`, `PLU-08-annotation`, `ELE-07-annotation` |

The [model history](../appendices/model-history.md) lists every checkpoint in build order, with what each is made from. All are in the repository's [`project`](https://github.com/chadjosewski/bonsai-book-development/tree/main/project) folder, each with the build step that makes its checkpoint, so every chapter can be checked against a script.


<div class="reading-list" markdown>

- [89. 5D costs linked to the programme](089.md)
- [90. Importing programmes from P6 and Microsoft Project](090.md)
- [91. Energy model exchange and thermal boundaries](091.md)
- [92. Embodied carbon and the material ledger](092.md)
- [93. From physical structure to analysis](093.md)
- [94. Connections, reinforcement and structural drawings](094.md)
- [95. From tender apartments to construction rooms](095.md)

</div>

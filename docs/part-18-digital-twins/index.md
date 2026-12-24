---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [Contents](../contents.md).

# Part 18 · From Bonsai to digital twins

A digital twin is a model of a built asset kept in step with the asset: what was built, where it is and what it's made of, joined to what the asset is doing now. The book's models already carry the first half. Every element has a GlobalId, which stays the same from issue to issue as long as the element is kept rather than replaced, and a class, a tag, its system and its properties. This part carries them into the two platforms that twins are most often built on, NVIDIA Omniverse and Unreal Engine, through OpenUSD, and joins them to live data.

The chapters work on both construction-issue projects: the Rheinhafen Quarter, and the Moorbrück gas plant, whose instruments give the twin its readings.

## Chapters

- [110. The model as the twin's backbone: OpenUSD with IFC identity, and a state layer](110-usd-and-the-state-layer.md)
- [111. The twin in NVIDIA Omniverse](111-omniverse.md)
- [112. The twin in Unreal Engine](112-unreal-engine.md)

## Checkpoints

| After chapter | Checkpoint |
| --- | --- |
| 110 | No model changes. New: `scripts/twin/usd_export.py`, `project/gasplant/twin/` with the day of readings and `twin_state.py` |
| 111 | No model changes. New: `scripts/twin/omniverse_capture.py` |
| 112 | No model changes. New: `scripts/twin/unreal_capture.py` and the Unreal project's `BonsaiTwin.uproject` |

## What you need

- Chapter 109's render scripts and scenes.
- Chapter 105.1's construction issue of the gas plant, with its instruments.
- For Chapter 111, an Omniverse Kit app: USD Composer, built from NVIDIA's Kit App Template. For Chapter 112, Unreal Engine 5.8 with its USD Importer and Python plugins. Both want an NVIDIA RTX graphics card.

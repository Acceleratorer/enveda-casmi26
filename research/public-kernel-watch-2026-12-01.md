# Public kernel watchlist — 2026-12-01

This is a research queue, not verified evidence for our submission. Scores in
titles are author-reported public results until a submission from this account
returns `COMPLETE` with a score.

| Direction | Public kernel | Reported title score | Why it is useful |
| --- | --- | ---: | --- |
| Parent spectra + forward-model isomers | [mathleteutd/casmi26-parent-spectra-forward-model-isomers](https://www.kaggle.com/mathleteutd/casmi26-parent-spectra-forward-model-isomers) | not stated in title | Adds physical isomer reranking to the parent-spectrum evidence path. |
| ICE + GL + 78 arms | [alexchilton/casmi26-0-514-what-moved-the-board-78-arms](https://www.kaggle.com/alexchilton/casmi26-0-514-what-moved-the-board-78-arms) | 0.514 | Provides an auditable evidence stack with ICE/GL artifacts and fragmentation rescoring. |
| Dual-neural + physical isomer | [ozertuu/0-509-casmi26-dual-neural-physical-isomer](https://www.kaggle.com/ozertuu/0-509-casmi26-dual-neural-physical-isomer) | 0.509+ | Combines neural retrieval with physical feasibility and isomer reranking. |
| Forward-model isomer rerank | [mizeroluckygall/casmi26-0-511-forward-model-isomer-rerank](https://www.kaggle.com/mizeroluckygall/casmi26-0-511-forward-model-isomer-rerank) | 0.511+ | A focused ablation target for testing isomer reranking independently. |
| Formula overlay then ICE/GL | [kozykappa/casmi26-0516-e-overlay-then-ice-gl-isomer-fusion](https://www.kaggle.com/kozykappa/casmi26-0516-e-overlay-then-ice-gl-isomer-fusion) | 0.516e | Candidate packaged as `accelra/casmi26-overlay-ice-gl-candidate` v1; title score remains unverified. |

## Current account evidence

- Frozen verified baseline: submission `59162264`, public score `0.488`.
- Verified account improvements: `59198715` scored `0.512`; `59213344` scored `0.513`.
- `59208321` scored `0.509`; `59207535` scored `0.505`.
- Public leaderboard snapshot at the poll: top score `0.573`.

## New research lead — P520 / Exp338

The pulled public source `dfenglei/casmi26-p520-fork` describes an Exp338/P520 stack with adduct-aware ExtLib2, a formula posterior rank-2 hedge, conservative rank-1 protection, and the virtual natural-product tier. Its title reports `0.520+`, which is author-reported and not account-verified. It is packaged as `kaggle/p520-candidate/` because it extends the verified `0.513` overlay with a distinct source stack.

Packaging and quota audit are recorded in `research/p520-audit-2026-12-02.md`.

## Next safe experiment

Run P520 after the Kaggle weekly GPU quota resets. Require a full 400×25
artifact and local contract validation before submitting; do not use the
metadata-only version or a smoke output as a competition submission.

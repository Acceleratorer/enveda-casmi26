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
- Verified account improvements: `59198715` scored `0.512`; `59213344` is pending.
- Other pending account submissions: `59207535`, `59208321`.
- Public leaderboard snapshot at the poll: top score `0.573`.

## Next safe experiment

Wait for the three pending refs. If one improves `0.488`, use that output as
the parent for a single forward-model or physical-isomer ablation. Do not
submit a stack of unscored changes while the queue is unresolved.

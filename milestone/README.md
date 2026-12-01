# Milestones

| Milestone | Evidence | State |
| --- | --- | --- |
| Existing V24 R2 P3 script | Kaggle submission `0.343` on 2026-09-25 | archived baseline |
| Public parent-spectrum notebook | Public kernel `ishankarnick/casmi26-lb-0-512-parent-spectrum-evidence` | reproducible baseline |
| Virtual natural-product tier | Public kernel `rishabhbafnaiiitd/casmi-2026-sota-0-518-virtual-tier-consensus` | reproduced candidate scored `0.488` |
| Local contract harness | `tests/` and `evals/validate_submission.py` | complete |
| Kaggle account submission | Code submission ref `59162264` from kernel v2; Kaggle public score `0.488`, rank `2,159 / 6,408` | verified, below top `0.573` |
| Parent-spectrum submission | Ref `59198715`, kernel `ishankarnick/casmi26-lb-0-512-parent-spectrum-evidence` v1 | verified public `0.512`, complete (polled 2026-12-01 15:49 UTC) |
| Linked-analogues submission | Ref `59208321`, kernel `jtheyogi/enveda-casmi26-apex-v2450-linked-analogues-0523` v1 | pending score (polled 2026-12-01 17:27 UTC) |
| ICE+GL submission | Ref `59207535`, kernel `kozykappa/casmi26-0-514-exp355-ice-gl-guarded-h1n1` v1 | pending score (polled 2026-12-01 17:27 UTC) |
| Overlay ICE/GL candidate | Kernel `accelra/casmi26-overlay-ice-gl-candidate` v1 | saved no-run, not submitted; author-reported 0.516e remains unverified |
| Overlay ICE/GL submission | Ref `59213344`, kernel `accelra/casmi26-overlay-ice-gl-candidate` v2 | pending score; local 400×25 contract passed (polled 2026-12-01 17:27 UTC) |
| Forward-isomer kernel | `accelra/casmi26-forward-isomer-candidate` v2 | complete, but smoke-only: 12 processed molecules and 388 short rows; not submitted |
| GitHub PR and merge | PRs #1–#24, checks passed where reported and merged | complete |

## Next experiments

1. Poll refs `59213344`, `59208321`, and `59207535` until Kaggle returns terminal scores.
2. Promote the best verified candidate only if it improves the frozen `0.488`
   result; record score, rank, runtime, failure count, and output hash in `log/`.
3. Continue one-stage ablations only after a scored candidate establishes a
   stronger baseline.

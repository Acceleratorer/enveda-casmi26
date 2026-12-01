# Milestones

| Milestone | Evidence | State |
| --- | --- | --- |
| Existing V24 R2 P3 script | Kaggle submission `0.343` on 2026-09-25 | archived baseline |
| Public parent-spectrum notebook | Public kernel `ishankarnick/casmi26-lb-0-512-parent-spectrum-evidence` | reproducible baseline |
| Virtual natural-product tier | Public kernel `rishabhbafnaiiitd/casmi-2026-sota-0-518-virtual-tier-consensus` | reproduced candidate scored `0.488` |
| Local contract harness | `tests/` and `evals/validate_submission.py` | complete |
| Kaggle account submission | Code submission ref `59162264` from kernel v2; Kaggle public score `0.488`, rank `2,159 / 6,408` | verified, below top `0.573` |
| Parent-spectrum submission | Ref `59198715`, kernel `ishankarnick/casmi26-lb-0-512-parent-spectrum-evidence` v1 | pending score |
| ICE+GL submission | Ref `59207535`, kernel `kozykappa/casmi26-0-514-exp355-ice-gl-guarded-h1n1` v1 | pending score |
| GitHub PR and merge | PRs #1–#12, checks passed where reported and merged | complete |

## Next experiments

1. Poll refs `59198715` and `59207535` until Kaggle returns terminal scores.
2. Promote the best verified candidate only if it improves the frozen `0.488`
   result; record score, rank, runtime, failure count, and output hash in `log/`.
3. Continue one-stage ablations only after a scored candidate establishes a
   stronger baseline.

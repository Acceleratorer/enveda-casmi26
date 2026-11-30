# Milestones

| Milestone | Evidence | State |
| --- | --- | --- |
| Existing V24 R2 P3 script | Kaggle submission `0.343` on 2026-09-25 | archived baseline |
| Public parent-spectrum notebook | Public kernel `ishankarnick/casmi26-lb-0-512-parent-spectrum-evidence` | reproducible baseline |
| Virtual natural-product tier | Public kernel `rishabhbafnaiiitd/casmi-2026-sota-0-518-virtual-tier-consensus` | current candidate |
| Local contract harness | `tests/` and `evals/validate_submission.py` | complete |
| Kaggle account submission | Code submission ref `59162264` from kernel v2; latest poll still `PENDING` | waiting for terminal score |
| GitHub PR and merge | PRs #1–#4, checks passed and merged | complete |

## Next experiments

1. Poll submission ref `59162264` until Kaggle returns a terminal status; the latest snapshot is in `log/status/`.
2. Record public score, runtime, failed molecule count, and output hash in
   `log/` before changing one stage at a time.
3. Compare virtual-tier ablations (route prior, neural rerank, and rank-1
   protection) against the frozen baseline.
4. Only promote a change after a held-out or public-LB result improves it.

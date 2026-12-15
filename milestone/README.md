# Milestones

| Milestone | Evidence | State |
| --- | --- | --- |
| Existing V24 R2 P3 script | Kaggle submission `0.343` on 2026-09-25 | archived baseline |
| Public parent-spectrum notebook | Public kernel `ishankarnick/casmi26-lb-0-512-parent-spectrum-evidence` | reproducible baseline |
| Virtual natural-product tier | Public kernel `rishabhbafnaiiitd/casmi-2026-sota-0-518-virtual-tier-consensus` | reproduced candidate scored `0.488` |
| Local contract harness | `tests/` and `evals/validate_submission.py` | complete |
| Kaggle account submission | Code submission ref `59162264` from kernel v2; Kaggle public score `0.488`, rank `2,159 / 6,408` | verified, below top `0.573` |
| Parent-spectrum submission | Ref `59198715`, kernel `ishankarnick/casmi26-lb-0-512-parent-spectrum-evidence` v1 | verified public `0.512`, complete (polled 2026-12-01 15:49 UTC) |
| Linked-analogues submission | Ref `59208321`, kernel `jtheyogi/enveda-casmi26-apex-v2450-linked-analogues-0523` v1 | verified public `0.509`, complete (polled 2026-12-02 03:44 UTC) |
| ICE+GL submission | Ref `59207535`, kernel `kozykappa/casmi26-0-514-exp355-ice-gl-guarded-h1n1` v1 | verified public `0.505`, complete (polled 2026-12-02 03:44 UTC) |
| Overlay ICE/GL candidate | Kernel `accelra/casmi26-overlay-ice-gl-candidate` v1 | saved no-run, not submitted; author-reported 0.516e remains unverified |
| Overlay ICE/GL submission | Ref `59213344`, kernel `accelra/casmi26-overlay-ice-gl-candidate` v2 | verified public `0.513`, complete (polled 2026-12-02 03:44 UTC) |
| Forward-isomer kernel | `accelra/casmi26-forward-isomer-candidate` v2 | complete, but smoke-only: 12 processed molecules and 388 short rows; not submitted |
| P520 candidate | `accelra/casmi26-p520-candidate` v1 | metadata-only save; static audit passed, GPU run blocked by 30.75/30.00h quota until 2026-12-05 00:00 UTC |
| P518 candidate | `accelra/casmi26-p518-candidate` v1 package | ExtLib2-enabled private package; static audit pending GPU run after quota reset |
| V66AG parent rerank candidate | `accelra/casmi26-v66ag-parent-rerank` package | Public V66AG reproduction with held-out tail evidence; static audit complete, GPU run gated by quota and `>0.513` promotion threshold |
| V520 V66AG + overlay + ICE/GL candidate | Code submission ref `59482213`, kernel `accelra/casmi26-v520-v66ag-overlay-ice-gl-candidate` v1 | account-verified `0.520`, ties V525 baseline; retained, not promoted |
| V525 V66AG + ICE/GL V14 candidate | Code submission ref `59428796`, kernel `accelra/casmi26-v525-v66ag-icegl-v14-candidate` v1 | account-verified public `0.520`, complete; hidden artifact download returned 403, local commit output was smoke-only |
| Fork526 V66AG + stratified analog candidate | `accelra/casmi26-fork526-candidate` v1 from `listenj/casmi26-fork526`; ref `59503373` | account-verified `0.526`, not promoted; source title `0.575` is unverified |
| Fork531 neural rank-1 candidate | `accelra/casmi26-fork531-candidate` v1 from `listenj/casmi26-fork531`; ref `59506712` | account-verified `0.531`, promoted best account candidate |
| Iter17 reproduction candidate | `accelra/casmi26-0532-repro-iter17` v1 from `dankuomu/casmi26-iter17mh4mass`; ref `59728091` | account-verified `0.532`, rank `1,370`; promoted best account candidate |
| Twelve-model rank 2–25 candidate | `accelra/casmi26-twelve-model-r2-25-candidate` v1; ref `59856122` | account-verified `0.532`; ties baseline and is not promoted |
| Static hybrid fallback probe | `accelra/casmi26-twelve-hybrid-0532-fallback` v4; ref `59870126` | Kaggle rejected hidden format because static IDs do not match hidden rerun IDs; not promoted |
| Final account audit | Kaggle CLI audit on 2026-12-15: refs `59728091` and `59856122` both scored `0.532`; account rank `1,684`; deadline was 2026-12-14 23:59 UTC | best verified account result; current public `0.595` not reached |
| k537 public repro | `accelra/casmi26-k537-popularity-repro` v1 from `faaizhussain/casmi26-lb-0-537-popularity-guarded-rank-1-swap` | smoke run completed (12 molecules); post-deadline code submission rejected, so no account score |
| E1 multispectrum adjudication candidate | `accelra/casmi26-e1-adjudication-541` v1; code submission ref `59716466` | account-verified `0.456`, below baseline; not promoted |
| Three-engine synergy probe | `accelra/casmi26-three-engine-probe` v1; code submission ref `59727691` | account-verified `0.296`, below baseline; not promoted |
| GitHub PR and merge | Recent PRs include the Iter17 receipt, promotion, and terminal score evidence; verify workflow passed | complete |

## Next experiments

1. Use the verified `0.532` Iter17 code submission (ref `59728091`) as the current account baseline.
2. Promote the best verified candidate only if it improves `0.531`
   result; record score, rank, runtime, failure count, and output hash in `log/`.
3. Search for a reproducible candidate above `0.532`; preserve the current artifact as the rollback baseline.
4. Use TPU only for a rewritten XLA/JAX model path; it is not compatible with the current RDKit/PyTorch notebook.

# Enveda CASMI 2026

Reproducible research workspace for the [Enveda CASMI 2026 molecule
identification competition](https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra).

## What is here

- `kaggle/` — frozen public baselines and isolated Kaggle candidate packages.
- `module/` — small deterministic helpers used by local checks.
- `tests/` — unit tests for mass conversion, rank fusion, and submission shape.
- `evals/` — submission contract validator.
- `milestone/` — evidence-backed progress and next experiments.
- `research/` — provenance and public references.
- `log/` — runtime logs and score snapshots; large generated outputs stay out of
  Git.
- `module/legacy/` — the original V24 R2 P3 script, retained for comparison.

## Local verification

```powershell
python -m pytest -vv tests
python -m compileall -q module evals tests
```

## Kaggle workflow

The vendored Kaggle CLI is used so the workflow is reproducible on this machine:

```powershell
.\scripts\push_kaggle.ps1
.\scripts\check_kaggle.ps1
.\scripts\run_p520_after_quota.ps1
.\scripts\run_p518_after_quota.ps1
.\scripts\run_v520_after_quota.ps1
.\scripts\run_v525_after_quota.ps1
```

The post-quota runners use `KAGGLE_SAMPLE` when set; otherwise they fall back
to the checked-in contract fixture at `log/kaggle-output/sample_submission.csv`.
They also use the kernel URL and version returned by `kaggle kernels push`,
because Kaggle can normalize a metadata id into a different public slug.

`run_p520_after_quota.ps1` is intentionally gated: it validates the private
kernel package, checks quota, waits for a terminal kernel state, downloads only
`submission.csv`, and validates the 400×25 contract. It does not submit an
artifact automatically.

The P518 package is the ExtLib2-enabled branch of the same public pipeline family;
it is kept separate from P520 so each GPU run has an auditable configuration.

`v66ag-parent-rerank/` is a private package of the public V66AG reproduction.
Its post-quota runner is `run_v66ag_after_quota.ps1`; promotion is gated on a
validated full artifact scoring above the verified `0.513` account baseline.

`v520-v66ag-overlay-icegl/` is a separate package of the public V520 overlay
stack. Its post-quota runner is `run_v520_after_quota.ps1`; the public `0.520`
title score is not treated as an account result until the full artifact is
validated and submitted.

`v525-v66ag-icegl-v14/` is the newer public V525+ V66AG/ICEGL package. Its
post-quota runner is `run_v525_after_quota.ps1`; its public title score remains
unverified on the account.

The first private candidate (`accelra/casmi26-top1-candidate-v1` v2) scored
`0.488` at rank `2,159 / 6,408`. The verified parent-spectrum reproduction
later scored `0.512` (ref `59198715`). The overlay candidate ref `59213344`
scored `0.513`; V525 code submission ref `59428796` then improved the verified
account score to `0.520`. Linked analogues scored `0.509` and ICE+GL scored
`0.505`. The current public leaderboard top is `0.591`; top-1 is not yet
verified on this account. The Iter17 reproduction submission ref `59728091`
(source public `0.532`) completed at account score `0.532` and is now the
promoted best account candidate (rank `1,370`). The E1 ref `59716466`
completed at `0.456` and the three-engine ref `59727691` completed at `0.296`,
so neither passed the `0.531` promotion gate. The twelve-model rank 2–25
candidate ref `59856122` completed at `0.532`, tying the promoted baseline;
the static hybrid fallback ref `59870126` was rejected because its IDs did not
match the hidden rerun. The final account audit later moved to rank `1,684`;
the current public leaderboard top is `0.595`, while the verified account best
remains `0.532` (refs `59728091` and `59856122`). A public `0.537` notebook
was reproduced after the final deadline in smoke mode; its attempted code
submission was rejected and therefore is not an account score. Top-1 was not
reached. Receipts live under `log/status/`.

GitHub verification is enabled in `.github/workflows/verify.yml`; the recent
Kaggle evidence and promotion PRs are merged into `main`.

## Reproducibility rules

Do not commit Kaggle credentials, competition parquet files, checkpoints, or
generated submissions. Record every public score, kernel version, runtime,
failure count, and output hash in `log/` before promoting an experiment.

# Enveda CASMI 2026

Reproducible research workspace for the [Enveda CASMI 2026 molecule
identification competition](https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra).

## What is here

- `kaggle/` — frozen public 0.512 baseline, public 0.518+ virtual-tier
  candidate, and Kaggle metadata/scripts.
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
```

The first private candidate (`accelra/casmi26-top1-candidate-v1` v2) scored
`0.488` at rank `2,159 / 6,408`. Two public-kernel candidates are currently in
Kaggle's scoring queue: parent-spectrum ref `59198715` and ICE+GL ref
`59207535`. Their status receipts live under `log/status/`.

GitHub verification is enabled in `.github/workflows/verify.yml`; PRs #1–#12
were merged into `main`.

## Reproducibility rules

Do not commit Kaggle credentials, competition parquet files, checkpoints, or
generated submissions. Record every public score, kernel version, runtime,
failure count, and output hash in `log/` before promoting an experiment.

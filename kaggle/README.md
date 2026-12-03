# Kaggle packaging

`candidate_0_518_virtual_tier_consensus.ipynb` is the current candidate. It is
the public 0.518+ notebook with its original pinned dataset sources preserved
in `candidate_source_metadata.json`. The 0.512 notebook is kept as a frozen
comparison baseline.

The CLI is installed in the Codex vendored environment on this machine:

```powershell
$KagglePy = 'C:\Users\goddt\.codex\vendor\kaggle\kaggle-cli\.venv\Scripts\python.exe'
& $KagglePy -m kaggle kernels status accelra/casmi26-top1-candidate-v1
& $KagglePy -m kaggle kernels logs accelra/casmi26-top1-candidate-v1
& $KagglePy -m kaggle kernels output accelra/casmi26-top1-candidate-v1 -p .\log\kaggle-output
```

The source metadata includes public competition and model/dataset dependencies.
Keep `COMMIT_MODE='smoke'` for a first run; use a separate explicitly named
scoring version after the smoke log is healthy. Never place Kaggle tokens in
this repository.

The `v66ag-parent-rerank/` package is a separate private candidate. It preserves
the public V66AG reproduction and uses the same full-run switch as the source;
run it only through `scripts/run_v66ag_after_quota.ps1`, which refuses to start
without GPU quota and validates the downloaded 400-row artifact.

The `v520-v66ag-overlay-icegl/` package is the newer public V520 stack. It is
kept separate from the other candidates and runs only through
`scripts/run_v520_after_quota.ps1` after the weekly GPU quota refresh.

The `v525-v66ag-icegl-v14/` package is the separate V525+ public stack. Run it
only through `scripts/run_v525_after_quota.ps1` after the weekly GPU quota
refresh.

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

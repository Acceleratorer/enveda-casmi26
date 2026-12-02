# Evaluation loop

The competition metric is MRR@25 on tautomer-canonical InChIKey-14 identities.
The public notebooks contain the expensive Kaggle-only inference stages; local
evaluation here is deliberately limited to deterministic contract checks and
small utility tests.

```powershell
python -m pytest tests
python evals/validate_submission.py path\to\submission.csv path\to\sample_submission.csv
python evals/validate_kernel_metadata.py kaggle\p520-candidate
```

The kernel-package check is upload-side validation only. It checks metadata,
source declarations, privacy, and notebook shape; it does not execute a
Kaggle kernel or certify a competition score.

For a Kaggle execution, inspect the kernel log and copy the generated
`submission.csv` into a staging directory before validating it. The visible
kernel smoke run intentionally processes only 12 molecules, so it is a
plumbing check and must not be submitted as a full competition prediction.
Submit the code kernel version for the hidden rerun instead. Do not commit
competition data or generated submissions.

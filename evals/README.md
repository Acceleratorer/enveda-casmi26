# Evaluation loop

The competition metric is MRR@25 on tautomer-canonical InChIKey-14 identities.
The public notebooks contain the expensive Kaggle-only inference stages; local
evaluation here is deliberately limited to deterministic contract checks and
small utility tests.

```powershell
python -m pytest tests
python evals/validate_submission.py path\to\submission.csv path\to\sample_submission.csv
```

For a Kaggle execution, inspect the kernel log and copy the generated
`submission.csv` into a staging directory before validating it. Do not commit
competition data or generated submissions.

$ErrorActionPreference = 'Stop'
python -m pytest tests
if ($env:CASMI_SUBMISSION -and $env:CASMI_SAMPLE) {
    python evals/validate_submission.py $env:CASMI_SUBMISSION $env:CASMI_SAMPLE
}

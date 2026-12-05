$ErrorActionPreference = 'Stop'

$SamplePath = if ($env:KAGGLE_SAMPLE) {
    if (Test-Path -LiteralPath $env:KAGGLE_SAMPLE -PathType Container) {
        (Get-ChildItem -LiteralPath $env:KAGGLE_SAMPLE -Filter sample_submission.csv -File -Recurse | Select-Object -First 1).FullName
    } else { $env:KAGGLE_SAMPLE }
} else { Join-Path $PSScriptRoot '..\log\kaggle-output\sample_submission.csv' }
if (-not $SamplePath -or -not (Test-Path -LiteralPath $SamplePath -PathType Leaf)) { throw "Kaggle sample_submission.csv not found: $SamplePath" }

$KagglePy = 'C:\Users\goddt\.codex\vendor\kaggle\kaggle-cli\.venv\Scripts\python.exe'
$Package = Join-Path $PSScriptRoot '..\kaggle\v520-v66ag-overlay-icegl'
$Kernel = 'accelra/casmi26-v520-v66ag-overlay-icegl'
$Output = Join-Path $PSScriptRoot '..\log\kaggle-output\v520-v66ag-overlay-icegl'

python evals\validate_kernel_metadata.py $Package
$quota = & $KagglePy -m kaggle quota --format json | ConvertFrom-Json
$gpu = $quota | Where-Object resource -eq 'GPU'
if (-not $gpu -or [double]($gpu.remaining -replace 'h', '') -le 0) {
    throw "GPU quota unavailable; refreshAt=$($gpu.refreshAt)"
}

$push = (& $KagglePy -m kaggle kernels push -p $Package --accelerator NvidiaTeslaT4 2>&1 | Out-String)
Write-Output $push.Trim()
$kernelMatch = [regex]::Match($push, 'https://www\.kaggle\.com/code/([^/\s]+/[^/\s]+)')
if ($kernelMatch.Success) { $Kernel = $kernelMatch.Groups[1].Value }
$versionMatch = [regex]::Match($push, 'Kernel version (\d+)')
$KernelRef = if ($versionMatch.Success) { "$Kernel/$($versionMatch.Groups[1].Value)" } else { $Kernel }
$status = ''
for ($i = 0; $i -lt 108; $i++) {
    $status = (& $KagglePy -m kaggle kernels status $KernelRef 2>&1 | Out-String)
    Write-Output $status.Trim()
    if ($status -match 'COMPLETE|ERROR|CANCEL') { break }
    Start-Sleep -Seconds 300
}
if ($status -notmatch 'COMPLETE') { throw "V520 kernel did not complete: $status" }

New-Item -ItemType Directory -Force $Output | Out-Null
& $KagglePy -m kaggle kernels output $KernelRef -p $Output -q --file-pattern '^submission\.csv$'
$submission = Join-Path $Output 'submission.csv'
if (-not (Test-Path $submission)) { throw 'V520 did not produce submission.csv' }

python evals\validate_submission.py $submission $SamplePath
$hash = Get-FileHash $submission -Algorithm SHA256
$hash | ConvertTo-Json | Set-Content -Encoding utf8 (Join-Path $Output 'submission.sha256.json')
Write-Output $hash

$ErrorActionPreference = 'Stop'
$KagglePy = 'C:\Users\goddt\.codex\vendor\kaggle\kaggle-cli\.venv\Scripts\python.exe'
& $KagglePy -m kaggle kernels push -p (Join-Path $PSScriptRoot '..\kaggle')

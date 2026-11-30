$ErrorActionPreference = 'Stop'
$KagglePy = 'C:\Users\goddt\.codex\vendor\kaggle\kaggle-cli\.venv\Scripts\python.exe'
$Kernel = 'accelra/casmi26-top1-candidate-v1'
& $KagglePy -m kaggle kernels status $Kernel
& $KagglePy -m kaggle kernels logs $Kernel

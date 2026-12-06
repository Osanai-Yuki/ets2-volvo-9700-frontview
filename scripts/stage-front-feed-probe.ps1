$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$source = Join-Path $projectRoot 'experiments\stock-front-feed'
$package = Join-Path $projectRoot 'dist\v9700fv_screen_check.zip'
$testHome = Join-Path $projectRoot 'reference\runtime\screen-check'
$modFolder = Join-Path $testHome 'Euro Truck Simulator 2\mod'

New-Item -ItemType Directory -Force -Path $modFolder | Out-Null
Compress-Archive -LiteralPath (Join-Path $source 'manifest.sii'), (Join-Path $source 'def'), (Join-Path $source 'ui') -DestinationPath $package -Force
Copy-Item -LiteralPath $package -Destination $modFolder -Force
Write-Output "Diagnostic package: $package"
Write-Output ('Isolated ETS2 launch arguments: -nointro -noworkshop -homedir "{0}"' -f $testHome)

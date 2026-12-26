param([ValidateSet(6,30)][int]$Seconds=6)
$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
$exe=$null
$running=Get-Process blender -ErrorAction SilentlyContinue | Select-Object -First 1
if ($running -and $running.Path) { $exe=$running.Path }
if (!$exe) { $cmd=Get-Command blender.exe -ErrorAction SilentlyContinue; if($cmd){$exe=$cmd.Source} }
if (!$exe) {
  $roots=@("$env:ProgramFiles\Blender Foundation","$env:LOCALAPPDATA\Programs\Blender Foundation","H:\Blender","F:\Blender","D:\Blender")
  $exe=Get-ChildItem -LiteralPath ($roots | Where-Object {Test-Path -LiteralPath $_}) -Filter blender.exe -File -Recurse -ErrorAction SilentlyContinue | Sort-Object FullName -Descending | Select-Object -First 1 -ExpandProperty FullName
}
if (!$exe) { $exe=Read-Host 'Blender.exe wurde nicht gefunden. Vollstaendigen Pfad eingeben' }
if (!(Test-Path -LiteralPath $exe -PathType Leaf)) { throw 'Blender.exe nicht gefunden.' }
Write-Host "NOCTERRA V21 - $Seconds Sekunden | Full HD | 24 FPS | OptiX"
& $exe -b (Join-Path $PSScriptRoot 'NOCTERRA_V21_JUNGLE.blend') --python-exit-code 1 --python (Join-Path $PSScriptRoot 'render_gpu.py') -- $Seconds
if($LASTEXITCODE -ne 0){throw "Blender meldete Fehlercode $LASTEXITCODE"}
Write-Host "Fertig. Videos liegen im Unterordner ERGEBNISSE."

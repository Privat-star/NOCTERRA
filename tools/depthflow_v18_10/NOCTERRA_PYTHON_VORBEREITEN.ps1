$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$tools = Join-Path $root 'LOCAL_TOOLS'
New-Item -ItemType Directory -Force -Path $tools | Out-Null
$selected = Join-Path $tools 'python_path.txt'

function Test-Interpreter([string]$exe) {
    if (-not $exe -or -not (Test-Path -LiteralPath $exe -PathType Leaf)) { return $false }
    try {
        & $exe -c 'import sys, venv, ensurepip; assert (3,10) <= sys.version_info[:2] < (3,14)' 2>$null | Out-Null
        return ($LASTEXITCODE -eq 0)
    } catch { return $false }
}

$versions = @('3.12','3.11','3.13','3.10')
$found = $null
if (Get-Command py.exe -ErrorAction SilentlyContinue) {
    foreach ($v in $versions) {
        try {
            $candidate = (& py.exe "-$v" -c 'import sys;print(sys.executable)' 2>$null | Select-Object -Last 1).Trim()
            if (Test-Interpreter $candidate) { $found = $candidate; break }
        } catch { }
    }
}
if (-not $found) {
    $paths = @(
        (Join-Path $env:LOCALAPPDATA 'NOCTERRA\Python312\python.exe'),
        (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python312\python.exe'),
        (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python311\python.exe'),
        (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'),
        (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python310\python.exe'),
        (Join-Path $env:LOCALAPPDATA 'Comfy-Desktop\ComfyUI-Installs\ComfyUI\standalone-env\Scripts\python.exe')
    )
    $paths += @(Get-Command python.exe -All -ErrorAction SilentlyContinue | ForEach-Object { $_.Source } | Where-Object { $_ -notmatch 'WindowsApps' })
    foreach ($candidate in $paths) {
        if (Test-Interpreter $candidate) { $found = $candidate; break }
    }
}

if (-not $found) {
    Write-Host 'Keine passende Python-Installation gefunden.' -ForegroundColor Yellow
    Write-Host 'Lade den offiziellen Python-3.12.10-Installer von python.org herunter.'
    $url = 'https://www.python.org/ftp/python/3.12.10/python-3.12.10-amd64.exe'
    $sha = '67B5635E80EA51072B87941312D00EC8927C4DB9BA18938F7AD2D27B328B95FB'
    $downloadDir = Join-Path $env:LOCALAPPDATA 'NOCTERRA\Downloads'
    New-Item -ItemType Directory -Force -Path $downloadDir | Out-Null
    $download = Join-Path $downloadDir 'python-3.12.10-amd64.exe'
    $installTo = Join-Path $env:LOCALAPPDATA 'NOCTERRA\Python312'
    try {
        if (-not (Test-Path -LiteralPath $download)) {
            [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
            Invoke-WebRequest -Uri $url -OutFile $download -UseBasicParsing
        }
        $actual = (Get-FileHash -LiteralPath $download -Algorithm SHA256).Hash
        if ($actual -ne $sha) { throw "Installer SHA256 stimmt nicht: $actual" }
        Write-Host 'Offizieller Download anhand SHA256 bestaetigt.' -ForegroundColor Green
        Write-Host 'Installiere Python NUR fuer diesen Windows-Benutzer, ohne System-PATH zu aendern...'
        $arguments = '/quiet InstallAllUsers=0 Include_launcher=0 Include_pip=1 PrependPath=0 Include_test=0 TargetDir="' + $installTo + '"'
        $proc = Start-Process -FilePath $download -ArgumentList $arguments -Wait -PassThru
        if ($proc.ExitCode -notin @(0,3010)) { throw "Python-Installer ExitCode: $($proc.ExitCode)" }
        $candidate = Join-Path $installTo 'python.exe'
        if (-not (Test-Interpreter $candidate)) { throw 'Python wurde nicht erfolgreich eingerichtet.' }
        $found = $candidate
        Write-Host 'Python ist einsatzbereit.' -ForegroundColor Green
    } catch {
        Write-Host "FEHLER beim Python-Download oder der Installation: $_" -ForegroundColor Red
        exit 1
    }
}

[System.IO.File]::WriteAllText($selected,$found,[System.Text.Encoding]::Default)
Write-Host ('Python gefunden: ' + $found) -ForegroundColor Green
exit 0

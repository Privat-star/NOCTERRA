# NOCTERRA AMUSE Test 11, v1.0 - Windows PowerShell 5.1
# No network, no admin, no existing history/settings overwritten.
# Creates a new, visibly labelled restore template: not a rendered result.
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version 2
function Prop($obj, [string]$name) {
    if ($null -ne $obj) {
        $p = $obj.PSObject.Properties[$name]
        if ($null -ne $p) { return $p.Value }
    }
    return $null
}
function Put($obj, [string]$name, $value) {
    $obj | Add-Member -NotePropertyName $name -NotePropertyValue $value -Force
}
function Read-Json([string]$file) {
    return (Get-Content -LiteralPath $file -Raw -Encoding UTF8 | ConvertFrom-Json)
}
function Find-Amuse {
    $candidates = @()
    foreach ($root in @($env:ProgramFiles, ${env:ProgramFiles(x86)}, $env:LOCALAPPDATA)) {
        if ($root) {
            $candidates += (Join-Path $root 'Amuse\Amuse.exe')
            $candidates += (Join-Path $root 'Programs\Amuse\Amuse.exe')
            $candidates += (Join-Path $root 'TensorStack\Amuse\Amuse.exe')
        }
    }
    $roots = @([Environment]::GetFolderPath('Programs'), [Environment]::GetFolderPath('CommonPrograms'))
    try {
        $shell = New-Object -ComObject WScript.Shell
        foreach ($root in $roots) {
            if ($root -and (Test-Path -LiteralPath $root)) {
                foreach ($lnk in @(Get-ChildItem -LiteralPath $root -Filter '*Amuse*.lnk' -Recurse -File -ErrorAction SilentlyContinue)) {
                    $target = $shell.CreateShortcut($lnk.FullName).TargetPath
                    if ($target -and [IO.Path]::GetFileName($target) -ieq 'Amuse.exe') { $candidates += $target }
                }
            }
        }
    } catch { }
    foreach ($p in $candidates) {
        if ($p -and (Test-Path -LiteralPath $p -PathType Leaf)) { return $p }
    }
    return $null
}
try {
    Write-Host 'NOCTERRA | TEST 11 | AMUSE 4.3' -ForegroundColor Cyan
    Write-Host 'Der Starter erstellt nur eine neue Render-Vorlage. Kein Download, kein Renderstart.'
    foreach ($asset in @('STARTBILD_768x448.png','VORLAGE.mp4','VORLAGE.png','PROMPT.txt')) {
        if (!(Test-Path -LiteralPath (Join-Path $PSScriptRoot $asset) -PathType Leaf)) {
            throw "Datei fehlt: $asset. Bitte ZIP vollstaendig entpacken."
        }
    }
    $running = @(Get-Process -Name 'Amuse' -ErrorAction SilentlyContinue)
    $exe = $null
    if ($running.Count -gt 0) {
        try { $exe = $running[0].Path } catch { }
        Write-Host 'Bitte AMUSE normal beenden und laufende Renderjobs vorher abschliessen.' -ForegroundColor Yellow
        [void](Read-Host 'Wenn AMUSE geschlossen ist, Enter druecken')
        if (@(Get-Process -Name 'Amuse' -ErrorAction SilentlyContinue).Count -gt 0) {
            throw 'AMUSE laeuft noch. Es wird nichts geaendert. Bitte spaeter erneut starten.'
        }
    }
    if (!$exe -or !(Test-Path -LiteralPath $exe -PathType Leaf)) { $exe = Find-Amuse }
    if ($exe) {
        $ver = (Get-Item -LiteralPath $exe).VersionInfo.ProductVersion
        if ($ver -and $ver -notmatch '^4\.3\.0(?:\D|$)') {
            throw "AMUSE-Version $ver gefunden. Dieser Starter ist fuer 4.3.0 entwickelt. Bitte nicht erzwingen."
        }
    }
    $data = Join-Path $env:LOCALAPPDATA 'Amuse'
    $settingsFile = Join-Path $data 'Settings.json'
    if (!(Test-Path -LiteralPath $settingsFile -PathType Leaf) -and $exe) {
        $data = Split-Path -Parent $exe
        $settingsFile = Join-Path $data 'Settings.json'
    }
    if (!(Test-Path -LiteralPath $settingsFile -PathType Leaf)) {
        throw 'AMUSE Settings.json nicht gefunden. Bitte AMUSE 4.3.0 einmal normal starten und beenden.'
    }
    $settings = Read-Json $settingsFile
    $limit = Prop $settings 'HistoryItems'
    if ($null -ne $limit -and [int]$limit -le 0) { throw 'Der AMUSE-Verlauf ist deaktiviert. Keine Vorlage angelegt.' }
    $history = [string](Prop $settings 'DirectoryHistory')
    if (!$history -or !(Test-Path -LiteralPath $history -PathType Container)) { $history = Join-Path $data 'History' }
    if (!(Test-Path -LiteralPath $history -PathType Container)) { throw 'AMUSE-Verlauf nicht gefunden.' }
    $models = @(Prop $settings 'DiffusionModels')
    $prior = $null
    $model = $null
    # Keep model ID and sampler specifics from a real earlier local generation.
    foreach ($f in @(Get-ChildItem -LiteralPath $history -Filter 'GenerateVideo_*.json' -File | Sort-Object LastWriteTimeUtc -Descending)) {
        if ($f.BaseName -like '*_NOCTERRA_TEST11_*') { continue }
        try { $h = Read-Json $f.FullName } catch { continue }
        if ([int](Prop $h 'Version') -ne 3) { continue }
        if ([string](Prop $h 'Source') -notin @('ImageToVideo','201')) { continue }
        if ([string](Prop $h 'Model') -notmatch '(?i)LTX.*2[._ -]?5.*Distill') { continue }
        $opt = Prop $h 'Options'
        if (!$opt -or !(Prop $opt 'SamplerOptions')) { continue }
        $id = Prop (Prop $h 'Models') 'DiffusionModelId'
        $nm = [string](Prop $h 'Model')
        $matched = @($models | Where-Object { $_ -and ((($null -ne $id) -and ([string](Prop $_ 'Id') -eq [string]$id)) -or ([string](Prop $_ 'Name') -eq $nm)) -and [string](Prop $_ 'Name') -match '(?i)LTX.*2[._ -]?5.*Distill' })
        if ($matched.Count -ne 1) { continue }
        $m = $matched[0]
        if ([string](Prop $m 'Status') -notmatch '^(Installed)$') { continue }
        $quant = [string](Prop $m 'CurrentCheckpointType')
        if (!$quant) {
            $sets = @(Prop $m 'Checkpoints')
            if ($sets.Count -eq 1) { $quant = [string](Prop $sets[0] 'Type') }
        }
        if (!$quant -and $nm -match '(?i)Q8(?:_0)?') { $quant = 'Q8_0' }
        if ($quant -notmatch '(?i)^Q8(?:_0)?$') { continue }
        $prior = $h
        $model = $m
        break
    }
    if (!$prior) {
        throw 'Kein vorhandener LTX-2.5-Distilled-Q8 Image-to-Video-Verlauf mit installiertem Modell gefunden. Bitte Screenshot von Modell und Verlauf schicken. Nichts geaendert.'
    }
    $defaults = Prop $model 'DefaultOptions'
    $max = Prop $defaults 'MaxFrames'
    if ($max -and [int]$max -gt 0 -and [int]$max -lt 241) {
        throw "Das installierte Modell erlaubt laut Einstellungen maximal $max Frames ohne Chunking. Test 11 wird nicht erzwungen."
    }

    $stamp = (Get-Date -Format 'yyyyMMdd_HHmmss') + '_' + ([guid]::NewGuid().ToString('N').Substring(0,8))
    $key = 'NOCTERRA_TEST11_' + $stamp
    $base = Join-Path $history ('GenerateVideo_' + $key)
    # Copy exact sized start frame to permanent, dedicated per-job directory.
    $job = Join-Path (Join-Path $data 'NOCTERRA_Jobs') $key
    [void](New-Item -ItemType Directory -Path $job -Force)
    $start = Join-Path $job 'STARTBILD_768x448.png'
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'STARTBILD_768x448.png') -Destination $start
    $prompt = (Get-Content -LiteralPath (Join-Path $PSScriptRoot 'PROMPT.txt') -Raw -Encoding UTF8).Trim()
    $o = Prop $prior 'Options'
    foreach ($pair in @{
        Width=768; Height=448; Frames=241; FrameRate=24; Steps=8; GuidanceScale=1
        Seed=42871; Prompt=$prompt; Prompt2=$null; NegativePrompt=$null
        IsSource1Enabled=$true; IsSource2Enabled=$false; IsSource3Enabled=$false; IsSource4Enabled=$false
        IsFrameChunkEnabled=$false; LatentUpscale='None'; CacheMode='Disabled'; LoraOptions=@()
    }.GetEnumerator()) { Put $o $pair.Key $pair.Value }
    $sampler = Prop $o 'SamplerOptions'
    if ([string](Prop $sampler 'Sampler') -notin @('Euler','0')) {
        $alternatives = @(Prop $defaults 'Samplers' | Where-Object { $_ -and [string](Prop $_ 'Sampler') -in @('Euler','0') })
        if ($alternatives.Count -gt 0) { Put $o 'SamplerOptions' $alternatives[0] }
        else { throw 'Euler-Sampler konnte nicht sicher uebernommen werden.' }
    }
    # The media properties describe only the 1s labelled placeholder.
    # Generation settings are stored separately in Options, like native AMUSE history.
    foreach ($pair in @{
        Id=$key; Version=3; Source='ImageToVideo'; MediaType='Video'; Extension='mp4'
        Timestamp=(Get-Date).ToString('o'); LastAccess=(Get-Date).ToString('o')
        Width=640; Height=360; FrameRate=24; FrameCount=24; Duration='00:00:01'
        Model=[string](Prop $model 'Name'); Models=[pscustomobject]@{DiffusionModelId=[int](Prop $model 'Id'); LoraModelIds=@()}
        Inputs=@([pscustomobject]@{Slot='SourceImage1';MediaType='Image';Path=$start})
        LoraModels=@(); ControlNetModel=$null; ExtractModel=$null; ExtractorType=$null; ExtractOptions=$null
        UpscaleModel=$null; UpscaleOptions=$null
    }.GetEnumerator()) { Put $prior $pair.Key $pair.Value }
    $json = $prior | ConvertTo-Json -Depth 100
    # Create files in a unique location; write JSON last so there is never a partially registered item.
    $created = @()
    try {
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'VORLAGE.mp4') -Destination ($base + '.mp4')
        $created += ($base + '.mp4')
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'VORLAGE.png') -Destination ($base + '.png')
        $created += ($base + '.png')
        [IO.File]::WriteAllText(($base + '.tmp'), $json, (New-Object System.Text.UTF8Encoding($false)))
        $created += ($base + '.tmp')
        Move-Item -LiteralPath ($base + '.tmp') -Destination ($base + '.json')
    } catch {
        foreach ($p in $created) { if (Test-Path -LiteralPath $p) { Remove-Item -LiteralPath $p -Force } }
        throw
    }
    Write-Host ''
    Write-Host 'VORLAGE ERSTELLT' -ForegroundColor Green
    Write-Host "Modell: $(Prop $model 'Name') / Q8"
    Write-Host '768 x 448 | 241 Frames | 24 FPS | 8 Schritte | Guidance 1 | Seed 42871'
    Write-Host 'Sharpness/LoRA, Endbild, Chunking, Upscale und Cache aus.'
    Write-Host 'Speichermodus und GPU bleiben wie bei deiner Installation; vor Generieren kontrollieren.'
    Write-Host ''
    Write-Host '1. In AMUSE Video > Bild zu Video oeffnen.'
    Write-Host '2. Unten die gruene Vorlage TEST 11 auf den Einstellungsbereich ziehen (nicht auf das Bildfeld).'
    Write-Host '3. Bei Rueckfrage die Modelle uebernehmen, nicht nur Einstellungen.'
    Write-Host '4. Kontrollieren, dass die Werte uebernommen wurden, dann Generieren.'
    Write-Host 'Die 1s Vorlage ist KEIN gerendertes Ergebnis.' -ForegroundColor Yellow
    if ($exe) {
        try { Start-Process -FilePath $exe -WorkingDirectory (Split-Path -Parent $exe) }
        catch { Write-Host 'Bitte AMUSE normal aus dem Startmenue oeffnen.' -ForegroundColor Yellow }
    } else {
        Write-Host 'Bitte AMUSE normal aus dem Startmenue oeffnen.' -ForegroundColor Yellow
    }
    exit 0
} catch {
    Write-Host ''
    Write-Host ('STOPP: ' + $_.Exception.Message) -ForegroundColor Red
    exit 1
}

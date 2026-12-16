[CmdletBinding()]
param(
    [string]$JobPath = (Join-Path $PSScriptRoot '..\..\examples\smoke_job.json'),
    [string]$OutputBase = (Join-Path $env:USERPROFILE 'BlenderDirector\Runs'),
    [switch]$EnableProduction,
    [switch]$SkipVideo,
    [switch]$OverwriteMp4,
    [switch]$Fresh
)

$ErrorActionPreference = 'Stop'
$SkillRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$script:HostToolsLogPath = $null

function Resolve-LocalTool([string]$EnvName, [string]$CommandName, [string]$FallbackName) {
    $envPath = [Environment]::GetEnvironmentVariable($EnvName)
    if ($envPath -and (Test-Path -LiteralPath $envPath -PathType Leaf)) {
        return (Get-Item -LiteralPath $envPath).FullName
    }
    $command = Get-Command $CommandName -ErrorAction SilentlyContinue
    if (-not $command) { $command = Get-Command $FallbackName -ErrorAction SilentlyContinue }
    if ($command) { return $command.Source }
    return $null
}

function Invoke-HostPython([string]$Executable, [string[]]$Prefix, [string[]]$Arguments) {
    $Output = & $Executable @Prefix @Arguments 2>&1
    $ExitCode = $LASTEXITCODE
    foreach ($Line in $Output) {
        $Text = [string]$Line
        Write-Host $Text
        if ($script:HostToolsLogPath) { Add-Content -LiteralPath $script:HostToolsLogPath -Value $Text -Encoding UTF8 }
    }
    return [int]$ExitCode
}

$JobFullPath = (Resolve-Path -LiteralPath $JobPath).Path
$Job = Get-Content -LiteralPath $JobFullPath -Raw -Encoding UTF8 | ConvertFrom-Json
$OutputRelative = [string]$Job.output.root
if (-not $OutputRelative -or $OutputRelative.Length -gt 240 -or $OutputRelative -notmatch '^[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*$') {
    throw 'output.root must be a safe relative POSIX path using only letters, numbers, dot, underscore and hyphen.'
}
$ReservedNames = @('CON', 'PRN', 'AUX', 'NUL', 'COM1', 'COM2', 'COM3', 'COM4', 'COM5', 'COM6', 'COM7', 'COM8', 'COM9', 'LPT1', 'LPT2', 'LPT3', 'LPT4', 'LPT5', 'LPT6', 'LPT7', 'LPT8', 'LPT9')
foreach ($Segment in ($OutputRelative -split '/')) {
    $DeviceBase = ($Segment -split '\.')[0].ToUpperInvariant()
    if ($Segment -in @('', '.', '..') -or $Segment.EndsWith('.') -or $ReservedNames -contains $DeviceBase) {
        throw 'output.root contains an unsafe or Windows-reserved path segment.'
    }
}
if ($Job.profile -eq 'PRODUCTION' -and -not $EnableProduction) {
    throw 'PRODUCTION is disabled. Supply a local benchmark report, explicit approval, verified benchmark SHA-256, then pass -EnableProduction.'
}
if ($Job.profile -ne 'PRODUCTION' -and $EnableProduction) {
    throw '-EnableProduction is only valid for a PRODUCTION job.'
}

$OutputBaseFull = [IO.Path]::GetFullPath($OutputBase)
$RelativeRunPath = ([string]$Job.output.root).Replace('/', [IO.Path]::DirectorySeparatorChar)
$RunRoot = [IO.Path]::GetFullPath((Join-Path $OutputBaseFull $RelativeRunPath))
$RootPrefix = $OutputBaseFull
if (-not $RootPrefix.EndsWith([string][IO.Path]::DirectorySeparatorChar) -and -not $RootPrefix.EndsWith([string][IO.Path]::AltDirectorySeparatorChar)) {
    $RootPrefix += [IO.Path]::DirectorySeparatorChar
}
if (-not $RunRoot.StartsWith($RootPrefix, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Resolved run directory escapes OutputBase.'
}
New-Item -ItemType Directory -Force -Path (Join-Path $RunRoot 'logs') | Out-Null
$script:HostToolsLogPath = Join-Path $RunRoot 'logs\host-tools.log'
$BlenderLogPath = Join-Path $RunRoot 'logs\blender.log'

$BlenderPath = Resolve-LocalTool 'BLENDER_EXE' 'blender' 'blender.exe'
$FfmpegPath = Resolve-LocalTool 'FFMPEG_EXE' 'ffmpeg' 'ffmpeg.exe'
if (-not $BlenderPath) { throw 'Blender was not found. Install it yourself or set BLENDER_EXE; this launcher never installs software.' }

$PythonCommand = Get-Command 'py.exe' -ErrorAction SilentlyContinue
$PythonPrefix = @()
if ($PythonCommand) {
    $PythonExe = $PythonCommand.Source
    $PythonPrefix = @('-3')
} else {
    $PythonCommand = Get-Command 'python.exe' -ErrorAction SilentlyContinue
    if (-not $PythonCommand) { $PythonCommand = Get-Command 'python' -ErrorAction SilentlyContinue }
    if (-not $PythonCommand) { throw 'Host Python 3.9+ is required for validation/diagnostics; install it yourself. Nothing was downloaded.' }
    $PythonExe = $PythonCommand.Source
}
$VersionText = & $PythonExe @PythonPrefix -c 'import sys; print(sys.version_info.major * 100 + sys.version_info.minor)'
if ($LASTEXITCODE -ne 0 -or [int]$VersionText -lt 309) { throw 'Host Python 3.9+ is required.' }

$DiagnosticsPath = Join-Path $RunRoot 'logs\preflight.json'
$DiagScript = Join-Path $SkillRoot 'scripts\diagnose.py'
$DiagArgs = @($DiagScript, '--blender', $BlenderPath, '--require-blender', '--json-out', $DiagnosticsPath)
if ($FfmpegPath) { $DiagArgs += @('--ffmpeg', $FfmpegPath) }
$NeedsVideo = ($Job.output.mp4_preview -eq $true) -and (-not $SkipVideo)
if ($NeedsVideo) { $DiagArgs += @('--require-ffmpeg', '--require-libx264') }
$ExitCode = Invoke-HostPython $PythonExe $PythonPrefix $DiagArgs
if ($ExitCode -ne 0) { throw "Preflight failed with code $ExitCode. See $DiagnosticsPath" }

$Validator = Join-Path $SkillRoot 'scripts\validate_job.py'
$ValidateArgs = @($Validator, '--job', $JobFullPath)
if ($EnableProduction) { $ValidateArgs += '--allow-production' }
$ExitCode = Invoke-HostPython $PythonExe $PythonPrefix $ValidateArgs
if ($ExitCode -ne 0) { throw 'Job validation failed; Blender was not started.' }

$Builder = Join-Path $SkillRoot 'scripts\build_test_scene.py'
$BlenderArgs = @('--background', '--factory-startup', '--python-exit-code', '1', '--python', $Builder, '--', '--job', $JobFullPath, '--run-root', $RunRoot, '--diagnostics', $DiagnosticsPath)
if ($EnableProduction) { $BlenderArgs += '--allow-production' }
if ($Fresh) { $BlenderArgs += '--fresh' }
Write-Host "Blender: $BlenderPath"
Write-Host "Profile: $($Job.profile)"
Write-Host "Run directory: $RunRoot"
Write-Host 'Rendering is local, sequential, and resumable; interrupting leaves a manifest for the next run.'
& $BlenderPath @BlenderArgs 2>&1 | Tee-Object -FilePath $BlenderLogPath
$BlenderExitCode = $LASTEXITCODE
if ($BlenderExitCode -ne 0) { throw "Blender exited $BlenderExitCode. Inspect render_manifest.json and logs before resuming." }

$ManifestPath = Join-Path $RunRoot 'render_manifest.json'
$ManifestValidator = Join-Path $SkillRoot 'scripts\validate_manifest.py'
$ManifestArgs = @($ManifestValidator, '--job', $JobFullPath, '--manifest', $ManifestPath, '--run-root', $RunRoot)
if ($EnableProduction) { $ManifestArgs += '--allow-production' }
$ExitCode = Invoke-HostPython $PythonExe $PythonPrefix $ManifestArgs
if ($ExitCode -ne 0) { throw 'Frame manifest QA failed; MP4 assembly is blocked.' }

if ($NeedsVideo) {
    $Encoder = Join-Path $SkillRoot 'scripts\assemble_video.py'
    $EncodeArgs = @($Encoder, '--job', $JobFullPath, '--manifest', $ManifestPath, '--run-root', $RunRoot, '--ffmpeg', $FfmpegPath)
    if ($OverwriteMp4) { $EncodeArgs += '--overwrite' }
    if ($EnableProduction) { $EncodeArgs += '--allow-production' }
    $ExitCode = Invoke-HostPython $PythonExe $PythonPrefix $EncodeArgs
    if ($ExitCode -ne 0) { throw "MP4 assembly failed with code $ExitCode. Frames remain available for recovery." }
    $FinalManifestArgs = @($ManifestArgs) + @('--require-video')
    $ExitCode = Invoke-HostPython $PythonExe $PythonPrefix $FinalManifestArgs
    if ($ExitCode -ne 0) { throw 'Post-assembly manifest QA failed.' }
} elseif ($Job.output.mp4_preview -eq $true -and $SkipVideo) {
    Write-Warning 'MP4 assembly was skipped by request. The frame sequence remains the deliverable.'
}

Write-Host "DONE: $RunRoot"
Write-Host 'This reports script/manifest checks only. Inspect RGB frames and verify depth values/continuity before using downstream.'

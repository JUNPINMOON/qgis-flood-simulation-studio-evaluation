param(
    [string]$ChromePath = 'C:\Program Files\Google\Chrome\Application\chrome.exe',
    [switch]$AllowChromeWarningExit
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$source = Join-Path $root 'web\carousel.html'
$destinationDirectory = Join-Path $root 'outputs\pdf'
$destination = Join-Path $destinationDirectory 'qgis-flood-screening-synthetic-case-01-v4.pdf'

if (-not (Test-Path -LiteralPath $ChromePath)) {
    throw "Chrome was not found at: $ChromePath"
}
if (-not (Test-Path -LiteralPath $source)) {
    throw "Carousel source was not found at: $source"
}

New-Item -ItemType Directory -Force -Path $destinationDirectory | Out-Null
$sourceUrl = [System.Uri]::new((Resolve-Path -LiteralPath $source)).AbsoluteUri
$temporaryDestination = Join-Path $destinationDirectory ".carousel-v4-$PID.pdf"
& $ChromePath --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=$temporaryDestination $sourceUrl
$chromeExitCode = $LASTEXITCODE
$artifact = $null
for ($attempt = 0; $attempt -lt 80; $attempt++) {
    $artifact = Get-Item -LiteralPath $temporaryDestination -ErrorAction SilentlyContinue
    if ($null -ne $artifact -and $artifact.Length -gt 0) {
        break
    }
    Start-Sleep -Milliseconds 250
}
if ($null -eq $artifact -or $artifact.Length -le 0) {
    throw "Chrome did not create a fresh temporary PDF. Exit code: $chromeExitCode"
}
if ($chromeExitCode -ne 0 -and -not $AllowChromeWarningExit) {
    Remove-Item -LiteralPath $temporaryDestination -Force -ErrorAction SilentlyContinue
    throw "Chrome returned exit code $chromeExitCode. No PDF was published. Re-run only after diagnosing Chrome, or use -AllowChromeWarningExit and visually inspect the resulting PDF."
}
if ($chromeExitCode -ne 0) {
    Write-Warning "Chrome returned exit code $chromeExitCode. -AllowChromeWarningExit was supplied; visually inspect the resulting PDF before sharing it."
}
Move-Item -LiteralPath $temporaryDestination -Destination $destination -Force

Write-Output $destination

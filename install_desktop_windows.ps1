[CmdletBinding()]
param(
    [string]$ApiUrl = "http://127.0.0.1:8765",
    [string]$DataLakePath = ""
)

$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent $PSCommandPath
Set-Location -LiteralPath $RepoRoot

$VenvPath = Join-Path $RepoRoot ".venv-desktop"
$PythonExe = Join-Path $VenvPath "Scripts\python.exe"

if (-not (Test-Path -LiteralPath $PythonExe)) {
    $Launcher = Get-Command py -ErrorAction SilentlyContinue

    if (-not $Launcher) {
        throw "Python Launcher not found. Install Python 3.12 first."
    }

    & $Launcher.Source -3.12 -m venv $VenvPath

    if ($LASTEXITCODE -ne 0) {
        throw "Could not create the desktop virtual environment."
    }
}

& $PythonExe -m pip install --upgrade pip

if ($LASTEXITCODE -ne 0) {
    throw "Could not upgrade pip."
}

$Requirements = Join-Path $RepoRoot "apps\lionare_desktop\requirements.txt"
& $PythonExe -m pip install -r $Requirements

if ($LASTEXITCODE -ne 0) {
    throw "Desktop dependency installation failed."
}

$env:LIONARE_API_URL = $ApiUrl

if (-not [string]::IsNullOrWhiteSpace($DataLakePath)) {
    if (-not (Test-Path -LiteralPath $DataLakePath)) {
        throw "Data Lake path does not exist: $DataLakePath"
    }

    $env:LIONARE_DATA_LAKE = (Resolve-Path -LiteralPath $DataLakePath).Path
}

try {
    $null = Invoke-RestMethod `
        -Uri "$($ApiUrl.TrimEnd('/'))/api/health" `
        -TimeoutSec 3

    Write-Host "Lionare backend: CONNECTED" -ForegroundColor Green
}
catch {
    Write-Warning "Lionare backend is not running. Start the WSL API service separately."
}

& $PythonExe (Join-Path $RepoRoot "apps\lionare_desktop\main.py")

exit $LASTEXITCODE

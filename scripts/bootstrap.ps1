Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$pyCmd = $null
if (Get-Command py -ErrorAction SilentlyContinue) {
  $pyCmd = "py"
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
  $pyCmd = "python"
} else {
  throw "Python not found. Install Python 3.11+ and ensure 'python' or 'py' is available on PATH."
}

if (-not (Test-Path ".venv")) {
  & $pyCmd -m venv .venv
}

& .\.venv\Scripts\python.exe -m pip install -U pip
& .\.venv\Scripts\python.exe -m pip install -e ".[dev]"

if (-not (Test-Path ".env")) {
  Copy-Item ".env.example" ".env"
}

if (-not (Test-Path "config/capabilities.json")) {
  Copy-Item "config/capabilities.example.json" "config/capabilities.json"
}

Write-Host "OK. Next:"
Write-Host "  .\.venv\Scripts\Activate.ps1"
Write-Host "  pytest -q"

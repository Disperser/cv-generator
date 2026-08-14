$ErrorActionPreference = 'Stop'

Write-Host 'Setting up project with uv...' -ForegroundColor Cyan

uv sync
uv run playwright install chromium

Write-Host 'Done. Run scripts with: uv run python .github/scripts/<script>.py <input.md>' -ForegroundColor Green

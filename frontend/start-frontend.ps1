# Start Frontend Server Script

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "Starting Frontend Server" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

$PROJECT_ROOT = Split-Path -Parent $PSScriptRoot
Set-Location "$PROJECT_ROOT\frontend"

Write-Host "Starting Vite dev server..." -ForegroundColor Yellow
Write-Host "App will be available at: http://localhost:5173" -ForegroundColor Green
Write-Host ""
Write-Host "Press CTRL+C to stop the server" -ForegroundColor Yellow
Write-Host ""

npm run dev

# Enterprise Incident Management System - Installation Script
# Run this script to set up the entire project

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "Enterprise Incident Management System" -ForegroundColor Cyan
Write-Host "Automated Installation Script" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Store the project root
$PROJECT_ROOT = $PSScriptRoot

# Step 1: Check Prerequisites
Write-Host "Step 1: Checking prerequisites..." -ForegroundColor Yellow
Write-Host ""

# Check Python
Write-Host "Checking Python..." -ForegroundColor White
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found! Please install Python 3.10+" -ForegroundColor Red
    exit 1
}

# Check Node.js
Write-Host "Checking Node.js..." -ForegroundColor White
try {
    $nodeVersion = node --version 2>&1
    Write-Host "✓ Node.js $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Node.js not found! Please install Node.js 18+" -ForegroundColor Red
    exit 1
}

# Check npm
Write-Host "Checking npm..." -ForegroundColor White
try {
    $npmVersion = npm --version 2>&1
    Write-Host "✓ npm $npmVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ npm not found!" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Step 2: MySQL Database Setup
Write-Host "Step 2: MySQL Database Setup" -ForegroundColor Yellow
Write-Host ""
Write-Host "Please ensure MySQL is running with the following credentials:" -ForegroundColor White
Write-Host "  Host: localhost" -ForegroundColor Gray
Write-Host "  User: root" -ForegroundColor Gray
Write-Host "  Password: sql@123" -ForegroundColor Gray
Write-Host "  Database: incident_management" -ForegroundColor Gray
Write-Host ""

$createDB = Read-Host "Do you want to create the database now? (Y/N)"
if ($createDB -eq "Y" -or $createDB -eq "y") {
    Write-Host "Creating database..." -ForegroundColor White
    $sqlCommand = "CREATE DATABASE IF NOT EXISTS incident_management;"
    $null = echo $sqlCommand | mysql -u root -psql@123 2>&1
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Database created successfully!" -ForegroundColor Green
    } else {
        Write-Host "⚠ Could not create database. Please create it manually." -ForegroundColor Yellow
        Write-Host "  Run: CREATE DATABASE incident_management;" -ForegroundColor Gray
    }
} else {
    Write-Host "⚠ Please create the database manually before proceeding." -ForegroundColor Yellow
}

Write-Host ""

# Step 3: Backend Setup
Write-Host "Step 3: Installing Backend Dependencies..." -ForegroundColor Yellow
Write-Host ""

Set-Location "$PROJECT_ROOT\backend"
Write-Host "Installing Python packages..." -ForegroundColor White
pip install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Backend dependencies installed!" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to install backend dependencies" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Step 4: Frontend Setup
Write-Host "Step 4: Installing Frontend Dependencies..." -ForegroundColor Yellow
Write-Host ""

Set-Location "$PROJECT_ROOT\frontend"
Write-Host "Installing npm packages (this may take a few minutes)..." -ForegroundColor White
npm install

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Frontend dependencies installed!" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to install frontend dependencies" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Step 5: Final Summary
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "✓ Installation Complete!" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Start the Backend (in Terminal 1):" -ForegroundColor White
Write-Host "   cd $PROJECT_ROOT\backend\app" -ForegroundColor Gray
Write-Host "   uvicorn main:app --reload" -ForegroundColor Gray
Write-Host ""
Write-Host "2. Start the Frontend (in Terminal 2):" -ForegroundColor White
Write-Host "   cd $PROJECT_ROOT\frontend" -ForegroundColor Gray
Write-Host "   npm run dev" -ForegroundColor Gray
Write-Host ""
Write-Host "3. Open your browser:" -ForegroundColor White
Write-Host "   http://localhost:5173" -ForegroundColor Gray
Write-Host ""
Write-Host "Login Credentials:" -ForegroundColor Yellow
Write-Host "  Admin: admin@company.com / admin123" -ForegroundColor Gray
Write-Host "  User:  user@company.com / user123" -ForegroundColor Gray
Write-Host ""
Write-Host "For detailed instructions, see QUICKSTART.md" -ForegroundColor Cyan
Write-Host ""

# Return to project root
Set-Location $PROJECT_ROOT

Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

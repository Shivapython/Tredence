# Setup Script for AI Workflow Engine
# Run this script to start the application

Write-Host "AI Workflow Engine - Setup & Start" -ForegroundColor Cyan
Write-Host "====================================`n" -ForegroundColor Cyan

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
$pythonCommand = Get-Command python -ErrorAction SilentlyContinue

if (-not $pythonCommand) {
    Write-Host "Python is not installed or not in PATH!" -ForegroundColor Red
    Write-Host "`nPlease install Python 3.9+ from:" -ForegroundColor Yellow
    Write-Host "https://www.python.org/downloads/`n" -ForegroundColor Cyan
    Write-Host "Make sure to check 'Add Python to PATH' during installation!" -ForegroundColor Yellow
    exit 1
}

Write-Host "Python found: " -NoNewline -ForegroundColor Green
python --version

# Install dependencies
Write-Host "`nInstalling dependencies..." -ForegroundColor Yellow
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if ($LASTEXITCODE -ne 0) {
    Write-Host "`nFailed to install dependencies!" -ForegroundColor Red
    exit 1
}

Write-Host "`nDependencies installed successfully!" -ForegroundColor Green

# Start the application
Write-Host "`nStarting AI Workflow Engine..." -ForegroundColor Cyan
Write-Host "Access the application at: http://localhost:8000" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop the server`n" -ForegroundColor Yellow

python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

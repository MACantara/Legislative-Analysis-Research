# Legislative Research and Analysis Module - Quick Start Script
# This script helps you set up and run the application quickly

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "Legislative Research & Analysis Module" -ForegroundColor Cyan
Write-Host "Quick Setup and Launch Script" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment exists
if (-Not (Test-Path "venv")) {
    Write-Host "[1/5] Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
} else {
    Write-Host "[1/5] Virtual environment already exists" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "[2/5] Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Install dependencies
Write-Host "[3/5] Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet
Write-Host "✓ Dependencies installed" -ForegroundColor Green

# Check if .env exists
if (-Not (Test-Path ".env")) {
    Write-Host "[4/5] Creating .env file..." -ForegroundColor Yellow
    Copy-Item .env.example .env
    Write-Host "✓ .env file created" -ForegroundColor Green
    Write-Host ""
    Write-Host "⚠️  IMPORTANT: Please edit .env file and add your GOOGLE_API_KEY" -ForegroundColor Red
    Write-Host "   Get your API key from: https://makersuite.google.com/app/apikey" -ForegroundColor Yellow
    Write-Host ""
    
    $response = Read-Host "Do you want to continue without AI features? (y/n)"
    if ($response -ne "y") {
        Write-Host "Please add your Google API key to .env and run this script again." -ForegroundColor Yellow
        exit
    }
} else {
    Write-Host "[4/5] .env file already exists" -ForegroundColor Green
}

# Check if database exists, if not, offer to create demo data
if (-Not (Test-Path "legislative_research.db")) {
    Write-Host "[5/5] Database not found. Setting up..." -ForegroundColor Yellow
    Write-Host ""
    $createDemo = Read-Host "Do you want to create demo data? (y/n)"
    
    if ($createDemo -eq "y") {
        Write-Host "Creating database with demo data..." -ForegroundColor Yellow
        python init_demo_data.py
    } else {
        Write-Host "Database will be created on first run" -ForegroundColor Yellow
    }
} else {
    Write-Host "[5/5] Database already exists" -ForegroundColor Green
}

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting Flask application..." -ForegroundColor Yellow
Write-Host "Access the application at: http://localhost:5000" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Run the application
python app.py

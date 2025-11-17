# Simple run script - assumes setup is already complete
Write-Host "Starting Legislative Research & Analysis Module..." -ForegroundColor Cyan

# Activate virtual environment
& .\venv\Scripts\Activate.ps1

# Run the application
python app.py

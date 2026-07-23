# env-setup.ps1
# PowerShell equivalent of env-setup.sh
param(
    [switch]$UseConda
)

Set-StrictMode -Version Latest

Write-Host "==> Setting up Python environment for pgSql_StatApp (PowerShell)"

if ($UseConda) {
    if (-not (Get-Command conda -ErrorAction SilentlyContinue)) {
        Write-Error "Conda not found in PATH. Please install Anaconda/Miniconda or run without -UseConda."
        exit 1
    }
    $envName = "pgstat"
    Write-Host "Using conda environment '$envName'"
    # Create env if doesn't exist
    $envs = conda env list | ForEach-Object { $_ }
    if ($envs -match "^$envName\s") {
        Write-Host "Conda env '$envName' already exists. Activating..."
    } else {
        conda create -n $envName python=3.11 -y
    }
    conda activate $envName
} else {
    if (-not (Test-Path -Path .venv)) {
        Write-Host "Creating venv at .venv"
        python -m venv .venv
    } else {
        Write-Host "Reusing existing .venv"
    }
    Write-Host "Activating .venv"
    . .\.venv\Scripts\Activate.ps1
}

Write-Host "Upgrading pip..."
python -m pip install --upgrade pip

if (Test-Path -Path requirements.txt) {
    Write-Host "Installing requirements.txt..."
    pip install -r requirements.txt
} else {
    Write-Warning "requirements.txt not found. Skipping."
}

# Ensure pydantic-settings present
try {
    $py = @'
import importlib
import subprocess, sys
try:
    importlib.import_module('pydantic_settings')
    print('pydantic-settings already installed')
except Exception:
    print('Installing pydantic-settings==2.1.0')
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pydantic-settings==2.1.0'])
'@
    python -c $py
} catch {
    Write-Error "Failed to ensure pydantic-settings: $_"
    exit 1
}

Write-Host "Environment setup complete."
Write-Host "Next steps: ensure PostgreSQL is running, then run:`n    python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

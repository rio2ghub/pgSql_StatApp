#!/usr/bin/env bash
set -euo pipefail

# env-setup.sh
# Usage:
#  - Default: creates a Python venv in `.venv`, activates it and installs requirements
#      ./env-setup.sh
#  - Use Conda instead by exporting USE_CONDA=1 first:
#      USE_CONDA=1 ./env-setup.sh
# Notes:
#  - On Windows PowerShell you can run the PowerShell snippet in the README or use `env-setup.ps1`.

echo "==> Setting up Python environment for pgSql_StatApp"

if [ "${USE_CONDA:-0}" = "1" ]; then
  if ! command -v conda >/dev/null 2>&1; then
    echo "Conda not found in PATH. Please install Anaconda/Miniconda or unset USE_CONDA." >&2
    exit 1
  fi

  ENV_NAME="pgstat"
  echo "Using conda: creating/activating environment '$ENV_NAME'..."
  # Create if it doesn't exist
  if conda info --envs | awk '{print $1}' | grep -qx "$ENV_NAME"; then
    echo "Conda env '$ENV_NAME' already exists. Activating..."
  else
    conda create -n "$ENV_NAME" python=3.11 -y
  fi
  # Activate
  # shellcheck disable=SC1091
  eval "$(conda shell.bash hook)"
  conda activate "$ENV_NAME"
else
  # Use venv
  if [ ! -d ".venv" ]; then
    echo "Creating venv at .venv (Python=$(python --version 2>&1))"
    python -m venv .venv
  else
    echo "Reusing existing .venv"
  fi
  # shellcheck disable=SC1091
  source .venv/bin/activate
fi

echo "Upgrading pip..."
python -m pip install --upgrade pip

if [ -f requirements.txt ]; then
  echo "Installing requirements.txt..."
  pip install -r requirements.txt
else
  echo "requirements.txt not found in project root. Skipping." >&2
fi

# Ensure pydantic-settings is present (common missing dependency)
python -c "import importlib,sys
try:
    importlib.import_module('pydantic_settings')
    print('pydantic-settings already installed')
except Exception:
    print('Installing pydantic-settings==2.1.0')
    import subprocess
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pydantic-settings==2.1.0'])
"

echo
echo "Environment setup complete."

echo "Next steps:"
echo "  - Ensure PostgreSQL is running and the database exists (footballstat_db by default)."
echo "    Example (if you have psql/createdb):"
echo "      createdb -U postgres footballstat_db || psql -U postgres -c \"CREATE DATABASE footballstat_db;\""
echo "  - Edit the .env file if you need to override credentials (we updated .env in the repo)."
echo "  - Start the server:"
echo "      python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

echo
echo "Windows PowerShell equivalent (run in PowerShell):"
echo "  python -m venv .venv"
echo "  .\.venv\Scripts\Activate.ps1"
echo "  pip install -r requirements.txt"
echo "  pip install pydantic-settings==2.1.0"
echo "  python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

exit 0

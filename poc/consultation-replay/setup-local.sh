#!/bin/bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"
if [ "$(uname -m)" != "arm64" ] || [ "$(uname -s)" != "Darwin" ]; then
  echo 'Este motor local está preparado para Mac Apple Silicon.' >&2
  exit 1
fi
if [ ! -x .venv/bin/python ]; then
  POC_PYTHON_BIN="${POC_PYTHON_BIN:-python3}"
  "$POC_PYTHON_BIN" -m venv .venv
fi
.venv/bin/python -m pip install -r requirements-local.txt
.venv/bin/python setup_speaker_models.py
.venv/bin/python setup_local_models.py
printf '\nModelos preparados. Inicie com ./start-local.sh\n'

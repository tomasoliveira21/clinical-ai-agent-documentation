#!/bin/bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"
if [ ! -x .venv/bin/python ]; then
  echo 'Execute primeiro ./setup-local.sh' >&2
  exit 1
fi
.venv/bin/python -B -c "from local_models import status; s=status(); print(s['detail']); raise SystemExit(0 if s['ready'] else 1)"
exec .venv/bin/python -B server.py "$@"

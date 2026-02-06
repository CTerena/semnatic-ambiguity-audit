#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi

source .venv/bin/activate
PIP_USER=0 python3 -m pip install --no-user -r requirements.txt

exec streamlit run app.py "$@"

#!/usr/bin/env bash
# BMS Smart Home — start script for Linux / Raspberry Pi.
# Creates a virtualenv on first run, installs deps, then launches the server.
set -e
cd "$(dirname "$0")"

# (Re)create the venv if missing or if a foreign (e.g. Windows) venv was copied in.
if [ ! -x .venv/bin/python ]; then
  echo "[BMS] Creating virtual environment..."
  rm -rf .venv
  python3 -m venv .venv
  ./.venv/bin/pip install --upgrade pip
  ./.venv/bin/pip install -r requirements.txt
fi

exec ./.venv/bin/python server.py

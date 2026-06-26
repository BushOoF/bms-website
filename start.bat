@echo off
REM BMS Smart Home - start script for Windows (local testing).
cd /d "%~dp0"

if not exist .venv (
  echo [BMS] Creating virtual environment...
  py -m venv .venv
  .venv\Scripts\python -m pip install --upgrade pip
  .venv\Scripts\python -m pip install -r requirements.txt
)

.venv\Scripts\python server.py
pause

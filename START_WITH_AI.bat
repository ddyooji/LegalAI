@echo off
chcp 65001 >nul
cd /d "%~dp0"
where python >nul 2>nul && (set PY=python) || (set PY=py)
if not exist .env (
  echo Copy .env.example to .env and configure your AI provider first.
  pause
  exit /b 1
)
%PY% -m scripts.check_llm
start "" http://127.0.0.1:8000
%PY% run_lite.py
pause

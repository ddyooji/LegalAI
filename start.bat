@echo off
chcp 65001 >nul
cd /d "%~dp0"
where python >nul 2>nul && (set PY=python) || (set PY=py)
echo Starting Legal AI RK... Do not close this window.
start "" http://127.0.0.1:8000
%PY% run_lite.py
pause

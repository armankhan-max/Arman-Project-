@echo off
rem Windows: double-click this file
cd /d "%~dp0"
if not exist .venv py -3 -m venv .venv || python -m venv .venv
.venv\Scripts\python -m pip install -q -U -r requirements.txt
set "PATH=%CD%\.venv\Scripts;%PATH%"
start "" /b cmd /c "timeout /t 4 >nul & start http://localhost:8000"
.venv\Scripts\python app.py
pause

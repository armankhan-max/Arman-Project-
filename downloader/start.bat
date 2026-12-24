@echo off
title Video Downloader
cd /d "%~dp0"
if not exist start.py goto notextracted

set "PY="
py -3 -c "import venv" >nul 2>nul
if not errorlevel 1 set "PY=py -3"
if defined PY goto run
python -c "import venv" >nul 2>nul
if not errorlevel 1 set "PY=python"
if defined PY goto run

echo.
echo   Python is not installed on this computer.
echo   A download page will open now. Install Python and tick "Add python.exe to PATH".
echo   Then double-click start.bat again.
echo.
start "" https://www.python.org/downloads/
pause
exit /b 1

:run
%PY% start.py
echo.
echo   The downloader has stopped. If there is an error above, take a screenshot of it.
pause
exit /b

:notextracted
echo.
echo   Right-click the ZIP file, choose "Extract All", then open start.bat from the new folder.
echo.
pause
exit /b 1

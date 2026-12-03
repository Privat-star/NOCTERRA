@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
title NOCTERRA V18.10 - DepthFlow Camera Stability

echo.
echo ============================================================
echo    NOCTERRA V18.10 - SOFT CINEMATIC CAMERA TEST
 echo    5 seconds / 16 FPS / Stable geometric camera path
 echo    Separate installation: does NOT modify ComfyUI
 echo ============================================================
echo.

set "PYCMD="
py -3.12 -c "import sys" >nul 2>&1 && set "PYCMD=py -3.12"
if not defined PYCMD py -3.11 -c "import sys" >nul 2>&1 && set "PYCMD=py -3.11"
if not defined PYCMD py -3.13 -c "import sys" >nul 2>&1 && set "PYCMD=py -3.13"
if not defined PYCMD py -3.10 -c "import sys" >nul 2>&1 && set "PYCMD=py -3.10"
if not defined PYCMD (
    python -c "import sys; assert (3,10) <= sys.version_info[:2] < (3,14)" >nul 2>&1 && set "PYCMD=python"
)
if not defined PYCMD (
    if exist "%LOCALAPPDATA%\Comfy-Desktop\ComfyUI-Installs\ComfyUI\standalone-env\Scripts\python.exe" (
        set "PYCMD=%LOCALAPPDATA%\Comfy-Desktop\ComfyUI-Installs\ComfyUI\standalone-env\Scripts\python.exe"
        set "FROM_COMFY=1"
    )
)
if not defined PYCMD (
    echo ERROR: Kein passendes Python 3.10-3.13 gefunden.
    echo Bitte Python 3.12 von python.org installieren.
    pause
    exit /b 1
)

if defined FROM_COMFY (
    "%PYCMD%" "%~dp0NOCTERRA_SETUP_UND_START.py"
) else (
    call %PYCMD% "%~dp0NOCTERRA_SETUP_UND_START.py"
)
if errorlevel 1 (
    echo.
    echo FEHLER: Siehe LOGS\depthflow_start.log fuer Details.
    pause
    exit /b 1
)

echo.
echo NOCTERRA V18.10: Der lokale 5-Sekunden-Test ist abgeschlossen.
echo Ein MP4 wurde erzeugt. Bitte auf Farb- und Kamerastabilitaet pruefen.
pause
endlocal

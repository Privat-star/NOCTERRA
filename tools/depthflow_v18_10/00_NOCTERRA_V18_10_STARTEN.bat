@echo off
setlocal
cd /d "%~dp0"
title NOCTERRA V18.10.1 - DepthFlow FIX

echo.
echo ============================================================
echo   NOCTERRA V18.10.1 - INSTALLATION UND VIDEO-START
echo   5 Sekunden / 16 FPS / konstante Kamerafahrt
 echo   ComfyUI wird NICHT veraendert.
echo ============================================================
echo.
echo [1/3] Python pruefen; bei Bedarf lokal installieren...

powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0NOCTERRA_PYTHON_VORBEREITEN.ps1"
if errorlevel 1 goto failed

if not exist "%~dp0LOCAL_TOOLS\python_path.txt" goto failed
set /p "NOCTERRA_PYTHON="<"%~dp0LOCAL_TOOLS\python_path.txt"
if not exist "%NOCTERRA_PYTHON%" goto failed

echo [2/3] DepthFlow vorbereiten (beim ersten Mal Internet erforderlich)...
"%NOCTERRA_PYTHON%" "%~dp0NOCTERRA_SETUP_UND_START.py"
if errorlevel 1 goto failed

echo.
echo [3/3] ERFOLG! 5-Sekunden-MP4 wurde gespeichert.
echo.
pause
exit /b 0

:failed
echo.
echo FEHLER. Bitte das vollstaendige Fenster oder LOGS\depthflow_start.log schicken.
echo Es wurde NICHTS an ComfyUI geaendert.
echo.
pause
exit /b 1

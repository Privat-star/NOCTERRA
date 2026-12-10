@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
title NOCTERRA V12 - 2K EIN KLICK / 20M VISUELL / WASSER
if exist "I:\ComfyUI\ComfyUI\.venv\Scripts\python.exe" (
  "I:\ComfyUI\ComfyUI\.venv\Scripts\python.exe" "%~dp0nocterra_v12_oneclick.py"
) else (
  py -3 "%~dp0nocterra_v12_oneclick.py"
)
echo.
echo Ergebnisse in ERGEBNISSE - Logs in logs
pause

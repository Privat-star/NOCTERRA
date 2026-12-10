@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
title NOCTERRA V13 - PFAD LINKS WASSER WIND - 1536x864
if exist "I:\ComfyUI\ComfyUI\.venv\Scripts\python.exe" (
  "I:\ComfyUI\ComfyUI\.venv\Scripts\python.exe" "%~dp0nocterra_v13_oneclick.py"
) else (
  py -3 "%~dp0nocterra_v13_oneclick.py"
)
echo.
echo Ergebnisse in ERGEBNISSE. Protokolle in logs.
pause

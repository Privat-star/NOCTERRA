@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
title NOCTERRA TEST05 V2 - 4K SOURCE + 1536x864 RENDER
if exist "I:\ComfyUI\ComfyUI\.venv\Scripts\python.exe" (
  "I:\ComfyUI\ComfyUI\.venv\Scripts\python.exe" "%~dp0nocterra_test05_v2.py"
) else (
  py -3 "%~dp0nocterra_test05_v2.py"
)
echo.
echo NOCTERRA Test05 V2 - Protokolle unter logs, Ergebnisse unter ERGEBNISSE.
pause

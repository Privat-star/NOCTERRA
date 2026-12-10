@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
title NOCTERRA PIKA Test04 Qualitaet 1024x576
where py >nul 2>nul
if not errorlevel 1 (
  py -3 "%~dp0nocterra_test04.py"
) else (
  if exist "I:\ComfyUI\ComfyUI\.venv\Scripts\python.exe" (
    "I:\ComfyUI\ComfyUI\.venv\Scripts\python.exe" "%~dp0nocterra_test04.py"
  ) else (
    python "%~dp0nocterra_test04.py"
  )
)
echo.
echo Ergebnisse im Ordner ERGEBNISSE; Log im Ordner logs
pause

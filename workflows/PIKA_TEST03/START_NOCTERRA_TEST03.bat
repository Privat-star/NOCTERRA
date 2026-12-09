@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
title NOCTERRA PIKA FL2VA TEST03 - EIN KLICK
where py >nul 2>nul
if not errorlevel 1 (
  py -3 "%~dp0nocterra_test03.py"
) else (
  where python >nul 2>nul
  if not errorlevel 1 (
    python "%~dp0nocterra_test03.py"
  ) else (
    if exist "C:\Users\priva\AppData\Local\Comfy-Desktop\ComfyUI-Installs\ComfyUI\ComfyUI\.venv\Scripts\python.exe" (
      "C:\Users\priva\AppData\Local\Comfy-Desktop\ComfyUI-Installs\ComfyUI\ComfyUI\.venv\Scripts\python.exe" "%~dp0nocterra_test03.py"
    ) else (
      echo FEHLER: Python 3 wurde nicht gefunden. Bitte den ComfyUI-Python-Pfad pruefen.
    )
  )
)
echo.
echo Vorgang beendet. Protokoll liegt im Ordner logs.
pause

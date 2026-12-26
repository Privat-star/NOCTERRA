@echo off
setlocal
cd /d "%~dp0"
set "BLENDER=H:\NOCTERRA\Blender\blender.exe"
if not exist "%BLENDER%" (
  powershell.exe -NoProfile -File "%~dp0Render-NOCTERRA.ps1" -Seconds 30
  pause
  exit /b
)
echo NOCTERRA V21 - 30 Sekunden - Full HD - 24 FPS - OptiX
"%BLENDER%" -b "%~dp0NOCTERRA_V21_JUNGLE.blend" --python-exit-code 1 --python "%~dp0render_gpu.py" -- 30
if errorlevel 1 (
  echo Renderfehler. Bitte Screenshot von diesem Fenster senden.
) else (
  echo Fertig. MP4 liegt im Unterordner ERGEBNISSE.
)
pause

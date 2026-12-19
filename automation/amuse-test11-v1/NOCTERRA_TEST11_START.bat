@echo off
setlocal
cd /d "%~dp0"
title NOCTERRA - AMUSE Test 11
powershell.exe -NoLogo -NoProfile -STA -ExecutionPolicy Bypass -File "%~dp0Prepare-Test11.ps1"
set "RC=%ERRORLEVEL%"
echo.
if not "%RC%"=="0" echo Der Starter wurde angehalten. Bitte die Meldung fotografieren.
pause
exit /b %RC%

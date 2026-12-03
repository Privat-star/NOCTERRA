# NOCTERRA V18.10.1 — Windows Start Fix

**Date:** 2026-12-03. **Status:** Startup package recreated and statically tested; no real user Windows installation / GPU render yet verified.

## Failure reported by the user
1. The original `00_NOCTERRA_V18_10_STARTEN.bat` started with UTF-8 BOM bytes, which a Windows cmd interpreter in this environment treated as literal `´╗┐` before `@echo off`, generating a command-not-found error.
2. Neither `py -3.12`, `py -3.11`, `py -3.13`, `py -3.10`, `python`, nor the previously assumed ComfyUI Desktop Python path resolved to a usable Python executable. The starter therefore aborted before installing DepthFlow. There is **no evidence that DepthFlow ran or rendered**.

## Implemented corrective actions
- Replaced BAT with **plain ASCII + Windows CRLF**, no BOM.
- Added a PowerShell helper `NOCTERRA_PYTHON_VORBEREITEN.ps1` to discover existing supported Python 3.10–3.13 installations; otherwise downloads **official CPython 3.12.10 x64** from `https://www.python.org/ftp/python/3.12.10/python-3.12.10-amd64.exe`.
- Verifies downloaded installer against trusted SHA256 `67B5635E80EA51072B87941312D00EC8927C4DB9BA18938F7AD2D27B328B95FB` **before** running the silent per-user installer. Does not request global PATH modification or admin installation.
- Keeps Python installer download under `%LOCALAPPDATA%\NOCTERRA\Downloads`; Python executable under `%LOCALAPPDATA%\NOCTERRA\Python312`.
- Moves the *much larger* installed DepthFlow Python environment to `%LOCALAPPDATA%\NOCTERRA\V18_10_DEPTHFLOW\venv` rather than the extracted project directory, avoiding potentially multi-GB Nextcloud synchronization.
- The existing ComfyUI model weights, plugins and environment are not modified; the rendered video is still saved in the user's configured local Nextcloud output folder.
- Error output remains visible and the launcher's `LOGS\depthflow_start.log` records Python package installation and render phases.
- The prior V18.10 package is preserved as a baseline but **should not be used** after this fix.

## Validated
- Python launcher files successfully compiled.
- BAT header is exactly `@echo off\r\n` and contains no UTF-8 BOM.
- ZIP CRC check passed.
- Original user-provided high-resolution NOCTERRA keyframe preserved.
- First-run Windows Python/DepthFlow network installer **not** executed or tested in this container; external dependencies / Windows graphics driver may still produce a new error, which should be diagnosed from the full log.

**Download artifact:** `NOCTERRA_V18_10_1_AUTOFIX.zip`, SHA256 `9069d261e2f742d561ef5534507ce308b26c0c356c63a0dbc402a770356bada8`.

## Sources
- [Python.org 3.12.10 Windows 64-bit installer](https://www.python.org/ftp/python/3.12.10/)
- [Python 3.12.10 validated installer checksum](https://community.chocolatey.org/packages/python312/3.12.10)
- [DepthFlow v1.0.1 package and supported Python versions](https://pypi.org/project/depthflow/1.0.1/)
- [DepthFlow API examples](https://depth.tremeschin.com/docs/exporting/)

# NOCTERRA V18.10 — DepthFlow stability pilot

This repository directory contains **source code** for the separate one-click pilot. For the actual user-ready Windows ZIP, use **V18.10.1 AUTOFIX** rather than the original V18.10 archive. The corrected starter installs Python 3.12 if required. See the [startup fix report](../../test-results/2026-12-03-NOCTERRA_V18_10_1_AUTOSTART_FIX.md). The ZIP also includes the copyrighted NOCTERRA keyframe under `BILDER/NOCTERRA_JUNGLE_START.png` (the media is **not** published in this repository).

## Purpose

Replace repeated SVI FLF clip generation with a deterministic five-second **2.5D parallax** rendering experiment. Camera offset is linear, fixed projection parameters and fixed zoom; it is **not a true 3D flying camera**.

## How to run

Extract the entire ZIP. Double-click `00_NOCTERRA_V18_10_STARTEN.bat`. The BAT selects Python 3.10–3.13, launches `NOCTERRA_SETUP_UND_START.py`, which creates a dedicated virtualenv **outside the Nextcloud sync root** at `%LOCALAPPDATA%\\NOCTERRA\\V18_10_DEPTHFLOW\\venv`, pins `depthflow==1.0.1`, installs an FFmpeg helper, and calls `NOCTERRA_DEPTHFLOW_RENDER.py`.

The first run downloads third-party Python packages and potentially depth-estimator models; plan disk space and network access. The existing ComfyUI Python/weights are untouched. Output is written to the local Nextcloud-synchronized `Nocterra/NOCTERRA/V18_10_DEPTHFLOW` directory if it exists.

## Output

- One MP4, 880 × 1568, 16 FPS, five seconds.
- Static image geometry with small, smooth parallax movement; foliage, water and aliens are not independently animated.
- No Wan/SVI FLF hard-locking, no independent temporal re-generation.

## Validation / limitations

The Python syntax and camera offset's linearity have been checked with a mock class; the ZIP archive CRC was verified. **A real Windows 11 / RTX 4090 render has not yet been validated.** If the first run fails, share `LOGS/depthflow_start.log`. Third-party dependency / model download compatibility cannot be guaranteed. No paid credits are used.

## Sources

- [DepthFlow](https://github.com/BrokenSource/DepthFlow) (AGPL-3.0)
- [DepthFlow installation](https://depth.tremeschin.com/get/pypi/)
- [Camera controls](https://depth.tremeschin.com/docs/camera/)
- [Python export API](https://depth.tremeschin.com/docs/exporting/)

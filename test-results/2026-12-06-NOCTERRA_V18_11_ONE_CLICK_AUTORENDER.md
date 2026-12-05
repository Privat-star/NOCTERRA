# NOCTERRA V18.11 — One-Click Automated Overnight Render

**Date:** December 6, 2026  
**Delivery:** `NOCTERRA_V18_11_AUTOMATISCH_EIN_KLICK.zip` (downloadable ChatGPT artifact, **not uploaded to GitHub or directly to the user's Nextcloud**).  
**SHA-256:** `ff36398659aa6d1af93093c6e1e816e92a698412a121bd4454f50c5f5e3e0aa9`  
**ZIP size:** 2,993,789 bytes; CRC verification passed.

## Why this change

The user reasonably rejected the prior V18.11 manual instructions that required loading three JSON workflows, pressing Run three times, and subsequently copying the outputs. The new package reduces the Windows-side operator action to **extract ZIP, double-click one BAT**. This implementation uses only the existing installed ComfyUI Desktop Python runtime and standard Python libraries, without additional pip or third-party installation.

## Package files

- `00_ALLES_AUTOMATISCH_STARTEN.bat`: ASCII / no BOM, launches the existing ComfyUI Desktop Python environment, calls the orchestrator and displays a live console.
- `NOCTERRA_AUTORENDER.py`: Python stdlib orchestration code (~25 KB), also installed in the ZIP. Production source **not yet separately uploaded as GitHub editable file**.
- `NOCTERRA_V1811_START.png`: 2,983,760-byte start image preserved from the previous V18.11 ZIP.
- `ANLEITUNG.txt`: concise German directions and recovery.

## Automated behavior

1. Reuse Python at `%LOCALAPPDATA%\Comfy-Desktop\ComfyUI-Installs\ComfyUI\standalone-env\Scripts\python.exe`, known from previously shared ComfyUI logs; fallback to other local Python installs.
2. Locate ComfyUI model directories, prioritizing `%LOCALAPPDATA%\Comfy-Desktop\ComfyUI-Shared\models` (actual prior model path).
3. Confirm existing Wan text encoder `umt5_xxl_fp8_e4m3fn_scaled.safetensors` and VAE `wan_2.1_vae.safetensors`.
4. Check for separate required **Wan2.2 14B Fun Camera** FP8 high- and low-noise weights; if missing, obtain them from official Comfy-Org Hugging Face model URLs. Resume interrupted downloads via Range, write temporary `.part` files, validate safe-tensors headers and approximate expected model size before atomic activation. Check disk free beforehand.
5. Connect to the local ComfyUI HTTP REST API (ports 8188/8189/8000/8190/7860) or attempt to launch installed Desktop app using conventional program/Start Menu paths. Explicit `NOCTERRA_COMFY_URL` override is supported.
6. Verify required built-in node types and enumerated checkpoint names through `GET /object_info`; refuse to queue incompatible versions/models.
7. Upload the start image to `POST /upload/image` directly; no manual image node selection.
8. Build the equivalent active official Wan2.2 Fun Camera 20-step quality graph as API-format prompts, avoiding inactive optional Lightning branch and old SVI/FLF hard endpoint lock. Send to `POST /prompt`, wait on `GET /history/{prompt_id}` and recover results via `GET /view` (fall back to known local ComfyUI output folders).
9. Run **A_STATIC**, **B_PAN_RIGHT**, **C_ZOOM_IN** sequentially, individually copying completed MP4 files to `%USERPROFILE%\Nextcloud\Nocterra\NOCTERRA\V18_11_FUN_CAMERA`. If local Nextcloud root does not exist, use an explicit `ERGEBNISSE` fallback beside the BAT. Final success marker only after MP4 files were actually copied.
10. Show progress in console and simultaneously log to `LOGS\NACHTRENDER.log` for diagnosing failures.

**Scope:** Three 480×848, 81-frame, 16 fps (~5 sec) quality pilot clips, speed 0.35, fixed seed 12802742726693, 20 diffusion steps, CFG 3.5. No claims of a finished 2:58 music video.

**Cost note:** No paid external credits. First run may require ~28–30 GB of downloads from Hugging Face, substantial time and additional local disk.

## Validation completed off the user's machine

- Python `py_compile` successful.
- Built-in offline `--selftest` verified all three prompt graphs have valid references, full-quality model names, camera parameter differences and MP4 output nodes.
- A local mock HTTP ComfyUI server returned synthetic `/system_stats`, `/history/{id}` and `/view` responses; orchestrator successfully detected completed history and retrieved/validated a 12 KB simulated MP4 file into a temp destination.
- ASCII/no-BOM BAT entrypoint verified.
- Release ZIP contents and CRC verified; exact hash above.

**Not verified:** Actual 24 GB RTX4090 rendering, model downloads, user-side ComfyUI Desktop auto-start, compatibility with user's exact installed ComfyUI node version, model discovery post-download, actual resulting scene quality, or Nextcloud directory write. These require running the BAT. Failure paths are explicit; no false render-complete claim.

## Known technical assumptions and troubleshooting

- The Windows ComfyUI installation structure is inferred from real prior user-provided ComfyUI logs, not live access to their PC.
- The package does not modify user ComfyUI plugins, Python packages, existing workflows, or video files.
- If ComfyUI is not located or updated enough for native `WanCameraEmbedding`, `WanCameraImageToVideo`, `CreateVideo` and `SaveVideo` nodes, auto-render stops with explicit error and log. It does **not** silently install unrelated software.
- Model downloads are large but resumable by restarting the BAT; a partially downloaded `.part` file is never accepted as complete.
- In case of failure, obtain the log `LOGS\NACHTRENDER.log`, not a random ComfyUI console transcript.
- No secrets or user-specific private content are uploaded to GitHub.

## Primary sources

- [Official ComfyUI Wan2.2 Fun Camera graph](https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_fun_camera.json).
- [Wan Camera Embedding implementation](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_camera_trajectory.py).
- [Wan Camera Image To Video implementation](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_wan.py).
- [ComfyUI native SaveVideo / CreateVideo](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_video.py).

## Project rule

Always prefer one-click automated local execution for NOCTERRA tests. Keep GitHub technical change history and reproducible settings; never promise remote access to the user's Windows PC or claim a render happened on it.

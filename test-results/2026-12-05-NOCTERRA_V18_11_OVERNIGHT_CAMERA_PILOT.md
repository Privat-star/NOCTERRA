# NOCTERRA V18.11 — Overnight Camera-Control Pilot (December 5, 2026)

**Status:** Three ComfyUI workflows prepared and statically graph-validated; **not yet rendered on the user's RTX4090**.

## Why this test

- Previous V18.8 / V18.9 SVI v2 Pro FLF endpoint locking produced abrupt last-frame jumps and reduced end sharpness.
- V18.10 DepthFlow installer was attempted but the user's evidence has **not** confirmed a saved DepthFlow result. Therefore do not falsely count it as a successful render or start a large DepthFlow batch.
- User wants crisp, constant-speed, smooth camera shots, consistent colors/lighting, no visual wobble and no wasted overnight generation.

## Source and model choice

- Based on official Comfy Org [Wan2.2 14B Fun Camera template](https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_fun_camera.json), fetched at workflow source SHA `824703a44639ef25a2fcb9a6d596cd1d74e34b70`.
- Uses separate Wan2.2 Fun Camera 14B fp8 high/low-noise model weights; **standard Wan2.2 I2V checkpoints are not interchangeable.**
- Disabled optional 4-step Lightning branch removed; non-Lightning 20-step quality branch retained. No SVI first/last-frame endpoint lock.
- Three controlled variants committed to `workflows/`:
  - `V18_11_A_STATIC_FUN_CAMERA.json` — static control, to isolate native temporal flicker.
  - `V18_11_B_PAN_RIGHT_FUN_CAMERA.json` — slow pan to the right.
  - `V18_11_C_ZOOM_IN_FUN_CAMERA.json` — slow zoom in.
- One shared sharp start image from V18.8 / V18.10 source: `NOCTERRA_V1811_START.png` (880x1568).

## Exact parameters (all variants)

- Portrait **480 x 848** (407,040 pixels, comparable to official 640x640 budget); **81 frames / 16fps** (~5.06 sec).
- Camera speed **0.35**; fixed center/intrinsics defaults (`cx,cy,fx,fy = 0.5`).
- 20 sampler steps, high-noise phase steps 0–10, low-noise phase 10–20; CFG **3.5**, Euler/simple, fixed seed **12802742726693**.
- Realistic alien jungle prompt emphasizing stable daylight, fine-detail retention and controlled camera motion; negative prompt excludes temporal flicker, morphing and sharpness loss.
- Output prefixes `NOCTERRA/V18_11_A_STATIC`, `NOCTERRA/V18_11_B_PAN_RIGHT`, `NOCTERRA/V18_11_C_ZOOM_IN` under the actual ComfyUI output directory.

## Deliverable

`NOCTERRA_V18_11_NACHTRENDER_PAKET.zip` built for download from the conversation. Contains source image, BOM-free BAT, Windows PowerShell helper and setup instructions.

**Final ZIP SHA-256:** `8136d5631fc80259a535884576fc3c7a42c261072a3c35bc967534ff35e0055d` (2,989,189 bytes; CRC-verified). The BAT downloads workflow JSON from the **public** NOCTERRA repository, verifies parsable ComfyUI JSON, tries to copy the source image to the ComfyUI Desktop input path, and leaves execution to the ComfyUI UI. A second BAT locates the generated `NOCTERRA/V18_11_*` outputs from known ComfyUI paths and copies them into the user's locally synchronized `~/Nextcloud/Nocterra/NOCTERRA/V18_11_FUN_CAMERA` directory. No direct server/cloud upload.

**Preflight:** the required 2 x ~14.25 GB camera checkpoint downloads are external and large. The desktop install may need newer core nodes. RTX4090 performance reference from Comfy Org: about 84% VRAM usage and ~8–9 minutes for 81 frames at 640x640 on RTX4090D, which is not a guaranteed local time or quality.

## Verification to date

- Original vs patched graph comparison completed; 19 active nodes / 24 surviving links each.
- All active link references valid; models, fixed seed, camera controls, input name, output prefixes verified.
- Package CRC checked; BAT has ASCII headers; no hidden connection or remote execution.
- **Unverified:** model downloads, loader compatibility with user's exact ComfyUI Desktop version, actual GPU success and video image quality.

## Pass/fail rules

Review first, midpoint and last frame of each clip. Accept for editing only if lighting and saturation do not pulse significantly, relative edges stay crisp, camera motion is continuous without sudden jumps, and major scene geometry is identifiable. Do not claim a finished 2:58-minute music video from this pilot.

If model download fails or CUDA OOM occurs, stop rather than repeatedly running with the same broken setup. Lower to 432x768 only if verified as needed, and keep the source unchanged. The production pipeline remains gated by actual rendered evidence.

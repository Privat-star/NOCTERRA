# NOCTERRA V18.12 — Five-Shot One-Click Overnight Pilot

**Date:** December 6, 2026  
**Delivery:** `NOCTERRA_V18_12_FUENF_TESTS_EIN_KLICK.zip` supplied as a ChatGPT downloadable artifact, not pushed to Nextcloud or user's Windows PC. SHA-256 `ccc1bc159e95212356800e99b7d1a119d8e35f254d2ca5a2a562a593d9845a23`. ZIP CRC checked; Python source compiles and `--selftest` passes with five prompt graphs.

## Background and reason

The user has roughly ten hours of overnight GPU availability and asks for at least five tests, preferably a seamless forward-moving sequence and an alien-creature shot. Previous V18.11 81-frame Fun Camera tests showed much better temporal detail retention than SVI FLF. The user explicitly requires a single-click BAT and no manual ComfyUI queueing.

## Implemented package

- Reuses previously successful V18.11 one-click REST API orchestrator, with Python bytecode compilation and local graph self-test.
- Extends run list to **five sequential prompts**, independently verifying and saving a video before the next request.
- Camera variants: `01_PAN_RIGHT`, `02_ZOOM_IN_FORWARD`, `03_PAN_LEFT`, `04_ZOOM_IN_SLOW` and `05_ALIEN_CREATURE` with static camera plus experimental creature movement instruction.
- All clips: 480×848 **portrait** (the known-good model/input resolution), 81 frames, 16fps (~5.06 sec), Wan2.2 14B Fun Camera high/low-noise FP8, 20 diffusion steps, CFG 3.5, Euler/simple, fixed seed, no Lightning or SVI FLF endpoint lock.
- `00_ALLES_AUTOMATISCH_STARTEN.bat` now prioritizes the **verified actual ComfyUI Python** at `%LOCALAPPDATA%\Comfy-Desktop\ComfyUI-Installs\ComfyUI\ComfyUI\.venv\Scripts\python.exe`, falling back to other known locations.
- Local Nextcloud destination: `%USERPROFILE%\Nextcloud\Nocterra\NOCTERRA\V18_12_FUN_CAMERA` or `ERGEBNISSE` fallback beside the BAT. Detailed `LOGS\NACHTRENDER.log`.
- Models are reused where already present (from previous logs); missing official Fun Camera weights can be downloaded by the existing script.
- Full descriptive instructions included in `START_HIER.txt`.

## Important limitations (no overclaiming)

- **The user has not executed this build yet.** The assistant has no access to their computer to start it remotely. Package creation and GitHub documentation do not initiate Windows rendering.
- Creature appearance is prompt-only with the static original landscape image; it is **not guaranteed**. The unchanged scene source and character request may conflict.
- Five shots are **independent** initial-image-conditioned renders, not a continuous camera trajectory or fully seamless three-shot composite. They provide good matching comparisons but cannot prove seam continuity. Stitching/compositing requires a separate validated process.
- Vertical aspect ratio was intentionally retained for fair comparison and existing-source compatibility, despite the final planned 16:9 format. V18.13 should use a newly created true-wide start frame and compatible model dimensions.
- No proof of actual successful generation on the user's RTX 4090, total time estimate, or quality outcome until the logs/MP4s are provided. The ZIP does not modify the installed ComfyUI software.
- Clear error logging, completion markers only after MP4 copies, and preservation of prior artifacts.

## Next validations

- First live run: successful complete V18.12 render batch, five real MP4s, log shows five verified successes.
- Quality review: framewise detail retention, exposure/saturation drift, camera velocity consistency and creature stability.
- Choose one camera type for wide-screen production; then produce 2–3 genuinely continuous clips with controlled end/start frame handoff, rather than cutting independent images without transitions.

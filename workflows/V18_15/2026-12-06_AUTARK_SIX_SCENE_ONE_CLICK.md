# NOCTERRA V18.15 — Fully independent six-scene one-click test

**Prepared:** 2026-12-06 (Europe/Berlin).  
**Delivery:** `NOCTERRA_V18_15_AUTARK_EIN_KLICK.zip`  
**SHA-256 of delivered ZIP:** `464351b342fc84fec1c696e95dfa6cf1933d3e49af695c821d252ab2ab0015bc`

## Scope, evidence and status

This is a **new standalone distribution**, independent of previous NOCTERRA V18.11–V18.14 directories. A bundled copy of the visual source image is included and renamed `STARTBILD_ORIGINAL.png`. That image originated in the earlier tests, but its source file in the user's previous NOCTERRA folders is **not** referenced at runtime. SHA-256 of the bundled original image: `a81791c72e9a3c2ec56877125fddbc65e980b13ef413c3d9177cd32dd7c54e29`.

The ZIP contains:
- `00_ALLES_AUTOMATISCH_STARTEN.bat`: Windows launcher, Python discovery, dependency checks and conditional pip installation.
- `NOCTERRA_AUTARK.py`: graph generation, ComfyUI API queue, actual last-frame extraction, next-image upload, resume, logging and final video concatenation.
- `STARTBILD_ORIGINAL.png`: bundled input picture; the video pipeline crops this tall image to a horizontal pilot frame. **It does not generate an outpainted landscape.**
- `PROMPTS/01_*.txt` through `PROMPTS/06_*.txt`: each contains the complete literal positive and negative prompt, camera node and render settings.
- `WORKFLOWS/01_*_TEMPLATE.json` through `WORKFLOWS/06_*_TEMPLATE.json`: independently readable complete ComfyUI API workflow templates.
- `START_HIER.txt`: installation, usage, troubleshooting.

**Verification performed:** Python source compiles; its built-in offline graph lint passes for all six distinct node graphs and their wired connections; `unzip -t` passed for the ZIP. **A real ComfyUI GPU execution on the user's Windows computer is not verified.** Do not interpret packaging success as completed videos.

## Real runtime requirements (cannot fit inside a 2.9 MB package)
- Working ComfyUI Desktop Windows installation with the local ComfyUI API, default port 8188; discovery also checks 8189, 8000, 8190; environment override `NOCTERRA_COMFY_URL`.
- Preinstalled Wan2.2 Fun Camera 14B FP8 high/low-noise model weights, Wan VAE, UMT5 XXL text encoder.
- Python in the installed ComfyUI virtualenv, Pillow and PyAV. The BAT tests both and attempts `python -m pip install --prefer-binary pillow av` if absent.
- Access to model files, a functioning GPU, disk storage; Windows power saving must not interrupt rendering.
- It is **self-contained with respect to old NOCTERRA project files**, not a redistributable standalone replacement for ComfyUI/models.

## Reproducible GPU/render configuration
- **768×432**, horizontal 16:9.
- **81 frames** each, **16 FPS**, ~5.0625 s per shot.
- **Six shots**, intended combined film **481 frames = 30.0625 s**, excluding one duplicate opening frame at each seam.
- Wan2.2 Fun Camera 14B FP8 high and low noise: `wan2.2_fun_camera_high_noise_14B_fp8_scaled.safetensors`, `wan2.2_fun_camera_low_noise_14B_fp8_scaled.safetensors`.
- `wan_2.1_vae.safetensors`; `umt5_xxl_fp8_e4m3fn_scaled.safetensors`.
- **28 steps**, sampled `0→14` high noise and `14→28` low noise, Euler/simple, `ModelSamplingSD3.shift=8`, CFG 3.5, fixed seed **12802742726693**.
- This is an experimental acceleration versus the observed 40-step V18.13 quality reference. **Equivalent quality is not yet demonstrated.**
- Each scene uses actual previous MP4's decoded final frame as next input PNG. The script hashes and compares successive start/end PNG files. This guarantees equality of the source frame, **not automatically smooth motion or persistent character anatomy**.
- The initial 16:9 shot is made via Pillow center-fitting the bundled portrait image to 768×432, so cropping is a known artistic limitation.

## Exact authored prompt source of truth
**The six complete unchanged scene direction strings, global positive prompt and global negative prompt were originally archived in**  
`workflows/V18_14/2026-12-06_SIX_SCENE_CHAIN_RENDER_SPEC.md`  
([link](https://github.com/Privat-star/NOCTERRA/blob/main/workflows/V18_14/2026-12-06_SIX_SCENE_CHAIN_RENDER_SPEC.md)).

V18.15 deliberately reuses those **exact six detailed text strings** rather than inventing a new inconsistent visual style; the full concatenated resulting prompts are included individually in the ZIP under `PROMPTS/`. The scene prompts are plain text and no external files are referenced. User can compare archived original prompts with the current V18.15 prompt files without any historical local folders.

| Order | Scene ID | Camera node | Speed | Narrative and important controls |
|---:|---|---|---:|---|
| 1 | `01_WELT_UND_PFAD` | `Zoom In` | 0.30 | Path on left, flowing creek right, orchids and moss, slow forward depth, no animals |
| 2 | `02_BACH_UND_PFLANZEN` | `Zoom In` | 0.32 | Same creek flowing around fixed boulders; natural leaf motion and unbroken world |
| 3 | `03_ERSTE_BEGEGNUNG` | `Zoom In` | 0.27 | A single small blue-green amphibian emerging from behind right-bank ferns; no materialization or sudden anatomy change |
| 4 | `04_NEUGIERIGES_TIER` | `Static` | 0.20* | Same animal breathes, blinks and tilts head; natural stream movement; physically static camera |
| 5 | `05_TIER_AM_WASSER` | `Zoom In` | 0.24 | Same four-legged amphibian takes one cautious paw step and lowers muzzle to flowing water |
| 6 | `06_AUSBLICK_AUF_DIE_WELT` | `Zoom In` | 0.28 | Smooth continuation toward opening between existing trees; keep planet, river and animal consistent |

*Speed is an unused numerical input for the `Static` camera pose.

## Known engineering fixes relative to previous distribution
1. No dependency on previously deleted V18.11–V18.14 package directories or source images.
2. Rename all output directories to `V18_15_AUTARK`; separate new manifests and individual videos.
3. BAT first checks the required modules, installs if absent, runs a graph self-test and keeps console visible on failure.
4. Resumable progress: completed MP4 files are validated by decoding, and missing end PNGs rebuilt. If next-scene initial PNG does not match the previous end PNG, it is refreshed and SHA-256 checked.
5. The script waits for actual ComfyUI success/error status before trying to fetch each MP4.
6. Each actual queued workflow, positive/negative prompt, start-frame checksum, seed, camera parameters, video checksum and end-frame checksum is archived in local `WORKFLOWS/*.json`. Files are private/local, not committed to public GitHub.
7. The merged video is output at 16 FPS; if encoding fails, all individual MP4s remain available.
8. No copyright watermark is baked into the video input image or output frames.

## Local output and logs
Preferred result folder: `%USERPROFILE%\Nextcloud\Nocterra\NOCTERRA\V18_15_AUTARK\`. If Nextcloud/Nocterra does not exist: `ERGEBNISSE\` beside BAT. Per-scene `VIDEOS\`, `STARTBILDER\`, `ENDBILDER\`, `WORKFLOWS\` and `LOGS\`; summary `NOCTERRA_V18_15_GESAMTFILM.mp4`.

Launcher logs: `LOGS\START_CHECK.log` and `LOGS\NOCTERRA_V18_15.log`.

## Quality-review checklist
1. Verify correct horizontal framing after cropping the original portrait image.
2. Confirm all six actual 81-frame MP4 files.
3. Check each true last-frame/next-start equality and any seam discontinuity.
4. Verify water movement and stable plants; tolerate inconspicuous color variation for YouTube/TikTok.
5. Check whether scene 3 introduces a coherent animal and whether scenes 4/5 retain identity. This is a risk because the first image has no actual animal; a text prompt is not a guaranteed identity lock.
6. Record real rendering duration, actual model execution and the combined output from the user's Windows machine.

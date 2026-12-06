# NOCTERRA V18.13 — Original Prompts and Exact Render Settings Recovered

**Date:** December 6, 2026  
**Evidence level:** **VERIFIED from embedded MP4 metadata**, not inferred from image appearance or the older v18.12 scripts.

## Why this audit was required

The project owner correctly pointed out that camera intent must be read from the one-click source and the actual render configuration rather than guessed from playback. The previously provided V18.12 one-click ZIP was opened and read directly. However, the available package only defines **five V18.12 tasks**, not the later **V18.13_10_LIVING_ENVIRONMENT** task. We therefore inspected the actual user-uploaded `V18_13_10_LIVING_ENVIRONMENT.mp4` using FFprobe.

**Discovery:** The `format.tags.prompt` metadata in the delivered MP4 contains the **complete ComfyUI API prompt graph as JSON**, including positive/negative prompt, camera node, loader model names, sampler and export parameters. This is stronger evidence of what actually ran than an older ZIP. The same embedded metadata was successfully found in all four uploaded V18.13 MP4s, making exact settings recoverable without a source ZIP. The V18.13 one-click ZIP itself was not among the locally available packages.

## Corrected conclusion for V18.13_10_LIVING_ENVIRONMENT

**The camera was intentionally static**, not accidentally stuck.

- **WanCameraEmbedding** camera_pose: `Static`
- **Camera speed input:** `0.25` (this numerical input does **not** make a `Static` pose move)
- **Positive prompt explicitly says:** `The camera remains fixed.`
- **Environmental motion explicitly requested:** `Gentle wind moves leaves, stream water flows naturally, thin atmospheric mist drifts slowly.`
- **Quality intent:** `Stable exposure and fine detail. Preserve the original layout, colors, exposure and sharp details from first to last frame.`

### Exact positive prompt (verbatim from embedded MP4)

> A single stable photorealistic shot of the supplied alien rainforest. The camera remains fixed. Gentle wind moves leaves, stream water flows naturally, thin atmospheric mist drifts slowly. Stable exposure and fine detail. Preserve the original layout, colors, exposure and sharp details from first to last frame.

### Exact negative prompt (verbatim from embedded MP4)

> blurry, defocused, loss of detail, oversmoothed foliage, temporal flicker, frame jump, sudden warp, jitter, handheld shake, camera acceleration, speed variation, color pulsing, exposure change, saturation drift, blooming, rubbery geometry, melted plants, morphing structures, unnatural contrast, frame blending, artifacts, captions, text, watermarks, low quality

## Four verified MP4s from V18.13

| Video | Actual camera node | Speed | Image | Steps | CFG | Frames/FPS | Fixed seed |
|---|---|---:|---|---:|---:|---|---:|
| `V18_13_01_PAN_RIGHT.mp4` | `Pan Right` | 0.35 | 720×1280 | 40 | 3.5 | 81 / 16 | 12802742726693 |
| `V18_13_02_ZOOM_FORWARD.mp4` | `Zoom In` | 0.35 | 720×1280 | 40 | 3.5 | 81 / 16 | 12802742726693 |
| `V18_13_09_ORBIT_CREATURE_APPROX.mp4` | `Pan Right` | 0.20 | 720×1280 | 40 | 3.5 | 81 / 16 | 12802742726693 |
| `V18_13_10_LIVING_ENVIRONMENT.mp4` | **`Static`** | **0.25** | 720×1280 | **40** | **3.5** | **81 / 16** | **12802742726693** |

All four videos have separate actual high/low-noise model weights:
- `wan2.2_fun_camera_high_noise_14B_fp8_scaled.safetensors`
- `wan2.2_fun_camera_low_noise_14B_fp8_scaled.safetensors`
- `wan_2.1_vae.safetensors`
- `umt5_xxl_fp8_e4m3fn_scaled.safetensors`

Other verified graph parameters:
- `ModelSamplingSD3.shift = 8.0` on both model branches.
- `KSamplerAdvanced` noise on (first half), off (second half); **40 total steps** split **0→20** and **20→40**, Euler/simple; `CFG = 3.5`.
- `WanCameraEmbedding` `fx = fy = cx = cy = 0.5`.
- `WanCameraImageToVideo` input `NOCTERRA_V1811_START.png`, batch size 1.
- `CreateVideo.fps = 16.0`, `SaveVideo.format = mp4`.
- `V18_13_10_LIVING_ENVIRONMENT` exact filename prefix: `NOCTERRA_V18_13/V18_13_10_LIVING_ENVIRONMENT_8d8f4161`.

**Important distinction:** V18.12 source package was 480×848 at **20 steps**, whereas actual V18.13 MP4 metadata proves 720×1280 at **40 steps**. The previously assumed settings were not interchangeable. No evidence that this V18.13 render was exactly the same configuration as V18.12.

## Exact camera/motion prompts for other recovered V18.13 videos

### 01 / PAN_RIGHT and 02 / ZOOM_FORWARD

These two files contain this identical positive prompt (camera differs by node setting):

> A single continuous photorealistic cinematic shot of an extraordinary untouched alien rainforest beneath a huge blue planet. Preserve the exact layout, positions, textures and vivid but natural colors of the supplied start image. Foreground orchids, giant trees, ancient mossy rocks, winding jungle pathway and stream stay recognizable throughout. Subtle lifelike water ripples and soft motion of a few leaves. Natural stable daylight, constant white balance and exposure, tack sharp fine details from first to last frame, consistent geometry and object identity. Smooth, slow and strictly uniform mechanically stabilized camera movement following the camera-control input. No sudden changes or cuts.

### 09 / ORBIT_CREATURE_APPROX

The same shared positive prompt as 01/02 **plus** the exact suffix:

> A small alien reptile emerges near the stream. A slow lateral camera move suggests a partial orbit, keeping its anatomy consistent. No camera roll.

Crucial clarification: The **actual camera node for this “ORBIT” file was `Pan Right`, speed 0.20**, so a true circular orbit was **never technically programmed**. The former review's failure to see an orbit reflects the real programmed motion, not necessarily a failure of the camera-control model.

## Evaluation correction

The owner's perceptual observation that the stream/water motion and plant quality are excellent is compatible with the **intentionally fixed camera** plus a prompt requesting local natural movement. Previous claims that “almost nothing moves” means the prompt or model failed were unjustified. Treat `LIVING_ENVIRONMENT` as a **successful static-camera, environmental-motion quality reference**. Do not equate no camera translation with absent water flow.

## Reproducibility policy — mandatory for future NOCTERRA work

1. Preserve the full **actual ComfyUI API workflow JSON**, not only a written summary. Exact positive and negative prompts, seed, camera trajectory, speed, resolution, frames, FPS, sampler/scheduler, CFG, LoRA states, model files, source-image hash, export settings and version must be retained for every render.
2. On each completed MP4, read ComfyUI embedded `prompt` metadata (when present) and compare it with the requested workflow before claiming exact settings.
3. Save an editable `render_manifest.json` or `metadata.json` alongside each MP4 on the user's Nextcloud (including the original final-frame image and hash for subsequent shot continuity). **Do not upload user videos, input pictures, personal file paths or sensitive footage to the public GitHub repository by default.**
4. Commit version-controlled **non-sensitive** workflow templates and technical study notes in English to GitHub so every future reviewer can reproduce the tests. Distinguish original prompt text, computed settings and subjective visual ratings.
5. The full V18.13 one-click source ZIP was **not present** in the accessible artifacts; no claim was made to have opened that exact unavailable ZIP. Actual MP4 metadata supplied a reliable alternate original run configuration.

## Quick local inspection command

With FFmpeg/FFprobe installed:

```powershell
ffprobe -v error -show_entries format_tags=prompt -of json "V18_13_10_LIVING_ENVIRONMENT.mp4"
```

This dumps the actual graph encoded into the file and must be treated as potentially including user filenames or private content; do not publicly share unreviewed output.

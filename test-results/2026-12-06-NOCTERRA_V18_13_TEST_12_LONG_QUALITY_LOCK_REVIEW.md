# NOCTERRA V18.13 — Test 12 LONG QUALITY LOCK (Actual MP4 verified)

**Date:** 2026-12-06. **Source:** user-uploaded `V18_13_12_LONG_QUALITY_LOCK.mp4`. Evaluated with ffprobe, embedded ComfyUI prompt JSON and OpenCV (161 decoded frames). Source MP4 and contact sheet have not been uploaded to this public repository.

## Exact recorded configuration
- Video: H.264, **720 × 1280 (portrait)**, **161 frames / 16 fps = 10.0625 s**, 17,043,657 bytes.
- `WanCameraEmbedding`: `camera_pose = "Zoom In"`, `speed = 0.2`, `width = 720`, `height = 1280`, `length = 161`, `fx/fy/cx/cy = 0.5`.
- Sampler: 40 total steps, two-stage advanced KSamplers `0-20` and `20-40`; CFG 3.5, Euler/simple; SD3 shift 8.0.
- Seed: `12802742726693`.
- Wan2.2 Fun Camera 14B fp8 high/low-noise model (consistent with other V18.13 tests).
- SaveVideo prefix `NOCTERRA_V18_13/V18_13_12_LONG_QUALITY_LOCK_9180e904`.

### Positive prompt (recovered verbatim from MP4)
> A single continuous photorealistic cinematic shot of an extraordinary untouched alien rainforest beneath a huge blue planet. Preserve the exact layout, positions, textures and vivid but natural colors of the supplied start image. Foreground orchids, giant trees, ancient mossy rocks, winding jungle pathway and stream stay recognizable throughout. Subtle lifelike water ripples and soft motion of a few leaves. Natural stable daylight, constant white balance and exposure, tack sharp fine details from first to last frame, consistent geometry and object identity. Smooth, slow and strictly uniform mechanically stabilized camera movement following the camera-control input. No sudden changes or cuts. Move exceptionally slowly and evenly forward along the central river path.

### Negative prompt (recovered verbatim from MP4)
> blurry, defocused, loss of detail, oversmoothed foliage, temporal flicker, frame jump, sudden warp, jitter, handheld shake, camera acceleration, speed variation, color pulsing, exposure change, saturation drift, blooming, rubbery geometry, melted plants, morphing structures, unnatural contrast, frame blending, artifacts, captions, text, watermarks, low quality

## Quantitative frame assessment

Measurements on uniformly downscaled 180 × 320 frames (flow at 144 × 256); numeric proxies are **not perceptual quality scores**.

| Measure | Frame 0 | Frame 80 | Frame 160 | First-to-last change |
|---|---:|---:|---:|---:|
| Mean gray brightness | 67.003 | 79.281 | 76.737 | **+14.53%** |
| Mean HSV saturation | 146.071 | 137.311 | 138.284 | **−5.33%** |
| Mean absolute Laplacian edge response | 31.550 | 27.800 | 24.756 | **−21.53%** |

- Median successive-frame grayscale difference **4.362**; max **7.714** between frame 0 and 1; last **3.391**, no anomalous final transition.
- Optical flow mean magnitudes for successive 20-frame groups at 144 × 256:
  `[0.0970,0.0943,0.1008,0.1038,0.1048,0.0931,0.0839,0.0710]` px/frame.
- Center/median translational x-flow is near zero; overall motion very low and slows at end. A `Zoom In` field should be assessed with radial flow rather than x-median, but contact-frame inspection also shows only slight image-size change.
- Nine-frame contact sheet visually demonstrates an essentially similar centered stream composition throughout, with some apparent color/brightness evolution. Vegetation remains broadly recognizable and no abrupt major geometry jump is clear.
- Higher mean gray brightness and falling Laplacian are jointly consistent with gradual exposure/compositional drift but cannot by themselves prove pixel-level detail destruction. A fixed reference-aligned sharpness test would be needed for proof.

## Decision / implications
- **Pass:** 10-second output does not show the catastrophic endpoint snapping seen in older failed workflows.
- **Mixed:** 10-second sequence exhibits considerable first-to-last brightness drift (**+14.5%**) and lower edge metric (**−21.5%**) compared with the V18.13 5-second Test 11 (brightness ~−1.1%, edge ~−7.1%). Different resolutions and compositions make this a directional, not a controlled apples-to-apples, comparison.
- **Fail for intended motion:** camera forward progress is too weak to justify doubling clip length. `Zoom In` speed 0.2 does not equal a genuine translational dolly forward.
- **Next pilot:** four separate **81-frame (~5.06 s)** scenes at 16 fps, connected via the actual prior MP4's last frame as next shot start image. Test end-frame seams, colors and camera continuity before scaling; use lower horizontal 16:9 pilot resolution and retain recorded high-quality 40-step reference for later production.
- User previously found 2.5s clips unsuccessful; do **not** shorten to 2.5s.
- Genuine 16:9 landscape output remains an unmet deliverable; this MP4 is portrait.

## Reproducibility / archival
Keep the exact positive/negative prompt and graph JSON in per-shot manifests. Source images/videos remain on local Nextcloud. Avoid uploading private source media and private workstation paths to this public GitHub repository.

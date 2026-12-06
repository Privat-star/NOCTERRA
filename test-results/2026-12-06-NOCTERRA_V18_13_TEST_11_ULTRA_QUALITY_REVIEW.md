# NOCTERRA V18.13 Test 11 — Ultra Quality (verified MP4)

**Date:** 2026-12-06. **Source:** user-uploaded `V18_13_11_ULTRA_QUALITY.mp4`, checked with ffprobe and OpenCV. Original MP4 remains private and is not uploaded to public GitHub.

## Exact workflow recovered from embedded `format.tags.prompt`
- **Video** H.264, 960 × 1696 portrait, 81 frames, 16 FPS, duration 5.0625 sec, 13,015,354 bytes.
- **Camera node:** `WanCameraEmbedding`, `camera_pose: Zoom In`, `speed: 0.2`, `fx/fy/cx/cy: 0.5`.
- **Sampling:** 40 steps in two advanced sampler halves, 0→20 high-noise and 20→40 low-noise, CFG 3.5, Euler/simple; `ModelSamplingSD3.shift: 8.0`.
- **Seed:** `12802742726693`.
- **Models:** Wan2.2 Fun Camera 14B fp8 high and low noise, Wan2.1 VAE, UMT5 XXL fp8 encoder.
- **Start image:** `NOCTERRA_V1811_START.png`.
- **Positive prompt:** `A single continuous photorealistic cinematic shot of an extraordinary untouched alien rainforest beneath a huge blue planet. Preserve the exact layout, positions, textures and vivid but natural colors of the supplied start image. Foreground orchids, giant trees, ancient mossy rocks, winding jungle pathway and stream stay recognizable throughout. Subtle lifelike water ripples and soft motion of a few leaves. Natural stable daylight, constant white balance and exposure, tack sharp fine details from first to last frame, consistent geometry and object identity. Smooth, slow and strictly uniform mechanically stabilized camera movement following the camera-control input. No sudden changes or cuts.`
- **Negative prompt:** `blurry, defocused, loss of detail, oversmoothed foliage, temporal flicker, frame jump, sudden warp, jitter, handheld shake, camera acceleration, speed variation, color pulsing, exposure change, saturation drift, blooming, rubbery geometry, melted plants, morphing structures, unnatural contrast, frame blending, artifacts, captions, text, watermarks, low quality`.
- **Output prefix:** `NOCTERRA_V18_13/V18_13_11_ULTRA_QUALITY_309cf881`.

## Frame analysis
All 81 frames decoded. Statistics computed on 180×318 resampled frames, thus indicators rather than ground-truth sharpness metrics.

| Metric | First frame | Last frame | Relative change |
|---|---:|---:|---:|
| Mean grayscale brightness | 83.056 | 82.123 | −1.12% |
| Mean HSV saturation | 138.900 | 139.832 | +0.67% |
| Mean absolute grayscale Laplacian | 64.002 | 59.444 | −7.12% |

- Median successive grayscale difference ~5.744, maximum 6.867 at first transition (frame 0→1), last 5.849. No conspicuous frame-80 snap.
- Four 20-frame optical-flow groups, mean magnitude on 180×318: **0.226, 0.219, 0.216, 0.214** pixels/frame. There is only subtle camera movement; the magnification is not especially perceptible.
- Visual contact sheet (frames 0, 10, 20, 30, 40, 50, 60, 70, 80) showed detailed stream, moss, vegetation, blossoms, path and blue planet. Overall composition remains temporally coherent.

## Assessment
A successful **high-resolution landscape-quality reference** with low exposure and saturation drift, no clear terminal snap, and fine visible environment details. However, the `Zoom In` speed 0.2 produces a mild apparent forward movement; consider stronger camera specification for travel shots. A −7% change in Laplacian is **not** proof of a 7% loss of perceived resolution because content and crop shift.

**Limitations:** Still **portrait**, rather than target 16:9 horizontal. Higher pixel count than 720×1280 does not alone prove higher effective detail without an aligned side-by-side assessment. Real-time GPU performance was not available from the MP4; no conclusion about render speed. The next 4×5 s pilot needs genuine end-frame-to-next-start continuity testing.

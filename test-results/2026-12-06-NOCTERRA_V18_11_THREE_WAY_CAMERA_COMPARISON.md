# NOCTERRA V18.11 — Three-Way Camera Comparison

**Date:** December 6, 2026  
**Evidence:** Three user-uploaded videos `V18_11_A_STATIC_00001_.mp4`, `V18_11_B_PAN_RIGHT_00001_.mp4` and `275749.mp4`, decoded frame-by-frame and visually compared using a contact sheet sampling frames 0,20,40,60,80 from each clip. Images/videos remain as private conversation artifacts, **not uploaded to public GitHub**.

## Metadata (verified using FFprobe)

| File | H.264 frames | Duration | FPS | Resolution | Bytes |
|---|---:|---:|---:|---|---:|
| A_STATIC | 81 | 5.0625 s | 16 | 480×848 portrait | 3,860,919 |
| B_PAN_RIGHT | 81 | 5.0625 s | 16 | 480×848 portrait | 6,000,112 |
| 275749 (inferred zoom shot, **filename does not prove variant**) | 81 | 5.0625 s | 16 | 480×848 portrait | 6,454,043 |

## Comparative measurements

Metrics from every decoded frame using OpenCV. Note that image-composition changes and motion strongly influence pixelwise sharpness measures; rising edge magnitude is **not proof** of increasing perceptual sharpness.

| Metric | A_STATIC | B_PAN_RIGHT | 275749 |
|---|---:|---:|---:|
| Mean brightness 1st→last (0–255) | 87.11→88.93 (+2.1%) | 90.29→92.98 (+3.0%) | 88.12→94.34 (+7.1%) |
| Mean saturation 1st→last (0–255) | 136.63→141.23 (+3.4%) | 131.03→126.72 (−3.3%) | 136.80→141.60 (+3.5%) |
| Mean absolute Laplacian edge magnitude 1st→last | 22.51→31.44 (+39.6%) | 21.11→33.89 (+60.5%) | 22.74→36.39 (+60.1%) |
| Mean grayscale frame difference, successive 120×212 frames | 2.25 | 7.72 | 9.51 |

Dense optical flow and sparse LK point tracking were applied as additional movement indicators:

- **A_STATIC:** Visually stable shot; SIFT image-to-image geometry aligns with ~1.000 scale and nearly zero translation throughout; minimal global movement. A useful control but not an animated camera shot.
- **B_PAN_RIGHT:** Strong, coherent leftward scene movement consistent with a camera moving/panning right; median horizontal feature displacement of approximately −0.74 px/frame in the first 20 frames and −0.64 px/frame in the last 20. This suggests **slight motion slowing** but no single end-of-clip jump. SIFT cross-scene matches become sparse due to changing view and parallax, so exact global affine fit is unreliable.
- **275749:** More apparent changing perspective/depth consistent with an advancing/zooming camera. No dominant abrupt end-frame discontinuity in frame-difference analysis, but there is more scene variation and a measurable 7% increase in global brightness. The file's camera variant was **not verified by filename or log**, so label as **probable zoom**, not confirmed `C_ZOOM_IN`.

## Visual qualitative comparison

All videos depict an alien jungle, foreground flowers, rock-lined stream, large planet and dense foliage. Large spatial objects remain generally recognizable in sampled frames. Relative to older V18.8 / V18.9 FLF tests, none shows an obvious terminal sharpness collapse or the prior hard last-frame endpoint lock. The static shot makes the unchanged details easy to judge. B has the most immediately usable smooth lateral travel, whereas the third zoom-like shot has more obvious frame-to-frame composition changes and brightness drift. Colors and textures remain visually stylized and oversaturated rather than the intended strict photorealism. Water/leaf motion needs closer in-motion perceptual evaluation before calling any shot final.

## Decision for V18.12

1. **Keep Wan 2.2 14B Fun Camera, no SVI/FLF hard end-frame lock.**
2. **Use B_PAN_RIGHT as the camera-motion quality baseline**, A_STATIC as a diagnostic control, third zoom-like shot only as alternate requiring color/geometry validation.
3. **Priority is the source still image**: the portrait alien jungle composition is visually stylized. Use a newly authored **photorealistic 16:9 landscape source image** with consistent natural colors, crisp textures, realistic stream/trees and wide composition; don't merely center-crop the current portrait image and claim genuine wide composition.
4. First horizontal test can use **848×480** (close to 16:9 and matches 480×848 pixel budget; final export should be set to exact 16:9), or **768×432** for exact 16:9 at a slightly lower pixel budget. If resource margin permits, later use **1024×576** exact 16:9 as quality escalation.
5. Keep 81 frames / 16fps / 20 steps / CFG 3.5 and fixed seed initially, so only source image/aspect ratio/camera vary. Avoid simultaneously increasing length and resolution until stable.
6. Stabilize exposure and saturation in source/prompt/post-processing; track frame-to-frame motion speed with metrics. Inspect complete MP4s, not just contact frames.
7. Package any new test as a **single-click BAT** driving the existing local ComfyUI API and saving outputs into the locally synced Nextcloud folder, with true completion checks and failure logs.
8. Only after a stable landscape clip passes should multiple shots / longer running time / audio synchronization for the 2:58 music video be scaled up.

## What has and hasn't been established

**Verified:** Three distinct 81-frame MP4s, each 5.0625 sec, framewise brightness/saturation/edge comparisons, optical-flow and sparse-feature motion, contact sheet visual inspection, and no conspicuous hard final jump in these samples.  
**Not verified:** Which workflow generated the unnamed file `275749.mp4`, whether all three scripts completed in one autonomous session, exact perceptual realism under full-resolution playback, and whether later widescreen tests can run at the proposed resolution on this exact Windows setup. No production video is complete.

## Prior entries

- [Overnight V18.11 pilot](2026-12-05-NOCTERRA_V18_11_OVERNIGHT_CAMERA_PILOT.md)
- [One-click automatic render delivery](2026-12-06-NOCTERRA_V18_11_ONE_CLICK_AUTORENDER.md)
- [First-video review](2026-12-06-NOCTERRA_V18_11_FIRST_VIDEO_REVIEW.md)

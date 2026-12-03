# NOCTERRA V18.9 — Four-Video Quality Evaluation

**Date:** December 3, 2026  
**Result:** **FAIL — shorter one-second clips do not fix temporal quality. Do not extend the current method into longer scenes.**

## Verified source material

The project owner provided four original video renders (all RAW, 880 × 1584 px, 16 FPS):

| File | Frames | Nominal image-frame span |
| --- | ---: | ---: |
| `NOCTERRA_V18_9_SHORT_A_0_TO_1S_RAW_00001.mp4` | 17 | 1.0 seconds |
| `NOCTERRA_V18_9_SHORT_B_1_TO_2S_RAW_00001.mp4` | 17 | 1.0 seconds |
| `NOCTERRA_V18_9_SHORT_C_2_TO_3S_RAW_00001.mp4` | 17 | 1.0 seconds |
| `NOCTERRA_V18_9_LONG_REF_0_TO_2P25S_RAW_00001.mp4` | 37 | 2.25 seconds |

Independent segments, no final joined montage supplied.

## Objective measurements

Measurement procedure: decode every MP4 frame with OpenCV; resize each to 440 × 792; convert to grayscale and HSV/Lab. Compute relative grayscale Laplacian variance (edge-detail proxy), average HSV saturation, mean grayscale luminance, and adjacent-frame SSIM. The metrics are diagnostics, **not absolute perceptual quality scores**, and the end values can be influenced by different scene content, contrast and motion.

| Segment | Final edge-detail retention vs. first frame | Mean saturation first → last | Saturation change | Lowest adjacent SSIM | Lowest SSIM boundary |
|---|---:|---:|---:|---:|---:|
| SHORT A | **41.7%** | 150.41 → 100.30 | −33.3% | 0.3006 | Frame 12 → 13 (0.75 → 0.8125 s) |
| SHORT B | **44.5%** | 145.69 → 101.17 | −30.6% | 0.3333 | Frame 12 → 13 (0.75 → 0.8125 s) |
| SHORT C | **49.4%** | 141.51 → 100.15 | −29.2% | 0.3201 | Frame 12 → 13 (0.75 → 0.8125 s) |
| LONG REF | **60.2%** | 134.53 → 108.77 | −19.1% | 0.3986 | Frame 32 → 33 (2.0 → 2.0625 s) |

Luminance first→last: A 71.25→76.51, B 75.43→77.64, C 73.96→78.47, LONG 80.52→74.47 (8-bit grayscale).

**Strong repeated pattern:** the single worst consecutive-frame discrepancy occurs **four frames before each shot's last frame**, regardless of 17-frame vs 37-frame length. This pattern is consistent with the end-frame-conditioning process forcing a late adjustment, but the exact root cause is not proven. It warrants isolated A/B tests or a change in guidance strategy; avoid assuming the FLF node is solely responsible.

## Boundary discontinuity

Comparison of generated final and initial images:
- SHORT A end → SHORT B start: grayscale **SSIM = 0.736**, MAE = **15.33** gray levels.
- SHORT B end → SHORT C start: grayscale **SSIM = 0.735**, MAE = **15.47** gray levels.

This is not a pixel-identical match and is plainly visible as a sharpness, color, and fine-texture discontinuity in a hard cut. Independent generations do not become seamless by merely sharing nominally related keyframes.

## Visual assessment

- Strongly altered hue/saturation/contrast and texture across shot progression.
- Apparent camera travel is weak: the landscape is mostly held in place with slight scale/reframing, not cinematic forward parallax.
- Specific changes in leaves, water, shadows and sky between frames give an unstable, handheld-like impression even where estimated global affine camera movement is small. This is **content warping / flicker**, not merely easily correctable camera shake.
- Repeating the 1-second generation three times makes recurrent end corrections and fresh saturated starts more obvious, not less.
- The separate 37-frame reference retains more end-frame detail than the 17-frame tests in this run; the experiments do not establish that one-second shots are better.
- Previous V18.8 37-frame RAW tests showed ~65.5% and ~57.6% edge-detail retention; V18.9 long ~60.2% is of similar order. One-second clips did not outperform the longer baseline.

## Decision and next engineering direction

**Stop generating additional 1-second segments under the same V18.9 method.** Do not prepare a 30-second/3-minute chain from these clips.

The project director prioritizes **perfectly smooth, constant-speed, intentional camera motion** and consistent colors/geometry over maximizing AI-generated movement. Two practical paths:

1. **Isolation test:** Render a very short shot with truly identical first/last source image and no intended camera motion, measuring whether the current generation/guidance introduces texture/color changes. Then isolate the influence of FLF control with one change at a time.
2. **Alternative production architecture (preferred if generator remains unstable):** Create stable 3D or depth-assisted 2.5D scene geometry, move the camera along a deterministic constant-speed path, and use AI only for controlled local animations (water, foliage, creatures) rather than letting an image-to-video generator invent the entire camera trajectory independently each second.

Quality gate for any new method: no periodic endpoint snap, stable saturation and brightness, consistent geometry, measured constant-speed camera motion with real parallax, matched neighboring shot boundaries. Use a short proof-of-concept **before** expensive chained GPU renders.

**No new V18.10 patch or GPU render is claimed in this report.** Raw videos were provided in this conversation; no direct upload to Nextcloud is asserted.

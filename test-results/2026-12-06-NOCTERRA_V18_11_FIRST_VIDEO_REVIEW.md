# NOCTERRA V18.11 — First Real Video Review

**Date:** December 6, 2026  
**Evidence:** User-uploaded local file `275749.mp4`, visually reviewed as a nine-frame contact sheet and evaluated with OpenCV. The original MP4 and contact sheet have **not** been uploaded to GitHub. The filename alone does not establish whether the video is A_STATIC, B_PAN_RIGHT or C_ZOOM_IN.

## File properties

- Codec: H.264
- Size: 6,454,043 bytes
- Resolution: **480 x 848 (portrait)**
- Frame rate: **16 fps**
- Frame count: **81**
- Duration: **5.0625 s**

## Visual inspection

Frames 0, 10, 20, 30, 40, 50, 60, 70 and 80 show a bright alien rainforest with a dominant blue planet, stream, flowers and trees. Apparent lateral camera motion moves scenery across the frame. No unmistakable endpoint snap like the one repeatedly seen in the prior SVI/FLF experiments was evident in sampled frames. Trees, rocks and stream remain generally recognizable throughout. The clip is attractive but colors remain highly saturated, somewhat stylized/CG-looking rather than strictly photorealistic.

## Quantitative observations

OpenCV per-frame metrics, subject to the known limitation that camera motion changes composition and thereby edge content:

| Metric | First frame | Last frame | Interpretation |
|---|---:|---:|---|
| Grayscale brightness mean (0–255) | 88.12 | 94.34 | Gradual brightening (~7%) across changing composition |
| Mean HSV saturation (0–255) | 136.80 | 141.60 | Modest increase (~3.5%) |
| Mean absolute grayscale Laplacian | 22.74 | 36.39 | +60% apparent fine-edge energy; importantly **no end collapse** |
| Laplacian variance | 1361.27 | 2950.43 | +117%; sensitive to scene movement, so not an isolated perceptual-sharpness measure |

A coarse Farneback optical-flow check on successive downsampled frames found a moderate per-frame motion magnitude with no conspicuous singular outlier in its 95th-percentile motion statistic (highest 3.46 at the downsampled resolution). This is supporting evidence, **not** a frame-perfect motion-jitter or geometry guarantee.

## Judgment

This is **materially more promising than V18.8 / V18.9** in continuous sharpness and lack of an obvious hard end-frame lock. Do not equate this with a production-ready result. Photorealism and strict mechanically constant-speed camera movement still require evaluation of full-resolution video in motion. Do not claim a finished 2:58 min music video.

## Next controlled test

1. Confirm which camera variant generated the uploaded file from the filename in the user's Nextcloud output folder or `LOGS/NACHTRENDER.log`.
2. Collect the other two videos from the same three-way pilot, if produced. Compare static vs pan vs zoom under the same seed / models.
3. **Critical format issue:** 480×848 is **portrait**, whereas the music video target is **16:9 landscape**. Before lengthening shots, create a properly wide 16:9 source composition (not a blind center crop of the portrait still) and test 848×480 or 832×480 (resolution divisible by 16), 81 frames, unchanged 20 steps / CFG 3.5 / fixed seed.
4. Retain the successful no-FLF Fun Camera branch and slow camera motion; reduce stylized oversaturation in prompts / source art, without changing many other variables at once.
5. Establish first/middle/last-frame pass criteria; only then upscale or batch more scenes. Keep EXE/BAT one-click process, and save actual files to local Nextcloud with fallback and explicit success assertions.

## Test status

**Completed:** MP4 metadata inspection, visual contact-sheet inspection and numerical frame comparisons.  
**Unverified:** Exact workflow variant, source prompt settings used at run time, full overnight A/B/C completion and whether the file lives under the intended Nextcloud location.

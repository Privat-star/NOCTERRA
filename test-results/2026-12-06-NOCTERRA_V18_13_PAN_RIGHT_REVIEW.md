# NOCTERRA V18.13 — PAN RIGHT First Uploaded Video Review

**Date:** December 6, 2026  
**Evidence:** User-uploaded `V18_13_01_PAN_RIGHT.mp4`, visually inspected from nine frames (0,10,…,80) and measured with OpenCV. Original MP4 / frame contact sheet are not uploaded to public GitHub.

## Confirmed technical characteristics
- Codec: H.264
- Resolution: **720 × 1280, portrait** (not final 16:9 landscape)
- 81 frames, 16 fps, **5.0625 s**
- 10,551,904 bytes

## First→last comparison
- Mean grayscale brightness **89.247 → 91.134** (approximately **+2.1%**).
- Mean HSV saturation **129.581 → 126.291** (approximately **−2.5%**).
- Mean absolute grayscale Laplacian edge amplitude **18.269 → 24.306** (approximately **+33%**; movement and changing spatial content influence this metric, so this is not standalone proof of sharpness enhancement).
- Mean frame-to-frame absolute grayscale pixel difference (downsampled 180 × 320): **9.96**; the largest change was the first transition, **12.20**, with no conspicuous terminal spike.

## Motion estimate
Dense Farneback optical flow on downsampled grayscale frame pairs had median horizontal x-components (four 20-transition blocks):
- Frames 0–20: **−0.441**
- Frames 20–40: **−0.404**
- Frames 40–60: **−0.374**
- Frames 60–80: **−0.339**

Vertical medians stayed near zero, meaning the primarily lateral image shift is coherent but **gradually slows** (about 23% decline in this flow proxy). Global motion estimated from this scene is not a calibrated physical camera-speed estimate. Mean overall dense-flow magnitudes per block 0.562, 0.533, 0.497, 0.452.

## Visual judgment
The shot shows a detailed, lush alien rainforest, shallow river, colorful flora, and an enormous planet. Sampled frames demonstrate stable scenery and a gradual pan without the older SVI-FLF last-frame snap. Exuberant color and design still lean toward polished fantasy CGI rather than strict photorealism. Water and foliage motion need full-resolution perceptual review before production acceptance.

## Recommendation for V18.14
1. Keep **Wan2.2 Fun Camera** approach; do not return to SVI endpoint lock.
2. Prioritize a **genuine 16:9 landscape starting composition** rather than using current portrait image cropped, and render 16:9 (e.g. 832×480 near 16:9 or 768×432 exact).
3. Review camera speed easing (pan deceleration) and naturalistic color grading, avoiding multiple simultaneous parameter changes.
4. Only then attempt coherent chained shots using explicit frame handoff and matched exposure rather than assuming independent generated scenes are seamless.
5. Keep one-click local render automation and public code/history, but never publish private input stills or source MP4s on a public repository.

**Status:** One MP4 reviewed; any other V18.13 variants have not yet been provided in this turn. No evidence that a new night batch is fully complete.

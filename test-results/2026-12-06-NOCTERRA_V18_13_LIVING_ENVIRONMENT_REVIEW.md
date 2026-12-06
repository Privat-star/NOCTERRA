# NOCTERRA V18.13 — LIVING ENVIRONMENT Video Review

**Date:** December 6, 2026  
**Evidence:** User-uploaded `V18_13_10_LIVING_ENVIRONMENT.mp4` and comparison JPEG, inspected from the actual MP4 with FFprobe/OpenCV. Source media is private; not uploaded to public GitHub.

## Confirmed media
- H.264, **720 × 1280 portrait**, 81 frames, 16 fps, **5.0625 s**.
- 6,549,146 bytes.

## Frame-by-frame metrics (downsampled 180 × 320; compositional limitations apply)
- Grayscale mean brightness: **89.299 → 85.802**, **−3.92%**.
- Mean HSV saturation: **130.815 → 137.040**, **+4.76%**.
- Mean absolute grayscale Laplacian: **53.928 → 52.945**, **−1.82%**.
- Framewise absolute grayscale difference: median **1.749**; maximum **4.435** on first transition (frame 0→1).
- Farneback mean optical flow in four 20-frame blocks: **0.060, 0.044, 0.045, 0.045** px/frame on 180×320 frame; near-zero median x/y motion. Hence this is essentially a **static-camera** test, not meaningful forward movement.

## Qualitative judgment
- Lush alien-jungle composition, dominant large planet, stream, flowers and trees remain spatially stable; no conspicuous hard SVI/FLF terminal jump or end blur collapse.
- Changes are subtle enough that the scene appears mostly like a gently animated still rather than a convincingly living environment. No reliable evidence of clear naturalistic river current, leaf motion or animals from the broad contact-frame comparison.
- Some exposure darkening and saturation rise are measurable.
- Stylized/fantasy aesthetic remains, rather than true photorealism.

## Next narrative test
- Keep the clip as a **static temporal stability reference**, not the main establishing shot.
- Use slow forward camera movement from previously reviewed V18.13 and a genuine 16:9 horizontal source image.
- For believable animation, design visible water currents, foliage oscillation and pre-existing alien animals in the initial image, with subtle motivated motion prompts; verify individual movements locally rather than relying on a global still-image metric.
- Test **4×~5s** true chained clips. Feed the **actual last frame** of each render as the next first frame, and test the seams before claiming a continuous 20s sequence.
- Reduce test pixel budget if needed but avoid returning to 2.5s FLF clips. Keep accurate output validation and one-click workflow.

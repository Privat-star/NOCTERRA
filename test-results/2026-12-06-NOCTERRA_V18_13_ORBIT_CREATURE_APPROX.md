# NOCTERRA V18.13 — ORBIT CREATURE APPROX real-video review

**Date:** December 6, 2026  
**Evidence:** User-uploaded `V18_13_09_ORBIT_CREATURE_APPROX.mp4`, 81 frames decoded with OpenCV; contact sheet of frames 0,10,20,30,40,50,60,70,80. Source MP4 and contact sheet have not been uploaded to GitHub.

## Metadata
- H.264, **720 × 1280 portrait**, 81 frames at 16 fps, duration **5.0625 s**.
- File size 10,293,182 bytes.

## Results
- Mean grayscale brightness at first/last frame (downsampled 180 × 320): 89.459 → 90.764 (**+1.46%**).
- Mean HSV saturation: 125.034 → 123.306 (**−1.38%**).
- Mean absolute grayscale Laplacian: 52.678 → 49.019 (**−6.94%**). This is sensitive to spatial composition changes and not a clean measure of subjective sharpness.
- Successive frame absolute gray difference median **8.67**, max **10.71** at frame 0→1; no isolated last-frame snap.
- Four successive 20-frame block means of Farneback flow median x: **−0.316, −0.298, −0.291, −0.253** small-resolution pixels per frame. Vertical medians near zero. This confirms dominant **lateral movement slowing down**, not a demonstrated true camera orbit.

## Visual findings
The photogenic fantasy alien jungle and river remain recognizable throughout. Despite the filename and text request, **no animal is clearly present at the start**. A pale, creature-like object appears in the creek late and becomes larger near frame 80. The attempted subject orbit is therefore **not achieved**; there is no subject-centered circular camera arc with persistent creature geometry. Background color drift remains modest and no catastrophic sharpness collapse or SVI/FLF end snap was observed.

## Implication
Camera reliability with Wan Fun Camera continues to improve, but a true orbit of an alien animal requires **the animal in the first frame**, consistent visual anchoring, and a camera-control path compatible with the model's actual controls. An approximate prompt such as 'orbit creature' does not create physical orbit trajectories. Use source-image anchoring first, then motion test.

For the next 15–20s story test, prefer **3–4 clips each at least 5 seconds** rather than reverting to the earlier problematic 2–2.5s FLF clips. Real chaining should feed the *actual final frame of the previous shot* as the next image input, and seam checks should confirm no abrupt speed, exposure or object identity jumps. Pilot resolution may be reduced for faster feedback, but retain high-quality reference settings and avoid claiming short test cuts are seamless.

## Status
Measured and documented. Next test has not been generated or launched on the user's desktop.

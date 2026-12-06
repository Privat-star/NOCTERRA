# NOCTERRA V18.13 — ZOOM FORWARD Review Against PAN RIGHT

**Date:** December 6, 2026  
**Evidence:** The user uploaded `V18_13_02_ZOOM_FORWARD.mp4`, which was framewise decoded and compared with the previously uploaded `V18_13_01_PAN_RIGHT.mp4`. Source videos remain private conversation attachments, **not uploaded to public GitHub**.

## Verified video properties

| Property | PAN RIGHT | ZOOM FORWARD |
|---|---:|---:|
| Codec | H.264 | H.264 |
| Resolution | 720×1280 portrait | 720×1280 portrait |
| Frame count | 81 | 81 |
| FPS | 16 | 16 |
| Duration | 5.0625 s | 5.0625 s |
| Bytes | 10,551,904 | 11,431,247 |

## Framewise metrics

| Metric | PAN RIGHT first→last | ZOOM FORWARD first→last |
|---|---:|---:|
| Grayscale brightness | 89.247→91.134 (+2.1%) | 89.140→91.268 (+2.4%) |
| Mean HSV saturation | 129.581→126.291 (−2.5%) | 131.501→137.618 (+4.7%) |
| Mean absolute grayscale Laplacian | 18.269→24.306 | 19.306→27.299 |
| Average 180×320 frame-to-frame absolute grayscale pixel difference | 9.956 | 9.605 |
| Maximum such difference (transition) | 12.198 (frame 0→1) | 10.500 (frame 0→1) |

Edge metrics rise for both, but visual composition changes mean this does **not** by itself prove actual perceptual sharpening.

Dense Farneback flow estimates on 180×320 grayscale frames suggest:

- PAN RIGHT: horizontal median shifts become less negative across successive 20-frame blocks (−0.441, −0.404, −0.374, −0.339 downsampled pixels/frame); camera-image displacement visibly eases.
- ZOOM FORWARD: per-block mean flow magnitudes are **0.480, 0.498, 0.512, 0.503** downsampled pixels/frame, which is **more consistent across the four segments**; near-zero image-wide median horizontal flow is expected for a roughly centered zoom. The focal expansion can still be uneven despite stable average magnitude.
- For ZOOM FORWARD, no isolated endpoint spike was seen in this pixel-difference diagnostic. This does not guarantee every detail is temporally correct.

## Visual review

Both shots feature the same lush alien rainforest, rock-lined stream, colorful flowers and a large blue celestial body, maintaining broad spatial identity across sampled frames. The zoom-forward shot changes apparent perspective more directly; the pan emphasizes lateral scenery. Neither sampled sequence exhibits the catastrophic detail loss or abrupt SVI-FLF endpoint snap of V18.8/18.9. The content still resembles polished fantasy CGI rather than photorealistic live-action footage.

## Decision

Keep **Wan 2.2 Fun Camera**. Use **ZOOM FORWARD** as an important candidate for entering the landscape, and **PAN RIGHT** for establishing lateral scenic shots. Next iteration priorities:
1. Create a true **16:9 horizontal** composition and render in landscape, not merely convert existing portrait footage.
2. Keep 20 steps / fixed seed / nominally similar slow camera trajectory while investigating framewise saturation drift (+4.7% in ZOOM).
3. Measure camera trajectory stabilization across multiple consecutive segments; new clips must intentionally start with the actual preceding clip's end state if seamless chaining is required.
4. Evaluate remaining night videos if available before undertaking expensive long sequences.
5. Produce one-click BAT orchestration with actual saved-output verification; do not claim remote execution or finished music video.

**Status:** ZOOM FORWARD measured, compared and documented; remainder of batch not verified.

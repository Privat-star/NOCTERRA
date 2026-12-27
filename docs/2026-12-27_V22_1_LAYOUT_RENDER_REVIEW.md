# NOCTERRA V22.1 — Layout to Render, 27.12.2026
## Input and comparison
New upload 311ffa24-0a56-4c72-b5ff-db553aa0aa4a.mp4; compared with V22 024bcf9f-c177-41d9-9252-c523f646dbd8.mp4. The new clip is treated as V22.1 in conversation context. Actual generation settings and whether the revised prompt was applied are not independently verified. Planned change: explicitly keep the camera centered on the unobstructed sandy trail; preserve source trajectory and original look image.
## Measured output
| | V22 | V22.1 |
|---|---:|---:|
| Raster | 1280x704 | 1024x576 |
| Frames / FPS | 144 / 24 | 144 / 24 |
| Duration | 6 s | 6 s |
| Median adjacent gray-frame difference, common 1024x576 raster | 16.34 | 17.70 |
| Near-identical adjacent frames (MAE <0.1) | 0 | 0 |
| Median Laplacian variance per second, common raster | 853.4,877.4,688.5,794.2,731.6,873.4 | 987.3,1073.8,794.4,981.4,870.5,1227.1 |
These metrics are content-dependent, not a proof of perceived sharpness, constant camera velocity or water motion. The different natural raster is a confound; V22 resized for fair approximate comparison, with a small aspect distortion.
## Visual findings
Compared one-second contact sheets and V22.1 frame at 5.85 s. The sandy trail stays clearly visible through the final frame; vegetation still enters foreground edges, but does not cover the trail center. The jungle, turquoise river, pink flowers, blue planet and background waterfalls remain recognizable. No progressive sharpness decline established. Lighting changes as sun comes into view. Cannot establish realistic waterfall animation or constant camera speed from still samples/MAE alone. V22.1 lower output resolution must be addressed and may explain differences.
## Decision
V22.1 is the better candidate for camera framing, not yet a final master. Preserve both clips. Next test: retain successful positive/negative prompt, look reference and camera path; verify actual settings and select 720p or higher available resolution, use a fresh contiguous next segment of the same Blender route with an overlap for comparison. Check whether LTX retains trajectory and look across the seam before extending to 30 seconds; do not assume arbitrary duration support. No repetitive Extend chain or creatures yet; avoid changing several parameters at once. If correction fails, adjust guide geometry, rather than endlessly revise prompt.

# NOCTERRA — Video Guide 02 result, 2026-12-19

Director feedback: the new video is visually the best so far and the director cannot perceive degradation by eye. This is meaningful visual feedback, not proof of mathematical invariance.

**Likely Canny output** e93db4b2-82fd-4e3f-970f-6b804f03e116.mp4 (SHA256 1b8715c4ed5303f28b2b6275a08cc5c3e4951422f299b7444dce6382f32d9717); association inferred from immediately preceding Canny job, settings not independently embedded/verified from file. 98ac75f0-ae9f-404c-ac53-e2a25f5b3413(1).mp4 is byte-identical to prior Depth output. Compare both with original 2afd1164-3922-4741-936a-0aee3805b85c.mp4. Three files: 1024x576, H.264, 24 fps, 193 frames, 8.041667 s each.

All frames decoded using FFmpeg grayscale; five-point Laplacian variance calculated on interior pixels, adjacent frame mean absolute difference. Slight numerical differences vs earlier full-image boundary convention. Visual inspection contact sheet at 0,2,4,6,7.95 s; not realtime playback.

|Metric|Original|Depth|New (likely Canny)|
|---|---:|---:|---:|
|Mean edge-detail proxy|603.92|439.71|579.65|
|First 24 frames|948.71|712.26|805.56|
|Last 24 frames|624.04|387.27|600.76|
|Last/first ratio|65.78%|54.37%|74.58%|
|Adjacent frame mean absolute grayscale difference|16.26|16.23|16.03|
|Maximum adjacent difference|18.79|21.08|18.61|

Relative to Depth, new mean proxy +31.8%, last second +55.1%. New mean is 96.0% of original. Visual: coherent river, trees, planet and rocks; new clip shows crisper foliage at 6–8s than Depth and convincing water in sampled frames. As scene content changes, proxy is not percentage of perceived quality, nor a standalone camera velocity or seam measure. Director's actual playback feedback is decisive for artistic quality. Still a single eight-second clip; no demonstrated long-sequence continuity or independently controlled animal dynamics.

Decision: archive as the preferred LTX visual benchmark, do not repeat Canny with the same input/settings. This positive result does not invalidate the world-first architecture proposal or demonstrate a 180-second continuous movie. Consider using guide-based generation only where it serves a new production capability (e.g. controlled creature insertion into a fixed scene, not recursive Extend). Retain original, depth and new result unchanged. No additional job started.
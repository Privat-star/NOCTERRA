# NOCTERRA V18.12 — Slow Zoom and Alien Creature Real-Video Review

**Date:** December 6, 2026  
**Evidence:** Three user-uploaded MP4s, two copies of slow zoom and one creature clip. Private source videos and contact sheet have not been uploaded to GitHub.

## Integrity / metadata

- `V18_12_04_ZOOM_IN_SLOW_00001_.mp4` and `V18_12_04_ZOOM_IN_SLOW_00001_(1).mp4` have **the same SHA-256** `4682e1501a9407fb4a6dda5d1d8ed65bb9fd75aee11635d128a6f39fb61ddeb7`; they are identical duplicate uploads, not two independent tests.
- Both unique clips H.264, 480×848 (portrait), 81 frames, 16 fps, 5.0625 s.
- Slow zoom size approximately 5.9 MB; creature clip approximately 3.3 MB.

## Sampled visual review

Six frames at indices 0,16,32,48,64,80 were examined from each clip.

### 04 — ZOOM_IN_SLOW

An alien rainforest scene with trees, a stream, flowers and a large blue planet exhibits comparatively smooth slow magnification. Large scene elements remain recognizable, no obvious previous FLF endpoint snap. The whole composition remains stylized bright fantasy imagery rather than full photorealism.

- Grayscale brightness mean: 88.410 → 93.774 (+6.1%)
- HSV saturation mean: 137.684 → 136.920 (~−0.6%)
- Mean absolute grayscale Laplacian: 22.731 → 37.712 (changing content and magnification influence this metric)
- On 120×212 grayscale scale, maximum successive frame difference ~8.63 around frame 66; no extreme isolated step discontinuity.
- Mean optical-flow magnitude in successive 20-frame blocks ~0.251, 0.247, 0.263, 0.269 downsampled pixels/frame. Do not equate this with ground-truth physical constant velocity.

### 05 — ALIEN_CREATURE

A turquoise/blue long-necked, long-legged alien animal emerges near the lower-right/center-right foreground of the same rainforest. It is not present at frame 0, small but recognizable around frame 16, and substantially larger by frame 80. The creature maintains a broadly recognizable head, neck, torso and legs late in the clip; significant birth/growth/morphing means **it does not yet look like a naturally continuously present animal walking into frame**. Prompt-only creature injection has worked in producing a recognizable creature, contrary to earlier uncertain expectations.

- Grayscale brightness mean: 87.624 → 86.231 (~−1.6%)
- HSV saturation mean: 139.840 → 144.154 (+3.1%)
- Mean absolute grayscale Laplacian: 22.436 → 28.541 (again composition dependent)
- Max downsampled successive-frame mean pixel difference ~4.86 at first transition; little image-wide camera motion.
- Mean optical-flow magnitudes per 20-frame segment ~0.072, 0.068, 0.083, 0.048, consistent with nearly static camera and localized activity.

## Interpretation

- **Success:** The Fun Camera workflow can create an explicit alien creature from a text request even when the start image lacks it. It is a milestone for creature content.
- **Not production-ready:** Creature growth/appearance is temporal morphing. For realistic animal behavior, prepare a true 16:9 photorealistic start image **with the creature already in the scene**, and ask the model for subtle anatomically consistent breathing/head/leg motion or an animal entering from outside the edge with a visible coherent trajectory.
- If the creature is already in the initial image, the model has a fixed appearance/position reference for continuity. Keep static or very slight camera motion at first.
- Zoom is stable enough to keep as an alternate camera movement, but exposure drift ~6% should be addressed.
- Both tested videos are portrait, whereas the requested final music video is 16:9 landscape. Next scene tests should use genuinely wide starting compositions and horizontal video settings.
- A five-second clip is not evidence that the full 2:58 music video has been assembled.

## Next controlled comparison

Render two or three 16:9 clips from a shared photo-real source: static creature-in-scene (first-image anchored), slow lateral pan and slow forward movement. Assess creature geometry, temporal coherence, camera velocity and color drift; do not generate long overnight sequences before meeting these criteria.

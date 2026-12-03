# NOCTERRA

**Photorealistic AI filmmaking with controlled short-form video generation.**

NOCTERRA is an experimental, open-source AI cinema project focused on creating coherent cinematic sequences with **ComfyUI**, **Wan 2.2 Image-to-Video**, and **SVI v2 Pro FLF**.

Our creative direction is an atmospheric alien world: unfamiliar creatures, lush extraterrestrial jungles, cinematic lighting, and carefully planned camera movements.

## The challenge

Producing a beautiful individual frame is relatively easy. Maintaining that quality during movement — and across several connected clips — is considerably harder.

The project focuses on:

- **Consistent visual detail:** sharp foliage, surfaces, and fine textures from the first frame to the last.
- **Controllable action:** character placement, head and eye direction, movement timing, and camera paths.
- **Seamless continuity:** consistent subjects, lighting, and motion across clip boundaries.
- **Repeatable workflows:** documented models, prompts, settings, seeds, keyframes, tests, and version history.
- **Practical automation:** one-click Windows/Python launchers for local ComfyUI workflows.

## Current development approach

We are testing short segments of approximately **2–2.5 seconds at 16 FPS**, with explicit **first and last keyframes**. Longer scenes will be assembled only after individual shots demonstrate acceptable temporal and visual consistency.

This is an experimental method, **not yet a proven solution**. Early tests showed substantial detail loss toward the end of generated footage. Each release is evaluated against that failure mode.

| Version | Focus | Status |
| --- | --- | --- |
| V18.6 | Longer multi-scene continuity | Significant late-stage loss of fine detail |
| V18.7 | Two short sections with three keyframes | Rendered; continuity structure worked, but sharpness deteriorated |
| V18.8 | Independent 37-frame shots with sharper target keyframes | Rendered and analyzed; improved detail retention, but temporal discontinuities and weak camera motion |
| V18.9 | Three 17-frame shots vs one 37-frame reference at matched camera speed | Rendered and analyzed; **failed**: sharpness/color pulsing and visible segment discontinuities |
| V18.10 | DepthFlow deterministic 5-second parallax camera pilot | One-click package and source code prepared; first user render pending |

See the [V18.9 render evaluation](test-results/2026-12-03-NOCTERRA_V18_9_RENDER_EVALUATION.md), [V18.9 camera stability experiment](test-results/2026-12-03-NOCTERRA_V18_9_CAMERA_STABILITY_AB_TEST.md), [V18.8 frame-level quality analysis](test-results/2026-12-03-NOCTERRA_V18_8_VISUAL_QUALITY_REPORT.md), [V18.8 technical report](test-results/2026-12-03-NOCTERRA_V18_8_AUTOSTART_UND_MANIFEST.md), and [V18.7 analysis](test-results/2026-12-03-NOCTERRA_V18_7_VIDEOAUSWERTUNG.md).

## Technical baseline

- **Generation:** ComfyUI Desktop, Wan 2.2 I2V 14B, SVI v2 Pro FLF
- **Test frame rate:** 16 FPS (no frame interpolation)
- **V18.8 test:** two independent shots, 37 frames per shot
- **Test outputs:** RAW and lightly detail-enhanced versions
- **Evaluation:** frame-level visual inspection and quantitative sharpness indicators, interpreted with their limitations

## Documentation language

**English is the default language for the public repository**, including README files, technical reports, release notes, issues, and development logs. Historical German notes may remain in the Git history; implementation identifiers and original filenames are preserved for reproducibility.

## Media and privacy

Project videos, reference images, and source audio are stored separately from this repository. Large media assets are not automatically published to GitHub. Do not commit credentials, private share links, personal information, or other sensitive material.

**Community contributions, technical feedback, and reproducible test results are welcome.**

## Camera stability research

A [December 2026 source-backed research report](research/2026-12-03-VIDEO_CAMERA_STABILITY_OPEN_SOURCE_RESEARCH.md) examines a likely FLF final-latent discontinuity, Wan2.2 Fun Camera Control, deterministic DepthFlow camera paths, and other open-weight video models. **No production solution is considered validated until rendered and measured on the target workstation.**

- [V18.10 DepthFlow stability test](research/2026-12-03-NOCTERRA_V18_10_DEPTHFLOW_PILOT.md) · [One-click source files](tools/depthflow_v18_10/README.md).

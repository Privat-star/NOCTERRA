# NOCTERRA V20.0 — World-first production decision
Date: 2026-12-19. Status: architecture recommended; not implemented or rendered.

## Evidence and scope
Reviewed the available conversation and recovered prior project context, the latest 100 commit entries, selected substantive commit reports and primary result files, plus the existing December 19 retrospective (which previously retrieved 58 Markdown files and identified 103 commits; first recorded repository commit December 2). October/November history and all original media cannot be independently verified from the accessible archive. No new measurement of historical MP4s here.

- [Earlier anti-regression review](2026-12-19_RETROSPEKTIVE_ANTIREGRESSION.md): Wan/SVI FLF, camera-conditioned Wan, DepthFlow startup pilot, Pika H3 FL2VA, 2D/2.5D anchors, AMUSE. Short shots, end-to-start chaining and sharpening were already tried.
- [V18.15.1 actual 30-second test](../test-results/2026-12-07_V18.15.1_COMPLETE.md): 486 frames at 16 fps, six linked scenes; limited spatial advance, late softness, unstable creature anatomy.
- [V18.12 actual creature test](../test-results/2026-12-06-NOCTERRA_V18_12_ZOOM_AND_ALIEN_CREATURE.md): recognizable creature produced, but morphing/growth instead of coherent entry.
- [LTX native Extend](../test-results/2026-12-19_LTX_DESKTOP_EXTEND02_NATIVE576_ANALYSIS.md) and [rolling context](../test-results/2026-12-19_LTX_DESKTOP_EXTEND03_ROLLING_CONTEXT_ANALYSIS.md): plausible continuity and no isolated hard boundary in frame-difference proxy, but detail degradation, source end changes and recursive softness. At matched time near the original 8-second boundary, edge-detail proxy was 44.8% of original. Index is not perceptual quality percentage.
- [Drone](../test-results/2026-12-19_LTX_DESKTOP_DRONE01_ANALYSIS.md): plausible motion, too high, no image input visible.
- [Depth Guide](../test-results/2026-12-19_LTX_DESKTOP_GUIDE01_ANALYSIS.md): mean edge-detail proxy 438 vs 602 for original, ~27% lower. Useful visual guidance, not a validated quality-preserving method.
- [Canny Guide](../test-results/2026-12-19_LTX_DESKTOP_GUIDE02_STARTED.md): already launched; outcome not available. Archive/evaluate once, no additional same-class test merely because a different seed or parameter exists.

## Decision
Stop serial whole-frame diffusion as the primary production architecture. It has not demonstrated the required 180-second continuous journey. Do not equate this evidence with mathematical impossibility or a claim that all AI video tools fail. Retain the successful short clips as references. No further Wan/Pika/AMUSE/LTX I2V/FLF/Extend repeats; no more 2D transforms disguised as new perspectives. The fixed 3D scene direction was already proposed on December 3, but no successful complete persistent 3D world render is documented.

## New production architecture: persistent, editable 3D world
Use Blender (free/open source), real terrain mesh, a distinct winding path and watercourse, instanced foliage, physical materials, lights, animated water surface/foam and local waterfall simulation where practical. The existing NOCTERRA artwork becomes art-direction reference, not a flat image to stretch or a promise of exact reconstruction. Build or generate true scene assets once, import and reuse them. AI image-to-3D is optional and separate from the video dependency; NVIDIA documents a Windows TRELLIS.2 workflow at recommended 24 GB VRAM, requiring driver/dependency/model access validation. WorldGen is a research candidate for a static environment out of an image, not the primary architecture and not yet tested; do not install large experimental models simply to look for solutions. AI mesh assets require geometry cleanup, materials and rigging before animation. Animal motion uses persistent meshes with bones/animation paths; no generative spontaneous anatomy. AI may assist design/texture or tightly controlled secondary effects; do not regenerate final whole frames recursively.

Camera is explicitly evaluated along one arc-length-sampled trajectory, moderate constant intended speed except authored changes; stable horizon, direction and lens. At 24 fps and 180s, deliver 4320 frames at 1920x1080. Render independently to image sequences, resumable frame ranges of the same scene/timeline without clip generation seams. Preserve seeds for any stochastic simulation and bake caches across the entire relevant interval. Blender can render from command line. 24GB VRAM/64GB RAM are plausible for suitably optimized scenes but real render time and asset memory are unknown. No promise of a photorealistic match or faster total time.

## First production milestone (proposed, not an already completed render)
V20.0 — create a small 15–20m physical jungle river corridor with a winding path, rocks, foliage, water cascade, blue planet backdrop, cinematic light. First produce a few beauty stills at actual camera positions (start/mid/end) to approve art direction before animation. If the scene fails visually, improve assets/materials rather than installing another video generator. Then render 8 seconds, 24 fps, 192 frames, 960x540 draft (~16m at 2 m/s, subject to director review), and one visible animated local creature if practical or in the immediate next milestone. Water movement must come from actual scene animation/simulation, not pixel warp of an existing video. Verify static geometry, camera speed and parallax, continuous water, animal identity/anatomy, no jumps, and actual render time. Compare 2–3 stills in Full HD. Only after visual approval extend the SAME world to 30 seconds; then plan 3 minutes with story beats. Do not trade photorealism for a merely technical demo without explicit agreement.

## Automation and documentation
Use a named top-level folder for each ZIP, a versioned .blend plus Python generator and one-click .bat, local assets, settings, log and frame sequence. Preflight GPU, disk, install paths; keep prior software unchanged. No new software installed or render started by this decision. The old project remains intact. No private images, video, audio or credentials published.

## Sources
- Blender camera path: https://docs.blender.org/manual/en/4.5/animation/constraints/relationship/follow_path.html
- Blender command-line rendering: https://docs.blender.org/manual/en/latest/advanced/command_line/render.html
- Blender fluid simulation: https://docs.blender.org/manual/en/5.0/physics/fluid/introduction.html
- Blender GPU rendering: https://docs.blender.org/manual/en/5.1/render/cycles/gpu_rendering.html
- Blender license: https://www.blender.org/about/license/
- CC0 assets: https://polyhaven.com/de/license
- Optional image-to-3D: https://github.com/NVIDIA/NVIDIA-GenAI-Creator-Toolkit/tree/main/workflows/08-image-to-3d and https://github.com/microsoft/TRELLIS.2
- Optional static scene research: https://github.com/ZiYang-xie/WorldGen

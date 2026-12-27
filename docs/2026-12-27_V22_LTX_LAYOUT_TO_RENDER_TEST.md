# NOCTERRA V22 – Blender → LTX Layout to Render

27.12.2026. Status: first hybrid render queued/running per user and screenshot; output evaluation pending. Do not mark as successful yet.

## Prior work
- Blender V20.2: 30-second continuous camera path, 720 frames @24fps, 46.877 m, measured mean speed 1.56475 m/s.
- V21: detailed procedural landscape, GPU render starters. Local render completed `NOCTERRA_V21_6s_0001-0144.mp4`, 1920x1080, 144 frames, 24fps, 6 seconds. Visual quality rejected, user reported ruckling. Use as layout/motion guide only.
- Prior documentation: `docs/2026-12-27_V20_2_BLENDER_MOTION_TEST.md`, `docs/2026-12-27_V21_BLENDER_JUNGLE.md`, `docs/2026-12-27_V21_LOCAL_RENDER_REVIEW.md`.
- Guide file retained in ChatGPT Library under exact filename. V21 Blender ZIP and render previews retained in Library; scripts in `blender/V21/`. Original image remains with user; not copied into GitHub here.

## V22 settings, from screenshot and prior instructions
- Workflow: Layout to Render
- Layout input: V21 6-second Blender MP4
- Look Image: original NOCTERRA jungle reference showing sand trail left, river right, pink plants and giant blue planet
- Model: LTX 2.5 Fast
- Resolution: 720p
- Frame rate: 24 fps (shown in job header)
- Audio: Off
- Style strength: 1.00
- Seed: 42

### Prompt
A continuous cinematic forward camera flight through a photorealistic extraterrestrial tropical rainforest, matching the reference image. Preserve the exact camera trajectory and spatial layout of the source video. Lush exotic vegetation, intricate leaves, pink orchids, natural moss-covered rocks, a sandy winding jungle trail, crystal clear turquoise flowing water, dynamic waterfalls with moving foam and realistic reflections. A magnificent giant blue alien planet visible through the forest canopy. Consistent lighting, natural colors, sharp fine textures, realistic depth and stable environmental geometry throughout the entire shot.

### Negative prompt
Low-poly graphics, cartoon, videogame appearance, plastic vegetation, artificial rocks, frozen waterfalls, blurry textures, flickering, camera shake, abrupt cuts, morphing, distorted geometry, loss of detail.

## Observations
Initially, button was Download and generate, estimated additional 1.2 GB LoRA, gated access notice. Later screenshot showed Generate (about five minutes), one queued job and pending result. User reports generation started automatically without pressing Generate and ETA about four minutes. Possible continuation of previously queued download-and-generate action, not confirmed. Wait for result; do not start a duplicate job.

## Acceptance criteria
- Visual similarity to original reference, not synthetic Blender graphics.
- Continuous camera motion and no cuts or mid-clip jumps.
- Stable landscape geometry and texture detail from beginning to end.
- Animated river, small and distant waterfalls with visible water movement.
- Assess temporal quality and output metadata before deciding whether to increase resolution or extend.
- No creatures in this diagnostic pass. Do not repeat previous extension test or change multiple parameters before reviewing this output.

## Backup status
Text settings and prior code are in GitHub; local program/model files and unfinished output not backed up by this commit. Final video will be evaluated and recorded after completion.

# NOCTERRA V20.2 — 3D motion blockout

27.12.2026. Windows host Hyper-Game-Pc was reachable but direct file creation was read-only; generated in separate Blender 4.3.2 CPU environment. Existing local project untouched.

## Results
- Generated scene with sandboxed procedural assets, 720 frames at 24 fps, a single continuous camera, 46.877 m path.
- Frame-to-frame speed measured min 1.56449, max 1.56486, mean 1.56475 m/s.
- Cycles previews frames 1 and 481 rendered on CPU at 33%, 24 samples; build initially hit unavailable OpenImageDenoise in cloud, fixed by disabling denoising only for CPU preview.
- Saved and reopened GPU-ready .blend: Cycles GPU, 64 samples, 1920x1080 at 50%, frame range 1–720, 24 fps. Local GPU render not tested.
- Verified animated material drivers for river, foam and cascade (texture animation, not fluid sim).
- Workbench preview rendered with every second frame: 360 images, 12 fps, 30.000 seconds, 384x216 internal, brightened/upscaled to 768x432. MP4 decoded successfully; ZIP integrity passed.
- Library deliverables: NOCTERRA_V20_2_Blender_30s.zip (named top-level folder), NOCTERRA_V20_2_Kamerafahrt_30s.mp4.

## Limitations and next steps
Blockout only, no photorealism; original Nocterra start image not reconstructed. No evidence yet of realistic water motion or full quality Cycles animation. Next: replace placeholder foliage and geometry with detailed original assets, improve waterfall materials, render representative high-quality frames and a short segment before extending to 180 seconds. Preserve verified camera path. Do not equate smooth camera math with final video visual quality.

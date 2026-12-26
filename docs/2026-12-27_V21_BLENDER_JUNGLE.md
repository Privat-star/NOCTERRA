# NOCTERRA V21 — 27.12.2026

Windows host detected, still read-only despite user permission. Blender executable verified H:\NOCTERRA\Blender\blender.exe. Built in cloud Blender 4.3.2, CPU only. Existing local project untouched.

- Replaced placeholder tree crowns, roots and rocks with procedural leaf blades, trunks, fern assets, basalt meshes, orchid flowers and animated foam. Original camera positions retained; view direction adjusted slightly toward river. Camera speed min 1.56449 max 1.56486 m/s, mean 1.56475. 720 frames @24 fps. GPU scene configured 1920x1080 100%, Cycles 64 samples denoise. Verified reopen and no external images. 2799 objects before final bank repair.
- 960x540 draft rendered 32 s; first pass too dark. Lighting/camera adjusted, 1920x1080 CPU still rendered 3m17s 20 samples without denoise. Visual inspection found overlapping banks, unrealistic water. Final repair replaced overlapping bank strips, corrected shader; 960x540 corrected preview rendered 31.55 s, visibly cleaner banks. Image still resembles stylized CGI, not final photoreal. Water animated procedurally, not a fluid simulation.
- 24fps H.264 MP4 encoding verified with 2 frames at 96x54; no full 24fps quality animation rendered in cloud. RTX GPU mode and batch file prepared but not executed locally due read-only access. Direct local path integrated into 6s / 30s start scripts. No persistent system settings changed.
- Library saved ZIP with named top-level folder: NOCTERRA_V21_Blender_FullHD_24FPS.zip; stills FullHD (prior to bank repair) and corrected preview. ZIP integrity verified.
- Next: use photorealistic 3D vegetation/rock assets, water surface design, and render 6 seconds at Full HD on RTX 4090 before evaluating 30s. Do not equate spatial motion control with final image realism.

# NOCTERRA – MotionTrack Schnitt 01 (2026-12-20)

- DaVinci Resolve project `NOCTERRA_MotionTrack_Schnitt_01`, timeline `NOCTERRA_Anschluss_01`.
- MT01 `ffe82261-b9d6-48e9-87fc-8f0a008dd40d.mp4`: frames 0–93; MT02 `067fac97-80d2-4bc1-bd96-d3c433321924.mp4`: all 145 frames. Direct cut, no crossfade, no audio.
- Verified export `NOCTERRA_MotionTrack_Schnitt_01.mp4`: H.264, 1024x576, 24 fps, 239 frames, 9.958333 s, 8764929 bytes.
- Cut at 3.916667 s. Adjacent-frame SSIM (scaled 512x288): pairs immediately before cut ~0.969–0.971; cut pair 0.949052; first following pair 0.998756; then 0.994476, 0.992406, 0.991909 and declining as motion resumes. Thus scene match is good but a small visual discontinuity and motion restart remain possible. SSIM does not establish perceptual sharpness or fully seamless motion. Real-time visual approval pending.
- Next: use a pre-braking frame of MT02 as next MotionTrack anchor, not its near-stationary ending; retain native resolution and the original files. Verify speed continuity before increasing quality or introducing creatures.

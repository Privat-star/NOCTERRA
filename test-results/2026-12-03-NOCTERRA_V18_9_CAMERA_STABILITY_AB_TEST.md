# NOCTERRA V18.9 — Controlled Camera Stability & Short-Clip Flicker Experiment

**Status (2026-12-03): Package created and validated offline; user GPU render not yet performed/verified.**

## Why this test

The V18.8 four-video evaluation found an improvement in edge-detail retention relative to V18.7, but camera motion was too close to a flat zoom, SHOT_01 had a late-frame discontinuity, and the two independently generated shots did not share an identical boundary. The project director specifically rejects handheld/walking-camera jitter, periodic quality pulsing and unrequested acceleration/deceleration.

**Camera specification:** Smooth, stabilized, constant-speed motion with no bobbing, micro-jitter, snap zoom, sudden reframing, or undesired speed changes. Faster movement is only allowed when explicitly storyboarded.

The director also correctly identified a possible failure mode of using extremely short (~1-second) FLF segments: frequent endpoint realignment may cause repeated brightness, sharpness or geometry changes. V18.9 therefore tests short segments as an **experiment**, not as a preapproved production method.

## Four independent generation branches

| Clip | Frames | 16-FPS frame intervals | Keyframe times | Intended motion speed |
|---|---:|---:|---|---|
| SHORT_A | 17 | 1.00 seconds | t=0s → t=1s | constant |
| SHORT_B | 17 | 1.00 seconds | t=1s → t=2s | constant |
| SHORT_C | 17 | 1.00 seconds | t=2s → t=3s | constant |
| LONG_REF | 37 | 2.25 seconds | t=0s → t=2.25s | same constant speed |

There are five independent image files, with camera positions at t=0, 1, 2, 3 and 2.25 seconds. The 17-frame chain is **not automatically concatenated**: the final generated frame of one clip need not exactly match the first generated frame of the next. Those seams are to be evaluated explicitly.

### Controlled keyframe track

The same sharp source frame used in V18.8 is transformed in 2D for a reproducible test:

- Image scale: `1 + (0.03 / 2.25) × t` (t measured in seconds).
- Image translation: `x = -(17 / 2.25) × t` px; `y = -(22 / 2.25) × t` px.
- Both the 17-frame and 37-frame branches reference the **same nominal camera velocity**.
- This is a geometric/FLF behavior experiment, **not real 3D parallax or final-production camera motion**.

## Retained V18.8 configuration

- Local ComfyUI Desktop; Wan 2.2 I2V 14B fp8 high/low; SVI v2 Pro FLF HIGH/LOW LoRAs.
- Two 15-step advanced samplers; Euler/simple; CFG 3.5.
- 16 FPS, 1.33 MP, no RIFE frame interpolation.
- RAW-only H.264 MP4 outputs, CRF 8; **no output sharpening**.
- SHORT_A and LONG_REF use the same fixed sampling noise seed. Other short segments use independent fixed seeds.

## One-click Windows package

`NOCTERRA_V18_9_EIN_KLICK_PAKET.zip` (15,255,423 bytes)  
**SHA-256:** `d3a8e9ca11622a77c327446e6841438562825a087d9db32e45d5ca75a6f5730a`

The user runs **`00_NOCTERRA_V18_9_STARTEN.bat`** once. It invokes `NOCTERRA_V189_AUTO_START.py`, installs and SHA-256-checks all five images, locates the local ComfyUI API, checks model/node/mandatory inputs, submits the JSON prompt and records its queue ID. The script protects against queuing the same running job twice. A manual ComfyUI workflow is included as fallback.

Files included: one BAT, one Python launcher, one ComfyUI graph JSON, one API JSON, five PNG keyframes, one montage preview, SHA-256 manifest, German/English instructions and technical notes.

**Predicted local destination** (when user's ComfyUI output mapping remains unchanged): `Nextcloud/Nocterra/NOCTERRA/V18_9`. This is not a claim that the assistant directly uploaded anything to Nextcloud.

## Validation performed

- Python starter successfully compiled.
- Python JSON parser accepted both API and UI workflows.
- API graph contains **46 nodes** and four separate `WanImageToVideoSVIProFLF` branches (17, 17, 17 and 37 frames), with four distinct video output nodes.
- UI graph contains **49 nodes, 59 validated inter-node links**, five distinct input images and four shot/output nodes, using the existing working V18.8 subgraph definition.
- Package CRC ZIP test passed.
- A simulated local ComfyUI HTTP server accepted one prompt with the correct 17/17/17/37 lengths; five images were installed and verified.
- A second launcher call correctly detected an existing queued prompt and did not enqueue a duplicate.

**Limitations:** No live GPU generation or output-quality assessment has yet happened. The node constraints and available model files will be re-checked by the starter on the real user's ComfyUI installation.

## Next measurable acceptance criteria

1. For each clip inspect the full sharpness curve (RAW), not only the first/last frame.
2. Measure adjacent-frame optical-flow direction, speed mean and jitter variance.
3. Inspect the last frames for abrupt FLF correction; particularly compare the last 2–5 frames of each independent shot.
4. Quantify color, brightness, sharpness and geometry differences between SHORT_A→B and SHORT_B→C.
5. Check whether a repeated 1-second exposure/texture/sharpness pulse would be visible at normal playback speed.
6. If 1-second shots look sharper but introduce periodic flicker or speed variation, **do not adopt them**. Favor 37-frame shots or a geometry/depth-guided camera renderer instead.

## Security / publishing

No credentials, personal contact details, private share links or tokens belong in this public report. Large videos and images remain in the local/Nextcloud project archive. The GitHub report documents the package, its manifest, tested design and limitations.

### References

- [Wan SVI2 Pro FLF extension](https://github.com/Well-Made/ComfyUI-Wan-SVI2Pro-FLF) — FLF end-frame-conditioning node.
- [V18.8 frame-by-frame evaluation](2026-12-03-NOCTERRA_V18_8_VISUAL_QUALITY_REPORT.md).

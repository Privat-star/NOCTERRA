# NOCTERRA Pika H3 Flex FL2VA — Test 03 video review (2026-12-10)

## Artefacts
User-supplied actual output `NOCTERRA_PIKA_FL2VA_5M_00001_.mp4`, reviewed locally; private video not committed as a public binary.
ComfyUI log supplied separately: `Prompt executed in 119.17 seconds`; sampling 6 steps in ca. 25 seconds. Successful output.

## Probe
- H.264 video 832 × 480, 24 FPS, 124 frames, duration 5.166688 seconds, 5,770,489 bytes.
- AAC audio present.
- Timeline extracted and reviewed in contact sheet: 0.00–5.00 seconds every 8 frames.
- Frame comparison every 2 frames over 2.50–3.50 s.
- Grayscale mean absolute neighboring-frame differences: median 13.56; single-frame maximum 18.20 at frame 1. Rapid spatial reconfiguration includes cluster near frames 68–76 (ca 2.83–3.17 s), and high fluctuations frames 77–98. These statistics **do not objectively prove a literal splice**; human-perceptual event is a geometric scene transformation.

## Findings
1. The beginning and ending landmarks differ: trunk positions, riverbank, rock geometry, the arrangement and scale of flora, waterfall background and the planet's perspective. The target image was independently AI-generated rather than truly reprojected from a fixed scene.
2. In the first half, movement looks like a mild forward glide. Roughly 2.75–3.1 seconds, several scenery elements transform substantially to force arrival at the other target composition. This appears as a hard jump/cut.
3. Detail quality is limited by 832×480 input/output and 6-step LCM model; motion blur/compression is secondary. Improving pixel dimensions alone cannot resolve geometric continuity.
4. The model delivered a 5.17 s valid clip quickly in 119.17 s wall clock on local RTX 4090, with dynamic VRAM/CPU offloading. No cloud credits.

## Recommended next controlled experiments
### Test 04A: continuity-first
- Reuse the SAME original beginning frame.
- Build a new end frame by geometrically coherent view synthesis (depth-based projection with occlusion inpaint or a 3D scene), not an independently redrawn image. If no such view exists, choose conservative crop/scale perspective and label it a zoom control, **not** five metres of real translation.
- Keep 5 s, 24 FPS, same Pika FL2VA model, sampler LCM 6-step sigma schedule; compare only changed endpoint, not 4 variables simultaneously.
- Prompt: `The scene is one continuous physical camera move forward along the left path. The exact same distinct trunk, rock banks, fern clumps and distant waterfall must persist. No object redistribution, no morphing, no sudden change of perspective at midclip. Match the first and last keyframes while preserving all landmarks in-between. Stable lighting and smooth parallax.`
- Prioritize continuity before resolution.

### Test 04B: quality-only
- Use validated better matching keyframes from 04A.
- Increase from 832x480 to 1024x576 (dimensions divisible by 32), target 5 s, 24 FPS; keep LCM six-step schedule for meaningful comparison. Expect more compute/VRAM, not guaranteed fidelity.
- A separate 12-step alternative needs properly tuned sigma sequence and sampler/LoRA validation. **Do not** naively double step count on an LCM six-step distilled model and assert quality improvements. Compare scientifically to 6-step baseline.

### Post-processing optional
- Mild sharpening/denoising or high-quality upscale and frame interpolation can improve perceived sharpness and playback, but **cannot repair** hard structural jumps. A crossfade would only hide the problem superficially.

## Next decision
Run 04A first (continuity) before 04B (resolution). Keep 03 results; do not overwrite. Capture new render ID, runtime, first/last frame and side-by-side.

## Limitations
Quantitative exact walking distance in metres cannot be derived from independently generated images. Visible continuous motion is the proper test target; a literal jump remains possible until tested.

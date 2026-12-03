# NOCTERRA V18.10 — Practical Next Step After V18.9

**Status, 2026-12-03:** One-click Windows test package created and ZIP-validated; no actual user-side GPU or scene-render outcome is claimed.

**Reason to change methods:** V18.9 RAW segments had a repeated endpoint mismatch and saturation reduction. Their worst individual-frame discontinuity recurred about four frames before the end. Multiple independently generated FLF segments cannot meet the director's constant-speed, no-wobble, no-color-pumping standard under the tested conditions.

## Hypothesis

A deterministic camera path applied to **one fixed source image** via depth-based geometry will eliminate the generative *frame-to-frame hallucination* of color and fine textures. It can still exhibit parallax artifacts (holes, stretching near foreground foliage) and cannot generate real three-dimensional unknown surfaces or independently animated creatures. This is a stability **proof of concept**, not a final filmmaking pipeline.

## Implementation

- Pilot ZIP: `NOCTERRA_V18_10_DEPTHFLOW_EIN_KLICK.zip`.
- ZIP SHA-256: `c3172ef0313e09324a2254a6150a7d5ff0aa63282dede50dbeb92ab77d50b9d6`.
- Source: verified high-detail **V18.8 START** keyframe, 880×1568 px, SHA-256 `a81791c72e9a3c2ec56877125fddbc65e980b13ef413c3d9177cd32dd7c54e29`.
- Dedicated third-party open-source DepthFlow v1.0.1 installation into a fresh Python virtual environment (not the existing ComfyUI environment), with FFmpeg provisioning via imageio-ffmpeg.
- Video: **one five-second MP4 at 16 FPS**, same portrait resolution.
- Path: normalized time \(t\in[0,1]\), constant projection and camera zoom, camera offset \(x=-0.045+0.090t\), \(y=-0.012+0.024t\); no acceleration/easing/oscillation. Smooth *virtual offset* is not a guarantee of linear physical camera velocity in a reconstructed world.
- Writes into the user's locally synchronized Nextcloud Nocterra folder when it exists; no assistant-side direct Nextcloud upload is claimed.
- Python scripts, BAT, sample image, instructions and SHA manifest are bundled in the ZIP. Source Python and instructions are mirrored separately under [tools/depthflow_v18_10](../tools/depthflow_v18_10/README.md).

## Validation

- Syntax check of the Python scripts.
- A lightweight mock DepthScene validated that camera offset at time t=0.5 is the arithmetic midpoint of offsets at t=0 and t=1.
- ZIP content tested with its CRC.
- Not run on the user Windows PC or a DepthFlow GPU renderer; possible installation / driver / first-time model-download errors remain.

## Decision rule

**If** the five-second video is stable but parallax is visibly artificial, prefer it for limited establishing shots, and proceed to a small Wan Fun Camera test for live, model-generated movement. **If** DepthFlow fails to maintain image texture/geometry, stop and inspect the specific failure before any new large batch.

## External references

- [DepthFlow](https://github.com/BrokenSource/DepthFlow)
- [Installation](https://depth.tremeschin.com/get/pypi/)
- [Animation](https://depth.tremeschin.com/docs/animation/)
- [Camera projection](https://depth.tremeschin.com/docs/camera/)

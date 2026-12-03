# NOCTERRA — Open-Source Video Stability and Camera-Control Research

**Research date:** December 3, 2026  
**Project environment:** Windows 11 / ComfyUI Desktop / NVIDIA RTX 4090 24 GB / Wan 2.2 I2V A14B FP8 high+low / SVI v2 Pro FLF / 16 FPS.  
**Director's absolute priorities:** Smooth constant-speed camera motion (no handheld wobble, bobbing, unrequested changes of speed), stable scene geometry and colors, high detail retention, invisible segment seams, free/local execution, practical one-click launchers.

## 1. Strong technical finding: hard-locked final latent slots

Source: https://github.com/Well-Made/ComfyUI-Wan-SVI2Pro-FLF/blob/main/nodes.py

The class `WanImageToVideoSVIProFLF` explicitly calls its ending behavior **FLF-style hard lock**. It computes `total_latents=(length-1)//4+1`. With end samples enabled, the node copies the final `end_t_fix` latent slots into `image_cond_latent[:, :, -end_t_fix:]` and sets their concat mask to zero, marking them as fixed during sampling. The same source documents that Wan uses a temporal stride of 4 frames/latent slot. Exact relevant portions: source file lines ~865–890, ~1065–1080, ~1180–1226, ~1251–1276.

The V18.8 and V18.9 videos empirically showed large late-frame discontinuities around frame 32→33 in 37-frame clips and 12→13 in 17-frame clips — **both about four frames before the end**. This strongly matches a final latent-block boundary. Correlation is not yet a full causal isolation (prompting, latents and conditioning also influence transitions).

**Engineering action:** Stop assuming a 17-frame FLF sequence is a fix; it repeats the hard-lock boundary more often. A diagnostic `use_end_samples=false` A/B render (same seed, image, model, 37 frames, FPS, resolution) can isolate hard-lock impact, but forfeits an exact forced end frame. Do not patch plugin code or overwrite working versions as the first intervention.

## 2. Direct hardware-compatible alternative: Wan2.2-Fun-A14B-Control-Camera

Official ComfyUI guidance: https://github.com/Comfy-Org/docs/blob/main/tutorials/video/wan/wan2-2-fun-camera.mdx  
Model family: https://github.com/aigc-apps/VideoX-Fun  
Developer issue confirming proper camera-specific weights required: https://github.com/kijai/ComfyUI-WanVideoWrapper/issues/1043

- Separate **camera-control-trained** Wan 2.2 model, supporting native camera motion conditioning (Static, Pan, Zoom and other camera direction/control settings) via `WanCameraEmbedding`, including a speed parameter.
- This is NOT enabled merely by plugging existing `wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors` weights into a camera workflow. Dedicated `wan2.2_fun_camera_{high|low}_noise_14B_fp8_scaled.safetensors` weights must be installed.
- Official ComfyUI benchmark on **RTX4090D 24 GB** at **640×640, 81 frames**: fp8 84% VRAM, ~536 seconds initial / 513 seconds repeat; fp8+Lightning 4-step 89% VRAM, ~108 seconds initial / 71 seconds repeat. Numbers are from the official document, **not measured on the project RTX 4090**, and **not at project 880×1584 resolution**.
- Optional speed LoRA can reduce dynamics; begin with conventional FP8 generation for quality once basic tests pass.
- Source code license according to official Comfy docs: Apache-2.0. Verify weight-specific license before publishing/distributing derived packages.

**Priority:** Highest for the next practical **AI camera-movement** pilot in the existing ComfyUI environment. Start with a manageable 640×640 or comparable supported low-resolution test; verify video stability before portrait high-resolution renders. Use camera controls, not long ambiguous motion prompts. Does not *guarantee* mathematically constant actual motion.

## 3. Deterministic non-diffusion camera baseline: DepthFlow

Project: https://github.com/BrokenSource/DepthFlow  
Documentation: https://depth.tremeschin.com/  
License: AGPL-3.0 (check implications before embedding its code in other software).

DepthFlow is a free local open-source image-to-parallax-video renderer using depth estimates and GPU geometry/shaders. It reports high-resolution, high-FPS processing, scripting, and 3D parallax from static source images. A constant-speed camera path can be controlled deterministically without per-shot diffusion-induced texture hallucinations or latent end-frame hard-locks.

**Strength:** Excellent baseline for absolutely even camera movement and stable scene colors/geometry from a reference image. **Limit:** This is a 2.5D treatment of a flat image: occluded backgrounds are unknown, and large forward camera movements or extremely near foreground details may create holes/stretching. It does NOT generate convincing living aliens, flowing water, or an arbitrarily explorable 3D world from one photo. These elements need additional separate animation/scene work.

**Priority:** Highest for a **camera stability benchmark** and potentially background/establishing shots, before investing in more diffusion experiments.

## 4. Alternative generative model: HunyuanVideo-1.5 (Tencent)

Official repo: https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5  
ComfyUI guidance: https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/ComfyUI/README.md

An 8.3B parameter T2V/I2V model, with the publisher stating **minimum 14 GB VRAM using model offloading** and official ComfyUI support. It is realistically testable on a 24 GB NVIDIA GPU (depending on mode and resolution), but **does not by itself prove a deterministic camera path or consistent long-shot footage**. A good separate model-quality comparison, lower priority than directly fixing camera control.

## 5. Alternative generative model: LTX-2.x / LTX-2.3

Official additional ComfyUI nodes: https://github.com/Lightricks/ComfyUI-LTXVideo  
Official ComfyUI guide: https://github.com/Comfy-Org/docs/blob/main/tutorials/video/ltx/ltx-2-3.mdx

Image-to-video and FLF, audio/video and depth/pose/edge conditional workflows are documented. **Important hardware caveat:** the upstream `ComfyUI-LTXVideo` README recommends **32 GB+ VRAM and 100 GB+ free disk** for the referenced workflow. Some community quantized/offloaded workflows claim 24 GB functionality; such routes should be separately validated. Do NOT claim plug-and-play on the project RTX4090. Better considered as a secondary architecture exploration, not the next expensive patch.

## 6. Research-grade precise camera trajectories: SCoPE (TencentARC)

Repo: https://github.com/TencentARC/SCoPE  
Model card: https://github.com/TencentARC/SCoPE/blob/main/MODEL_CARD.md

A camera-conditioned derivative of Wan 2.2 I2V A14B which directly accepts a first image, prompt, and **camera pose trajectory**. Bundled cases include `truck_right` and `snake_fwd`; custom paths can use an 81×3×4 or 81×4×4 camera-to-world NumPy pose array. The released checkpoint is approximately **67 GB**, and the Python/CUDA environment is more involved; support for a 24 GB RTX4090 via `--vram_limit_gb` offloading is mentioned, but no verified RTX4090 performance result was found. Promising for a path-based method, but **not a verified easy one-click ComfyUI solution**.

## 7. Research-grade scene-memory alternative: Spatia (CVPR 2026)

Repo: https://github.com/ZhaoJingjing713/Spatia

This project explicitly targets long-horizon spatial consistency: updates a persistent 3D point cloud, renders trajectory-guided control frames, and generates clips using Wan2.2 TI2V-5B plus control and autoregressive LoRA weights. It addresses the **underlying cross-clip spatial memory** problem better than simple first/last-frame concatenation, but its source-oriented environment requires PyTorch3D, MapAnything and several custom model components. Not validated on a 24 GB Windows ComfyUI installation.

## 8. Community reports and known pitfalls

- https://www.reddit.com/r/StableDiffusion/comments/1skeqqr/approaches_for_addressing_flicker_from/ : user running Wan2.2 I2V+SVI+FFLF describes gradual color/quality decline and flicker when loop restarts with a restored first frame; discussion mentions issues at >81-frame durations. Anecdotal, not controlled evidence.
- https://www.reddit.com/r/StableDiffusion/comments/1mxubil : positive user experience using Wan2.2 Fun Camera with `ComfyUI-WanVideoWrapper`; caveat anecdotal and platform-dependent.
- https://github.com/kijai/ComfyUI-WanVideoWrapper/issues/1043 : developer reproduced functioning camera zoom with **Camera-Control** weights, clarifying that ordinary `Control` weights are not interchangeable.

## 9. Recommended staged production decision

**No more V18.9-style one-second FLF segment chaining.**

1. **Non-AI baseline:** Make a 5-second deterministic constant-velocity 16-FPS DepthFlow parallax shot using the current sharp NOCTERRA jungle image. Assess camera smoothness, edge tearing and whether enough depth perception is created. This isolates camera physics from diffusion artifacts. Preserve a deterministic path file.
2. **AI alternative:** Install the official Wan2.2 Fun Camera high/low FP8 camera-specific weights **without replacing existing V18.9 models**. Run a small **single 81-frame camera-controlled shot at the documented 640×640** to verify controlled movement and compare jitter, image sharpness and color to baseline. Native camera controls first; no artificial FPS interpolation.
3. **If quality still fails:** Consider explicit trajectory method (SCoPE) or persistent scene geometry (Spatia), but first verify VRAM/offloading and Windows environment. Blend AI mainly into secondary animation (water, foliage, alien behavior) over a stable camera path if necessary.
4. **Only after passing 5-second testing:** Build multi-shot 10–15s test and verify end-to-start compatibility, speed continuity, color constancy, and camera geometry.
5. Keep all patches **one-click BAT**, but make GPU renders opt-in and perform model/download preflight (disk free, memory, checksums), no silent re-installs.

**No files/models installed and no actual local render performed by this research report. This report is source-backed analysis, not a proven finished workflow.**

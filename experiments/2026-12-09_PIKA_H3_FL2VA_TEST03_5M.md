# NOCTERRA / Pika H3 Flex FL2VA / Test 03
Date: 2026-12-09

## Objective
Try an approximately 5-metre visible, steady forward dolly along NOCTERRA jungle trail (on left) with flowing turquoise stream on right, two endpoint images, 5-second target duration. Compare continuity/parallax with WAN.

## Critical limitation
Endpoint #2 is an **AI-generated concept image** of a camera position approximately five metres farther forward; it is **NOT a metrically validated 3-D second view**. Physical consistency of trees, rapids, rock positions and celestial body is not guaranteed. Morphing remains a test risk, not a solved problem.

## Files
- 00_ORIGINAL_HOCHKANT_REFERENZ.png (historic project source retained)
- 01_START_832x480.png (NOCTERRA existing landscape test source re-cropped)
- 02_ENDE_832x480.png (AI-generated closer forward scene concept)
- 03_BILDPAAR_VERGLEICH.jpg (actual side-by-side)
- 04_PROMPT_EXAKT.txt (complete prompt)
- 05_PARAMETER_TEST03.json (machine-readable parameters)
- 06_ANLEITUNG.txt (user instructions)
- 07_MODELL_DATEIEN.md (official source weights)
- 01_TEST_03_VORBEREITEN.ps1 + .bat (one click **preflight**, copy inputs and open template; NOT an AI render)

## Parameters
- Model Pika H3 Flex / FL2VA task, official Comfy workflow https://comfy.org/hub/workflows/pika-h3-flex-fl2va/
- Two images, 832×480 (32-aligned; *near* 16:9), first/last explicit
- Target 5 seconds, model output about 124 frames at 24 fps (ca 5.17s)
- LoRA strength 1.0, LCM sampler, official six-step sigma schedule; use the unchanged official workflow internals
- Seed if editable: 12802742726693
- 5 metres is *art direction* and cannot be established from the independently generated second image.

## Prompt
integrated_multimodal_description: [Shot 1] NOCTERRA. The FIRST attached image shows the exact starting viewpoint, the LAST attached image shows the target camera position roughly FIVE METRES FORWARD on the SAME narrow jungle footpath, always on the LEFT of the turquoise stream. A single photorealistic uninterrupted camera take at an even walking speed, eye level 1.8 metres, no stops or cuts. The camera physically TRAVELS ALONG THE PATH, not a digital zoom, advancing smoothly past the left-hand tree trunk and foreground magenta orchids and approaching the central bend and the red-leaf tropical plant. Nearby trunks, leaves, mossy rocks and orchids show substantial natural foreground-to-background PARALLAX and gradually move OUT OF VIEW behind the lens, while distant waterfalls, mountains and enormous blue planet move comparatively little. The camera maintains the same orientation along the path; no panning, tilting, orbiting or lateral travel. Keep river on the RIGHT, trail on the LEFT, stable waterbanks, same tree species, plant colors, rock formations, waterfall positions, blue planet and sunny daytime lighting. Clear stream water continuously ripples over stones while the stones remain stationary; leaves move very gently in a mild breeze. Strict continuity of objects and texture: no new objects, animals, buildings or glowing mushrooms. Avoid stretching, disintegrating, melting, shape-shifting, morphing or changing the world into an unrelated scene. Do not dissolve the two images: synthesize believable 3D walking-camera motion between two positions within the SAME scene. Progress visibly and consistently through the whole 5-second clip and arrive naturally at the provided last frame. Maintain high texture fidelity and natural color, stable horizon, no sudden brightness shifts, no jitter, no flicker, no text, no watermark.

overall_soundscape: Quiet continuous clear river rapids, gentle leaf rustle and distant waterfall. No dialogue, no cinematic impact sounds.

non_diegetic_music: None; the scene will be scored later with the original NOCTERRA soundtrack.

## Validated information
Official Pika source: https://github.com/Pika-Labs/Pika-H3-Flex ; official Comfy workflow: https://comfy.org/hub/workflows/pika-h3-flex-fl2va/

Official standalone Pika local documentation tests H100 80GB and explains that locally available weight distribution can be approx 210 GB for base packages, while the Comfy workflow lists approximately 38+ GB of required model weights plus LoRA. 24GB RTX 4090 feasibility is unverified. Comfy Cloud API requires a paid plan and credits. We **did not** launch a paid generation.

## Preflight behavior
The Windows one-click script checks local port 8188, presence of the 5 exact Pika model files, copies images into local ComfyUI input without overwriting existing files, saves preflight log, opens official FL2VA workflow. The AI render is NOT started and there is no complete self-contained executable local ComfyUI graph in the ZIP.

## Status
Image pair packaged, ZIP CRC tested; no actual ComfyUI/Pika render has been run. Endframe continuity, camera velocity, actual duration/output and runtime **not validated**. Next stage: validate local weights and available VRAM or get cost authorization for hosted render; test output by visual side-by-side and track foreground landmarks.

# NOCTERRA Pika H3 Flex FL2VA – Test 03 / One-Click v1 (2026-12-10)

## Status
- New one-click ZIP created and provided in the ChatGPT conversation: `NOCTERRA_PIKA_TEST03_ECHTER_EIN_KLICK_V1.zip`.
- **Not GPU-render-tested** on the user's RTX 4090; the starter carries a 17-node API graph adapted from the [official Comfy-Org FL2VA graph](https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_pika_h3_flex_fl2va.json).
- Graph checked structurally offline: 17 nodes; first/last inputs, LCM sampler, model names, 124 frames, output wiring.
- The complete editable UI graph and API graph committed to this folder.
- ZIP contains the local Python starter, Windows BAT, images, compare view, API graph, support docs, and offline test.
- Original Pika weights (~42 GB) are **not embedded** in ZIP, downloaded directly from [Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3) if missing. The starter can resume partial downloads.

## Exact files
- `NOCTERRA_TEST03_FL2VA_OFFICIAL_PATCHED.json` - complete nested/subgraph UI workflow, real image names, current prompt, 832×480, 5 s, seed 12802742726693.
- `NOCTERRA_TEST03_API_WORKFLOW.json` - complete 17-node API graph.
- `START_NOCTERRA_TEST03.bat` - Windows one-click entry point.
- `nocterra_test03.py` - included in the ZIP: standalone local stdlib launcher (17,448 bytes, source)
- `01_START_832x480.png`, `02_ENDE_832x480.png`, `00_ORIGINAL_HOCHKANT_REFERENZ.png`, `03_BILDPAAR_VERGLEICH.jpg` - included in ZIP. Binary images not sent to public GitHub via the text-only GitHub connector.
- `README_START_HIER.txt`, `MODELL_DOWNLOADS.txt`, `UI_WORKFLOW_GITHUB.txt`, `test_offline.py` - included in ZIP.

## Models (exact)
```
models/vae/minimax_h3_video_vae_int8_convrot.safetensors
models/vae/minimax_h3_audio_vae_fp32.safetensors
models/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors
models/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors
models/loras/pika_h3_flex_fl2va_v1_bf16.safetensors
```

## User steps
1. Download ZIP from current ChatGPT assistant response. Extract **all** files together to a local or Nextcloud-synced folder.
2. Start local ComfyUI Desktop instance; verify Running and port 8188. Do not select Comfy Cloud.
3. Double-click `START_NOCTERRA_TEST03.bat`. The BAT runs `nocterra_test03.py`.
4. The Python script checks locally available models, downloads missing weights (if needed), and asks for ComfyUI restart when new model files were added. Run the BAT again after the restart.
5. The script uploads both pictures via `/upload/image`, verifies node class inputs via `/object_info`, submits the API graph to `/prompt`, **requires a real prompt_id**, monitors history, and copies MP4 to `ERGEBNISSE` when output metadata exposes the saved filename.
6. On error, inspect `logs/NOCTERRA_*.log`, `workflow_API_letzter_Start.json`, and `history_letzter_Run.json`.

## Render parameters
- 832 × 480, first/last image conditioning, 5 s nominal, 124 frames at 24 FPS (5.17 s)
- LCM sampler, 6 sample steps using `ManualSigmas`: `1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0`.
- Pika LoRA strength 1.0, noise seed 12802742726693.
- Desired motion: about five metres forward along jungle path, water on right; endpoint picture is AI-generated, **not measured 3D geometry**.
- Sound: water and foliage, no music; user soundtrack can be mixed later.

## Known risks/limitations
- ComfyUI may reject the graph due to differences in installed node schema; starter checks available input names, logs errors. Correctness requires a live end-to-end render.
- RTX 4090 24GB feasibility and offloading speed unverified. If CUDA OOM, stop and inspect logs rather than asserting success.
- Hugging Face may require authentication or resume downloads differently depending on server/CDN. Log failures; no credentials included.
- Running ComfyUI port 8188 on Windows is a user prerequisite.
- The generated second image changes some scenery details. Morphing or snapping between two pictures is possible.
- No hosted inference or paid API calls are performed.
- GitHub document records structure and configuration, not the user's private images.

## Changes relative to earlier Test 03 ZIP
Earlier BAT had a UTF-8 BOM problem (`´╗┐@echo off`) and only opened/prepared the test. This version uses ASCII BAT without BOM and executes Python that submits the render job to the local server. It is not a simulation or a graphical-only template opener.

## GitHub status
Both full UI and API graphs are committed. The scripts and exact test pictures are delivered in the ZIP; GitHub script archival can be completed using the attached source, without exposing personal assets.

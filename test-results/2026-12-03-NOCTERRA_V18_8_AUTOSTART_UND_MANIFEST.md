# NOCTERRA V18.8 — One-Click Diagnostic Test

**Date:** December 3, 2026  
**Status:** Package created and validated with a simulated local API. The user subsequently confirmed successful submission to the real local ComfyUI queue. **GPU rendering, saved MP4 outputs, cloud synchronization, and image-quality improvement have not yet been verified.**

## Background and working hypothesis

V18.7 produced a final **61-frame video at 16 FPS** from two groups configured for 37 frames each. By 3.75 seconds, a relative edge-detail indicator had fallen by approximately **83–84% compared with the first frame**.

An additional observation suggested a possible contributing factor: V18.7's three original keyframes already differed substantially in sharpness before rendering. Using the same grayscale Laplacian-variance metric at 440 × 784 pixels, they scored approximately **7,669 / 3,698 / 2,892**. The middle and final target images were visibly softer than the starting frame.

**Important:** This is a plausible hypothesis, not a proven root cause. Edge-detail metrics are sensitive to image content and do not directly measure perceptual quality or true spatial resolution.

## V18.8 implementation

- **One-click launcher:** `00_NOCTERRA_V18_8_STARTEN.bat` invokes the Python 3 starter `NOCTERRA_V188_AUTO_START.py`. It prioritizes ComfyUI Desktop's existing Python environment and falls back to a local Python installation.
- **Image installation:** The starter copies three keyframes into the shared ComfyUI input directory and verifies their SHA-256 checksums.
- **Local API launch:** It discovers the local ComfyUI API at `127.0.0.1`, attempts to start the desktop application if necessary, checks installed nodes and model names through `/object_info`, and submits the job through `POST /prompt`.
- **Failure handling:** Errors are shown explicitly; a manual workflow is included. The launcher avoids duplicate submissions when the job is already queued.
- **Independent generation:** Two separate Wan 2.2 / SVI v2 Pro FLF shots. Shot 2 starts with fresh image latents derived from the sharp middle keyframe; it does **not** inherit generated images or latent samples from Shot 1.
- **No clip overlap:** The `ImageBatchExtendWithOverlap` step was removed.
- **Full shot length:** `WanCutLastSlot` was removed from the outputs to retain all **37 frames per shot**. **Caution:** Final FLF frames may contain artifacts; these must be inspected.
- **Sharper targets:** The start frame is the same as in V18.7. Middle and end frames are controlled **2D forward-view transforms** of that sharp source (approximately 30‰ and 62‰ enlargement, minor translation, gentle interpolation-compensating sharpening). These are diagnostic transforms, **not genuine 3D camera parallax or newly generated scene content**.
- **Models and settings:** Wan 2.2 I2V 14B high/low FP8, SVI v2 Pro FLF HIGH/LOW LoRAs at strength 1, 15 + 15 sampling steps, CFG 3.5, Euler/simple sampling, 16 FPS, 1.33 MP, 37 frames per shot, fixed seeds.
- **Outputs:** RAW and DETAIL MP4 per shot; DETAIL uses light post-sharpening (`ImageSharpen` 1/1/0.08), encoded as H.264 MP4, CRF 8. Expected output count: **four MP4 files from two generated shots**.
- **Output destination:** The local ComfyUI output directory is mapped to the user's Nextcloud-synchronized NOCTERRA folder. Nextcloud Desktop only uploads files when running and correctly synchronized.

## Validation performed before release

- 32 API nodes and 47 UI graph nodes; 39 graph connections checked for consistency.
- A simulated ComfyUI API accepted the test request, including `/object_info` processing and `/prompt` submission. A subsequent run verified idempotent keyframe installation.
- The Python script compiled successfully.
- ZIP CRC check passed for all ten package entries.
- **Not validated during package creation:** The user's exact live ComfyUI setup, a GPU render, video transitions, or improved sharpness.
- V18.7 was left unchanged.

## Package manifest

Package: `NOCTERRA_V18_8_EIN_KLICK_PAKET.zip`  
SHA-256: `4c6f3c7f9c6d0f9e8055ff4266f0350810111c77403db70d5d417e013a72d549`

| File | SHA-256 |
| --- | --- |
| `00_NOCTERRA_V18_8_STARTEN.bat` | `6c5b2853baecf8653e97f7c9d242875ab946b2691a3d198edb09affd0e4597c1` |
| `NOCTERRA_V188_AUTO_START.py` | `4f3cf3d187ac679067a3b59bfe442b4806b8c7f3616daa270f3f1aebfe985e43` |
| `NOCTERRA_V18_8_2_SHOTS_UNABHAENGIG.json` | `3c536b03af23d91337ca4a90c6d2a48f7bd9f375ce6f7f99fceb67356ef29683` |
| `NOCTERRA_V18_8_API_PROMPT.json` | `8f9d2dca045e3b46aa341de56426f3efe9f43804510d8cb26290d7c2cc9de33f` |
| `BILDER/NOCTERRA_V188_KF_00_START.png` | `a81791c72e9a3c2ec56877125fddbc65e980b13ef413c3d9177cd32dd7c54e29` |
| `BILDER/NOCTERRA_V188_KF_01_MIDDLE.png` | `1adecbdb751fa24d3111352bc5ee739670692ab34bb49ff986e827b745017d77` |
| `BILDER/NOCTERRA_V188_KF_02_END.png` | `e10a238673b5cc8aafd4599fe3ffbd33d84a98c6eccf859cb27a441f56db85fe` |

**Storage limitation:** The ZIP was made available as a ChatGPT download. No direct assistant-to-Nextcloud upload is claimed. This repository records the package design and hashes; actual Python and JSON source files remain in the downloadable package until uploaded to GitHub separately.

## Confirmed execution on the user's computer

**December 3, 2026, 09:01:02 CET** — The user supplied output from the local BAT launcher:

- All three keyframes installed in ComfyUI's shared input directory and passed SHA-256 validation.
- Local ComfyUI API reachable at `http://127.0.0.1:8188`.
- Node, model, and mandatory parameter checks passed.
- Configuration confirmed: two independent 37-frame clips at 16 FPS, with fresh start images.
- Submission acknowledged by ComfyUI. Queue/job ID: `5d12f10d-71b9-4963-83a2-32b2f609b3cd`.
- Expected output names: `SHOT_01_RAW`, `SHOT_01_DETAIL`, `SHOT_02_RAW`, `SHOT_02_DETAIL`.
- Expected subfolder: `NOCTERRA/V18_8` inside the configured output folder.

**Current verified status: queued successfully. Rendering completion, MP4 integrity, Nextcloud upload, and improvements in visual consistency remain to be tested.**

## Next evaluation

1. Inspect both RAW clips independently, measuring the beginning, midpoint, and final frames.
2. Compare quality retention against V18.7; do not infer success solely from successful queue submission.
3. Inspect the final FLF frames for artifacts, frame jumps, and geometry drift.
4. Only rejoin independent shots once within-shot detail retention is acceptable.


## Final test outcome (December 3, 2026)

The user supplied all four MP4 outputs. Both 37-frame clips completed at 16 FPS. The objective frame analysis found substantially improved short-term edge-detail retention compared with V18.7, but an abrupt late-frame change in Shot 1, nearly static camera motion, and a nonidentical clip boundary. **The test is complete; production quality is not yet achieved.** See [full V18.8 frame analysis](2026-12-03-NOCTERRA_V18_8_VISUAL_QUALITY_REPORT.md). No direct Nextcloud upload is claimed.

# NOCTERRA V18.15.1 — Queue/submission diagnostics hotfix

**Prepared:** 2026-12-06.  
**ZIP:** `NOCTERRA_V18_15_1_DIAGNOSE_EIN_KLICK.zip`  
**SHA-256:** `62664ea9246c589fcef57ffcf49ccbfd1b2252efd2b5d964bb83380d1c7bd9c5`.

## Reported symptom
User launched V18.15 successfully through Python/dependency checks, offline workflow self-test, and connected to local ComfyUI port 8188. Console printed:

```
[22:02:35] [1/6] Starte: 01_WELT_UND_PFAD | Kamera Zoom In 0.3
```

but **no subsequent `Prompt-ID:` log line** and, according to user, no GPU activity or new ComfyUI progress. A pre-existing ComfyUI browser tab shows historical logs with old render durations; this is not proof of new V18.15 queue activity.

## Root-cause boundary (confirmed in code; exact cause still unknown)
V18.15 printed “Starte” **before** calling ComfyUI `/upload/image` and `/prompt`. Therefore the previous assistant's claim that the first job had been accepted was **incorrect**. The first unobserved operation is `img_upload()` (multipart upload), followed by JSON `/prompt`. The user-provided screenshot/log alone cannot distinguish which is stalled. Acceptance requires a real returned `prompt_id`; a local preflight pass is not equivalent to acceptance.

## Changes in V18.15.1
- Explicit timestamped upload begin/end and returned `image.name`; upload request timeout reduced to 25 seconds.
- Exact ComfyUI HTTP rejection body for upload and graph prompt errors.
- Explicit `/prompt` begin and response, capped at 30 seconds; log real accepted `prompt_id`.
- After accepted ID, sample `/queue` every ~30 seconds, logging running count, pending count and whether own ID is present. Note an accepted ID may move into History quickly, so queue absence is not, alone, proof of failed rendering.
- Keep all six original detailed prompts, the same bundled source image and workflow graphs, resolution 768×432, frames 81, FPS 16, 28 steps, CFG 3.5, high/low Wan models and last-frame chaining unchanged.
- Windows launcher renamed visibly V18.15.1 for clarity, existing logs in the extraction folder remain local.
- Offline CLI graph lint passed; ZIP integrity test passed. **No remote Windows GPU run has been verified.**

## Safe instructions for user
1. Press Ctrl+C in original stuck V18.15 BAT, and confirm exit; avoid two simultaneously running packages.
2. Extract V18.15.1 ZIP **in a new separate folder**, keep ComfyUI Desktop running and launch `00_ALLES_AUTOMATISCH_STARTEN.bat`.
3. Look for an **UPLOAD confirmation** and then **`[1/6] Prompt-ID: ...`**. Only this ID proves ComfyUI accepted the job, not the previous “Starte” line.
4. If no prompt ID or GPU use after diagnostics, provide the new `LOGS\NOCTERRA_V18_15.log`; it should identify the failing stage.
5. The program writes output to the same user Nextcloud V18.15 result folder. Existing complete scenes are reused on restart; uploads of an incomplete first scene are retried.
6. Do not remove historical GPU weights or ComfyUI Desktop installation: this package is independent only from old NOCTERRA local project files.

## Remaining uncertainty
Without local access to ComfyUI API server or the V18.15 diagnostic log, a definite root cause (upload network timeout vs rejection vs queue) cannot be asserted. The diagnostic hotfix intentionally surfaces it instead of claiming a fix for an unknown underlying service issue.

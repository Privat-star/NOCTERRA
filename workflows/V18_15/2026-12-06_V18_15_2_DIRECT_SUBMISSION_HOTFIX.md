# NOCTERRA V18.15.2 — Send /prompt before Nextcloud writes (hotfix)

**Date:** December 6, 2026  
**Delivery:** `NOCTERRA_V18_15_2_DIREKTSTART_EIN_KLICK.zip`  
**SHA-256:** `038c32be91aca307dc1dbbf7ba3300725f4b87710de194d0ea41c487395bdcec`

## User-provided evidence
With V18.15.1, the Windows console displayed successful checks and image upload:
```
[22:08:13] UPLOAD: ComfyUI antwortet: {'name': '01_START_768x432.png', 'subfolder': '', 'type': 'input'}
[22:08:13] [1/6] Bild-Upload bestätigt: 01_START_768x432.png
```
It did **not** show `Übermittle Workflow an /prompt`, a returned prompt ID or GPU progress. A successful image upload does not prove a queued render.

## Exact code path identified
V18.15.1 processed `prompt=graph(s,uploaded)`, `sha256(first)`, `sha256(INITIAL)`, constructed a manifest, and called `write_json()` into the user's **Nextcloud-synchronized output directory** **before** the next diagnostic log or HTTP POST to `/prompt`. These operations were uninstrumented, so it was impossible to prove whether the delay arose from a Nextcloud filesystem stall, antivirus scanning, graph construction, or another factor. Cause is **not confirmed**; do not describe it as proven.

## V18.15.2 correction
- Immediately after successful `/upload/image`, build the in-memory workflow graph and log that milestone.
- **POST `/prompt` before local hash calculation or writing a JSON manifest to the synchronized Nextcloud directory.**
- Log a real response and `PROMPT-ID BESTÄTIGT: ...` before saving optional documentation.
- The API submission times out after 30 seconds; HTTP rejections include the actual ComfyUI error response body.
- Once accepted, save full positive and negative prompts, actual API graph, camera settings, seed, resolution, prompt ID and SHA-256 hashes to local `WORKFLOWS`; metadata-write `OSError` errors no longer prevent a successfully accepted render from running.
- The base output folder and all six scene names remain V18.15_AUTARK so that completed clips may be resumed. The new launcher visibly identifies **V18.15.2 DIREKTSTART**.
- Retains original six scene prompts, Wan2.2 Fun Camera model names, 768×432, 81 frames, 16FPS, 28 sampler steps (14+14), CFG 3.5, deterministic seed and real end-frame chaining.

## Testing / limits
The Python module compiled, its offline six-graph lint passed, ZIP validated with `zipfile.testzip()` (16 entries). **No GPU run is verified** on the user's Windows workstation.

If V18.15.2 still stops before `PROMPT-ID BESTÄTIGT`, the next line distinguishes the stage:
- No `Erzeuge API-Workflow`: upload return/logging problem;
- `Erzeuge API-Workflow` without `Übermittle JETZT`: graph construction issue;
- `Übermittle JETZT` without confirmation: ComfyUI `/prompt` handling, rejection or timeout; logs should show the error.

## User instructions
Stop the old V18.15.1 BAT using Ctrl+C, extract V18.15.2 into a new clean folder, leave ComfyUI Desktop running and launch `00_ALLES_AUTOMATISCH_STARTEN.bat`. Do not launch two variants concurrently. Look for actual prompt ID; if absent share the full `LOGS\NOCTERRA_V18_15.log` from the *new* extraction directory. Preserve files from already completed renders.

Source media and workstation-private files were **not** uploaded to public GitHub.

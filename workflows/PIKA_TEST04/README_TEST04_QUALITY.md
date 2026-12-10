# NOCTERRA / Test04 -- quality-only 1024 × 576 (2026-12-10)

## Ziel
Gesicherter direkter Vergleich des erfolgreich ausgeführten Pika Test03 (832×480, 119.17s wall-clock RTX4090) mit höherer Renderauflösung. **Keine Veränderung an Prompt, Seed, Zeit, Sampler, Audio oder Modellgewicht.**

## Neue Einstellungen
- Pika H3 Flex FL2VA, exact 5 model files as Test03
- 1024×576, 16:9, 124 Frames, 24 FPS ≈5.167 Sekunden
- LCM-Sampler, 6 Schritte, Sigma-Schedule: `1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0`
- Seed 12802742726693; LoRA 1.0
- **Dieselbe Bildkomposition** wie Test03: Start-/Endbilder aus dessen 832×480-PNGs durch Lanczos resampled und mittels mittigem Beschnitt auf 16:9 angeglichen (minimaler Top/Bottom-Beschnitt, keine neuen Objekte). Details werden durch Resampling nicht neu erfunden.
- Ausgabe `NOCTERRA_TEST04/NOCTERRA_PIKA_FL2VA_QUALITY1024` (Test03 wird NICHT überschrieben)
- **API-Workflow** `NOCTERRA_TEST04_API.json`: all 17 exact nodes with full prompt.
- **UI-Workflow** `NOCTERRA_TEST04_FL2VA_UI.json`: complete subgraph for manual import.

## User package
User conversation contains `NOCTERRA_PIKA_TEST04_QUALITAET_EIN_KLICK.zip` with BOTH PNG inputs, compare JPG, complete 17-node API JSON, complete launcher Python `nocterra_test04.py`, BOM-free BAT, parameters and English prompt, START_HIER notes.

## One-click process
Unzip completely. Start local ComfyUI, confirm port 8188 and Running. Double-click `START_NOCTERRA_TEST04_EIN_KLICK.bat`. Python checks/reuses existing weights, auto-loads only genuinely missing files, uploads PNG images, validates node class input names, posts graph to `/prompt`, waits for `prompt_id`, monitors `/history` and tries to copy video to `ERGEBNISSE`. The open pizza demo tab is NOT updated by API-submitted renders.

## Tested offline
- Python compilation OK
- API JSON structural fields and matching 17 nodes OK
- PNG 1024x576 verified
- ZIP integrity CRC test passed
- Python launcher SHA-256 `dff003ae30ca4d5d3f512dee7674476dee3ccb0759e05d9124daf8fe505af589`, size 17446 characters (UTF-8; compare actual bytes)
- BAT ASCII without BOM
- **ComfyUI live run NOT performed for Test04**. Prompt acceptance, model memory and quality improvement not yet confirmed.

## Risks, honesty
- Same independently generated endpoint as Test03: midclip abrupt object/geometry changes MAY RECUR even at higher resolution.
- 1024×576 has 48% more pixels than 832×480. Increased computation/RAM/VRAM usage can make run longer or fail; 3-5 min is a preference, not a promised SLA.
- 6-step LCM is the model's intended sampler: do NOT triple steps without validating a new sigma schedule.
- If failures occur, user should submit new `logs/NOCTERRA_*.log` and relevant ComfyUI startup logs.
- The full Python source is in the delivered ZIP; this GitHub connector cannot directly move binary ZIP from container into GitHub. Reference manifest and source checksum track the exact file; full Python source separate GitHub commit still pending.

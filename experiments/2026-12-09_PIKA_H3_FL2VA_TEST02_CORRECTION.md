# NOCTERRA – Test 02 correction, 2026-12-09

## Reason for correction
The previous test paired a landscape NOCTERRA start image with an independently generated end image, changing trunks, rocks, flora and celestial placement. It was unsuitable for testing smooth continuity and risked morphing.

## Revised files
- `00_ORIGINAL_NOCTERRA_HOCHKANT.png`: original historic portrait image for documentation only.
- `01_START_768x432.png`: NOCTERRA landscape panorama start frame.
- `02_ENDE_768x432.png`: deterministic crop + 8.5% digital magnification of the **same 01_START** image, resized with Lanczos to 768x432. No new objects or scene geometry changed.
- `03_PROMPT_EN.txt`: explicit photorealistic forward dolly, geometry stability, mild parallax, no morphing/added objects.
- `04_ANLEITUNG.txt`, `05_BILDVERGLEICH.jpg`, `06_WAS_IST_NEU.txt`, `01_TEST_VORBEREITEN_EIN_KLICK.bat`.

## Honest limitations
1. A 2D digital crop is **not** a true forward translation; optical parallax has to be synthesized and **is not proven**.
2. The ZIP is a one-click **preparation**, not an executable Pika GPU render: it opens a folder + official template page and places prompt on clipboard.
3. No configured ComfyUI API JSON/model is included; Comfy Cloud availability/credits and 24 GB RTX 4090 local feasibility remain unchecked.
4. 768x432, ~5 s are targets, not confirmed output. No render has been executed, no quality/speed claims made.
5. The landscape start view is a project panorama, NOT a direct 16:9 conversion of the older original portrait frame.

## Prompt
Photorealistic uninterrupted cinematic camera movement through the exact SAME alien rainforest scene. FIRST FRAME and LAST FRAME are two views of identical original source photography. Keep every tree trunk, pink orchid, blue sky and giant blue planet, turquoise river bank, mossy rock, fern and waterfall in the same consistent physical position. The camera performs a very gentle smooth forward dolly along the dirt path on the LEFT, staying at the same camera height, with subtle close-up foreground parallax. Water on the RIGHT flows naturally while rocks remain immobile. Preserve the same natural midday illumination, camera exposure, palette and photographic detail. Absolutely no new objects, mushrooms, creatures or plants. No cuts, no morphing, no dissolves, no image transformation, no zoom-only effect, no flickering, no sudden shifts in scene geometry. 5 seconds, continuous steady motion, use the provided endpoint as exact last-frame target.

## Next validation
A local one-click render is possible only after selecting a locally supported FLF video model and confirming its ComfyUI API schema and installed weights; the shown Pika template is cloud-linked and should not be automatically executed at cost.
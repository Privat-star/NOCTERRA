# V18.2 — Motion & Detail

Status: experimental, render started on 2026-12-02 (reported by project owner); result pending.

Baseline: V18.1 Test 02 (`workflows/NOCTERRA_V18_1_Test_02.json`). The project owner reported that the baseline looked good on a desktop monitor and was among the best results so far. No independent measurement of that render is recorded here.

## Changes
- Refined Clip 1 positive prompt: physical forward translation, foreground parallax, stable horizon, consistent geometry, exposure, colors and texture detail.
- Unique output prefix `NOCTERRA/V18_2_Motion_Detail`; cleared stale video preview metadata.
- All model, sampler, contrast, seed settings, reference filenames and clip activation states retained from baseline. Exact effective seed of the previous render has not been independently verified.

## Test protocol
Use the same start and end images as V18.1 Test 02. Render one clip. Compare forward travel, texture retention, exposure, colors and geometry against the baseline. Record elapsed render time and effective seed. Do not treat the prompt as a deterministic camera controller.

Reference images and model weights are not included. Third-party workflow licensing review remains pending.

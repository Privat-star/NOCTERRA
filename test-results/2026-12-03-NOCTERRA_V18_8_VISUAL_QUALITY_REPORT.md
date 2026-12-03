# NOCTERRA V18.8 — Frame-by-Frame Video Quality Assessment

**Date:** December 3, 2026  
**Result:** Significant detail-retention improvement over V18.7, but still unsuitable for seamless cinematic production.  
**Evidence:** Four user-rendered V18.8 MP4s, two previous V18.7 MP4s, and the original V18.8 keyframe package.

## 1. Verified output structure

| File | Frames | FPS | Duration | Resolution | Bytes | SHA-256 |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| `NOCTERRA_V18_8_SHOT_01_RAW_00001.mp4` | 37 | 16 | 2.3125 s | 880 × 1584 | 20,549,169 | `ac7c143492ca1e1bfafb3bbabc42eafa1bb13ecc61c625e78e3d02e1bf574d34` |
| `NOCTERRA_V18_8_SHOT_01_DETAIL_00001.mp4` | 37 | 16 | 2.3125 s | 880 × 1584 | 25,019,921 | `97288c266a602e75e14b53f6867b013e1223ab32c80be555e960a35ff123dd2a` |
| `NOCTERRA_V18_8_SHOT_02_RAW_00001.mp4` | 37 | 16 | 2.3125 s | 880 × 1584 | 18,386,647 | `99198894a63d2c6e8d0f9f960923de161e58227cfe79cfb6d35815abc51dffa2` |
| `NOCTERRA_V18_8_SHOT_02_DETAIL_00001.mp4` | 37 | 16 | 2.3125 s | 880 × 1584 | 22,785,908 | `fdef7c53eac6b000130c5e4743f587b55bc09fa88a72d5e0a3285a5822217698` |

There are **two generated scenes**, each with RAW and sharpened DETAIL outputs. The two scenes have **not** been joined into a final seamless video.

## 2. Measurement methodology

For every decoded frame, convert to 8-bit grayscale and downsample to **440 × 792** with area resampling. Calculate:
- Variance of the Laplacian: sensitive high-frequency edge/detail indicator.
- Mean Sobel gradient magnitude: a more slowly varying indication of local contrast.
- Mean grayscale luminance and pixel standard deviation.
- Adjacent-frame structural similarity (SSIM).
- Sparse LK optical flow for approximate visible movement.
- ORB matching and RANSAC partial-affine registration between first and last frames to estimate scale and translation.

**Critical interpretation:** These are not percentages of real resolution, perceptual fidelity, or an objective image-quality score. Detail scores change with shot content, movement, lighting, compression, and sharpening. Retention percentages are normalized to the first frame **within each file**. Results are cross-checked against inspected still frames.

## 3. Sharpness outcomes

| Test | Laplacian variance frame 0 | Last frame | Relative last-frame edge-detail retention | Relative Sobel gradient retention |
| --- | ---: | ---: | ---: | ---: |
| V18.8 SHOT 01 RAW | 3733.0 | 2443.3 | **65.5%** | 82.6% |
| V18.8 SHOT 01 DETAIL | 6727.4 | 4464.8 | **66.4%** | 83.0% |
| V18.8 SHOT 02 RAW | 4616.8 | 2657.5 | **57.6%** | 80.2% |
| V18.8 SHOT 02 DETAIL | 8156.5 | 4793.3 | **58.8%** | 80.5% |
| V18.7 RAW, full 3.75 s | 4057.7 | 662.3 | **16.3%** | 43.9% |
| V18.7 DETAIL, full 3.75 s | 7233.2 | 1201.5 | **16.6%** | 43.3% |

At the **same elapsed time of 2.25 s**, V18.7 DETAIL retained **30.2%**, whereas V18.8 SHOT 01 DETAIL retained **66.4%** and SHOT 02 DETAIL **58.8%**. Thus V18.8 retains substantially more measured detail near the end of each short clip, although keyframes and other conditions differ between versions. Do not attribute the entire improvement solely to clip length.

Sample curve — Laplacian detail retention as % of each file's initial value:

| Time | V18.7 DETAIL | V18.8 SHOT 01 DETAIL | V18.8 SHOT 02 DETAIL |
|---:|---:|---:|---:|
| 0 s | 100 | 100 | 100 |
| 0.5 s | 68.0 | 63.4 | 77.5 |
| 1.0 s | 63.3 | 49.5 | 65.7 |
| 1.5 s | 61.2 | 59.0 | 64.5 |
| 1.875 s | 37.3 | 48.7 | 60.9 |
| 2.0 s | 37.7 | 43.3 | 57.0 |
| 2.0625 s | 37.7 | 62.5 | 60.2 |
| 2.25 s | 30.2 | 66.4 | 58.8 |

**Important warning — SHOT 01:** Its quality falls sharply at first, bottoms at **43.3% by frame 32 / 2.0 seconds**, then rises abnormally to **62.5% at frame 33**. A substantial frame-to-frame change occurs near frames **31–33**: adjacent-frame SSIM as low as **0.391 (DETAIL)** and **0.485 (RAW)**. This looks like a temporal keyframe-correction/snap, but the end-frame-conditioning mechanism remains a **hypothesis** and must be isolated experimentally.

**SHOT 02:** More predictable decline without such an extreme snap. Adjacent-frame SSIM stays above approximately **0.764 (DETAIL)** and **0.820 (RAW)**. It is the preferred temporal-stability baseline.

## 4. Motion analysis

The camera movement is subtle, not the requested dynamic forward journey. ORB feature registration of first→last frames yielded nearly **1.030×** scale in SHOT 01 and **1.031×** in SHOT 02, and translations of approximately **17–18 pixels left** and **22–23 pixels up** at original resolution. These measurements are consistent with the V18.8 keyframes being controlled **2D zoom/reframing transforms**; they do not establish true forward parallax.

The environment retains the same general geometry, palette, pink flowers, luminous fungi, watercourse, and sky planet. Some water/foliage motion is subtle, but overall the scenes look close to animated stills. Their perspective has not advanced convincingly through the jungle. No character action was part of this test.

## 5. Clip boundary mismatch

Comparing the **last frame of SHOT 01** to the **first frame of SHOT 02**:

- Raw grayscale SSIM: **0.640**
- Detail grayscale SSIM: **0.567**
- Mean absolute grayscale pixel difference: approximately **16.2** (RAW) and **19.7** (DETAIL) on a 0–255 scale

The two frames resemble the same scene but are **not identical** in pixel geometry, illumination, and fine textures. Hard-cut concatenation is unlikely to be seamless and was **not tested as a joined playback**. A shared, explicitly enforced boundary frame or carefully designed transition is required.

## 6. RAW versus DETAIL

DETAIL is more immediately crisp because a sharpening operation boosts edges. The underlying detail-loss trajectory is nearly identical to RAW. It is a useful **viewing version**, but **RAW should be archived as the better base for later processing**; sharpening does not recreate lost geometry or texture. Avoid interpreting higher DETAIL Laplacian scores as proof of new true scene detail.

Shot 1 slightly darkens: average grayscale luminance **82.6→77.3**. Shot 2 stays more stable around **72–73**, but the two clips do not have perfectly matched illumination.

## 7. Recommended V18.9 experiments

1. **Keep the 37-frame / 16-FPS short-shot baseline.** It reduced catastrophic late-stage detail loss, though further stabilization is required.
2. **Isolate SHOT 01's frames 31–33 discontinuity:** investigate the timing and influence of SVI FLF last-frame conditioning, with only one control changed per A/B comparison.
3. **Use SHOT 02 as the cleaner temporal baseline** for testing whether RAW sharpness can be improved without adding brittle post-sharpening.
4. **Create genuinely new-perspective keyframes** (ideally a calibrated 3D/2.5D forward camera view or carefully consistent generated end image). A 3% 2D crop cannot create the required apparent forward movement/parallax.
5. **Solve exact boundary matching** before concatenation. The final image of one independently generated clip and the first image of the next need an explicitly consistent transition; merely sharing similar input keyframes is insufficient.
6. **Preserve all original outputs, settings, and measurements.** Do not rerender 30 seconds or the three-minute film yet.
7. Do not publish private media, credentials, or Nextcloud share tokens into this public repository.

## 8. Production decision

**V18.8 technical render: PASS.**  
**V18.8 short-clip detail preservation: IMPROVED, not production-ready.**  
**V18.8 camera motion: FAIL (minimal 2D zoom, weak parallax).**  
**V18.8 clip-1 temporal stability: FAIL (late frame discontinuity).**  
**V18.8 seam continuity: FAIL (frames differ).**  
**Overall: CONTINUE TO A TARGETED V18.9 DIAGNOSTIC, not full production.**

A downloadable local ZIP report contains contact sheets, a frame-31–36 diagnostic, a clip-boundary comparison, and per-frame measurement data. The ZIP is **not claimed to be uploaded directly to Nextcloud**.


## User-directed motion policy and new V18.9 duration hypothesis (December 3, 2026)

The project owner proposes that **FLF conditioning may restore detail close to the forced last keyframe**, explaining the V18.8 end-of-shot rebound, and suggests testing even shorter clips (~1 second) with a new sharp endpoint each time. This is a credible **untested hypothesis**, not an established explanation for all quality improvements. The late frame snap in Shot 1 is a concurrent warning: endpoint enforcement may itself cause temporal discontinuity.

**Mandatory director's rule:** The camera must glide with a smooth, constant intended speed across a scene. **No unrequested acceleration, deceleration, zoom pulses, walking/handheld shake, or hard changes of heading.** Deliberately faster motion is permitted only at specified shot/storyboard moments. Pixel-wise smoothness must be validated, not inferred from prompt prose.

**Proposed controlled experiment:** A/B-compare one *17-frame* segment (~1 s between first and last frame at 16 FPS) against the current *37-frame* segment (~2.25 s between first and last frame). Both counts conform to the standard Wan `4n + 1` frame convention, subject to confirming this specific SVI FLF node accepts 17. Keep scene, intended physical travel speed, models, step counts, FPS, and comparable frame quality fixed. Use endpoints corresponding to the same constant physical camera path at t=1.0 and t=2.25 seconds; a fixed distance for both clips would change speed and invalidate the comparison.

Evaluate independently: full-frame sharpness trajectory, frame-to-frame camera motion vectors (median velocity and variance), endpoint snap magnitude, geometry drift and deformations, and seam errors with the following segment. If 17-frame clips cannot produce smooth intermediate frames or entail too much endpoint snapping, return to 37 frames. Do not solve flicker by indiscriminately adding or interpolating frames.

**Open engineering decision:** Consider geometry/depth-guided or explicit camera-path rendering, followed by restrained generated animation for vegetation, water, and creatures, if image-to-video prompting alone cannot enforce smooth translational camera movement.


## Additional production risk: one-second stitching and temporal flicker (December 3, 2026)

**Director's concern:** Even if a 17-frame (~1-second between endpoints at 16 FPS) FLF shot retains more detail, concatenating a three-minute video from approximately 180 independently generated one-second shots may create recurring temporal inconsistencies: fluctuating sharpness, exposure, colors, textures, geometry, apparent speed, and frame-to-frame camera pose. Repeated endpoint correction can create periodic sharpness pulses and visible snap cuts. An identical nominal boundary keyframe does not guarantee matching generated imagery or motion derivatives near the seam.

**Updated decision:** **Do not adopt one-second shots as the default production length yet.** Keep the currently demonstrated 37-frame (~2.25-second frame-to-frame span) baseline and test 17 vs. 37 frames as a controlled diagnostic. Measure intra-shot stability and seam stability, not just endpoint sharpness. Inspect at least a three-shot chain at normal playback speed for periodic flicker and unintended acceleration before committing to a longer film. Only change speed at explicitly storyboarded moments. A stable, physically specified camera path, constant-speed movement, matched exposure/color, and consistent scene geometry take priority over simply maximizing the number of short clips.

**Practical acceptance criteria for candidate shot lengths:** comparable sharpness throughout shots; no abrupt visual snap in the last frames; boundary images/poses/color consistent; continuous camera velocity across boundaries; no detectable recurring one-second brightness/sharpness oscillation. If one-second clips improve still-frame detail but worsen continuity, use the longer stable option or switch to geometry-guided camera rendering.

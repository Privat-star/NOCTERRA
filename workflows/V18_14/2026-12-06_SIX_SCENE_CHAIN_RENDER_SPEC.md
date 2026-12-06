# NOCTERRA V18.14 — Six-scene overnight render: source-of-truth specification

**Prepared:** 2026-12-06, Europe/Berlin. **Status:** one-click Windows ZIP created and offline graph linted; **not actually GPU-rendered or verified on user's machine**.

## Input and run configuration
- One-click artifact filename: `NOCTERRA_V18_14_SECHS_SZENEN_EIN_KLICK.zip` (local transfer, not uploaded to public repo).
- ZIP SHA-256: `e50ffcdb01a63fee04fbb111e71efbf11afbd0a54ce0f1c4f3b6141cdbcfa4bb`.
- Python: installed ComfyUI Desktop .venv; Pillow + PyAV needed.
- REST API detected locally, preferred port 8188; all operations stay local.
- Input reference image bundled from successful earlier V18.11 tests: `NOCTERRA_V1811_START.png`. Source reference originally **880×1568 portrait**. Pilot makes a centered 16:9 crop using Pillow `ImageOps.fit(...,(848,480),centering=(.5,.51))`. It is not AI outpainting and cannot guarantee identical visible composition to prior portrait videos.
- Native render: **848 × 480 landscape**, **81 frames**, **16fps**, ~5.0625 s per scene, 6 sequential clips; after dropping each duplicate joining frame the intended finished clip has **481 frames = 30.0625 s**.
- Wan2.2 Fun Camera 14B fp8 high/low-noise: `wan2.2_fun_camera_high_noise_14B_fp8_scaled.safetensors`, `wan2.2_fun_camera_low_noise_14B_fp8_scaled.safetensors`; `wan_2.1_vae.safetensors`, `umt5_xxl_fp8_e4m3fn_scaled.safetensors`.
- **28 total KSamplerAdvanced steps**: 0→14 high noise, 14→28 low noise. **CFG 3.5**, Euler/simple, `ModelSamplingSD3.shift=8`, fixed seed `12802742726693`.
- V18.13 high-quality reference was **40 steps**. Reducing to 28 steps is an *untested speed/quality tradeoff*, not a verified equal-quality alternative.
- ComfyUI REST: `/object_info`, `/upload/image`, `/prompt`, `/history/{id}`, `/view`. Each completed MP4 is decoded via PyAV to an actual final PNG, then SHA-256-verified to be identical to next scene's input PNG.
- If interrupted, rerunning the BAT skips clips already verified as decodable; all MP4s, input/end frames, exact workflow JSONs and log are stored locally in `Nextcloud/Nocterra/NOCTERRA/V18_14_NACHTSTORY` or fallback `ERGEBNISSE` beside BAT.
- PyAV is checked **before any render**, so a missing package fails safely rather than wasting GPU time. On 6 successful clips an H.264 concatenation is attempted; if it fails, individual MP4s remain available.
- Offline structural lint passed: six unique scene API graphs, 16 nodes each, valid internal links, camera types, dimensions, steps, workflow wiring. The actual Windows installation, render performance, model quality, continuity and H.264 encoding **were not tested**.

## Universal positive prompt, EXACT source string

> Single uninterrupted cinematic shot in the SAME world shown in the supplied first frame: an extraordinary biologically plausible alien rainforest beneath a huge pale blue planet, massive trees with mossy bark, vibrant magenta orchids, detailed green ferns, clear flowing turquoise stream, and an earthy footpath beside the water. Retain the supplied image as the exact reference: same locations, positions, proportions, species appearance, light direction and perspective. High-detail realistic foliage, textured rocks, water refraction and small flowing ripples. Gentle continuous breeze moves a few leaves, river water flows downstream, soft daylight remains stable. Smooth physically plausible motion, consistent temporal geometry, natural subdued contrast and exposure, no cuts, no scene reset, no teleporting, no sudden camera speed changes.

Every scene's full positive text is the **universal string concatenated with its exact scene direction text below**. The resulting actual composed prompt is saved to local `WORKFLOWS/*.json` alongside the full API graph at render time.

## Universal negative prompt, EXACT source string

> cartoon, illustration, glossy plastic, low resolution, blurry, mushy detail, extreme motion blur, frame flicker, popping, repeated frames, jump cut, morphing plants, melted rocks, deformation, floating creatures, split limbs, extra legs, disappearing objects, broken anatomy, inconsistent size, new planet appearing, different path, different forest, sudden day night change, color drift, oversaturation, glowing halo, sudden exposure change, camera shake, camera roll, rapid zoom, accelerating camera, whipping pan, text, logo, watermark, subtitles, low quality

## The six EXACT per-scene direction strings, camera nodes and speeds

### 01_WELT_UND_PFAD — Zoom In / speed 0.30
> ACT 1 — enter the forest. Move gently and consistently forward along the earthy footpath beside the creek, very slow stabilized forward camera. The visible stream moves naturally between stones, moss and ferns have fine texture; the enormous blue planet stays in the same place in the sky. No animals yet, no change of location. Beautiful gentle sense of depth and discovery.

### 02_BACH_UND_PFLANZEN — Zoom In / speed 0.32
> ACT 2 — continue immediately from the last frame. Keep the same path and creek banks in view. Gentle continuous forward camera motion. The stream flows around the same mossy rocks with crisp small ripples and subtle water caustics; foreground leaves and magenta flowers sway faintly in an occasional breeze. Same trees, same sunlight and planet. No new animal yet; never jump to a new scene.

### 03_ERSTE_BEGEGNUNG — Zoom In / speed 0.27
> ACT 3 — a gentle first encounter while continuing the SAME forest path beside the SAME creek. A SINGLE small friendly blue-green alien amphibian, about the size of a squirrel, peeks slowly from behind existing ferns on the right bank near the water. It has four short sturdy legs, rounded muzzle, two dark curious eyes and subtle natural patterned skin, not frightening. Its body becomes visible by emerging naturally from behind foliage, NOT by growing out of nothing or transforming existing plants. Move the stabilized camera only minimally forward and keep the forest continuous. Other objects remain in place.

### 04_NEUGIERIGES_TIER — Static / speed input 0.20 (ignored by Static)
> ACT 4 — continue with the same small blue-green amphibian if visible in the supplied first frame. Keep exactly its visible size, skin markings, anatomy and position, no replacing or growing it. In a calm, close naturalistic moment the animal breathes slowly, makes one gentle head tilt, blinks once and examines flowing creek water. The camera is stationary so the animal and the sparkling moving stream are the focus. Do not invent a different creature or recompose the forest.

### 05_TIER_AM_WASSER — Zoom In / speed 0.24
> ACT 5 — continue from the exact previous frame, same blue-green four-legged friendly alien amphibian on the same mossy creek bank if present. It takes one or two anatomically consistent careful small steps toward the gently flowing stream and lowers its head inquisitively. Slow subtle forward camera motion continues; do not jump closer or change the scene. The water has realistic continuously moving ripples, and the ferns barely sway. The animal never changes identity or dimensions.

### 06_AUSBLICK_AUF_DIE_WELT — Zoom In / speed 0.28
> ACT 6 — poetic conclusion of the SAME uninterrupted rainforest moment. Continue from the exact supplied last frame. Camera makes a gentle forward push following the creek and the sunlit trail toward a slightly brighter opening between the same trees; maintain the orientation, stream direction, planet and plant arrangements. If the friendly blue-green animal is present, let it remain near the bank naturally without shape changing. Water flows clearly, orchids glow softly in natural daylight, leaves gently move; end on a beautiful stable frame that can serve as the next episode start.

## Required next-day review
1. Does the new horizontal starting crop preserve enough of the wanted scene? If not, create a true landscape reference instead of pretending this portrait crop is an outpainted panorama.
2. Confirm all six MP4s, their decoded final frames, next-start SHA-256 equality, combined MP4, duration, and scene 3 creature emergence.
3. Compare 28-step and 40-step outputs only if controlled reference renders are available. Any claims of identical quality or faster completion require actual GPU measurements.
4. Evaluate soft subject morphing and camera jerk at each seam, despite pixel-perfect end/start image equality: identical boundary frames alone **do not guarantee continuity of motion**.
5. The user explicitly permits minor color/speed variations suitable for TikTok/YouTube; focus on major artifacts rather than perfectionism.

**Privacy:** No personal clips or source pictures were uploaded to this public repository.

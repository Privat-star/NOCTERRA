# NOCTERRA PIKA Test03 V1 -- File integrity manifest

Date 2026-12-10; created by ChatGPT for user's local RTX 4090 ComfyUI Desktop v0.48.0.

## Exact bundled snapshots (SHA-256)
| Filename | Bytes | SHA-256 |
|---|---:|---|
| nocterra_test03.py | 17448 | cca82d37080e1092a552f86716e84021b8f915653f9814d30cac0fd81ae74f59 |
| workflow_API_NOCTERRA_TEST03.json | 4646 | 975cb8e18274c6b10c1832812f17f7e186f6c4e781fe99f03a06e0587b159ba6 |
| 01_START_832x480.png | 919609 | 1fecb1d3203943cd55c8c0ebc514f1ce588d683667f0d317cd70d602febb948e |
| 02_ENDE_832x480.png | 957961 | 4c1c020782d16b78234473c9d0f628b1aedbc9dd6f7b81a3c91db922eac49612 |

## Deliverables tracked in GitHub
- `NOCTERRA_TEST03_FL2VA_OFFICIAL_PATCHED.json` - fully self-contained graphical ComfyUI workflow including subgraph, adapted from official Comfy Org template.
- `NOCTERRA_TEST03_API_WORKFLOW.json` - executable flat 17-node API graph with exact prompt and model inputs.
- `START_NOCTERRA_TEST03.bat` - Windows one-click starter.
- `README_ONECLICK_TEST03.md` - detailed installation, endpoints, settings, risks and debugging instructions.

## Delivered conversation ZIP
- `NOCTERRA_PIKA_TEST03_ECHTER_EIN_KLICK_V1.zip` includes the Python starter, image files, API graph, ASCII BAT, support files and offline validation script.
- The GitHub connector can write UTF-8 text files but not directly upload binary assets from the model's sandbox path; the images and exact Python program are delivered together in the ZIP and their hashes tracked here.
- If archival policy requires all source files committed individually, the exact `nocterra_test03.py` from ZIP still needs to be added to this repository. Do not mark the source-script commit as completed before actually pushing it.

## Offline verification
- Python syntax compiled with py_compile.
- 17-node graph structural assertions passed (image order, model names, sampler and output links).
- PNGs are each 832x480.
- Zip CRC passed.
- BAT encoding ASCII without BOM.
- Live GPU render has NOT been executed.

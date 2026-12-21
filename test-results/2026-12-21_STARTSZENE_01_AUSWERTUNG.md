# NOCTERRA – Startszene 01: Auswertung und Dev-Vergleich

## Referenzrender
- LTX Desktop, LTX 2.5 Fast; Startbild NOCTERRA_START_MASTER_4K.png; Seed 42; 6 s; UI 720p.
- Ergebnis 8726b635-c93f-43bc-b92b-f1ce66e55f70.mp4: 1280 × 704, 24 fps, 145 Frames, 6,04 s.
- Sichtprüfung ausgewählter Frames: Sandpfad und Fluss bleiben räumlich konsistent; natürliche Vorwärtsbewegung; geringe Weichzeichnung am Ende, keine offensichtliche starke Qualitätsverschlechterung. Vordergrundwasser zeigt Bewegung, kleine und besonders entfernte Wasserfälle wirken zu statisch. Exakte Gleichförmigkeit der Kamerageschwindigkeit nicht gemessen.
- Referenz unverändert behalten.

## Nächster Vergleich
ComfyUI Desktop vorhanden und auf v1.3.0 aktualisiert. Download des offiziellen LTX 2.5 22B DEV INT8 ConvRot (21,5 GB dezimal) über Hugging Face gestartet, ca. 98 MB/s bei Prüfung. Noch nicht installiert und noch kein neuer Render gestartet. Bestehende Desktop-Dateien enthalten das Distilled-Modell, nicht Dev. Comfy-Template für I2V ist auf Distilled ausgelegt; nicht einfach Modell austauschen, sondern passenden Dev-Workflow inkl. Scheduler/CFG und Speicherstrategie bestimmen. RTX 4090 mit 24 GB VRAM, 64 GB RAM. Weitere benötigte kompatible Komponenten prüfen.

Geplante Vergleichsbedingungen: gleiches 4K-Startbild, 6 s, 24 fps, tatsächliche Zielauflösung 1280 × 704, Seed 42 soweit unterstützt, gleicher Prompt und Kamerapfad; Dev-spezifische Sampling-Einstellungen getrennt dokumentieren. Beurteilen: Wasserfallbewegung vorn/hinten, konstante Kamera, Qualität zu Beginn/Mitte/Ende, Renderdauer. Keine nachträgliche Schärfung im A/B-Test. Gezielte Wasseranimation erst im Folgetest, falls nötig.

Offizielle Modelldatei: https://huggingface.co/Lightricks/LTX-2.5/blob/main/diffusion_models/ltx-2.5-22b-dev-transformer-comfy-int8-convrot.safetensors

# NOCTERRA V14 — neuer Pika-Wasser-/Naturbewegungstest (2026-12-10)

## Auftrag / Prioritäten
Das erste erfolgreiche Pika-H3-FL2VA-Video wurde vollständig aus Nutzer-ZIP `20.zip` untersucht. Es war technisch ein validierter 5,166688-s-Clip in 832×480 (24 FPS, H.264, 124 Frames, Seed 12802742726693), dessen Wasser und Gischt im Gegensatz zu späteren Iterationen relativ lebendig wirkten. Ungefähr um 3 s erfolgte jedoch ein harter geometrischer Wechsel beim Übergang zwischen separat generierten Start-/Endbildern.

**V14 soll zunächst die natürliche Bilddynamik wiederfinden, nicht 20 Meter nachweisen.** Verbindliche große Kamerafahrt von mindestens 20 m als separates Gesamtprojektziel bleibt offen. Der Nutzer verlangt einen neuen Dschungelabschnitt, neues Start- und Endbild, mäßig höhere Qualität ohne teures Auflösungsexperiment, und einen voll automatisierten Windows-Ein-Klick-Workflow.

## Original als Kontrollgruppe
Quelle: `20.zip` -> `20/ERGEBNISSE/NOCTERRA_PIKA_FL2VA_5M_00001_.mp4`, `20/workflow_API_NOCTERRA_TEST03.json`, `20/nocterra_test03.py`.
- Pika-Modellkette: `MiniMaxH3ImageToVideo` + LoRA `pika_h3_flex_fl2va_v1_bf16.safetensors`.
- Textencoder `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, UNET `minimax_h3_fl2va_pruned_int8_convrot.safetensors`, Video-/Audio-VAE.
- Sampler `lcm`, sechs Schritte per `ManualSigmas`: `1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0`.
- Film 832×480, 124 Frames/24 FPS, 5,166688 s, 5.770.489 Bytes.
- Wichtige Prompt-Stelle im Original: **“water ripples naturally”**. Der Originalprompt enthielt deutlich weniger widersprüchliche Fixierungsanweisungen als spätere Fassungen.
- Positive Beobachtung: Wasserbewegung und Fluss werden vom Nutzer bestätigt und in der Filmsequenz plausibel sichtbar; geometrischer harter Wechsel ungefähr bei 3 s bleibt Fehler.

## V14 Änderungen
- Hochauflösende neue NOCTERRA-Szene mit links verlaufendem Fußweg, rechts dominanter weiß schäumender türkisfarbener Wildwasser-Stromschnelle, Orchideen, dichter Vegetation, entferntem Wasserfall und Planeten im Himmel.
- Zwei neue PNG-Eingangsbilder `01_START_NEU_960x544.png`, `02_ENDE_PFAD_960x544.png`, aus **derselben neu generierten Szene**. Das Endbild wurde durch eine ca. 19–39% bildhöhenabhängige perspektivische Skalierungs-/Remap-Methode mit Fokus auf Weg links abgeleitet, um völlig andere Objektstrukturen zu vermeiden. **Kein echtes gemessenes 3D und weiterhin eine Projektion**; geometrische Änderung ist sichtbar, aber eine echte fünf- oder zwanzig-Meter-Fahrt nicht belegt.
- Testauflösung **960×544**: +30,8 % Bildpunkte ggü. 832×480; deutlich unter V12 2048×1152.
- Ansonsten dieselbe nachweislich akzeptierte 17-Node-Kette: 124 Frames, 24 FPS, Seed 12802742726693, 6 LCM-Schritte.
- Prompt fokussiert auf INDEPENDENT natural motion. Schnelles schäumendes und über Steine strömendes Wasser, sich erneuernde Gischt und kontinuierlich fließende Blasen, leichter Wind an Farnen/Ranken/Orchideen. Klares Verbot des Abdriftens über den Bach; Kamera bleibt auf linkem Fußweg.
- Keine nachträgliche Wasser-Pixelanimation, kein FFmpeg-Schärfen, keine Wasser-Rekodierung, die einen KI-Erfolg vortäuscht.
- MP4 wird aus ComfyUI `/history` über `/view` als Original kopiert.

## Ein-Klick-Paket
Im aktuellen Chat zur Verfügung gestellt: `NOCTERRA_V14_WASSER_DYNAMIK_EIN_KLICK.zip`; enthält:
- `01_START_NEU_960x544.png`
- `02_ENDE_PFAD_960x544.png`
- `03_BILDPAAR_VERGLEICH.jpg`
- `NOCTERRA_V14_API.json`: tatsächlicher komplettes 17-Node-Graph.
- `NOCTERRA_V14_FL2VA_FUER_OBERFLAECHE.json`: bearbeitbarer UI-Workflow mit allen Subgraphen.
- `nocterra_v14_oneclick.py`: Python-Ein-Klick-Starter **auf Basis des real erfolgreich ausgeführten Test03-Skripts**.
- `START_NOCTERRA_V14_EIN_KLICK.bat`: BOM-freie BAT.
- `PARAMETER_V14.json`, `START_HIER.txt`.

## Start / Output
1. Alle ZIP-Dateien in einen neuen Ordner entpacken; Comfy Desktop lokalen Server auf 127.0.0.1:8188 starten.
2. Doppelklick `START_NOCTERRA_V14_EIN_KLICK.bat`.
3. Modell-/Node-Preflight, Upload der beiden neuen Bilder, Submit an `/prompt`, bestätigte Prompt-ID, `/history`-Abfrage und Download in `ERGEBNISSE`.
4. Nicht zusätzlich auf den Demo-Pika-Run-Knopf klicken; der geöffnete UI-Tab ändert sich durch API-Rendering nicht.

## Prüfstatus und verbleibende Grenzen
- **Offline durchgeführt:** ZIP CRC, Python-Syntaxkompilierung, Bildmaße exakt 960×544, 17-Node-Graph und editierbarer UI-Graph.
- **Nicht durchgeführt:** echter RTX4090-GPU-Render von V14; echte Flüssigkeits-/Pflanzenbewegung und Kameraführung erst nach Upload des entstandenen Videos zu beurteilen.
- **Architekturgrenze:** Pika-FL2VA verarbeitet je Job nur zwei Bildreferenzen. Endbild ist keine aus echter 3D-Szene gerenderte Kameraansicht.
- **GitHub:** API-Graph und UI-Graph sind vollständig in `workflows/PIKA_V14/` committed; dieses Dokument zeichnet Entscheidungen/Parameter auf. Der exakte Python-Snapshot und Binärbilder liegen im ausgelieferten ZIP, **nicht byteidentisch im Repository archiviert** (offene Archivierungslücke). Es dürfen keine unzutreffenden Aussagen über vollständige Sicherung getroffen werden.
- **Python-Snapshot SHA256:** `d451e980e7a4cbc43cfb28e6aed2634ce58b92504ace43c707f8b22ea98666fa`.

## Abnahmetests nach Render
1. Wasserbewegung in separaten Standbild-Differenzen innerhalb des rechten Bachbereichs (mehrere Zeitpunkte) und visuell eindeutig bewegter Schaum.
2. Windbewegung von Blättern/Farnen unabhängig von Gesamtbewegung der Kamera.
3. Kamera bleibt am linken Weg; nicht über den Bach.
4. Nicht bloß Zoom oder Szenenmorphing.
5. Früh-, Mittel- und Endschärfe vergleichen; Qualitätsabfall sowie harter Cut explizit dokumentieren.

### Versionsentscheidungen gegen frühere Fehler
V14 ist bewusst ein fokussierter Naturbewegungstest. Falls Naturbewegung nicht entsteht, nicht erneut nur höher skalieren oder stärkere Verbote in den Prompt schreiben, sondern Alternative zur Zweibildkonditionierung/Bewegungssteuerung evaluieren. Keine ungetestete „perfekt“ Behauptung.

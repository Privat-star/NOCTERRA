# NOCTERRA V13 – kurzer Funktions- und Bewegungstest (10.12.2026)

## Ausgangslage / vom Nutzer bemängelte Defizite V12 Segment 01
- 2048 × 1152 benötigte mehr Renderzeit als für iteratives Testen gewünscht.
- Kamera verfolgte NICHT den links verlaufenden Fußweg, sondern verschob/zoomte zur Bachseite.
- Kein klar erkennbar fließendes Wasser und kaum Windbewegung im Blattwerk.
- V12 postprozessierte Wasserflächen erst nach der fertigen 4-Clip-Kette. Dieses Verfahren wird für V13 **vollständig verworfen**.
- Erst nach einem erfolgreich sichtbaren Einzelclip wieder Mehrsegment-Test.

## V13 Paket und konfigurierter Test
ZIP `NOCTERRA_V13_PFAD_WASSER_WIND_EIN_KLICK.zip` lokal erstellt und CRC-validiert (5,954,018 Bytes).
- 1 eigenständiger Pika-H3-Flex-FL2VA Clip, 124 Frames / 24 fps ≈5,17 s.
- 1536 × 864 (statt 2048 × 1152), identische Pika-/MiniMax-Modelle.
- Pika-Sampler: LCM, sechs modellabgestimmte Schritte, keine unbegründete Erhöhung der Sigma-Schritte.
- Seed: 12802742726693.
- 2 Keyframes `NOCTERRA_V13_START_1536x864.png` und `NOCTERRA_V13_END_PATHLEFT_1536x864.png`, bearbeitet aus DEMSELBEN 4K-NOCTERRA-Original, **nicht** aus fertigem Videomaterial.
- Endbild aus Startbild mit projektiver, zur LINKEN Wegtrasse ausgerichteter Vordergrund-Vergrößerung und veränderter Blickachse; Pfad Richtung Bildmitte, Wasser bleibt rechts. Die Projektion wurde so gewählt, dass sie nicht außerhalb der Bildgrenzen sampelt; Rand-Artefakt der ersten Testversion verworfen.
- KEINE Garantie für eine physikalisch echte 3D-Metertranslation: weiterhin 2.5D-Anker, ausdrücklich als Experiment.
- Neuer präziser Prompt steuert separat a) Kamera entlang linker Kurve, b) echtes gurgelndes/strömendes Wildwasser in jedem Frame, c) feine unabhängige Blatt-/Farn-/Orchideenbewegung im Wind, d) gleichbleibende steinerne Geometrie, Planet und Wasserfälle.
- Keine nachträgliche Pixelbewegung von Wasser/Laub; Rohclip muss bestehen.
- Original-MP4 bleibt erhalten. Separater CRF12-Qualitätsexport via FFmpeg mit H.264 (verringert Neukompressionsverluste, schafft keine neuen Bilddetails).
- Die 17-Node-Graph-Datei liegt bei und auf GitHub: `NOCTERRA_V13_API.json`; Original-Graph wird vor Auftrag per `/object_info` validiert, neue Bilder werden automatisch hochgeladen, `prompt_id` bestätigt, Video via `/history` abgeholt. Kein Cloud-Rendering.

## Unveränderte Grundanforderungen fürs Produktionsziel
Die schlussendliche NOCTERRA-Produktion soll über mindestens 20 m entlang des linken Pfades laufen, mit mehreren räumlich kohärenten Kamera-Ankern, bewegtem Wasser und Pflanzen, perfekten Übergängen soweit technisch machbar, farbtreuen hochwertigen Bildern und geringer Kompression. V13 ist ausdrücklich **nur der kurze qualitätssichernde erste Abschnitt**; der 20-m-Nachweis steht aus.

## Start
1. ZIP in eigenen Ordner entpacken.
2. Comfy Desktop lokalen Server auf 127.0.0.1:8188 starten.
3. `START_NOCTERRA_V13_EIN_KLICK.bat` doppelklicken.
4. `logs` und `ERGEBNISSE` prüfen; den erhaltenen 5-s-Clip erneut analysieren.
Kein eigenmächtiges zusätzliches Klicken auf den in der UI offenen alten Pizza-Demoworkflow.

## Tatsächliche Tests vor Auslieferung
- V13 ZIP erfolgreich gebaut und CRC geprüft.
- PNGs 1536 × 864 Pixel geprüft.
- Python lokal per `py_compile` erfolgreich.
- 17-Node-Graph intern strukturell geprüft.
- BAT-Datei BOM-frei ASCII.
- Kein lokaler RTX-4090-Live-Render möglich; das Ergebnis muss am Nutzer-PC geprüft werden.

## Source Code + Versionskontrolle
- Quellcode-Refernz `nocterra_v13_oneclick.py` auf GitHub; Release-Snapshot in ZIP ist eigenständig auf Basis des nachgewiesen funktionierenden V12-Starters abgeleitet. **Diese zwei Implementierungen sind nicht byteidentisch**. Der auszuliefernde Python-Snapshot trägt SHA256 `0de6962ad0cd84f77f20df926be2915ad7a8e681b5cc46971e2e3ddf192582d7` (Zeichen normalisiert vor Speicherung); Nutzer-ZIP ist der maßgebliche Release.
- Das genaue Paket enthält Bilddateien und Prompt. Binäre Assets sind nicht einzeln auf GitHub hochgeladen.
- Nächste Entwicklerpflicht: Release-Python und beide Bilder auf GitHub spiegeln, falls ein geeigneter Binärupload zur Verfügung steht. Keine falsche Behauptung vollständigen GitHub-Backups.

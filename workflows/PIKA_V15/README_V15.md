# NOCTERRA V15 — 3-teiliger Verkettungstest (2026-12-10)

## Release
**ZIP:** `NOCTERRA_V15_DREI_SEQUENZEN_EIN_KLICK.zip` (10,184,407 Byte). Die tatsächlich ausführbare Python-Datei liegt in der ZIP, SHA256 `863cab318ae5fe3f8f3eaefebd46a56457c159766fab7f7eff7cf77116e779da`. **Exakte Binärassets und Python-Release-Datei sind nicht einzeln auf GitHub gespiegelt; diese Archivierungslücke bleibt offen.**

## Anlass
V14 lieferte erstmals wieder überzeugende Bewegung am großen Hintergrundwasserfall und rechten Wasserlauf. Eine linke Wasserschwelle blieb relativ statisch. Nutzer möchte sanft bewegte Lianen, Blatt-/Farnbewegung, weitergehende Pfadfahrt, drei verkettete Segmente und Untersuchung des Qualitätsverlusts bei mehrfacher Generation.

## Implementierter Ein-Klick-Test
- Segment 1 ist **das vorhandene, tatsächlich gerenderte V14-Video**, 960×544, 124 Frames, 24 FPS, ca. 5.17 s. Dieses Video wird **nicht erneut gerendert**.
- Segment 2 beginnt mit dem **exakten extrahierten letzten Bild des vorhandenen V14-Videos**. Zielbild 2 ist eine aus diesem Bild erzeugte **2.5D-perspektivische Vorwärtsprojektion** mit Fokus auf den linken Pfad (Skalierungsfaktor 1.53). **Keine reale 3D-Translation**.
- Segment 3 startet **nicht** mit einem vorab geratenen Bild, sondern mit dem **tatsächlich generierten letzten unkomprimierten Frame von Segment 2**. Hierzu wurden die ComfyUI-Nodes `ImageFromBatch` (Index 123) und `SaveImage` ergänzt; das gespeicherte PNG wird automatisch per `/view` geladen und für den nächsten Job via `/upload/image` hochgeladen.
- Zielbild 3 ist ein weiterer perspektivischer Pfadvorwärtsblick aus Zielbild 2 (Skalierungsfaktor 1.43). Das ist weiterhin eine Näherung aus einem Foto und kann Zoomcharakter nicht vollständig ausschließen. **20 Meter sind nicht nachgewiesen.**
- Die zwei neuen Renderjobs laufen **streng nacheinander**, nicht parallel; je 124 Frames, 960×544, 24 FPS, Pika H3 FL2VA, 6 LCM-Schritte, Seed Basis `12802742726693` plus Segmentnummer.
- Priorität im kurzen englischen Prompt: sichtbar strömendes Wasser mit Schaum über den Steinen, leicht schwankende **hängende Lianen**, unabhängig flatternde Blätter/Farnspitzen, linkem Fußweg folgende Kamerafahrt, kein Abdriften über Wasser.
- Nach dem Render liegen die drei Originalclips separat in `ERGEBNISSE`; mit installiertem FFmpeg wird außerdem ein ca. 15.5-s-Gesamtvideo in H.264 CRF 15 erstellt. Keine nachträgliche Fake-Wasseranimation.
- Offline-Tests: Python-Syntax kompiliert, 19-Node-Graph aufgebaut, PNGs und ZIP-CRC geprüft. **GPU-Render, Serverkompatibilität von ImageFromBatch und sichtbare Pflanzenbewegung sind noch nicht getestet.**

## Dateien im ZIP
`00_V14_BEREITS_GERENDERT.mp4`, `01_V14_ECHTES_ENDBILD_START_V15.png`, `02_ZIEL_SEGMENT2_PFAD_LINKS.png`, `03_ZIEL_SEGMENT3_PFAD_LINKS.png`, `00_ANKER_VERGLEICH.jpg`, `nocterra_v15_oneclick.py`, `START_NOCTERRA_V15_EIN_KLICK.bat`, `NOCTERRA_V15_API_TEMPLATE.json`, `PARAMETER_V15.json`, `START_HIER.txt`.

## Start
1. ZIP in eigenen Ordner entpacken; lokalen ComfyUI Desktop Server 127.0.0.1:8188 starten.
2. `START_NOCTERRA_V15_EIN_KLICK.bat` doppelklicken.
3. Ausgabe unter `ERGEBNISSE`, Logs unter `logs`.

## Auswertung
Wasser rechts / Wasserfall / linke Schwelle getrennt bewerten; Lianen- und Farnbewegung prüfen; auf echten Fortschritt auf dem **linken** Weg achten; Morphing an 5.17 s und 10.33 s prüfen; Anfang/Mitte/Ende auf Schärfe und Qualitätsabfall vergleichen. Bei ungenügendem Vorwärtsfortschritt muss die 2.5D-Bildgeometrie durch eine echte 3D-/Mehransichtenstrategie ersetzt werden, nicht wieder nur höher aufgelöst werden.

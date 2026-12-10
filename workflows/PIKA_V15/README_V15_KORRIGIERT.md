# NOCTERRA V15 — KORRIGIERTES RELEASE (10.12.2026)

## Warum korrigiert?
Die ursprüngliche ZIP `NOCTERRA_V15_DREI_SEQUENZEN_EIN_KLICK.zip` enthielt absichtlich `00_V14_BEREITS_GERENDERT.mp4` (6.307.520 Byte) als bereits fertigen ersten Abschnitt, sodass tatsächlich nur zwei neue Clips gerendert wurden. Der Nutzer erwartete **echte neue V15-Videos** und beanstandete zurecht, dass die ZIP V14-Material enthielt. Die erste Lieferung war missverständlich. Diese Korrektur ersetzt den Ansatz, ohne die ursprüngliche ZIP oder Historie zu überschreiben.

## Neue Version — drei tatsächlich NEUE Renderjobs
Release: `NOCTERRA_V15_KORRIGIERT_3_NEUE_SEGMENTE.zip`
- **Kein V14-MP4 in der ZIP.** ZIP-CRC geprüft und Inhalt kontrolliert.
- Startbild `00_START_AUS_V14_ENDBILD.png`: **ein einziges Standbild** aus dem echten letzten Frame des erfolgreichen V14-Renders. Dieses Bild wird nicht als Videosegment gezählt.
- Zielbild 1 `01_ZIEL_NEUES_SEGMENT_1.png`
- Zielbild 2 `02_ZIEL_NEUES_SEGMENT_2.png`
- Zielbild 3 `03_ZIEL_NEUES_SEGMENT_3.png`
- Neues Segment 1: Startbild V14 -> Zielbild 1, neu rendern.
- Neues Segment 2: **tatsächlich generiertes letztes Rohbild von Segment 1** -> Zielbild 2, neu rendern.
- Neues Segment 3: **tatsächlich generiertes letztes Rohbild von Segment 2** -> Zielbild 3, neu rendern.
- Zu diesem Zweck `ImageFromBatch` mit `batch_index=123,length=1` und `SaveImage` für den letzten Rohframe im 19-Node-Graph. Der nächste Job startet erst nach dem vorherigen Job.
- Alle drei Clips: Pika H3 FL2VA, 960×544, 124 Frames, 24 FPS, LCM sechs Schritte, Seed Basis 12802742726693 + Segmentnummer.
- Ziel: insgesamt ca. 15,5 Sekunden **neu gerendertes Material**, bei vorhandenem FFmpeg automatische H.264-CRF15-Zusammenfügung.
- Wasserströmung und sanft schwingende Lianen im Pika-Prompt, keine nachträgliche Pixelanimation.
- Kameraführung auf linkem Pfad. Zielbilder sind weiterhin 2.5D-Projektionen desselben Motivs, keine echten 3D-Kamerapositionen; **20 Meter sind nicht garantiert**.

## Start
1. ZIP in eigenen Ordner entpacken; ComfyUI auf `127.0.0.1:8188` laufen lassen.
2. `START_NOCTERRA_V15_KORRIGIERT.bat` doppelklicken.
3. Neue Originalclips und optionaler Gesamtschnitt unter `ERGEBNISSE`, Logs in `logs`.

## Inhalt / Integrität
- `nocterra_v15_korrigiert_oneclick.py`
- `START_NOCTERRA_V15_KORRIGIERT.bat`
- `NOCTERRA_V15_API_SEGMENT_1.json` (19 Nodes)
- `PARAMETER_V15_KORRIGIERT.json`
- `00_START_AUS_V14_ENDBILD.png`, `01_ZIEL_NEUES_SEGMENT_1.png`, `02_ZIEL_NEUES_SEGMENT_2.png`, `03_ZIEL_NEUES_SEGMENT_3.png`
- `00_BILDPAAR_KONTROLLE.jpg`, `START_HIER.txt`
- **Kein `.mp4` im ZIP**, bestätigt.
- ZIP-Größe: **4.826.795 Bytes**; SHA256 `ad7f259932cbb17f82d965de707b370de7f447d957e2a7aeaa859707953dd077`.
- Exakte Python-Datei SHA256 `453c302d78948e52d03cb79f1d05e8962129543ec67c996c867eb187e2595db1`.

## Prüfungen
- Python-Syntax: bestanden.
- ZIP-CRC: bestanden.
- API-Graph 19 Nodes, letzter Frame Index 123: geprüft.
- **Mock-End-to-End-Test**: drei neue `/prompt`-Submits, tatsächliche Verwendung der jeweiligen heruntergeladenen letzten Bilddatei für den Folgejob, kein V14-Video kopiert: bestanden.
- **Echter GPU-Render / Modell- und Node-Kompatibilität / Wasser- und Windbewegung: noch NICHT getestet.**

## Dokumentationslücke
Dieses README ist auf GitHub archiviert. Das exakte ausführbare Python-Skript und die vier binären PNGs liegen in der verifizierten ZIP, sind aber mit dem hier verfügbaren GitHub-Textdateiwerkzeug **noch nicht einzeln im Repository gespiegelt**. Deshalb keine Behauptung, GitHub enthalte alle Binärassets. GitHub-Quelltextversion muss bei künftigem vollständigem Binary-Upload mit obenstehenden Hashes abgeglichen werden.

## Abnahme
Die drei neuen Videodateien müssen existieren, Wasser soll sichtbar fließen, hängende Lianen sich leicht bewegen, Kamera dem linken Pfad folgen und die Bildqualität über alle drei Segmente möglichst stabil bleiben. Alle tatsächlichen Resultate nach Nutzer-Render ins Testprotokoll aufnehmen.

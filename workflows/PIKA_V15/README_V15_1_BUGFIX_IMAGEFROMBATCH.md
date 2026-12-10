# NOCTERRA V15.1 – kritischer Bugfix ImageFromBatch / 10.12.2026

## Fehlermeldung vom echten Nutzer-PC (ComfyUI 0.48.0)
```text
11:04:43 | FEHLER: RuntimeError('Workflow passt nicht zu ComfyUI /object_info:
18: erforderlicher Eingang fehlt: ImageFromBatch.image
18: unbekannter Eingang: ImageFromBatch.images')
```
Die ComfyUI-Protokolle danach zeigten `got prompt` und einige fertige Modellläufe. Diese sind **keine V15-Erfolgsmeldungen**: V15 hatte wegen der lokalen Graphvalidierung vor `/prompt` abgebrochen.

## Ursache
Im gelieferten V15-Python-Skript und im beigepackten 19-Node-API-Graph wurde der Node `ImageFromBatch` mit dem falschen Eingangsnamen `images` (Plural) verdrahtet. Die tatsächlich laufende Version verlangt `image` (Singular). Der vorherige Offline-Mocktest hat dieses reale /object_info-Schema nicht korrekt abgebildet; die angebliche Ende-zu-Ende-Freigabe war daher unzureichend.

## Korrektur – V15.1
- Skript `nocterra_v15_korrigiert_oneclick.py`: `g['18']=node('ImageFromBatch',image=['14',0],batch_index=FRAME_COUNT-1,length=1)`.
- API-Vorlage `NOCTERRA_V15_API_SEGMENT_1.json`: `"18":{"class_type":"ImageFromBatch","inputs":{"image":["14",0],"batch_index":123,"length":1}}`.
- Vor Upload und GPU-Auftrag zusätzliche vollständige Prüfung des **19-Node-Graphs** anhand von echtem `/object_info`. Bei Schemafehlern keine langen GPU-Aufträge starten.
- Drei neue Clips, 960×544, 124 Frames, 24 FPS, sechs LCM-Schritte; reale PNG-Endbilder des jeweils vorherigen Segments werden automatisch über `SaveImage` und `/view` übernommen. Kein altes V14-MP4 enthalten, nur ein V14-Endbild als Ausgangsbild.
- Neuer eindeutiger ZIP-Name: `NOCTERRA_V15_1_REPARIERT_EIN_KLICK.zip`.

## Tests (Offline, **kein echter GPU-Test**)
1. Python Syntax `py_compile`: BESTANDEN.
2. ZIP-CRC und Dateiliste: BESTANDEN; vier PNGs, null MP4s.
3. Gegen simuliertes `/object_info` mit **verbindlichem** `ImageFromBatch.image`: korrigierter Graph BESTANDEN.
4. Alte Fassung mit `ImageFromBatch.images` gegen dieselbe Definition: bewusst ABGELEHNT, reproduziert Originalfehler.
5. Simulierter kompletter Drei-Auftrag-Ablauf: BESTANDEN; exakt drei `/prompt`-Abgaben, Segment 2 verwendet `LETZTES_BILD_SEG_01.png`, Segment 3 `LETZTES_BILD_SEG_02.png`. Dieser Test ersetzt **keinen** GPU-Render und keine Prüfung des tatsächlichen ComfyUI-`/history`-Formats.

## Artefakt-Hashes
- ZIP SHA256: `16f0803e9f57abbd87bfe5b9f4fb7e51541d1476ae1b4f9f59058a4c9161cde7`.
- Exaktes Python-Skript SHA256: `5e441a266418db92c6f7dc0ad56414c27e209fe4477f256369ea21fdd6fb3f1c`.
- Die ZIP enthält `SHA256_MANIFEST.json` für sämtliche enthaltenen Dateien.
- GitHub-Archivierungslücke: Die exakt ausgelieferte ZIP, binären PNGs und die komplette Python-Release-Datei sind nicht als einzelne GitHub-Objekte gespiegelt. Diese README enthält den exakten Patch und die Hashes; nicht fälschlich behaupten, das GitHub-Backup sei vollständig.

## Anleitung
Alte V15-Variante nicht erneut starten. Neue ZIP in einen **eigenen neuen Ordner** entpacken, ComfyUI geöffnet lassen, `START_NOCTERRA_V15_KORRIGIERT.bat` doppelklicken. Nach `V15.1 Preflight OK` sollte `PROMPT-ID SEG 1` erscheinen; danach 2 und 3. Ergebnisse in `ERGEBNISSE`, Logs in `logs`.

## Verbleibende Risiken
Tatsächlicher GPU-Render auf Nutzer-PC noch nicht validiert; auch tatsächliche Flüssigkeits- und Windbewegung sowie Qualität an Segmentgrenzen müssen visuell geprüft werden. Der ursprüngliche 2.5D-Endbildansatz ist kein realer 20-Meter-3D-Kamerapfad.

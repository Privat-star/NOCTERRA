# NOCTERRA V12 — 5 Anker, 4 Pika-Segmente, fließendes Wasser (10.12.2026)

## Auftrag / Fehlerkorrektur
Nutzer beanstandet Test05 V2: fast statische Kamera und unbewegter Fluss. Diese Version berücksichtigt zusätzlich die ausdrücklich verlangten 20 m Bildfortschritt, mehr Anker, stärkere Qualität, geringere Video-Kompression und vollständig automatisierten lokalen Test. Keine falsche Zusage einer **metrisch realen** 20-m-Bewegung; das Ursprungsmaterial ist nur ein 2D-Master.

## Fertiges User-Artefakt
`NOCTERRA_V12_EIN_KLICK_2K_20M_WASSER.zip` (26.971.608 Bytes), abgelegt in ChatGPT-Konversationsdateien. ZIP CRC geprüft.

Lieferumfang:
- `MASTER_ORIGINAL_3840x2160.jpg` — ursprüngliches 4K-NOCTERRA-Master, nicht aus alten Videoframes.
- `ANKER_00_00M_VISUELL_2048x1152.png`
- `ANKER_01_05M_VISUELL_2048x1152.png`
- `ANKER_02_10M_VISUELL_2048x1152.png`
- `ANKER_03_15M_VISUELL_2048x1152.png`
- `ANKER_04_20M_VISUELL_2048x1152.png`
- `ANKER_UEBERSICHT.jpg` — prüfbarer Kontaktbogen.
- `NOCTERRA_V12_API_TEMPLATE.json` — vollständige 17-Node-Pika-FL2VA-API, mit geändertem Wasser-Prompt.
- `nocterra_v12_oneclick.py` — vollständiges ausführbares Python-Skript.
- `START_NOCTERRA_V12_EIN_KLICK.bat` — BOM-freie Windows-Startdatei.
- `PARAMETER_V12.json`, `START_HIER_LESEN.txt`.

## Exakte Herstellung der fünf Anker
Bildgrundlage ist EIN natives 3840 × 2160 Bild. Fünf Ansichten mit 2.5D-Projektionsverfahren, steigender Vordergrundvergrößerung und blickrichtungsabhängiger Verschiebung. Formel: `z=1+t*(0.40+1.08*near)`, `near=clamp((y/H-.19)/.81,0,1)^1.55`, `t=0,.25,.5,.75,1`; dynamischer Projektionsmittelpunkt `cx=.47+.035*t`, `cy=.31`. OpenCV remap Lanczos4, jedes Bild 2048 × 1152, Verlustfrei-PNG. Alle markanten Objekte werden aus **demselben** Ursprungsbild projiziert, nicht unabhängig neu generiert. Nahe Objekte ändern ihren sichtbaren Maßstab deutlich stärker als ferne.

**Wichtig**: Die 0/5/10/15/20-Meter-Namen sind geplante VISUELLE Etappen, keine gemessenen realen Meter; der 2.5D-Ansatz kann keine durch die Kamera verdeckten Szenenteile korrekt rekonstruieren. Keine Garantie „perfekter Übergang“ ohne validierten Render.

## Vier aufeinanderfolgende Pika-Renderläufe
- Modell: Pika H3 Flex FL2VA lokal, fünf bereits installierte Pika/MiniMax-H3-Gewichte, keine kostenpflichtige Cloud.
- Jeder Teil: 2048 × 1152, 124 Frames, 24 FPS, ca. 5.167 Sekunden.
- Summe: 496 generierte Frames (vor kurzer Überblendung), später ca. 20.125 Sekunden finale Laufzeit.
- 5 Anker, 4 direkt verbundene Abschnitte: exakt identische Datei an jeder Segmentgrenze.
- Pro Segment aktualisierter Prompt mit `{SEGMENT}`, fortlaufender Seed (12802742726693 + Teilindex).
- LCM-Sampler **absichtlich sechs** Modellschritte: Pika ist auf sechs Schritte destilliert. Willkürlich mehr Sampling-Schritte ohne neue Sigma-Kurve wären unvalidiert; die zeitliche Zwischenauflösung steigt hier durch mehr Segmente/Anker.
- Pika-SaveVideo wird mit `mp4`, `h264`, `crf=12` versucht. Falls Nodes ältere dynamische Codec-Schemas haben, einmaliger Format-Fallback `auto`. Das End-Master wird immer mit `libx264 -preset slow -crf 12` neu kodiert.

## Video-Postproduktion im One-Click
- 4 Teile werden per FFmpeg xfade mit 0.18 Sekunden kurzer Überblendung verknüpft, Ausgabe `ERGEBNISSE/NOCTERRA_V12_20M_2K_MASTER_CRF12.mp4`.
- Danach räumlich begrenztes animiertes Fließwasser: OpenCV HSV-Maske für cyan/türkisfarbene Pixel im unteren rechten Bachbereich; über die Zeit bewegtes Remapping auf den Wasserbereich, Steine/Ufer werden weitestgehend ausgespart. Ausgabe `ERGEBNISSE/NOCTERRA_V12_FINAL_WASSER_2K_CRF12.mp4`.
- Beide Ergebnisse werden erhalten. Die Wasserstufe ersetzt keine physikalische Flüssigkeitssimulation, erzwingt jedoch sichtbare Texturbewegung statt bloß statischer Wasserdarstellung.
- FFmpeg wird über PATH bzw. `imageio_ffmpeg` ermittelt; notfalls kostenfrei über pip installiert.
- Bei Fehlern: alle vier `prompt_id` und API-JSONs in logs; erfolgreiche vorangegangene Segmente bleiben als MP4 erhalten.

## Tests und offene Punkte
- V12 Python: `py_compile` erfolgreich.
- 17-Node API-JSON-Struktur und Auflösung geprüft.
- Fünf PNG-Dateien erzeugt, Original-4K-Master gesichert, Kontaktbogen kontrolliert.
- ZIP vollständig CRC-validiert.
- **FFmpeg-Integrationstest tatsächlich ausgeführt**: vier synthetische 124-Frame-Clips zu einer 20.125s MP4 mit `xfade` und CRF12 verbunden; Wasser-Postprozess auf 480 Frames erfolgreich ausgeführt.
- Nutzerseitige RTX-4090-Ausführung **noch ausstehend**. 2048 × 1152 ist höherer VRAM-/Zeiteinsatz; nicht garantieren, dass die vier aufeinanderfolgenden Pika-Renders durchlaufen.
- Wasser-Flow hängt von lokalem OpenCV ab; bei fehlendem cv2 wird der bereits erzeugte 2K-Master behalten und der Umstand ausdrücklich geloggt.
- Render-Resultat muss auf Bildsprünge, Bewegungsmaß, Weißwasser und Schärfe untersucht werden, bevor irgendeine Freigabe für den 3-Minuten-Film erfolgt.

## Sicherung / SHA256
- Konversations-ZIP: `NOCTERRA_V12_EIN_KLICK_2K_20M_WASSER.zip`
- EXAKTES im ZIP enthaltenes `nocterra_v12_oneclick.py`: `ec943dbe059262c7eaaad88a5e7d780fc4787e1b38c732d75ae47df518ae8840`, 19.435 Bytes.
- GitHub `nocterra_v12_oneclick.py` ist eine **weitere vollständig archivierte Referenzimplementierung** mit denselben Kernfunktionen; der exakte Release-Snapshot ist über SHA256 und das ZIP dokumentiert (kein falscher Anspruch byteidentischer Dateien).
- GitHub `NOCTERRA_V12_API_TEMPLATE.json` dokumentiert Prompt und Graph.

## Weiterentwicklung
Für garantierbare echte 20-m-Translationsbewegung und physikalisch perfekte 3D-Konsistenz wäre ein echtes 3D-Szenenmodell / Gaussian Splatting / Multiview-Aufnahme erforderlich; 2D-Keyframes allein genügen nicht. Ziel des Tests ist deutliche sichtbare Bewegung mit derselben Landschaft und lebendigem Wasser.
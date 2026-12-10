# NOCTERRA — Lückenloses Entwicklungsprotokoll und Entscheidungsstand
Stand: 2026-12-10, nach Rückmeldung zu V13 und vor V13-Naturbewegungstest.

## 1. Verbindlicher Auftrag
Der Nutzer verlangt, dass sämtliche Entwicklungsschritte, Prompts, vollständigen Workflows, Quellcodes, Konfigurationen, Parameter, Seeds, Testläufe, Resultate, Fehler, Ursachen, Entscheidungen, Nacharbeiten, Renderzeiten und Wiederherstellungshinweise fortlaufend **im GitHub-Repository Privat-star/NOCTERRA** dokumentiert werden. Kein Ersetzen dokumentierter Tatsachen durch unbelegte Erfolgsmeldungen. Keine Zugangsdaten/Privatdaten ins Repository.

## 2. Bisheriger Ablauf, chronologisch

### Vorbereitende NOCTERRA-Arbeit (V16–V18/Wan, Dezember 2026)
- Ziel: fotorealistisches, durchgehend scharfes und farbtreues Alien-Dschungel-Musikvideo (~2:58–3:00) zu Originalmusik »The Weight of Fulfillment«.
- Zentrale Vorgaben: aufeinanderfolgende Kamerafahrten, geeignet zum späteren nahtlosen Schnitt; überwiegend 16:9.
- Testprobleme mit WAN-basierten Workflows: Stillstand, Morphing, wechselnde Landschaften; Wunsch nach GitHub-Dokumentation jeder Version.

### Pika H3 Flex FL2VA Test 01–03
- Offizielle ComfyUI-Pika-FL2VA-Vorlage als Grundlage; lokale Installation ComfyUI 0.48.0, Windows, RTX 4090, Python 3.13, GPU ca. 24 GB, RAM ca. 64 GB.
- Fünf benötigte Modelle erfolgreich installiert; lokale ComfyUI-API über 127.0.0.1:8188.
- Test 03: 832×480, 124 Frames, 24 FPS, Seed 12802742726693, Pika-LCM-Sampler mit 6 modellabgestimmten Sampling-Schritten. Erfolgreicher lokaler Render, Log: 119,17 s Gesamtdauer.
- Erster Film zeigte sichtbare Vorwärtsbewegung und bewegtes Wasser, aber deutlichen Landschafts-/Geometriesprung um grob 2,75–3,1 s. Ursache: voneinander unabhängig generierte Start-/Endbilder bilden keine hinreichend konsistente Szene.
- Fehleranalysen: `experiments/2026-12-10_PIKA_FL2VA_TEST03_VIDEO_ANALYSIS.md`.

### Test 04
- Qualitätstest von 832×480 auf 1024×576, ansonsten weitgehend identische Parameter/Endpunktkonfiguration.
- Bildqualität nur moderat besser, Geometrieproblem nicht behoben. Wichtiger Fehler des Assistenten: Nutzer wünschte **zugleich** Übergangsverbesserung; diese wurde bei V04 nicht implementiert.
- Technische Unterlagen unter `workflows/PIKA_TEST04/`.

### Test 05 / 05 V2
- Eine ursprüngliche Test05-Idee nutzte einen Frame aus einem schlechter aufgelösten früheren Video als Endbild. **Verworfen auf ausdrückliche Nutzerkritik:** Keine niedrig aufgelösten Video-Frames als hochwertige Master-Keyframes wiederverwenden.
- Test05 V2 nutzte hochwertige Quellbilddaten und daraus abgeleitete 2.5D-Ansichten, 1536×864 Render. Nutzerbericht + Sichtung: minimale Vorwärtsbewegung (~0,5 m Eindruck), ruhiges Wasser, die Szene wirkte wie ein Standbild mit Zoom. Vergrößern/Remapping eines Fotos erzeugt keine echte 3D-Kamerawegstrecke.
- Unterlagen `workflows/PIKA_TEST05_V2/`.

### Test 12 (V12, vierteilige Clipkette)
- Vier Pika-Videosegmente aus fünf Ankerbildern, 2048×1152, 124 Frames/24 fps pro Segment; visuell angestrebte 20-m-Strecke.
- Die Ankerbilder waren ausschließlich perspektivisch remappte 2D-Ansichten *eines* Originalbildes, keine gemessenen realen 3D-Kamerapositionen. 0/5/10/15/20-m-Namen nur Platzhalter für visuelle Fortschrittsziele.
- Im V12-Skript ist eine **nachträgliche Pixelverformung des Wassers** erst nach dem Zusammenfügen der vier Segmente vorgesehen. Der Nutzer lehnt das als Grundlösung ab; diese Methode ist für die künftige Architektur VERWORFEN. Wasserbewegung und Flora sollen bereits im Video-KI-Render entstehen.
- Echtes V12 Segment 01 vom Nutzer hochgeladen und gesichtet: Kamera weicht vom linken Fußweg in Richtung Bach ab; keine überzeugende Strömung, kaum Blätter-/Windbewegung; zoomähnliche Perspektive.
- Fehleranalyse: `experiments/2026-12-10_NOCTERRA_V12_SEG01_FAILURE_ANALYSIS.md`.
- Vollständige frühere V12-Paket-/Workflow-Doku unter `workflows/PIKA_V12/`.

### V13 — aktueller Zustand
- V13-Paket bereits erstellt, noch **NICHT** durch den Nutzer testweise gerendert.
- 1536×864 für schnelleres Feedback, einzelner ca. 5,17-s-Clip.
- Neuer Pika-Prompt verlangt während des generativen Renderns getrennt: (1) Kamerafahrt auf dem linken Fußweg, (2) kräftiges Wasser und Wasserfälle, (3) leichte unabhängige Bewegung von Blättern, Farnen und Ranken; keine nachträgliche Pixelanimation.
- **Bereits vor Test erkannt und eingeräumt:** V13-Start/End-Keyframes sind wieder nur nahezu identische 2.5D-Remaps. Daher V13 als Versuch für 20-m-Kamerafahrt ausdrücklich **ungeeignet / nicht freigegeben**. Dieser Fehler ist trotz vorheriger Erkenntnis erneut in die Version gelangt; wichtiges Regressionsthema.
- Entscheidung 2026-12-10: **V13 höchstens einmal als eng begrenzten, ca. fünfsekündigen Test der Naturbewegung ausführen, nicht als Kamerafahrt freigeben.**
- Offener Test: Wasser fließt im gerenderten Rohclip? Blätter/Pflanzen bewegen sich sichtbar? Änderung gegen ursprünglichen niedrig aufgelösten Test03 vergleichen.
- Wenn Naturbewegung nicht funktioniert, reicht Prompt-Modifikation allein offenbar nicht aus; alternativen Bewegungssteuerungsansatz prüfen.
- Dateien unter `workflows/PIKA_V13/`; das veröffentlichte ZIP enthält den tatsächlichen Release-Snapshot. Die GitHub-Referenz-Pythonquelle ist laut Dokumentation **nicht byteidentisch**. Das ist eine offene Archivierungslücke, die nicht als erledigt ausgegeben werden darf.

## 3. Verbindliche Anforderungen für V14 / weitere NOCTERRA-Versionen
1. Kamera folgt **sichtbar dem LINKS gelegenen geschwungenen Fußweg**, niemals quer über den Bach. Blick- und Bewegungsrichtung an Wegkrümmung ausrichten, Wegbegrenzung konsequent respektieren.
2. **Mindestens 20 m als gewünschter räumlicher Kamerafortschritt** über die Filmsequenz. Nicht bloß „20 m“ auf identische/leicht gezoomte Bilder schreiben. Wenn echte Meter nicht kalibrierbar sind, klar zwischen Streckenziel und gemessener Strecke unterscheiden.
3. Räumlich zusammengehörende **hochqualitative Start-, Zwischen- und Endbilder**, mit sichtbarem Fortschritt zwischen den Positionen. Keine bloßen Zoom-Crops als Beleg für echte Translation und keine Lowres-Videoextrakte als hochwertige Master.
4. **Deutlich erkennbar fließendes Wasser**: Strömung über Felsen, sich bewegender Schaum, Stromschnellen, Gischt, kontinuierlich herunterfallende Wasserfälle — bereits in jedem KI-generierten Rohsegment.
5. **Bewegte Natur**: leichter Wind, feine Bewegung an Blättern, Farnen, Orchideen und Ranken; feste Felsen und Baumstämme dürfen nicht „wandern“.
6. **Weiche Übergänge** und räumliche Kontinuität aller Landmarken. Das Endbild eines Segments ist Startbild des nächsten; keine Morphing-/Teleport-Effekte.
7. Testauflösung zunächst **1536×864** statt 2048×1152, um Renderzyklen zu beschleunigen. Höhere Auflösung erst nach bestandenem Bewegungs- und Pfadtest. 16:9, 24 FPS als Ausgangspunkt.
8. Modell Pika H3 Flex FL2VA: technische Beschränkung **nur zwei Referenzbilder pro einzelnen Job**; mehrere Zwischenbilder erfordern mehrere koordinierte Jobs. 6 LCM-Schritte sind auf das Modell abgestimmt; mehr Schritte nur mit getesteter kompatibler Sigma-Kurve/Sampleränderung, nicht blind erhöhen.
9. Möglichst wenig verlustbehaftete Endkodierung, unabhängig von tatsächlich vom generativen Modell erreichten Details. Keinen Qualitätszuwachs allein durch CRF-Ummuxen behaupten.
10. Ein-Klick bedeutet automatische Prüfung, Upload der Bilder, reale API-Job-Abgabe, bestätigte `prompt_id`, Abfrage der Ergebnisse, Ablage und aussagekräftige Fehlerlogs.
11. **Vor Auslieferung** die tatsächliche Abweichung der Ankerbilder, die Wegführung und alle Anforderungen aus diesem Dokument prüfen. Eine bloße optische Ähnlichkeit der Bilder genügt nicht.
12. **GitHub:** Vollständige Quelltexte, Prompts, Graphen, Versionshinweise, Prüfergebnisse und Entscheidungen dort versionieren. Veröffentlichung sensibler Dateien vermeiden; exakte Release-Artefakte und ihre GitHub-Gegenstücke vergleichen.

## 4. Wiederkehrende Fehlerursachen / Antiregression
- Anforderungen nur teilweise übernommen (V04 ausschließlich Auflösung, obwohl Übergänge ebenfalls gefordert).
- Oft identische oder bloß gezoomte Keyframes, trotz wiederholter Vorgabe „deutlich weiter auseinander“.
- Aus Problem „harte Morphing-Cuts“ unzutreffend gefolgert, man müsse Differenz so minimieren, dass die Kamera gar nicht mehr sichtbar vorankommt.
- Fehlende unabhängige Wasser-/Pflanzenbewegung.
- Ungeeignete Wasser-Pixelnachbearbeitung als Ersatz für generatives Animieren.
- Quellcode-/ZIP-/GitHub-Gleichstand nicht durchgängig gewährleistet.
- Zu früher Erfolgston ohne echte Video-Qualitätsprüfung.

## 5. Prüfstatus (ehrlich)
| Prüfschritt | Status |
|---|---|
| Pika Test03 lokal gerendert | bestätigt |
| V12 Segment01 lokal gerendert und betrachtet | bestätigt — inhaltlich nicht bestanden |
| V13 technisch als ZIP erstellt | bestätigt laut vorheriger Versionierung |
| V13 Naturbewegung im echten Video geprüft | **OFFEN** |
| V13 20-m-Wegfolge erfüllt | **NEIN — Anker ungeeignet** |
| V14 3D-/Mehransichtenpfad implementiert | **NEIN — offen** |
| Lückenlose Archivierung sämtlicher früherer binärer ZIPs/Quell-Snapshots auf GitHub | **NICHT nachgewiesen; Lücken offen** |

## 6. Nächste konkrete Schritte
- V13 nur als Test der Wasser-/Blattbewegung rendern, echte 5-s-MP4 gegen Kriterien prüfen, Resultat/Prompt-ID/Renderdauer dokumentieren.
- Für V14 eine geeignete echte räumliche Kamerabahn mit kontrollierten Ansichten entlang des linken Pfades auswählen/erstellen; erst nach Sichtprüfung der Keyframes die Renderautomation bauen.
- Übernahme- und Regressionscheck gegen dieses Dokument bei jeder weiteren Version verpflichtend.
- Quelltext und Grafikassets der bisherigen Release-ZIPs bei geeignetem Uploadverfahren vollständig sichern; GitHub-Quelltext gegen ausgelieferte ZIPs vergleichen, Abweichungen korrigieren.

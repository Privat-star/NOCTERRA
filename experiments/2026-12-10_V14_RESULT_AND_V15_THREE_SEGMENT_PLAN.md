# NOCTERRA V14 Ergebnis / V15 Testentscheidung — 2026-12-10

## Eingangsdatei
Vom Nutzer hochgeladen: `NOCTERRA_V14_WATER_FIRST_960_00001_.mp4`. Lokale ffprobe: 960×544, 24 FPS, 124 Frames, 5.166688 s, 6,307,520 Bytes. Frame-Kontaktbogen (0–4 s) angesehen.

## Nutzerbeobachtung
- Deutliche Verbesserung: großer Wasserfall im Hintergrund fließt, kleiner Wasserlauf rechts funktioniert.
- Linke Wasserschwelle wirkt unbewegt, teilweise Wasserstillstand.
- Hängende Lianen, Blattwerk und Farn sollen sich leicht im Wind bewegen.
- Kamerafahrt wirkt kurz und eventuell bereits „mitten im Weg“ gestartet.
- Interesse an 3–4 zusammenhängenden Szenen und daran, ob Bildqualität am Ende schlechter wird.

## Technische Einordnung
- Zweibild-Pika-FL2VA ist nach V14 für fließendes Wasser prinzipiell brauchbar, aber nicht gleichmäßig über alle Bildbereiche.
- Drei eigenständige Pika-Jobs können über den exakten letzten *gerenderten* Frame des vorherigen Clips als Startbild verbunden werden. Es ist aber unbewiesen, ob dabei ein Qualitätsschwund auftritt; deshalb kontrollierter Dreiteiler-Test.
- **Nicht** alle drei Clips gleichzeitig vorab mit unabhängig erfundenen Keyframes rendern. Zuerst ein Segment fertigstellen, letzten gerenderten Frame verlustfrei extrahieren, als exakten Anfang des nächsten verwenden. Das nächste Endbild muss zur selben Szene und dem weiteren linken Wegverlauf passen; kein bloßer Zoom-Crop als 20-m-Beleg.
- Der letzte Videoframe ist für visuelle Kontinuität geeignet, jedoch kann das Modell bei iterierter Verwendung Details verlieren; deshalb Test der Schärfe an Segmentgrenzen.
- Der Nutzer hat V14-Clip bereits hochgeladen; kein Grund, erneut dieselbe Bewegung zu rendern.

## V15 Ziel
1. Erstes Segment ggf. vorhandenes V14 als Baseline verwenden (falls es in der finalen Kette bleiben soll), damit kein erneutes Rendern des gleichen Ausgangs notwendig ist.
2. Segment 2 und 3 mit Endbild des jeweils vorherigen realen Outputs starten.
3. Wasser und Wind im Prompt mit kurzen klaren positiven Anweisungen priorisieren: „river constantly flows and foams over rocks“, „hanging vines sway gently“, „fern fronds and leaf tips flutter independently“, separate Bewegung zur Kamera.
4. 960×544, 24 FPS, 124 Frames, 6 LCM-Schritte als Kontrollparameter beibehalten; nur einen Faktor pro Vergleich ändern.
5. Kamera strikt entlang des linken Fußwegs; merkliche räumliche Vorwärtsbewegung, kein Drift über Wasser.
6. Prüfung bei 0 s, 2.5 s, 5 s, 7.5 s, 10 s, 12.5 s, 15 s: Schärfe, Landmarken, Pfad, Wasser, Wind, Morphing und harte Übergänge. Keine falschen Zusagen über 20 m.
7. Keine nachträgliche Pixelanimation des Wassers; kein Upscaling als Ersatz für Dynamik.

## Status
V14 tatsächlicher Render: bestätigt. V15 noch nicht gerendert, keine Garantie, dass Endbild-Rekursion und Windbewegung gelingen. Dieses Dokument ist die Arbeitsplanung, nicht ein fertiges V15-Release.

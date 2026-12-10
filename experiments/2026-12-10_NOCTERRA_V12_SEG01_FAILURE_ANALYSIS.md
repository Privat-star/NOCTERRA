# V12 Segment 01 — Fehlanalyse und verbindliche Korrekturplanung

Datum: 2026-12-10. Originalvideo vom Nutzer: `NOCTERRA_V12_SEG_01.mp4`.

## Sichtkontrolle
- 2048 × 1152, 124 Frames, 24 FPS; Datei 16,476,343 Byte.
- Sechs Standbilder bei Frames 0,24,49,74,99,123 aus dem echten Upload gesichtet.
- Rechts vom Bild bewegt sich das Bachbett relativ zum Bildausschnitt; die Gesamtbewegung entspricht aber weitgehend perspektivischer Größenänderung. Linker Pfad wird nicht sauber verfolgt; die Projektion führt den Blick im Verlauf zum Wasser, nicht entlang der Kurve im linken Fußweg.
- Blattwerk/Kronen weitgehend unbewegt, feine Wasserströmung in Videobildern visuell nicht überzeugend; die River-Eigenbewegung wird von der allgemeinen Kameratransformation überlagert.
- Nutzer meldet besonders bemerkbar: gar kein lebendiges Wasser, Pfad wird verlassen und Richtung Fluss geflogen, keine Windbewegung.

## Konkreter Architekturfehler
V12 basiert auf fünf perspektivisch remappten 2D-Ankerbildern EINER Ansicht, ohne realen Tiefenverlauf und ohne Pfadkurven-Kameraposition. Das gibt dem FL2VA-Modell faktisch einen Zoom-/Warp-Bewegungsvektor, nicht den gewünschten Dolly entlang des linken Pfades. Die Anker sind nicht metrisch wirklich 5/10/15/20 Meter auseinander: Metrikbezeichnungen sind nur symbolisch.

Die im V12-Oneclick-Skript implementierte Wassernachbearbeitung erfolgt **erst nach vier Pika-Renders und dem finalen Zusammenfügen**; das erste Segmenteinzelvideo ist daher erwartungsgemäß ohne diese Stufe. Die Postprocessing-Stufe basiert auf region-maskiertem Pixelremapping und kann kein physikalisch korrektes Wasser simulieren.

## Korrekturbedingungen für nächsten Versuch
1. Auf Basis der realen Pfadkurve: Kamerapfad-Wegpunkte entlang des LINKEN Weges, nicht eine zentrische Skalierung über Fluss. Wenn möglich Kameraszene per echter Geometrie / Depth map / Multi-view oder 3D aufgebaut. Zielhafte Kamera-Translation in mehreren Richtungsvektoren entsprechend Pfadverlauf.
2. Start-/Mittel-/Endbilder müssen dieselben Landmarken geometrisch kohärent zeigen, nicht unabhängig halluzinierte neue Szenen; nicht nur Zoom-Resampling eines Fotos.
3. Flüssigkeit: in jedem Segment die strömende, sich erneuernde Gischt und das Abfließen des Wassers als klare separate Bedingung festlegen und mittels lokaler Bildanalyse kontrollieren, nicht erst nach dem finalen Merge.
4. Flora: bewegliche Blätter, Zweige, hängende Ranken, leichte Brise; fixierte Stämme/Felsen erhalten.
5. Tests/QA: pro Segment getrennte Prüfung auf Pfadverfolgung, Wasser-Durchfluss, Wind, Bildsprünge und Segmentgrenzen. Freigabe erst nach Review des echten Renderoutputs.
6. Nur messbare Qualitätserfolge behaupten; keine garantierten 'perfekten' Übergänge.
7. Die bereits angefangene V12-Kette nicht ohne Not überschreiben; gesondert versionieren.

## Ergebnis
**V12 Segment 01 als technischer Rendertest funktionsfähig, als NOCTERRA-Kamerafahrt nicht bestanden.** Fehler im Entwicklungsansatz und ungenügende Auslieferungsprüfung, nicht am Nutzer.

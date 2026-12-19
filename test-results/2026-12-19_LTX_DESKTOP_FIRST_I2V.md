# NOCTERRA – erster LTX Desktop I2V-Test (19.12.2026)

## Konfiguration und Einordnung
LTX Desktop frisch installiert (1.3.3 empfohlen). Nutzerbericht: Video ohne Endbild generiert, Renderzeit ca. 3 min. Tatsächlich ausgewähltes Modell, Prompt, Seed, lokale Einstellungen und Startbilddatei nicht separat bestätigt. Das Video ist ein Einzelclip, kein bestätigter Extend-Anschlusstest. Kein Rückschluss auf die eigentliche Anschlussfrage zulässig.

## Datei
2afd1164-3922-4741-936a-0aee3805b85c.mp4, 6.397.449 Bytes, H.264, Audio AAC, 1024 × 576, 193 Frames, 24 FPS, 8,041667 s. Timestamps im 24-fps-Raster (41,666–41,667 ms); keine benachbarten Grauframes mit mittlerer absoluter Differenz <0,2 und somit keine exakt identischen Grauframes. Kontaktbogen sekündlich visuell geprüft.

## Messung
Native Graustufen-Laplace-Varianz je Frame (FFmpeg-Dekodierung); relative Werte bezogen auf erstes Frame, kein direktes Maß für subjektive Schärfe. AMUSE-Test11: 768×448, andere Bewegung und native Auflösung, daher kein kontrolliertes A/B.

| Sekunde | Relativer Kantenwert LTX (%) | AMUSE Test11 (%) | Mittlere abs. Grauwertdifferenz der folgenden Sekunde (LTX) |
|---:|---:|---:|---:|
| 0 | 100,0 | 100,0 | 14,05 |
| 1 | 79,5 | 79,7 | 17,23 |
| 2 | 52,8 | 74,9 | 17,09 |
| 3 | 50,5 | 72,0 | 16,24 |
| 4 | 40,8 | 68,5 | 15,45 |
| 5 | 54,9 | 67,1 | 17,48 |
| 6 | 39,3 | 67,7 | 17,24 |
| 7 | 46,4 | 67,5 | 15,29 |
| 8 | 51,4 | 63,5 | – |

LTX native Laplace-Varianz 1220,1995 (Start), 626,8548 (Ende). Benachbarte Frame-Differenz Minimum 9,82, Median 16,54, Maximum 18,79. Kein isolierter großer Sprung der globalen Differenz in der Mitte. Kamera folgt anfangs Pfad neben Wasser, verschiebt sich danach sichtlich über den Fluss. Wasserfälle, Reflexionen und Parallaxe visuell überzeugend. Geschwindigkeit anhand Kontaktbogen eher zügig, nicht objektiv in realen Einheiten bestimmt. Keine Echtzeit-Wiedergabe durch Analyseskript. Kein isolierter harter Schnitt erkennbar. Schärfemaß zur Mitte stärker reduziert als bei AMUSE; unterschiedliche Motive/Pixelgrößen sind Störfaktoren.

## Nächster entscheidender Schritt
Unverändert: kein weiterer gewöhnlicher I2V-Test. Neuen Clip als Quelle für LTX Desktop Extend verwenden (After, +4 s, Context Long, Originalauflösung wenn VRAM zulässt; sonst niedrigere Auflösung klar kennzeichnen), Kamerafahrt über vorhandenen Fluss in gleicher Richtung und Geschwindigkeit fortsetzen, Wasser/Geometrie/Licht konsistent. Bei Ausgabedatei Anschluss um Sekunde 8 prüfen; falls möglich Quellanteil und Verlängerung vergleichen. Für endgültige Entscheidung anschließend kontrollierter Vergleich mit AMUSE bei gleichen Bedingungen, falls AMUSE gleichwertige Extend-Funktion unterstützt. Keine Schlussfolgerung zur Überlegenheit aufgrund eines I2V-Einzelclips.
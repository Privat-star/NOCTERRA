# NOCTERRA – erster Extend-Test (19.12.2026)

## Konfiguration
LTX Desktop, LTX 2.5 Fast, Extend, After the clip, +4 s, Context Long, 448p Original, Seed laut Screenshot 1836954991 (Sperrstatus nicht verifiziert). Quelle versehentlich das originale AMUSE-Test11-Video (Video(1).mp4), nicht der zuvor erstellte LTX-I2V-Clip. Beide Prompts gemäß Screenshot; Kamera fliegt weiter über Fluss in Richtung Wasserfälle, konsistente Geometrie, Licht und Bewegung; negative Vorgaben gegen Schnitte, Kamerasprünge, Beschleunigung, Rückwärtsfahrt, gefrorenes Wasser, Flackern, Unschärfe. Renderzeit für Extend nicht übermittelt. Ausgangstest: [Test11](2026-12-19_AMUSE_TEST11_ANALYSIS.md).

## Dateidaten und Analyse
154f026f-813b-4dea-9439-376bbffe1739.mp4, 768×448, 337 Frames, 24 FPS, 14,041667 s. Ausgang: 241 Frames, 10,041667 s. Genau 96 zusätzliche Frames. Timestamps 41,666–41,667 ms; keine identischen Folgeframes (keine Grauwert-MAE < 0,2). Dekodierung aller Einzelbilder mit FFmpeg; Kontaktbogen im Sekundentakt und Bilder 232–248 visuell geprüft. Frame 240 bei t=10 ist der letzte Frame der nominellen Quelllänge; 241 bei 10,041667 der erste zusätzlich generierte Frame.

### Übergang
Mittlere absolute Grauwertänderung zwischen jeweils benachbarten Frames (8 Bit): letzte Sekunde vor nomineller Anschlussstelle 10,92, Framepaar 240→241 11,33, folgende Sekunde ohne Grenzpaar 10,68. Kein isolierter Sprung am nominellen Anschluss. Gesamtmaximum 14,49. Im Kontaktbogen bleibt die Landschaft zusammenhängend; die Kamera setzt die Fahrt am Weg neben Wasser fort. Bildänderung pro Frame nimmt gegen Ende ab (Median Quelle im Ergebnis 11,59, Verlängerung 8,29). Dies ist kein direkter Geschwindigkeitsmesser, trägt aber zur Hypothese der Verlangsamung bei. Keine Echtzeit-Wiedergabe; ruckelfreie Wahrnehmung nicht garantiert.

### Vergleich des Quellanteils mit ursprünglichem AMUSE-Video
Kein exakt identischer Grauframe; mittlere pixelweise absolute Grauwertabweichung über die ersten 241 Frames 4,72, PSNR bei globaler MSE 28,40 dB. Pro Sekunde zunächst ca. 3,1–3,7 Grauwerte, ab Sekunde 9 steigt die Abweichung auf 14,66 (Mittel), am letzten nominellen Quellframe 23,82. Vergleichsbogen (8, 9, 9,5, 10 s) zeigt vor allem in der letzten Sekunde veränderte Vegetation/Position und deutliche Glättung. Eine erneute Kodierung kann die anfänglichen Differenzen erklären; gegen Ende sind auch inhaltliche Veränderungen erkennbar. Ergebnis ist nicht lediglich 10 s kopiert plus 4 s angehängt.

### Kantenschärfe (Laplace-Varianz in nativer Graustufenauflösung, jeweils auf den Anfang normiert)
| Sekunde | AMUSE Original (%) | LTX-Extend-Ausgabe (%) | Mittlere Frame-Differenz folgende Sekunde (Extend) |
|---:|---:|---:|---:|
| 0 | 100,0 | 100,0 | 6,27 |
| 1 | 79,7 | 78,0 | 8,32 |
| 2 | 74,9 | 72,9 | 9,81 |
| 3 | 72,0 | 57,9 | 10,96 |
| 4 | 68,5 | 54,9 | 12,02 |
| 5 | 67,1 | 53,5 | 13,40 |
| 6 | 67,7 | 54,4 | 13,73 |
| 7 | 67,5 | 55,3 | 13,59 |
| 8 | 63,5 | 51,9 | 12,63 |
| 9 | 63,7 | 39,5 | 10,92 |
| 10 | 57,4 | 31,7 | 10,74 |
| 11 | – | 30,5 | 8,98 |
| 12 | – | 36,1 | 7,51 |
| 13 | – | 35,5 | 6,81 |
| 14 | – | 46,5 | – |

Absolute Laplace-Varianz: Original Start 2480,5254, Original Ende 1424,6178; Extend Start 2442,5652, Frame240 775,489, Frame336 1136,7042. Extend-Endwert 146,6 % des nominellen Anschlusswerts, jedoch nur 46,5 % des eigenen Anfangs. Die Metrik ist motiv-, codec- und bewegungsabhängig, nicht gleichbedeutend mit Prozent subjektiver Bildqualität. Bei gleicher nativer Auflösung und partiell identischem Quellinhalt ist der Verlust vor dem Anschluss zusätzlich auffällig.

## Urteil
Erster messbarer Erfolg bei der zeitlichen Anschlussfähigkeit (kein harter Sprung, korrekte Länge und Frame-Timing), aber kein Nachweis dauerhaft verlustfreier Qualität. Das Verfahren kann den bestehenden Clip verändern/rekomprimieren, besonders vor dem Anschluss; die Exportqualität sowie kumulative Verluste müssen untersucht werden. Keine blinde 3-Minuten-Kette.

## Nächster Schritt
Nächster kontrollierter Extend-Test mit dem nativen LTX-I2V-Clip (1024×576, 8,041667 s, 193 Frames; Datei 2afd1164-3922-4741-936a-0aee3805b85c.mp4). +4 s, After, Long, Original; gleiche auf Bewegung bezogene Prompts; Kamera in bestehender Flussrichtung. Originaldatei als Referenz behalten. Vergleiche Quellbereich, Anschluss, Ende und Auflösung, dann ggf. ein zweites Extend am besten Ergebnis zur Prüfung kumulativer Kompression. Wenn wieder starkes Weichzeichnen: Quell- und Anschlussbearbeitung getrennt prüfen; Option einer späteren verlustarmen Montage des ursprünglichen unveränderten Abschnitts mit geeigneter Überlappung evaluieren, nicht voraussetzen. Erst anschließend High-Res- und Story-Tests.

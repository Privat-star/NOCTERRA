# NOCTERRA GUIDE01 – Ergebnis

Datei: `98ac75f0-ae9f-404c-ac53-e2a25f5b3413.mp4`, H.264, 1024×576, 24 fps, 193 Frames, 8,041667 s. Vergleich mit `2afd1164-3922-4741-936a-0aee3805b85c.mp4` bei identischem Format. Beide vollständig mit FFmpeg dekodiert.

| Messwert (Laplace-Varianz Luminanz) | Original | Guide Depth |
|---|---:|---:|
| Mittel aller Frames | 601,95 | 438,23 |
| Mittel erste Sekunde | 945,58 | 709,82 |
| Mittel letzte Sekunde | 621,93 | 385,95 |
| Letzte/erste Sekunde | 65,77 % | 54,37 % |
| Mittlere benachbarte Frame-Differenz | 16,26 | 16,23 |
| Maximaler Frame-Differenzwert | 18,79 | 21,08 |

Sekundensamples Original: 1220,2 969,7 644,0 616,7 498,4 670,3 479,8 566,3 626,9. Guide: 980,7 711,0 493,5 459,7 393,0 512,2 293,2 455,5 361,0. Guide hat 72,8 % des durchschnittlichen Detailindexes des Originals; Index ist kein wahrgenommener Qualitätsprozentsatz. Kontaktbogen: Perspektive, Pfad, Fluss und Planet weitgehend übernommen; zunehmend weichere Vegetation, leichte Abweichungen der Geometrie, keine auffällige harte Szenenumstellung. Keine Garantie für nahtlose Verlängerung. Ergebnis: Depth kontrolliert Komposition, verbessert Detailqualität nicht.

Nächster Versuch ausschließlich Canny edges anstelle Depth bei unveränderten übrigen Einstellungen, um Kantensteuerung gezielt zu vergleichen. Falls Detailstabilität weiter unzureichend, nicht erneut Extend-Kaskaden durchführen; kontrollierte Keyframes und/oder durchgehende 3D-Kamerabahn prüfen.
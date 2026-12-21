# NOCTERRA – Vergleich der zwei Motion-Track-Full-HD-Clips (21.12.2026)

Beide: LTX 2.5 Fast, Motion Track Control, UI 1080p, 6 s, 24 fps, 16:9, Audio aus, Strength 1, Seed 42, gleicher positiver und negativer Prompt. Dateien tatsächlich 1920 x 1088, 145 Frames, 6,042 s. Clip A (zuerst fertig): Ersatz MT02, bisherige Referenz und Tracks, Easing nicht separat verifiziert. Clip B (zweiter): Ersatz MT01, Startframe Sekunde 5, drei neu gezeichnete Tracks, Easing Linear, Same pace for all tracks aktiv, Pause Anfang/Ende None; im UI erneut geprüft. Kein kontrollierter A/B-Test nur einer Variable.

## Messung
Normalisierte Kreuzkorrelation lokaler texturierter Landschaftsmerkmale, überwiegend Ufer/Vegetation, Bild auf 480 x 272 reduziert, Medianverschiebung je 0,25 s, aggregiert pro Sekunde. Werte (Pixel je 0,25 s):
| Sekunde | A | B |
|---|---:|---:|
| 1 | 0.88 | 3.00 |
| 2 | 1.85 | 2.43 |
| 3 | 2.00 | 2.00 |
| 4 | 1.93 | 1.71 |
| 5 | 1.12 | 1.21 |
| 6 | 1.00 | 1.00 |

B beginnt sichtbar schneller und nimmt ab; A beschleunigt erst und nimmt später ab. Metrik beschreibt Bildbewegung, nicht physische Kamerageschwindigkeit; Perspektive und sich ändernde Bildinhalte beeinflussen sie. Laplace-Varianz bei gleicher 480 x 272 Skala Anfang/Ende A 1035,6/1266,9, B 1250,7/1066,7. Keine direkte Aussage über prozentualen Qualitätsverlust, Motiv und Kontrast beeinflussen den Wert. B am Ende etwas weichere Details, keine dramatische Verschlechterung; A stabiler. Beide zeigen einen überlappenden Streckenabschnitt, keine direkt aufeinanderfolgenden Clips. Helligkeit nicht priorisieren; Nutzer akzeptiert natürliche Lichtänderungen.

## Entscheidung
Nicht erneut denselben Abschnitt rendern und nicht stumpf beide Varianten hintereinander schneiden. A als Referenz für stabile Details behalten. Nächsten Abschnitt vom tatsächlich erreichten Anschlussbild vor dem Ausbremsen aus planen; Anschluss anhand Geometrie, Bewegungsrichtung und Bilddetails prüfen, erst dann in Resolve schneiden. Lineare Objekttracks garantieren keine lineare virtuelle Kamerafahrt. Ggf. gezielte Retiming-Kurve im Schnitt als separate Korrektur testen, keine pauschale Beschleunigung der generierten Kamerafahrt. Keine Änderung der Render-Einstellungen bei heutiger Kontrolle.
# NOCTERRA – Video 10 (17.12.2026)

Status: Test ausgewertet, keine Produktionsfreigabe.

## Tatsächlich gemessene Ausgabe
Video10.mp4: H.264, 1280 × 736, 24 fps, 153 Frames, 6,375 s; AAC-Audio. Abweichung vom geplanten 1920 × 1080 / ca. 5 s; tatsächliche Amuse-Parameter nicht bestätigt.

Laplace-Varianz (8-bit Graustufen, native Auflösung) bei 0/0,5/1/1,5/2/2,5/3/3,5/4/4,5/5/5,5/6/6,333 s: 1046,09 / 1003,41 / 1214,17 / 1304,04 / 1354,44 / 1318,48 / 859,25 / 1089,43 / 1475,70 / 1567,83 / 1607,06 / 1619,91 / 1672,03 / 1786,53. Relative Werte 100/96/116/125/129/126/82/104/141/150/154/155/160/171 %. Kantenschärfe ist motivabhängig und kein Beweis originalgetreuer Details.

## Sichtprüfung
16 Einzelbilder sowie direkter Vergleich mit Original A und erzeugtem B (beide 1672 × 941). Zusätzliche blau-dunkle Kreatur mit großen Ohren auf dem Pfad erscheint innerhalb der ersten 0,5 s und bleibt bis zum letzten Frame; in keinem Referenzbild vorhanden. Letztes Frame ähnelt B in der Komposition, stimmt jedoch nicht überein. SSIM Graustufen nach mittigem Seitenbeschnitt und Skalierung: A/erstes Frame 0,662; B/letztes Frame 0,325. Werte nur indikativ, abhängig von Vorverarbeitung. Keine auffällige einzelne Bilddifferenzspitze am Ende (mittlere absolute Grauwertdifferenz letztes Frame 2,52); das beweist keine nahtlose Bewegung. Eindeutige Vorwärtsfahrt nicht nachgewiesen. Keine fortschreitende Kantenschärfeabnahme, aber Einbruch um 3 s und anschließende Erholung.

## Nächster Schritt
Amuse-Screenshot mit Modell, Modus, beiden geladenen Referenzen und tatsächlichen Parametern prüfen, bevor weitere Renderings oder LoRA-Änderungen erfolgen. Keine Freigabe und kein Bild C. Testparameter nur als zuvor vorgeschlagen behandeln, nicht als bestätigt. Ziel: verbindliche Endbildkonditionierung und kontrollierte Bewegung ohne zusätzliche Kreaturen; gegebenenfalls geeigneten anderen Workflow gezielt verifizieren.

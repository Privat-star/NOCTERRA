# Continuity 01: Ergebnis

19.12.2026. Video Guide Canny mit echtem Startframe bei Originalzeit 5 s und 7 s Guide. Neuer Clip `78dcccf6-bffc-4308-b328-36eb74b1d595.mp4`: 168 Frames, 1024x576, 24 fps. Die zusätzlich eingereichten `98ac75f0...` und `e93db4b2...` sind alternative 8-s-Anfangsvarianten, keine folgenden Sequenzen. Sie passen zum neuen Clip deutlich schlechter als dessen exakter Originalanker.

## Schnitt
- Original (`2afd1164...`): Frames 0–119 inklusive.
- Neu: Frames 0–167 inklusive.
- Ergebnis: 288 Frames, 12.000 s, 1024x576, konstante 24 fps, ohne Ton; H.264 CRF 15, ohne Fade oder zusätzliche Bildbearbeitung. SSIM des Exports gegen die beiden geschnittenen Quellabschnitte ca. 0.9946. Durchgehend dekodierbar.
- Vergleich auf 256x144 RGB: am gleichzeitigen Anker Original Frame 120 vs. Neu Frame 0 mittlere absolute Abweichung 0.0182 (0–1); am realen Schnitt Frame 119 → Neu 0 0.0584. 95. Perzentil der Nachbarbilddifferenzen im Original 0.0599. Somit keine auffällige strukturelle Sprungspitze am Schnitt, aber Bewegungsfluss muss in Wiedergabe beurteilt werden.
- Volle Auflösung, Luma-Laplacian-Varianz des gleichzeitigen Ankers: Original 670.3, neu 354.5 (ca. 47% niedriger). Dies ist ein Schärfeindikator, kein Prozentwert wahrgenommener Qualität. Neu am Ende 287.6; aufgrund anderer Bildinhalte nur eingeschränkt vergleichbar. Sichtprüfung: feine Blätter, Fels- und Wasserstrukturen im neuen Teil weicher; Farben etwas gedämpft. Kamera und Wasser gehen plausibel weiter, keine grobe Szenenänderung am Schnitt. Kein Nachweis verlustfreier Produktionskette.

## Konsequenz
Schnitt technisch gelungen, Bildqualitätsziel nicht erfüllt. Nicht drei Alternativen hintereinander schneiden. Keine wiederholte Voll-Generierung/Generationskette ohne Qualitätstest. Als nächsten gezielten Test nur neue Fortsetzung mit Überlappung bzw. Retake des Übergangs prüfen; scharfes Original als Anker behalten. Ziel 20–30 s als Bewegungstest, nicht als fertige Full-HD-Produktion. Erst nach Nutzer-Wiedergabe entscheiden.

Dateien: NOCTERRA_CONTINUITY_01_12S.mp4, NOCTERRA_CONTINUITY_01_Schaerfevergleich.jpg (in ChatGPT gespeichert).

# NOCTERRA – Test 11 (19.12.2026)

## Ausgangslage
Retrospektive: [2026-12-19_RETROSPEKTIVE_ANTIREGRESSION](../docs/2026-12-19_RETROSPEKTIVE_ANTIREGRESSION.md). Keine weiteren isolierten I2V-Wiederholungen ohne neue Hypothese. Ziel: drei Minuten zusammenhängende Kamerafahrt, nicht bloß Einzelfilmqualität.

## Konfiguration (aus Screenshot und vorbereiteter Vorlage)
AMUSE 4.3.0, LTX-2.5 Distilled StableDiffusionCpp, Q8_0, RTX 4090, Auto (Niedrig), 768 × 448, 241 Frames, 24 FPS, Euler, 8 Schritte, Guidance 1, Seed 42871. Chunking, LoRA/Sharpness, Endbild und integriertes Upscaling aus; nur Startbild. Prompt: kontinuierliche moderate Vorwärtsfahrt am bestehenden Weg, Wasser und Pflanzen in Bewegung, konstante Umgebung, keine Schnitte, keine neuen Kreaturen.

## Gemessene Ausgabedatei
Video(1).mp4, 5.031.723 Bytes. FFprobe: 768 × 448, 241 Frames, 24 FPS, Dauer 10,041667 s. Alle 241 Frame-Timestamps liegen im erwarteten 24-fps-Raster (Differenzen 0,041666 bis 0,041667 s). Keine exakt identischen benachbarten Graustufenframes. Alle Frames mit FFmpeg dekodiert; ausgewählte Frames im Kontaktbogen visuell geprüft.

Kantenschärfe: Varianz des Laplace-Filters über die Graustufenbilder in nativer Auflösung, auf Frame 0 normiert. Nicht gleichbedeutend mit Prozent wahrgenommener Qualität, da Motiv, Bewegung und Beleuchtung variieren.

| Sekunde | Frame | Kantenmaß (Start=100%) | Mittlere absolute Grauwertänderung pro Framepaar in der folgenden Sekunde |
|---:|---:|---:|---:|
| 0 | 0 | 100,0 | 6,61 |
| 1 | 24 | 79,7 | 8,70 |
| 2 | 48 | 74,9 | 10,27 |
| 3 | 72 | 72,0 | 11,45 |
| 4 | 96 | 68,5 | 12,46 |
| 5 | 120 | 67,1 | 13,84 |
| 6 | 144 | 67,7 | 14,19 |
| 7 | 168 | 67,5 | 13,99 |
| 8 | 192 | 63,5 | 13,12 |
| 9 | 216 | 63,7 | 15,07 |
| 10 | 240 | 57,4 | – |

Absolute Laplace-Varianz Start 2480,5254, Ende 1424,6178. Mittlere absolute Grauwertänderung benachbarter Frames (Skala 0–255): Minimum 3,85, Median 12,68, Maximum 15,62. Kein isolierter Sprung der globalen Frame-Differenz in der Mitte; die größten Differenzen liegen gegen Ende. Die globale Differenz ist kein direkter Geschwindigkeitsmesser, denn Wasser, Parallaxe und Motivwechsel tragen ebenfalls bei.

## Qualitative Befunde
Kontaktbogen zeigt Vorwärtsbewegung am Pfad, konsistente grobe Landschaftsgeometrie und Wasserbewegung. Keine erkennbare harte Umschaltung auf ein explizit vorgegebenes Endbild. Zu Beginn geringer, danach stärker werdender Bildänderungsumfang. Schärfemaß fällt trotz deaktivierter Endbildvorgabe deutlich. Kein Nachweis für eine vollständig gleichmäßige Kamerageschwindigkeit oder absolut ruckelfreie Wiedergabe: Frame-Analyse statt Echtzeit-Wiedergabe. Renderzeit nicht übermittelt. Resultat belegt noch keine Verbindung zweier Clips.

## Entscheidung
Nicht erneut identischen Test rendern. Nächster tatsächlich neuer Test: natives LTX Desktop Extend mit Videokontext (nicht bloß letztem Standbild), sofern die installierbare Version das auf lokaler Hardware unterstützt. Eingang: ein bestehender guter Clip bzw. analytisch ausgewählter kurzer Abschnitt, Ausgabe +5 Sekunden, zunächst kleine Auflösung. Bewertet werden vor allem die Anschlussstelle (Richtung/Geschwindigkeit, Geometrie, Wasser), zeitliche Konsistenz und Schärfe vor/nach Anschluss. Kein Full-HD-Rendering, keine künstlichen Endbilder, kein Hochskalieren und keine Kreaturen bis Anschluss nachweislich funktioniert. Erst danach weitere Verlängerung und Qualitätssteigerung. 

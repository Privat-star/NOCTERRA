# NOCTERRA V20.2 – Blender-Basis, 27.12.2026

## Tatsächlich auf dem Render-PC ausgeführt
- Blender 4.5.17 LTS portable geöffnet, bestehende NOCTERRA-Dateien unverändert.
- Preferences / System / Cycles Render Devices: OptiX gewählt, NVIDIA-GPU aktiviert, CPU nicht ausgewählt.
- Scene: Cycles, GPU Compute, maximal 64 Render-Samples eingestellt, Denoise aktiv.
- Ausgabe: 1920 × 1080 Basis, 50 % Vorschau (960 × 540), 24 fps, Frames 1–720 (30 Sekunden), PNG-Einzelbilder, relativer Pfad `//preview/frames/`.
- Neue Basisdatei gespeichert: `H:\NOCTERRA\V20_2_BLENDER\NOCTERRA_V20_2_BASE.blend`. Blender-Titel und Speichermeldung bestätigten den Erfolg.
- F12-Funktionstest mit Standardwürfel erfolgreich, sichtbare Renderzeit 2,25 s; Anzeige Mem/Peak 1093,68 M. Das ist keine Messung der tatsächlichen VRAM-Auslastung und keine Prognose für den Dschungel.

## Abgrenzung
Dies ist eine eingerichtete Blender-Basis mit Standardobjekten, **noch keine Landschaft und kein NOCTERRA-Film**. Keine lange Animation gestartet. Kein bisheriges Testvideo überschrieben. Die lokale Shell hat nur Lesezugriff; automatisierte Erstellung lokaler Dateien per Skript konnte in dieser Sitzung nicht ausgeführt werden. Die `.blend`-Datei liegt lokal, nicht in GitHub.

## Nächster Produktionsschritt (V20.2)
Persistente 3D-Kulisse aus Sandpfad, fließendem Fluss, kleinen Kaskaden, Felsen, Dschungel und großem Wasserfall; ein gleichmäßig parametrisierter Kamerapfad mit Blick in Bewegungsrichtung. Erste Kontrolle an Frames 1, 241, 481, 697 sowie Bewegungstest. Keine Kreaturen, kein erneutes rekursives LTX-Extend. Erst nach Freigabe der Bewegungsbasis detaillierte fotorealistische Assets und finaler Render. Referenz: V20.1 CONTINUITY_PRODUCTION_MILESTONE.

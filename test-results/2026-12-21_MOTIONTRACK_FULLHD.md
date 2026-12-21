# NOCTERRA – 21.12.2026 – Full-HD Motion Track
Ziel: zwei anschlussfähige Clips mit konstantem Tempo, ohne Tiere und ohne Qualitätsdrift. Kein Retime in der Generierung. Vorherigen Schnitt 03 unverändert lassen.

## Einstellungen
LTX Desktop, Motion Track Control, LTX 2.5 Fast, 1080p (UI-Auswahl), 6 s, 24 fps, 16:9, Audio aus, Strength 1.00, Seed 42.
1. Ersatz für MT02: vorhandenes Referenzbild und drei vorhandene Tracks aus MT02 wiederverwendet. Easing vor Start nicht unabhängig verifiziert.
2. Ersatz für MT01: 02_STARTFRAME_SEKUNDE_5.png aus NOCTERRA_CONTINUITY_01. Drei neu gezeichnete Pfade (linkes Ufer nach links/unten, rechtes Ufer nach rechts/unten, zentraler Stein nach unten). Same pace for all tracks aktiv, Easing Linear, Pause beginning/end None, visuell bestätigt und mit Done übernommen. Dies ist ein gezielter Test der konstanten Pfadgeschwindigkeit.
 
## Prompt (beide)
One continuous photorealistic forward drone tracking shot above the existing jungle river, traveling past the foreground cascade and across the upstream turquoise pool toward the next waterfall. The camera is already moving at the first frame and continues at the same constant moderate forward travel speed through the final frame. Fixed camera height, stable horizon, natural depth parallax. Rocks and riverbanks remain stationary in the landscape while their tracked image positions move outward and down as the camera passes them. Preserve the existing blue planet, giant trees, sunlight, vegetation, river geometry and distant waterfall. Water flows continuously with fine visible ripples, realistic foam, reflections and cascading streams. Crisp natural leaf veins, rock textures and fine water detail remain consistent throughout the shot. Seamless continuous forward motion with no easing.

Negative: Abrupt cuts, camera jumps, initial pause, final pause, slowing down, acceleration, ease-in, ease-out, camera reversal, zoom, panning, unstable horizon, moving rocks, warping vegetation, flicker, muddy textures, loss of detail, waxy water, frozen water, tracking dots, new animals, text, watermark.

## Status
Beide Jobs in LTX-Warteschlange sichtbar; erster 44%, ca. 4 min Rest, zweiter eingereiht. Ergebnisse und tatsächliche Ausgabeauflösung noch nicht geprüft. Da die Referenz des zweiten Anschlussclips aus dem alten MT01 stammt, muss der geeignete Schnittpunkt geprüft werden; kein garantiert nahtloser Anschluss zwischen den beiden Neurendern. Beste alte Version bleibt Rückfalloption.
Nächster Schritt: tatsächliche Dateien prüfen, Bilddetail, optische Bewegung, Übergang vergleichen; erst bei akzeptabler Qualität in Resolve schneiden.

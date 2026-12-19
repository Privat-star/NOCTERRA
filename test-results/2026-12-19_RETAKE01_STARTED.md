# NOCTERRA – RETAKE 01 (19.12.2026)

Status: Render gestartet, Ergebnis noch nicht bewertet. Hyper-Game-Pc, RTX 4090, LTX Desktop.

## Motivation
Canny Video Guide (CONTINUITY 01) erzeugte einen brauchbaren Anschluss, aber regenerierte Bilddetails sichtbar weicher. Daher gezielte Reparatur des ursprünglichen Extend-Clips statt Neugenerierung des ganzen Anschlusses.

## Einstellungen (in der UI verifiziert)
- Quelle: `47e2c983-0d48-46e9-9ba2-d57fa8cd7f1e.mp4`, 12 s, 5.194.434 Bytes; nicht die weichere Canny-Komposition.
- Workflow: Retake; LTX 2.5 Fast; 576p (Original); Long context; Seed 42 gesperrt.
- Auswahl: 6,4631633759 bis 9,4688301086 s (~3,006 s), über den ursprünglichen Anschluss bei etwa 8 s.
- UI meldet Generating, 3s, Long context, Seed 42; angezeigte Schätzung etwa 5 min.
- Ein vorzeitig ausgelöster Auftrag mit dem Beispiel-Negativprompt wurde abgebrochen (UI: Cancellation in progress); der korrekte Auftrag wurde anschließend gestartet.

## Prompt
A single continuous cinematic forward tracking shot over the jungle river, matching the exact camera position, direction, height and forward speed of the footage immediately before and after this selected region. Preserve the existing rocks, trees, vegetation, giant blue planet, sunlight and waterfalls, with consistent perspective and natural parallax. Water flows continuously over the rocks with moving foam and reflections. Fine, stable natural texture throughout; maintain the surrounding footage’s brightness, colors and detail. The camera glides forward at the same steady speed through the entire repaired region.

## Negative prompt
Abrupt cut, jump, sudden acceleration, deceleration, pause, reversal, zoom, camera shake, changing geometry, flicker, morphing plants, blurry textures, frozen water, new objects, animals, text, watermark.

## Abnahme vor weiteren Rendern
Original und Ergebnis auf identische Auflösung, Dauer, Schärfe außerhalb der reparierten Region und neue Grenzübergänge prüfen; Kamerabewegung, Perspektive, Wasser und sichtbare Texturen vergleichen. Erst danach weitere Verlängerung Richtung 20–30 s bzw. Schnitt in DaVinci Resolve. Keine Tiere in diesem isolierten technischen Test.

# NOCTERRA – Pika H3 Flex FL2VA Test 01 (2026-12-09)

## Ziel
Prüfung einer kontinuierlichen Vorwärtsbewegung vom bestehenden NOCTERRA-Jungle-Startbild zu einer neu generierten Zielansicht, 16:9 / 768x432 / ca. 5 Sekunden.

## Wichtig: Modellunterschied
Die im Comfy Desktop gezeigte Vorlage **Pika H3 Flex: Reference to Video** verwendet zwei Bilder als Motiv-Referenzen und garantiert keinen Start-End-Anker. Für den geplanten Übergang ist die explizite **Pika H3 Flex: FL2VA**-Variante die richtige Testvorlage (First/Last Frame).

Quellen:
- https://comfy.org/hub/workflows/pika-h3-flex-reference-to-video/
- https://comfy.org/hub/workflows/pika-h3-flex-fl2va/

## Testmaterial
- `00_ORIGINAL_NOCTERRA_HOCHKANT.png`: wiedergefundenes originales NOCTERRA-Startbild, 880x1568.
- `01_START_768x432.png`: aus vorhandenem NOCTERRA-Querformat-Panorama `01_Dschungelpfad_am_Fluss.jpg` abgeleitet, mit einem kleinen Randbeschnitt (3,5% ringsum), 768x432.
- `02_ENDE_768x432.png`: neu generierte 16:9-Zielansicht entlang des Dschungelpfades.
- `03_PROMPT_EN.txt`: expliziter Kamera- und Kontinuitätsprompt.
- `04_ANLEITUNG.txt`: Schritte und klare Hinweise zu Cloud/Modellspeicher.
- `01_TEST_VORBEREITEN_EIN_KLICK.bat`: öffnet den Testordner und den offiziellen FL2VA-Hub-Eintrag, kopiert Prompt in Zwischenablage. **Startet KEINEN Render.**

## Originalprompt
Photorealistic single uninterrupted forward-tracking shot through the SAME alien rainforest, using the supplied first and last frame as hard keyframes. The virtual camera travels physically forward roughly two metres at a constant slow walking speed along the narrow dirt path on the LEFT of the turquoise stream. Strong believable depth parallax: nearby tree bark, magenta orchids and luminous cyan mushrooms slide past the lens faster than distant trees, rocks and waterfalls. Clear turquoise water flows steadily over fixed mossy rocks on the RIGHT. The enormous blue planet remains a stable celestial landmark; distant horizon, mountains and jungle geometry do not shift. Detailed, sharp leaves and consistent midday sunlight, vibrant natural color. Natural forward movement only, no hovering, no zoom-only effect, no lateral drift, no camera cuts, no dissolve, no flicker, no morphing, no sudden changes of scene or added subjects, no text, no watermark. Preserve the same coherent three-dimensional environment throughout five seconds.

## Status und Einschränkungen
- Der Pika-KI-Render wurde **nicht** ausgeführt: kein direkter Windows-GPU-Zugriff und kein autorisierter Cloud-Lauf.
- Die offizielle Vorlage ist als Comfy Cloud ausgewiesen; lokale Modellgewichte sind sehr groß, lokale Machbarkeit auf 24 GB RTX 4090 noch nicht geprüft.
- Der Teststart ist nur **Ein-Klick-Vorbereitung**, kein fälschlich als fertig behaupteter Ein-Klick-Render.
- Die Endansicht ist neu generiert und nicht pixelgenau aus der Anfangsansicht rekonstruiert; Geometriesprünge bleiben als Risiko.
- Kein Rendering, keine bestätigte Renderzeit, keine Behauptung über erfolgreiche Bewegung oder Stabilität.
- Nächste Schritte: Pika FL2VA auf Kosten/Verfügbarkeit prüfen; optional LTX-2.3 FLF2V als lokales Vergleichsmodell testen; danach tatsächliches Video und Schlussframe messen.

# LTX Desktop – Video Guide 02 / Canny

Datum: 2026-12-19. Test auf Hyper-Game-Pc (RTX 4090, 24 GB VRAM). Lokal in LTX Desktop über GUI gestartet und neuer Queue-Eintrag verifiziert.

## Versuchsaufbau
Einzige beabsichtigte Änderung gegenüber Guide 01: Control mode Depth → Canny edges. Startbild und Referenzvideo unverändert. Ziel: bessere Erhaltung von Konturen und Texturen bei vergleichbarer Kamerabewegung. Keine Garantie für Detailtreue.

- Modell: LTX 2.5 Fast
- Auflösung: 540p (Original), Referenzdatei tatsächlich 1024 × 576, 24 fps, 193 Frames
- Style strength: 1.00
- Audio: Off
- Seed: 42, gesperrt
- Startbild: STARTBILD.webp
- Referenz: 2afd1164-3922-4741-936a-0aee3805b85c.mp4
- Prompt: One continuous cinematic forward tracking shot through the exact alien jungle shown in the start image. Follow the reference video camera path and motion, preserving the existing forest path, river bank, moss-covered rocks, waterfalls, trees, and blue planet. Maintain a steady forward travel speed and natural parallax. Water streams continuously over every cascade with natural foam and reflections. Fine, stable leaf and rock texture, realistic sunlight, natural colors and consistent geometry from beginning to end.
- Negative prompt: Abrupt cuts, camera jumps, scene change, camera shake, frozen water, flickering textures, morphing plants, geometry drift, excessive blur, muddy details, new animals, text, watermark.

## Status
Neue Generation mit Canny edges sichtbar; UI schätzt etwa 6 Minuten. Ergebnis noch nicht vorliegend. Vergleich anschließend gegen Original und Guide 01 (Detailindex Laplacian-Varianz, zeitlicher Verlauf, visuelle Prüfung). Falls kein Nutzen, keine weiteren ungerichteten Guide-Renders; Keyframes oder geometrisch geführte Kamerabahn als nächster Ansatz. Ein nahtloser Anschluss mehrerer Clips ist noch nicht nachgewiesen.

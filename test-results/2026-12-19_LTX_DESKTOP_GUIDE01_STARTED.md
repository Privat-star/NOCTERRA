# NOCTERRA GUIDE01 – 19.12.2026

Erster kontrollierter Test von Video Guide statt Extend oder rein textbasiertem Drone Flythrough. Auf Hyper-Game-Pc direkt in LTX Desktop gestartet; UI meldete Generating.

## Inputs
Startbild: `Der neue Weg/1/STARTBILD.webp` (1536×864). Guide: `Der neue Weg/2afd1164-3922-4741-936a-0aee3805b85c.mp4` (1024×576, 8,041667 s). Originalbild passt zum Anfang des Videos (FFmpeg SSIM 0,872 bei Skalierung auf 512×288; alternativer 768×448-Startbild-Ausschnitt nur 0,442). Beide Vorschauen kontrolliert. Nicht das Drohnenvideo als Guide nutzen, da dessen Perspektive stark abweicht.

## Settings
LTX 2.5 Fast; 540p (Original); Control mode Depth; Style strength 1.00; Audio Off; Seed 42 locked. Referenzdauer 8 s. Geschätzte Renderzeit 6 Minuten laut UI; tatsächliche Zeit noch unbekannt. Alternative Modi: Pose, Canny edges.

Prompt: One continuous cinematic forward tracking shot through the exact alien jungle shown in the start image. Follow the reference video camera path and motion, preserving the existing forest path, river bank, moss-covered rocks, waterfalls, trees, and blue planet. Maintain a steady forward travel speed and natural parallax. Water streams continuously over every cascade with natural foam and reflections. Fine, stable leaf and rock texture, realistic sunlight, natural colors and consistent geometry from beginning to end.

Negative: Abrupt cuts, camera jumps, scene change, camera shake, frozen water, flickering textures, morphing plants, geometry drift, excessive blur, muddy details, new animals, text, watermark.

## Erfolgskriterium
Kamerafahrt und Landschaftsstruktur des Referenzclips sollen erhalten bleiben; Details und Licht mit Startbild stabilisiert. Vergleich bei gleicher Auflösung mit Originalclip. Noch keine Aussage zur nahtlosen Verlängerung: nur Rekonstruktion desselben Zeitabschnittes. Falls Erfolg, getrennten Test für längere kontrollierte Kamerafahrt planen, etwa durch zusammenhängende Guide-Video-Geometrie. Falls Fehlversuch, Canny nur gezielt oder echte 3D-Kamerabahn prüfen, keine willkürliche erneute Extend-Kaskade.

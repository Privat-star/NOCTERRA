# NOCTERRA / Test 05 V2 — korrigierte Masterbilder und Qualitätsrender
Datum: 2026-12-10

## Verwerfung früherer Test-05-Variante
Das zwischenzeitliche Test-05-Paket, bei dem ein Frame aus dem schlechten Test-03-Video als neues Endbild verwendet wurde, wird **ausdrücklich verworfen**. Keine Video-Frames werden als Keyframes übernommen. Der Nutzer verlangt zwei hochqualitative Bilder und übereinstimmende räumliche Landmarken.

## Bildquellen und Aufbereitung
- **Original**: NOCTERRA 4K-Panorama `01_Dschungelpfad_am_Fluss.jpg` aus dem bestehenden NOCTERRA-Wallpaper-Archiv (3840×2160), ohne Wasserzeichen.
- **Start**: dieses 4K-Masterbild mit hochwertigem Lanczos-Downsampling nach 2048×1152.
- **Ende**: aus genau denselben 2048×1152-Pixeln mit einer milden, positionsabhängigen perspektivischen Bildraumprojektion (OpenCV remap, Lanczos4); keine neuen Bäume, keine neue Landschaft. Zentrum bei ca. x=0.49W/y=0.36H, Skalierungsfaktor 1.145 + 0.095*near, `near=clamp((y/H-0.18)/0.82,0,1)^1.35`, subtile x-Verschiebung -0.012W*near. Modell der 2.5D-Transformation **ohne geschätzte Tiefenkarte**.
- Die Endansicht ist daher weiterhin **keine physikalisch exakte zweite 3D-Kameraposition**. Zuverlässige echte Parallaxe und hundertprozentig perfekte Übergänge können nicht zugesagt werden.
- Im ZIP: `00_ORIGINAL_NOCTERRA_4K_MASTER.jpg`, `01_START_2048x1152.png`, `02_ENDE_2048x1152.png`, `03_BILDPAAR_VERGLEICH.jpg`.

## Render-Konfiguration
- Offizielles Pika H3 Flex FL2VA, 17-Node-Graph, lokal ComfyUI 0.48.0 auf RTX 4090, kein Comfy Cloud.
- Eingangsbilder 2048×1152 (aus Original 4K).
- Ausgabe 1536×864 (16:9), 124 Frames, 24 FPS, etwa 5.17 s.
- Seed: 12802742726693.
- LCM-Sampler, 6 Schritte, Sigma: `1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0`.
- Pika LoRA 1.0; identische fünf Pika/MiniMax-H3-Modelle bereits vom Nutzer heruntergeladen.
- Neuer Prompt priorisiert Landmarkenidentität, konstante Kameraorientierung und gleichmäßiges Tempo, kein Morphing, keine Sprünge, keine Neugenerierung von Pflanzen.
- Keine höhere Schrittzahl, weil LCM-6-Schritte-Schedule zunächst nicht willkürlich geändert werden sollte.

## Auslieferung
Konversations-ZIP: `NOCTERRA_PIKA_TEST05_V2_4K_MASTERS_EIN_KLICK.zip` (13,484,099 Bytes).
Enthalten: vollständige Python-Ein-Klick-Automatisierung `nocterra_test05_v2.py`, BOM-freie BAT, Bilder, Prompt, vollständiger API-Graph, Parameter und Anleitung.
Python-Quelltext SHA256: `94d6ddb50a4990d2...` (vollständige Prüfsumme über Datei selbst berechenbar).
Bildmaster SHA256 beginnt `8dc719f0f3f7c457`.
Python-Syntaxcheck: erfolgreich. ZIP-CRC: vollständig geprüft. API 17 Nodes und 1536x864 konfiguriert.
**Live GPU Render mit diesen geänderten Bildern nicht getestet.** Nicht behaupten, dass der neue Übergang perfekt ist.

## Dateien auf GitHub
- `NOCTERRA_TEST05_V2_API.json`: kompletter 17-Node-API-Graph.
- `NOCTERRA_TEST05_V2_FL2VA_UI.json`: kompletter UI-Workflow mit Subgraph.
- `START_NOCTERRA_TEST05_V2_EIN_KLICK.bat`: Starter.
- `README.md`: Entscheidungen und Versionen.

Python-Quelltext und Bildmaster liegen bislang im ZIP, nicht einzeln im GitHub (das GitHub-Textwerkzeug kann lokale Binärdateien nicht direkt übertragen). Für vollständige GitHub-Sicherung Quelltext aus ZIP zusätzlich committen; keine Geheimnisse oder privaten Medien in öffentliches Repository.

## Vergleich
Test 3: 832×480, 119.17s. Test 4: 1024×576. Test 5 V2: 1536×864, 2.25× Pixel ggü. Test 4, ca. 3.32× ggü. Test 3. Rechenzeit und Speicherlast noch ungemessen.

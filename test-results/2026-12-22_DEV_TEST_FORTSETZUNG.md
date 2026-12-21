# NOCTERRA – DEV-Test Fortsetzung, 22.12.2026

- Vorheriger Status: Chrome meldete Gemma4-12B INT8 ConvRot (14,3 GB) als fertig. Der exakte Speicherort und die Übernahme nach ComfyUI wurden noch nicht verifiziert.
- Ausgangsbild `NOCTERRA_START_MASTER_4K.png` war bei der vorherigen PC-Prüfung vorhanden.
- Aufnahme des neuen Tests: Hyper-Game-Pc ist für die Fernsteuerung offline; Verbindungsversuch fehlgeschlagen. Keine neue Modellinstallation, kein Render gestartet.
- Bei Wiederverbindung: zunächst Textencoder-Datei identifizieren und in `models/text_encoders` übernehmen (vorher prüfen, ob bereits vorhanden); DEV-Transformer und BF16-VAEs sind aus dem früheren Setup vorhanden. ComfyUI-DEV-Workflow anhand installierter Nodes und Modellvorgaben prüfen; keine Distilled-Sigma-Vorlage unverändert verwenden.
- A/B-Test: identisches 4K-Startbild, 1280×704, 145 Frames, 24 fps, Seed 42, ein durchgehender Vorwärtsflug auf dem Sandpfad, fließendes Wasser bis in den Hintergrund, keine Kreaturen und kein Endbild. Referenz bleibt LTX Desktop Fast (Startszene 01). Bei Speicherproblemen nicht auf ungetestete Einstellungen ausweichen; Fehler protokollieren.
- Bewertung: Bilddetails Anfang/Mitte/Ende, gleichmäßige Kamerabewegung, sichtbare Wasserbewegung und Laufzeit. Keine neue Szene vor Prüfung dieses Vergleichs.

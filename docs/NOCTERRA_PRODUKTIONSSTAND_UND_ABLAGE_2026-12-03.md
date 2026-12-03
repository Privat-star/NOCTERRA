# NOCTERRA – Produktionsstand und Ablagekonzept

Stand: 2026-12-03

## Filmziel

- Musikvideo zu dem vom Projektinhaber bereitgestellten Originaltitel „The Weight of Fulfillment“ (ca. 2:58–3:00 Minuten).
- Fotorealistische außerirdische Dschungelwelt mit idyllischen Landschaften und kontrolliert inszenierten Kreaturen.
- Keine sichtbaren Verluste bei Schärfe, Farben, Geometrie, Kamerageschwindigkeit oder Bewegungsruhe; keine ungewollten Verformungen, Unschärfen oder Ruckler.
- Kurze Shots von ca. 2,0–2,5 Sekunden als Teststrategie, kombiniert zu längeren Sequenzen.
- Jeder Shot: explizites Startbild, explizites Endbild und separater Bewegungs-Prompt. Bewegungen und Kamerafahrten sollen später durch einen Shot-Plan mit Zeitpunkten, Posen und Endzuständen gesteuert werden. Prompts allein garantieren keine exakte Bewegungssteuerung.

## Versionsstand

- V18.1: früherer Qualitätsreferenz-Test; im Repository dokumentiert.
- V18.2–V18.5: Experimente mit Bewegung und Detailtreue; V18.5 beim Projektinhaber verfügbar.
- V18.6: mehrteiliger Continuity-Test mit 221 Frames bei 16 FPS (~13,81 Sekunden). Visuelle Qualitätsverschlechterung im späteren Verlauf vom Projektinhaber gemeldet, besonders Unschärfe und zeitliche Inkonsistenz. Ein kompletter Clip ist kein akzeptabler Produktionsmaßstab.
- **V18.7:** separater lokaler Test-Workflow mit **2 × 37 Frames bei 16 FPS**, drei vorgegebenen Keyframes und Endbildsteuerung. Der Projektinhaber hat bestätigt, dass die drei Bilder lokal installiert sind. **Render-Ergebnis bislang nicht verifiziert.** V18.6 und vorherige Versionen nicht überschreiben.

## Speicher- und Synchronisationsregeln

1. **Nextcloud / Nocterra**: Primärablage für Bilder, Ausgangs- und Zielbilder, Rendervideos (RAW/DETAIL), Audio, fertige Filme, lokale Workflow-Pakete und Testmedien.
2. **GitHub / NOCTERRA**: Quellcode, JSON-Workflows, technische Dokumentation, Testprotokolle, Änderungslog, Rückfallversionen und Medienmanifest (Dateinamen/Checksummen/Versionen); Medien nur soweit sinnvoll und innerhalb der GitHub-Größenlimits.
3. **Keine Zugangsdaten, Freigabetokens oder persönlichen Zugangsdaten** in dieses öffentliche Repository übernehmen. Der Nextcloud-Freigabelink bleibt privat und wird deshalb hier nicht gespeichert.
4. Jede neue Version erhält eine eigene Datei. Vor Veränderung des Workflows wird die letzte funktionierende Version gesichert.
5. Zwischen Testläufen nur gezielte Parameteränderungen; dokumentieren: Framezahl, Auflösung, FPS, Modelle/LoRAs, Sampling, Seeds soweit verfügbar, Start-/Endbilder, Prompt, Testausgang.
6. **Status:** Das automatische direkte Hochladen aus der ChatGPT-Sitzung nach Nextcloud ist noch nicht bestätigt/eingerichtet. Lokaler Nextcloud-Desktop-Sync kann Ausgabeordner automatisch übertragen, wenn der Client läuft. GitHub kann über die verbundene Integration dokumentiert werden; keine unbeaufsichtigte Hintergrund-Synchronisation durch den Chat selbst.

## Nächste Schritte

- V18.7 lokal mit beiden 37-Frame-Shots testen, Übergang separat inspizieren.
- Prüfen, ob ein konstanter Kameraflug ohne Detailverlust gelingt, bevor weitere Shots verkettet werden.
- Anschließend ein Test mit kontrollierter Alien-Kopf- und Augenbewegung über mehrere kurze Shots.
- Archivierung und Synchronisierung der Medien im Nextcloud-Nocterra-Ordner verifizieren; GitHub-Manifest pro Version fortschreiben.

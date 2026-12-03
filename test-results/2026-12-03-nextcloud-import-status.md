# NOCTERRA — Import und Auto-Synchronisation (2026-12-03)

## Vom Nutzer bestätigtes Protokoll

- Lokaler Zielordner: mit Nextcloud-Desktop synchronisierter NOCTERRA-Ordner.
- Erster Importlauf meldet **18 importierte Dateien**; darunter frühere V18-Workflows, Bild-/Videodateien und V18.7-Startpakete.
- ZIP-Archive wurden lokal entpackt.
- Windows-Aufgabe **NOCTERRA_ChatGPT_Import** erfolgreich angelegt; automatischer Import im **5-Minuten-Intervall**.
- Erkannt werden Dateinamen mit den Präfixen `NOCTERRA_` oder `V18_` im Download-Ordner.
- **Nicht verifiziert:** erfolgreicher Upload zum Nextcloud-Server. Dafür muss der Nextcloud-Desktopclient laufen und der Zielordner im Web überprüft werden.

## Hinweise / nächste Prüfung

1. Im Nextcloud-Desktopclient den Synchronisierungsstatus prüfen; danach im Web einige neu importierte Dateien aufrufen.
2. Die drei gleichnamigen V18.7-Archiv-Downloads mit Suffix `(1)`, `(2)` und ohne Suffix haben im Nutzerprotokoll identische SHA-256-Prüfsummen; redundant, bei Aufräumarbeiten zunächst Dubletten vermeiden (nicht automatisch Dateien löschen).
3. Sicherstellen, dass auch das NOCTERRA-Materialarchiv mit Alien-Hintergrundbildern und Keyframes tatsächlich im Import-Zielordner liegt.
4. Regelmäßig prüfen, dass der Importer Dateien nicht bei jedem Lauf erneut kopiert und keine Rekursion durch Entpacken entsteht.

## Grenzen

Die lokale Windows-Aufgabe ist kein direkter Nextcloud-Zugriff des ChatGPT-Assistenten. Neue von ChatGPT erzeugte Dateien müssen zunächst auf den lokalen Rechner gelangen, bevor der Importer sie aufnehmen kann. GitHub-Commits erfolgen bei verfügbarem Connector in einer aktiven Sitzung, nicht unbeaufsichtigt im Hintergrund.

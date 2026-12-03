# NOCTERRA V18.8 – Ein-Klick-Diagnosetest

Stand: 2026-12-03. Status: Paket erstellt, ZIP-Integrität und API-Start mit lokaler Testschnittstelle geprüft; **kein echter GPU-Render auf dem Rechner des Projektinhabers bestätigt**.

## Anlass und Fehlerhypothese

V18.7 generierte in der fertigen Videoausgabe 61 Frames bei 16 FPS aus zwei 37-Frame-Clip-Gruppen. Die Kantenstruktur verlor bis 3,75 s relativ zum Start rund 83–84 % ihres ursprünglichen Detailindikators. **Neuer Befund**: Die drei V18.7-Keyframes waren bereits vor dem neuen Render unterschiedlich scharf. Bei gleicher Graubild-Laplace-Metrik (440×784) ergaben sich etwa 7669 / 3698 / 2892. Das mittlere und letzte Zielbild waren damit bereits deutlich weicher. Sie können die Generierung in Richtung Unschärfe beeinflussen. Die Ursache ist noch nicht isoliert bewiesen.

## V18.8 – Umsetzung

- Ein Windows-BAT-Starter `00_NOCTERRA_V18_8_STARTEN.bat` ruft einen Python-3-Starter (`NOCTERRA_V188_AUTO_START.py`) auf. Er verwendet zuerst die bereits vorhandene Python-Umgebung von ComfyUI Desktop, ansonsten lokale Python-Installation.
- Der Starter installiert drei Keyframes im ComfyUI-Shared-Eingabeordner und verifiziert sie mit SHA-256.
- Er sucht die **lokale** ComfyUI-Schnittstelle unter 127.0.0.1, versucht bei Bedarf die Desktop-Anwendung zu öffnen, prüft vorhandene Nodes und Modellnamen über `/object_info` und stellt den Auftrag über `POST /prompt` ein.
- Bei Fehler: deutlich sichtbare Meldung, keine Behauptung über einen gestarteten Render, Ersatz-Workflow zum manuellen Laden enthalten. Verhinderung eines doppelten Renderstarts bei noch aktivem Vorauftrag.
- Zwei **unabhängige** Wan2.2/SVI2-Pro-FLF-Shots. Der zweite Clip bekommt **neue Bild-Latents aus dem scharfen Mittelbild**, nicht die Samples/Images des ersten Clips. Keine Übergangsüberblendung (`ImageBatchExtendWithOverlap` entfernt).
- Am Bildausgang kein `WanCutLastSlot` mehr: komplette 37 Frames je Shot. **Achtung**: Die letzten FLF-Frames könnten Artefakte zeigen; dies wird ausdrücklich überprüft. FLF-Kontrolle bleibt aktiviert.
- Startbild identisch mit V18.7-Start. Mittel- und Endbilder werden als **kontrollierte 2D-Vorwärtsansichts-Verschiebungen** dieses scharfen Ausgangsbildes erstellt (30‰ und 62‰ Vergrößerung, leichte Translation; sanfte interpolationskompensierende Schärfung). Dies ist kein neu erfundener Bildinhalt und keine echte räumliche Parallaxe, nur ein Diagnosemittel zur Vermeidung bereits unscharfer Zielbilder.
- Bei beiden Shots gleiche Modelle und Einstellungen wie bisher: Wan2.2 I2V 14B high/low FP8, SVI v2 Pro FLF HIGH/LOW LoRAs Stärke 1, 15+15 Samplersteps, CFG 3,5, Euler/simple, 16 FPS, 1,33 MP, 37 Frames. Seeds fixiert.
- Pro Shot zwei Ausgaben: RAW und DETAIL, Nachschärfung ausschließlich für DETAIL (ImageSharpen 1/1/0,08), VHS h264-mp4 CRF 8. Insgesamt 4 Dateien aus 2 GPU-generierten Clips.
- ComfyUI-Ausgabeordner aus bestätigtem Systemlog ist `C:\Users\priva\Nextcloud\Nocterra`. Video-Präfix: `NOCTERRA/V18_8/NOCTERRA_V18_8_SHOT_0[1|2]_[RAW|DETAIL]`. Nextcloud Desktop synchronisiert nur, wenn lokal aktiv.

## Validierung

- 32 API-Nodes und 47 UI-Graph-Nodes; 39 UI-Verkabelungen konsistent geprüft.
- Test mit lokal emulierter ComfyUI-API: Keyframes installiert, `/object_info` verarbeitet und `/prompt` mit Auftrags-ID quittiert; in zweitem Lauf wurde erneutes Installieren idempotent behandelt.
- Python-Datei erfolgreich kompiliert. ZIP-CRC-Prüfung aller 10 Paketdateien erfolgreich.
- **Nicht geprüft**: tatsächliche lokale ComfyUI-Version/Schnittstelle, echter GPU-Render, Übergangsvideo oder Qualitätsverbesserung. Dies wird erst aus den neuen Benutzer-Videos bewertet.
- Das V18.7-Archiv bleibt unangetastet.

## Paketmanifest

`NOCTERRA_V18_8_EIN_KLICK_PAKET.zip`
SHA-256: `4c6f3c7f9c6d0f9e8055ff4266f0350810111c77403db70d5d417e013a72d549`

| Datei | SHA-256 |
|---|---|
| 00_NOCTERRA_V18_8_STARTEN.bat | `6c5b2853baecf8653e97f7c9d242875ab946b2691a3d198edb09affd0e4597c1` |
| NOCTERRA_V188_AUTO_START.py | `4f3cf3d187ac679067a3b59bfe442b4806b8c7f3616daa270f3f1aebfe985e43` |
| NOCTERRA_V18_8_2_SHOTS_UNABHAENGIG.json | `3c536b03af23d91337ca4a90c6d2a48f7bd9f375ce6f7f99fceb67356ef29683` |
| NOCTERRA_V18_8_API_PROMPT.json | `8f9d2dca045e3b46aa341de56426f3efe9f43804510d8cb26290d7c2cc9de33f` |
| BILDER/NOCTERRA_V188_KF_00_START.png | `a81791c72e9a3c2ec56877125fddbc65e980b13ef413c3d9177cd32dd7c54e29` |
| BILDER/NOCTERRA_V188_KF_01_MIDDLE.png | `1adecbdb751fa24d3111352bc5ee739670692ab34bb49ff986e827b745017d77` |
| BILDER/NOCTERRA_V188_KF_02_END.png | `e10a238673b5cc8aafd4599fe3ffbd33d84a98c6eccf859cb27a441f56db85fe` |

**Ablagegrenze:** Das Paket wurde in dieser ChatGPT-Sitzung als Download bereitgestellt. Kein direkter Nextcloud-Upload vom Assistenten behauptet. GitHub dokumentiert hier das Paket und die Prüfsummen; die eigentlichen Python-/JSON-Dateien befinden sich im Paket, bis sie über einen separaten gesicherten GitHub-Datei-Upload übernommen werden.


## Durchführung auf dem Anwender-PC – 2026-12-03 09:01:02 CET

Der Anwender hat das lokale BAT-Ausgabeprotokoll des V18.8-Autostarts bereitgestellt:

- Alle drei Keyframes im ComfyUI-Shared-Eingabeordner installiert und jeweils SHA-256-geprüft.
- Lokale ComfyUI-API `http://127.0.0.1:8188` erfolgreich erreichbar.
- Knoten, Modelle und Pflichtparameter erfolgreich geprüft.
- Konfiguration: zwei unabhängige 37-Frame-Clips, 16 FPS, zwei frische Startbilder.
- Renderauftrag von ComfyUI angenommen, Auftrags-ID `5d12f10d-71b9-4963-83a2-32b2f609b3cd`.
- Vier erwartete Dateien: `SHOT_01_RAW`, `SHOT_01_DETAIL`, `SHOT_02_RAW`, `SHOT_02_DETAIL`.
- Vorgesehener Ausgabeordner: `Nextcloud/Nocterra/NOCTERRA/V18_8`.

**Status: Start bestätigt; Renderabschluss, Vorhandensein der MP4-Dateien, Cloud-Synchronisierung und Qualitätsgewinn noch nicht geprüft.**

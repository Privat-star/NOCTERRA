# NOCTERRA – MotionTrack Schnitt 02/03 (20.12.2026)

## Ausgangslage
Schnitt 01: 239 Frames, 24 fps, 1024×576, 9.958 s. Anschluss bei Frame 94; SSIM benachbarter Frames an der Naht ~0.949, unmittelbar danach ~0.9988 (Bewegungsabfall). Wasser und Vegetation werden im zweiten Clip zunehmend weich. Das Material ist **nicht** der Filmanfang; Sandweg-Startszene fehlt.

## DaVinci Resolve
Schnitt 02: MT01 Frames 0–94, MT02 Frames 4–111 (inklusive); 203 Frames / 8.458 s; H.264 Best / 1024×576 / 24 fps. Schnitt 03: gleiche Trims, 6-Frame Cross Dissolve an der Naht, 0.25 s. Beide separat exportiert, Schnitt 01 bleibt erhalten. Projekt NOCTERRA_MotionTrack_Schnitt_01, Timeline NOCTERRA_Anschluss_01, aktuelle Timeline enthält Schnitt 03. Output im Ordner NOCTERRA_CONTINUITY_01.

## Prüfung der exportierten MP4
SSIM auf 512×288, paarweise benachbarte Frames (kein Schärfemaß): Schnitt 02 Naht n=95 0.941939, n=96 0.987429; Schnitt 03 n=92–96 0.966282 / 0.964188 / 0.972890 / 0.979818 / 0.981887. Der abrupte Wechsel ist damit verteilt, nicht eliminiert. Sichtprüfung der exportierten Dateien: kurzfristige leichte Weichzeichnung durch Überblendung, Wasser ab etwa 6 s weiterhin glatter und weniger detailreich. Schnitt 03 ist bevorzugte Arbeitsfassung, keine finale Freigabe. Nicht auf dem bereits detailarmen letzten Frame weiterketten.

## Nächster Schritt
Neuer Anschluss ab einem früheren, detailreichen Frame (ca. 4–5 s der Schnittfassung als Kandidat), mit 5–7 s Segmenten und Bewegungsreferenz, unabhängig von mehrfach rekursiv verlängertem Material. Qualität der Bewegungen/Wasser/Vegetation vor Montage prüfen. Sandweg als eigenständige Startszene davor erstellen; Ziel zunächst 20–30 s, später 3 min. Keine weiteren Tiere bis Kontinuität ausreichend stabil ist.

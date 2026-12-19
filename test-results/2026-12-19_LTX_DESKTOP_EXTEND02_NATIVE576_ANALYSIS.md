# NOCTERRA – LTX Desktop: Extend 02 (native 576p)
Datum: 19.12.2026

## Eingang und Ergebnis
- Eingang: 2afd1164-3922-4741-936a-0aee3805b85c.mp4, 1024×576, 24 fps, 193 Frames, 8.041667 s, natives LTX I2V ohne Endbild.
- Ergebnis: 47e2c983-0d48-46e9-9ba2-d57fa8cd7f1e.mp4, 1024×576, 24 fps, 289 Frames, 12.041667 s, H.264, AAC, 5,194,434 Bytes. Somit 96 zusätzliche Frames / vier Sekunden. Geplante Einstellungen waren LTX 2.5 Fast, +4s, Original, After the clip, Long; nicht aus dem MP4 selbst verifizierbar.

## Befunde (alle 289 Frames, Graustufenmessung; Stichproben visuell)
- Kein ausgeprägter harter Sprung an der nominellen Naht Frame 192→193 (~8.04 s): mittlere absolute Pixeländerung 11.34/255, Sekunde davor 10.61, danach 13.21. Größere Einzeländerung schon im früheren Clip (18.55 bei Frame 150). Das ist kein Beweis für perfekte Geschwindigkeitskontinuität.
- Der ursprüngliche Clip wird nicht unverändert übernommen. Abweichung gegenüber dem ursprünglichen I2V: MAE 2.7 zu Beginn, 2.8 bei 6 s, 3.71 bei 7 s, 13.07 bei 7.5 s, 21.20 bei 8 s. Das Ende der Vorlage wird also bereits vor der nominellen Naht sichtbar umgestaltet.
- Laplace-Varianz als Indikator für hochfrequente Bildinformationen (KEIN Prozentwert wahrgenommener Bildqualität): 1238.2 (0 s), 939.6 (1 s), 585.5 (2 s), 549.5 (3 s), 380.9 (4 s), 513.4 (5 s), 431.7 (6 s), 351.1 (7 s), 280.7 (8 s), 313.0 (9 s), 462.2 (10 s), 287.0 (11 s), 451.0 (12 s). Ende 36.4% des Anfangswerts; gegenüber der Naht 160.7%. Am ursprünglichen 8-s-Ende hatte I2V 626.9, die Extend-Version an derselben Stelle nur 280.7 (44.8%). Die Kameraposition, Bewegungsunschärfe und Motivstruktur beeinflussen die Metrik; sie ist keine reine Schärfemessung.
- Visuell: Umgebung und Wasser bleiben schlüssig, Kamera gleitet zunehmend über das Flussbett statt dem linken Fußpfad zu folgen; feine Vegetation und Steine werden weicher; Sonne, Planet und Wasserfälle bleiben plausibel verbunden.

## Entscheidung
Nicht erneut unabhängige Start/Endbilder erzwingen. Nächster gezielter Test: rollierender Videokontext, nur die letzten 145 Frames ab Sekunde 6 der 12-s-Extend-Datei als Eingabe, +4 s, Auflösung 576p Original, Kontext Long, After the clip, LTX 2.5 Fast. Den vorhandenen 12-s-Master separat unverändert aufbewahren. 6.041667-s-Eingabedatei NOCTERRA_LTX_TEST03_KONTEXT_6S.mp4 vorbereitet, H.264 CRF 10, 1024×576, 24 fps. Der erwartete Output ist ca. 10.04 s; volle Sequenz nach geprüfter Montage ca. 16 s. Die spätere Naht soll anhand des Überlappungsbereichs gewählt werden, nicht blind am letzten Frame. Kein Upscale oder neuer Bildinhalt bei diesem Test; erst Fortsetzung und Drift bewerten, danach neue Version mit besserem Startbild/720p, falls tragfähig.

# NOCTERRA V18.7 – Auswertung der zwei gerenderten Filmvarianten

Datum: 2026-12-03

## Eingangsdaten

Der Projektinhaber hat zwei finale MP4-Dateien zum V18.7-Test bereitgestellt:

| Datei | Videodauer | Framerate | Frames | Auflösung | Dateigröße | SHA-256 |
|---|---:|---:|---:|---|---:|---|
| V18_7_2CLIPS_RAW_00001.mp4 | 3,8125 s | 16 FPS | 61 | 880 × 1584 (Hochformat) | 25.826.816 Bytes | `cd50b9c314b10e0c98e2c73e2c2e5538ce6bf3a20a37e56970782cf510bcb566` |
| V18_7_2CLIPS_DETAIL_00001.mp4 | 3,8125 s | 16 FPS | 61 | 880 × 1584 (Hochformat) | 32.820.947 Bytes | `379ce9d7ed8f25330811786cf918fb80986d702d268011888053400cf6bc014b` |

## Strukturverständnis

Drei Schlüsselbilder (Start, Mitte, Ende) bilden zwei Videoabschnitte: Start → Mitte und Mitte → Ende. Die zwei MP4-Dateien sind **nicht zwei separate Szenen**, sondern zwei bearbeitete Ausgaben **derselben aus beiden Clips zusammengesetzten Sequenz**: RAW und DETAIL. Die Konfiguration enthält zwei 37-Frame-Clip-Gruppen und zwei `VHS_VideoCombine`-Ausgaben. Die tatsächliche gemeinsame Ausgabe enthält nur 61 Frames. 37+37−61=13 Frames Differenz; eine Überlappungs-/Verkettungslogik ist wahrscheinlich, muss aber am Knoten intern genauer geprüft werden. Keine fälschliche Erwartung 2×2,3 s ohne Überlappung.

## Bildvergleich / beobachtete Qualität

Stichproben: Frames 0, 15, 30, 45, 60 und eine Kontaktübersicht aller 4 Frames. Kein klarer harter Schnitt in den betrachteten Bildern, Handlung/Landschaft ist wiedererkennbar. Kamera/Komposition verändert sich nur schwach. Aufeinanderfolgende Frames zeigen keine starke kontrollierte Vorwärtsfahrt. Sichtbare zunehmende Unschärfe, vor allem Boden, Wasser, Blätter und Gestein; gegen Ende zudem etwas dunkler/kontrastärmer.

Als technische Detail-Metrik wurde die Varianz des Laplace-Filters am auf 440 × 792 skalierten Graubild berechnet:

| Frame | Zeit | RAW | DETAIL |
|---:|---:|---:|---:|
| 0 | 0,000 s | 4057,7 | 7233,2 |
| 15 | 0,938 s | 2532,9 | 4691,5 |
| 30 | 1,875 s | 1483,1 | 2696,0 |
| 45 | 2,813 s | 760,1 | 1370,5 |
| 60 | 3,750 s | 662,3 | 1201,5 |

Hinweis: Dieser Bilddetail-Indikator ist kein unabhängiger visueller Qualitätsscore, wird durch Komposition und Bewegung beeinflusst, stützt aber die deutliche sichtbare Entschärfung. Abfall von Anfang bis Ende ca. 84 % bei beiden Varianten. Die DETAIL-Bearbeitung erhöht die lokale Kantenbetonung, behebt den zugrunde liegenden Detailverlust jedoch nicht.

**Testurteil:** Funktionale Zwei-Clip-Ausgabe bestätigt, Qualitäts- und Bewegungsziel **nicht bestanden**. Kein weiterer 30-Sekunden-Render mit unverändertem Workflow.

## Vorschlag für V18.8 – gezielte Fehlereingrenzung

1. Zwei 37-Frame-Shots zunächst unabhängig rendern, jeweils mit eigenem klaren Start- und End-Keyframe; Abfall der Schärfe pro Shot separat messen. Prüfen, ob die übergebene Latent-/Sample-Fortsetzung zu kumulativer Entschärfung führt.
2. Start-, Übergangs- und Endbild auf tatsächlich messbar andere Kamera-/Objektpositionen abstimmen, sonst erzwingt die doppelte Schlüsselbildbindung eine beinahe statische Bewegung.
3. Ein kurzes, klares Bewegungsziel, keinen langen negativen Widerspruchsprompt. Bei Detailverlust Sampling-/Denoise-/FLF-Faktoren in jeweils isolierten A/B-Tests ändern, nicht gleichzeitig alle Parameter.
4. 16 FPS beibehalten, keine RIFE-Interpolation. 880×1584 Hochformat entspricht dem Test, nicht einem 16:9-Landschaftsvideo; Zielseitenverhältnis vor Serienproduktion entscheiden.
5. Vor langen Sequenzen Akzeptanzkriterien festlegen: Schärfeverlauf, keine Bildsprünge, nachvollziehbarer Kameraversatz, Stabilität von Motiven, reproduzierbare Endframe-Übergabe.
6. Medien selbst in Nextcloud/NOCTERRA ablegen; Repository dokumentiert nur Manifest und Code, nicht die großen MP4-Dateien. Der Upload auf Nextcloud ist noch nicht durch den Assistenten bestätigt.

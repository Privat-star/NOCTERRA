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


## Nachtrag – direkter Vergleich V18.6 vs. V18.7 und korrigierte Zielklärung

**Das Produktionsziel war von Anfang an 2–2,5 Sekunden pro Shot, nicht eine Gesamtfilmlänge von 5 Sekunden.** V18.7 enthält zwei auf jeweils 37 Frames bei 16 FPS gestellte Shots (~2,31 s je Shot vor der Verkettung); daraus entstand eine **61-Frame-Gesamtausgabe mit 3,8125 s**. Die Differenz von 13 Frames gegenüber 37+37 weist auf Überlappung/Trimming hin, ohne bereits nachzuweisen, an welcher Node dies erfolgt. Für die Ergebnisbewertung ist nur die tatsächlich gespeicherte Länge relevant.

### Vergleich der relativen Kantendetailzeichnung gegenüber dem jeweiligen ersten Frame
Messverfahren: Laplace-Varianz auf Graubild mit 440×792 Pixeln; **kein direkter Qualitätsprozentsatz** und **kein Maß der physikalischen Auflösung**. Die Detailbeibehaltung berücksichtigt teils andere Bildinhalte/Motion; visuelle Bewertung zusätzlich erforderlich.

| Zeit | V18.6 DETAIL | V18.7 DETAIL |
|---|---:|---:|
| 0,00 s | 100 % | 100 % |
| 0,50 s | 53,1 % | 68 % |
| ~0,94/1,00 s | 51,9 % | ca. 65 % |
| 1,50 s | 42,1 % | 61,2 % |
| 1,875 s | 41,4 % | 37,3 % |
| 2,8125 s | 33,8 % | 18,9 % |
| 3,750 s | 29,5 % | 16,6 % |

**Fazit:** V18.7 zeigt bei sehr frühen Frames weniger Detailverlust, ist im Bereich 1,9–3,75 s gegenüber V18.6 jedoch schlechter. Gegen Ende V18.7 bleiben nur ~17 % des initialen Kantendetail-Indikators; V18.6 bei identischer Zeit ~30 %. Das Ziel »kurze Shots = zuverlässig stabilere Bildschärfe« ist **nicht erreicht**. Bereits im ersten Shot tritt Verlust auf – nicht nur an der Nahtstelle.

### RAW vs DETAIL
DETAIL hat höhere Kantenbetonung durch die Bildnachschärfung, aber der relative Verlauf ist fast identisch: RAW ~16,3 %, DETAIL ~16,6 % am Ende. Keine reale Rekonstruktion verloren gegangener Geometrie oder Textur. DETAIL ist visuell geringfügig vorteilhafter, beide nicht produktionsreif. Durchschnittliche Luminanz DETAIL ~73,2 → ~64,5 (−11,9 %), Luminanzstreuung ~47,8 → ~31,4 (−34,4 %): sichtbare Abdunklung und geringerer Kontrast, wobei veränderte Szeneninhalte mitwirken.

### Konkrete nächste Version: V18.8 – Isolationsversuch

1. **Nur Shot 1** mit 37 Frames bei 16 FPS, gleicher 880×1584-Testauflösung, gleicher high/low-noise Sampler-Einstellung; RAW speichern. Keine zweite Szene, keine latente Weitergabe. Aufwand etwa die Hälfte des heutigen vollständigen Durchlaufs; keine feste Zeit zusagen.
2. Film bei 0/0,5/1/1,5/2,25 s prüfen: Verlust tritt im Originalshot auf oder erst durch die Verkettung? Bilder und Prompt dokumentieren.
3. Separat den zweiten Shot **mit frisch bereitgestelltem, scharfem Start-Keyframe** berechnen; wenn erste 37 Frames bereits unscharf, FLF-Verhalten/Weight und Sampling schrittweise A/B-testen.
4. Unterschiedliche, in der Kamerafahrtrichtung plausibel versetzte, aber stilistisch identische Keyframes verwenden. Keine widersprüchlichen Geschwindigkeits- oder Bewegungsanweisungen; kein RIFE und keine FPS-Änderung.
5. Zwei Shots nur dann wieder verkoppeln, wenn beide einzeln scharf bleiben und die Naht keine Sprünge zeigt. Vor 30 s/3 min müssen die Akzeptanzkriterien erfüllt sein.

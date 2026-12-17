# NOCTERRA – kontrollierter Schlüsselbildtest

Datum: 17.12.2026
Status: vorgeschlagen; noch nicht gerendert oder freigegeben.

## Ausgangslage
Der Nutzer berichtet wiederkehrenden Detailverlust bei verketteten Videos und einen sichtbaren Sprung im früheren Start-/Endbild-Test. Die im Chat ausgewerteten Clips 8 und 9 zeigten sinkende Kantenschärfe; diese Kennzahl ist motiv- und bewegungsabhängig und kein alleiniger Qualitätsnachweis. Die zuletzt auffindbaren Repository-Commits betreffen V15 vom 10.12.; der aktuelle Amuse-Versuchsstand ist hier nicht als vollständig archiviert bestätigt.

## Vorschlag
- Drei hochwertige, räumlich konsistente Schlüsselbilder A, B, C bei 0, 5 und 10 Sekunden. B wird unverändert für beide Sequenzen verwendet. Keine Video-Endframes als Quelle.
- Zunächst Originalbild A sichern und B mit minimaler Kamerafortbewegung erstellen. Geometrie, Licht, Texturen, Sichtfeld und Kamerahöhe kontrollieren. Bildbearbeitung allein garantiert keine 3D-Konsistenz.
- Erst nach Sichtprüfung A/B einen Fünf-Sekunden-Test mit tatsächlicher Amuse-Oberfläche und bestätigten Modellparametern durchführen. Einstellungen, Seed, Eingangsbilder, Ausgabe und Laufzeit protokollieren.
- Einzelbilder in 0,5-s-Abständen prüfen: Texturdetails, Fokus, Geometrie, Bewegung, Flackern, Nähe zum Endbild; Kantenschärfe nur ergänzend.
- Nur nach erfolgreichem A/B-Test Bild C und Sequenz B/C erstellen, gemeinsamen Frame ggf. nur einmal verwenden, Schnitt und Geschwindigkeit prüfen.
- Bei sichtbarem Sprung zum Endbild oder erheblicher Unschärfe keine Produktionsfreigabe. Gezielter Vergleich mit geeignetem Mehrstufen-Workflow oder geometrisch kontrollierter 3D-Szene; nicht ohne neue Hypothese dieselben Versuche wiederholen.

## Nächster Schritt
Originales hochauflösendes Startbild vom Nutzer bzw. aus verifiziertem Projektbestand beschaffen. Keine neue Modellkonfiguration als bestätigt ausgeben, bevor die Oberfläche geprüft ist.

Qualitätsregeln: https://github.com/Privat-star/FILLGOOD-Dashboard/blob/main/docs/quality/PROJEKT-RESET-PROMPT.md

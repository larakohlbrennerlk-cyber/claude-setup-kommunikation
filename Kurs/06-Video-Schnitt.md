---
titel: Schritt 6, Video: Idee und Schnitt
bereich: Kurs
---
# Schritt 6, Video: Idee und Schnitt

## Erklärung

Zuerst Idee und Hook, dann Bildauswahl und Schnittauswahl. Claude arbeitet in Stationen nach `.claude/regeln/video-ablauf.md`: Er macht pro Station zwei bis drei Vorschläge nach Steckbrief und Brand-Kit der Marke (`Marken/<Marke>/Brand-Kit.md`, entsteht mit `/brandbook`), zeigt sie im Chat und du wählst aus. Agenten: `video-sichtung` (Bildauswahl), `video-schnittplan` (Schnittauswahl). Fragen zu Werkzeug, Ablauf und Kosten beantwortet `video-berater` (`/video <Frage>`). Dieser Schritt und der nächste entfallen, wenn du kein Video machst.

## Aufgabe

1. **Idee und Hook.** Nenne eine Idee oder frag «Hast du einen Vorschlag für die Marke?». Dann liest Claude zuerst `command-center/Daten/` (Trends, Signale, Inspo, Kompass der Marke) und `Wissen/Social-Media/Trend-Radar.md`; für die Hooks gilt `Wissen/Video/Content-Regelwerk.md`. Fehlen dort Daten, startet er `/trendrunde <Marke>` (Agent `trends`). Er schlägt höchstens zwei Ideen vor, jede mit Begründung, Quelle und Quellenart. Jeder Hook wird gegen die belegten Mechanismen geprüft (Überraschung, Gegensatz, Ich-Perspektive, direkte Ansprache, letztes Wort); ein Satz, der nur beschreibt, was man sieht, ist kein Hook.
2. **Bildauswahl.** Leg Rohclips in einen Ordner. Claude sichtet sie, schreibt einen Katalog mit Sekunden und zeigt die Auswahl. Bei mehr als 20 Minuten Material oder mehr als 30 Clips schlägt er vorher ein Werkzeug für die Vorauswahl vor.
3. **Schnittauswahl.** Der Plan kommt als Tabelle. Erst nach deinem Okay wird gerendert und geprüft. Zum Konzept gehört eine Drehliste: pro Shot Zweck im Schnitt, Einstellung, Dauer und wer filmt.

## Gut zu wissen

Ein Generator für Bilder kommt nur für Fotos, fotorealistische Szenen und Darstellende, die man weder zeichnen noch filmen kann. Alles andere baut Claude aus Code.

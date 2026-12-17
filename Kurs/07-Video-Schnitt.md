---
titel: Schritt 7, Video: Bild und Schnitt
bereich: Kurs
---
# Schritt 7, Video: Bild und Schnitt

## Erklärung

Mit dem Konzept aus Schritt 6 folgen Bildauswahl und Schnittauswahl. Claude arbeitet in Stationen nach `.claude/regeln/video-ablauf.md`: Er macht pro Station zwei bis drei Vorschläge nach Steckbrief und Brand-Kit der Marke (`Marken/<Marke>/Brand-Kit.md`, entsteht mit `/brandbook`), zeigt sie im Chat und du wählst aus. Agenten: `video-sichtung` (Bildauswahl), `video-schnittplan` (Schnittauswahl). Fragen zu Werkzeug, Ablauf und Kosten beantwortet `video-berater` (`/video <Frage>`). Dieser Schritt und der nächste entfallen, wenn du kein Video machst.

## Aufgabe

1. **Konzept mitbringen.** Hook und Drehliste kommen aus Schritt 6 (`hook-konzept`). Ohne Konzept schickt Claude dich dorthin zurück.
2. **Bildauswahl.** Leg Rohclips in einen Ordner. Claude sichtet sie, schreibt einen Katalog mit Sekunden und zeigt die Auswahl. Bei mehr als 20 Minuten Material oder mehr als 30 Clips schlägt er vorher ein Werkzeug für die Vorauswahl vor.
3. **Schnittauswahl.** Der Plan kommt als Tabelle. Erst nach deinem Okay wird gerendert und geprüft.

## Gut zu wissen

Ein Generator für Bilder kommt nur für Fotos, fotorealistische Szenen und Darstellende, die man weder zeichnen noch filmen kann. Alles andere baut Claude aus Code.

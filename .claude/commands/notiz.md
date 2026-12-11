---
description: Neue Wissensnotiz nach Vorlage am richtigen Ort anlegen und verlinken
argument-hint: "<Thema> [Bereich]"
---

Lege eine Wissensnotiz zu **$ARGUMENTS** an.

Lies zuerst `.claude/regeln/ueber-mich.md`, soweit es für die Wahl des Bereichs nötig ist: welche Bereiche die Person nutzt und welche Werkzeuge verbunden sind. Es gilt, was dort eingetragen ist.

1. **Zuerst suchen, dann schreiben.** Durchsuche Dateinamen und das Frontmatter-Feld `titel` im ganzen Vault nach dem Thema. Gibt es schon eine Notiz dazu, ergänze diese und sag das, statt eine zweite anzulegen.
2. **Bereich bestimmen.** `Arbeit/`, `Marken/<Marke>/` oder `Wissen/<Thema>/` (Kommunikation, Social-Media, Video, KI-Setup). Ist der Bereich nicht klar und aus dem Auftrag nicht ableitbar, frag nach, statt nach `00-Eingang/` auszuweichen.
3. **Vorlage nehmen.** Die passende aus `Vorlagen/` (Notiz, Quelle, Meeting), ohne die Vorlage selbst zu verändern. Frontmatter ausfüllen: `titel`, `bereich`, `art`, `stand`, `quelle`, `tags`. Bei gespiegeltem Notion-Wissen zusätzlich `notion:`.
4. **Zusammenfassung genau zwei Sätze**, ohne das Original verständlich. Erklären statt aufzählen. Die Prüfregel steht in `.claude/regeln/wissen-erfassen.md`, lies sie, bevor du schreibst.
5. **Verlinken.** Die Notiz in der Übersichtsdatei des Ordners eintragen, mit einem Halbsatz, worum es geht.
6. **Prüfen, bevor du abgibst.** Frontmatter vollständig, alle Wikilinks zeigen auf Dateien, die es gibt, Zusammenfassung genau zwei Sätze, Dateiname mit Bindestrichen, Termine mit Datum vorne. Melde am Ende Pfad, Bereich und was du geprüft hast.

Aufgaben, Fälligkeiten und Status kommen nicht in die Notiz, sondern in das Aufgabensystem der Person (ueber-mich.md, Abschnitt Werkzeuge), mit Link in der Notiz.

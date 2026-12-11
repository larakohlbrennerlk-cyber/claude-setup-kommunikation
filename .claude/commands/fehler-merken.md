---
description: Eine Korrektur als dauerhafte Regel festhalten, statt sie nur einmal zu befolgen
argument-hint: "<was falsch war, oder leer für die letzte Korrektur>"
---

Halte diese Korrektur fest: **$ARGUMENTS**

Ist das Feld leer, nimm die letzte Korrektur aus dieser Unterhaltung. Bist du dir nicht sicher, welche gemeint ist, frag nach, statt zu raten.

1. **Regel formulieren.** Ein bis zwei Sätze, als Anweisung, nicht als Bericht: nicht «die Person mochte X nicht», sondern was ab jetzt gilt. Wo es hilft, ein Beispiel aus dieser Session dazu, gekürzt. Namen und Daten aus dem Anlass gehören nicht in die Regel.
2. **Ort wählen**, den engsten, der passt:
   - gilt für jede Session und jede Aufgabe → `CLAUDE.md`
   - gilt fürs Schreiben → `.claude/regeln/schreibregeln.md`
   - gilt für Notizen, Meetings, Workshops → `.claude/regeln/wissen-erfassen.md`
   - betrifft die Person, ihre Rolle, Organisation oder Werkzeuge → `.claude/regeln/ueber-mich.md`
   - Ordner und Ablage → `.claude/regeln/vault-struktur.md`
   - gilt nur für eine Marke → der Stil-Agent `.claude/agents/stil-<marke>.md` und `Marken/<Marke>/Steckbrief.md`
   - gilt nur für eine Aufgabenart → der passende Skill unter `.claude/skills/`, Subagent unter `.claude/agents/` oder Slash Command
3. **Eintragen**, unter die passende Überschrift, ohne den Rest umzubauen. Widerspricht die neue Regel einer bestehenden, ändere die bestehende und sag, was du ersetzt hast.
4. **`CLAUDE.md` bleibt kurz.** Wird sie durch den Eintrag länger als etwa 800 Wörter, verschieb stattdessen Inhalt nach `.claude/regeln/` und lass in `CLAUDE.md` den Verweis stehen.
5. **Melden.** Datei, Überschrift und der eingetragene Wortlaut. Kein Commit ohne Auftrag.

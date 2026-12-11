---
titel: Modul 4, Arbeitsweise
bereich: Kurs
---
# Modul 4: Arbeitsweise

## Erklärung

Claude arbeitet nach Regeln, die im Repo stehen. Du musst sie nicht jedes Mal wiederholen.

| Baustein | Wo | Was er tut |
|---|---|---|
| `CLAUDE.md` | Hauptordner | Kurzregeln, in jeder Session geladen |
| Regeldateien | `.claude/regeln/` | Details, werden bei Bedarf gelesen (über dich, Schreiben, Wissen, Ablage, Assistentin) |
| Hook Einrichtung | `.claude/hooks/session-start.py` | weist auf `/start` hin, solange das Setup nicht eingerichtet ist |
| Hook Vorlagenschutz | `vorlagen-schutz.py` | verhindert Änderungen in `Vorlagen/` |
| Hook Frontmatter | `frontmatter-pruefen.py` | verlangt `titel:` und `bereich:` in neuen Notizen |
| Hook Vault-Abruf | `wissen-abruf.py` | sucht bei jeder Nachricht im Vault und legt Treffer vor die Antwort |

Feste Gewohnheiten von Claude: Ergebnis selbst prüfen und sagen, was geprüft wurde; Fragen als Auswahl zum Anklicken; bei offenen Ideen zuerst nachfragen (Skill `grilling`), dann ausarbeiten; bei Content-Ideen zuerst recherchieren; Korrekturen als Regel festhalten.

## Aufgabe

1. Gib einen kleinen Auftrag, zum Beispiel «Schreib eine Mail an eine Kundin, die den Termin verschieben will».
2. Korrigiere etwas an der Antwort («kürzer, ohne Floskeln»).
3. Tippe `/fehler-merken`. Claude trägt die Korrektur als Regel ein und nennt, wo.
4. Starte einen neuen Auftrag und prüfe, ob die Regel gilt.

## Kontrollfrage

Wo steht, dass Claude in Mails nie «Ich hoffe, es geht Ihnen gut» schreibt, nachdem du es einmal korrigiert hast? Antwort: in `.claude/regeln/schreibregeln.md` oder `ueber-mich.md`, je nachdem, wo `/fehler-merken` es eingetragen hat.

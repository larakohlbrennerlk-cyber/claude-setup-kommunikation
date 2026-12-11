---
titel: Modul N7, Prüfen und pflegen
bereich: Kurs
zusatz: notion
---
# N7: Prüfen und pflegen

## Erklärung

Routinen laufen ohne dich. Darum brauchen sie eine Spur, an der du sehen kannst, ob sie gearbeitet haben.

## Wo du nachsiehst

- **Protokoll:** `Routinen/log/log.md`. Jeder Lauf hängt einen Eintrag an: Datum, was gefunden, was geschrieben, was übersprungen und warum, was offen ist.
- **Dashboard-Callout:** Ändert sich «Was gerade läuft» nicht mehr, hat die Tagesroutine nicht geschrieben.
- **Sitzungen mit Verarbeitet-Häkchen:** Eine Sitzung ohne Häkchen wartet auf die Meeting-Zuordnung.

## Wenn etwas nicht läuft

| Beobachtung | Mögliche Ursache | Was du tust |
|---|---|---|
| Lauf meldet Erfolg, nichts steht in Notion | Notion-Connector fehlt an der Routine | In claude.ai an der Routine Connector setzen, von Hand neu starten |
| Dateien in Drive werden nicht gefunden | Drive-Connector oder Repo fehlt, oder Suchfenster zu eng | Connector prüfen, im Prompt das Suchfenster vergrössern |
| Doppelte Aufgaben | Zwei Routinen bearbeiten dasselbe | Abgrenzung in `Routinen/README.md` prüfen, eine Routine abschalten |
| Notion wird unübersichtlich | Regeln aus N3 greifen nicht | Seiten von Claude zurückschneiden lassen: «Schneide die Seite nach den Notion-Regeln zurück und prüfe vorher, dass nichts verloren geht» |
| Mail verschwindet | Einordnung zu grob | Label prüfen; Mails werden nicht gelöscht, nur abgelegt |

## Änderungen an Routinen

Änderungen am Prompt zuerst in `Routinen/` pflegen, dann in claude.ai übernehmen. So bleibt die Datei im Repo die Quelle. Korrigierst du ein Verhalten, sag es Claude; es trägt die Korrektur mit `/fehler-merken` ein und ergänzt den Prompt.

## Aufgabe

Lies das Protokoll der letzten Läufe. Frage Claude: «Was haben die Routinen diese Woche getan, und was ist offen?» Beschreibe eine Auffälligkeit und lass die Ursache mit der Tabelle oben eingrenzen.

## Kontrollfrage

Eine Routine meldet Erfolg, aber Notion bleibt leer. Was prüfst du zuerst? Antwort: ob der Notion-Connector an der Routine gesetzt ist.

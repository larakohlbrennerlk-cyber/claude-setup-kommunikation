---
titel: Modul N1, Verbindungen
bereich: Kurs
zusatz: notion
---
# N1: Notion, Drive, Gmail und Kalender verbinden

## Erklärung

Die Routinen arbeiten über Connectoren. Jeder hat eine Aufgabe, und jeder lässt sich einzeln weglassen, dann entfällt der zugehörige Schritt.

| Connector | Aufgabe in diesem System | Ohne ihn |
|---|---|---|
| Notion | Datenbanken, Dashboard, Seiten lesen und schreiben | kein Notion-System, Modul N2 bis N6 entfallen |
| Google Drive | Neue Dateien erkennen und einordnen (Drive-Watcher), Ablage ordnen | keine automatische Ablage |
| Gmail | Posteingang einordnen und leeren, Termine und Fristen aus Mails | Mailordnung entfällt |
| Google Kalender | Termine in Sitzungen und Fristen übernehmen | Termine von Hand eintragen |

Verbinden: in claude.ai unter Einstellungen, Connectoren; in Claude Code mit `/mcp`. Danach eine neue Session starten.

## Wichtig für Routinen

Eine Routine ist eine geplante Session. Sie hat nur die Connectoren und das Repo, die **an der Routine selbst** gesetzt sind. Wird eine Routine per Werkzeug in einer Cloud-Session angelegt, fehlten danach Connectoren und Repo an der Routine; sie lief ohne Notion-Zugriff, meldete aber Erfolg. Darum nach dem Anlegen immer in claude.ai kontrollieren, dass Repo und Connectoren gesetzt sind (N5, N7).

## Aufgabe

1. Verbinde Notion und, wenn du Mail und Dateien einbinden willst, Drive, Gmail und Kalender.
2. Neue Session öffnen, `/mcp` prüfen.
3. Sag Claude, was verbunden ist; es prüft die Erreichbarkeit mit je einem kleinen Lesezugriff und trägt nur Erreichbares als «ja» ein.

## Sicherheit

Claude löscht keine Mails, versendet nichts und teilt nichts ohne dein Okay. Die Routinen-Prompts schreiben das ausdrücklich fest. Keine Tokens in Dateien des Repos.

## Kontrollfrage

Was prüfst du nach dem Anlegen einer Routine? Antwort: dass Repo und Connectoren an der Routine in claude.ai gesetzt sind.

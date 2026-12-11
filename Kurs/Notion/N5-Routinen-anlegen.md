---
titel: Modul N5, Routinen anlegen
bereich: Kurs
zusatz: notion
---
# N5: Routinen anlegen

## Erklärung

Eine Routine ist ein Prompt, den Claude nach Zeitplan in einer Cloud-Session ausführt. Die Prompts liegen in `Routinen/`. Jede Routine hat einen eigenen Auftrag, damit zwei nie dasselbe bearbeiten.

| Routine | Auftrag | Vorschlag Takt | Connectoren |
|---|---|---|---|
| Tagesroutine | Gmail einordnen, Drive ordnen, Notion aktualisieren, Dashboard-Callout neu schreiben | zweimal täglich | Gmail, Drive, Notion, Kalender |
| Drive Watcher | Neue Dateien erkennen, zuordnen, einarbeiten (Spur Studium: Folien, Lektüre, Terminnotizen; Spur Arbeit: Projektunterlagen) | drei- bis viermal täglich | Drive, Notion |
| Meeting-Zuordnung | Meeting-Notizen finden, Sitzung anlegen, Aufgaben und Projektstand nachführen | werktags mehrmals oder als Teil der Tagesroutine | Notion |
| Wissen nach Obsidian | Notion in Themennotizen im Vault destillieren | einmal nachts | Notion, Drive |

## Use Case je Routine

- **Tagesroutine:** Du willst morgens ein aufgeräumtes Postfach, eine geordnete Ablage und ein aktuelles Dashboard, ohne etwas zu tun.
- **Drive Watcher:** Du lädst Folien, Lektüre oder Projektunterlagen in Drive und willst sie ohne Zutun in Notion und im Vault wiederfinden. Weglassen, wenn kaum neue Dateien kommen.
- **Meeting-Zuordnung:** Du nimmst Meetings mit einer KI-Notizfunktion auf und willst Aufgaben und Projektstand danach nachgeführt haben. Weglassen, wenn du keine Meeting-Notizen aufnimmst.
- **Wissen nach Obsidian:** Du willst Lernstoff oder Projektwissen als durchsuchbare Notizen im Vault. Weglassen, wenn du Obsidian nicht nutzt.

## Takt und Kosten

Jeder Lauf ist eine Session, auch wenn nichts Neues da ist. Darum wenige Läufe pro Tag. Drive kann Claude nicht anstossen: Eine Routine findet neue Dateien erst beim nächsten Lauf. Wer nicht warten will, startet eine Session mit dem Repo und sagt «Schau, was neu in Drive liegt». Preise und Limits stehen beim Anbieter.

## Aufgabe

1. Lies `Routinen/README.md`.
2. Lege pro gewählter Routine eine Routine in claude.ai an (Bezeichnung des Menüpunkts kann abweichen): Prompt aus `Routinen/<Datei>.md` einfügen, Zeitplan wählen, **Repo und Connectoren an der Routine setzen**. Alternativ lässt du Claude in einer Cloud-Session die Routine anlegen; dann Repo und Connectoren danach in claude.ai kontrollieren.
3. Starte jede Routine einmal von Hand und lies `Routinen/log/log.md`.

## Kontrollfrage

Warum nicht stündlich? Antwort: Jeder Lauf ist eine Session und kostet auch im Leerlauf; wenige Läufe mit grossem Suchfenster verpassen nichts.

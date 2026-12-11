# Routinen

Vier Prompts für geplante Abläufe in claude.ai: Posteingang und Notion aufräumen, neue Dateien in Drive einarbeiten, Meeting-Notizen zuordnen und Wissen aus Notion in den Vault holen. Jede Routine liest Struktur, Datenbanken, Gmail-Labels und Drive-Ordner aus `.claude/regeln/notion-struktur.md`, die der Befehl `/notion-aufbau` schreibt, und hängt nach jedem Lauf eine Zeile an `Routinen/log/log.md`.

## Überblick

| Routine | Wofür | Vorschlag Zeitplan | Connectoren | Spur |
|---|---|---|---|---|
| Tagesroutine (`tagesroutine.md`) | Gmail einordnen, Drive ordnen, Notion und Dashboard aktualisieren, Abgleich | zweimal täglich, 11:46 und 16:46 | Gmail, Google Drive, Notion, Kalender | alle |
| Drive Watcher (`drive-watcher.md`) | Neue Dateien in Drive erkennen, zuordnen, lesen, einarbeiten | viermal täglich, 06:00, 12:00, 17:00, 21:00 | Google Drive, Notion | Studium und Arbeit |
| Meeting-Zuordnung (`meeting-zuordnung.md`) | KI-Meeting-Notizen in «Sitzungen» ablegen, Aufgaben anlegen, Projektstand nachführen | werktags stündlich 08:00 bis 18:00, oder als Teil der Tagesroutine | Notion | alle |
| Wissen nach Obsidian (`wissen-nach-obsidian.md`) | Wissen aus Notion in Themennotizen im Vault destillieren, Eingangskörbe abräumen | einmal täglich, 04:30 | Notion, Google Drive | alle |

Die Zeitpläne sind Vorschläge. Die Zeiten stehen in jeder Datei unter «Zeitplan» mit Begründung.

## Abgrenzung

- **Tagesroutine:** Gmail, Ablage der Eingangskörbe in Drive, Notion-Aufgaben, Projektstände und Dashboard. Sie arbeitet keine Dateien ein, die der Drive Watcher bearbeitet, und legt keine Themennotizen an.
- **Drive Watcher:** Einzige Stelle, an der neue Studien- und Arbeitsunterlagen aus Drive eingearbeitet werden. Er schreibt die Kurzfassung in Notion und das Ausführliche als Themennotiz in den Vault.
- **Meeting-Zuordnung:** Einzige Stelle, an der Sitzungsseiten aus KI-Meeting-Notizen entstehen. Die Tagesroutine darf sie stündlich aufrufen; dann läuft die Meeting-Zuordnung nicht zusätzlich als eigene Routine.
- **Wissen nach Obsidian:** Einzige Stelle, die Notion-Inhalte in Themennotizen im Vault überführt und den Vault aufräumt. Sie schreibt keine Aufgaben und fasst Gmail nicht an.

Wer dieselbe Datei oder Mail in zwei Routinen findet, überspringt sie, wenn die andere Routine zuständig ist, und vermerkt das im Protokoll.

## Eine Routine anlegen

1. In claude.ai eine neue Routine (geplante Aufgabe) anlegen. Die Bezeichnung der Menüs kann abweichen.
2. Den Inhalt der Prompt-Datei einfügen, bei der Tagesroutine den Teil ab «Zweck».
3. Das Repo dieses Vaults als Quelle setzen.
4. Die Connectoren aus der Tabelle oben setzen: Notion, Google Drive, Gmail, Kalender.
5. Den Zeitplan eintragen (siehe Zeitzone unten).
6. Die Routine einmal von Hand starten und danach `Routinen/log/log.md` lesen. Der erste Eintrag zeigt, ob alle Schritte gelaufen sind.

Aus der Praxis: Wird eine Routine per Werkzeug in einer Cloud-Session angelegt, fehlten danach Connectoren und Repo an der Routine. Eine solche Routine läuft leer und meldet trotzdem Erfolg. Deshalb in claude.ai kontrollieren, ob Repo und Connectoren gesetzt sind, und nach dem ersten Lauf das Protokoll prüfen. Fehlt ein Connector, steht das unter «Nicht erledigt» im Protokolleintrag.

## Kosten und Takt

Jeder Lauf ist eine Session. Auch ein Lauf ohne Arbeit lädt den Systemprompt und die Connector-Kataloge und kostet deshalb. Darum wenige Läufe pro Tag statt stündlich; nur die Meeting-Zuordnung braucht einen dichteren Takt, weil Meetings zeitnah ausgewertet werden sollen. Das Suchfenster jeder Routine ist grösser als der Abstand zwischen zwei Läufen, damit zwischen zwei Läufen nichts durchfällt. Doppeltes Schreiben verhindert die Prüfung auf Vorhandenes in jedem Schritt, nicht das Zeitfenster.

Google Drive kann Claude nicht anstossen. Routinen laufen nach Zeitplan, nicht beim Hochladen. Wer nicht warten will, startet eine Session im Repo und sagt «Schau, was neu in Drive liegt».

## Zeitzone

Zeitpläne in lokaler Zeit angeben, mit `CRON_TZ` vor den fünf Feldern, zum Beispiel `CRON_TZ=Europe/Zurich 46 11,16 * * *`. Dann folgt der Plan der Sommer- und Winterzeit. Wer in einer anderen Zeitzone arbeitet, setzt den eigenen IANA-Namen ein (zum Beispiel `Europe/Berlin`). Ohne Präfix gelten die Felder in UTC. Minuten abseits der vollen Stunde (zum Beispiel :46 statt :00) vermeiden Verzögerungen zur vollen Stunde.

## Gemeinsame Regeln

- Mails werden nie endgültig gelöscht, nur gelabelt und abgelegt. Wichtige Mails bleiben im Posteingang.
- Nichts senden, nichts teilen, nichts löschen. Drive-Dateien werden gelesen, verschoben nur in vorhandene Ordner der Struktur.
- Keine Passwörter, Tokens oder Schlüssel schreiben.
- Nach jedem Schreibzugriff die Seite oder Datei erneut abrufen und prüfen, erst dann als erledigt melden.
- Unklares wird im Protokoll als offen vermerkt, nicht geraten.
- Fehlt `.claude/regeln/notion-struktur.md` oder ein Eintrag darin, fragt die Routine nicht nach. Sie vermerkt es im Protokoll und lässt den Schritt aus.

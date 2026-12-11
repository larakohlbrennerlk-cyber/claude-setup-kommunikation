---
titel: Modul 2, Zusätze wählen
bereich: Kurs
---
# Modul 2: Zusätze wählen

## Erklärung

Vier Dinge sind freiwillig. Du entscheidest hier, was du aktivierst. Alles Nicht-Gewählte bleibt im Repo liegen und wird nicht benutzt. Die Wahl steht danach in `.claude/regeln/ueber-mich.md` unter «Zusätze» und lässt sich jederzeit ändern (`/kurs 2`).

## 1. Command Center (lokale Social-Media-App)

- Wozu: Inspo sammeln, Redaktionsplan, Trends, Kompass, Board mit Drag and Drop, ein Chat.
- Lohnt sich, wenn du regelmässig für Social Media planst.
- Einrichtung: Python 3 auf dem Rechner, dann `python3 command-center/server.py`, Browser auf `http://127.0.0.1:8765`. Windows: `Starten.bat`.
- Optional: `ANTHROPIC_API_KEY` als Umgebungsvariable für den Chat, `NOTION_TOKEN` und `NOTION_TASKS_DB` für Aufgaben aus Notion.
- Nicht gewählt: Ordner `command-center/` bleibt ungenutzt, Social-Daten liegen dann als Notizen unter `Wissen/Social-Media/`.

## 2. Notion

- Wozu: Aufgaben, Projekte und Redaktionsplan in Notion statt im Vault. Hintergrundwissen bleibt im Vault.
- Voraussetzung: Notion-Connector (Modul 1) und eine Zielseite oder Datenbank, die du Claude nennst.
- Nicht gewählt: Aufgaben liegen in `Arbeit/Aufgaben.md`, der Redaktionsplan im Command Center.
- Hinweis: Agenten wie `redaktionsplan`, `trends`, `auswertung` und `social-sekretaerin` können Notion nutzen, laufen aber auch ohne.

## 3. CapCut

- Wichtig: CapCut hat keine offizielle MCP-Schnittstelle. Inoffizielle Community-Server (zum Beispiel «CapCutAPI») schreiben CapCut-Drafts und laufen auf dem eigenen Computer neben der Desktop-App. Das funktioniert nicht auf iPad und iPhone. Dieses Setup hat keinen davon getestet.
- Was das Setup selbst mitbringt: Der Skill `shortform-schnitt` kann einen CapCut-Draft über die Python-Bibliothek `pycapcut` schreiben (`scripts/capcut_export.py`), ohne MCP-Server. Das ist der Weg, den du wählst, wenn du in CapCut weiterschneiden willst.
- Alternative ohne CapCut: ffmpeg-Vorschau oder HyperFrames-Projekt, beides im selben Skill.
- Nicht gewählt: Der Skill rendert mit ffmpeg und HyperFrames.

## 4. Remote Control

- Wozu: Eine Claude-Code-Session läuft auf deinem Rechner, du steuerst sie vom Handy oder Browser in der Claude-App.
- Einrichtung: im Ordner des Repos im Terminal `claude remote-control` starten, oder in der Claude-Desktop-App unter Einstellungen, Claude Code, Remote Control den Ordner freigeben. Die Session erscheint danach in der Claude-Code-App.
- Lohnt sich, wenn Programme nur auf deinem Rechner laufen (CapCut, lokale Videodateien, Command Center) und du unterwegs Aufträge geben willst.
- Nicht gewählt: Du arbeitest direkt am Rechner im Terminal oder in der Desktop-App.

## Aufgabe

Wähle die Zusätze (Auswahlfragen). Claude trägt die Wahl ein und sagt dir, welche Module (7 und 8) du auslassen kannst.

## Kontrollfrage

Welcher Weg führt zu einem CapCut-Draft, ohne dass ein MCP-Server nötig ist? Antwort: der Skill `shortform-schnitt` mit `pycapcut`.

# Vault-Struktur

Dieses Repo ist gleichzeitig der Obsidian-Vault. Es gibt nur diese Bereiche: `Arbeit/`, `Marken/`, `Wissen/`, `00-Eingang/` und `Vorlagen/`. Jeder Bereichsordner hat eine gleichnamige Übersichtsdatei (`Arbeit/Arbeit.md`), die auf die Inhalte verlinkt.

## Die Ordner

- `Dashboard.md`: Startseite mit Links in alle Bereiche.
- `00-Eingang/`: Unsortiertes. Wird später einsortiert.
- `Arbeit/`: `Projekte/<Projekt>/` mit einer Projektnotiz pro Projekt, `Fachwissen/` für Wissen aus der Arbeit.
- `Marken/<Marke>/`: pro Marke `Steckbrief.md` (Brandbook, entsteht mit `/brandbook`) plus freie Marken-Notizen. Die Social-Media-Daten liegen nicht hier, sondern im Command Center (siehe unten).
- `Wissen/`: Hintergrundwissen, getrennt nach `Kommunikation/` (Theorie, Modelle, Methoden), `Social-Media/` (inklusive `Lernprotokoll.md` des Social-Teams), `Video/` und `KI-Setup/` (wie dieses Setup funktioniert, Erfahrungen mit Claude).
- `Vorlagen/`: Vorlagen für neue Notizen. Sie werden nicht verändert; eine neue Notiz entsteht als Kopie.

## Dateinamen

- Wörter mit Bindestrichen verbinden: `Kanal-Strategie-Newsletter.md`. Leerzeichen und Sonderzeichen vermeiden.
- Umlaute sind erlaubt.
- Termine bekommen das Datum vorne im Format `JJJJ-MM-TT`: `2026-03-12-Kickoff-Relaunch.md`. So sortiert der Ordner nach Zeit.
- Jede Markdown-Datei hat Frontmatter mit mindestens `titel:` und `bereich:`.
- Pro Thema eine Datei. Vor dem Anlegen suchen (Regel in `wissen-erfassen.md`).

## Subagent oder Hauptfenster

Ein Subagent lohnt sich, wenn die Aufgabe viel Material lesen muss und am Ende nur das Ergebnis zählt: ein ganzer Ordner Rohmaterial, mehrere Meeting-Transkripte, eine lange Seite, mehrere Quellen zu einer Recherche. Der Subagent liest in seinem eigenen Kontext und gibt nur das Ergebnis zurück. Für kurze Aufgaben und für alles, was Rückfragen an die Person braucht, bleibt die Arbeit im Hauptfenster; ein Subagent kostet einen eigenen Systemprompt und kann nicht nachfragen.

Vorhandene Subagenten liegen in `.claude/agents/`. Fachagent: `wissen-destillieren` (macht aus einer Meeting-, Workshop- oder Weiterbildungsnotiz Themennotizen unter `Wissen/`), dazu die Agenten des Social-Teams, siehe unten.

## Skills einsetzen

Passt zu einer Aufgabe ein Skill aus `.claude/skills/`, wird er ohne Rückfrage verwendet, und die Antwort nennt kurz, welcher. Der Skill `medien-takeaways` zum Beispiel analysiert Videos, Reels und Podcasts und legt die Kernaussagen als Themennotiz ab.

Gibt es für eine wiederkehrende Aufgabe einen öffentlichen Skill, der besser passt als alles Vorhandene, wird er mit Quelle, Lizenz und einem Satz zum Nutzen vorgeschlagen. Installiert wird er erst nach Zustimmung, mit `skills-installieren.sh` oder von Hand, und mit Eintrag der Herkunft.

### Vor dem Bauen suchen

Bevor ein neuer Skill oder Agent entsteht, wird in dieser Reihenfolge gesucht:

1. `.claude/skills/` und `.claude/agents/` im Repo.
2. Die in claude.ai oder Claude Code eingeschalteten Skills und der Skill-Katalog des Kontos.
3. Der Plugin-Katalog, falls vorhanden.
4. Öffentliche Sammlungen auf GitHub.

Erst wenn nichts davon passt, wird ein eigener Skill geschrieben. Die Antwort sagt dann, wo vorher gesucht wurde und was nicht gepasst hat. Neue Skills liegen unter `.claude/skills/<name>/SKILL.md`.

## Stil-Agent pro Marke

Jede Marke, für die Inhalte entstehen, bekommt einen eigenen Agenten `.claude/agents/stil-<marke>.md` (kleingeschrieben, Bindestriche). Er hält fest: Farben, Schriften, Logo, Tonalität, Sprache, Regeln für Bild und Video, Korrekturen der Person, Ablage. Die Stile bleiben getrennt; was für eine Marke gilt, gilt nicht automatisch für eine andere.

Der Agent entsteht nicht von Hand, sondern mit `/brandbook <Marke>`. Der Command legt den Steckbrief unter `Marken/<Marke>/Steckbrief.md` an und erzeugt den Agenten aus `Vorlagen/stil-agent.md`. Wird der Stil einer Marke korrigiert, kommt die Korrektur in den Steckbrief und in den Stil-Agenten.

## Social-Media-Team

Das Team besteht aus Subagenten, die über die Daten des Command Centers zusammenarbeiten:

| Agent | Aufgabe |
|---|---|
| `redaktion` | Leitung. Liest den Redaktionsplan, beantwortet «was steht an», verteilt Aufträge an die anderen. |
| `redaktionsplan` | Content-Planer: Monatsplan aus Trends, Zielen und Theorie, Monatsauswertung. |
| `trends` | Ideen mit Beleg, Trendrunde, Signalrunde. |
| `auswertung` | Zahlen nach dem Posten, Lernpunkte für den nächsten Plan. |
| `social-sekretaerin` | Nimmt Links, Screenshots, Videos und Artikel entgegen und legt sie als Eintrag unter `Inspo` oder `Signale` im Command Center oder als Themennotiz unter `Wissen/Social-Media/` ab. |
| `stil-<marke>` | Stil und Regeln einer Marke, siehe oben. |

Die Daten des Teams (Redaktionsplan, Trends, Signale, Inspo, Kompass, Auswertung, Effekte) liegen im Command Center, nicht unter `Marken/`. Der Kompass fasst Richtung, Was zieht, Was den Unterschied macht und Out of the box zusammen und wird nach jeder Trendrunde nachgeführt; die Richtung selbst ändert nur die Person. Was das Team lernt, steht in `Wissen/Social-Media/Lernprotokoll.md`; jeder Agent liest es vor der Arbeit und ergänzt es danach. Die Läufe starten `/trendrunde <Marke>` (monatlich) und `/signalrunde` (wöchentlich). Kommt eine Marke dazu, entsteht zuerst ihr Stil-Agent mit `/brandbook`.

## Command Center

Die Social-Media-Daten liegen als eine Markdown-Datei pro Eintrag in `command-center/Daten/<Art>/` (Art zum Beispiel Inspo, Plan, Trends, Signale, Kompass, Effekte; die genauen Ordner und das Dateiformat stehen in `command-center/README.md`). Eine lokale Web-App zeigt sie an. Start: `python3 command-center/server.py`. Agenten lesen und schreiben diese Dateien direkt; ist Notion verbunden und hat die Person Datenbanken angegeben (`ueber-mich.md`, Abschnitt Werkzeuge), können sie zusätzlich dort geführt werden, die Dateien bleiben die Grundlage.

## Obsidian

Den Ordner dieses Repos in Obsidian als Vault öffnen («Ordner als Vault öffnen»). Das Repo liefert keine Plugins und keine `.obsidian/`-Einstellungen mit. Empfohlen, jeweils über die Community-Plugins von Obsidian:

- **Git** (Vinzent03/obsidian-git): holt und sichert Änderungen per Pull und Commit in festem Takt, damit Notizen aus Claude-Sessions im Vault ankommen.
- **Homepage** (mirnovov/obsidian-homepage): öffnet `Dashboard.md` beim Start.
- **Notebook Navigator** (johansan/notebook-navigator): Zwei-Spalten-Ansicht mit Ordnernotizen. Ein Klick auf einen Ordner öffnet die gleichnamige Übersichtsdatei.

`.claude/` und `CLAUDE.md` lassen sich in den Obsidian-Einstellungen unter «Dateien und Links, Ausgeschlossene Dateien» ausblenden.

## Ordner der Notion-Spuren

Wer den Notion-Kurs (`/kurs notion`) durchgeht, bekommt Themennotizen aus den Routinen: Spur Studium unter `Wissen/Studium/`, Spur Arbeit unter `Arbeit/Fachwissen/`. Die Ordner legt Claude beim ersten Schreiben an. Die Routinen-Prompts liegen in `Routinen/`, die Notion-Struktur in `.claude/regeln/notion-struktur.md`.

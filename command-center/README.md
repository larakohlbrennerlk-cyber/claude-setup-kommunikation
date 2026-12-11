# Command Center

Lokale Web-App für Social-Media-Arbeit mit mehreren Marken. Sie zeigt Inspo, Redaktionsplan, Trends, Signale, Kompass und Effekte als Übersicht, Board und Listen und schreibt Änderungen zurück in Markdown-Dateien. Es gibt keine Datenbank und keinen Cloud-Dienst; die Dateien liegen im Vault und lassen sich in Git versionieren und in Obsidian lesen.

Die App besteht aus `server.py` (Python-Standardbibliothek, keine Pakete), `static/` (HTML, JavaScript, CSS) und dem Ordner `Daten/`. Sie läuft nur auf `127.0.0.1`, also nur auf dem eigenen Computer.

## Start

- Mac und Linux: `python3 server.py`, danach `http://127.0.0.1:8765` im Browser öffnen.
- Windows: Doppelklick auf `Starten.bat`. Die Datei sucht `py` oder `python` und öffnet den Browser. Fehlt Python, steht die Installationsanleitung im Fenster.
- Anderer Port: Umgebungsvariable `PORT` setzen (Standard 8765). Bei `Starten.bat` muss dann auch die Adresse in der Datei angepasst werden.

Voraussetzung ist Python 3.9 oder neuer.

## Umgebungsvariablen

| Variable | Pflicht | Wirkung |
|---|---|---|
| `ANTHROPIC_API_KEY` | für «Link ablegen» und «Chat» | Beide Funktionen rufen die Claude-API auf. Pro Nachricht entstehen laut Anbieter wenige Rappen Kosten, aktuelle Preise siehe Anbieter. Ohne Schlüssel funktioniert der Rest der App. |
| `CC_MODEL` | nein | Modell für «Link ablegen» und Chat. Standard: `claude-sonnet-5-5`. |
| `CC_NAME` | nein | Name für die Begrüssung in «Heute» («Guten Morgen, Name.»). Ohne Wert steht die Begrüssung ohne Namen. |
| `NOTION_TOKEN` und `NOTION_TASKS_DB` | nein | Zeigt offene Aufgaben aus einer Notion-Datenbank in «Heute». Beide Variablen müssen gesetzt sein. `NOTION_TASKS_DB` ist die ID der Datenbank (Data Source). Die Datenbank braucht die Eigenschaften `Aufgabe` (Titel), `Erledigt` (Checkbox), `Fällig` (Datum), `Bereich` (Auswahl) und `Priorität` (Auswahl). Eine Aufgabe wird einer Marke zugeordnet, wenn der Markenname in Titel oder Bereich vorkommt. Notion wird nur gelesen. |
| `PORT` | nein | Port des Servers. |
| `CC_BROWSER` und `CC_BROWSER_PROFIL` | nein | Pfad zu Chrome oder Edge und Ordner des Browserprofils für «Für Bilder anmelden» (siehe unten). Ohne Angabe sucht die App den Browser selbst. |

Variablen setzen: Mac und Linux `export ANTHROPIC_API_KEY=...` vor `python3 server.py`, Windows `set ANTHROPIC_API_KEY=...` in der Eingabeaufforderung vor dem Start oder in den Systemeinstellungen unter Umgebungsvariablen. Schlüssel gehören nicht in Dateien im Repository.

## Marken

Die Markenliste oben in der App entsteht aus zwei Quellen:

1. den Unterordnern von `../Marken/` (Ordner, deren Name mit `_` oder `.` beginnt, zählen nicht, zum Beispiel `Marken/_Beispiel`),
2. den `marke`-Werten der Einträge in `Daten/`.

Der Wert `Alle` bei Trends und Effekten gilt für jede Marke und erscheint nicht in der Liste. Gibt es weder Ordner noch Einträge, zeigt die App «Noch keine Marke angelegt» mit dem Hinweis, mit `/brandbook` eine Marke anzulegen. Die Beispieldaten gehören zur «Beispiel-Bäckerei»; sie verschwindet, wenn die Beispieleinträge gelöscht sind und kein Ordner `Marken/Beispiel-Bäckerei` existiert. Die Akzentfarbe jeder Marke wird aus dem Markennamen berechnet.

## Ansichten

- **Heute**: Pipeline (Anzahl Beiträge je Stufe), Woche mit Terminen, Richtung aus dem Kompass, Aufgaben aus Notion (falls verbunden), nächster Beitrag, übrige Kompass-Karten.
- **Inspo**: Kacheln von Videos und Beiträgen zum Nachbauen, filterbar nach Plattform, Status, Tag; Bild per Ziehen oder Strg+V auf die Kachel.
- **Board**: Spalten Inspo, Idee, Geplant, In Bearbeitung, Fertig, Gepostet. Karten ziehen ändert den Status; eine Inspo-Karte in eine Beitragsspalte zu ziehen legt einen Plan-Eintrag an. Beim Ziehen nach «Gepostet» öffnet sich das Formular für Link und Zahlen.
- **Trends**: Trends, Gesprächsthemen und Ideen, gruppiert, mit Entscheid, Termin, Mehrfachauswahl und Trend-Gruppen. Darunter die Signale der Marke. «Für alle Marken» zeigt Einträge mit `marke: ["Alle"]`.
- **Plan**: Raster der Beiträge wie ein Profil, gepostet (durchgezogen) und Ideen (gestrichelt).
- **Effekte**: Sammlung von Effekten, Übergängen und Video-Stilen mit Suche und Filtern. Die ausgearbeitete Galerie steht in `Wissen/Video/Effekte-Galerie.md`.
- **Link ablegen** (Knopf oben): Link zu einem TikTok-Beitrag einfügen. Der Server liest, was ohne Anmeldung sichtbar ist (Text, Zahlen, Titelbild), Claude schreibt Titel, Beleg und Nachbau-Skizze, und der Eintrag landet als Datei in `Daten/Inspo/`. Instagram liefert ohne Anmeldung meist nichts. Mit «Für Bilder anmelden» in der Inspo-Ansicht öffnet sich ein eigenes Chrome- oder Edge-Fenster, in dem man sich einmal bei TikTok oder Instagram anmeldet; das Passwort bleibt im Browserprofil auf dem eigenen Computer. «Fehlende Bilder holen» liest die Seiten danach mit dieser Anmeldung.
- **Chat** (Knopf oben): Claude sieht Marke, Ansicht, offenen Eintrag und die Einträge der Marke. Er kann Einträge lesen, anlegen und ändern und eine Inspo in den Plan übernehmen. Löschen kann er nicht.
- **Neu**: legt Einträge aller Arten an, auch eine Trend-Gruppe.

Eingaben im Formular eines geöffneten Eintrags werden beim Verlassen des Feldes gespeichert.

## Datenformat

Ein Eintrag ist eine Datei `Daten/<Art>/<Datum>-<titel-als-slug>.md`. Das Datum ist `termin`, sonst `eingang`, sonst der Tag des Anlegens; ohne Datum nimmt man `0000`. Die Datei hat Frontmatter, danach `# Titel` und Abschnitte mit `## Überschrift`, getrennt durch eine Leerzeile:

```
---
titel: "Teamfoto vor dem Ofen"
marke: ["Beispiel-Bäckerei"]
status: "Geplant"
termin: "2026-03-10"
stand: "2026-03-03"
---

# Teamfoto vor dem Ofen

## Notiz

Text des Abschnitts.
```

Frontmatter-Werte stehen als JSON (Text in Anführungszeichen, Listen in eckigen Klammern, Zahlen ohne Anführungszeichen); ein Wert ohne Anführungszeichen wird als Text gelesen. `marke`, `plattform`, `content_art` und `tags` sind Listen. `stand` setzt die App bei jeder Änderung auf das heutige Datum. Die Namen der Abschnitte werden zu Schlüsseln (`Übertragung offen` wird `uebertragung_offen`). Eigene Felder und eigene Abschnitte sind erlaubt und erscheinen im Formular unter «Eigene Felder» und «Eigener Abschnitt». Feldnamen bestehen aus Kleinbuchstaben und Unterstrich, 2 bis 24 Zeichen.

Bilder liegen in `Daten/bilder/`; im Feld `bild` steht nur der Dateiname. Mit `.gitkeep` bleiben leere Ordner in Git erhalten.

### Inspo (`Daten/Inspo/`)

Felder: `titel`, `marke`, `plattform` (Liste: TikTok, Instagram), `format` (Reel, Post, Karussell, Story, Video), `status`, `account`, `link`, `eingang` (Datum), `gesehen` (was gelesen wurde: «nicht gesehen», «nur Text und Zahlen», «Screenshots», ...), `quelle` (`eigene Messung`, `zweite Hand`, `offiziell`), `content_art` (Liste, frei), `wann`, `bild`, `tags`, `termin` (nachbauen bis), `stand`.
Status: Neu, Gesichtet, Im Vorrat, Im Plan, Verworfen.
Abschnitte: Nachbau-Skizze, Beleg, Notiz.

### Plan (`Daten/Plan/`)

Felder: `titel`, `marke`, `format`, `status`, `termin` (geplanter oder tatsächlicher Tag des Posts), `hook`, `herkunft` (zum Beispiel «Inspo», «Trends», «Eigene Idee»), `vault` (Pfad der Quelle, bei Inspo der Dateipfad unter `Daten/`), `link` (zum gepostetem Beitrag), `aufrufe`, `gespeichert`, `geteilt` (Zahlen), `video` (Dateiname auf dem eigenen Computer), `bild`, `tags`, `stand`.
Status (fünf Stufen für alle Marken): Idee, Geplant, In Bearbeitung, Fertig, Gepostet.
Abschnitte: Notiz, Was gelernt.

### Trends (`Daten/Trends/`)

Felder: `titel`, `marke` (Liste, oder `["Alle"]`), `art` (Trend, Gesprächsthema, Idee), `gruppe`, `entscheid`, `termin` (umsetzen oder posten bis), `quelle`, `herkunft`, `runde` (Datum der Trendrunde), `gueltig_bis`, `tags`, `stand`.
Entscheid: Offen, Im Vorrat, Im Plan, Gestrichen.
Abschnitte: Beleg, Grund, Übertragung offen, Link.
Die Zusammenfassungen der Gruppen stehen in `Daten/Trends-Gruppen.md`: pro Gruppe eine Überschrift `## Gruppenname` und darunter der Text (zwei Sätze). Die App legt Gruppen an, benennt sie um (die Trends ziehen mit) und löscht sie (die Trends bleiben, ohne Gruppe).

### Signale (`Daten/Signale/`)

Felder: `titel`, `marke`, `plattform`, `quelle`, `herkunft`, `link`, `datum` (Beobachtung), `gegen_signal` (`ja` oder `nein`), `stand`.
Abschnitt: Beleg.
Ein Signal ist eine einzelne Beobachtung. Mehrere Signale zum selben Muster ergeben einen Trend.

### Kompass (`Daten/Kompass/`)

Felder: `titel`, `marke`, `bereich` (Richtung, Was zieht, Was den Unterschied macht, Out of the box), `reihenfolge` (Zahl), `stand`.
Abschnitte: Text, Beleg.
Die Karte mit `bereich: "Richtung"` steht in «Heute» oben.

### Effekte (`Daten/Effekte/`)

Felder: `titel`, `art` (Effekt, Übergang, Video-Stil, Untertitel, Sound, Sonstiges), `marke` (Liste oder `["Alle"]`), `status` (Gesehen, Idee, Gebaut, Im Einsatz, Verworfen), `moment` (Anfang / Hook, Mitte, Wechsel zwischen Szenen, Schluss, Überall), `link`, `bild`, `tags`, `stand`.
Abschnitte: Beschreibung, Umsetzung, Beleg, Notiz.

## Agenten schreiben in dieselben Dateien

Die Agenten im Ordner `.claude/agents/` arbeiten mit demselben Format. Sie legen Dateien in `Daten/<Art>/` an oder ändern Felder; die App liest beim nächsten Neuladen der Seite alles neu. Wer Notion für diese Daten nutzt, folgt der Angabe in `.claude/regeln/ueber-mich.md` unter Werkzeuge; die Dateien hier sind der Standardweg.

| Agent | schreibt |
|---|---|
| `social-sekretaerin` | Inspo (mit Nachbau-Skizze), einzelne Signale, Kompass-Karten aus Beobachtungen; Recherchen und Wissen als Notiz unter `Wissen/Social-Media/` |
| `redaktionsplan` | Plan (Termine, Status, Hook, Notiz) |
| `trends` | Trends und Trend-Gruppen, `entscheid`, `gruppe`; setzt aus Signalen neue Trends zusammen |
| `auswertung` | Zahlen in Plan-Einträgen (`aufrufe`, `gespeichert`, `geteilt`) und den Abschnitt «Was gelernt» |

Regeln für alle: nur Felder und Statuswerte aus dieser Liste verwenden (sonst zeigt die App den Eintrag mit leeren Filtern), `marke` als Liste, `stand` auf das heutige Datum setzen, Quelle und Datum im Abschnitt «Beleg» nennen, einen Eintrag pro Sache (vor dem Anlegen in `Daten/` suchen, ob es ihn schon gibt).

## Prüfstand

Selbst geprüft (Linux, Python 3, Chromium über Playwright):

- Syntax von `server.py` und `static/app.js`.
- Server startet, `/api/data` liefert Marken und die Beispieleinträge aller sechs Arten, Auslieferung von `index.html`, `app.js`, `style.css`.
- Anlegen eines Eintrags über `/api/create` mit neuer Marke; die Marke erscheint danach in der Liste.
- Ansichten Heute, Inspo, Plan, Trends, Effekte und Board laden ohne Fehler in der Browserkonsole; Screenshots von Heute und Inspo angesehen. Der Leerzustand ohne Marke ist angesehen.

Nicht getestet:

- Chat und «Link ablegen» (brauchen einen API-Schlüssel und Netzzugang), Lesen von TikTok-Seiten, Titelbilder holen.
- Aufgaben aus Notion.
- «Für Bilder anmelden» und «Fehlende Bilder holen» (Chrome oder Edge mit eigenem Profil).
- `Starten.bat` unter Windows.
- Ziehen im Board und in den Trends, Bild-Upload, Bearbeiten über die Formulare, Löschen, Hell/Dunkel-Umschaltung.
- Die Dateien in `.claude/agents/` sind nicht mit der App gegengeprüft; das Format oben stammt aus dem Code der App.

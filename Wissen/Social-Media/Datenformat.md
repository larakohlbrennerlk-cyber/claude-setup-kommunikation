---
titel: Datenformat des Social-Media-Teams
bereich: Wissen
---

# Datenformat des Social-Media-Teams

> [!summary] Zusammenfassung
> Das Social-Media-Team legt Inspo, Redaktionsplan, Trends, Signale und Kompass als je eine Markdown-Datei pro Eintrag unter `command-center/Daten/<Art>/` ab; das Frontmatter enthält JSON-Werte, der Text besteht aus Abschnitten mit `##`. Das Command Center liest und schreibt genau dieses Format, deshalb halten sich alle Agenten und Commands daran.

## Ablage

`command-center/Daten/<Art>/<Schlüssel>-<titel-slug>.md`, eine Datei pro Eintrag. Die Marke steht im Feld `marke`, nicht im Pfad.

| Art (Ordner) | Eintrag ist | Schlüssel im Dateinamen |
|---|---|---|
| `Inspo` | ein Beitrag, den die Person fast 1:1 übernehmen kann | Datum im Feld `eingang` |
| `Plan` | ein Beitrag im Redaktionsplan | Datum im Feld `termin`, ohne Termin das heutige Datum |
| `Trends` | ein Trend, ein Gesprächsthema oder eine Idee | heutiges Datum |
| `Signale` | eine einzelne Beobachtung | Datum im Feld `datum` |
| `Kompass` | ein Eintrag im Kompass einer Marke | heutiges Datum |
| `Effekte` | ein Effekt der Effekte-Galerie | heutiges Datum |

Schlüssel ist ein Datum `JJJJ-MM-TT`. Der Slug ist der Titel in Kleinbuchstaben, ohne Satzzeichen, Leerzeichen durch Bindestriche, höchstens 60 Zeichen. Gibt es den Dateinamen schon, wird der bestehende Eintrag ergänzt und kein zweiter angelegt. Zusätzlich liegt `command-center/Daten/Trends-Gruppen.md` mit einer Zusammenfassung pro Trend-Gruppe, und Bilder liegen unter `command-center/Daten/bilder/`.

## Aufbau einer Datei

```
---
feld: JSON-Wert
feld: JSON-Wert
---

# Titel

## Abschnitt

Text

## Weiterer Abschnitt

Text
```

- Pro Zeile im Frontmatter ein Feld `name: <JSON>`: Texte in Anführungszeichen, Listen als `["A", "B"]`, Zahlen ohne Anführungszeichen, leer als `""`.
- Listenfelder sind `marke`, `plattform`, `content_art`, `tags`. Alle anderen Felder sind einfache Werte. Zahlenfelder sind `aufrufe`, `gespeichert`, `geteilt`, `reihenfolge`.
- `stand` ist immer das Datum der letzten Änderung (`JJJJ-MM-TT`) und wird bei jeder Änderung gesetzt.
- `notion` bleibt leer oder fehlt, ausser die Person führt dieselben Einträge zusätzlich in Notion (siehe `.claude/regeln/ueber-mich.md`, Abschnitt Werkzeuge); dann steht dort der Link der Notion-Seite.
- Der Text beginnt mit `# <Titel>` (identisch zum Feld `titel`). Abschnitte haben eine Leerzeile vor und nach der Überschrift. Leere Abschnitte werden weggelassen.
- Ändern heisst: Felder im Frontmatter und Abschnitte im Text der bestehenden Datei ersetzen, den Rest stehen lassen, `stand` auf heute setzen. Neue Felder nur, wenn sie nötig sind; sie stehen dann auch in den anderen Dateien derselben Art.

## Felder und Werte pro Art

**Inspo:** `titel`, `marke` (Liste), `plattform` (Liste: TikTok, Instagram), `format` (Reel, Post, Karussell, Story, Video), `status` (Neu, Im Vorrat, Im Plan), `account`, `link`, `eingang`, `gesehen` (Video angeschaut, Screenshots, nur Text und Zahlen, nicht gesehen), `quelle` (offiziell, eigene Messung, zweite Hand), `content_art` (Liste, Arten der Marke aus dem Steckbrief), `wann`, `bild` (Dateiname unter `Daten/bilder/`), `notion`, `stand`. Abschnitte: `Nachbau-Skizze`, `Beleg`, `Notiz`.

**Plan:** `titel`, `marke` (Liste), `format`, `status` (Idee, Geplant, In Arbeit, Freigabe, Fertig, Gepostet, Verworfen), `termin`, `hook`, `herkunft` (Redaktionsplan, Trend, Inspo, Agent, Person, Kundschaft), `vault` (Pfad der Inspo-Datei oder der Vault-Notiz), `link`, `bild`, `aufrufe`, `gespeichert`, `geteilt`, `notion`, `stand`. Abschnitt: `Notiz` (Zielgruppe, Ziel, Kernbotschaft, Begründung mit Quelle, Herkunft, offene Punkte, Drehliste).

**Trends:** `titel`, `marke` (Liste, «Alle» für Trends und Themen aller Marken), `art` (Trend, Gesprächsthema, Idee), `gruppe` (Name einer Gruppe aus `Trends-Gruppen.md`), `entscheid` (Offen, Im Plan, Im Vorrat, Gestrichen), `quelle`, `herkunft` (Agent, Person, Kundschaft), `wann` (Monat oder Anlass), `runde` (Datum der Runde), `gueltig_bis`, `notion`, `stand`. Abschnitte: `Beleg`, `Grund`, `Link`, bei Bedarf `Ebene` (1 Plattformweit, 2 Gesprächsthema, 3 Branche), `Momentum` (Neu, Steigend, Stabil, Abflauend, dazu die Zahl der Signale der letzten 7 Tage und aller Signale), `Signale` (Titel der zugeordneten Signale) und `Übertragung offen`.

**Signale:** `titel`, `marke` (Liste), `plattform` (Liste: Instagram, TikTok, Web), `quelle`, `herkunft` (Agent, Person), `link`, `datum` (wann es auffiel), `gegen_signal` («ja» oder «nein»), `notion`, `stand`. Abschnitte: `Beleg`, `Trend` (Titel des zugeordneten Trends; fehlt der Abschnitt, ist das Signal unsortiert).

**Kompass:** `titel`, `marke` (ein Name), `bereich` (Richtung, Was zieht, Was den Unterschied macht, Out of the box), `reihenfolge` (Zahl), `notion`, `stand`. Abschnitte: `Text`, `Beleg`.

**Trends-Gruppen.md:** Frontmatter `titel`, `art: zusammenfassung`, `stand`; pro Gruppe eine Überschrift `## <Gruppenname>` und darunter genau zwei Sätze.

## Zuständigkeit

`social-sekretaerin` legt Inspo und Signale ab. `trends` legt Trends und Signale an und setzt Entscheid-unabhängige Felder (Runde, Momentum). `redaktionsplan` setzt `entscheid` in Trends und legt Plan-Einträge an. `auswertung` trägt Zahlen in Plan-Einträge ein. Den Kompass führen `social-sekretaerin`, `trends` und `/trendrunde`; die Richtung ändert nur die Person.

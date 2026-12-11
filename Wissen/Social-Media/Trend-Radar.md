---
titel: "Trend-Radar: Signale, Trends und Inspo"
bereich: Wissen
---

# Trend-Radar: Signale, Trends und Inspo

> [!summary] Zusammenfassung
> Ein Trend-Radar trennt einzelne Beobachtungen (Signale, mikro) von Trends (makro), die aus mehreren zusammengehörenden Signalen bestehen, und zeigt pro Trend, ob er an Fahrt gewinnt oder abflaut. Im Template liegen Signale, Trends und Inspo-Videos als Markdown-Dateien unter `command-center/Daten/`; die Social-Sekretärin legt ab, was die Person schickt, und einmal pro Woche läuft eine Runde mit Zuordnung und Momentum.

## Die Methode

Das Muster stammt aus einem öffentlich gezeigten Vorgehen von Strategie-Creators: Eine KI durchsucht täglich oder wöchentlich die Quellen, legt jede Beobachtung als Zeile in einer Datenbank «Signale» ab, gruppiert verwandte Signale zu grösseren Trends und zeigt pro Trend den Verlauf der Signale pro Woche. So lässt sich sehen, welche Trends an Fahrt gewinnen und welche abflauen. Das Vorgehen belegt keine Wirkung: Es beschreibt einen Aufbau, nicht, ob die Methode bessere Trends findet als andere. Ein Treiber-Raster (Wirtschaft, Mensch, Technik, Gesellschaft), das in dem Vorbild vorkommt, ist für gesellschaftliche Trends gedacht und im Template nicht übernommen, weil es zu Sounds und Formaten schlecht passt.

## Wie es im Template umgesetzt ist

| Was | Ordner | Eintrag ist |
|---|---|---|
| Signal (mikro) | `command-center/Daten/Signale/` | eine einzelne Beobachtung: Sound, Post, Meldung, Muster; mit Datum, Marke, Plattform, Beleg, Link, Gegen-Signal-Feld und Zuordnung zu einem Trend |
| Trend (makro) | `command-center/Daten/Trends/` | Gruppe aus Signalen, mit Momentum, Zahl neuer Signale der letzten 7 Tage und Zahl aller Signale; dazu Gruppen in `Trends-Gruppen.md` |
| Inspo | `command-center/Daten/Inspo/` | ein Beitrag, den die Person fast 1:1 übernehmen kann, mit Nachbau-Skizze |
| Kompass | `command-center/Daten/Kompass/` | pro Marke Richtung, Was zieht, Was den Unterschied macht, Out of the box |

Felder und Statuswerte stehen in `Wissen/Social-Media/Datenformat.md`. Wer Notion verbunden hat und in `.claude/regeln/ueber-mich.md` Datenbanken angibt, kann dieselben Einträge zusätzlich dort führen; Standard sind die Dateien.

**Unterschied Signal, Trend, Inspo.** Ein Signal sagt, dass etwas auffällt. Ein Trend sagt, dass mehrere Signale dieselbe Richtung zeigen. Ein Inspo ist ein einzelner Beitrag zum Nachbauen; die Faustregel lautet: Inspo ist, was man fast 1:1 übernehmen kann. Dieselbe Quelle kann Inspo und Signal zugleich sein.

**Kompass.** Pro Marke gibt es vier Bereiche. «Richtung» ist das, wofür die Marke steht und was ihr Auftritt erreichen soll; sie ändert nur die Person. «Was zieht» sind Formate mit Zahl und Beleg, «Was den Unterschied macht» sind Hebel, die die Marke von anderen abheben, «Out of the box» sind ungetestete Ideen. Die Social-Sekretärin und die Trendrunden führen die drei letzten Bereiche nach, jeweils mit Beleg und Datum.

## Wer macht was

- **Social-Sekretärin** (`social-sekretaerin`): legt ab, was die Person schickt («Sekretärin, leg das ab»). Ordnet jedes Signal einem bestehenden Trend zu oder lässt es unsortiert. Fragt zurück, wenn Typ oder Marke unklar sind.
- **`trends`**: einmal pro Woche eine Runde (`/signalrunde`): sucht mit der eingebauten Websuche nach neuen Signalen, fasst unsortierte Signale zusammen, legt neue Trends an, zählt neue Signale und setzt das Momentum. Einmal im Monat die grosse Trendrunde (`/trendrunde <Marke>`) mit Ebenen und Ableitung. vidIQ und Firecrawl nur auf Zuruf, damit Gratiskontingente reichen.
- **`redaktionsplan`**: holt Ideen aus Inspo und aus Trends mit Momentum «Steigend» in den Plan, wenn die Person einen Monat plant.
- **`auswertung`**: trägt nach dem Posten die Zahlen ein und prüft, welche Trends und Hooks gewirkt haben; Befunde fliessen in den Kompass.

## Die drei Trend-Ebenen und die Ableitung

1. **Plattformweit:** was auf Instagram und TikTok gerade läuft, egal welche Branche (Sounds, Formate, Hook-Muster, Memes). Gilt für alle Marken und wird einmal pro Runde erhoben.
2. **Gesprächsthemen:** worüber die Zielgruppen gerade reden (Ereignisse, Pannen, Wetter, Gesundheit). Wird gefiltert (kein Unglück, keine Politik, keine Blossstellung von Personen) und bekommt ein kurzes Zeitfenster.
3. **Branche:** was in der Branche der Marke überdurchschnittlich läuft, gemessen am Median des jeweiligen Accounts.
4. **Ableitung:** pro Trend und Marke wird geprüft, ob der Mechanismus passt, ob Material da ist, ob eine Regel der Marke verletzt wird, ob die Musikrechte stimmen und ob das Zeitfenster reicht.

## Arbeitsregeln (nicht belegt, aus dem Aufbau abgeleitet, zu prüfen)

- **Neuer Trend** erst ab drei zusammengehörenden Signalen, die nicht alle am selben Tag auftauchen. Davor bleiben sie unsortiert. Ähnliche Trends werden nicht zusammengelegt, wenn Wortlaut, Zeitform, Sound oder Datum abweichen.
- **Momentum** wird in der Wochenrunde gesetzt: «Neu» (in dieser Runde angelegt), «Steigend» (mindestens zwei neue Signale und mehr als in der Vorwoche), «Stabil» (gleich viele wie in der Vorwoche, ein Signal Unterschied), «Abflauend» (weniger als in der Vorwoche, zwei Wochen ohne neues Signal oder mehr Gegen-Signale als bestätigende Signale). Die Schwellen sind angenommen und werden nach den ersten Runden angepasst.
- **Gegen-Signale** zählen nicht zu den neuen Signalen der letzten 7 Tage, sie werden separat genannt.
- **Zeitfenster:** Sounds und Memes bis 14 Tage, Gesprächsthemen kürzer, ein Makro-Trend hält Monate. Das sind Arbeitsregeln, keine belegten Werte.
- **Beleg:** Ohne Link, Datum und Zahl ist ein Signal keines. Quelle ist «offiziell», «eigene Messung» oder «zweite Hand».

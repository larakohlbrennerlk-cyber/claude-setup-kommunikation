---
titel: Notion-Kurs, Übersicht
bereich: Kurs
zusatz: notion
---
# Notion-Kurs: Notion, Drive, Gmail und Routinen

Der Kurs baut ein Notion-System auf, das sich mit Claude von selbst aktuell hält: Aufgaben, Projekte oder Module und Sitzungen in Notion, ein Dashboard als Einstieg, Drive und Gmail geordnet, und Routinen, die täglich aufräumen. Er läuft mit `/kurs notion` und ist freiwillig (Zusatz «Notion» in Modul 2 des Hauptkurses).

## Zwei Spuren

| Spur | Für wen | Hauptdatenbanken | Routinen-Schwerpunkt |
|---|---|---|---|
| Studium | Studierende | Module, Aufgaben, Sitzungen (Vorlesungen, Übungen), Notizen & Wissen | Drive-Watcher für Folien und Lektüre, Terminnotizen, Themennotizen im Vault |
| Arbeit | Organisation bei der Arbeit | Projekte, Aufgaben, Sitzungen (Meetings), Notizen & Wissen | Meeting-Zuordnung, Projektstände, Drive-Watcher für Projektunterlagen |

Beide Spuren lassen sich kombinieren: Dann gibt es Bereichsseiten für Studium und Arbeit, eine gemeinsame Aufgabenliste und ein Dashboard.

## Module

| Modul | Thema | Dauer |
|---|---|---|
| N0 | [[Kurs/Notion/N0-Wofuer-Notion]]: Notion oder Vault, Spur wählen | 5 Min. |
| N1 | [[Kurs/Notion/N1-Verbindungen]]: Notion, Drive, Gmail, Kalender verbinden | 10 Min. |
| N2 | [[Kurs/Notion/N2-Notion-aufbauen]]: Seiten, Datenbanken, Dashboard | 20 Min. |
| N3 | [[Kurs/Notion/N3-Regeln-fuer-ein-ruhiges-Notion]]: schlank, aktuell, ohne Doppelte | 10 Min. |
| N4 | [[Kurs/Notion/N4-Drive-und-Gmail-ordnen]]: Ordner und Labels | 15 Min. |
| N5 | [[Kurs/Notion/N5-Routinen-anlegen]]: Tagesroutine, Drive-Watcher, Meeting-Zuordnung | 25 Min. |
| N6 | [[Kurs/Notion/N6-Wissen-nach-Obsidian]]: Notion in den Vault destillieren | 10 Min. |
| N7 | [[Kurs/Notion/N7-Pruefen-und-pflegen]]: Protokoll, Rücklese, wenn etwas nicht läuft | 10 Min. |

Die Routinen-Prompts liegen in `Routinen/`. Die Notion-Struktur (Seiten, Datenbanken, Labels, Ordner) steht nach N2 in `.claude/regeln/notion-struktur.md`; alle Routinen lesen sie von dort.

## Voraussetzungen

- Notion-Konto und der Notion-Connector (N1).
- Für Drive-Watcher und Tagesroutine: Google-Konto mit Drive, Gmail und Kalender als Connectoren.
- Eine Claude-Umgebung, in der Routinen laufen können (Routinen sind geplante Sessions in der Cloud). Welcher Plan das erlaubt, steht bei Anthropic.

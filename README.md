# Claude-Setup für Kommunikation und Marketing

*Ein Setup von [Communicated by L](https://communicated-by-l.pages.dev), Lara Kohlbrenner. Your voice, but louder.*

Ein Arbeitsplatz für [Claude Code](https://claude.com/claude-code) für Leute, die in der Kommunikation und im Marketing arbeiten: Inhouse, in der Agentur oder selbständig. Das Repo ist zugleich ein Obsidian-Vault. Es enthält Regeln, Agenten, Befehle und Skills, die zusammen Strategie, Social Media, Video und Assistenz abdecken, und eine Einrichtung, die Schritt für Schritt durch alles führt.

Das Setup kennt am Anfang weder dich noch deine Marken. Du richtest es mit `/start` ein oder gehst `/kurs` Modul für Modul durch. Dabei entsteht pro Marke ein Steckbrief (Brandbook) mit Ton, Wörtern, Verboten und Look, damit Texte und Pläne klingen wie die Marke.

## Was drin ist

| Bereich | Was Claude dafür mitbringt |
|---|---|
| Kurs | `/kurs` ist ein geführter Kurs in zwölf Schritten, rein inhaltlich: Marke, Arbeitsweise, Strategie, Social Media (Agenten und Command Center), Video (Schnitt, Effekte und CapCut), Wissen, Wahl der Werkzeuge. Die Schritte stehen auch als Notizen in `Kurs/`. |
| Einrichtung | `/start` führt durch Profil, Marken, Bereiche, Werkzeuge, Steckbrief und Probelauf. `/brandbook <Marke>` erstellt den Steckbrief und den Stil-Agenten der Marke. |
| Kommunikationsstrategie | Agent `kommunikationsstrategie` (Ziele aus der Organisation ableiten, Zielgruppen-Ziele nach Wissen, Einstellung und Verhalten, Botschaften, Leit- und Zielmedium, Controlling), Agent `marke-benennen`, Skill `pitch-design` für Kundenpitches |
| Social Media | Agenten `redaktion`, `redaktionsplan`, `trends`, `auswertung`; einen Reel- oder TikTok-Link schickst du einfach in den Chat, Claude schaut ihn an und legt ihn ab; Befehle `/trendrunde` und `/signalrunde`; das Command Center als lokale Übersicht |
| Video | Agent `video-berater` (Werkzeug, Ablauf, Prompt, Kosten, Recht), Schnitt-Agenten, Skills `shortform-schnitt` und `film-pipeline`, Effekte-Galerie |
| Wissen | `/notiz`, `/meeting`, `/takeaways` legen Notizen nach Vorlage an, ein Hook legt passende Notizen vor jede Antwort |
| Lernen | `/fehler-merken` trägt eine Korrektur als Regel ein, damit sie in jeder künftigen Session gilt |

## Voraussetzungen

- Claude Code (Terminal, Desktop-App oder IDE) und ein Claude-Konto
- Git
- Python 3.9 oder neuer (für Hooks und das Command Center)
- Optional: [Obsidian](https://obsidian.md) zum Lesen und Bearbeiten des Vaults
- Nur für den Bereich Video: ffmpeg und ffprobe, das Python-Paket numpy (`pip install numpy`) und für HyperFrames-Renders Node 22 oder neuer. Fehlt ffmpeg, greifen die Skripte auf `pip install imageio-ffmpeg` zurück.
- Windows: Die Hooks suchen `python3`, `python` und `py` in dieser Reihenfolge. Python von python.org mit «Add python.exe to PATH» installieren.
- Optional, je nach Bereich: Connectoren für Google Drive, Gmail, Kalender, und kostenpflichtige Dienste für Video (Higgsfield, ElevenLabs, HyperFrames, vidIQ). Preise stehen beim Anbieter. Ohne sie funktionieren die Bereiche Strategie, Wissen, Social-Media-Planung und Assistenz im Vault.

## Einrichten

1. Den Code für den Kurs auf der Website eingeben und Lara deinen GitHub-Namen schicken. Sie lädt dich in dieses Repo ein. Dann auf GitHub «Use this template» wählen und ein **privates** Repo anlegen. Der Vault enthält später deine Marken und Notizen.
2. Das neue Repo klonen und im Ordner Claude Code starten:

   ```bash
   git clone <URL-deines-Repos> kommunikation
   cd kommunikation
   claude
   ```

3. `/kurs` eingeben für den geführten Kurs, oder `/start` für die schnelle Einrichtung. Beide führen durch Fragen. Jeder Schritt lässt sich überspringen und später fortsetzen. Die Einrichtung dauert etwa 15 Minuten ohne Steckbriefe, danach etwa 20 Minuten pro Marke.
4. Optional öffentliche Skills holen (Namenssuche, Logo-Varianten, Slides, Design-Prüfung):

   ```bash
   ./skills-installieren.sh
   ```

   Das Skript zeigt zuerst, was es von GitHub holt, und fragt nach. Quellen und Lizenzen: `.claude/skills/SOURCES.md`.

## Der Steckbrief einer Marke

`/brandbook <Marke>` stellt 15 Fragen in drei Blöcken: Das Business (Name, Angebot, Zielgruppe, Besonderes, Preise, Buchung), Der Ton (Anrede, oft genutzte Wörter, Verbotswörter, drei Textbeispiele, ein Gegenbeispiel) und Look und Regeln (Farben und Schriften, Fotos, Standardzeilen unter Beiträgen, was die KI nie tun darf). Auf Wunsch liest Claude Website und Profile und füllt vor, was dort belegt ist. Jede vorbefüllte Antwort bekommt eine Quelle und wird von dir geprüft.

Das Ergebnis ist `Marken/<Marke>/Steckbrief.md` und ein Agent `.claude/agents/stil-<marke>.md`. Der wichtigste Teil sind die drei Textbeispiele. In den Steckbrief gehört nur, was auch auf der Website stehen dürfte: keine Passwörter, keine Kundendaten, keine privaten Angaben.

## Command Center (Social Media)

Eine lokale Web-App für Inspo, Redaktionsplan, Trends, Signale, Kompass und Effekte. Die Daten sind Markdown-Dateien unter `command-center/Daten/`, die auch Obsidian anzeigt und in denen die Agenten lesen und schreiben.

```bash
python3 command-center/server.py
```

Der Server nennt die Adresse im Terminal (lokal, im Browser). Unter Windows genügt ein Doppelklick auf `command-center/Starten.bat`. Der Schlüssel `ANTHROPIC_API_KEY` ist nur für den Chat in der App und «Link ablegen» nötig und gehört in eine Umgebungsvariable. Die Beispiel-Einträge der «Beispiel-Bäckerei» dürfen gelöscht werden. Details: `command-center/README.md`.

## Aufbau

```
CLAUDE.md                 Regeln für jede Session, kurz gehalten
.claude/
├── regeln/               ausführliche Regeln, bei Bedarf gelesen (schreibregeln.md, …)
├── agents/               Fach- und Social-Media-Agenten, dazu die Stil-Agenten deiner Marken
├── commands/             Slash-Befehle
├── skills/               eigene Skills, öffentliche kommen per Skript dazu
├── hooks/                Vorlagenschutz, Frontmatter-Prüfung, Wissensabruf, Einrichtungshinweis
└── settings.json         wann welcher Hook läuft
Einstellungen/            ueber-mich.md, dein Profil (liegt ausserhalb von .claude/, damit /start es ohne Rückfrage schreiben kann)
Marken/<Marke>/           Steckbrief und Notizen pro Marke
Arbeit/  Wissen/          Projekte, Aufgaben, Fachwissen, Methoden
Vorlagen/                 Vorlagen für neue Notizen, werden nicht verändert
Kurs/                     die zwölf Schritte des Kurses (`/kurs`)
command-center/           lokale Web-App und ihre Daten
00-Eingang/               Unsortiertes
```

Obsidian: den Ordner als Vault öffnen. Empfohlene Plugins sind Git, Homepage und Notebook Navigator; mitgeliefert ist keines.

## Sicherheit und Datenschutz

- Lege das Repo privat an, solange Marken, Kundennamen oder Notizen darin stehen. Veröffentliche nur eine bereinigte Kopie.
- Keine Passwörter, API-Keys und Tokens in Dateien. Keys kommen über Umgebungsvariablen.
- Hooks führen Python-Skripte aus. Lies `.claude/hooks/` und `.claude/settings.json`, bevor du ein fremdes Setup benutzt, auch dieses.
- Ein Skill ist eine Anweisung an Claude. Lies fremde Skills, bevor du sie einsetzt.
- Schreibzugriffe auf Mail, Kalender und Drive laufen nur nach deinem Okay.

## Nicht enthalten

Marken- oder Kundendaten des Autors. Notion, Drive- und Gmail-Ordnung, Routinen und die persönliche Assistentin gehören zum Schwesterrepo «Claude-Setup für Organisation». Hier liegt alles im Vault.

## Anpassen

Das Setup lernt durch Korrekturen. Sagst du, dass etwas nicht passt, schreibt `/fehler-merken` die Regel an den richtigen Ort: in `CLAUDE.md`, in eine Regeldatei, in den Steckbrief einer Marke oder in einen Agenten. Neue Marke: `/brandbook <Name>`. Neuer Agent oder Skill: erst in `.claude/` suchen, ob es das schon gibt, dann bauen und in `.claude/regeln/vault-struktur.md` eintragen.

## Von Communicated by L

Das Setup stammt aus der täglichen Arbeit von Communicated by L: Kommunikation planen, Trends recherchieren, Posts und Reels in der Stimme der Marke machen. Der Business-Steckbrief, auf dem `/brandbook` aufbaut, ist als PDF und Word-Datei kostenlos auf [communicated-by-l.pages.dev](https://communicated-by-l.pages.dev) erhältlich. Wer das Setup nicht allein einrichten will, findet dort den Gratis-Check und die Angebote für Einrichtung und Begleitung.

## Lizenz

Alle Rechte vorbehalten (`LICENSE`). Das Repo ist privat und wird einzeln per Einladung freigegeben. Nutzen und anpassen für die eigene Arbeit ist erlaubt, Weitergeben, Verkaufen und Nachbauen nicht. Öffentliche Skills, die `skills-installieren.sh` holt, behalten ihre eigene Lizenz.

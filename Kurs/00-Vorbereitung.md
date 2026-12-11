---
titel: Modul 0, Vorbereitung
bereich: Kurs
---
# Modul 0: Vorbereitung von Null

## Erklärung

Das Setup ist ein Ordner auf deinem Rechner (ein Git-Repo), in dem Claude Code arbeitet. Alles, was Claude über dich und deine Marken wissen soll, liegt dort als Textdateien. Nichts davon liegt bei Anbietern ausser dem, was du bewusst über Connectoren verbindest.

## Was du brauchst

1. Ein Claude-Konto mit einem Plan, der Claude Code enthält (Preise und Umfang stehen bei Anthropic).
2. Claude Code auf dem Rechner (Terminal oder Desktop-App). Installationsweg: Anleitung bei Anthropic, Stichwort «Claude Code installieren».
3. Ein GitHub-Konto und Git auf dem Rechner.
4. Optional: Obsidian (kostenlos), um die Notizen schön zu lesen. Der Ordner ist gleichzeitig ein Obsidian-Vault.

## Aufgabe: Repo anlegen

1. Auf GitHub beim Template-Repo «Use this template» wählen, **Private** einstellen, einen Namen vergeben.
2. Im Terminal einen Ordner wählen, in dem deine Projekte liegen sollen (zum Beispiel `~/Projekte`), und klonen:

```bash
git clone <dein-repo-link> kommunikation-setup
cd kommunikation-setup
claude
```

3. Tippe `/kurs`.

## Welche Ordner es gibt und wozu

```
kommunikation-setup/
  CLAUDE.md               Kurzregeln, werden in jeder Session geladen
  .claude/                Regeln, Hooks, Agenten, Befehle, Skills
  Marken/<Marke>/         ein Ordner pro Marke, darin Steckbrief.md
  Arbeit/                 Projekte, Aufgaben, Fachwissen
  Wissen/                 Hintergrundwissen (Social Media, Video, Kommunikation)
  00-Eingang/             alles Unsortierte, Claude sortiert es ein
  Vorlagen/               Grundlage für neue Notizen, wird nicht verändert
  command-center/         lokale Social-Media-App (nur wenn gewählt)
  Kurs/                   dieser Kurs
```

Die Ordner legt das Template an. Neu legst du nur an: `Marken/<Marke>/` (das macht `/brandbook` für dich) und optional einen Ordner `Rohmaterial/` ausserhalb des Repos für Videodateien, weil grosse Dateien nicht ins Repo gehören.

## Kontrollfrage

Wo liegt der Steckbrief einer Marke, und warum liegen Videodateien nicht im Repo?

Antwort: `Marken/<Marke>/Steckbrief.md`; grosse Binärdateien machen das Repo langsam und gehören ausserhalb.

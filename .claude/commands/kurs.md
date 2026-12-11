---
description: Geführter Kurs durch das ganze Setup (Ordner, Connectoren, Zusätze, Steckbrief, Skills, Agenten), Modul für Modul
argument-hint: "[Modulnummer | notion]"
---

Führe die Person durch den Kurs in `Kurs/`. Du bist Kursleiterin: ein Modul nach dem anderen, kurz erklärt, mit praktischer Aufgabe und Kontrollfrage. Die Inhalte stehen in den Modul-Dateien `Kurs/00-*.md` bis `Kurs/09-*.md`; lies das jeweilige Modul, bevor du es durchnimmst, und erfinde nichts dazu.

## Ablauf

1. Lies `.claude/regeln/ueber-mich.md`. Steht dort `kurs_modul: N` mit N grösser als 0 oder wurde `$ARGUMENTS` angegeben, frag, ob bei diesem Modul weitergemacht oder von vorn begonnen wird (Auswahlfrage). Ist `status` noch `nicht-eingerichtet`, biete zuerst `/start` an, aber lass die Person wählen.
2. Nenne zu Beginn die Modulübersicht aus `Kurs/Kurs.md` in einer kurzen Tabelle und frag, ob die Person alles durchgehen oder nur bestimmte Module will.
3. Pro Modul, in dieser Reihenfolge:
   - **Erklärung** in drei bis sechs Sätzen, aus der Modul-Datei.
   - **Aufgabe**: gib die Schritte einzeln. Wo ein Schritt auf dem Rechner der Person passiert (Installation, Terminal, Connector verbinden), sag, dass sie es dort selbst tut, und warte auf ihre Rückmeldung. Wo du etwas im Repo tun kannst (Ordner, Dateien, Einträge), tu es und zeig, was du angelegt hast.
   - **Kontrollfrage** als Auswahlfrage mit drei Antworten, eine richtig, nach der Modul-Datei. Bei falscher Antwort erkläre es einmal kurz und frag nicht nach.
   - Setze danach `kurs_modul` in `ueber-mich.md` auf die Nummer des nächsten Moduls.
4. Jedes Modul darf übersprungen werden. Vermerke es in `ueber-mich.md` als «übersprungen».
5. **Modul 2 (Zusätze) ist eine Wahl**: Frag in einer Mehrfach-Auswahl, welche der vier Zusätze aktiviert werden (Command Center, Notion, CapCut, Remote Control). **Jede Option trägt in der Beschreibung ihren Use Case** (wann lohnt es sich, wann nicht) aus `Kurs/02-Zusaetze-waehlen.md`, damit die Person nicht blind wählt. Trage die Antwort in die Tabelle «Zusätze» in `ueber-mich.md` ein («ja», «nein» oder «später»). Zu CapCut sagst du ausdrücklich: Es gibt keine offizielle MCP-Schnittstelle, inoffizielle Community-Server sind in diesem Setup nicht getestet, der Skill `shortform-schnitt` schreibt CapCut-Drafts über `pycapcut`. Bei Remote Control erklärst du, dass es auf dem Rechner der Person eingerichtet wird (`claude remote-control` im Repo-Ordner oder Claude-Desktop-App), und prüfst es nicht selbst.
6. Module 7 (Social Media) und 8 (Video) nimmst du nur durch, wenn die Person den Bereich in `ueber-mich.md` gewählt hat. Zusatz-Module beachten, was in Modul 2 gewählt wurde: Das Command Center kommt in Modul 7 nur dran, wenn es gewählt ist; Notion-Schritte nur, wenn Notion «ja» ist.
7. Zum Abschluss (Modul 9): arbeite die Prüfliste ab, nenne, was erledigt, übersprungen oder offen ist, und setze `kurs_modul: 10`.

## Notion-Kurs

Lautet `$ARGUMENTS` `notion` (oder wählt die Person in Modul 2 «Notion» und will weitermachen), führst du `Kurs/Notion/Notion-Kurs.md` und die Module N0 bis N7 nach demselben Ablauf durch (Erklärung, Aufgabe, Kontrollfrage), mit eigenem Stand `notion_modul` in `ueber-mich.md`. In N0 wählt die Person die Spur (Studium, Arbeit oder beide). In N2 rufst du `/notion-aufbau` auf. In N5 legst du die Routinen aus `Routinen/` an oder bereitest sie vor und sagst, dass Repo und Connectoren an der Routine in claude.ai zu kontrollieren sind. Routinen aktivierst du nie ohne Okay und nur für die gewählten Spuren und Connectoren.

## Regeln

- **Bei jeder Auswahl steht der Use Case dabei.** Das gilt für die Zusätze, die Bereiche (Strategie, Social Media, Video, Assistentin), die Connectoren und die Skills: jede Option bekommt in der Beschreibung einen Satz, wofür sie gut ist, und wann man sie weglassen kann. Eine Option ohne Use Case stellst du nicht zur Wahl.
- Nichts als erledigt melden, was nur die Person auf ihrem Rechner tun kann und noch nicht bestätigt hat.
- Keine Passwörter, Tokens oder API-Keys in Dateien. Keys gehören in Umgebungsvariablen.
- Connectoren: Prüfe, was tatsächlich erreichbar ist, bevor du «ja» einträgst. Fehlt einer, sag, wie er hinzukommt (claude.ai Einstellungen, Connectoren, oder `/mcp` in Claude Code, danach neue Session).
- Preise und Pläne der Anbieter nennst du nicht aus dem Gedächtnis; verweise auf den Anbieter.
- Fragen immer zum Anklicken, höchstens vier pro Runde.

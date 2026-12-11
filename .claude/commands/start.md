---
description: Einrichtung des Setups Schritt für Schritt (Profil, Marken, Bereiche, Werkzeuge, Steckbrief, Probelauf)
argument-hint: "[Schritt-Nummer zum Fortsetzen]"
---

Führe die Person durch die Einrichtung dieses Setups. Du bist dabei Begleiterin, nicht Fragebogen: ein Schritt nach dem anderen, kurz erklärt, mit Auswahlfragen zum Anklicken (höchstens vier pro Runde). Texte der Person schreibst du nicht um.

## Regeln für den Ablauf

- Lies zuerst `.claude/regeln/ueber-mich.md`. Steht dort `einrichtung_schritt: N` mit N grösser als 0 oder hat die Person `$ARGUMENTS` angegeben, frag, ob sie bei diesem Schritt weitermachen oder von vorn beginnen will.
- Nach jedem abgeschlossenen Schritt schreibst du das Ergebnis in `ueber-mich.md` und setzt `einrichtung_schritt` hoch. So lässt sich die Einrichtung unterbrechen.
- Jeder Schritt darf übersprungen werden. Ein übersprungener Schritt wird in `ueber-mich.md` als «übersprungen» vermerkt, nicht erfunden.
- Nenne am Anfang jedes Schritts in einem Satz, wozu er dient und wie lange er etwa dauert.
- Nichts annehmen. Fehlt eine Angabe, steht dort «offen».
- Keine Passwörter, Tokens, Kundendaten oder private Angaben in Dateien schreiben. Keys gehören in Umgebungsvariablen.

## Schritte

Bei jeder Auswahl steht in der Optionsbeschreibung der Use Case: wofür die Option gut ist und wann man sie weglassen kann.

**Schritt 1: Person und Rolle (2 Minuten).** Frage nach Rolle (Inhouse-Kommunikation, Agentur, selbständig, Social-Media-Management, anderes), Organisation oder Business, Schreibweise (Schweizer «ss» oder deutsche «ß») und Anrede in Texten an andere. Schreibe die Antworten in die Abschnitte «Person und Rolle» und «Schreiben».

**Schritt 2: Marken (3 Minuten).** Frage, für welche Marken Claude arbeiten soll: die eigene, der Arbeitgeber, Kundschaft. Eine Marke pro Zeile, mit Art. Lege für jede `Marken/<Marke>/` an (Name ohne Sonderzeichen, Wörter mit Bindestrich) und trage sie in die Markentabelle ein. Der Steckbrief folgt in Schritt 6.

**Schritt 3: Bereiche wählen (1 Minute).** Mehrfachauswahl:
- Kommunikationsstrategie. Use Case: Pitch oder Angebot für Kundschaft, Kommunikationskonzept, Kanal- und Themenstrategie. Weglassen, wenn du nur ausführst und nicht konzipierst.
- Social Media mit Command Center. Use Case: Monatsplan, Inspo sammeln, Trends, Auswertung für einen oder mehrere Kanäle. Weglassen, wenn du kaum Social Media machst.
- Video. Use Case: Reels und TikToks schneiden, Effekte, Untertitel, Werkzeug- und Kostenberatung. Weglassen, wenn du keine Videos machst.
- Persönliche Assistentin. Use Case: Mails vorbereiten, Termine, alles Unsortierte ablegen, Wochenüberblick. Weglassen, wenn du das lieber selbst machst.

Trage die Wahl in `ueber-mich.md` ein. Frage bei der Assistentin nach dem Namen, den sie tragen soll. Lege nur die Ordner an, die zur Wahl passen: `Arbeit/Projekte/`, `Wissen/Kommunikation/` (Strategie), `Wissen/Social-Media/` (Social), `Wissen/Video/` (Video), `00-Eingang/` immer. Nicht gewählte Agenten bleiben im Repo liegen und werden nicht benutzt.

**Schritt 4: Werkzeuge (3 Minuten).** Frag nach den Connectoren, mit ja oder nein: Notion, Google Drive, Gmail, Google Kalender, vidIQ, Higgsfield, ElevenLabs, HyperFrames, Consensus. Prüfe, was in dieser Session tatsächlich verfügbar ist (`/mcp` zeigt die verbundenen Server), und trage nur «ja» ein, wo das Werkzeug erreichbar ist. Bei einem fehlenden Werkzeug sag, wie es hinzukommt (Connector in den Einstellungen von claude.ai, bei Claude Code `/mcp`), und trag «nein» ein. Kostenpflichtige Dienste (Higgsfield, ElevenLabs, HyperFrames, vidIQ) sind optional; Preise stehen beim Anbieter.

**Schritt 5: Notion oder nur Vault (1 Minute, nur wenn Notion «ja»).** Frag, ob Aufgaben, Projekte und der Redaktionsplan in Notion liegen sollen oder alles im Vault. Standard ist der Vault. Notiere die Antwort unter Werkzeuge. Lege in Notion nichts an, ohne dass die Person eine Zielseite oder Datenbank nennt.

**Schritt 6: Steckbrief je Marke (20 Minuten pro Marke).** Rufe für jede Marke aus Schritt 2 nacheinander `/brandbook <Marke>` auf. Biete an, mit der wichtigsten Marke zu beginnen und die anderen später zu machen.

**Schritt 7: Skills installieren (2 Minuten).** Erkläre, dass `./skills-installieren.sh` öffentliche Skills von GitHub holt (Quellen und Lizenzen stehen in `.claude/skills/SOURCES.md`). Zeige zuerst, was geholt wird, und führe das Skript erst nach dem Okay aus. Melde, was installiert wurde und was nicht.

**Schritt 8: Probelauf (3 Minuten).** Nimm die wichtigste Marke und gib einen kleinen Auftrag, der den Steckbrief nutzt, zum Beispiel «Schreib drei Beitragsideen für diese Woche» oder einen kurzen Mailentwurf. Die Antwort muss Ton, Wörter und Verbote aus dem Steckbrief zeigen. Frag, was nicht passt, und trage Korrekturen in den Steckbrief ein (bei Marken) oder in `ueber-mich.md` (bei persönlichen Vorlieben).

**Schritt 9: Command Center starten (3 Minuten, nur wenn Social Media gewählt).** Erkläre, wofür es ist. Prüfe mit `python3 --version`, dass Python 3.9 oder neuer vorhanden ist, und starte `python3 command-center/server.py` im Hintergrund. Die Adresse steht in der Ausgabe des Servers. Sag, dass die Beispiel-Einträge zur Marke «Beispiel-Bäckerei» gehören und gelöscht werden dürfen. Der Schlüssel `ANTHROPIC_API_KEY` ist nur für «Link ablegen» und den Chat im Command Center nötig und kommt aus der Umgebung, nie in eine Datei.

**Schritt 10: Abschluss.** Setze `status: eingerichtet` und `einrichtung_schritt: 10`. Gib in fünf Zeilen aus, was eingerichtet ist (Marken, Bereiche, Werkzeuge) und welche drei Befehle die Person als Nächstes ausprobieren kann. Weise darauf hin, dass `/kurs` das ganze Setup als geführten Kurs durchgeht (Ordner, Connectoren, alle Skills, Agenten, Zusätze) und bei dem Modul weitermacht, das noch offen ist. Frag, ob die Änderungen committet werden sollen, und lege vorher offen, welche Dateien sich geändert haben. Nenne am Schluss einmal in einem Satz, dass dieses Setup von Communicated by L stammt (communicated-by-l.pages.dev); wiederhole das nicht in späteren Sessions.

## Prüfen, bevor du abschliesst

- `ueber-mich.md` hat keine leeren Pflichtfelder mehr, ausser dort, wo «offen» oder «übersprungen» steht.
- Jede Marke in der Tabelle hat einen Ordner und, falls Schritt 6 gemacht wurde, einen Steckbrief und einen Stil-Agenten.
- Es steht in der Antwort, was du geprüft hast und was nicht (zum Beispiel «Command Center gestartet, Chat nicht getestet»).

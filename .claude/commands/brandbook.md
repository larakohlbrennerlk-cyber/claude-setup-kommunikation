---
description: Steckbrief (Brandbook) einer Marke erstellen oder ergänzen und daraus den Stil-Agenten bauen
argument-hint: "<Marke>"
---

Erstelle oder ergänze den Steckbrief der Marke **$ARGUMENTS** und baue daraus den Stil-Agenten. Der Steckbrief ist die Grundlage dafür, dass Claude schreibt wie die Marke. Der wichtigste Teil sind die Textbeispiele in Frage 10.

Lies zuerst `.claude/regeln/ueber-mich.md` (Schreibweise, Marken-Tabelle, Werkzeuge) und `Vorlagen/Steckbrief.md`. Die 15 Fragen stehen nur in der Vorlage, kopiere sie nicht in diese Datei und ändere ihren Wortlaut nicht.

## Vorbereitung

1. Ohne Argument: frag per Auswahlfrage, für welche Marke aus der Markentabelle. Ist die Marke neu, lege `Marken/<Marke>/` an und trage sie in die Tabelle ein.
2. Gibt es `Marken/<Marke>/Steckbrief.md` schon, lies ihn und biete an, nur offene oder veraltete Fragen durchzugehen. Nichts überschreiben, ohne dass es gesagt wurde.
3. Frag per Auswahlfrage, wie der Steckbrief entstehen soll:
   - **Aus der Website und den Social-Media-Profilen vorbefüllen (Empfehlung).** Die Person nennt Website, Instagram oder TikTok. Du liest die Seiten (Firecrawl oder WebFetch, falls verfügbar) und füllst vor, was dort belegt ist.
   - **Im Gespräch.** Du stellst die Fragen der Reihe nach.
   - **Aus vorhandenen Texten.** Die Person fügt Beiträge, Mails oder ein bestehendes Dokument ein, du leitest daraus ab.

## Ablauf

Arbeite in drei Blöcken und halte nach jedem Block die Antworten fest:

- **Block 1, Das Business (Fragen 1 bis 6).**
- **Block 2, Der Ton (Fragen 7 bis 11).** Frage 7 als Auswahlfrage (Duzen oder Siezen, Hochdeutsch oder Mundart, Länge). Für Frage 10 bittest du um drei selbst geschriebene Texte, die gefallen; bei Vorbefüllung schlägst du drei passende Beiträge der Marke vor und die Person bestätigt oder tauscht sie aus. Für Frage 8 und 9 leitest du Vorschläge aus den Texten ab und lässt sie bestätigen.
- **Block 3, Look und Regeln (Fragen 12 bis 15).** Farben und Schriften nur mit belegten Codes oder Namen; Frage 15 immer ausdrücklich stellen, auch wenn die Person sie überspringen will.

Regeln:

- **Nichts erfinden.** Was nicht belegt oder gesagt ist, steht als «offen». Preise, Öffnungszeiten und Versprechen nie schätzen.
- **Vorbefüllte Antworten kennzeichnen.** Zu jeder Antwort aus einer Quelle kommt unter «Herkunft der Angaben» die Quelle mit Datum, und die Person prüft sie. Unsicher Gelesenes (zum Beispiel aus einem Foto) wird zum Abgleich markiert.
- **Nur Öffentliches.** Keine Passwörter, Kundendaten oder privaten Angaben; Kundinnen und Kunden werden nie mit Namen genannt, wenn sie nicht öffentlich als Referenz stehen. Weist die Person auf so etwas hin, nimm es nicht auf.
- **Logos und Schriften** der Marke legst du nicht neu an. Gib den Dateipfad an oder schreib «Datei fehlt».
- **Fragen zum Anklicken**, wo es Optionen gibt; Texte und Wörter nimmst du im Freitext.

## Schreiben

1. Kopiere `Vorlagen/Steckbrief.md` nach `Marken/<Marke>/Steckbrief.md`, ersetze `{{marke}}` und `{{datum}}`, trage die Antworten ein und setze `status: geprüft`, sobald die Person den ganzen Steckbrief durchgesehen hat, sonst bleibt `entwurf`.
2. Erzeuge den Stil-Agenten: kopiere `Vorlagen/stil-agent.md` nach `.claude/agents/stil-<marke-slug>.md` (Kleinbuchstaben, Bindestriche) und fülle die Platzhalter aus dem Steckbrief. Der HTML-Kommentar am Anfang der Vorlage sagt, welche Frage in welches Feld gehört. Entferne ihn beim Ausfüllen, damit das Frontmatter (`---`) in der ersten Zeile der Datei steht, sonst lädt Claude Code den Agenten nicht. Was im Steckbrief «offen» ist, bleibt im Agenten «offen».
3. Trage in der Markentabelle von `ueber-mich.md` den Pfad zum Steckbrief und den Namen des Agenten ein.

## Optional: Brandbook-Seite

Frag, ob zusätzlich eine visuelle Brandbook-Seite entstehen soll (HTML mit Farben, Schriften, Tonbeispielen, Dos und Don'ts). Wenn ja, nutze die Skills `brand-identity` und `design-taste-frontend`, falls installiert, und schreibe nach `Marken/<Marke>/Brandbook.html`. Die Inhalte kommen ausschliesslich aus dem Steckbrief. Prüfe die Seite im Browser (Screenshot) und sag, was du angesehen hast.

## Video-Kit (wenn die Marke Videos bekommt)

Frag, ob die Marke Videos macht. Wenn ja, lege `Marken/<Marke>/Brand-Kit.md` an, aus dem Steckbrief vorbefüllt, offene Felder als Auswahlfrage nachfragen und nichts erfinden. Aufbau, eine Tabelle «Bereich | Stand»: Farben (mit Codes), Schriften (und verbotene), Logo (Datei, Position, Dauer im Video), Feste Bausteine (Intro, Rahmen, Abspann), Besondere Effekte, Ton (Musik, Geräusche, Lautheit, Voiceover), Sprache und Verbote, Offen. Der Video-Ablauf (`.claude/regeln/video-ablauf.md`) macht seine Vorschläge nach diesem Kit.

## Prüfen, bevor du abgibst

- Alle 15 Fragen stehen im Steckbrief, Wortlaut unverändert, jede mit Antwort oder «offen».
- Frage 10 enthält drei Texte, Frage 15 ist beantwortet.
- Der Stil-Agent hat keine übrig gebliebenen `{{…}}`-Platzhalter, ausser dort, wo bewusst «offen» steht (`grep -n "{{" .claude/agents/stil-<marke>.md`).
- Probelauf: schreibe mit dem Stil-Agenten einen kurzen Beitragsentwurf und frag die Person, ob er klingt wie die Marke. Korrekturen kommen in den Steckbrief.

Melde am Ende die drei Dateipfade (Steckbrief, Stil-Agent, optional Brandbook) und was du geprüft hast.

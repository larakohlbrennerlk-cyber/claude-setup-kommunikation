---
name: pitch-design
description: Pitch-Präsentation als HTML für Kundinnen und Kunden. Feste 16:9-Bühne, Branding in den Farben der Kundin, grosse Wörter, hochzählende Zahlen, klickbare Arbeitsbeispiele und Insights (Video in einer Lichtbox, Links in neuem Tab), Sprechnotizen auf Taste N, alles in eine einzige HTML-Datei eingebettet. Dramaturgie nahbar zuerst (wer ich bin), dann Zahlen und Ziele der Kundin nach der Communicated-by-L-Methode, Lösung, Ideen, Ablauf, Preis. Verwenden, wenn ein Pitch, ein Angebot, eine Offertpräsentation oder eine Vorstellung bei einer Firma gebraucht wird.
---

# Pitch-Design

Eine Präsentation, mit der sich die Person und ein Angebot bei einer Kundin oder einem Kunden vorstellt. Sie läuft im Browser ohne Installation, und die Person klickt live auf Beispiele und Zahlen. Dieses Template enthält keine fertige Vorlage, nur den Aufbau und zwei Hilfsskripte. Die Folien baust du neu, im Stil der Person und in den Farben der Kundin.

## Platzhalter

- `<Kunde>`: Name der Kundin oder des Kunden, im Dateinamen und auf Titel- und Preisfolie.
- Kundenfarben: im CSS als Tokens in `:root` (`--kunde-haupt`, `--kunde-tief`, `--kunde-hell`, `--kunde-akzent`). Werte aus der Website der Kundin, Logo aus der Originaldatei der Website, nie nachgebaut.
- Eigenes Branding (Logo, Schriften, Farben der Person): aus `Marken/<Marke>/Steckbrief.md`.

## Ablauf

1. **Inhalt zuerst.** Ziele, Zielgruppen, Botschaften und Controlling kommen vom Agenten `kommunikationsstrategie` (Communicated-by-L-Methode). Preise stammen aus dem Entscheid der Person, nie geschätzt eingesetzt. Ideen aus einer kurzen Trendrecherche mit Vorbildern und Link.
2. **Projektordner** im Scratchpad: `praesentation/` mit `index.html` (selbst geschrieben), `links.json` und `medien/`. Schriften einmal installieren, etwa `npm install @fontsource/<schrift>`, und per Base64 in die HTML einbetten.
3. **Folien schreiben** nach der Dramaturgie unten. Jede Folie ist ein `<section class="slide">`, die Bühne ist 1920×1080 und wird als Ganzes auf das Fenster skaliert.
4. **Zu einer Datei bündeln:** `python3 scripts/einbetten.py praesentation <Kunde>-Pitch.html` bettet alle Dateien aus `medien/` als data-URI ein. Fehlende Dateien bleiben als Pfad stehen.
5. **Prüfen:** `NODE_PATH=<pfad-zu-node_modules> node scripts/screenshots.js <index.html> <ordner>` macht von jeder Folie einen Screenshot nach Ablauf der Animationen (benötigt `playwright`). Alle Folien als Kachelbild anschauen, Überlappungen und abgeschnittene Wörter korrigieren, Klicks auf Lichtbox und Links testen. Danach `impeccable` zum Polieren, `design-taste-frontend` schon beim Entwurf.
6. **Liefern** als einzelne HTML. In Chat-Vorschauen laufen eingebettete Videos oft nicht, die Datei wird in Chrome oder Edge geöffnet.

## Dramaturgie

Nahbar zuerst, dann die Kundin, dann das Angebot. Eine Idee pro Folie, sprechergeführt, wenig Text. Überschriften sind Substantive aus der Sache (Eure Zahlen, Eure Ziele, Strategie, Danach), keine Phrasen wie «Wo es hakt» oder «Wie wir es lösen». Das Angebot wird für die Kundin aufgebaut: «ich baue es so auf, dass es zu euch passt».

| Teil | Folien |
|---|---|
| Über mich | Titel mit Slogan; Hallo mit Diashow und persönlichem Bezug zum Thema; Was ich kann; Meine Arbeit (klickbare Beispiele); eigene Haltung in einem Satz |
| Die Kundin | Eure Zahlen (aus der Analyse, klickbar, zählen hoch); Aufgefallen (mit einer Frage an die Kundin); Eure Ziele (Ebene 1 der Communicated-by-L-Methode-Modells, formuliert als «stimmt das?», dazu die Zielgruppen nach Wissen, Einstellung, Verhalten) |
| Vorschlag | Lösung in einem Satz; Für wen (Ziele, Kernbotschaft); Strategie-Raster Themen × Kanäle mit Leit- und Zielmedium; kundenspezifische Ideen (je eine Folie); Beispiele mit Vorbild-Links; Look (animierte Handys); erster Monat; Im Paket (wer macht was); Ablauf und Zahlen für die Sitzung |
| Kurzfassung | Rund 12 Folien: Titel, Hallo, Meine Arbeit, Zahlen, Ziele mit Zielgruppen, Setup, Strategie, Ideen, Ein Monat, Preis, Danach. Der Rest steht in einem Anhang hinter einer Trennfolie. |
| Abschluss | Preis (grosse Zahl, Zeilen mit Betrag, Stunden nur, wo die Kundin ihren Ansatz wiedererkennen soll); Los geht's (Wahlfrage plus offene Punkte) |

## Gestaltung

- **Bühne:** 1920×1080, skaliert, leichtes Korn über allen Folien, Wechsel heller, dunkler und farbiger Folien.
- **Schriften:** eine Serif für grosse Wörter und Text, eine Mono für Etiketten und Quellen, optional eine Handschrift für Randnotizen. Die Wahl kommt aus dem Steckbrief der Person.
- **Effekte** (alle in CSS, mit `prefers-reduced-motion`): riesiges Wort wischt vom Rand herein; Handschrift schreibt sich; gezeichnete Ellipse um ein Kernwort; Zahlen mit `data-zahl` zählen hoch; gestaffeltes Einblenden; langsamer Zoom auf Bildern; Diashow mit Überblendung; animierte Handys für den Look.
- **Grosse Wörter** nie oben angeschnitten, Kreise nicht über Text legen; nach jedem Bau per Screenshot prüfen.

## Klickbares

- `links.json` steuert jede Kachel mit `data-link`: `typ: "video"` spielt in der Lichtbox, `typ: "medien"` zeigt mehrere Bilder oder Videos nebeneinander (`pfeil: true` für vorher, nachher), `typ: "link"` öffnet TikTok oder Instagram im neuen Tab. Leere `src` lassen die Kachel kurz wackeln.
- **Lokale Dateien**, die nicht in die HTML sollen (zum Beispiel ein internes Video): Die Kachel öffnet beim ersten Klick eine Dateiauswahl, der Browser speichert die Wahl in IndexedDB, Taste S wählt neu.
- **Tasten:** Pfeile, Leertaste, Wischen; N Sprechnotizen (`data-notiz` pro Folie); F Vollbild; Esc schliesst die Lichtbox. Fortschrittsbalken unten.

## Regeln

- Nichts Internes der eigenen Organisation oder anderer Kunden in die Datei. Fremdes Material nur über die lokale Auswahl und nach Freigabe.
- Private Bilder nur, wenn die Person sie schickt; in der Antwort sagen, dass die Datei sie enthält und nicht weitergegeben werden soll. Private Bilder und fertige Pitch-Dateien nicht ins Repo.
- KI-generierte Beispielbilder auf der Folie als solche kennzeichnen (eine Variante pro Bild).
- Zahlen mit Quelle und Abrufdatum in kleiner Schrift; Annahmen als Frage formulieren («so verstehe ich es, stimmt das?»).
- Texte nüchtern nach `.claude/regeln/schreibregeln.md`. Slogans ohne Versprechen, die nicht stimmen.

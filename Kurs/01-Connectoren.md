---
titel: Modul 1, Connectoren
bereich: Kurs
---
# Modul 1: Connectoren

## Erklärung

Connectoren (MCP-Server) geben Claude Zugriff auf andere Programme. Das Setup läuft ohne jeden Connector, mit dem Vault als Ablage. Jeder Connector erweitert es. Verbunden wird auf zwei Wegen: in claude.ai unter Einstellungen, Connectoren (gilt für alle deine Sessions), oder in Claude Code mit `/mcp`. Ein Server, der nur auf deinem Rechner mit `claude mcp add` eingetragen ist, gilt nicht in Cloud-Sessions. Connectoren werden beim Start einer Session gelesen: nach dem Verbinden eine neue Session öffnen.

## Übersicht

| Connector | Wofür im Setup | Nötig? | Kosten |
|---|---|---|---|
| Notion | Redaktionsplan und Aufgaben statt Vault | optional | je nach Notion-Plan |
| Google Drive, Gmail, Kalender | Dokumente suchen, Mails vorbereiten, Termine (ausgebaut im Schwesterrepo Organisation) | optional | kostenlos mit Google-Konto |
| Consensus | Studien und Forschungsstand für Fachfragen | optional | Konto bei Consensus |
| Firecrawl | Webseiten lesen, Recherche, Steckbrief vorfüllen | empfohlen | nach Verbrauch |
| vidIQ | Social-Beispiele ansehen, Trends, Auswertung | optional, Social | Konto bei vidIQ |
| Higgsfield | Bilder und Clips generieren | optional, Video | Credits |
| ElevenLabs | Stimmen, Geräusche, Musik | optional, Video | Credits |
| HyperFrames | Titel und Grafik als Video rendern | optional, Video | je nach Plan |

Preise und Pläne ändern sich: sie stehen beim Anbieter, nicht hier.

## Wofür du welches Werkzeug brauchst

Alles hier ist optional. Das Setup fragt nach dem Einsatz, nicht nach dem Werkzeug: Du beschreibst, was das Video oder der Text sagen soll, und `video-berater` nennt das günstigste Werkzeug, das reicht. Die Reihenfolge ist immer dieselbe: zuerst Code (kostet nichts pro Clip), dann Generatoren (kosten Credits) nur für das, was Code nicht kann.

**HyperFrames** baut Bewegung aus Code (HTML, CSS, GSAP) und rendert sie als Video.
- Beispiele: Titel und Lower Thirds, Untertitel Wort für Wort, Übergänge, hochzählende Zahlen, Diagramme, eine Zahl, die auf einem Klick aufleuchtet, Zahlenkarten im Erklärvideo.
- Du brauchst es, sobald zu einem Video etwas eingeblendet oder animiert werden soll. Es ist die erste Wahl, weil ein Clip nichts kostet und sich beliebig oft ändern lässt.
- Du brauchst es nicht, wenn du nur gefilmtes Material ohne Einblendungen zusammenfügst.

**Higgsfield** erzeugt Bilder und Videoclips aus einer Beschreibung oder einem Referenzbild.
- Beispiele: ein Produktfoto ohne Shooting, eine fotorealistische Szene, die du nicht filmen kannst (Ort, Wetter, Menschenmenge), eine Figur, die in mehreren Clips gleich aussieht, ein Bild für ein Moodboard oder einen Pitch, ein kurzer B-Roll-Clip als Überbrückung.
- Du brauchst es, wenn Bild oder Clip weder aus Code (Grafik, Text, Bewegung) noch aus deiner Kamera kommen kann.
- Du brauchst es nicht für Grafik, Schrift, Logos, Diagramme oder alles, was du selbst filmen oder fotografieren kannst. Jede Generierung kostet Credits, deshalb eine Variante pro Anlauf. Claude prüft vorher den Kontostand und sagt, was es kostet.

**ElevenLabs** erzeugt und bearbeitet Ton.
- Beispiele: ein Voiceover für ein Erklärvideo aus einem Skript, eine Stimme, die über mehrere Videos gleich bleibt, ein Geräusch zum Wort (Klick, Pop, Glocke), ein kurzes Musikbett, eine Transkription deiner Sprachaufnahme als Grundlage für Untertitel.
- Du brauchst es, wenn du selbst nicht sprechen willst oder kannst oder wenn Ton fehlt.
- Du brauchst es nicht, wenn du selbst sprichst und der Ton aus dem Material kommt.

**vidIQ** sieht sich Reels, TikToks und YouTube-Videos an und zeigt, was gerade überdurchschnittlich läuft.
- Beispiele: ein Reel eines Mitbewerbers zerlegen (Hook, Aufbau, Länge), Outlier in einer Branche finden, ein Trend-Sound suchen, die Zahlen deines eigenen Kanals auswerten.
- Du brauchst es für `trends` und `social-sekretaerin`, also wenn du Social Media planst und Beispiele belegen willst.
- Du brauchst es nicht, wenn du keine Social-Media-Kanäle betreust.

**Firecrawl** liest Webseiten und durchsucht das Web.
- Beispiele: die Website einer Kundin für den Marken-Steckbrief auslesen, Konkurrenz-Auftritte vergleichen, eine Quelle für eine Studie oder Statistik suchen.
- Du brauchst es, wenn Claude Inhalte von Seiten holen soll, die du nicht selbst einfügen willst.

**Consensus** durchsucht wissenschaftliche Studien.
- Beispiele: «Was sagt die Forschung zu Kurzvideos und Aufmerksamkeit?», eine Aussage im Konzept mit einer Studie belegen.
- Du brauchst es bei Fachfragen, die eine Studienlage haben. Für Branchenmeinungen reicht die Websuche.

**Notion** ist der Ort für Aufgaben und den Redaktionsplan, wenn Team oder Kundschaft dort arbeiten.
- Du brauchst es, wenn andere den Plan in Notion erwarten. Arbeitest du allein, reichen Command Center oder Vault.

**CapCut** ist ein Schnittprogramm. Es hat keinen MCP, Claude bereitet einen Draft über `pycapcut` vor.
- Du brauchst es, wenn du selbst in CapCut fertigschneiden willst. Wenn du mit HyperFrames und ffmpeg rendern lässt, brauchst du es nicht.

Kosten und Pläne stehen beim Anbieter.

## Aufgabe

1. Öffne in Claude Code `/mcp` und lies, was verbunden ist.
2. Verbinde, was du nutzen willst, und öffne danach eine neue Session mit `claude`.
3. Sag Claude, welche Connectoren du verbunden hast. Es prüft, ob sie erreichbar sind, und trägt nur Erreichbares als «ja» ein.

## Sicherheit

Keine Passwörter, Tokens oder API-Keys in Dateien des Repos. Keys gehören in Umgebungsvariablen oder in die Connector-Einstellungen. Vor dem ersten Push prüft ein Blick in `git status`, dass nur Gewolltes drin ist.

## Kontrollfrage

Was passiert, wenn du keinen einzigen Connector verbindest? Antwort: Das Setup läuft mit Vault und Webrecherche, es fehlen Notion, Mail, Kalender, Video- und Social-Werkzeuge.

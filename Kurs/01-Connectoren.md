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

## Wann du welches Werkzeug brauchst

Alles hier ist optional. Das Setup fragt nach dem Einsatz, nicht nach dem Werkzeug: Du beschreibst, was das Video oder der Text sagen soll, und `video-berater` nennt das günstigste Werkzeug, das reicht.

| Werkzeug | Du brauchst es, wenn … | Du brauchst es nicht, wenn … |
|---|---|---|
| HyperFrames | Titel, Untertitel, Übergänge, Zahlen oder Grafik als Video entstehen sollen. Erste Wahl, weil es nichts pro Clip kostet. | du nur gefilmtes Material ohne Einblendungen verwendest. |
| Higgsfield | du Bilder oder Clips brauchst, die weder Code noch deine Kamera liefert: eine fotorealistische Szene, Darstellende, ein Produktfoto ohne Shooting. Jede Generierung kostet Credits, deshalb eine Variante pro Anlauf. | du selbst filmst oder fotografierst, oder das Gewünschte eine Grafik ist. |
| ElevenLabs | ein Voiceover, Geräusche, Musik oder eine Transkription gebraucht wird. | du selbst sprichst und der Ton aus dem Material kommt. |
| vidIQ | du Reels und TikToks anderer ansehen, zerlegen und nach Trends durchsuchen willst (`trends`, `social-sekretaerin`). | du keine Trendrecherche machst. |
| Firecrawl | Claude Webseiten lesen soll, etwa für den Steckbrief oder Recherche. | du alle Texte selbst lieferst. |
| Consensus | du Studien und den Forschungsstand zu einer Frage brauchst. | die Frage keine Studienlage hat. |
| Notion | Team oder Kundschaft den Redaktionsplan in Notion erwartet. | der Plan im Command Center oder im Vault bleibt. |
| CapCut | du dort schneidest und einen Draft vorbereiten lassen willst (kein MCP, Weg über `pycapcut`). | du mit HyperFrames und ffmpeg rendern lässt. |

Kosten und Pläne stehen beim Anbieter. Vor einer Generierung prüft Claude den Kontostand.

## Aufgabe

1. Öffne in Claude Code `/mcp` und lies, was verbunden ist.
2. Verbinde, was du nutzen willst, und öffne danach eine neue Session mit `claude`.
3. Sag Claude, welche Connectoren du verbunden hast. Es prüft, ob sie erreichbar sind, und trägt nur Erreichbares als «ja» ein.

## Sicherheit

Keine Passwörter, Tokens oder API-Keys in Dateien des Repos. Keys gehören in Umgebungsvariablen oder in die Connector-Einstellungen. Vor dem ersten Push prüft ein Blick in `git status`, dass nur Gewolltes drin ist.

## Kontrollfrage

Was passiert, wenn du keinen einzigen Connector verbindest? Antwort: Das Setup läuft mit Vault und Webrecherche, es fehlen Notion, Mail, Kalender, Video- und Social-Werkzeuge.

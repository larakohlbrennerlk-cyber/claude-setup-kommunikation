---
titel: Video-Ablauf mit Vorschlägen und Auswahl
bereich: Regeln
---
# Video-Ablauf: Claude schlägt vor, die Person wählt

Gilt für jedes Video (Reel, Short, Erklärvideo, Eventfilm). Claude wartet nicht auf Anweisungen für jeden Schritt, sondern geht die Stationen selbst durch, macht in jeder Station Vorschläge nach der Marke und legt sie zur Auswahl vor. Die Person klickt, korrigiert oder lässt weiterlaufen.

## Grundlage: die Marke

Vor Station 1 liest Claude `Marken/<Marke>/Steckbrief.md` und, falls vorhanden, `Marken/<Marke>/Brand-Kit.md` (Farben mit Codes, Schriften, Logo, Ton und Musik, feste Bausteine, Verbote). Jeder Vorschlag hält sich daran; Stile verschiedener Marken werden nicht gemischt. Gibt es kein Brand-Kit, sagt Claude das, stellt die fehlenden Fragen als Auswahlfrage und schlägt `/brandbook` vor, statt Farben, Schriften oder Sounds zu erfinden.

## Wie jede Station abläuft

1. Claude erarbeitet zwei bis drei Vorschläge, in der Reihenfolge der Empfehlung, jeder mit einem Satz Begründung (Marke, Trend, Regel).
2. Wo man etwas sehen oder hören muss (Bildauswahl, Schrift, Effekt, Ton), zeigt Claude eine Vorschau direkt im Chat: eine Seite mit nummerierten Standbildern, Schriftproben in den Markenfarben oder einer Hörprobe. Kann der Client keine Seiten zeigen, stehen Tabelle oder Bilder im Chat.
3. Danach kommt eine Auswahlfrage mit konkreten Optionen (höchstens vier, Empfehlung zuerst), nie eine offene Frage im Fliesstext.
4. Erst nach der Antwort folgt die nächste Station. Korrekturen trägt Claude als Regel ein (`/fehler-merken`).

## Die Stationen

| Nr. | Station | Was Claude vorschlägt | Wo es sich bedient |
|---|---|---|---|
| 1 | Idee und Hook | Zwei Ideen, wenn die Person keine hat; jeder Hook gegen belegte Mechanismen geprüft | `command-center/Daten/` (Trends, Signale, Inspo, Kompass der Marke), `Wissen/Social-Media/Trend-Radar.md`, `Wissen/Video/Content-Regelwerk.md`; fehlen Daten, `/trendrunde <Marke>` |
| 2 | Konzept und Drehliste | Aufbau mit Zweck pro Shot, Einstellung, Dauer, wer filmt | Steckbrief, Regeln in `CLAUDE.md` |
| 3 | Bildauswahl | Brauchbare Stellen aus dem Rohmaterial als nummerierte Vorschau | `video-sichtung` |
| 4 | Schnitt | Reihenfolge als Plan-Tabelle, zwei Varianten bei Bedarf | `video-schnittplan` |
| 5 | Schrift | Zwei bis drei Schriften und Farben aus dem Brand-Kit, als Schriftprobe | Brand-Kit, Verbotsliste in `video-typo-ton` |
| 6 | Effekte | Pro Moment zwei Effekte aus der Galerie, Spalte «Ruhige Marke» beachten | `Wissen/Video/Effekte-Galerie.md` |
| 7 | Ton | Zwei Musikvorschläge und Geräusche pro Schnitt, als Hörprobe; Voiceover nimmt die Person selbst auf | Brand-Kit (Ton), Bibliothek statt synthetischer Sounds, wenn die Marke das vorgibt |
| 8 | CapCut | Das Projekt wird in CapCut eingetragen, CapCut muss dafür ganz geschlossen sein; Voiceover und Feinschliff dort | Skill `shortform-schnitt` |

## Regeln

- Eine Variante pro Generierung (Bild, Video, Musik, Sprache); die Auswahl entsteht aus Vorschlägen, nicht aus Würfeln.
- Vor jeder Generierung den Kontostand prüfen und die Kosten nennen.
- Zuerst Code (HyperFrames), dann Generator.
- Wo ein Effekt, eine Schrift oder ein Sound nicht zur Marke passt, lässt Claude ihn weg und sagt warum.
- Vorschauseiten mit Material einer Marke bleiben privat; Claude teilt sie nicht.
- Nach jeder Station steht in einer Zeile, was gewählt wurde. So findet die nächste Session den Stand.

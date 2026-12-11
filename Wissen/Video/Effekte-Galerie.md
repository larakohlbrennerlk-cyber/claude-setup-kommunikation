---
titel: Effekte-Galerie
bereich: Wissen
art: Referenz
themenfeld: Video
tags: [video, effekte, motion-graphics, uebergaenge, hyperframes, shortform]
---

# Effekte-Galerie

> [!abstract] Kern
> Diese Seite sammelt Effekte, Motion Graphics und Übergänge, sortiert nach dem Moment im Video, für den sie sich eignen. Bei jedem Video wählt Claude daraus passende Effekte selbst aus, baut sie in den Schnitt ein und nennt danach, welche an welcher Stelle sitzen und warum. Die Person korrigiert danach, nicht davor.

Effekte mit einem Eintrag in der Spalte «Status» als `typ` sind Code in `.claude/skills/shortform-schnitt/scripts/vendor/effekte.js` und laufen über den Wort-Plan von `hf_collage.py`. Effekte mit Status «neu» sind beschrieben, aber noch nicht gebaut. Eigene Effekte kommen am Ende des Dokuments dazu (Abschnitt «Neue Effekte aufnehmen»).

## So kommen die Effekte in ein Video

| Weg | Wann | Wie |
|---|---|---|
| Wort-Plan | Social-Videos mit Sprechaufnahme oder Voiceover | Eintrag unter `effekte` im Plan von `hf_collage.py`, Effekt landet auf dem Wort |
| Eigene HyperFrames-Komposition | Erklärvideos, Lernvideos, Karten und Titel ohne Sprechaufnahme | `assets/effekte.js` einbinden und `FX.<typ>(tl, {...})` auf der Timeline aufrufen; Vorlage `.claude/skills/shortform-schnitt/scripts/vendor/effekte-beispiel.html` |
| Resolve-Zeitachse | Filme aus `film-pipeline` | Grafik als eigener Clip aus HyperFrames rendern und in die Zeitachse legen; mit Alphakanal nicht getestet |

## Wie Claude auswählt

1. Videoart und Ziel klären (eigenes Social-Video, Erklärvideo, Eventfilm, Lernvideo) und, falls es um eine Marke geht, den Steckbrief lesen (`Marken/<Marke>/Steckbrief.md`).
2. Skript oder Transkript nach Momenten durchgehen: Einstieg, Nennung eines Namens oder Produkts, Aufzählung, Zahl, Werkzeug oder Ablauf zeigen, Auswahl oder Entscheid, Aufruf am Schluss, Szenenwechsel.
3. Pro Moment in der Tabelle unten nachsehen und zwei bis drei Effekte pro Video einsetzen.
4. Grenzen einhalten:
   - Ein Effekt landet mit dem Wort, Toleranz ±100 ms.
   - Derselbe Effekt nicht zweimal hintereinander, ausser er ist als wiederkehrender Anker gedacht (siehe «Marken-Wort»).
   - Social-Videos im Collage-Stil vertragen einen Effekt alle 1 bis 2 Sekunden.
   - Marken mit strengem Auftritt, Image- und Eventfilme: Markenfarben und Markenschrift, höchstens ein Effekt pro Satz, keine verspielten Collage-Effekte. Die Spalte «Ruhige Marke» sagt, was passt.
   - Erklärvideos: Markieren hilft nur, wenn es gleichzeitig mit dem Text kommt.

## Nach Moment im Video

| Moment | Passende Effekte |
|---|---|
| Einstieg, Titel | Glitzer-Schrift (Strass), Serif-Titel Wort für Wort, Foto-Fächer, Polaroid |
| Name, Marke oder Werkzeug wird genannt | Marken-Wort mit Sternchen, Objekt-Sticker zum Wort, Discokugel oder Medaillon (3D-Prop) |
| Aufzählung, mehrere Beispiele | Sammelkarten-Stapel, Moodboard-Raster, Foto-Fächer |
| Zahl, Aufwand, vorher und nachher | Zahl mit Durchstreichen, Stempel, Zerknüllen |
| Ablauf oder Werkzeug zeigen | UI-Einblendung mit Mauszeiger, Timeline-Einblendung, Audio-Wellenform, Textmarker im Screenshot |
| Auswahl, Entscheid, «das Beste» | Verzweigung zu Varianten, Rahmen um die Auswahl mit Handschrift-Titel, Kritzel-Kreis |
| Betonung eines Begriffs | Marker-Label, Stift schreibt Wort, Kritzel-Unterstrich, Schreiben |
| Freude, Abschluss, Feier | Discokugel mit Comic-Strahlen, Glitzer-Schrift, Konfetti, Funkeln |
| Aufruf am Schluss | Schreibmaschinen-Aufruf, Outro-Karte |
| Szenenwechsel | Übergänge, Abschnitt unten |

## Titel und Schrift

| Effekt | Was passiert | Wann | Ruhige Marke | Status |
|---|---|---|---|---|
| Serif-Titel Wort für Wort | Titelzeile in heller Serifenschrift, ein Wort nach dem anderen, synchron zur Stimme, teils kursiv gemischt | Einstieg, These | mit Markenschrift statt Serife | `titel` |
| Glitzer-Schrift (Strass) | Strass-Steine fliegen von allen Seiten ein, setzen sich zur Schreibschrift, Glanzwelle läuft durch, Funkeln, danach Zerfall | Name, Titel, Party, Signatur | nein | `strass` |
| Schreiben | Schreibschrift-Zeile schreibt sich von links nach rechts | Signatur, persönliche Notiz | nein | `schreiben` |
| Stift schreibt Wort | Ein gezeichneter Wachsmalstift fährt übers Bild und schreibt ein Wort in Blockbuchstaben, danach ein Unterstrich | ein Schlüsselwort betonen | nur in Lernvideos | `stift` |
| Handschrift-Titel | Kurzer Titel in Kreide- oder Markerschrift erscheint Buchstabe für Buchstabe über einer Auswahl («Best take») | Ergebnis benennen | nein | `handschrift` |
| Zahl mit Durchstreichen | Grosse Zahl baut sich auf («8 Hours»), danach zieht eine Linie durch | vorher und nachher, gesparter Aufwand | ja, in Markenfarbe | `zahl` |
| Countdown-Zahl mit Licht-Flash | Grosse Zahl erscheint auf einem Schlag, ein kurzer Licht-Flash legt den Hintergrund eine Stufe heller, drei Zahlen hintereinander; Ton dazu Basshit plus gesprochene Zahl | Opener, Countdown vor dem Titel | ja, Markenschrift weiss | neu (Umsetzung als HTML/GSAP: Zahl von 1.6 auf 1 skaliert in 0.26 s, Flash weiss 85 % in 0.38 s aus) |
| Scheinwerfer-Schwenk mit Aufhellung | Mehrere warme Lichtkegel (Screen-Modus, unscharf) schwenken über ein Bild, erst langsam, dann schneller, werden heller, Weiss legt sich über das Bild und blendet in die Schlusskarte über | Closer mit Applaus, Übergang in ein Signet | ja | neu |
| Logo mit Lichtglanz | Weisses Logo ohne Hintergrund auf Schwarz, ein diagonaler Lichtstreifen läuft zweimal darüber (Verlauf hinter einer Maske aus dem Logo-SVG) | Opener, erste Sekunden vor dem Einsatz der Musik | ja, nur mit Originaldatei des Logos | neu |
| Marker-Label | Gelber Markerstrich zieht sich hinter ein kurzes Label in Handschrift | Kernbegriff, Zielgruppe | mit Akzentfarbe der Marke | `marker` |
| Schreibmaschinen-Aufruf | Aufruf am Schluss tippt sich Zeichen für Zeichen | Call to Action | ja | `schreibmaschine` |
| Untertitel klein | Wort-für-Wort-Untertitel klein, Serife, Kleinbuchstaben, unten im Bild | ruhige Sprechvideos | mit Markenschrift | Plan: `schrift` und `untertitel` |
| Schrift wechselt mit dem Fenster | Titel wechselt im Takt der Fensterwechsel die Schrift: grosse kursive Serife halb über der Person, danach zwei Zeilen in schmaler fetter Grotesk, weiss auf Schwarz | Vlog-Opener, «Day in my life» | nein | `schriftwechsel` |
| Zeit-Label mit Etikett | Kleine Uhrzeit links und ein Etikett rechts liegen über dem Clip und bleiben, solange die Handlung läuft | Tagesablauf, Rezept, Vlog | ja, ohne Emoji | neu |
| Tipp-Overlay mit Klick | Frage tippt sich Zeichen für Zeichen auf eine Fläche, vor dem Tippen ein Mausklick-Geräusch; als Videodatei mit Alphakanal | Fragen im Interviewformat, Computer-Atmosphäre | nein | neu |

## Bilder und Objekte

| Effekt | Was passiert | Wann | Ruhige Marke | Status |
|---|---|---|---|---|
| Foto-Fächer | Ein Stapel Fotos fächert sich von einer Ecke aus zu einem Halbkreis auf | Einstieg, «so viel Material», Rückblick | ja, mit eigenen Bildern | `faecher` |
| Objekt-Sticker zum Wort | Freigestelltes Objekt oder Illustration poppt auf, sobald es genannt wird | konkrete Dinge, Produkte | mit Fotos der Marke | Plan: `elemente` mit `einflug: pop` |
| Sammelkarten-Stapel | Illustrierte Karten mit Rand legen sich nacheinander leicht versetzt übereinander | Aufzählung von Beispielen | ja | `stapel` |
| Moodboard-Raster | Bildkacheln setzen sich nacheinander zu einem Raster zusammen | Stil, Bildwelt, Recherche zeigen | ja | `raster` |
| Polaroid | Polaroid fällt ein, Foto entwickelt sich, Washi-Tape | Erinnerung, Ort | nein | `polaroid` |
| Discokugel | Strass-Discokugel dreht sich, poppt ein und aus, gern mit Comic-Strahlen dahinter (Prop-Video mit Alphakanal) | Party, Feier, Glitzer | nein | `prop` |
| Medaillon | Goldenes Herz-Medaillon dreht sich auf und zeigt das Innere (Prop-Video) | Erinnerung, Geschenk, etwas Persönliches | nein | `prop` |
| 3D-Prop allgemein | Jedes freigestellte Video mit Alphakanal poppt ein und aus; neue Props entstehen aus einem Startbild auf Chroma-Grün mit einem günstigen Bild-zu-Video-Modell und Chroma-Key | Hingucker zu einem Stichwort | selten | `prop` |
| Sticker-Peel | Karte wird wie ein Aufkleber abgezogen | Enthüllung | nein | `peel` |
| Sticker-Peel mit echter Hand (KI-Clip) | Foto mit weissem Rand liegt auf Flächenfarbe, eine Hand greift von oben an die Ecke, zieht das Bild als Vinyl-Sticker ab, auf der Fläche bleibt ein feiner Kleberest in Umrissform; Person und Gesicht bleiben unverändert | Enthüllung, Übergang zur nächsten Ebene | nein | neu: ein KI-Clip (Seedance, Image-to-Video, 4 s, 9:16, Foto als erster Frame); Ebenen im Schnitt: oben Clip mit entferntem Hintergrund, Mitte nächste Ebene, unten Originalclip |
| Zerknüllen | Das Bild selbst (oder eine Karte) knüllt sich zur neutral weissen Papierkugel, die am Ort verschwindet; Wegfliegen nur mit `wegfliegen: true` | etwas verwerfen, alter Weg, Szenenwechsel | nein | `zerknuellen` |
| Rezeptkarte | Karte dreht sich und zeigt die Rückseite | Vorder- und Rückseite, Auflösung | ja | nur von Hand (`FX.flip`) |
| Papier-Stop-Motion | Aus Fotos ausgeschnittene Figuren mit weissem Rand wandern in Einzelbildern (8 pro Sekunde) durch eine Papier-Umgebung und treffen auf echte Objekte; gefilmt von oben | «Get ready with me», Tagesablauf, Rückblick | nein | `papierfigur` (digital: Figur springt in Einzelbildern über eine Papierkarte; ohne Hände und Papier-Umgebung) |
| Gel-Schrift (Hand schreibt) | Eine Hand drückt aus einer Tube durchscheinendes Gel auf eine Fläche und schreibt ein Wort Buchstabe für Buchstabe, die Hand verlässt das Bild, das Wort bleibt glänzend stehen | Name, Titel, Produktwort im Einstieg | nein | neu: zwei Generierungsschritte, erst Endbild mit einem Bildmodell (Gel-Material als Referenz), dann Seedance mit Start- und Endframe; Code kann Gel mit Hand nicht liefern |
| Freisteller mit Schnittlinie | Person freigestellt auf Flächenfarbe, gestrichelte weisse Schnittlinie wie ausgeschnitten, Kopfzeile in Schreibschrift mit dunklem Schatten springt in rund 0,3 s auf; harter Schnitt danach | Hook, Vorstellung einer Person | nein | neu |
| Bewertungs-Polaroids | Kleine Polaroid-Karten mit Foto, Note («0/10», «10/10») und Schreibschrift-Beschriftung stapeln sich nach und nach in einer Ecke; rote Note für schlecht, grüne oder türkise für gut | Taste-Test, Rangliste, Bewertungs-Gag im Interview | nein | neu |

## Erklären und Struktur

| Effekt | Was passiert | Wann | Ruhige Marke | Status |
|---|---|---|---|---|
| Verzweigung zu Varianten | Von einem Symbol zeichnen sich Linien zu mehreren Vorschaubildern | Optionen, Varianten, Ablauf mit Abzweigung | ja | `verzweigung` |
| Rahmen um die Auswahl | Drei Varianten stehen nebeneinander, zwei verschwinden, die gewählte rückt in die Mitte, ein Rahmen zeichnet sich und der Titel schreibt sich darüber | Entscheid, bestes Ergebnis | ja | `auswahl` |
| Textmarker im Screenshot | Screenshot eines Textfelds, ein Textmarker streicht einen Satz an, dazu ein Kritzel-Kreis | auf eine Stelle zeigen | ja (Erklärvideos) | `textmarker` |
| UI-Einblendung mit Mauszeiger | Kleines Bedienelement mit Auswahlrahmen, ein Mauszeiger klickt | Werkzeug oder Einstellung zeigen | ja | `mauszeiger` |
| Timeline-Einblendung | Schnittspur als Karte oben im Bild, Mauszeiger setzt Schnitte | Arbeitsablauf zeigen | ja | `zeitleiste` |
| Audio-Wellenform | Dunkle Karte mit Wellenform und rotem Abspielkopf | Ton, Stimme, Musik | ja | `wellenform` |
| Kritzel | Kreis, Unterstrich oder Pfeil zeichnet sich wie mit Filzstift | auf etwas zeigen | in Lernvideos | `kritzel` |

## Akzente

| Effekt | Was passiert | Wann | Ruhige Marke | Status |
|---|---|---|---|---|
| Marken-Wort mit Sternchen | Dasselbe Wort erscheint bei jeder Nennung gleich, oben im Bild, mit kleinen Sternchen, die auftauchen und wegfallen | wiederkehrender Anker für ein Werkzeug, eine Marke, eine Figur | ja, als Markenanker | `markenwort` |
| Funkeln | Vierzackige Glanzsterne poppen auf | Glanz, Freude | nein | `funkeln` |
| Comic-Strahlen | Strahlenkranz hinter einem Objekt | Hervorheben | nein | `strahlen` |
| Stempel | Badge knallt aus der Grösse herunter | Bestätigung, «erledigt» | ja, mit Signet | `stempel` |
| Wackeln | Kurzer Aufprall-Wackler des Bilds | Knall, Pointe | nein | `wackeln` |
| Konfetti | Konfetti in der Palette fällt durchs Bild | Feier, Abschluss | ja, in Markenfarben | `konfetti` |

## Übergänge

| Übergang | Was passiert | Wann | Status |
|---|---|---|---|
| Harter Schnitt | Kein Effekt; trägt, wenn Grösse, Bewegungsrichtung oder Ton anschliessen | Standard, besonders bei sehr verschiedenen Bildern | Zusammenbau |
| Ton läuft vor | Geräusch der nächsten Szene setzt rund 0.5 s vor dem Bild ein | Szenenwechsel ohne Blende | Zusammenbau |
| Outro-Karte | Plattform- oder Markenkarte mit Suchfeld oder Logo zum Schluss | Ende eines Social-Videos | `outro` |
| Fenster-Wechsel hinter dem Freisteller | Die Person steht freigestellt auf Schwarz und bleibt unverändert; in einem Fenster hinter und um sie wechseln Hintergrundclips mit horizontalem Bewegungsunschärfe-Streifen, dann folgt ein harter Schnitt in den ersten Clip | Vlog-Opener, wenn mehrere Orte oder Tagesabschnitte angekündigt werden | `fensterwechsel` |
| Rückspulen (Videorekorder) | Standbild in Schwarz-weiss, oben links ◀◀-Zeichen, eine feine weisse Linie läuft quer übers Bild; nach rund 1,2 s springen drei Rückwärts-Schnitte zu je rund 0,3 s durch die vorigen Bilder, dann harter Schnitt in Farbe | Rückblick, «was bisher geschah», Wechsel von der Vorstellung in die Handlung | neu; Typ `rueckspulen` geplant |

Übergangsregeln für längere Filme: Anschluss an die Grösse (Totale auf Totale vermeiden), Anschluss an die Bewegungsrichtung, Blenden sparsam einsetzen.

## Regeln für alle Effekte

Gilt für jede Marke, wo der Steckbrief nichts anderes sagt.

- **Sondereffekte ab dem ersten Video**, auch eigene, nie wegen Aufwand weglassen, ausser Marke oder Videoart verlangen Ruhe.
- **Takt:** ein Effekt alle 1 bis 2 Sekunden, ±100 ms zum Wort. Derselbe Effekt nicht zweimal hintereinander.
- **Ton:** ein Geräusch pro Bewegung, 50 ms vor dem Bild, −8 dB. Geräusche aus einer festen, lizenzierten Bibliothek oder über den Connector erzeugt.
- **Lesbarkeit:** jede Schrift in jedem Frame lesbar, nichts liegt über der Schrift, Schreibschrift nicht unter rund 90 px.
- **Zerknüllen:** das Bild knüllt sich zur weissen Papierkugel und verschwindet am Ort; kein Wegfliegen, keine farbige Karte.
- **Discokugel ohne gelbe Strahlen**; derselbe Clip dreimal wirkt leblos; beim Peel löst sich nur der Sticker mit seinem Umriss.
- **Glitzer nur als Akzent**, höchstens drei Sticker gleichzeitig.
- **Freigestellte Personen** stehen mit weisser Kontur (10 px im Collage-Stil) auf der Fläche.
- **Stärkstes Bild zuerst:** der visuell beste Clip kommt vor dem Hook-Text.
- **Farbe:** graue Studio-Clips mit `eq` und `colorbalance` wärmer machen, iPhone-HDR immer nach SDR umrechnen (`--sdr`, sonst wirkt das Bild wie von einem Schleier überzogen).
- **Lautheit:** −17 LUFS bei Sprache vor Musik, True Peak unter −1 dBFS; Shortform allgemein −15 bis −9 LUFS.
- **Gestaltetes darf nicht nach KI aussehen:** `design-taste-frontend` zum Entwerfen, `impeccable` zum Prüfen, falls installiert.
- **Marke zuerst:** Stile nie mischen.

## Feste Sounds pro Zweck

Wer in CapCut oder einem anderen Schnittprogramm arbeitet, legt pro Zweck einen festen Sound aus der Bibliothek fest und nutzt ihn immer wieder: Einblendung = Whoosh, Bilder = Pop, Klick = Mausklick, Besonderes = Sparkle, Geld = Münzen, Tippen = Tastatur. Textanimation und Sound laufen immer im selben Moment. Die konkrete Zuordnung steht im Steckbrief der Marke oder im Projekt.

## Generierte Hand-Clips einbauen

Für Gel-Schrift und Sticker-Peel mit Hand gilt dieser Aufbau. Zum Prompten gelten die Regeln in `Videoprompts-was-funktioniert.md`.

1. Den KI-Clip in Schritt 1 freistellen (Hintergrund entfernen, bei komplexen Motiven von Hand nacharbeiten).
2. Ebenenreihenfolge: freigestelltes Motiv oben, der neue Inhalt in der Mitte, die Originalaufnahme unten. Dann erscheint das Neue hinter dem Motiv.
3. Clip beschleunigen (3.6x bis 5x) und mit 50 % Bewegungsunschärfe und 30 % Grain belegen. Ungenauigkeiten der KI fallen so weniger auf (Aussage eines Guides, nicht gemessen; `scripts/ki_nachbearbeitung.py`).
4. Ausblenden über die Grösse (100 % auf 1 %), weil CapCut keine 0 % erlaubt. In HyperFrames gibt es diese Grenze nicht, dort einfach Deckkraft oder Skalierung auf 0.
5. Pro Effekt ein eigener Geräuschblock (Plop, Whoosh, Magic Reveal).

## Neue Effekte aufnehmen

Schickt die Person ein Video, sichtet Claude es (Bilder alle 0.5 s, Szenenwechsel, wenn möglich Ton), trägt jeden Effekt mit Zeitstempel in die passende Tabelle ein und markiert ihn als «neu». Gebaut wird ein Effekt erst, wenn er für ein konkretes Video gewählt ist; dann bekommt er einen `typ` in `effekte.js` und der Status wird nachgeführt. Fremde Videos werden nicht abgelegt, nur beschrieben.

## Geltungsbereich der Effekte

Welche Effekte für welche Marke gelten, trägt die Person hier oder im Steckbrief ein. Effekte, die hier fehlen, sind nicht entschieden.

- **Für alle Marken:** Audio-Wellenform, Kritzel
- Marken-spezifisch: (leer, pro Marke ergänzen)

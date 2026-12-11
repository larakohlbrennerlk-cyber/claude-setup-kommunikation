---
name: shortform-schnitt
description: Social-Videos (TikTok, Reels, Shorts) schneiden, in zwei Stilen. Erstens Collage-Stil für eine durchlaufende Sprechaufnahme oder ein Voiceover über Handclips (wenige Schnitte, Untertitel Wort für Wort, Sticker passend zum Inhalt, Sondereffekte wie Strass-Schrift, Peel, Zerknüllen, Stempel, Kritzel, Polaroid, Konfetti, 3D-Props, Geräusch auf das Wort; Render mit HyperFrames oder CapCut-Draft). Zweitens schnelle Beat-Edits mit Schnitten auf den Ton-Einsatz und Textkarten. Verwenden bei jedem Social-Video, wenn Rohclips, eine Sprachaufnahme oder ein Skript vorliegen, wenn Sticker, Effekte oder Titel gebraucht werden oder wenn ein fertiger Schnitt gegen Richtwerte geprüft werden soll. Nicht für Erklär-, Image- und Eventfilme mit KI-Darstellern (dafür film-pipeline) und nicht für reine Motion Graphics (dafür HyperFrames).
---

# Shortform-Schnitt

Rohmaterial rein, geschnittenes Social-Video raus. Der Skill deckt den Teil ab,
den Claude Code deterministisch kann: sichten, Taktraster messen, Schnittplan
bauen, schneiden, messen. Die künstlerischen Entscheide bleiben bei der Person,
aber sie fallen an einem Plan mit Zeitangaben, nicht an einem fertigen Render.

## Zwei Stile

| | Beat-Edit | Collage-Stil |
|---|---|---|
| Grundlage | Musik mit Takt, viele Handclips | durchlaufende Sprechaufnahme oder Voiceover |
| Takt | Ton-Einsätze der Musik (`beatgrid.py`) | das gesprochene Wort (`wortplan.py`) |
| Schnitte | 60 bis 120 pro Minute, Median 0.25 bis 1.0 s | 14 bis 16 harte Schnitte pro Minute, Sprechaufnahme bis 12 s am Stück |
| Text | wenige Einblendungen in einer Schrift | Untertitel Wort für Wort, Titel, Schreibschrift |
| Zutaten | Detailaufnahmen, Whoosh an Kamerabewegungen | Sticker, Props, Sondereffekte, ein Geräusch pro Bewegung |
| Render | ffmpeg (`schnitt.py`) | ffmpeg-Vorschau, HyperFrames-Projekt oder CapCut-Draft |

Merkmale des Collage-Stils: freigestellte Sticker mit weisser Kontur fliegen auf
das gesprochene Wort ein, Bildelemente wie Strass-Schrift, Peel, Zerknüllen,
Polaroid und Stempel setzen Akzente, jede Bewegung hat ein Geräusch 50 ms vor dem
Bild, Sprache liegt vor der Musik. Die Zahlen für den Beat-Edit stammen aus einem
gemessenen Referenzvideo: [REFERENZ.md](REFERENZ.md). Wo unten eine Zahl steht,
steht dort, woher sie kommt.

## Benötigte Dateien

Der Skill enthält nur Skripte, keine Binärdateien. Folgendes muss die Person
selbst beschaffen oder erzeugen:

| Datei | Wofür | Bezug |
|---|---|---|
| `scripts/vendor/gsap.min.js` | Animationsbibliothek der HyperFrames-Effekte | `npm pack gsap` und `dist/gsap.min.js` kopieren; ohne die Datei lädt `hf_collage.py` GSAP 3.14.2 vom CDN (jsdelivr). Lizenz: GSAP Standard License, Bedingungen auf gsap.com prüfen |
| `scripts/vendor/fonts/*.woff2` | Schriften Archivo (800, 900), Instrument Serif, Satisfy, Anton | npm-Pakete `@fontsource/archivo`, `@fontsource/instrument-serif`, `@fontsource/satisfy`, `@fontsource/anton`, Dateien `*-latin-*-normal.woff2`; alle unter SIL Open Font License 1.1, Weitergabe erlaubt |
| `assets/papierkugel-weiss.png` | Papierkugel für den Effekt `zerknuellen` | selbst erzeugen (Bildgenerator, neutral weiss, freigestellt) |
| Sticker-PNGs mit Alphakanal | Elemente im Wort-Plan | `scripts/sticker_bogen.py` (Abschnitt «Sticker pro Video») oder `foto_sticker.py` |
| Props als Sprite oder WebM mit Alpha | Effekt `prop` | selbst erzeugen; Rechte an generierten Inhalten beim Anbieter prüfen |
| Musik und Geräusche | Ton | nur Material mit geklärten Rechten (siehe `Wissen/Video/Content-Regelwerk.md`) |
| Bild- und Videoclips | Rohmaterial | eigene Aufnahmen oder lizenziertes Material |

Die genutzten Programme: `ffmpeg`, `ffprobe`, Python 3 mit `numpy`, optional
`Pillow` und `scipy` (Sticker), `opencv-python-headless` (Gesichter in
`bewerten.py`), Node 22 mit `npx hyperframes` (HyperFrames-Render), Playwright
(`strass_punkte.js`), `pycapcut` (CapCut-Draft).

## Voraussetzungen

`ffmpeg` und `ffprobe` im Pfad, `numpy`. Fehlt ffmpeg, greifen die Skripte auf
`pip install imageio-ffmpeg` zurück. Kein API-Key nötig; alles läuft lokal.
Bilder, Stimmen, Geräusche und Musik entstehen über die Connectoren in Claude,
nie über eigene Skripte mit API-Key.

## Vor dem Schnitt

1. `Wissen/Video/Effekte-Galerie.md` lesen und passende Effekte selbst
   auswählen (Regel in `CLAUDE.md`, Abschnitt Video). In der Antwort steht
   danach, welche Effekte an welcher Stelle sitzen und warum; die Person
   korrigiert danach, nicht davor.
2. Bei einer Marke den Steckbrief lesen (`Marken/<Marke>/Steckbrief.md`):
   Palette, Schriften, Stimme, Regeln für KI-Inhalte. Stile nie mischen.
3. `Wissen/Video/Content-Regelwerk.md` für Rechte und Kennzeichnung.

## Ablauf

Die Reihenfolge ist nicht beliebig. Bild vor Text, Text vor Effekten: jede
Zeitänderung verschiebt alles Spätere.

### 1. Sichten

```bash
python3 scripts/sichten.py raw/ --out sichtung/
```

Schreibt `sichtung/sichtung.json` (Dauer, Auflösung, fps, erkannte Schnitte pro
Clip) und pro Clip einen Kontaktbogen als JPG. Die Kontaktbögen lesen, nicht die
Videos: ein Bogen mit 40 Kacheln zeigt einen Clip in einem Bild.

Ergebnis an die Person: eine Liste der Clips mit einem Satz pro Clip, was drauf
ist und welche Sekunden brauchbar sind. Noch kein Schnitt.

#### Langes Material oder viele Clips

Ist das Material lang oder sind es viele Clips, schlägt Claude vor dem Sichten
ein Werkzeug mit Transkript-Suche und Rohschnitt per Chat vor, als Auswahlfrage;
ein Beispiel ist Selects von Cutback ([tryselects.com](https://tryselects.com/)).
`sichten.py` meldet das am Schluss mit «HINWEIS». Grenzen (Annahme, nicht
gemessen): mehr als 20 Minuten Material gesamt, ein Clip länger als 5 Minuten
oder mehr als 30 Clips.

- **Warum:** Der Kontaktbogen hat höchstens 40 Bilder pro Clip, bei 10 Minuten
  also eines alle 15 Sekunden. Gesprochenes wird beim Sichten nicht
  transkribiert, Takes werden nicht bewertet.
- **Grenze:** Beim Export in ein Schnittprogramm bleiben Effekte, Text und Grafik
  im Werkzeug. Den Collage-Stil macht weiterhin dieses Setup.
- **Daten:** Das Material geht in die Cloud des Anbieters. Nur Material, für das
  die Einwilligung der gefilmten Personen vorliegt, und nur nach Freigabe durch
  die Organisation, wenn es um deren Material geht.
- **Kosten:** siehe Anbieter. Vorher mit dem Tool die Kosten schätzen.

#### Bewerten statt zufällig wählen

Nach dem Sichten läuft `python3 scripts/bewerten.py raw/ --out sichtung/`. Es
misst pro Einstellung Schärfe, Wackeln, Belichtung, Bewegungsbeginn
(`schnittpunkt`), Sprache und Gesicht und schreibt `katalog.md`, `katalog.json`
und ein Bild pro Einstellung nach `sichtung/szenen/`. Der Technik-Wert (0 bis 100)
misst nur Bildqualität. Danach sieht Claude die Szenenbilder an und füllt
`inhalt`, `stimmung`, `einstellung` (Gross, Nah, Halbtotale, Total) und
`richtung` (Bewegung nach links, rechts, oben, unten, zur Kamera). Erst dann wird
gewählt, und zwar vom Skript her: Pro Teil (Hook, Kontext, Inhalt, Call to
Action) mindestens zwei Kandidaten aus dem Katalog nennen und die Wahl mit
Inhalt, Stimmung und Schnittpunkt begründen, nie nach Dateinamen oder
Reihenfolge. Die Schwellen sind Annahmen, an einem Testclip geprüft, nicht an
eigenem Material kalibriert.

**Rhythmus und Übergänge** (Wirkung nicht am eigenen Material belegt):
- Rhythmus folgt der Energie, nicht jedem Beat: schnelle Schnitte bei dichter
  Sprache oder lauter Musik, längere Einstellungen in ruhigen Stellen. Nicht
  mehr als vier Schnitte hintereinander auf denselben Beat, dann bewusst eine
  Auslassung.
- Standardübergang ist der harte Schnitt auf den Bewegungsbeginn (`schnittpunkt`),
  mit derselben Handlung oder Bewegungsrichtung im nächsten Bild.
- Der Ton läuft über den Schnitt: J-Cut (Ton der nächsten Einstellung vor dem
  Bild) oder L-Cut (Ton der alten Einstellung läuft weiter).
- Match-Cut nur bei ähnlicher Bildposition oder Bewegungsrichtung der beiden
  Einstellungen; sonst harter Schnitt.
- Nach dem Rohschnitt Kontaktbogen ansehen und in dieser Reihenfolge prüfen:
  trägt der Schnitt das Gefühl, die Geschichte, den Rhythmus, die Blickführung
  (Murch, Reihenfolge der Gewichte).

### 2. Taktraster messen (Beat-Edit)

```bash
python3 scripts/beatgrid.py musik.mp3 --out beatgrid.json
```

Gibt BPM, Beat, Halbbeat, Phase und alle Ton-Einsätze aus, getrennt nach
`whoosh` (hochfrequent, Kamerabewegung), `impact` (tief) und `beat`.

Die BPM-Schätzung ist bei Musik ohne durchgehende Bassdrum unsicher. Wenn die
Zahl nicht zum Gehör passt, mit `--bpm 126` vorgeben. Halbe und doppelte Werte
sind der häufigste Fehler: 94.5 und 189 beschreiben dasselbe Stück.

### 3. Schnittplan schreiben (Beat-Edit)

Der Plan ist eine JSON-Datei, kein Render. Er geht vor dem Schneiden an die
Person. Aufbau siehe Kopf von `scripts/schnitt.py`.

Richtwerte aus der Referenz:

| | Referenz | Zielbereich |
|---|---|---|
| Median Cliplänge | 0.40 s | 0.25 bis 1.0 s |
| Anteil Einstellungen unter 1 s | 84 % | über 60 % |
| Schnitte pro Minute | 84 | 60 bis 120 |
| Abstand Schnitt zum Ton-Einsatz | 130 ms Median | unter 150 ms |

Dazu die Regeln, die sich aus der Referenz ablesen lassen:

- **Nicht durchgehend schnell.** Drei lange Einstellungen (3.1 s, 4.3 s, 4.0 s)
  tragen Anfang, Aussage und Schluss; dazwischen laufen Serien von sechs bis
  zehn Schnitten à 0.13 bis 0.40 s. Ein Film aus lauter 0.4-Sekündern ermüdet.
- **Auf das Ereignis schneiden, nicht auf das Metrum.** Nur 40 % der Schnitte
  liegen innerhalb 60 ms am Halbbeat-Raster, aber 74 % innerhalb 200 ms an einem
  hörbaren Ton-Einsatz. Das Raster ist die Ausgangslage, die Onset-Liste ist der
  Massstab.
- **Detailaufnahme zwischen zwei Selbstaufnahmen.** Schuhe, Hantel, Kappe,
  Lampe. Sie kosten nichts und verhindern Sprünge im Anschluss.
- **Fremdclips als Pointe**, 0.3 bis 0.7 s, direkt hinter der Aussage, auf die
  sie antworten. Länger wird es zum eigenen Gag. Rechte an fremdem Material
  zuerst klären (`Wissen/Video/Content-Regelwerk.md`).
- Alle Schnitte hart. Keine Blenden.

### 4. Schneiden (Beat-Edit)

```bash
python3 scripts/schnitt.py schnittplan.json --out vorschau.mp4 --vorschau
```

`--vorschau` rechnet in zwei Dritteln der Zielhöhe mit `-crf 26`. Zum Prüfen
immer die Vorschau, der Final-Render erst zum Schluss.

Das Skript rastet jede Clipgrenze auf das Halbbeat-Raster aus `beatgrid.json`
und meldet jede Verschiebung über 60 ms. Verschiebungen über 150 ms sind ein
Zeichen, dass die geplante Länge nicht zum Raster passt: dann die Länge ändern,
nicht das Raster.

### 5. Text

**Jede Schrift muss in jedem Frame gut lesbar sein.** Das gilt für Untertitel,
Einblendungen und Schreibschrift: genug Kontrast zum Bild dahinter (Kontur,
Schatten oder Fläche, wo der Hintergrund hell oder unruhig ist), nichts liegt
über der Schrift (Sticker, Bogen, Props), keine Schreibschrift unter rund
90 px, und sie steht lange genug. Beim Prüfen jedes Standbild mit Text
daraufhin anschauen, im fertigen Render, nicht nur in der Vorschau.

Vier Eigenschaften des Referenz-Looks, in aufsteigendem Aufwand:

1. Eine Schrift, Versalien, Weiss, kein Kasten, kein Schatten, zwei Grössen.
   Sieben Einblendungen auf 41 s.
2. Zeilen kommen einzeln, jede auf einen Ton-Einsatz aus `beatgrid.json`.
3. Der Textblock steht über den Bildschnitt hinweg. Er ist eine eigene Spur mit
   eigener Dauer, nicht Teil eines Clips.
4. Der Text liegt hinter der Person. Das braucht eine Freistellmaske pro Frame.

Für 1 bis 3 reicht ffmpeg `drawtext` in einem zweiten Durchgang über den
Rohschnitt. Für 4 gibt es lokal kein Werkzeug in diesem Setup: entweder eine
Segmentierung pro Frame (`rembg`, `u2net`) und Composite über drei Ebenen, oder
der Textblock wird in HyperFrames als HTML-Ebene gebaut. Wenn der Aufwand nicht
gerechtfertigt ist, den Text im leeren Bildbereich platzieren statt über der
Person: das ist der ehrliche Kompromiss und sieht besser aus als eine schlechte
Maske.

Verbotene Schriften (aus den Videoproduktions-Regeln): Inter, Roboto, Open Sans,
Lato, Poppins, Outfit, Sora, Fraunces, Playfair Display, Cormorant Garamond,
Syne, Cinzel, Nunito, Source Sans, PT Sans, Arimo. Hat die Marke eigene Schriften
im Steckbrief, gelten diese.

### 6. Ton

- Effekte setzen **0.5 s vor dem Bildschnitt** ein, den sie begründen. Im Plan
  also `"bei": Schnittzeit - 0.5`.
- Jeder Effekt bekommt 0.10 s Ein- und Ausblendung, sonst knackt es. Das macht
  `schnitt.py` automatisch.
- Ducking auf 60 %, solange gesprochen wird.
- Effekte über den ElevenLabs-Connector erzeugen (`node_type: sfx`) oder aus
  einer lizenzierten Bibliothek nehmen, nie über ein eigenes Skript mit API-Key.
- Die Referenz hat 16 Whoosh-Einsätze auf 41 s, also rund einen alle 2.5 s, und
  nur an Kamerabewegungen.

### 7. Prüfen

```bash
python3 scripts/pruefen.py vorschau.mp4 --beatgrid beatgrid.json
```

Misst Einstellungen, Cliplängen, Abstand zu den Ton-Einsätzen, Rasterabstand,
LUFS und True Peak und markiert jede Kennzahl mit `ok` oder `!`. Das ersetzt das
Anschauen nicht, aber es fängt die Fehler ab, die beim Anschauen übersehen
werden.

Zielwerte stehen in `scripts/pruefen.py` unter `ZIEL` und sind am Referenzvideo
kalibriert. True Peak muss unter −1 dBFS bleiben; die Referenz liegt bei
+2.0 dBFS und ist damit übersteuert.

## Interview und O-Ton schneiden

Gilt für alle Aufnahmen mit Sprechenden, auch wenn die Clips unterschiedlich laut
oder unterschiedlich gerahmt sind. Lautstärke und Augenhöhe werden beim Schneiden
**angepasst, nicht als Auswahlkriterium genommen**: gutes Material fällt nicht
heraus, weil der Ton leise oder der Bildausschnitt anders ist.

- **Lautstärke:** Jedes Tonstück wird einzeln gemessen und auf −16 LUFS
  angehoben oder gesenkt (ffmpeg `loudnorm`), danach kommt ein Limiter (−1 dBFS).
  Der Schnitt klingt dann von Stück zu Stück gleich laut. Hochpass bei 90 Hz
  gegen Wind.
- **Augenhöhe:** Bei jeder Einstellung mit der Hauptperson wird der Ausschnitt so
  gesetzt, dass ihre Augen bei rund 36 % der Bildhöhe liegen und das Gesicht
  etwa 22 % der Bildhöhe misst; bei Aussagen und am Schluss näher (26 bis 30 %).
  So liegen Schnitte von Einstellung zu Einstellung auf derselben Augenlinie.
  Nur bei der Hauptperson, nie bei Passanten. Der Schluss wird nicht lauter
  gemacht, sondern näher gerahmt. Mindestzoom 1.12, damit die Augenlinie
  überhaupt verschoben werden kann. Gesichtserkennung mit OpenCV (Haar-Kaskade
  in Version 4.10; Version 5 hat sie nicht); wo die Erkennung versagt, wird der
  Gesichtsbereich von Hand angegeben. Es zählen die besten Gesichtsmomente
  (lächelnd, offen, frontal; skeptische oder angeschnittene Gesichter raus).
- **Belichtung und Farbe:** Alle Einstellungen haben am Ende dieselbe Helligkeit
  und denselben Farbeindruck, eher etwas dunkler gezogen. Umsetzung pro Clip:
  halber Weissabgleich (Gray-World, gedeckelt), leichte Wärme, Gamma auf
  Ziel-Luma 0,42, Kontrast 1,08, Sättigung 1,08. Eine Einstellung, die danach
  noch heraussticht, wird von Hand nachgezogen.
- **Zweite Stimme:** Die Stimme der Fragenden fliegt raus, ausser die Frage wird
  für die Geschichte gebraucht. Dann bleibt sie hörbar oder steht als Textkarte.
  Die Stimme der Hauptperson über Bildern ohne sie (Hörmontage) ist möglich;
  geschnitten wird an den Satzgrenzen, Pausen kommen raus.
- **Passanten:** Fremde Gesichter bleiben nicht frontal im Bild. Einstellungen
  mit erkennbaren Passanten wegschneiden oder durch Einstellungen von hinten
  oder ohne Personen ersetzen.
- **Grenze der Stimmentrennung:** Die Trennung nach Lautstärke funktioniert nur,
  wenn die Hauptperson ein Ansteckmikro trägt und die Fragende weit weg ist
  (im Test 20 dB Abstand). Klingen beide gleich laut, die Zuordnung beim Anhören
  prüfen.

Die Skripte für diesen Teil gehören zu einem persönlichen Projekt und sind nicht
Teil des Setups; die Werte oben lassen sich mit ffmpeg und OpenCV umsetzen.

## Collage-Stil: Wort-Plan statt Taktraster

Für Videos, die auf einer durchlaufenden Sprechaufnahme aufbauen: wenige
Schnitte, Untertitel Wort für Wort, Sticker und Props, die auf das gesprochene
Wort hin einfliegen, ein Geräusch pro Bewegung. Der Takt ist das Wort, nicht die
Musik; `beatgrid.py` wird nicht gebraucht.

1. Wortzeiten holen: ElevenLabs-Connector, Transkription mit Scribe
   (`creative_transcribe_audio`), die `words`-Liste als JSON speichern.
2. Plan in vier Teilen gliedern: Hook, Kontext, Inhalt, Call to Action (der Hook
   in den ersten 3 s). Im Plan
   unter `teile`, jeder Teil beginnt auf einem Wort; `wortplan.py` meldet
   fehlende Teile, falsche Reihenfolge und einen Hook über 3 s und setzt den Teil
   in die Tabelle. Plan schreiben (`wortplan.json`, Aufbau im Kopf von
   `scripts/wortplan.py`): pro Element das Wort, das Asset (PNG mit Alphakanal),
   Einflugrichtung, Standdauer, Geräusch. Zooms ebenso auf ein Wort.
3. Rendern und Tabelle ausgeben:

```bash
python3 scripts/wortplan.py wortplan.json --out vorschau.mp4 --vorschau
```

Das Skript rendert eine Vorschau mit ffmpeg (Untertitel über libass, Sticker
mit Einflug und Ausflug, Zoom-Sprünge, Geräusche 50 ms vor dem Bild mit 0.10 s
Blende, Limiter auf −2 dB) und schreibt daneben `vorschau.plan.md`: die
Tabelle mit Zeit, Wort, Element, Einflug, Dauer und Geräusch. Diese Tabelle
ist das Übergabeformat an CapCut, wenn von Hand geschnitten wird; dort kommen
Bewegungsunschärfe und Freistellung dazu, die ffmpeg nicht kann.

Richtwerte: ein Geräusch alle 0.4 bis 0.5 s, Sticker 0.5 bis 2 s stehen lassen,
Sprechaufnahme bis zu 12 s ohne Schnitt, 14 bis 16 harte Schnitte pro Minute,
Lautheit um −17 LUFS, Sprache vor Musik.

### Sticker pro Video: zum Inhalt erzeugt, nicht aus dem Vorrat gesucht

Zu jedem Video gehören Sticker, die zum gesprochenen Inhalt passen. Eine
Bibliothek mit Stickern der Marke (`Marken/<Marke>/`) ist nur der Grundstock; pro
Video kommt ein eigener Bogen dazu:

1. Aus dem Transkript die 6 bis 12 Wörter wählen, die ein Bild vertragen:
   Zahlen, Gegenstände, Orte, Gefühle als Objekt (Glühbirne, Herz, Kaffee).
   Keine Gesichter, kein Englisch, Text auf dem Sticker nur, wenn es das
   gesprochene Wort selbst ist («12», «Tag 3»).
2. `motive.json` schreiben (Name, Motivbeschreibung auf Englisch, optional
   exakter Text) und den Prompt bauen:

```bash
python3 scripts/sticker_bogen.py prompt motive.json --palette "deep green (#1F4D3A), cream (#F6F0EA), mustard (#D9A441)"
```

   Die Palette kommt aus dem Steckbrief der Marke.
3. Mit dem Prompt im ElevenLabs-Connector generieren (`creative_generate_image`,
   eine Variante, Kosten vorher mit dem Tool schätzen). Die PNG herunterladen.
4. Zuschneiden, dann die Kontrolle anschauen:

```bash
python3 scripts/sticker_bogen.py schneiden bogen.png motive.json --out assets/
```

   Das Skript stellt jede Rasterzelle gegen den flachen Grund frei, entfernt
   den Farbsaum, lässt den Schatten weg (HyperFrames und CapCut setzen ihren
   eigenen) und schreibt `assets/<name>.png` plus `assets/kontrolle.png`.
   Fragmente der Nachbarzelle werden verworfen; prüfen, ob ein Motiv über die
   Zellgrenze gewachsen ist, dann die Zelle mit `--schwelle` oder einem neuen
   Lauf nachbessern.
5. Die Namen in `wortplan.json` unter `elemente` als `asset` eintragen und
   wie gewohnt rendern.

### Kosten pro Video

Vor jeder Generierung (Sticker-Bogen, Geräusch, 3D-Prop, Transkription) mit dem
Werkzeug die Kosten schätzen (siehe Anbieter) und nach dem Video in der Antwort
auflisten, was es gekostet hat, aufgeteilt nach Posten. Die Code-Effekte und der
Render kosten keine Credits. Vorher den Kontostand prüfen.

### Sondereffekte über den Wort-Plan

**Effekte auswählen:** Vor jedem Wort-Plan `Wissen/Video/Effekte-Galerie.md`
lesen, das Skript nach Momenten durchgehen (Einstieg, Name, Aufzählung, Zahl,
Ablauf, Auswahl, Aufruf) und pro Video zwei bis drei passende Effekte
einbauen, mit Wort, Zeitpunkt und einem Satz Begründung in der Antwort. Effekte
mit Status «neu» werden erst gebaut, wenn sie gewählt sind; danach Status und
`typ` in der Galerie nachführen. Sondereffekte gehören ab dem ersten Video dazu;
sie werden nicht weggelassen, weil sie aufwendig sind, ausser die Marke oder die
Videoart verlangt Ruhe.

Die Effekte stecken in `scripts/vendor/effekte.js` (GSAP, deterministisch) und
werden im Wort-Plan unter `effekte` auf ein Wort gesetzt; `hf_collage.py`
baut sie ein und liefert Bibliothek und Schriften mit, sofern die Dateien unter
«Benötigte Dateien» vorhanden sind. Aufbau der Einträge steht im Kopf von
`hf_collage.py`.

| Typ | Effekt |
|---|---|
| `strass` | Strass-Schrift aus fliegenden Steinen |
| `peel` | Karte wird wie ein Aufkleber abgezogen |
| `strahlen`, `funkeln` | Comic-Strahlen, Glanzsterne |
| `prop` | 3D-Prop als Sprite oder Video mit Alphakanal |
| `zerknuellen` | Bild oder Karte knüllt sich zur weissen Papierkugel, die am Ort verschwindet |
| `stempel`, `wackeln` | Badge knallt auf, Bild wackelt |
| `kritzel` | Kreis, Unterstrich, Pfeil zeichnet sich |
| `schreiben` | Schreibschrift schreibt sich |
| `konfetti` | Konfetti in der Palette |
| `polaroid` | Polaroid fällt ein, Foto entwickelt sich, Tape |
| `markenwort` | Wiederkehrendes Wort mit Sternchen bei jeder Nennung |
| `faecher` | Kartenstapel fächert sich zum Halbkreis auf |
| `zahl` | Zahl baut sich auf, Linie streicht sie durch |
| `auswahl` | Varianten, eine wird gewählt, gerahmt und betitelt |
| `titel`, `handschrift`, `stift` | Titel Wort für Wort, Buchstabe für Buchstabe, Wachsmalstift schreibt |
| `marker`, `schreibmaschine` | Markerstrich hinter Label, Text tippt sich mit Cursor |
| `stapel`, `raster`, `verzweigung` | Sammelkarten, Moodboard-Kacheln, Linien zu Varianten |
| `textmarker`, `mauszeiger`, `zeitleiste`, `wellenform` | Erklären: Textstelle anstreichen, Klick, Schnittspur, Ton |
| `outro` | Abschlusskarte mit Wortmarke und Suchfeld |
| `fensterwechsel`, `schriftwechsel`, `papierfigur` | Vlog-Opener mit wechselnden Fenstern, Schriftwechsel, Papier-Stop-Motion |

Die Effekte ab `markenwort` gehen über einen gemeinsamen Zweig in
`hf_collage.py`: alle Optionen landen unverändert bei `FX.<typ>`, `pos` als
Anteil, `breite` ≤ 1 als Anteil der Bildbreite. Sticker können
`"einflug": "pop"` haben. Beispiele im Docstring von `hf_collage.py`. Fallstrick:
`fromTo` rendert seinen Anfangszustand sofort; ein Element, das später sichtbar
werden soll, braucht im `from` `opacity: 0` oder ein `tl.set` zum Startzeitpunkt.

**Zerknüllen:** Standard ist: das Bild der Szene knüllt sich (Karte mit `"bild"`),
die Kugel ist neutral weiss und verschwindet am Ort. Kein Wegfliegen, ausser es
ist gewollt (`"wegfliegen": true`).

Was beim Bauen zu beachten ist:

- HyperFrames rendert per Seek. Dabei laufen keine `onUpdate`-Callbacks, also
  nur Eigenschaften tweenen. Der Peel läuft deshalb über die CSS-Variable `--c`.
- Elemente, die per `fromTo` sichtbar werden, brauchen `opacity: 1` im Ziel,
  sonst meldet `hyperframes lint` einen Fehler und der Render bleibt leer.
- Kein Tween auf `filter` von «none» aus, das ergibt graue Flächen.
- Strass-Punkte für ein neues Wort: `node scripts/strass_punkte.js "wort"`
  (Playwright, Schrift Satisfy aus `vendor/fonts/`). Der Generator ruft das selbst auf.
- Standbilder zum Prüfen mit Playwright: `tl.seek(t)` in einer Funktion ohne
  Rückgabewert aufrufen; gibt `evaluate` die Timeline zurück, hängt Playwright.
- iPhone-Clips sind oft HDR (HLG, `arib-std-b67`). Dann schaltet HyperFrames
  beim Rendern in einen HDR-Modus, der die Ebenen falsch zusammensetzt:
  Szenen bleiben stehen, Hintergründe fehlen, der Peel läuft nicht. Die
  Standbilder von `snapshot` zeigen das nicht. Deshalb immer mit `--sdr`
  rendern und vorher mit `ffprobe … color_transfer` prüfen.
- Videos mit Alphakanal (WebM VP9) verlieren beim Rendern die Transparenz und
  stehen in einem Kasten. Kurze Props deshalb als Sprite-Bild (WebP mit Alpha,
  Raster) einbauen und das Bild per `tl.set` auf `backgroundPosition` weiterschalten.
- Eigene Fotos als Sticker (freigestellt, weisser Rand):
  `python3 scripts/foto_sticker.py foto.jpg sticker.png` (lokal, kein Credit).
- Studio- und Innenaufnahmen vor dem Einbau farblich prüfen. Wirken sie grau
  oder flau, zuerst mit `python3 scripts/grade.py clip.mp4` (dezenter
  Standard-Look, Näherung in ffmpeg, am eigenen Material anschauen;
  `--staerke 1.5` verstärkt), danach nötigenfalls mit `eq` (Kontrast,
  Helligkeit, Sättigung) und `colorbalance` (wärmer) korrigieren und als
  `<clip>-g.mp4` ablegen.
- Zum schnellen Prüfen des ganzen Renders: `render --fps 4 --quality draft`
  (rund 40 s für 40 s Video) und daraus einen Kontaktbogen ziehen.
- Neue 3D-Props: Startbild auf Chroma-Grün, Bild-zu-Video mit einem günstigen
  Modell, dann Chroma-Key mit ffmpeg zu VP9 mit Alphakanal. Vorher die Kosten
  schätzen; Modelle und Regeln in `Wissen/Video/Videoprompts-was-funktioniert.md`.
- Hand-Effekte (Gel-Schrift, Peel mit echter Hand) entstehen als KI-Clip (Start-
  und Endframe); Aufbau in `Wissen/Video/Videoprompts-was-funktioniert.md`,
  Abschnitt «Hand-Effekte». Erst nach Freigabe bauen.
- KI-Clips vor dem Einbau nachbearbeiten: freistellen, beschleunigen, 50 %
  Bewegungsunschärfe und 30 % Grain (Aussage eines Guides, nicht gemessen):
  `python3 scripts/ki_nachbearbeitung.py clip.mp4 --tempo 3.6 --blur 50 --grain 30`
  (Standard ohne Tempo: 50 % und 30 %; Näherungen, an einem Testclip geprüft).

### Motion Graphics und Schnitt automatisch: zwei Ausgaben aus demselben Plan

Derselbe `wortplan.json` kann statt der ffmpeg-Vorschau zwei fertigere Dinge
erzeugen.

**HyperFrames-Projekt** (Motion Graphics, voller Render ohne Schnittprogramm):

```bash
python3 scripts/hf_collage.py wortplan.json --out projekt/
cd projekt && npx hyperframes check && npx hyperframes render --quality draft
```

Erzeugt `index.html` mit GSAP-Timeline: Sprechaufnahme als Basis, Zoom-Sprünge,
Untertitel Wort für Wort, Sticker mit weisser Kontur (gestapelte
`drop-shadow`), Einflug mit Ease-out und einer Geisterkopie mit Richtungs-Blur
als Bewegungsunschärfe, Geräusche als getaktete Audio-Clips. Optional
`"freigestellt"` im Plan: Person mit Alphakanal auf Flächenfarbe; das
Alpha-Video kommt aus `npx hyperframes remove-background aufnahme.mp4 -o person.webm`.
HyperFrames braucht Node 22 und ffmpeg, lädt sich selbst über `npx`
(Version 0.8.174 im Skript festgenagelt).

**CapCut-Projekt** (Draft, den die Person in CapCut öffnet und feinschleift):

```bash
pip install pycapcut pymediainfo imageio
python3 scripts/capcut_export.py wortplan.json --out drafts/ --name "Video 1" \
    --medienpfad "C:\Users\<Name>\Videos\Video 1\medien"
```

Erzeugt `drafts/Video 1/` (draft_content.json, draft_meta_info.json) und
`drafts/Video 1-medien/`. Spuren: Aufnahme mit Zoom-Keyframes, Sticker mit
Position-Keyframes für Ein- und Ausflug, ein Textsegment pro Wort, Geräusche.
Die Medien kommen an den Pfad aus `--medienpfad`, der Draft-Ordner in den
CapCut-Drafts-Ordner (Einstellungen, «Drafts Location»), danach CapCut neu
starten. Dort bleiben: Hintergrund entfernen, Bewegungsunschärfe, Feinschnitt.
Gegen keine CapCut-Version geprüft; pycapcut 0.0.4.

## Arbeitsteilung mit der Person

Aus den Videoproduktions-Best-Practices, sie gelten hier genauso:

- Erst berichten, dann entscheiden lassen, dann ändern. Der Schnittplan geht vor
  dem ersten Render raus.
- Eine Änderung pro Durchgang, mit «Ändere sonst nichts» am Ende.
- Immer mit Zahlen: nicht «der Schnitt kommt zu früh», sondern «Schnitt 14 liegt
  bei 8.0 s, soll bei 8.4 s».
- Zwei bis drei benannte Möglichkeiten mit Konsequenz sind besser als eine
  offene Frage.
- `STAND.md` im Projektordner führen.

## Agenten

Drei Subagenten teilen sich die Arbeit, sie liegen in `.claude/agents/`:

| Agent | Zuständig |
|---|---|
| `video-sichtung` | Rohmaterial durchgehen, Materialkatalog mit brauchbaren Stellen |
| `video-schnittplan` | Taktraster, Schnittplan als JSON, Rohschnitt, Prüflauf |
| `video-typo-ton` | Textkarten, Soundeffekte, Mischung |

Sie laufen nacheinander, nicht parallel: der Schnittplan braucht den Katalog,
Text und Ton brauchen die endgültigen Zeiten.

## Projektordner

```text
projects/<projekt>/
  raw/              Rohmaterial, unverändert
  sichtung/         sichtung.json und Kontaktbögen
  beatgrid.json     Taktraster der Musik
  schnittplan.json  der Plan, die eigentliche Arbeit
  sfx/              Effekte aus ElevenLabs
  renders/          Vorschauen und Final
  STAND.md          Arbeitsstand
```

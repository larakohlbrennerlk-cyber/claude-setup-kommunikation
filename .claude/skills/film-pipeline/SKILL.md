---
name: film-pipeline
description: Fotorealistische Kurzfilme mit KI-Darstellern bauen, von der Shotliste bis zum fertigen MP4 und einer Zeitachse für DaVinci Resolve. Ablauf Voiceover, Figurenblatt, Keyframes, Clips (Kling, Seedance, Veo), Musik, Zusammenbau mit ffmpeg und OpenTimelineIO. Verwenden bei Image- und Erklärfilmen mit erfundenen Personen, bei mehreren Clips mit derselben Figur, bei Videos von 30 Sekunden bis einigen Minuten, oder wenn eine Zeitachse für Resolve gebraucht wird. Nicht für Social-Videos im Collage-Stil oder Beat-Edit (dafür shortform-schnitt) und nicht für reine Motion Graphics (dafür HyperFrames).
---

# Film-Pipeline

Shotliste rein, fertiger Film raus. Claude erzeugt Ton, Bilder und Clips über
die Connectoren und setzt sie mit `scripts/film_timeline.py` zusammen. Das
Ergebnis ist ein abgabefähiges MP4 (1080p, Ton gemischt, KI-Kennzeichnung) und
ein Paket für DaVinci Resolve Studio, in dem Claude lokal Titel, Untertitel und
den Export übernimmt. Das MP4 braucht Resolve nicht.

Hintergrund und Werkzeugwahl: `Wissen/Video/Videoarten-und-Werkzeuge.md`.
Prompt-Regeln: `Wissen/Video/Videoprompts-was-funktioniert.md`.
Rechtliches und Kennzeichnung: `Wissen/Video/Content-Regelwerk.md`.
Grafik, Titel, Motion Graphics und Übergänge: vor dem Zusammenbau
`Wissen/Video/Effekte-Galerie.md` lesen und passende Effekte selbst auswählen;
in ruhigen Image- und Eventfilmen bleiben verspielte Effekte weg.

## Voraussetzungen

`ffmpeg`, `ffprobe`, Python mit `opentimelineio` und `otio-fcp-adapter`:

```bash
pip install opentimelineio otio-fcp-adapter
```

Kein Binärmaterial gehört zum Skill. Die Person liefert oder erzeugt:
Voiceover (MP3), Musik (MP3), Figurenblatt (PNG) und die Clips (MP4). Das Script
nutzt für die Kennzeichnung eine Systemschrift (`SCHRIFT` im Kopf von
`scripts/film_timeline.py`, Standard Liberation Sans unter Linux); auf anderen
Systemen den Pfad anpassen.

## Vor dem ersten Credit

1. Die Kosten mit dem Werkzeug schätzen (siehe Anbieter), Kontostand prüfen,
   Summe der Person nennen.
2. Bei Filmen für eine Marke den Steckbrief lesen (`Marken/<Marke>/Steckbrief.md`),
   insbesondere die Regeln für KI-Inhalte. Ist KI-Darstellern im Steckbrief
   ausgeschlossen, bricht Claude ab und fragt.
3. Echte Personen nie als Referenz verwenden (Abschnitt «Echte Personen»).

## Ablauf

Die Reihenfolge folgt der Regel aus den Best Practices: zuerst der Ton, dann
die Bilder. Jede spätere Zeitänderung verschiebt alles Danach.

### 1. Skript und Voiceover

Skript in Sätzen schreiben, ein Satz pro Bildidee. Voiceover mit ElevenLabs
(`creative_generate_speech`, Modell `eleven_v3`, Stimme aus `creative_list_voices`).
Danach die Pausen messen:

```bash
ffmpeg -i vo.mp3 -af silencedetect=noise=-35dB:d=0.25 -f null - 2>&1 | grep silence_
```

Die Pausen ergeben die Segmente in der Shotliste (`von`/`bis` in Sekunden der
Originaldatei). Jedes Segment bekommt einen `start` auf der Zeitachse, so dass
der Satz auf dem passenden Bild liegt. Lücken ohne Sprache von 3 bis 5 Sekunden
sind erlaubt, die Musik trägt sie. Satzweise gesetztes Voiceover passt besser
zum Bild als ein durchlaufender Block.

### 2. Figurenblatt

Eine Figur, ein Blatt, bevor irgendein Shot entsteht. Bildmodell (z. B.
Higgsfield `nano_banana_2_1`), 16:9, 2K:

> Character reference sheet, photorealistic, neutral light grey studio
> background, full body, three views side by side: front, three-quarter,
> profile. [Figur: Alter, Herkunft, Haare, Gesicht, Kleidung, Accessoire].
> Same person, same outfit in all three views, natural skin texture, no text.

Die Figur bekommt ein festes Accessoire (Tasche, Farbe des Blazers). Daran
erkennt man sie auch in der Totalen.

**Figur speichern:** Ein eigenes Figuren-Feature (z. B. Soul ID, mindestens 20
Fotos einer echten Person) braucht es für erfundene Figuren nicht. Das
Figurenblatt liegt als Bild in der Bibliothek des Generators (ElevenLabs:
`creative_get_available_assets`) und wird in jedem Flow mit
`creative_add_flow_asset_node` als Referenz angeschlossen. Figuren, die nur von
hinten oder mit Helm zu sehen sind, brauchen nur Kleidung und Silhouette.
Jede wiederkehrende Person braucht ein eigenes Blatt; wer nur im Prompt
beschrieben ist, sieht von Shot zu Shot anders aus.

### 3. Keyframes

Pro Shot ein Standbild mit dem Figurenblatt als Referenz (Higgsfield
`generate_image_batch`, `medias: [{role: "image_references", value: <job_id des Blatts>}]`).
Prompt: Einstellungsgrösse, Objektiv, Ort, Handlung, «the woman from the
reference image» plus ihre Merkmale, «no text, no logos». Bildschirme von
Tablets und Handys immer «no readable text».

Regeln gegen den KI-Look:

- **Licht-Block** pro Film einmal festlegen und wörtlich in jeden Keyframe- und
  Clip-Prompt kopieren: eine Quelle, Richtung, Winkel, Hintergrund dunkler als
  die Figur. Das Licht kommt im Clip aus dem Keyframe, nicht aus dem Text.
- **Palette** drei Farben plus ein Akzent, ebenfalls pro Film fest.
- **Bildausschnitt:** Figur füllt etwa die halbe Bildbreite, Leerraum höchstens
  ein Drittel.
- **Haut:** «visible skin pores, fine facial hair, natural skin tone variation».
- Gegenstände immer abgestützt (worauf es liegt, wer es hält).
- Shotliste: Feld `licht` und `palette` auf Filmebene, damit sie nicht pro Shot
  auseinanderlaufen.

**Vor den Clips prüfen:** Keyframes als Kontaktbogen ansehen und von der Person
freigeben lassen; erst danach Clips rechnen. Gesicht, Kleidung und Accessoire
müssen in allen Bildern stimmen. Ein falsches Keyframe neu zu machen kostet
wenig, ein falscher Clip ein Vielfaches.

### 4. Clips

Image-to-Video, 5 Sekunden, ohne Ton, 16:9. Prompt beschreibt nur die
Bewegung und die Kamera, nicht noch einmal das Bild, dazu den Licht-Block.

- **Jede Bewegung mit Folge:** nicht «sie zeigt aufs Tablet», sondern «sie tippt
  aufs Tablet, das Paar beugt sich vor, sie lehnt sich zurück». Konkrete Verben,
  keine «langsam» und «sanft».
- **«Real-time»** in jeden Clip, keine Zeitlupe.
- **Lächeln** nur in Nah- und Halbtotalen und kurz; in Grossaufnahmen wenig Mimik.
- **Echte Abläufe** vorher nachsehen (Begrüssung an der Tür, Unterschrift,
  Handschlag) und die Reihenfolge hinschreiben.
- **Verbotsliste** als ein Block am Schluss, bei Higgsfield im Prompt, bei
  ElevenLabs im Feld `negative_prompt`: «no slow motion, no frame interpolation,
  no floaty movement, no morphing faces, no plastic skin, no beauty smoothing,
  no extra fingers, no deformed hands, no floating objects, no flat even
  lighting, no coloured light without a source, no readable text».
- **Nachbessern:** Symptom benennen, einen Satz ändern, nur diesen Clip neu.
- **Eine Variante pro Generierung** (`generations_count: 1`), höchstens drei
  Anläufe pro Shot; danach Keyframe oder Shotliste ändern statt weiterwürfeln.
  Vor jedem teuren Clip und vor jeder Serie ab fünf Clips die Kostenabfrage, Summe
  an die Person. Regeln und Prompt-Vorlage: `Videoprompts-was-funktioniert.md`,
  Abschnitt «Regeln für Claude».

| Weg | Modell | Wann |
|---|---|---|
| Higgsfield | Kling 3 (`kling3_0`), mode `pro`, sound off, role `start_image` | Standard |
| Higgsfield | Seedance 2.5, Entwurf in 720p, Endfassung in 1080p | Schlüsselshots mit schwieriger Bewegung; nur für zwei bis drei Shots pro Film |
| ElevenLabs | `kling-3-pro`, `generate_audio: false`, 1080p | wenn die Higgsfield-Dateien nicht erreichbar sind |

Preise: siehe Anbieter; vorher mit dem Tool die Kosten schätzen. Beide
Plattformen verkaufen dieselben Modelle, das Bild ist vergleichbar. In drei
Tests (Start, Nebel-Loop, Ski-Cross) hielt Kling mit Seedance mit; Schwäche bei
Kling: mehrere Fahrer nebeneinander bewegen sich zu gleichmässig.

**Dateizugriff aus einer Cloud-Session:** Sperrt der Proxy die Dateiablage von
Higgsfield, holt man die Higgsfield-Bilder mit `creative_attach_reference_file`
in einen ElevenLabs-Flow und erzeugt die Clips dort. Die Netzwerkfreigabe der
Umgebung lässt sich alternativ erweitern (Einstellungen der Umgebung).

Kling liefert 24 fps und 1924×1076. Die Shotliste steht deshalb auf `"fps": 24`;
das Script schneidet auf 1920×1080 zu. Bei Bewegungen aus dem Bild heraus den
Clip kürzer einsetzen (`dauer` in der Shotliste), sonst zeigt die letzte Sekunde
nur noch die leere Szene.

### 5. Musik

ElevenLabs `creative_generate_in_flow`, `node_type: music`, Modell
`eleven_music_v2_5`. Prompt mit Länge, «instrumental only, no vocals»,
Instrumenten, Tempo und dem Moment, an dem sie aufgeht. Pegel in der Shotliste
`-12` dB: so liegt die Sprache rund 14 dB darüber. Rechte an der Musik vorher
klären (`Wissen/Video/Content-Regelwerk.md`): Die Lizenz des Anbieters kann für
Unternehmen bestimmter Grösse oder für Film, TV und Radio eingeschränkt sein.

### 6. Zusammenbauen

```bash
python3 scripts/film_timeline.py bauen shotliste.json --out paket/
python3 scripts/film_timeline.py bauen shotliste.json --out paket/ --basis "/Users/name/Movies/Projekt"
```

Das Paket enthält:

| Datei | Inhalt |
|---|---|
| `vorschau.mp4` | fertiger Film, H.264 1080p, Ton gemischt, Kennzeichnung unten rechts |
| `kontakt.jpg` | pro Shot Anfang, Mitte, Ende |
| `timeline.xml` | Zeitachse FCP7-XML: V1 Clips, A1 Voiceover in Segmenten, A2 Musik, Marker mit Shot-ID und Bewegungsprompt |
| `timeline.otio` | dieselbe Zeitachse als OpenTimelineIO |
| `media/` | Clips, `vo.wav` (Tempo und Pegel eingerechnet), `musik.wav` (gekürzt, ausgeblendet) |

Das Script warnt, wenn das Voiceover über das Ende läuft, weniger als 0.5 s Luft
bleibt, ein Shot kürzer als 1.5 s ist oder ein Clip eine andere Bildrate hat.
`--streng` macht daraus Exit 1.

**Prüfen vor dem Abliefern:** `kontakt.jpg` ansehen (Figur, Hände, Text im Bild,
letzte Sekunde jedes Shots). Die Lautheit gleicht das Script an, wenn die
Shotliste `lautheit` setzt, und meldet den Wert vorher und nachher.

### 7. Resolve Studio

Die Gratisversion von DaVinci Resolve erlaubt seit Version 21.1 keine Skripte
mehr (Stand der Herstellernotizen, September 2026); dort bleibt nur der Import
von Hand: File → Import → Timeline → `timeline.xml`, dann Relink Media auf den
Ordner `media/`.

Mit Studio, wenn Claude Code auf demselben Rechner läuft wie Resolve:

- Resolve: Preferences → System → General → «External scripting using: Local»,
  und File → Setup AI Assistants für den eingebauten MCP-Server (seit 21.1).
- Claude importiert die Zeitachse selbst (`MediaPool.ImportTimelineFromFile`
  mit `sourceClipsPath` auf `media/`), setzt Marker, fügt Fusion-Titel ein
  (`InsertFusionTitleIntoTimeline`), erzeugt Untertitel aus dem Ton
  (`CreateSubtitlesFromAudio`) und rendert mit einem Preset der Person
  (`LoadRenderPreset`, `AddRenderJob`, `StartRendering`).
- Render-Preset und Projektvorlage legt die Person einmal von Hand an und
  exportiert sie. Das Dateiformat ist nicht dokumentiert, also nicht von Grund
  auf schreiben.

Aus einer Cloud-Session gibt es keinen Zugriff auf ein lokales Resolve. Dort
liefert Claude das Paket, und der Rest läuft in einer lokalen Session. Von Hand
bleiben Feinschnitt nach Gefühl und die Abnahme.

## Shotliste

Vorlage: [vorlage-shotliste.json](vorlage-shotliste.json) (erfundenes Beispiel).
Pfade relativ zur Shotliste.

| Feld | Bedeutung |
|---|---|
| `fps`, `format` | Bildrate und Auflösung der Zeitachse; fps an die Clips anpassen |
| `kennzeichnung` | Text unten rechts in der Vorschau und roter Marker am Anfang, z. B. «KI-generiert» |
| `lautheit` | Ziel in LUFS, auf das das MP4 im zweiten Durchgang angeglichen wird: −14 für Social und Web, −23 für Saal und Präsentation; Spitzen auf −1 dBFS begrenzt |
| `figuren` | Name, Pfad zum Figurenblatt, Beschreibung für die Prompts |
| `shots[]` | `id`, `clip`, `von` (Einstieg im Clip), `dauer`, `bild` (Keyframe-Prompt), `bewegung` (Clip-Prompt), `figur`, `modell` |
| `voiceover` | `datei`, `tempo` (1.0 bis 1.1), `pegel_db`, `segmente[]` mit `text`, `von`, `bis`, `start` |
| `musik` | `datei`, `start`, `pegel_db`, `ausblenden` (Sekunden) |

## Längere Filme

Für Filme über einer Minute dieselbe Shotliste, nur länger. Pro Figur ein
Figurenblatt, pro Ort ein Ortsblatt (gleiche Technik, leerer Raum aus drei
Winkeln). Clips bis 15 Sekunden sind möglich, aber 5 Sekunden sind
günstiger, und bei Fehlern ist weniger verloren. Kosten pro Minute vorher mit
dem Tool schätzen; dazu kommen Wiederholungen.

## Echte Personen und Kennzeichnung

- KI-Inhalte werden gekennzeichnet; die Pipeline setzt «KI-generiert» ins Bild
  (`kennzeichnung`). Rechtsgrundlagen und Hinweis auf Prüfung:
  `Wissen/Video/Content-Regelwerk.md`.
- Kolleginnen, Kunden oder andere echte Personen als Avatar nur mit schriftlicher
  Einwilligung (Zweck, Dauer, Widerruf) und über einen Dienst mit eigenem
  Einwilligungsvideo der Person (z. B. HeyGen Digital Twin). Nie ein Foto einer
  echten Person als Referenz in Higgsfield oder ElevenLabs geben.
- Ob Bild- und Tonmaterial von Mitarbeitenden an Dienste im Ausland gehen darf,
  klärt die Organisation vorher.

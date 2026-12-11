---
titel: Modul 8, Video
bereich: Kurs
zusatz: video
---
# Modul 8: Video

Dieses Modul ist nur nötig, wenn du Video gewählt hast (Modul 2).

## Erklärung

Reihenfolge der Werkzeuge: zuerst Code (HyperFrames: Titel, Übergänge, Zahlen, Grafik), dann Generatoren nur für das, was Code nicht liefert: Higgsfield für Bilder und Clips, die du weder zeichnen noch filmen kannst (zum Beispiel ein Produktfoto ohne Shooting oder eine Szene, die du nicht drehen kannst), ElevenLabs für Voiceover, Geräusche und Musik. Was jedes Werkzeug kann, steht in Modul 1. Jede Generierung kostet Credits, deshalb eine Variante pro Generierung und vorher den Kontostand prüfen. Bei jedem Video wählt Claude passende Effekte aus `Wissen/Video/Effekte-Galerie.md` selbst und sagt, wo er welchen eingesetzt hat.

## Ablauf eines Social-Videos

1. `video-berater` fragen: Werkzeug, Modell, Kosten (`/video <Frage>`).
2. Rohmaterial in einen Ordner ausserhalb des Repos legen.
3. `video-sichtung` erstellt den Materialkatalog.
4. `video-schnittplan` baut und rendert den Rohschnitt.
5. `video-typo-ton` legt Text und Ton darüber.
6. Du korrigierst; Korrekturen kommen per `/fehler-merken` in die Regeln.

Der Skill `shortform-schnitt` hält das zusammen. Der Weg zu CapCut: Draft über `pycapcut` (siehe Modul 2), ein MCP-Server dafür ist nicht nötig und nicht offiziell.

## Weitere Skills und Wissen

`film-pipeline` für Kurzfilme mit KI-Darstellern. Wissensnotizen: `Wissen/Video/Videoarten-und-Werkzeuge.md`, `Videoprompts-was-funktioniert.md`, `Content-Regelwerk.md`. Rechte und Kennzeichnung (Musik, Bilder, KI) prüft der Berater mit.

## Aufgabe

Stell dem Berater eine echte Frage zu deinem nächsten Video, zum Beispiel «Welches Werkzeug für ein 20-Sekunden-Reel mit Untertiteln, ohne Generator?».

## Kontrollfrage

Wann kommt ein Generator statt HyperFrames zum Einsatz? Antwort: nur für Fotos, fotorealistische Szenen und Darstellende, die Code nicht liefern kann.

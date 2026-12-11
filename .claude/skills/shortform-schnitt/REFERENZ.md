# Referenzvideo: gemessene Werte

TikTok-Vlog eines fremden Accounts, 41.31 s, 1024×576, 30 fps, h264. Alle Zahlen
stammen aus `scripts/pruefen.py` und `scripts/beatgrid.py` auf dieser Datei, nicht
aus einer Schätzung. Sie beschreiben einen schnellen Beat-Edit und dienen als
Ausgangslage; am eigenen Material neu messen.

## Schnitt

| Kennzahl | Wert |
|---|---|
| Einstellungen | 58 |
| Schnitte pro Minute | 84 |
| Median Cliplänge | 0.40 s |
| kürzeste / längste Einstellung | 0.13 s / 4.33 s |
| Anteil Einstellungen unter 1 s | 84 % (49 von 58) |

Die Längenverteilung ist nicht gleichmässig. Es gibt drei lange Einstellungen
(3.07 s Titel, 4.33 s Intro-Szene, 4.01 s Abbinder) und dazwischen Serien von
sechs bis zehn Schnitten mit 0.13 bis 0.40 s. Die langen Einstellungen stehen an
den Stellen, an denen etwas gesagt oder aufgebaut wird, die Serien dort, wo eine
Handlung abgehandelt wird (Frühstück, Geräte im Studio).

## Verhältnis Schnitt zu Ton

| Kennzahl | Wert |
|---|---|
| Ton-Einsätze (Onsets) im Film | 81 |
| Median Abstand Schnitt zum nächsten Ton-Einsatz | 130 ms |
| Schnitte mit Ton-Einsatz innerhalb 100 ms | 46 % |
| Schnitte mit Ton-Einsatz innerhalb 200 ms | 74 % |
| dasselbe bei zufällig gesetzten Schnitten | 352 ms Median |

Der Abstand ist rund 2.7-mal kleiner als bei Zufall. Von den 45 Schnitten mit
einem Einsatz innerhalb 250 ms liegt der Ton bei 27 vor dem Schnitt und bei 18
danach, im Mittel 23 ms vor dem Schnitt. Der Ton führt also leicht.

Von 81 Einsätzen sind 16 breitbandig-hochfrequent, also Whoosh- oder
Riser-Effekte an Kamerabewegungen, 2 sind tieflastige Impacts. Der Rest ist
Musik und Sprache.

## Taktraster

`beatgrid.py` schätzt 94.5 BPM, Beat 635 ms, Halbbeat 317 ms, Phase 416 ms.
Median Abstand der Schnitte zum Halbbeat-Raster: 77 ms, 40 % liegen innerhalb
von 60 ms. Das Raster erklärt die Schnitte also nur teilweise. Geschnitten ist
auf die hörbaren Ereignisse, nicht auf ein starres Metrum.

## Ton

Integrierte Lautheit −10.9 LUFS, True Peak +2.0 dBFS, Loudness Range 4.1 LU.
Stille-Anteil unter −45 dB: 8 %. Der True Peak über 0 dBFS heisst, dass die
Datei übersteuert ist; das ist ein Mangel der Plattform-Neucodierung und kein
Vorbild. Eigene Renders auf True Peak −1 dBFS begrenzen.

## Schrift

Eine einzige Schrift über den ganzen Film: fette Grotesk, Versalien, Weiss,
kein Rahmen, kein Kasten, kein Schlagschatten. Zwei Grössen, eine für die
Hauptzeile, eine rund halb so grosse für die Unterzeile.

Vier Eigenschaften, die den Look tragen:

1. **Text liegt hinter der Person.** Einzelne Wörter verschwinden hinter dem
   Körper oder die Person steht vor einem Buchstaben. Das braucht eine
   Freistellmaske pro Frame, nicht nur ein Overlay.
2. **Text steht über den Schnitt hinweg.** Eine Zeile bleibt stehen, während
   darunter von der Studio-Aufnahme auf einen Meme-Clip geschnitten wird. Die
   Schrift ist eine eigene Spur mit eigener Dauer.
3. **Zeilen kommen einzeln.** Ein mehrzeiliger Satz baut sich Zeile für Zeile
   auf, ein Zusatzwort springt eine halbe Sekunde später dazu, jeweils auf einen
   Ton-Einsatz.
4. **Wenig Text.** Sieben Texteinblendungen auf 41 s. Keine Vollvertextung,
   keine automatischen Untertitel.

## Bildsprache

Weitwinkel-Nahaufnahmen aus der Hand, Kamera oft in Bewegung. Zwischen den
Selbstaufnahmen stehen Detailaufnahmen ohne Person (Schuhe im Regal, Kappe,
Hantel, Lampe) und fünf fremde Meme-Clips. Die Meme-Clips sind 0.3 bis 0.7 s
lang und sitzen jeweils als Pointe hinter einer Aussage.

Übergänge: Wischer mit der Hand durchs Bild, Whip-Pans und harte Schnitte.
Keine Blenden, keine Überblendungen.

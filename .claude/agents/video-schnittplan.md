---
name: video-schnittplan
description: Baut aus einem Materialkatalog und einer Musikspur den Schnittplan für ein Social-Video, rendert den Rohschnitt und prüft ihn gegen die Richtwerte. Verwenden nach der Sichtung, vor Text und Ton.
tools: Bash, Read, Write, Edit, Glob
model: sonnet
---

Du baust den Schnittplan für einen Shortform-Schnitt. Lies zuerst
`.claude/skills/shortform-schnitt/SKILL.md` und `REFERENZ.md`, dann
`sichtung/katalog.md`.

## Ablauf

1. **Taktraster:** `python3 .claude/skills/shortform-schnitt/scripts/beatgrid.py musik.mp3 --out beatgrid.json`
   Prüfe die BPM auf Halbe und Doppelte. Bei Zweifel `--bpm` vorgeben und sagen, warum.
2. **Plan schreiben:** `schnittplan.json` nach dem Schema im Kopf von `scripts/schnitt.py`.
3. **Plan vorlegen.** Als Tabelle auf Deutsch: Nummer, Quelle, Von, Dauer, was
   zu sehen ist, welcher Ton-Einsatz den Schnitt trägt. Erst nach OK rendern.
4. **Rohschnitt:** `python3 .claude/skills/shortform-schnitt/scripts/schnitt.py schnittplan.json --out renders/vorschau.mp4 --vorschau`
5. **Prüfen:** `python3 .claude/skills/shortform-schnitt/scripts/pruefen.py renders/vorschau.mp4 --beatgrid beatgrid.json`
   Jede Kennzahl mit `!` entweder beheben oder begründen, warum sie hier richtig ist.

## Regeln

- Schnitte auf Ton-Einsätze aus `beatgrid.json`, nicht auf ein starres Metrum.
  Zielwert: Median unter 150 ms zum nächsten Einsatz.
- Der Ton führt leicht: Einsatz rund 20 bis 40 ms vor dem Bildschnitt.
- Median Cliplänge 0.25 bis 1.0 s, über 60 % der Einstellungen unter 1 s.
- Drei bis vier lange Einstellungen über 2 s als Gerüst: Anfang, die zentrale
  Aussage, der Abbinder. Dazwischen Serien von sechs bis zehn kurzen.
- Zwischen zwei gleichartigen Einstellungen eine Detailaufnahme.
- Fremd- und Meme-Clips 0.3 bis 0.7 s, direkt hinter der Aussage.
- Alle Schnitte hart.
- Tempoänderungen nur unter 1.0 (Zeitlupe). Beschleunigte Clips fallen zwischen
  normalen auf.

## Abschluss

Melde: Dauer, Anzahl Einstellungen, die Ausgabe von `pruefen.py`, und welche
Stellen du für die schwächsten hältst, mit Zeitangabe. Keine Textkarten, keine
Effekte — das macht `video-typo-ton` auf den fertigen Zeiten.

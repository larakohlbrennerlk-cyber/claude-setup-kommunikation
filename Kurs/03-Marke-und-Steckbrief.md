---
titel: Modul 3, Marke und Steckbrief
bereich: Kurs
---
# Modul 3: Marke und Steckbrief

## Erklärung

Der Steckbrief ist die Grundlage für alles, was Claude für eine Marke schreibt. Er hat 15 Fragen in drei Blöcken: Dein Business (1 bis 6), Dein Ton (7 bis 11), Dein Look und Deine Regeln (12 bis 15). Aus den Antworten entsteht zusätzlich ein Stil-Agent `stil-<marke>`, den die anderen Agenten benutzen. Die Vorlage stammt aus dem Business-Steckbrief von Communicated by L.

## Aufgabe

1. Tippe `/brandbook <Marke>`. Claude liest Website und Profile, füllt vor, markiert die Quelle und fragt, was fehlt. Erfunden wird nichts.
2. Beantworte Block für Block. Stimmt eine Vorbefüllung nicht, sag es, sie wird überschrieben.
3. Prüfe die Datei `Marken/<Marke>/Steckbrief.md` und den Agenten `.claude/agents/stil-<marke>.md`.
4. Mehrere Marken: für jede wiederholen. Stile bleiben getrennt.

Der Satz, der als Kurzfassung reicht: «Lies den Steckbrief von <Marke> und schreib mir drei Beitragsideen für diese Woche.»

## Kontrollfrage

Welche Zeile im Steckbrief verhindert, dass Claude Dinge schreibt, die die Marke nie sagen würde? Antwort: «Was die KI nie tun darf» (Frage 15) und die Liste der verbotenen Wörter (Frage 9).

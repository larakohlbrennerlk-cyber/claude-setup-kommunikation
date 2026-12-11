---
titel: Modul 5, Skills
bereich: Kurs
---
# Modul 5: Alle Skills

## Erklärung

Ein Skill ist eine Anleitung für Claude zu einer wiederkehrenden Aufgabe. Claude setzt einen passenden Skill von selbst ein und nennt ihn in der Antwort. Es gibt zwei Gruppen: eigene Skills, die im Repo liegen, und öffentliche Skills, die `./skills-installieren.sh` aus den Original-Repos holt (Quellen und Lizenzen: `.claude/skills/SOURCES.md`). Lies einen neuen Skill, bevor du ihn einsetzt: er ist eine Anweisung an Claude.

## Eigene Skills (im Repo)

| Skill | Wann | Beispielauftrag |
|---|---|---|
| medien-takeaways | Video, Reel oder Podcast analysieren | «Analysier das und leg die Takeaways für <Marke> ab: <Link>» |
| pitch-design | Pitch an Kundschaft als HTML | «Bau einen Pitch für <Kundin>, Farben aus ihrem Steckbrief» |
| shortform-schnitt | Social-Videos schneiden (Collage-Stil und zweiter Stil) | «Schneide aus diesem Ordner ein Reel, Voiceover liegt dabei» |
| film-pipeline | Kurzfilm mit KI-Darstellern, 30 Sekunden bis einige Minuten | «Erklärfilm mit einer erfundenen Figur, Shotliste zuerst» |

## Öffentliche Skills (mit dem Skript holen)

| Skill | Wofür | Beispielauftrag |
|---|---|---|
| grill-me, grilling | Idee oder Plan in Runden hinterfragen | «Grill mich zu dieser Kampagnenidee» |
| naming | Namen und Slogans | «Namen für ein Café-Konzept» |
| brand-identity | Brief für die visuelle Identität | «Identitätsbrief für <Marke>» |
| brand | Markenstimme, Assets, Konsistenz | «Prüf diesen Text gegen die Markenstimme» |
| banner-design | Banner für Social, Anzeigen, Web | «Banner 1200x628 für die Aktion» |
| logo-design | Logo-Varianten mit Einfarb- und Umkehrtest | «Fünf Logo-Richtungen für <Marke>» |
| frontend-slides | Präsentation als HTML | «Mach aus diesem Konzept ein Deck» |
| impeccable | Oberflächen prüfen und polieren | «Prüf meine Landingpage» |

Optional, von Hand zu installieren: `design-taste-frontend` für Websites (bringt eigene Prüfskripte und einen Stop-Hook mit; die README vorher lesen).

## Aufgabe

1. `./skills-installieren.sh --liste` zeigt, was geholt würde. Danach `./skills-installieren.sh`.
2. Prüfe `.claude/skills/INSTALLIERT.txt`: Quelle und Commit stehen dort.
3. Gib zu jeder Gruppe einen Beispielauftrag aus der Tabelle und achte darauf, dass Claude den Skill nennt.

## Kontrollfrage

Warum liegen die öffentlichen Skills nicht im Repo? Antwort: Sie gehören anderen, behalten ihre Lizenz und werden aus der Quelle aktuell geholt; Git ignoriert sie.

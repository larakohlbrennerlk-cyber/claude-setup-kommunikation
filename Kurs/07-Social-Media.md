---
titel: Modul 7, Social Media
bereich: Kurs
zusatz: social
---
# Modul 7: Social Media und Command Center

Dieses Modul ist nur nötig, wenn du Social Media gewählt hast (Modul 2).

## Erklärung

Das Team besteht aus `redaktion` (Leitung), `social-sekretaerin` (Ablage), `trends`, `redaktionsplan` und `auswertung`. Alle lesen und schreiben Markdown-Dateien unter `command-center/Daten/` (Inspo, Plan, Trends, Signale, Kompass, Effekte). Das Command Center zeigt dieselben Dateien als Oberfläche. Das Format steht in `Wissen/Social-Media/Datenformat.md`.

## Aufgaben

1. **Kompass füllen.** Sag Claude die Richtung der Marke in zwei Sätzen; die Sekretärin trägt sie als Kompass ein. Nur du änderst die Richtung.
2. **Inspo ablegen.** Schick der Sekretärin einen Reel-Link. Sie legt ihn mit Nachbau-Skizze in Inspo ab.
3. **Trendrunde.** `/trendrunde <Marke>` für die monatliche Runde, `/signalrunde` wöchentlich.
4. **Monatsplan.** Frag `redaktion` nach einem Plan für den nächsten Monat. Sie fragt zuerst nach, recherchiert und liefert eine Empfehlung mit Begründung.
5. **Command Center starten** (nur wenn gewählt): `python3 command-center/server.py`, dann `http://127.0.0.1:8765`. Du siehst Heute, Inspo, Board, Trends, Plan, Effekte.
6. **Auswertung.** Nach dem Posten legst du Zahlen ab (CSV-Export der Plattform oder Screenshot); `auswertung` hält fest, welche Hooks und Formate funktionieren.

## Regeln für Content, die Claude befolgt

Zu jedem Anlass zuerst Recherche. Jeder Hook wird gegen belegte Mechanismen geprüft; pro Video höchstens zwei Hooks mit Begründung. Zu jedem Video-Konzept gehört eine Drehliste mit Zweck, Einstellung, Dauer und wer filmt.

## Kontrollfrage

Wo liegen die Daten, wenn das Command Center nicht läuft? Antwort: als Markdown-Dateien in `command-center/Daten/`; die Agenten arbeiten auch ohne die App damit.

---
description: Notion-System anlegen (Dashboard, Bereichsseiten, Datenbanken) und die Struktur für die Routinen festhalten
argument-hint: "[studium | arbeit | beide]"
---

Baue das Notion-System aus `Kurs/Notion/N2-Notion-aufbauen.md` im Notion-Konto der Person auf und schreibe die Struktur nach `.claude/regeln/notion-struktur.md`.

## Vorher

1. Prüfe, dass der Notion-Connector erreichbar ist (ein kleiner Lesezugriff, zum Beispiel die Suche). Ist er es nicht, sag, wie er verbunden wird (claude.ai, Einstellungen, Connectoren; danach neue Session), und brich ab.
2. Lies `.claude/regeln/notion-struktur.md`. Steht dort `status` nicht auf `nicht-aufgebaut`, ist schon etwas aufgebaut: frag, ob ergänzt, neu aufgebaut oder abgebrochen wird. Lege nie ein zweites Dashboard neben ein bestehendes.
3. Frag als Auswahl mit Use Case je Option: Spur (Studium, Arbeit, beide), ob ein Bereich Privat dazukommt, und in welcher Notion-Seite das Ganze liegen soll (Parent-Seite; sie nennen oder eine neue private Seite anlegen lassen).

## Anlegen

Lege in dieser Reihenfolge an und rufe nach jedem Schritt die Seite oder Datenbank erneut ab, um zu prüfen, dass sie so existiert wie gedacht:

1. Datenbank **Aufgaben** mit den Feldern Aufgabe (Titel), Bereich (Auswahl), Erledigt (Kontrollkästchen), Fällig (Datum), Priorität (Auswahl), Projekt oder Modul (Relation), Sitzung (Relation).
2. Spur Arbeit: Datenbank **Projekte** (Projekt, Bereich, Status mit Aktiv, Wartet, Idee, Erledigt). Spur Studium: Datenbank **Module** (Modul, Semester, Dozierende, Prüfung, Status).
3. Datenbank **Sitzungen** (Sitzung, Datum, Projekt oder Modul, Bereich, Art mit Meeting, Vorlesung, Übung, Recherche, Idee, Referenz, Sonstiges, Teilnehmende, Aufgaben, Verarbeitet) und Relationen zu den anderen.
4. Datenbank **Notizen & Wissen** (Notiz, Art, Bereich, Link zum Vault).
5. Bereichsseiten je Spur und, wenn gewünscht, Privat.
6. **Dashboard** mit einem Callout «Was gerade läuft» (zu Beginn der Text «Noch leer, die Tagesroutine füllt ihn.»), Links zu den Bereichsseiten und je einem Link auf Aufgaben, Sitzungen und den Vault. Ansichten (Filter, Gruppierungen) legst du nur an, wenn der Connector es kann. Sonst nennst du der Person genau die Einstellungen zum Selbermachen: Aufgaben mit Filter «Fällig bis heute» und Erledigt aus, und Aufgaben der nächsten sieben Tage.

Lege nichts an, was die Person nicht gewählt hat. Lösche nichts in Notion.

## Danach

1. Schreibe URLs und collection-IDs in `.claude/regeln/notion-struktur.md`, setze `status: aufgebaut` und `spur`.
2. Frag nach den Namen der Gmail-Labels und Drive-Ordner (Modul N4) und trag sie ein, oder lass sie «offen».
3. Setze in `.claude/regeln/ueber-mich.md` bei Zusätze «Notion» auf «ja» mit der Spur.

## Prüfen

Nenne in der Antwort, was du angelegt und danach erneut abgerufen hast, was der Connector nicht konnte (zum Beispiel Ansichten) und was die Person selbst einstellen muss. Behaupte keine Ansicht, die du nicht gesehen hast.

---
titel: Modul N2, Notion aufbauen
bereich: Kurs
zusatz: notion
---
# N2: Notion aufbauen und das Dashboard

## Erklärung

`/notion-aufbau` legt das System im Notion-Konto an und schreibt die Struktur nach `.claude/regeln/notion-struktur.md`. Die Routinen lesen alle IDs von dort.

## Aufbau

```
Dashboard                    Einstieg, Callout «Was gerade läuft»
├── Bereichsseite Studium    (Spur Studium)
├── Bereichsseite Arbeit     (Spur Arbeit)
└── Bereichsseite Privat     (optional)
Datenbanken
├── Aufgaben        Aufgabe, Bereich, Erledigt, Fällig, Priorität, Projekt oder Modul, Sitzung
├── Projekte        Projekt, Bereich, Status (Aktiv, Wartet, Idee, Erledigt)         (Arbeit)
├── Module          Modul, Semester, Dozierende, Prüfung, Status                       (Studium)
├── Sitzungen       Sitzung, Datum, Projekt oder Modul, Bereich, Art, Teilnehmende, Aufgaben, Verarbeitet
└── Notizen & Wissen   Notiz, Art, Bereich, Link zum Vault
```

## Das Dashboard

Das Dashboard ist die einzige Seite, die du jeden Tag öffnest. Es enthält:

1. Einen Callout **«Was gerade läuft»**: höchstens fünf Zeilen mit dem, was diese Woche zählt. Die Tagesroutine schreibt ihn neu, er zeigt immer den aktuellen Stand.
2. Eine Ansicht der **Aufgaben**, die heute oder überfällig sind, und eine für die nächsten sieben Tage.
3. Links zu den **Bereichsseiten**. Jede Bereichsseite zeigt ihre Projekte oder Module und die offenen Aufgaben.
4. Einen Link zu **Sitzungen** (zuletzt bearbeitet) und zum Vault.

Das Dashboard folgt dem Aufbau des Dashboards der Autorin dieses Setups (Callout, Bereichsseiten, Aufgaben-Ansichten); Inhalte und Namen sind allgemein gehalten.

## Aufgabe

1. `/notion-aufbau` starten. Claude fragt nach Spur, Parent-Seite in Notion und optionalem Bereich Privat.
2. Claude legt Seiten und Datenbanken an, ruft sie danach erneut ab und prüft Felder und Relationen.
3. Öffne das Dashboard in Notion und sieh dir den Aufbau an. Passe Ansichten (Filter, Sortierung) nach Geschmack an; die Felder lässt du stehen, weil die Routinen sie benutzen.

Hinweis: Notion-Connectoren können Seiten und Datenbanken anlegen, Ansichten (Filter, Gruppierungen) aber nur eingeschränkt. Fehlt eine Ansicht, legt Claude sie nicht an und nennt dir die Einstellung zum Selbermachen.

## Kontrollfrage

Wo stehen die IDs der Datenbanken, die die Routinen brauchen? Antwort: `.claude/regeln/notion-struktur.md`.

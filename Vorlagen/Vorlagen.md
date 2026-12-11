---
titel: "Vorlagen"
bereich: System
art: uebersicht
stand: 
tags: [system, vorlagen]
---

# Vorlagen

Dieser Ordner enthält die Vorlagen für neue Notizen. Sie werden nicht verändert; eine neue Notiz entsteht als Kopie, in Obsidian über das Kern-Plugin «Vorlagen» oder durch Claude mit `/notiz`.

| Vorlage | Wofür | Frontmatter-Kern |
|---|---|---|
| [[Notiz]] | Wissen, Referenz, Konzept mit Zusammenfassung in zwei Sätzen | `titel`, `bereich`, `art`, `stand`, `quelle` |
| [[Quelle]] | Artikel, Studie, Video oder Podcast mit Kernaussagen und Quellenart | `titel`, `bereich`, `autor`, `quelle`, `gelesen` |
| [[Meeting]] | Extrakt aus einem Meeting, Workshop oder einer Weiterbildung | `titel`, `bereich`, `datum`, `projekt`, `notion` |
| Steckbrief | 15 Fragen zu Business, Ton, Look und Regeln einer Marke; `/brandbook` füllt sie aus | siehe Datei |

Jede Vorlage trägt `titel:` und `bereich:` im Frontmatter. Platzhalter wie `{{title}}` und `{{date}}` füllt Obsidian beim Einfügen. Die Vorlage `stil-agent.md` erzeugt `/brandbook` zu einem Stil-Agenten und ist keine Notizvorlage.

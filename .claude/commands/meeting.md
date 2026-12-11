---
description: Meeting-, Workshop- oder Weiterbildungs-Extrakt aus Transkript oder Notion in den Projektordner ziehen
argument-hint: "<Notion-Link, Dateipfad oder Meeting-Titel>"
---

Zieh den Extrakt zum Meeting **$ARGUMENTS** in den Vault.

Lies zuerst, was in `.claude/regeln/ueber-mich.md` unter Werkzeuge steht (ist Notion verbunden, wo liegen Aufgaben) und unter Schreibweise.

1. **Prüfen, ob es das schon gibt.** `grep -r "notion:" --include="*.md"` über den Vault, ohne Notion nach Datum und Titel. Steht der Link oder das Meeting schon in einer Notiz, ist es übernommen. Sag das und hör auf.
2. **Quelle holen.** Transkript und Zusammenfassung aus dem Werkzeug lesen, in dem sie liegen (Notion oder eine Datei). Das Transkript bleibt dort, es wird nicht kopiert.
3. **Extrakt schreiben** nach `Vorlagen/Meeting.md` mit den Abschnitten Kurz gesagt, Entscheide, Erkenntnisse, Kontext. Ablage im Projektordner des passenden Bereichs (`Arbeit/Projekte/<Projekt>/`; gehört es zu einer Marke, nach `Marken/<Marke>/`), Dateiname mit Datum vorne.
4. **Frontmatter** mit `notion:` (Link) und `stand:` (Datum der letzten Bearbeitung der Quelle). Ohne Notion bleibt `notion:` leer und `stand:` trägt das Meeting-Datum.
5. **Aufgaben aus dem Meeting** im Aufgabensystem der Person anlegen und in der Notiz verlinken, nicht als Checkboxen im Vault führen. Ist keines angegeben, frag, wohin sie sollen.
6. **Prüfen.** Entscheide stehen als Entscheid da, nicht als Diskussion. Verhörte Fachbegriffe im Transkript nachsehen, statt sie wörtlich zu übernehmen. Keine Namen von Kolleginnen und Kollegen, wenn der Extrakt in einem Text landen könnte, der die Organisation verlässt. Melde Pfad und was du geprüft hast.

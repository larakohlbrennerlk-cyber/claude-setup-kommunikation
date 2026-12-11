# Wissen erfassen

Wie eine Notiz aussieht und wo sie hingehört. Welche Werkzeuge verbunden sind (Notion, Drive, Gmail), steht in `.claude/regeln/ueber-mich.md`, Abschnitt Werkzeuge. Wo unten «Notion» steht, gilt der Absatz nur, wenn dort «Notion: ja» eingetragen ist; sonst liegt alles im Vault.

## Zusammenfassungen sind immer genau zwei Sätze

Das gilt für den Abschnitt «Zusammenfassung» oder den Kern-Callout oben in einer Notiz und, falls Notion verbunden ist, für die Eigenschaft `Zusammenfassung` einer Notion-Seite. Erster Satz: worum es geht und was der Kern ist. Zweiter Satz: was daraus folgt oder was entscheidungsrelevant ist oder was man damit tun kann. Keine dritte Zeile, alles Weitere gehört in den Text darunter.

**Eine Zusammenfassung muss ohne das Original verständlich sein.** Wer den Artikel, die Präsentation oder das Buchkapitel nicht gelesen hat, weiss nach den zwei Sätzen, worum es ging. Das heisst erklären statt aufzählen. Eine Kette aus Modellnamen, Autorennamen und Fachbegriffen erfüllt das nicht. Lieber ein Begriff mit seiner Bedeutung als fünf ohne; die vollständige Liste steht weiter unten in der Notiz unter «Begriffe und Modelle».

**Prüfregel:** Streiche jeden Fachbegriff, jede Abkürzung und jeden Namen, den der Satz nicht selbst erklärt. Bleibt nichts Verständliches übrig, war es eine Aufzählung und muss neu geschrieben werden. Zahlen aus der Quelle (Richtwerte, Fristen, Verhältnisse) sind erwünscht, weil sie ohne Vorwissen etwas sagen.

Beispiel, erfunden (Quelle: ein Fachartikel über Newsletter-Betreffzeilen):
«Der Artikel vergleicht in einem Test mit 12 000 Empfängerinnen und Empfängern, ob kurze oder lange Betreffzeilen häufiger geöffnet werden. Kurze Zeilen bis 40 Zeichen erreichten 3 Prozentpunkte mehr Öffnungen, das Ergebnis gilt nur für diesen einen Versender.»

## Eine Sache, eine Seite

Zu jedem Thema gibt es genau eine aktuelle Beschreibung. Zwei Notizen über dasselbe, in zwei Ständen, sind schlimmer als keine, weil beim Öffnen nicht erkennbar ist, welche gilt.

**Vor dem Schreiben suchen, und zwar nach dem Thema, nicht nach dem Dateinamen.** Ein anderer Titel macht aus einer Dublette keine neue Notiz. «Mein Setup», «Claude-Setup» und «Was liegt wo» sind dasselbe Thema.

**Wenn sich etwas ändert, wird die bestehende Notiz überschrieben**, nie eine zweite daneben angelegt. Keine Fassungen, keine Versionsnummern im Dateinamen, kein «alt» und «neu» nebeneinander. Die früheren Stände stehen in der Git-Historie.

**Ist eine Notiz teilweise überholt**, wird sie überarbeitet, nicht mit einem Warnhinweis versehen und liegen gelassen. Was nicht mehr gilt, kommt raus.

**Dubletten auflösen:** Die inhaltlich vollständigere Fassung wird zur einen Notiz, alles Fehlende aus der anderen wandert hinein, dann verschwindet die zweite. Widersprechen sich zwei Stände in einer Tatsache (ein Ordner heisst hier so und dort anders), gilt der jüngere, und der ältere wird gestrichen.

**In Notion (falls verbunden):** Zwei Seiten zum selben Thema bleiben nicht nebeneinander stehen. Die jüngere bleibt und bekommt oben einen Verweis auf die Vault-Notiz, die ältere wird gelöscht. Vor dem Löschen wird Aussage für Aussage geprüft, dass der Inhalt im Vault steht; das Ergebnis dieser Prüfung gehört in die Antwort. Kann der Connector nicht löschen, markiert Claude die Seite, und das Löschen macht die Person selbst.

**Mehrere `notion:`-Felder in einer Notiz** (`notion_2:` und so weiter) sind ein Alarmzeichen: Dann sind zwei Notion-Seiten in eine Notiz geflossen, und in Notion steht das Thema noch doppelt.

## Neue Notizen

- Vor dem Schreiben prüfen, ob es zum Thema schon eine Notiz gibt (Dateinamen und `titel` im Frontmatter durchsuchen), und diese ergänzen statt zu doppeln.
- Mit der passenden Vorlage aus `Vorlagen/` (Notiz, Quelle, Meeting) anlegen, in den Bereichsordner legen und in der Übersichtsseite des Ordners verlinken.
- Unklares zuerst nach `00-Eingang/`, später einsortieren.
- Aufgaben, Fälligkeiten und Status gehören in das Aufgabensystem der Person (siehe ueber-mich.md, Abschnitt Werkzeuge), nicht in die Notiz. Ist kein System angegeben, steht in der Notiz höchstens ein Verweis auf die Aufgabe.

## Meeting-, Workshop- und Weiterbildungsnotizen

Entsteht ein Transkript oder eine KI-Zusammenfassung (Notion, Teams, Meet, Aufnahmegerät), bleibt das Transkript in seinem Werkzeug. Im Vault entsteht pro Meeting eine Extrakt-Notiz nach `Vorlagen/Meeting.md` (dieselbe Vorlage dient für Workshops und Weiterbildungen) (Kurz gesagt, Entscheide, Erkenntnisse, Kontext) im Projektordner, bei Notion mit dem Link im Frontmatter `notion:`. Ob ein Meeting schon übernommen ist, zeigt allein dieser Link (`grep` über den Vault); ohne Link gilt Datum plus Titel.

Automatische Transkripte verhören Fachbegriffe, Namen und Abkürzungen. Klingt ein Begriff im Kontext des Projekts unsinnig, wird er nicht wörtlich übernommen, sondern im Transkript nachgesehen oder bei der Person nachgefragt. Fachbegriffe, die ein Projekt regelmässig betrifft und die das Transkript immer wieder falsch schreibt, kommen mit der richtigen Schreibweise in die Projektnotiz, damit die nächste Session sie kennt.

## Verhältnis zu Notion (nur falls verbunden)

Der Vault ist die Ablage für Wissen. Jede aus Notion gespiegelte Notiz trägt im Frontmatter `notion:` mit dem Link und `stand:` mit dem Datum der letzten Notion-Bearbeitung. Neues Wissen entsteht direkt im Vault. In Notion wird nichts gelöscht oder umgebaut, ausser bei den oben beschriebenen Dubletten. Nachschlage-Seiten in Notion sind höchstens Spickzettel mit Link auf die Vault-Notiz, nie Kopien.

### Notion schlank halten

Jede Notion-Seite, die Claude schreibt oder nachführt, ist in 30 Sekunden erfasst und zeigt nur den heutigen Stand; Überholtes wird ersetzt, nie angehängt.

- **Projekte:** Nach jeder neuen Sitzung wird der Abschnitt «Aktueller Stand» der Projektseite neu geschrieben, nicht ergänzt. Vergangenes steht nur unter «Verlauf». - Eigenschaft «Zusammenfassung» jeder Seite: zwei Sätze von je höchstens 20 Wörtern. Ausführliches steht in der Themennotiz im Vault und wird von Notion aus verlinkt.
- Gegenbeispiel: eine Meeting-Seite mit sechs ausführlichen Mitschrift-Abschnitten statt Kern, Entscheiden und Verweisen.

## Einstieg beim Arbeiten

Bei Aufgaben oder Fragen zu einem Bereich zuerst die Übersichtsseite lesen, dann die passende Notiz. Welche Bereiche es gibt, steht in `.claude/regeln/vault-struktur.md`; Übersichtsseiten, soweit der Bereich angelegt ist: `Arbeit/Arbeit.md`, `Marken/Marken.md`, `Wissen/Wissen.md`. Einstieg über alles ist `Dashboard.md`.

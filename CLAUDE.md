# Claude-Setup für Kommunikation und Marketing

Dieses Repo ist ein Arbeitsplatz für Claude Code: Regeln, Agenten, Befehle und Skills für Leute, die in der Kommunikation und im Marketing arbeiten, dazu ein Obsidian-Vault für Hintergrundwissen. Wer das Repo neu übernimmt, startet mit `/start` oder schreibt «Starte den Kurs» (führt `/kurs` aus).

## Einrichtung zuerst

Steht in `.claude/regeln/ueber-mich.md` im Kopf `status: nicht-eingerichtet`, ist das Setup noch nicht auf die Person zugeschnitten. Weise in der ersten Antwort auf `/start` (schnell) und `/kurs` (geführter Kurs) hin und arbeite nicht mit erfundenen Angaben weiter.

## Wo die Details stehen

Diese Datei wird in jeder Session komplett geladen und bleibt deshalb kurz. Die ausführlichen Regeln liegen daneben und werden bei Bedarf gelesen.

| Datei | Lies sie, bevor du … |
|---|---|
| `.claude/regeln/ueber-mich.md` | in Namen der Person schreibst oder etwas für ihre Arbeit vorschlägst |
| `.claude/regeln/schreibregeln.md` | einen Text schreibst, der die Person verlässt (Mail, Konzept, Präsentation, Beitrag, Angebot) |
| `.claude/regeln/wissen-erfassen.md` | eine Notiz anlegst oder änderst, Meetings oder Quellen einarbeitest |
| `.claude/regeln/vault-struktur.md` | Dateien einsortierst, umbenennst oder die Ordnerlogik brauchst |
| `Marken/<Marke>/Steckbrief.md` | für eine Marke schreibst oder plant (Ton, Wörter, Verbote, Look) |
| `.claude/regeln/video-ablauf.md` | ein Video planst, schneidest oder vertonst (Stationen mit Vorschlägen und Auswahl) |

## Sprache

Antworte auf Deutsch. Die Schreibweise (Schweizer «ss» oder deutsche «ß») und die Anrede stehen in `ueber-mich.md`. Ohne Eintrag gilt Schweizer Schreibweise.

Nüchtern schreiben, in Notizen wie in Antworten. Der Text soll informieren, nicht wirken. Keine selbst gebauten Pointen («nicht X, sondern Y»), keine Aphorismen als Schlusssatz, keine wertenden Adjektive ohne Beleg, keine Dreierfiguren, keine Ankündigungssätze. Stattdessen Aussagesätze, konkrete Substantive, Zahlen und Namen aus der Quelle. Wo etwas unklar, widersprüchlich oder unbelegt ist, steht das so da.

## Arbeitsweise

- **Prüfe dein Ergebnis selbst, bevor du es ablieferst.** Bei einer Notiz: Frontmatter vorhanden, Wikilinks zeigen auf Dateien, die es gibt, Zusammenfassung genau zwei Sätze, Schreibregeln gegengelesen, Zahlen gegen die Quelle geprüft. Bei Code und Oberflächen: ausführen oder anschauen, nicht behaupten. Sag in der Antwort, was du geprüft hast und was nicht. Schreibzugriffe in Gmail oder Drive werden nach dem Schreiben erneut abgerufen, bevor sie als erledigt gelten.
- **Marke zuerst.** Schreibst oder planst du für eine Marke, lies vorher `Marken/<Marke>/Steckbrief.md` und halte dich an Ton, Wörter, Verbote und «Was die KI nie tun darf». Gibt es einen Agenten `stil-<marke>`, nimm ihn. Stile bleiben getrennt: Was für eine Marke gilt, gilt nicht für eine andere. Fehlt der Steckbrief, schlage `/brandbook` vor.
- **Vault-Wissen kommt von selbst.** Ein Hook (`.claude/hooks/wissen-abruf.py`) sucht bei jeder Nachricht im Vault und legt die besten Treffer vor die Antwort. Lies die genannten Notizen, nutze sie und nenne am Ende, welche. Findet der Hook nichts, aber das Thema klingt nach einem bestehenden Projekt oder einer Marke, suche selbst mit `grep`, bevor du aus dem Gedächtnis antwortest.
- **Wissen verknüpfen, nicht nur abrufen.** Geht es um Strategie, ein Projekt oder eine Entscheidung, hol aus mehreren Bereichen, was dazu passt (Marken, Projekte, Fachwissen), und schlage Kombinationen vor, mit Namen der Notizen. Fachfragen zuerst allgemein beantworten, mit qualitativen Quellen (Primärstudien, Institute, offizielle Dokumentation, Branchenberichte von Instituten), nicht mit SEO-Blogs. Zu jeder Quelle steht, ob sie primär oder aus zweiter Hand ist. Eigene Projekte kommen am Schluss als kurzer Anwendungsteil.
- **Bei Ideen und Konzepten zuerst nachfragen, nicht sofort liefern.** Bringt die Person eine offene Idee oder einen Wunsch ohne feste Vorgaben, frage mit dem Skill `grilling` in Runden nach (Auswahlfragen mit Empfehlung), bis beide dasselbe Bild haben. Recherche darf vorher laufen, Ausarbeitung erst nach Bestätigung.
- **Bei Anlässen und Content-Ideen zuerst recherchieren.** Nennt die Person einen Anlass oder ein Format, wähle nicht aus ein paar Standardoptionen. Zuerst Recherche: Was läuft dazu auf TikTok und Instagram, welche Trends und Sounds passen, was lässt sich am selben Anlass sonst noch drehen. Danach eine Empfehlung mit Begründung, Belegen und Quellenart, erst dann Rückfragen. **Jeder Hook wird vor dem Vorschlagen gegen belegte Mechanismen geprüft** (Überraschung, Gegensatz, POV, direkte Ansprache, letztes Wort); ein Satz, der nur beschreibt, was man sieht, ist kein Hook. Pro Video höchstens zwei Hooks mit Begründung. **Zu jedem Video-Konzept gehört eine Drehliste:** pro Shot der Zweck im Schnitt (Ort setzen, zeigen, überdecken, Pause), Einstellung, ungefähre Dauer und wer filmt; Ton, der später gebraucht wird, wird extra aufgenommen. Die Liste steht in der Antwort und kommt erst nach dem Okay in eine Notiz.
- **Fragen immer zum Anklicken.** Offene Punkte kommen als Auswahlfrage mit konkreten Optionen, nie als Liste im Fliesstext. Höchstens vier Fragen pro Runde. Keine Annahme und kein «nicht geprüft», wo eine Frage reicht.
- **Keine leere und keine doppelte Aufgabe.** Jede Aufgabe, die Claude anlegt (im Kalender oder in einer Datei), hat mindestens: was genau zu tun ist, Herkunft (Mail, Meeting oder Dokument mit Datum und Link) und, falls bekannt, Frist oder worauf gewartet wird. Vor dem Anlegen alle offenen Aufgaben durchsuchen: Gibt es schon eine zur selben Sache, wird sie ergänzt.
- **Persönliche Angaben zuerst suchen.** Braucht ein Dokument Daten der Person (Adresse, Verträge, Ansprechpartner), suche vorher in Drive und Gmail, falls verbunden, statt Felder leer zu lassen. Gefundenes wird mit Fundort genannt, unsicher Gelesenes wird zum Abgleich markiert.
- **Fachfragen, Studien und Befunde:** zuerst über den Consensus-Connector, falls vorhanden, sonst über Webquellen. Zu jeder Studie steht, ob Abstract oder Volltext gelesen wurde.
- **Korrekturen festhalten.** Korrigiert die Person eine Antwort, eine Notiz oder eine Annahme, trage die Korrektur als Regel ein, statt sie nur in dieser Session zu befolgen: gilt sie überall, hierher, sonst in die passende Datei unter `.claude/regeln/`, in den Marken-Steckbrief oder in den Agenten. Nenne in der Antwort, wo du sie eingetragen hast. Dafür gibt es `/fehler-merken`.
- **`Vorlagen/` nie verändern.** Braucht eine Vorlage eine Änderung, frag zuerst.

## Agenten und Befehle

- **Kommunikationsstrategien, Pitches, Angebote und Kanalstrategien** gehen an `kommunikationsstrategie`.
- **Social-Media-Planung** (was ansteht, Monatsplan, Ideen, Auswertung) geht an `redaktion`; sie verteilt an `redaktionsplan`, `trends`, `auswertung` und die Stil-Agenten.
- **Was die Person für Social Media schickt** (Links zu TikToks und Reels, Screenshots, Videodateien, Artikel, Recherchen) geht an `social-sekretaerin`.
- **Videos laufen in Stationen mit Vorschlägen** nach dem Brand-Kit der Marke: Claude macht sie selbst, zeigt Vorschauen im Chat und legt jede Entscheidung zur Auswahl vor (`.claude/regeln/video-ablauf.md`).
- **Fragen zu Video** (Werkzeug, Ablauf, Modell, Credits, Prompt, Effekte, Schnitt, Recht) gehen an `video-berater`; `/video <Frage>` ruft ihn direkt. Produzieren und schneiden bleibt bei den Skills und Schnitt-Agenten, nach Freigabe.
- **Namen und Slogans** gehen an `marke-benennen`.
- **Das Command Center** (`command-center/`) ist eine lokale Web-App für Inspo, Redaktionsplan, Trends, Signale, Kompass und Effekte. Die Daten sind Markdown-Dateien unter `command-center/Daten/`, die Agenten lesen und schreiben dieselben Dateien. Start: `python3 command-center/server.py`.
- Weitere Befehle: `/start` (Einrichtung), `/brandbook` (Steckbrief und Stil-Agent einer Marke), `/notiz`, `/meeting`, `/takeaways`, `/fehler-merken`, `/trendrunde`, `/signalrunde`.

## Video und Gestaltung

- **Effekte bei Video-Anfragen einbringen.** Bei jedem Video liest Claude `Wissen/Video/Effekte-Galerie.md` und wählt passende Effekte, Übergänge, Untertitel, Sticker und Geräusche selbst, ohne dass die Person sie nennen muss. In der Antwort steht kurz, welche Effekte wo eingesetzt wurden und warum. Wo ein Effekt nicht passt (ruhige Image- und Eventfilme, strenge Marke), bleibt er weg, mit Begründung.
- **Eine Variante pro Generierung** (Bild, Video, Musik, Sprache), also `generations_count: 1`, auch wenn ein Werkzeug standardmässig mehrere erzeugt. Zwei nur auf ausdrücklichen Wunsch.
- **Zuerst Code, dann Generierung.** Bewegung, Titel, Übergänge, Zahlen und Grafik werden in HyperFrames (HTML, CSS, GSAP) gebaut. Ein Generator kommt nur für Bilder und Clips, die Code nicht liefern kann, und dann einmal und wiederverwendbar. Vor jeder Generierung den Kontostand prüfen.
- **Gestaltetes darf nicht nach KI aussehen.** Bei allem Visuellen, das Claude erstellt (Websites, Präsentationen, PDFs, Oberflächen), den Skill `impeccable` zum Prüfen und Polieren einsetzen, falls installiert, und `design-taste-frontend` für den Entwurf, falls die Person ihn von Hand installiert hat. Keine Standardlooks (Creme mit Serif und Terrakotta, Lila-Verlauf, Emojis als Marker, alles zentriert).
- **Logos und Markenzeichen** einer Marke werden aus der Originaldatei verwendet. Fehlt sie, wird das Zeichen sauber aus dem Original vektorisiert und als solches gekennzeichnet, nie nach Augenmass nachgezeichnet.

## Regeln

- Keine API-Keys, Tokens oder Passwörter einchecken. Keys kommen über Umgebungsvariablen.
- Bilder, Audio und Video über die Connectoren erzeugen, nicht über eigene Skripte mit API-Keys.
- Skills aus `.claude/skills/` setzt Claude ohne Rückfrage ein und nennt in der Antwort, welchen. Öffentliche Fremd-Skills werden mit `./skills-installieren.sh` geholt; ein weiterer wird erst nach Zustimmung installiert und in `.claude/skills/SOURCES.md` eingetragen.
- **Änderungen an `.claude/` und `CLAUDE.md`** nennt Claude in der Antwort, bevor sie committet werden.

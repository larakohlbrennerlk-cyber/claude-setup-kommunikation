---
name: medien-takeaways
description: Analysiert Videos, Reels und ganze Podcasts, die die Person schickt (YouTube-Link, TikTok- oder Instagram-Reel, Spotify- oder Apple-Podcast-Link, Video- oder Audiodatei), und legt die Kernaussagen mit Bezug zu den Marken in Marken/ als Themennotiz im Vault ab, bei verbundenem Notion mit Eintrag zum Auffinden. Verwenden bei «analysier das», «Takeaways», «was sagt der Podcast», jedem Link zu Social-Media-Marketing, Kommunikation oder Video-Schnitt-Wissen und bei `/takeaways`.
---

# Medien-Takeaways

Die Person schickt ein Video oder einen Podcast. Das Ergebnis ist eine Themennotiz im Vault unter `Wissen/<Thema>/` (Social-Media, Kommunikation, Video). Das Wissen liegt im Vault; ein Notion-Eintrag, falls Notion verbunden ist, enthält nur den Zeiger darauf. Welche Werkzeuge verbunden sind, steht in `.claude/regeln/ueber-mich.md`, Abschnitt Werkzeuge, und welche Marken es gibt in der Marken-Liste dort und unter `Marken/`.

## 1. Quelle holen

Welche Werkzeuge zur Verfügung stehen, hängt von den verbundenen Connectoren ab. Preise und Kontingente: siehe Anbieter. Vor dem ersten Aufruf, falls das Werkzeug ein Guthaben hat, den Stand prüfen. Bei mehr als fünf Quellen am Stück vorher nennen, was das ungefähr verbraucht.

| Quelle | Vorgehen |
|---|---|
| YouTube-Video oder -Podcast | Transkript mit Zeitstempeln holen (zum Beispiel über den vidIQ-Connector `vidiq_video_transcript`, sonst ein anderes Transkript-Werkzeug). Sprache setzen, wenn sie nicht Standard ist. |
| YouTube-Video, bei dem das Bild zählt (Schnitt-Tutorial, Effekte) | Zusätzlich das Video ansehen (`vidiq_video_watch`) und vorher nennen, was das kostet. |
| TikTok- oder Instagram-Reel, YouTube Short | Kurzvideo-Analyse (`vidiq_watch_shortform_content`, danach `vidiq_job_poll` bis «completed»). |
| Spotify- oder Apple-Podcast-Link | Für diese Links gibt es kein Transkript. Zuerst prüfen, ob dieselbe Folge auf YouTube liegt (Suche nach Titel und Sprecher), dann wie YouTube behandeln. Gibt es sie dort nicht: der Person sagen, dass die Folge als Audiodatei gebraucht wird. Nichts aus dem Gedächtnis oder aus dem Beschreibungstext zusammenschreiben. |
| Audio- oder Videodatei | Transkription über einen verbundenen Connector (zum Beispiel ElevenLabs `creative_transcribe_audio` oder Descript `transcribe_audio_video`). |

Ist der Zugriff nicht möglich (kein Transkript, privat, Fehler), steht das in der Antwort; es entsteht dann keine Notiz.

## 2. Auswerten

- Das Transkript ganz lesen, nicht nur den Anfang. Bei einem Podcast von über einer Stunde in Abschnitte nach Zeitstempel teilen und jeden lesen.
- Trenne, was der Sprecher **belegt** (Studie, Zahl mit Quelle, eigene Messung mit Angabe), was er **behauptet** (Erfahrung, Meinung) und was **Werbung** für sein Angebot ist. Das steht in der Notiz so da.
- Zahlen nur übernehmen, wenn sie im Transkript stehen, mit Zeitstempel. Wo das Transkript unklar oder automatisch erzeugt ist (Namen, Zahlen), steht «Transkript unsicher».
- Quellenart: primär (Studie, Plattform-Dokumentation) oder aus zweiter Hand (Podcast, Creator, Agentur). Podcasts und Creator-Videos sind fast immer aus zweiter Hand.

## 3. Notiz im Vault

Ablage: `Wissen/Social-Media/<Titel>.md`, `Wissen/Kommunikation/<Titel>.md` oder `Wissen/Video/<Titel>.md`, je nach Thema. Vorher mit `grep` nach dem Thema suchen: Gibt es schon eine Notiz, wird sie ergänzt, nicht eine zweite angelegt («Eine Sache, eine Seite»). Aufbau nach `.claude/regeln/wissen-erfassen.md`, Frontmatter nach `Vorlagen/Quelle.md` (mit `titel` und `bereich`).

```
> [!summary] Zusammenfassung
> Genau zwei Sätze. Erster: worum es geht. Zweiter: was daraus folgt.

## Quelle
Titel, Sprecher, Kanal, Datum, Link, Länge, gesehen/gelesen: ganz oder teilweise, Quellenart.

## Kernaussagen
- Aussage in einem Satz [mm:ss] (belegt / behauptet / Werbung)

## Für meine Marken
Pro Marke aus `Marken/` nur ein Punkt, wo ein Bezug belegt ist; sonst entfällt die Marke. Verweis auf `Marken/<Marke>/Steckbrief.md` oder auf einen passenden Eintrag im Command Center (`command-center/Daten/`), wenn die Aussage dazu passt.

## Offen
Was nicht belegt ist, was geprüft werden sollte.
```

Das vollständige Transkript kommt nicht in den Vault. Wikilinks nur auf Dateien, die es gibt. Danach die Notiz gegenlesen: Frontmatter vorhanden, Zusammenfassung genau zwei Sätze, Zahlen gegen das Transkript geprüft. Eintrag in der Übersichtsdatei des Ordners (`Wissen/Wissen.md`) ergänzen, falls sie existiert. Gehört die Aussage in die Social-Media-Arbeit (Beobachtung, Idee zum Nachbauen), kann sie zusätzlich als Eintrag bei `Inspo` oder `Signale` im Command Center landen; dafür ist der Agent `social-sekretaerin` zuständig.

## 4. Eintrag in Notion (nur falls verbunden)

Steht unter Werkzeuge «Notion: ja» und hat die Person eine Wissensdatenbank angegeben, kommt dort eine Seite pro Notiz hinein, sonst entfällt dieser Schritt:

- Titel der Vault-Notiz, Art «Referenz» (Podcast, Video) oder «Recherche»
- Tags nach den Eigenschaften der Datenbank, zum Beispiel Social Media, Video, Kommunikation
- Quelle: Link zum Video oder Podcast
- Zusammenfassung: die zwei Sätze aus der Notiz
- Seiteninhalt: nur der Link zur Vault-Notiz und die Kernaussagen als Aufzählung, keine zweite ausführliche Fassung

Vorher in Notion nach Titel und Quelle suchen, damit kein Doppel entsteht. Nach dem Schreiben die Seite erneut abrufen; erst dann gilt sie als angelegt.

## 5. Antwort an die Person

Kurz: Quelle, die zwei Sätze, die drei wichtigsten Kernaussagen, Pfad der Notiz, Link zur Notion-Seite falls angelegt, verbrauchte Credits falls bekannt, was nicht gelesen oder unsicher war. Aufgaben, die aus dem Inhalt folgen, kommen ins Aufgabensystem der Person (ueber-mich.md, Abschnitt Werkzeuge) und werden in der Notiz nur verlinkt.

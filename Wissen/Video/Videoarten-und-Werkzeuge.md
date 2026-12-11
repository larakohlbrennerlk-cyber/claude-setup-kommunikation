---
titel: Videoarten und Werkzeuge
bereich: Wissen
art: Referenz
themenfeld: Video
tags: [video, setup, resolve, heygen, elevenlabs, higgsfield, hyperframes, descript, canva, vidiq, capcut]
---

# Videoarten und Werkzeuge

## Worum es geht

Für jede Art von Video steht hier, aus welchen Werkzeugen sie gebaut wird und wo es hakt. Erfundene Darsteller entstehen über einen Generator wie Higgsfield, Sprache und Musik über ElevenLabs, Grafik und Bewegung über HyperFrames (Code), echte Personen als Avatar über HeyGen, und alles läuft in einem Schnittprogramm wie DaVinci Resolve Studio zusammen, das Claude seit Version 21.1 direkt steuern kann. Sprechende KI-Figuren in Deutsch, Französisch und Italienisch sind der unsicherste Teil, weil das günstige Videomodell Kling diese Sprachen laut Release Note nicht spricht.

Ablauf und Befehle für KI-Filme: Skill `film-pipeline`. Social-Videos: Skill `shortform-schnitt`. Prompt-Regeln: `Videoprompts-was-funktioniert.md`. Rechte und Kennzeichnung: `Content-Regelwerk.md`. Effekte: `Effekte-Galerie.md`.

## Grundregeln für jede Werkzeugwahl

1. **Zuerst Code (HyperFrames), Generierung nur wenn Code es nicht kann.** Bewegung, Titel, Übergänge, Licht, Zahlen, Masken, Überblendungen und Grafik werden in HyperFrames gebaut (HTML, CSS, GSAP), nicht generiert. Ein Generator kommt nur für Bilder und Clips, die Code nicht liefern kann (Fotos, fotorealistische Szenen, Darsteller), und dann einmal und wiederverwendbar. Vor jeder Generierung die Frage: Geht das in HyperFrames?
2. **Eine Variante pro Generierung** (`generations_count: 1`). Zwei nur, wenn die Person ausdrücklich vergleichen will. Lieber einen Prompt vollständig bauen (Keyframe zuerst, Referenzen, Licht-Block, höchstens drei Anläufe pro Shot) als Varianten würfeln.
3. **Vorher den Kontostand prüfen und die Kosten schätzen.** Higgsfield: `balance` und die Kostenschätzung vor dem Generieren; ElevenLabs: `account_get_usage`; vidIQ: `vidiq_balance`. Preise und Kontingente: siehe Anbieter, sie ändern sich und hängen vom Plan ab.
4. **Bilder, Audio und Video über die Connectoren erzeugen,** nie über eigene Skripte mit API-Key.
5. **Der Look wird pro Film festgelegt,** als Licht-Block und Palette in der Shotliste.

## Entscheidungshilfe: welches Werkzeug wofür

| Aufgabe | Werkzeug | Anmerkung |
|---|---|---|
| Titel, Zahlen, Diagramme, Übergänge, Effekte, Untertitel Wort für Wort | HyperFrames (lokal, `npx hyperframes`) oder HyperFrames by HeyGen (gehostetes Projekt) | kostet keine Generierung; Wort-Sync ist der Haupttreiber für Korrekturschlaufen |
| Standbilder: Figurenblätter, Keyframes, Hintergründe, Sticker-Motive | Higgsfield (Nano Banana) oder ElevenLabs (`creative_generate_image`) | billigster Schritt; Bild wird vor dem Clip freigegeben |
| Videoclips mit Darstellern oder Fotorealismus | Higgsfield (Kling als Standard, Seedance für zwei bis drei Schlüsselshots) | Entwurf in 720p, Endfassung in 1080p; ElevenLabs verkauft dieselben Modelle als Fallback |
| Voiceover, Erzählstimmen, Stimmklone, Geräusche, Musik, Transkription mit Wortzeiten, Dubbing | ElevenLabs | Stimme nur aus `creative_list_voices` oder von der Person; Stimmklon nur mit Einwilligung der Person |
| Avatar einer echten Person | HeyGen Digital Twin | nur mit schriftlicher Einwilligung und eigenem Einwilligungsvideo |
| Schnitt über Text (Transkript bearbeiten), Social Clips aus langen Aufnahmen, Transkript- und Timeline-Export | Descript | gut für Interviews und Podcasts; Export als SRT, EDL oder Resolve-XML möglich |
| Feinschnitt, Farbe, Ton, Untertitel aus Ton, Export | DaVinci Resolve Studio | Claude steuert es lokal über Skripte oder den eingebauten MCP-Server |
| Schnitt von Hand mit Vorlagen und Sounds, Social-Formate | CapCut | `capcut_export.py` im Skill `shortform-schnitt` erzeugt einen Draft; Bewegungsunschärfe und Freistellung entstehen dort |
| Grafiken, Karussells, Präsentationen, kurze Videos aus Vorlagen | Canva | Bulk-Designs aus einer Tabelle möglich; Markenvorlagen im Brand Kit |
| Titel, Thumbnails, Keyword-Recherche, Auswertung von YouTube- und Social-Kanälen | vidIQ | Planung und Auswertung, nicht Schnitt |
| Stockclips und Sounds | Bibliotheken mit geklärter Lizenz | Rechte vorher prüfen (`Content-Regelwerk.md`) |

## Videoarten

Kosten: siehe Anbieter, vorher mit dem Tool die Kosten schätzen. Ausschuss ist nicht eingerechnet; rechne mit zwei bis drei Anläufen pro brauchbarem Clip bei grossen Sprüngen.

| Art | Werkzeugkette | Haken |
|---|---|---|
| **Image- und Storytelling-Film mit KI-Darstellern** | Figuren- und Ortsblatt, Keyframes, Clips Kling 3 Pro ohne Ton, Voiceover und Musik ElevenLabs, `film_timeline.py` | Nebenfiguren ohne eigenes Blatt verändern sich; Hände, Bildschirmtext |
| **Testimonial: KI-Figur spricht in die Kamera** | Keyframe, stummer Clip, Stimme ElevenLabs, Lippen nachziehen mit einem Lipsync-Modell (`sync-lipsync-v3`); oder Veo 3.1 mit Dialog im Prompt | Sprachen DE/FR/IT bei Veo nicht belegt; wirkt schnell wie ein Deepfake, Kennzeichnung nötig |
| **Mitarbeitende als Sprecher (Avatar)** | HeyGen Digital Twin mit eigenem Einwilligungsvideo, Stimme als Stimmklon, MP4 in die Zeitachse | Widerruf der Einwilligung heisst neu produzieren |
| **Erklärvideo** | HyperFrames für Diagramme, Zahlen, Text; KI-Clips nur für Szenen mit Menschen; optional Avatar-Moderation | Wort-Sync; Befunde zu Markierung und Länge in `Wissen/Kommunikation/` falls vorhanden |
| **Strategie- und Projektfilm, mehrere Minuten** | Seedance 2.5 für einheitlichen Stil (Start- und Endbild), Kling 3 für günstige Szenen, Totale-Szene-Totale | Figur driftet bei langen Clips, höchstens 8 s pro Clip |
| **Event-Teaser, Stinger, Loops** | KI-Schlüsselclips, HyperFrames-Grafik, Musik mit geklärter Lizenz | Lautheit im Saal −23 LUFS; Loops mit gleichem Start- und Endbild |
| **Lernvideo, Schulung** | HyperFrames, Voiceover, eventuell eigener Avatar | KI-Kennzeichnung der Auftraggeberin prüfen |
| **Social-Video (Reel, TikTok, Short)** | Skill `shortform-schnitt`, Collage-Stil oder Beat-Edit | Rechte an Musik und fremdem Material |
| **Fassungen in weiteren Sprachen** | ohne sichtbaren Mund: übersetzen und neu vertonen; mit Mund: ElevenLabs Dubbing oder HeyGen Video Translation; Untertitel aus der Transkription | Übersetzung durch Muttersprachler prüfen lassen; Stimmklon spricht fremde Sprachen mit Akzent |

Gemessene Beobachtung zu den Modellen (Vergleichstests Start, Nebel-Loop, Ski-Cross): Kling 3 Pro und Seedance 2.5 liefern auf Higgsfield und ElevenLabs gleichwertige Bilder. Seedance läuft auf Higgsfield je nach Plan erst ab einer mittleren Stufe; Entwürfe in 720p, die fertige Fassung in 1080p.

## Sprechende Personen

- **Kling 3 mit eigenem Ton** spricht laut Release Note Chinesisch, Englisch, Japanisch, Koreanisch und Spanisch. Für Deutsch, Französisch und Italienisch fällt es aus.
- **Veo 3.1** nimmt Dialog in Anführungszeichen im Prompt, Clips 4, 6 oder 8 s, bis 3 Referenzbilder. Ob DE, FR und IT sauber klingen, zeigt erst ein Test. In der Gemini API ist Veo 3.1 laut Herstellerhinweis seit 22.10.2026 abgeschaltet; es läuft noch auf Higgsfield und in Google Flow.
- **Sicherer Weg:** stummer Clip, Stimme aus ElevenLabs, danach Lippen angleichen (`sync-lipsync-v3` für bestehendes Video, `omnihuman-v1.5` für Standbild plus Ton).
- **Stimmklon (Professional Voice Clone):** ab einem bestimmten ElevenLabs-Plan. Eine auf Deutsch geklonte Stimme spricht Französisch mit deutschem Akzent. Für andere Sprachen braucht es Aufnahmen in der jeweiligen Sprache.

## Konsistenz über mehrere Filme

Figurenblatt plus Keyframes reicht innerhalb eines Films. Für Darsteller, die in mehreren Filmen wiederkommen, braucht es eine feste Ablage mit Figuren- und Ortsblättern. Plattformfunktionen dafür: Higgsfield Soul ID (mindestens 20 Fotos, eine Person, laut Hersteller «high, not absolute»), Higgsfield Elements für mehrere Figuren, Kling Elements (bis 4 Bilder pro Figur, Stimmbindung mit 5 bis 30 s Audio), Veo bis 3 Referenzbilder.

## DaVinci Resolve Studio

**Warum Studio.** Seit Resolve 21.1 (8. September 2026) laufen Skripte nur noch in Studio. In der Gratisversion erscheinen Python-Skripte nicht mehr im Menü, Lua-Skripte aus dem Menü tun nichts, übrig bleibt eine Lua-Konsole zum Tippen. Studio 21.1 bringt dafür einen eingebauten MCP-Server (File → Setup AI Assistants, unterstützt Claude Code) und 20 neue Scripting-Funktionen, darunter Render-Presets, Übergänge, Fades, Audio normalisieren und Transkript mit Sprecher und Timing.

**Nur in Studio** (Blackmagic, New Features Guide 20 und Studio-Seite): Untertitel aus Ton, Voice Isolation, Smart Reframe für 9:16, Magic Mask, Super Scale, IntelliScript, AI Audio Assistant, Beat Detector, Animated Subtitles. In beiden Versionen: Import von FCP7-XML, FCPXML, OTIO, EDL und AAF über das Menü, SRT-Untertitel.

**Preis und Lizenz:** siehe Blackmagic. Ein Aktivierungsschlüssel läuft laut Forum (zweite Hand) auf zwei Rechnern gleichzeitig. Die Lizenz gilt für eine Person; bei Lizenzen der Organisation vorher klären, ob sie auf privaten Rechnern laufen dürfen.

**Systemanforderungen** (zweite Hand): macOS ab 15, nur Apple Silicon, 8 GB RAM (16 GB mit Fusion); Windows 16 GB RAM (32 GB mit Fusion), Grafikkarte ab 4 GB; KI-Werkzeuge in Studio ab 16 GB Grafikspeicher. Auf einem Firmenlaptop braucht die Installation voraussichtlich die IT; mit ihr auch klären, ob Claude Code lokal auf Resolve zugreifen darf.

**Was Claude vorbereitet:**

| Datei | Zweck |
|---|---|
| `timeline.xml`, `timeline.otio` | Zeitachse aus `film_timeline.py` |
| SRT pro Sprache | Untertitel aus Skript und Voiceover-Zeiten, auch ohne Studio |
| Fusion-Titel `.setting`, gebündelt `.drfx` | Abbinder und Bauchbinden in Markenfarben und -schrift |
| Python-Skript für Studio | Projekt anlegen, Medien und Zeitachse importieren, Marker, Titel, Untertitel aus Ton, Render mit Preset |
| LUT `.cube` | einheitlicher Look über alle Filme |

Render-Preset und Projektvorlage (`.drp`) legt die Person einmal von Hand an und exportiert sie. Ihr Format ist nicht dokumentiert, Claude lädt sie nur.

**MCP-Server.** Erste Wahl ist der eingebaute Server von Studio 21.1, weil Blackmagic ihn pflegt; eine Liste seiner Werkzeuge ist nicht veröffentlicht. Ausweichmöglichkeit: [samuelgursky/davinci-resolve-mcp](https://github.com/samuelgursky/davinci-resolve-mcp) (MIT-Lizenz, braucht Studio und Python 3.10+). Beide laufen nur lokal neben Resolve, nicht aus einer Cloud-Session.

## HyperFrames und Resolve zusammen

HyperFrames baut Grafik aus Code (Titel, Diagramme, Erklärsequenzen), Resolve schneidet echte Clips, gleicht Farbe an, mischt Ton und macht Untertitel. HyperFrames rendert Grafik als Clip mit transparentem Hintergrund, die Film-Pipeline legt KI-Clips, Voiceover und Musik an, und Claude setzt beides in Resolve auf eine Zeitachse.

## Rechte an generierten Inhalten

- **ElevenLabs:** Bezahlte Pläne enthalten laut Hersteller eine kommerzielle Lizenz (ausser Beta-Funktionen), die nach Abo-Ende weiter gilt.
- **Higgsfield:** beansprucht laut Terms 4.4 weder Input noch Output.
- **HeyGen:** Output aus dem Free-Plan ist nicht kommerziell nutzbar.
- Nicht geprüft: Bedingungen der Drittmodelle (Kling, Veo, Seedance) innerhalb der Plattformen.

Musik, Kennzeichnung und Einwilligung: `Content-Regelwerk.md`.

## Eigene Notizen eintragen

Wer eigene Erfahrungen mit Werkzeugen sammelt (Modellvergleiche, Fallen, Entscheide), trägt sie in die passende Notiz hier ein, nicht in eine zweite: Modelle und Prompts in `Videoprompts-was-funktioniert.md`, Werkzeugwahl in dieser Datei, Effekte in `Effekte-Galerie.md`. Eigene Projekte bekommen eine Notiz unter `Arbeit/Projekte/<Projekt>/` oder `Marken/<Marke>/` und verlinken hierher.

## Quellen

| Quelle | Art |
|---|---|
| [Blackmagic Support, Versionsliste mit Kurznotizen](https://www.blackmagicdesign.com/support/family/davinci-resolve-and-fusion) | primär |
| [Blackmagic, Studio-Seite](https://www.blackmagicdesign.com/products/davinciresolve/studio) und [What's New](https://www.blackmagicdesign.com/products/davinciresolve/whatsnew) | primär |
| [DaVinci Resolve 20 New Features Guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf) | primär |
| [Newsshooter, Notes zu 21.1](https://www.newsshooter.com/2026/09/07/blackmagic-design-davinci-resolve-21-1/) | zweite Hand |
| [Digital Production zu 21.1](https://digitalproduction.com/2026/09/08/resolve-21-1-adds-mcp-and-finally-gets-presets/) | zweite Hand |
| [Blackmagic-Forum, Lizenz auf zwei Rechnern](https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=186209) | Forum, zweite Hand |
| [Kling Release Note](https://kling.ai/release-note/release-notes/whbvu8hsip) und [Kling 3 Guide](https://kling.ai/quickstart/klingai-video-3-omni-model-user-guide) | primär |
| [Google, Veo-Doku](https://ai.google.dev/gemini-api/docs/veo) | primär |
| [HeyGen, Terms](https://www.heygen.com/terms) | primär |
| [ElevenLabs, kommerzielle Lizenz](https://help.elevenlabs.io/hc/en-us/articles/13313564601361), [Stimmklon](https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning/professional-voice-cloning) | primär |
| [Higgsfield, Nutzungsrechte](https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially), [Soul ID](https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-create-and-use-a-soul-id-character) | primär |
| [sync.so, Lipsync](https://sync.so/docs/models/lipsync) | primär |

Nicht geprüft: vollständige Readme von Resolve 21.1, Import von Clips mit 1924×1076, Lautheitsnormalisierung beim Rendern, Credit-Preise von Veo, OmniHuman und sync innerhalb von ElevenLabs.

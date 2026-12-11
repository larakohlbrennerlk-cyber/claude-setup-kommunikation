---
titel: Content-Regelwerk Video
bereich: Wissen
art: Referenz
themenfeld: Video
tags: [video, recht, kennzeichnung, musik, einwilligung, ki]
---

# Content-Regelwerk Video

> [!warning] Keine Rechtsberatung
> Diese Seite fasst Quellen zusammen, die beim Aufbau des Setups gelesen wurden (Stand der Quellen: Herbst 2026). Rechtsfragen zu einem konkreten Video, einer Lizenz oder einer Einwilligung werden vor der Veröffentlichung von der Rechtsabteilung, einer Kanzlei oder dem Rechteinhaber geprüft. Wo die Quelle nichts sagt, steht das hier so da. Die Regeln einer Marke stehen im Steckbrief (`Marken/<Marke>/Steckbrief.md`) und gehen vor, wenn sie strenger sind.

## Kennzeichnung von KI-Inhalten

- Der EU AI Act verlangt in Art. 50 Abs. 4, dass wer einen Deepfake einsetzt (Bild, Ton oder Video, das echten Personen, Orten oder Ereignissen ähnelt und echt wirken kann), offenlegt, dass er künstlich erzeugt ist. Die Pflicht gilt seit dem 2. August 2026. Bei offensichtlich künstlerischen oder fiktionalen Werken reicht ein Hinweis, der das Werk nicht stört. Eine eigene Schweizer Kennzeichnungspflicht wurde in der Recherche nicht gefunden; der AI Act greift, wenn der Film in der EU verbreitet wird.
- Praxis im Setup: Die Film-Pipeline setzt «KI-generiert» unten rechts ins Bild (`kennzeichnung` in der Shotliste). Bei Social-Posts steht der KI-Einsatz im Video oder in der Caption; Instagram bietet dafür den Hinweis «Mit KI erstellt».
- KI-generierte Gesichter und Stimmen: Ob und wie sie eingesetzt werden dürfen, legt der Steckbrief der Marke fest (Abschnitt «Was die KI nie tun darf»). Ohne Eintrag fragt Claude vor jedem Einsatz nach, besonders vor dem Einsatz eines Stimmklons einer echten Person.
- Quellen: [EU AI Act Art. 50](https://artificialintelligenceact.eu/article/50/) und [Erwägungsgrund 132](https://artificialintelligenceact.eu/recital/132/) (Gesetzestext, Wiedergabe auf einer Drittseite, zweite Hand); [Leitlinien der EU-Kommission zu den Transparenzpflichten](https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations) (primär).

## Einwilligung gefilmter und abgebildeter Personen

- Bild und Stimme sind Persönlichkeitsrechte. Für einen Avatar echter Personen braucht es eine schriftliche Einwilligung mit Zweck, Dauer und Widerruf. HeyGen verlangt für jeden Digital Twin ein eigenes kurzes Einwilligungsvideo der abgebildeten Person, aufgenommen zusammen mit dem Avatar-Material. Ein Widerruf heisst neu produzieren.
- Nie ein Foto einer echten Person als Referenz in einen Bild- oder Videogenerator geben, ohne dass diese Einwilligung vorliegt.
- Gefilmte Kundinnen, Kunden und Mitarbeitende: Einwilligung vor dem Dreh einholen und festhalten, auch für die Verwendung in Anzeigen oder weiteren Kanälen.
- Fremde Personen im Bild (Passanten, Gäste): nicht frontal und erkennbar zeigen; Einstellungen von hinten oder ohne Personen nehmen. Im Video eines fremden Accounts kommt das Recht am eigenen Bild dazu (Quelle zweite Hand, nicht vertieft).
- Datenschutz: Das Schweizer Datenschutzgesetz gilt laut EDÖB (Mai 2025) direkt für KI-Anwendungen. Wer Bilder oder Stimmen realer Personen verarbeitet, informiert transparent und hält die Grundsätze des DSG ein. Die gemeinsame Erklärung des EDÖB mit weiteren Datenschutzbehörden vom 23. Februar 2026 fordert für KI-generierte Bilder Schutzmassnahmen, Transparenz, Löschmöglichkeiten und besonderen Schutz von Kindern. Relevant sind Art. 7 DSG (Datenschutz durch Technik) und Art. 22 DSG (Folgenabschätzung bei hohem Risiko).
- Ob Bild- und Tonmaterial von Mitarbeitenden an Dienste im Ausland (z. B. USA) gehen darf, klärt die Organisation vor dem ersten Einsatz.
- Quellen: [EDÖB, Geltendes DSG ist auf KI direkt anwendbar](https://www.edoeb.admin.ch/de/update-geltendes-datenschutzgesetz-ist-auf-ki-direkt-anwendbar), [EDÖB, Gemeinsame Erklärung zu KI-generierten Bildern](https://www.edoeb.admin.ch/de/gemeinsame-erklaerung-zu-ki-generierten-bildern), [DSG Art. 7](https://www.fedlex.admin.ch/eli/cc/2022/491/de#art_7) und [Art. 22](https://www.fedlex.admin.ch/eli/cc/2022/491/de#art_22) (alle primär), [HeyGen, Consent Video](https://help.heygen.com/en/articles/12092609-recording-your-consent-video) (Herstellerdokumentation).

## Musikrechte

- **Videos in internen Netzen:** Auch Videos nur im Intranet müssen laut SUISA lizenziert werden, weil das Intranet nach Schweizer Recht öffentlich ist. Die SUISA lizenziert Vervielfältigung und Zugänglichmachen. Das Synchronisationsrecht (Musik mit Bild verbinden) liegt beim Musikverlag, das Recht an der Aufnahme beim Label; beide müssen separat eingeholt werden. Für einen Charthit heisst das: Anfrage bei Verlag und Label, Ausgang und Preis offen.
- **Production Music** (Library-Musik): Die SUISA lizenziert dafür alle Rechte in einer Pauschale, einschliesslich Synchronisation. «Lizenzfreie» Musik aus dem Netz ist nicht automatisch frei, wenn die Urheber bei der SUISA sind.
- **Eleven Music:** Die Music Terms (9.10.2026) beschränken die Pläne nach Grösse der Organisation: Free bis Pro gelten nur für Einzelpersonen, Scale für Organisationen unter 10, Business unter 50 Mitarbeitenden; für grössere Firmen kommt nur ein Enterprise-Plan in Frage. Die Lite-Variante erlaubt alles online und offline ausser Film, TV, Radio und Studio Games. Verboten sind Prompts mit Namen von Künstlern, Songs, Alben, Verlagen oder Labels. Ein Einzelabo deckt Musik für eine grosse Organisation also nicht ab, auch wenn es kommerzielle Nutzung erlaubt.
- **Epidemic Sound:** Laut Preisseite deckt der Business-Plan interne Firmenvideos ab, gilt aber nur für Firmen unter 10 Mio. USD Jahresumsatz; grössere Firmen brauchen eine Enterprise-Lizenz. Epidemic besitzt nach eigener Angabe alle Rechte selbst (Jahresbericht 2024), damit fällt der Weg über Verlag und Label weg. Ob dann noch eine SUISA-Meldung nötig ist, ist nicht geprüft. Die Preisseite wurde nur als Suchauszug gelesen.
- **Musik in fremden Ausschnitten:** Eine Erlaubnis des Accounts, dessen Video man verwendet, deckt nicht unbedingt den Song darin (nicht geprüft).
- Vor jedem Video mit Musik klären, welche Lizenz die Organisation besitzt (Firmenlizenz, Library-Abo, eigene Aufnahme).
- Quellen: [SUISA, FAQ Videos und Filme](https://www.suisa.ch/en/Kontakt-mit-FAQ-Main/FAQ-zu-Musiknutzungen-und-Lizenzen/FAQ-Videos-und-Filme.html), [SUISA, Musik in Videos](https://www.suisa.ch/en/Kunden/Musik-in-Videos.html), [ElevenLabs Music Terms](https://elevenlabs.io/music-terms), [Epidemic Sound, Preise und Lizenzen](https://www.epidemicsound.com/pricing/) (alle primär).

## Bildrechte und fremdes Material

- **Generierte Inhalte:** ElevenLabs: Bezahlte Pläne enthalten laut Hersteller eine kommerzielle Lizenz (ausser Beta-Funktionen). Higgsfield beansprucht laut Terms 4.4 weder Input noch Output. HeyGen: Output aus dem Free-Plan ist nicht kommerziell nutzbar. Nicht geprüft sind die Bedingungen der Drittmodelle (Kling, Veo, Seedance) innerhalb der Plattformen.
- **Fremde Videos in eigenen Reels** (Rechtslage Deutschland; das Schweizer Urheberrecht ist nicht geprüft):
  - Herunterladen und neu hochladen ohne Erlaubnis ist der klassische Fall für eine Abmahnung, auch mit «Credit» in der Caption. Dass ein Reel heruntergeladen werden darf, erlaubt keine kommerzielle Nutzung.
  - Sicherster Weg ohne Rückfrage: Remix oder «Sequenz erstellen» in Instagram, wenn der Account die Funktion nicht abgeschaltet hat. Ob die Voreinstellung als Einwilligung vor Gericht hält, ist nicht entschieden. Das gilt nur in Instagram, nicht für TikTok, YouTube oder Werbeanzeigen. Auf TikTok heisst die Funktion «Stitch» (bis zu 5 Sekunden), sofern der Account Stitch erlaubt; für Instagram oder Werbung braucht es eine eigene Erlaubnis.
  - Mit Erlaubnis des Accounts, per Direktnachricht oder Mail, die als Screenshot gesichert wird und festhält, welches Video wo, wie und wozu verwendet wird.
  - Zitatrecht (§ 51 UrhG) greift nur, wenn sich das eigene Video inhaltlich mit dem fremden auseinandersetzt und der Ausschnitt klein, unverändert und mit Quelle genannt ist; ein fremder Satz als Aufhänger für Werbung ist kein Zitat. Auf Pastiche (§ 51a UrhG) sollte man sich für Werbung laut zweiter Hand nicht verlassen.
  - Risiko: Unterlassung, Schadensersatz (meist nachträgliche Lizenzgebühr) und Anwaltskosten; der Deckel von 1'000 € Gegenstandswert für Anwaltskosten greift bei Betrieben in der Regel nicht.
  - Alternativen: eigenes Material, Stockvideo mit Lizenz (kein Stockclip darf als eigene Kundin oder eigener Kunde ausgegeben werden), KI-Bild oder KI-Video mit Kennzeichnung und nur, wenn es nicht als echte Person oder echter Fall gezeigt wird.
  - Quellen: Deutsche Handwerks Zeitung vom 29.4.2025 mit Aussagen von Rechtsanwalt Christian Solmecke (Fachzeitung, zweite Hand); Mediafive, Stand Oktober 2026 (Influencer-Agentur, keine Kanzlei, zweite Hand); [§ 51a UrhG](https://www.gesetze-im-internet.de/urhg/__51a.html) (Gesetzestext, primär, nur Suchauszug gelesen).

## Vor dem Veröffentlichen

1. Musik: Lizenz bekannt und für den Einsatzort ausreichend?
2. Fremdes Material: Erlaubnis oder Remix-Funktion, sonst ersetzen.
3. Personen: Einwilligung dokumentiert, keine erkennbaren Fremden.
4. KI-Einsatz: im Video oder in der Caption benannt, Marke erlaubt ihn?
5. Rechtsfragen, die oben als «nicht geprüft» stehen: vor der Veröffentlichung klären lassen.

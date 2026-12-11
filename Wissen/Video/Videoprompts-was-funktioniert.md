---
titel: Videoprompts – was funktioniert
bereich: Wissen
art: Referenz
themenfeld: Video
tags: [video, prompts, higgsfield, videogenerierung, learnings]
---

# Videoprompts – was funktioniert

> [!info]
> Destillat aus Playbooks zu KI-Video und eigener Praxis. Gilt modellunabhängig: Seedance, Veo, Kling und Sora reagieren auf dieselbe Prompt-Logik.

## Grundprinzip

Das **Modell** bestimmt Bildqualität, Bewegungsphysik und Ton. Dasselbe Modell liefert auf jeder Plattform dasselbe Ergebnis, Prompts sind darum zwischen Plattformen übertragbar.

Die **Plattform** bestimmt, wie viele Anläufe bis zum brauchbaren Clip nötig sind, ob Clip 12 noch aussieht wie Clip 3 und wie ein misslungener repariert wird.

## Regeln für Claude beim Generieren über Higgsfield

Lieber eine gute Generierung als mehrere mittelmässige. Diese Regeln gelten für jeden Aufruf von `generate_image`, `generate_video` und die Batch-Varianten über den Higgsfield-Connector.

**Reihenfolge, nichts überspringen**

1. **Shotliste vor dem ersten Credit.** Pro Shot stehen Handlung, Kamera, Licht-Block, Palette, Dauer und Zielmodell fest. Was nicht in der Shotliste steht, erfindet das Modell, und zwar bei jedem Anlauf anders.
2. **Keyframe zuerst, Freigabe durch die Person, dann Clip.** Ein Bild kostet wenig, ein Clip ein Vielfaches (Kosten vorher mit der Kostenschätzung des Tools ablesen). Clips entstehen erst, wenn die Person die Keyframes als Kontaktbogen gesehen und freigegeben hat. Das Startbild schlägt den Prompt: Licht, Ausschnitt und Figur werden im Bild richtig gemacht, nicht im Clip-Text.
3. **Referenzen immer mitgeben.** Figurenblatt, Orts-Plate und bei Loops das Endbild. Ohne Referenz driftet die Figur, egal wie gut der Text ist.
4. **Eine Variante pro Generierung.** `generations_count: 1`, kein Batch mit mehreren Fassungen desselben Shots. Zwei Varianten nur, wenn die Person ausdrücklich zwei vergleichen will. Mehrere Fassungen erzeugen heisst nicht wählen, sondern raten.
5. **Höchstens drei Anläufe pro Shot.** Sitzt der Clip nach dem dritten Anlauf nicht, ist der Keyframe oder die Shotliste falsch, nicht der Zufall. Dann zurück zu Schritt 1 oder 2, statt weiterzuwürfeln.
6. **Nachbessern mit einem Satz.** Symptom benennen («Hand klebt am Glas», «Zeitlupe ab Sekunde 3»), den passenden Fix ans Ende des Prompts, nur diesen Clip neu. Nie den ganzen Prompt umschreiben, sonst ändert sich auch, was schon stimmte.
7. **Kostenabfrage vor jedem teuren Clip** und vor jeder Serie ab fünf Clips. Claude nennt der Person die Summe vorher, bei Seedance immer. Vorher `balance` prüfen.
8. **Selbst prüfen, bevor die Person prüft.** Aus jedem Clip drei Frames ziehen (Anfang, Mitte, Ende) und gegen die acht Verräter unten prüfen: Hände, Haut, Schatten, Zeitlupe, schwebende Dinge, Text, Leerraum, Bewegung ohne Folge. Nur was besteht, kommt zur Person, mit dem Hinweis, was Claude geprüft hat.
9. **Nur menschlich mögliche Bewegungen, jede mit sichtbarer Quelle.** Nichts schwebt, flutscht hoch, taucht auf, zieht sich selbst an oder verwandelt sich. Jeder Gegenstand liegt oder hängt vor dem Einsatz im Startbild, und eine Person führt die Handlung sichtbar aus. Was im Endbild neu ist und im Startbild fehlt, erfindet das Modell aus dem Nichts. Figuren aus Schnee oder Knete bleiben leblos, bis die Geschichte sie erwachen lässt. Prüfung vor der Person: aus jedem Clip fünf bis sieben Frames ziehen und fragen, wer bewegt das und wo war es vorher.
10. **Jeder Film mit mehr als einer Einstellung beginnt mit festem Ort und festen Figuren.** Reihenfolge, nichts überspringen:
    1. **Ortsblatt:** der leere Raum aus mindestens drei Winkeln (vorne, seitlich, hinten), dazu Licht und Palette einmal festlegen.
    2. **Figurenblätter:** je Figur und je wichtigem Gegenstand ein Blatt mit Vorder-, Seiten- und Rückansicht, Gesicht neutral, Gesten und Mimik nicht vorgeben.
    3. **Storyboard mit Einstellungsgrössen** (Totale, Halbnah, Nah, von hinten) und Kamerastandorten, die Kamera bleibt auf einer Seite der Figurenachse (180-Grad-Regel).
    4. **Ankerbild:** ein Bild pro Ort, das die Person freigibt; alle weiteren Bilder entstehen mit Ortsblatt und Figurenblättern als Referenz, nie aus dem Gedächtnis.
    5. **Kontaktbogen von der Person freigeben lassen**, erst danach Clips.
    6. **Clips kurz (3 bis 5 s)**, jeder Clip mit Start- und Endbild oder mit Referenzmodell (Seedance); ein Bild aus dem Vorgängerclip ist der Start des nächsten. Driftet eine Figur, zurück auf das Originalblatt, nicht auf ein erzeugtes Bild.
    Quellen: Anbieter-Blogs und Anleitungen, also Sekundärquellen, dazu die Praxis von Stop-Motion-Studios mit einem festen Set. Kling nimmt nur ein Startbild, Seedance 2.0 bis zu 9 und 2.5 bis zu 30 Referenzen.

**Modellwahl**

| Zweck | Modell | Auflösung |
|---|---|---|
| Bilder aller Art | Nano Banana Pro | 2K; 4K nur für Druck |
| Clips Standard | Kling 3 Pro, Ton aus | 1080p direkt (720p spart kaum etwas) |
| Schlüsselshots mit schwieriger Bewegung, Loops mit Start- und Endbild | Seedance 2.5 | Entwurf 720p, Endfassung 1080p |
| Nie | 4K-Video, 15-Sekunden-Clips mit Handlung | Preis steigt linear, Trefferquote sinkt |

**Prompt-Vorlage für Clips** (auf Englisch, weil die Modelle darauf trainiert sind; Felder aus dem Raster unten, Licht-Block und Palette wörtlich aus der Shotliste):

```text
[Länge] s, 16:9, real-time, [Brennweite], [Filmlook].
Light: [eine Quelle, Richtung, Schattenkante, Hintergrund zwei Blenden dunkler].
Palette: [drei Farben + Akzent].
Subject lock: [the woman/man from the reference image] + [Kleidung, Accessoire].
Action: at 0 s [Verb + Material + Reaktion]; at 2 s [...]; at 4 s [...]; ends with [Zustand im letzten Bild].
Camera: [Position, Bewegung, Richtung].
Sound: none.
Rules: objects always supported, real hands with five fingers, visible skin pores, no readable text.
Avoid: slow motion, frame interpolation, floaty movement, morphing faces, plastic skin, beauty smoothing, extra fingers, floating objects, flat even lighting, coloured light without a source.
```

Für Bilder dieselbe Vorlage ohne Action-Zeitmarken, dafür mit Einstellungsgrösse und «no text, no logos». Formulierungen zwischen Shots wörtlich wiederholen, nicht umschreiben.

## Dirigieren statt beschreiben

Der grösste Qualitätssprung liegt nicht im Modell, sondern in der Prompt-Tiefe.

*Faul:* «Eine Frau macht Frühstück in einer Küche.»

*Dirigiert:* dieselbe Szene mit Alter und Kleidung, konkreter Handlung in ihrer Reihenfolge, Lichtquelle und -richtung, Kameraposition und -bewegung.

Wo nichts vorgegeben ist, erfindet das Modell, und bei jedem Anlauf etwas anderes. Jede offene Stelle ist eine Quelle für Ausschuss.

## Das Prompt-Raster

Acht Felder, in dieser Reihenfolge. Nicht jeder Clip braucht jedes Feld, aber ein weggelassenes Feld ist eine Entscheidung, die das Modell trifft.

| Feld | Wofür |
|---|---|
| Scene & Mood | Ein Satz: was passiert, welche Stimmung |
| Frame Map | Wo im Bild das Motiv sitzt, wie gross, wohin es sich bewegt |
| Subject Lock | Aussehen, das über den ganzen Clip identisch bleiben muss |
| Movement | Bewegungsablauf mit Zeitmarken (Sekunde 2.0, 5.0, 7.0) |
| Last Frame | Zustand am Ende, legt fest, worauf der Clip zuläuft |
| World Plate | Umgebung, Tageszeit, Lichtstimmung, Farbpalette |
| Sound Bed | Welche Geräusche, ob Musik oder nur Umgebungston |
| Camera Capture | Brennweite, Bewegung, Bildlook, Länge |

Die zwei wichtigsten Felder sind **Subject Lock** und **Movement mit Zeitmarken**. Ersteres verhindert, dass sich das Motiv im Lauf des Clips verändert. Zweiteres macht den Clip planbar, nötig, sobald mehrere Clips aneinandergeschnitten werden oder ein Text darauf sitzt.

## Start- und End-Frame

Die stärkste Technik, wenn ein bestehendes Bild erhalten bleiben soll.

Statt den Clip frei generieren zu lassen: zwei Standbilder erzeugen (Ausgangszustand und Endzustand) und das Videomodell dazwischen interpolieren lassen. Das Modell erfindet dann nur noch den Weg, nicht das Motiv. Zusätzlich braucht es einen kurzen Bewegungsprompt, der die Verwandlung beschreibt.

> [!warning] Aus der Praxis
> Bei einer flachen Zeichnung funktioniert das nur, wenn beide Bilder aus derselben Perspektive stammen. Zwei Ausschnitte desselben Wimmelbilds als Start und Ende ergeben zwangsläufig eine Kamerafahrt über ein Standbild: hübsch, aber tot.
>
> Wo Start- und Endbild sich unterscheiden, animiert das Modell den Unterschied. Ein weisser Kasten im Startbild und ein Logo im Endbild führen dazu, dass der Kasten hinaus- und das Logo hereinfährt. Beide Bilder an solchen Stellen gleich machen.
>
> Perspektivsprünge sind unmöglich. Von einer perspektivischen Ansicht auf eine flache Karte gibt es keine Kamerafahrt; acht Versuche brachten nichts. Lösung: ein Zwischenbild oder ein harter Schnitt.

## Konsistenz über mehrere Clips

Das eigentliche Problem längerer Videos: nicht ein guter Clip, sondern zwanzig, die zueinander passen.

- **Wiederkehrendes einmal festlegen und speichern** (in Higgsfield: Elements). Figuren, Orte, Stil. Danach in jeden Clip referenzieren statt neu beschreiben.
- **Referenzblatt pro Figur:** eine Grafik mit mehreren Ansichten derselben Figur, gleiche Beleuchtung, gleicher Hintergrund. Dient als Vorlage für alle weiteren Szenen.
- **Orte als eigenes Plate** anlegen, wenn sie mehrfach vorkommen. Sonst sieht dieselbe Location in jedem Clip anders aus.
- **Formulierungen wörtlich wiederholen.** Umformulieren zwischen zwei Clips erzeugt Abweichung, auch wenn es dasselbe meint.

## Einstellungen und Credits

- **1080p statt 4K.** Kostet ungefähr die Hälfte, generiert schneller, reicht für Präsentation und Web.
- **Kurze Clips statt 15 Sekunden.** Der Preis steigt ungefähr linear mit der Länge, die Trefferquote sinkt mit ihr.

> [!warning] Aus der Praxis
> Bei ruhigen Szenen ohne Handlungsablauf gilt das nicht. Ein Fünfzehnsekünder eines animierten Wimmelbilds (feste Kamera, viele kleine Bewegungen) sass beim zweiten Anlauf. Lange Clips sind dort riskant, wo etwas passieren muss, nicht dort, wo etwas lebt.

- Vor der ersten grossen Serie zwei, drei Testclips in Zielkonfiguration rechnen und den tatsächlichen Preis ablesen (die Kostenabfrage vor dem Generieren ist gratis). Hochrechnen, dann Tarif wählen. Preise ändern sich: siehe Anbieter.
- Realistisch sind zwei bis drei Anläufe pro brauchbarem Clip. Bei aufwendigen Modellen mehr.

## Mehrere Einstellungen aus Standbildern

Gilt für Szenen, die wie ein Spielfilm wirken sollen, also mit Totale, Nahaufnahme und Detail statt einer festen Kamera.

- **Ablauf pro Einstellung.** Figurenblatt einmal freigeben, dann das Startbild der Einstellung erzeugen und zeigen, erst nach der Freigabe der Clip. Ein Startbild reicht, ein Endbild nur, wo sich der Zustand ändert. Kontaktbogen prüfen: sechs Bilder pro Clip bei zwei Bildern pro Sekunde.
- **Eine Handlung besteht aus mehreren Shots.** Totale, Nahaufnahme der Hand oder des Gesichts, Detail, Reaktion. Jeder Shot wird mit 3 Sekunden erzeugt und im Schnitt auf 1.2 bis 2.5 Sekunden gekürzt.
- **Der Look kommt aus den Referenzbildern.** Figurenblatt und Szenenbild als `image_references` mitgeben, bei Folgebildern das vorherige Bild des Shots (Job-ID). Auch ein Foto einer früheren Version lässt sich als Referenz für die Figurenidentität verwenden, ohne den Look zu übertragen.
- **Startbild vor dem Clip.** Die Bewegung folgt dem Startbild. Zeigt es nur ein Auge (Seitenansicht), fehlt es im Clip auch. Gegenmittel: frontales Startbild mit «exactly two eyes» und im Clip-Prompt «both eyes stay open, no third eye».
- **Gegenstände, die am Körper bleiben sollen,** wörtlich benennen («the beanie stays on his head the whole time and never leaves it, no flying objects»). Ohne diesen Satz hob die Mütze beim Rutschen ab und flog davon.
- **Beschriftungen im Bild.** Das Modell setzte trotz «no labels» Bildunterschriften. Geholfen hat «Absolutely no text, no letters, no labels, no captions, no numbers anywhere in the image».
- **Deutliche Formänderung (schief, krumm).** Nano Banana hielt sich bei einer Änderung am Referenzblatt an die Vorlage und änderte nichts. GPT Image 2.6 mit quality `high` setzte sie um, übertrieb aber. Dann besser eine gerade Figur nehmen und die Schieflage über Kleidung und Haltung im Prompt erzeugen.
- **Slapstick im Prompt als Ablauf mit Zeitmarken.** «0.0 bis 1.4 s straffe Spannung, bei 1.4 s schnappt das Teil heraus, die Figur wird nach hinten geschleudert, dann Staub und Auffangen». Squash and Stretch kam so über Kling 4.0 an; ein Vergleichstest mit Seedance 2.5 steht aus.
- **Umzeichnen eines fertigen Clips** (Videoedit) behält die Bewegung und löst darum keine Frage nach Slapstick oder Tempo. Neue Clips aus neuen Startbildern waren hier der bessere Weg.

## Nachbessern statt neu bauen

Wenn ein Clip nicht sitzt: den sichtbaren Fehler in normaler Sprache benennen («klebt in der Bildmitte, während der Hintergrund vorbeizieht») statt den ganzen Prompt neu zu schreiben. Nur diesen einen Clip neu rechnen. Das spart Credits und verhindert, dass sich mit dem neuen Prompt auch alles andere verändert.

## Zusammenbau

Die Generierung liefert Rohmaterial, keinen Film. Der letzte Schritt läuft im Schnittprogramm:

1. Clips in Reihenfolge importieren
2. Tote Frames am Anfang und Ende jedes Clips wegschneiden
3. Durchlaufenden Umgebungston über die Schnitte legen
4. Eine Musikspur unter die ganze Sequenz
5. Export in Zielauflösung

## Sonderfall: gezeichnetes Ausgangsmaterial

Die Playbooks sind auf Fotorealismus gebaut. Bei Illustration, Comic oder Wimmelbild gilt:

- **Kamera-Vokabular streichen.** Begriffe wie anamorphotisch, Filmkorn, 24fps mit 180-Grad-Shutter ziehen das Modell Richtung Realfilm und damit weg vom Zeichenstil.
- **Referenzblätter neu schreiben.** Vorlagen für Fotorealismus enthalten Negativangaben gegen Illustration, also das Gegenteil.
- **Start- und End-Frame wird wichtiger,** weil der Zeichenstil sonst bei jedem Anlauf driftet.
- **Stil einmal explizit definieren** und als Element speichern, bevor der erste Clip entsteht.

> [!warning] Aus der Praxis
> Das Element hat weniger gebracht als erwartet. Die Stiltreue kam über die Referenzbilder, also darüber, das Originalbild bei jeder Generierung als `image_references` mitzugeben.
>
> Was tatsächlich funktioniert hat: pro Szene ein neues Bild erzeugen, mit dem Originalbild nur als Stilreferenz. Dann dieses Bild animieren, ohne Endbild. So entstehen echte Kamerapositionen mit Vordergrund und Tiefe statt Zoomfahrten über eine flache Zeichnung.

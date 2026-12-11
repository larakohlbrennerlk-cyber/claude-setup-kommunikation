---
description: Frage zu Video an den Video-Berater (Werkzeug, Ablauf, Modell, Kosten, Prompt, Effekte, Recht, Qualität)
argument-hint: "<Frage oder Shot-Beschreibung>"
---

Gib die Frage **$ARGUMENTS** an den Subagenten `video-berater` (Agent-Werkzeug,
`subagent_type: video-berater`). Er kennt das ganze Video-Setup aus dem Vault
(Higgsfield, ElevenLabs, HyperFrames, Resolve, die Skills `shortform-schnitt` und
`film-pipeline`, Effekte-Galerie, Content-Regelwerk, Recht), prüft die
Kontostände und antwortet mit Werkzeugwahl, Ablauf, Modellwahl, Kostenrechnung,
Prompt, Effektvorschlägen oder Qualitätsprüfung.

Gib seine Antwort unverändert an die Person weiter. Enthält sie Auswahlfragen,
stell sie als Klickfrage. Enthält sie einen Vorschlag, eine Notiz zu ändern,
setze ihn um, nachdem die Person zugestimmt hat.

Nichts generieren und nichts schneiden: das passiert erst, wenn die Person
Prompt, Plan und Kosten freigegeben hat, dann mit den Skills und Schnitt-Agenten.

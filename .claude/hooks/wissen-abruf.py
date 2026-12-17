#!/usr/bin/env python3
"""UserPromptSubmit: sucht im Vault nach Notizen, die zur Frage passen, und legt die Treffer vor die Antwort.

Damit Wissen aus dem Vault ohne Nachfrage in die Antwort einfliesst. Stdlib only, liest nur Markdown.
"""
import json, math, os, re, sys, unicodedata

ROOT = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
# Bei Video-Anfragen legt der Hook auf die Effekte-Galerie hin.
VIDEO = re.compile(r"\b(video|videos|reel|reels|tiktok|short|shorts|clip|clips|schnitt|schneiden|film|filme|"
                   r"erklaervideo|eventfilm|animation|animieren|motion|uebergang|uebergaenge|effekt|effekte|intro|outro|"
                   r"hyperframes|voiceover)\b")
SKIP = {".git", ".claude", "Vorlagen", "node_modules", "00-Eingang", "command-center", "Einstellungen"}
STOP = set("""
aber alle allem allen aller alles also auch dass dann dazu denn dich dies diese diesem diesen dieser dieses doch
dort durch eine einem einen einer eines einfach etwas euch gibt haben habe hast hatte hier ihre ihrem ihren ihrer
immer jetzt kann kannst keine machen mache macht mein meine meinem meinen meiner mich mehr muss musst noch nicht nein
nimm nimmst nur oder sein seine sind soll sollst sonst ueber und uns unter vom von vor warum was weil wenn werden
wer wie wieder will willst wir wird wirst wollen wurde zum zur zwischen bitte mal schon sehr gerne dafuer
fuenf drei vier sechs sieben gemacht machst sage sagen zeige zeig lies lese schau okay
""".split())


def norm(s):
    s = s.lower().replace("ß", "ss")
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue")):
        s = s.replace(a, b)
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


def tokens(text):
    out = []
    for w in re.findall(r"[A-Za-zÄÖÜäöüß0-9\-]{4,}", text):
        n = norm(w).strip("-")
        if len(n) < 4 or n in STOP or n.isdigit():
            continue
        out.append(n)
    return list(dict.fromkeys(out))


SUFFIX = ("ungen", "ung", "heit", "keit", "lich", "isch", "ern", "en", "er", "es", "em", "e", "n", "s")
SYNONYME = {
    "frist": ["deadline", "termin"], "deadline": ["frist", "termin"],
    "mail": ["gmail", "email", "e-mail"], "email": ["mail", "gmail"],
    "ki": ["kuenstliche intelligenz", "ai"], "kuenstliche": ["ki"],
    "video": ["film", "schnitt"], "aufgabe": ["task", "todo"], "thema": ["topic"],
    "beitrag": ["post", "reel"], "post": ["beitrag"], "kunde": ["kundschaft", "auftrag"],
    "strategie": ["konzept", "ziel"], "konzept": ["strategie"],
}


def stamm(t):
    for suf in SUFFIX:
        if len(t) - len(suf) >= 5 and t.endswith(suf):
            return t[: -len(suf)]
    return t


def erweitern(toks):
    out = []
    for t in toks:
        out.append((stamm(t), 1.0))
        for syn in SYNONYME.get(t, []):
            out.append((norm(syn), 0.5))
    seen, res = set(), []
    for t, w in out:
        if t not in seen:
            seen.add(t)
            res.append((t, w))
    return res


def kern(raw):
    body = re.sub(r"^---.*?---\s*", "", raw, flags=re.S)
    m = re.search(r">\s*\[!(?:info|abstract)\][^\n]*\n((?:>.*\n?)+)", body)
    if m:
        t = " ".join(l.lstrip("> ").strip() for l in m.group(1).splitlines())
    else:
        paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip() and not p.lstrip().startswith("#")]
        t = paras[0] if paras else ""
    t = re.sub(r"\[\[([^\]|]+)(\|[^\]]+)?\]\]", r"\1", t)
    return t[:380]


def main():
    try:
        prompt = json.load(sys.stdin).get("prompt", "")
    except Exception:
        return
    toks = tokens(prompt)
    if not toks:
        return
    docs = []
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP]
        for f in fn:
            if not f.endswith(".md"):
                continue
            p = os.path.join(dp, f)
            try:
                raw = open(p, encoding="utf-8").read()
            except Exception:
                continue
            m = re.search(r'titel:\s*"?([^\n"]+)', raw)
            head = norm(f[:-3] + " " + (m.group(1) if m else ""))
            docs.append((p, raw, head, norm(raw)))
    n = len(docs)
    q = erweitern(toks)
    df = {t: sum(1 for d in docs if t in d[3]) for t, _ in q}
    hits = []
    for p, raw, head, body in docs:
        rel = os.path.relpath(p, ROOT)
        score = 0.0
        for t, w in q:
            if not df[t]:
                continue
            idf = math.log(1 + n / df[t])
            tf = min(body.count(t), 5)
            if tf or t in head:
                score += w * idf * (tf + (4 if t in head else 0))
        if rel.startswith("routines/") or rel == "CLAUDE.md" or rel.endswith("Zuletzt-geaendert.base"):
            score *= 0.25
        if score >= 12:
            hits.append((score, p, raw))
    video = bool(VIDEO.search(norm(prompt)))
    if not hits and not video:
        return
    hits.sort(key=lambda h: -h[0])
    lines = ["Vault-Treffer zur Frage (automatisch gesucht, nicht von der Person angefordert). "
             "Lies die passenden Notizen ganz, bevor du antwortest, und nutze ihr Wissen, ohne dass danach gefragt werden muss. "
             "Geht es um Strategie, Projekte, Ideen oder Entscheidungen, dann bring aktiv Wissen aus verschiedenen Bereichen ein "
             "(Marken, Projekte, Fachwissen), verbinde es und schlage konkrete Kombinationen vor, "
             "mit Namen der Notizen, statt nur die gestellte Frage zu beantworten. "
             "Fachfragen beantwortest du zuerst allgemein, verknüpft aus Vault-Wissen und Webrecherche auf qualitativen Quellen "
             "(Primärstudien, Institute, offizielle Dokumentation), und kennzeichnest Quellen aus zweiter Hand. "
             "Eigene Projekte kommen nur kurz am Schluss als Anwendung. "
             "Nenne am Ende kurz, welche Notizen du benutzt hast."]
    if video:
        lines.append("Video-Anfrage erkannt: Lies Wissen/Video/Effekte-Galerie.md, falls vorhanden, und bring von dir aus "
                     "passende Effekte ein (Wort, Zeitpunkt und ein Satz Begründung). "
                     "Gebaute Effekte direkt einsetzen. Wo der Markenton es verlangt, ruhig bleiben "
                     "(Steckbrief der Marke beachten).")
    for _, p, raw in hits[:5]:
        ort = os.path.relpath(p, ROOT)
        lines.append(f"- {ort}: {kern(raw)}")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                             "additionalContext": "\n".join(lines)}}, ensure_ascii=False))


main()

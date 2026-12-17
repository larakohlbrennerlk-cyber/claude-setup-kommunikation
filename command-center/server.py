"""Command Center: lokaler Server für die Social-Media-Übersicht eines Teams oder einer Person.

Inspo, Redaktionsplan, Trends, Signale, Kompass und Effekte liegen als Markdown-Dateien in Daten/
(ein Eintrag pro Datei, Frontmatter mit JSON-Werten), im Vault lesbar und in Git versioniert.
Die Marken kommen aus den Unterordnern von ../Marken/ und aus den Einträgen selbst.
Aufgaben werden nur aus Notion gelesen, wenn NOTION_TOKEN und NOTION_TASKS_DB gesetzt sind.
Keine Abhängigkeiten ausser Python 3.9+.
  NOTION_TOKEN        optional, nur für die Aufgaben in «Heute»
  NOTION_TASKS_DB     optional, ID der Notion-Datenbank (Data Source) mit den Aufgaben
  ANTHROPIC_API_KEY   für «Link ablegen» und den Chat
  CC_MODEL            Claude-Modell für «Link ablegen» und den Chat
  CC_NAME             optional, Name für die Begrüssung in «Heute»
  PORT                Port des Servers (Standard 8765)
"""
import json, os, re, sys, time, datetime, unicodedata, subprocess, shutil, urllib.request, urllib.error, urllib.parse
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

ROOT = os.path.dirname(os.path.abspath(__file__))
STATIC = os.path.join(ROOT, "static")
DATEN = os.path.join(ROOT, "Daten")
BILDER = os.path.join(DATEN, "bilder")
NOTION = "https://api.notion.com/v1"
NOTION_VERSION = "2025-09-03"
MARKEN = os.path.normpath(os.path.join(ROOT, "..", "Marken"))
MODEL = os.environ.get("CC_MODEL", "claude-sonnet-5-5")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.4 Safari/605.1.15")
LISTS = ("marke", "plattform", "content_art", "tags")
NUMS = ("aufrufe", "gespeichert", "geteilt")


# ---- Dateiablage ------------------------------------------------------------

def parse_entry(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        return None
    e = {}
    for line in m.group(1).split("\n"):
        k, _, v = line.partition(": ")
        try:
            e[k] = json.loads(v)
        except ValueError:
            e[k] = v
    body = m.group(2)
    for head, text in re.findall(r"^## (.+?)\n\n(.*?)(?=\n## |\Z)", body, re.S | re.M):
        key = head.lower().replace("ü", "ue").replace("ö", "oe").replace("ä", "ae").replace("-", "_").replace(" ", "_")
        e[key] = text.strip()
    e["abschnitte"] = [[h.strip(), t.strip()] for h, t in re.findall(r"^## (.+?)\n\n(.*?)(?=\n## |\Z)", body, re.S | re.M)]
    for key in ("skizze", "beleg", "notiz"):
        e.setdefault(key, "")
    if "nachbau_skizze" in e:
        e["skizze"] = e["nachbau_skizze"]
    e["id"] = os.path.relpath(path, DATEN)
    e["datei"] = e["id"]
    for k in LISTS:
        if k in e and not isinstance(e[k], list):
            e[k] = [e[k]] if e[k] else []
    for k in NUMS:
        v = e.get(k)
        e[k] = v if isinstance(v, (int, float)) else None
    if e.get("bild") and not e["bild"].startswith("http"):
        e["bild"] = "/bilder/" + urllib.parse.quote(e["bild"])
    return e


def load_kind(kind):
    d = os.path.join(DATEN, kind)
    out = []
    if os.path.isdir(d):
        for f in sorted(os.listdir(d), reverse=True):
            if f.endswith(".md"):
                e = parse_entry(os.path.join(d, f))
                if e:
                    out.append(e)
    return out


def slug(s):
    s = unicodedata.normalize("NFC", s).lower()
    s = re.sub(r"[«»„“”\"'`*:/\\?<>|()\[\]!.,;]", "", s)
    s = re.sub(r"\s+", "-", s.strip())
    return re.sub(r"-+", "-", s)[:60].strip("-") or "eintrag"


def write_entry(kind, e, keys, parts):
    d = os.path.join(DATEN, kind)
    os.makedirs(d, exist_ok=True)
    key = e.get("termin") or e.get("eingang") or datetime.date.today().isoformat()
    path = os.path.join(d, "%s-%s.md" % (key, slug(e["titel"])))
    lines = ["---"]
    for k in keys:
        v = e.get(k, [] if k in LISTS else "")
        lines.append("%s: %s" % (k, json.dumps(v, ensure_ascii=False)))
    lines += ["---", "", "# " + e["titel"], ""]
    for head, k in parts:
        if e.get(k):
            lines += ["## " + head, "", e[k], ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path


INSPO_KEYS = ["titel", "marke", "plattform", "format", "status", "account", "link", "eingang", "gesehen",
              "quelle", "content_art", "wann", "bild", "notion", "stand"]
INSPO_PARTS = [("Nachbau-Skizze", "skizze"), ("Beleg", "beleg"), ("Notiz", "notiz")]


KINDS = ("Inspo", "Plan", "Trends", "Signale", "Kompass", "Effekte")


def entry_path(datei):
    full = os.path.normpath(os.path.join(DATEN, datei))
    kind = os.path.relpath(full, DATEN).split(os.sep)[0]
    if not full.startswith(DATEN + os.sep) or kind not in KINDS or not full.endswith(".md") or not os.path.isfile(full):
        raise RuntimeError("Eintrag nicht gefunden")
    return full


def set_field(datei, field, value):
    if field not in ("status", "entscheid"):
        raise RuntimeError("Feld nicht erlaubt")
    full = entry_path(datei)
    text = open(full, encoding="utf-8").read()
    head, sep, rest = text.partition("\n---\n")
    line = "%s: %s" % (field, json.dumps(value, ensure_ascii=False))
    if re.search(r"^%s: .*$" % field, head, re.M):
        head = re.sub(r"^%s: .*$" % field, lambda m: line, head, count=1, flags=re.M)
    else:
        head += "\n" + line
    head = re.sub(r"^stand: .*$", lambda m: 'stand: "%s"' % datetime.date.today().isoformat(), head, count=1, flags=re.M)
    open(full, "w", encoding="utf-8").write(head + sep + rest)


FIELD_RE = re.compile(r"^[a-z_]{2,24}$")
NO_EDIT = ("id", "datei", "notion")


def _line(k, v):
    return "%s: %s" % (k, json.dumps(v, ensure_ascii=False))


def _norm(k, v):
    if k == "bild":
        v = os.path.basename(str(v or ""))
    if k in LISTS:
        return v if isinstance(v, list) else ([v] if v else [])
    if k in NUMS or k == "reihenfolge":
        try:
            return int(v)
        except (TypeError, ValueError):
            return ""
    return v if v is not None else ""


def render_body(titel, sections):
    out = ["", "# " + titel, ""]
    for head, text in sections:
        if text and text.strip():
            out += ["## " + head, "", text.strip(), ""]
    return "\n".join(out)


def update_entry(datei, fields, parts):
    """Ändert Felder im Frontmatter und Abschnitte im Text einer bestehenden Datei."""
    full = entry_path(datei)
    text = open(full, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        raise RuntimeError("Datei hat kein Frontmatter")
    lines = m.group(1).split("\n")
    body = m.group(2)
    for k, v in (fields or {}).items():
        if not FIELD_RE.match(k) or k in NO_EDIT:
            raise RuntimeError("Feld nicht erlaubt: " + k)
        line = _line(k, _norm(k, v))
        for i, l in enumerate(lines):
            if l.startswith(k + ": "):
                lines[i] = line
                break
        else:
            lines.append(line)
    today = datetime.date.today().isoformat()
    for i, l in enumerate(lines):
        if l.startswith("stand: "):
            lines[i] = _line("stand", today)
            break
    else:
        lines.append(_line("stand", today))
    titel = (fields or {}).get("titel")
    old_title = re.search(r"^# (.*)$", body, re.M)
    titel = titel or (old_title.group(1) if old_title else "")
    sections = re.findall(r"^## (.+?)\n\n(.*?)(?=\n## |\Z)", body, re.S | re.M)
    sections = [[h, t.strip()] for h, t in sections]
    for head, val in (parts or {}).items():
        for sec in sections:
            if sec[0] == head:
                sec[1] = val
                break
        else:
            sections.append([head, val])
    open(full, "w", encoding="utf-8").write("---\n" + "\n".join(lines) + "\n---\n" + render_body(titel, sections))


def create_entry(kind, fields, parts):
    """Legt eine neue Datei an. Die Felder übernimmt es von der ersten bestehenden Datei der Art."""
    if kind not in KINDS:
        raise RuntimeError("Art nicht erlaubt")
    titel = (fields.get("titel") or "").strip()
    if not titel:
        raise RuntimeError("Titel fehlt")
    d = os.path.join(DATEN, kind)
    os.makedirs(d, exist_ok=True)
    keys = []
    for f in sorted(os.listdir(d)):
        if f.endswith(".md"):
            m = re.match(r"---\n(.*?)\n---", open(os.path.join(d, f), encoding="utf-8").read(), re.S)
            if m:
                keys = [l.partition(": ")[0] for l in m.group(1).split("\n")]
                break
    for k in fields:
        if not FIELD_RE.match(k) or k in NO_EDIT:
            raise RuntimeError("Feld nicht erlaubt: " + k)
        if k not in keys:
            keys.append(k)
    today = datetime.date.today().isoformat()
    fields = dict(fields, stand=today)
    lines = ["---"] + [_line(k, _norm(k, fields.get(k))) for k in keys if k != "notion"] + ["---"]
    sections = list((parts or {}).items())
    path = os.path.join(d, "%s-%s.md" % (fields.get("termin") or today, slug(titel)))
    if os.path.exists(path):
        raise RuntimeError("Es gibt schon einen Eintrag mit diesem Titel")
    open(path, "w", encoding="utf-8").write("\n".join(lines) + "\n" + render_body(titel, sections))
    return os.path.relpath(path, DATEN)


def delete_entry(datei):
    os.remove(entry_path(datei))


import base64


def upload_image(name, b64):
    """Speichert ein hochgeladenes Bild unter Daten/bilder/ und gibt den Dateinamen zurück."""
    ext = os.path.splitext(name or "")[1].lower()
    if ext not in (".jpg", ".jpeg", ".png", ".webp", ".gif"):
        raise RuntimeError("Nur jpg, png, webp oder gif")
    data = base64.b64decode(b64.split(",")[-1])
    if len(data) > 8 * 1024 * 1024:
        raise RuntimeError("Bild ist grösser als 8 MB")
    os.makedirs(BILDER, exist_ok=True)
    fn = "%s-%d%s" % (slug(os.path.splitext(name)[0])[:40], int(time.time()), ext)
    with open(os.path.join(BILDER, fn), "wb") as f:
        f.write(data)
    return fn


def to_plan(datei, status, marke=None):
    """Legt aus einer Inspo-Karte einen Plan-Eintrag an (oder verschiebt den vorhandenen)."""
    src = parse_entry(entry_path(datei))
    if not datei.startswith("Inspo/"):
        raise RuntimeError("Nur Inspo-Karten können in den Plan")
    for p in load_kind("Plan"):
        if p.get("vault") == datei:
            update_entry(p["datei"], {"status": status}, {})
            set_field(datei, "status", "Im Plan")
            return p["datei"]
    m = marke or (src["marke"][0] if src.get("marke") else "")
    notiz = "Aus Inspo: %s" % src["titel"]
    if src.get("skizze"):
        notiz += "\n\n" + src["skizze"]
    path = create_entry("Plan", {"titel": src["titel"], "marke": [m] if m else [], "format": src.get("format", ""),
                                 "status": status, "herkunft": "Inspo", "vault": datei, "link": src.get("link", ""),
                                 "bild": urllib.parse.unquote(os.path.basename(src["bild"])) if src.get("bild") and src["bild"].startswith("/bilder/") else ""},
                        {"Notiz": notiz})
    set_field(datei, "status", "Im Plan")
    return path



# ---- Trends weiterverarbeiten -------------------------------------------------

def _gruppen_lesen():
    pfad = os.path.join(DATEN, "Trends-Gruppen.md")
    out = {}
    if os.path.isfile(pfad):
        cur = None
        for z in open(pfad, encoding="utf-8").read().splitlines():
            if z.startswith("## "):
                cur = z[3:].strip(); out[cur] = []
            elif cur is not None and z.strip():
                out[cur].append(z.strip())
    return {k: " ".join(v) for k, v in out.items()}


def _gruppen_schreiben(g):
    kopf = ("# Trend-Gruppen\n\nZusammenfassung pro Gruppe, zwei Sätze, über alle Marken. "
            "Wird im Command Center unter «Trends» angezeigt und dort auch bearbeitet.\n\n")
    text = kopf + "".join("## %s\n\n%s\n\n" % (k, v) for k, v in g.items())
    open(os.path.join(DATEN, "Trends-Gruppen.md"), "w", encoding="utf-8").write(text)


def gruppe_speichern(name, text, alt=None):
    """Legt eine Gruppe an, ändert ihre Zusammenfassung oder benennt sie um (Trends ziehen mit)."""
    name = (name or "").strip()
    if not name or name.startswith("#") or "\n" in name:
        raise RuntimeError("Gruppenname fehlt oder ist ungültig")
    g = _gruppen_lesen()
    alt = (alt or "").strip() or None
    if alt and alt != name:
        if name in g:
            raise RuntimeError("Es gibt schon eine Gruppe «%s»" % name)
        g = {(name if k == alt else k): (text if k == alt else v) for k, v in g.items()}
        for t in load_kind("Trends"):
            if t.get("gruppe") == alt:
                update_entry(t["datei"], {"gruppe": name}, {})
    g[name] = (text or "").strip()
    _gruppen_schreiben(g)


def gruppe_loeschen(name):
    """Löscht die Gruppe; ihre Trends bleiben erhalten und stehen danach unter «Ohne Gruppe»."""
    g = _gruppen_lesen()
    g.pop(name, None)
    _gruppen_schreiben(g)
    for t in load_kind("Trends"):
        if t.get("gruppe") == name:
            update_entry(t["datei"], {"gruppe": ""}, {})


def bulk(dateien, fields, marke_dazu=None, tag_dazu=None):
    """Wendet dieselben Felder auf mehrere Einträge an; marke_dazu fügt eine Marke hinzu."""
    for d in dateien:
        f = dict(fields or {})
        if marke_dazu:
            m = parse_entry(entry_path(d)).get("marke") or []
            if marke_dazu not in m:
                f["marke"] = m + [marke_dazu]
        if tag_dazu:
            t = parse_entry(entry_path(d)).get("tags") or []
            if tag_dazu not in t:
                f["tags"] = t + [tag_dazu]
        if f:
            update_entry(d, f, {})
    return len(dateien)


def convert(datei, art, marke):
    """Macht aus einem Eintrag (Trend, Signal, Inspo) einen Plan-Eintrag (Idee) oder eine Inspo-Karte."""
    src = parse_entry(entry_path(datei))
    if art not in ("Plan", "Inspo"):
        raise RuntimeError("Umwandeln geht nur in Plan oder Inspo")
    m = marke if marke and marke != "Alle" else ""
    for p in load_kind(art):
        if p.get("vault") == datei or p.get("quelle_eintrag") == datei:
            return p["datei"]
    notiz = "Aus %s: %s" % (datei.split("/")[0], src["titel"])
    for k in ("grund", "uebertragung_offen", "beleg", "text"):
        if src.get(k):
            notiz += "\n\n" + src[k]
    if art == "Plan":
        felder = {"titel": src["titel"], "marke": [m] if m else [], "status": "Idee", "herkunft": datei.split("/")[0],
                  "vault": datei, "link": src.get("link", "")}
        teile = {"Notiz": notiz}
    else:
        felder = {"titel": src["titel"], "marke": [m] if m else [], "status": "Neu", "link": src.get("link", ""),
                  "quelle_eintrag": datei, "eingang": datetime.date.today().isoformat()}
        teile = {"Notiz": notiz}
    neu = create_entry(art, felder, teile)
    if datei.startswith("Trends/") and art == "Plan":
        update_entry(datei, {"entscheid": "Im Plan"}, {})
    return neu


# ---- Chat mit Claude --------------------------------------------------------

CHAT_TOOLS = [
    {"name": "eintrag_lesen", "description": "Liest einen Eintrag vollständig (Felder und Texte).",
     "input_schema": {"type": "object", "properties": {"datei": {"type": "string"}}, "required": ["datei"]}},
    {"name": "eintrag_anlegen", "description": "Legt einen neuen Eintrag an. art: Inspo, Plan, Trends, Kompass, Signale oder Effekte. felder: Frontmatter (titel, marke als Liste, status ...). teile: Textabschnitte, z. B. {\"Notiz\": \"...\"}.",
     "input_schema": {"type": "object", "properties": {"art": {"type": "string"}, "felder": {"type": "object"}, "teile": {"type": "object"}}, "required": ["art", "felder"]}},
    {"name": "eintrag_aendern", "description": "Ändert Felder und/oder Textabschnitte eines bestehenden Eintrags. Nur angegebene Felder werden geändert.",
     "input_schema": {"type": "object", "properties": {"datei": {"type": "string"}, "felder": {"type": "object"}, "teile": {"type": "object"}}, "required": ["datei"]}},
    {"name": "inspo_in_plan", "description": "Legt aus einer Inspo-Karte einen Plan-Eintrag an. status: Idee, Geplant, In Bearbeitung, Fertig oder Gepostet.",
     "input_schema": {"type": "object", "properties": {"datei": {"type": "string"}, "status": {"type": "string"}}, "required": ["datei", "status"]}},
]


def chat_context(marke, ansicht, offen):
    lines = []
    for kind in ("Inspo", "Plan", "Trends", "Kompass", "Signale", "Effekte"):
        for e in load_kind(kind):
            ms = e.get("marke") or []
            if marke in ms or (kind in ("Trends", "Effekte") and "Alle" in ms):
                state = e.get("status") or e.get("entscheid") or e.get("bereich") or ""
                extra = ""
                if kind == "Kompass":
                    extra = " | " + (e.get("text") or "")[:220].replace("\n", " ")
                if kind == "Plan":
                    extra = " | termin %s | hook %s | aufrufe %s" % (e.get("termin") or "-", (e.get("hook") or "-")[:60], e.get("aufrufe"))
                lines.append("%s | %s | %s | %s%s" % (kind, e["datei"], e["titel"][:90], state, extra))
    return "\n".join(lines)


def chat(messages, kontext, tools=None, zusatz=""):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY fehlt. Setze die Umgebungsvariable und starte das Command Center neu.")
    marke = kontext.get("marke", "")
    system = ("Du bist Claude im Command Center, einer lokalen Social-Media-Zentrale. Gewählte Marke: %s. "
              "Ansicht: %s. Geöffneter Eintrag: %s. Heute ist %s.\n"
              "Du kannst Einträge lesen, anlegen und ändern. Löschen kannst du nicht; weise dann auf den Knopf «Löschen» im Eintrag hin. "
              "Ändere nur, was die Person verlangt, und nenne danach in einem Satz, was du geändert hast (Datei und Feld). "
              "Frag zurück, wenn Marke, Termin oder Status unklar sind, statt zu raten. "
              "Schreibe auf Deutsch in Schweizer Schreibweise (ss statt ß), nüchtern, ohne Pointen und ohne wertende Adjektive ohne Beleg. "
              "Zahlen und Fakten nur aus den Einträgen; wo etwas fehlt, sag es.\n" + zusatz + "\n\n"
              "Einträge dieser Marke (Art | Datei | Titel | Status):\n%s") % (
        marke, kontext.get("ansicht", ""), kontext.get("offen") or "keiner", datetime.date.today().isoformat(),
        chat_context(marke, kontext.get("ansicht"), kontext.get("offen")))
    msgs = [{"role": m["role"], "content": m["content"]} for m in messages if m.get("content")]
    changed = []
    for _ in range(8):
        body = {"model": MODEL, "max_tokens": 2000, "system": system, "tools": tools or CHAT_TOOLS, "messages": msgs}
        req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
                                     headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                out = json.load(r)
        except urllib.error.HTTPError as e:
            raise RuntimeError("Claude-API: %s %s" % (e.code, e.read().decode()[:200]))
        msgs.append({"role": "assistant", "content": out["content"]})
        uses = [b for b in out["content"] if b.get("type") == "tool_use"]
        if not uses:
            return "".join(b.get("text", "") for b in out["content"]).strip(), changed
        results = []
        for u in uses:
            i = u["input"]
            try:
                if u["name"] == "eintrag_lesen":
                    e = parse_entry(entry_path(i["datei"]))
                    res = json.dumps({k: v for k, v in e.items() if k not in ("id",)}, ensure_ascii=False)[:6000]
                elif u["name"] == "eintrag_anlegen":
                    res = "Angelegt: " + create_entry(i["art"], i.get("felder", {}), i.get("teile"))
                    changed.append(res)
                elif u["name"] == "eintrag_aendern":
                    update_entry(i["datei"], i.get("felder"), i.get("teile"))
                    res = "Geändert: " + i["datei"]
                    changed.append(res)
                elif u["name"] == "notiz_ablegen":
                    res = "Notiz: " + notiz_ablegen(i["titel"], i["text"])
                    changed.append(res)
                elif u["name"] == "inspo_in_plan":
                    res = "Plan-Eintrag: " + to_plan(i["datei"], i["status"], marke)
                    changed.append(res)
                else:
                    res = "Unbekanntes Werkzeug"
            except Exception as e:
                res = "Fehler: %s" % e
            results.append({"type": "tool_result", "tool_use_id": u["id"], "content": res})
        msgs.append({"role": "user", "content": results})
    return "Ich habe nach acht Schritten abgebrochen. Sag mir, was noch fehlt.", changed


# ---- Eingang: ablegen per Drag and Drop, Claude ordnet ein -------------------

EINGANG_TOOLS = CHAT_TOOLS + [
    {"name": "notiz_ablegen", "description": "Legt Wissen (Artikel, Recherche, PDF, Erkenntnisse übers Social-Media-Machen) als Notiz unter Wissen/Social-Media/ ab. text ist Markdown mit höchstens zwei Sätzen Zusammenfassung zuerst.",
     "input_schema": {"type": "object", "properties": {"titel": {"type": "string"}, "text": {"type": "string"}}, "required": ["titel", "text"]}},
]
EINGANG_ZUSATZ = (
    "AUFGABE EINGANG: Die Person hat Material abgelegt. Ordne jedes Stück genau einmal ein und lege es mit den Werkzeugen ab:\n"
    "- Ein einzelner Beitrag, den man fast 1:1 nachbauen kann (Link, Screenshot, Video): art Inspo mit marke, plattform, format, status «Neu», link, eingang (heute), "
    "gesehen (nur «Video angeschaut», «Screenshots», «nur Text und Zahlen» oder «nicht gesehen», je nachdem, was du wirklich hattest), quelle, bild (Dateiname, falls genannt); Abschnitte «Nachbau-Skizze» und «Beleg».\n"
    "- Eine einzelne Beobachtung (Sound, Format-Muster, Zahl, Meldung), die man nicht nachbaut: art Signale mit marke, plattform, datum (heute), herkunft «Person», Abschnitt «Beleg».\n"
    "- Wissen, Artikel, Recherche, PDF: notiz_ablegen.\n"
    "- Ein Plan-Eintrag oder Hook wird hier nicht erfunden. Ideen und Hooks entstehen im Kursschritt «Hook und Konzept».\n"
    "Erfinde nichts: Was du nicht gesehen hast (Videoinhalt, Instagram ohne Anmeldung), steht als «nicht gesehen» da. "
    "Schreibe am Ende pro Stück eine Zeile: Was es ist, wo es liegt (Art und Titel). Frag zurück, wenn die Marke unklar ist.")


def notiz_ablegen(titel, text):
    d = os.path.normpath(os.path.join(ROOT, "..", "Wissen", "Social-Media"))
    os.makedirs(d, exist_ok=True)
    today = datetime.date.today().isoformat()
    path = os.path.join(d, "%s-%s.md" % (today, slug(titel)))
    if os.path.exists(path):
        raise RuntimeError("Es gibt schon eine Notiz mit diesem Titel")
    open(path, "w", encoding="utf-8").write('---\ntitel: "%s"\nbereich: Wissen\nstand: %s\n---\n\n# %s\n\n%s\n' % (
        titel.replace('"', "'"), today, titel, text.strip()))
    return os.path.relpath(path, os.path.join(ROOT, ".."))


def eingang(items, marke):
    """Nimmt abgelegte Links, Bilder, Videos, PDFs und Texte entgegen und lässt Claude sie einordnen."""
    blocks = []
    for it in items[:10]:
        name = it.get("name") or "Eintrag"
        mime = it.get("typ") or ""
        if "daten" not in it:
            t = (it.get("text") or "").strip()
            if re.match(r"^https?://\S+$", t):
                info = fetch_post(t)
                blocks.append({"type": "text", "text": "Link: %s\nGelesen (ohne Anmeldung): %s" % (t, json.dumps(info, ensure_ascii=False)[:3000])})
            elif t:
                blocks.append({"type": "text", "text": "Text:\n" + t[:20000]})
            continue
        raw = base64.b64decode(it["daten"].split(",")[-1])
        if len(raw) > 30 * 1024 * 1024:
            blocks.append({"type": "text", "text": "Datei %s ist grösser als 30 MB und wurde nicht abgelegt." % name})
            continue
        if mime.startswith("image/"):
            fn = upload_image(name, it["daten"])
            blocks.append({"type": "text", "text": "Bild «%s», gespeichert als bild=%s" % (name, fn)})
            blocks.append({"type": "image", "source": {"type": "base64", "media_type": mime, "data": base64.b64encode(raw).decode()}})
        elif mime == "application/pdf":
            blocks.append({"type": "text", "text": "PDF «%s»" % name})
            blocks.append({"type": "document", "source": {"type": "base64", "media_type": mime, "data": base64.b64encode(raw).decode()}})
        elif mime.startswith("text/") or name.lower().endswith((".md", ".txt")):
            blocks.append({"type": "text", "text": "Datei «%s»:\n%s" % (name, raw.decode("utf-8", "replace")[:20000])})
        else:
            d = os.path.normpath(os.path.join(ROOT, "..", "00-Eingang"))
            os.makedirs(d, exist_ok=True)
            fn = "%s-%d%s" % (slug(os.path.splitext(name)[0])[:40], int(time.time()), os.path.splitext(name)[1].lower())
            open(os.path.join(d, fn), "wb").write(raw)
            blocks.append({"type": "text", "text": "Datei «%s» (%s) gespeichert unter 00-Eingang/%s. Der Inhalt wurde nicht gesichtet; gesehen = «nicht gesehen», den Ablageort nennst du im Abschnitt Beleg." % (name, mime or "unbekannt", fn)})
    if not blocks:
        raise RuntimeError("Nichts zum Ablegen")
    antwort, geaendert = chat([{"role": "user", "content": blocks}], {"marke": marke, "ansicht": "Eingang"}, EINGANG_TOOLS, EINGANG_ZUSATZ)
    return {"antwort": antwort, "geaendert": geaendert}


# ---- Aufgaben aus Notion (optional) -----------------------------------------

def notion(method, path, body=None):
    token = os.environ.get("NOTION_TOKEN", "")
    req = urllib.request.Request(
        NOTION + path, method=method,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + token, "Notion-Version": NOTION_VERSION,
                 "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError("Notion %s: %s" % (e.code, e.read().decode()[:300]))


def _txt(p):
    arr = (p or {}).get("title") or (p or {}).get("rich_text") or []
    return "".join(x.get("plain_text", "") for x in arr)


def _sel(p):
    s = (p or {}).get("select") or (p or {}).get("status")
    return s["name"] if s else ""


def load_aufgaben():
    if not (os.environ.get("NOTION_TOKEN") and os.environ.get("NOTION_TASKS_DB")):
        return None
    out, cursor = [], None
    while True:
        b = {"page_size": 100, "filter": {"property": "Erledigt", "checkbox": {"equals": False}}}
        if cursor:
            b["start_cursor"] = cursor
        r = notion("POST", "/data_sources/%s/query" % os.environ["NOTION_TASKS_DB"], b)
        for pg in r["results"]:
            p = pg["properties"]
            d = (p.get("Fällig") or {}).get("date")
            out.append({"id": pg["id"], "url": pg["url"], "titel": _txt(p.get("Aufgabe")),
                        "bereich": _sel(p.get("Bereich")), "faellig": d["start"][:10] if d else "",
                        "prio": _sel(p.get("Priorität"))})
        if not r.get("has_more"):
            return out
        cursor = r["next_cursor"]


def load_gruppen():
    """Liest Daten/Trends-Gruppen.md: pro «## Gruppe» ein Text mit der Zusammenfassung."""
    pfad = os.path.join(DATEN, "Trends-Gruppen.md")
    if not os.path.isfile(pfad):
        return {}
    out, cur = {}, None
    for z in open(pfad, encoding="utf-8").read().splitlines():
        if z.startswith("## "):
            cur = z[3:].strip(); out[cur] = []
        elif cur is not None and z.strip():
            out[cur].append(z.strip())
    return {k: " ".join(v) for k, v in out.items()}


def load_marken(data):
    """Marken aus den Unterordnern von ../Marken/ (ohne Ordner mit Unterstrich oder Punkt vorn)
    und aus den marke-Werten der Einträge. «Alle» ist keine Marke, sondern gilt für jede."""
    namen = []
    if os.path.isdir(MARKEN):
        namen += [n for n in sorted(os.listdir(MARKEN))
                  if os.path.isdir(os.path.join(MARKEN, n)) and not n.startswith(("_", "."))]
    for kind in ("inspo", "plan", "trends", "signale", "kompass", "effekte"):
        for e in data[kind]:
            for m in e.get("marke") or []:
                if m and m != "Alle" and m not in namen:
                    namen.append(m)
    return namen


def load_data():
    data = {"inspo": load_kind("Inspo"), "plan": load_kind("Plan"), "kompass": load_kind("Kompass"),
            "trends": load_kind("Trends"), "trendgruppen": load_gruppen(), "effekte": load_kind("Effekte"),
            "signale": load_kind("Signale"), "source": "dateien", "name": os.environ.get("CC_NAME", ""),
            "today": datetime.date.today().isoformat(), "aufgaben": [], "aufgaben_quelle": "fehlt"}
    data["marken"] = load_marken(data)
    try:
        a = load_aufgaben()
        if a is not None:
            data["aufgaben"], data["aufgaben_quelle"] = a, "notion"
    except Exception as e:
        data["aufgaben_quelle"] = "Fehler: %s" % e
    return data


# ---- Link analysieren -------------------------------------------------------

def http_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "de,en;q=0.8"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def fetch_post(url):
    """Holt, was ohne Login lesbar ist. TikTok-Videos liefern Titelbild und Zahlen,
    Instagram liefert ohne Login meist nichts."""
    info = {"url": url, "plattform": "TikTok" if "tiktok.com" in url else
            "Instagram" if "instagram.com" in url else "", "cover": "", "text": "", "gesehen": "nicht gesehen"}
    try:
        html = http_get(url)
    except Exception as e:
        info["fehler"] = "Seite nicht lesbar (%s)" % e
        return info
    m = re.search(r'"originCover":"([^"]+)"', html)
    if m:
        info["cover"] = m.group(1).encode().decode("unicode_escape")
    for key in ("desc", "playCount", "diggCount", "shareCount", "commentCount", "collectCount", "uniqueId"):
        m = re.search(r'"%s":("?)([^",}]+)\1' % key, html)
        if m:
            info[key] = m.group(2)
    og = re.search(r'<meta property="og:description" content="([^"]*)"', html)
    if og:
        info["text"] = og.group(1)
    if info.get("desc") or info["text"]:
        info["gesehen"] = "nur Text und Zahlen"
    return info


def claude_json(prompt):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY fehlt")
    body = {"model": MODEL, "max_tokens": 1500, "messages": [{"role": "user", "content": prompt}]}
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
                                 headers={"x-api-key": key, "anthropic-version": "2023-06-01",
                                          "content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=90) as r:
        out = json.load(r)
    text = "".join(b.get("text", "") for b in out["content"])
    return json.loads(text[text.index("{"): text.rindex("}") + 1])


def analyze(url, marke):
    info = fetch_post(url)
    prompt = (
        "Du legst einen Social-Media-Beitrag in der Inspo-Datenbank ab. "
        "Schreibe nüchtern auf Deutsch (Schweizer Schreibweise, ss statt ß), ohne Werbesprache, "
        "ohne Gedankenstriche. Erfinde nichts: Was du nicht gesehen hast, steht als «nicht gesehen» da. "
        "Du siehst nur den folgenden Text und diese Zahlen, nicht das Video.\n\n"
        "Marke: %s\nGelesene Daten: %s\n\n"
        "Antworte nur mit JSON mit den Schlüsseln: titel (kurz, Hook oder Formatname), "
        "account (mit @), format (eins von Reel, Post, Karussell, Story, Video), "
        "beleg (ein bis zwei Sätze mit Aufrufen, Datum, Likes soweit gelesen und was nicht lesbar war), "
        "skizze (Nachbau-Skizze in drei bis fünf Sätzen: was passiert, was wird getauscht, "
        "was aus dem Beitrag nicht bekannt ist)." % (marke, json.dumps(info, ensure_ascii=False)))
    res = claude_json(prompt)
    res["info"] = info
    res["marke"] = marke
    return res


def store_cover(cover_url, name):
    """Lädt das Titelbild herunter und legt es unter Daten/bilder/ ab (die CDN-Links laufen ab)."""
    try:
        req = urllib.request.Request(cover_url, headers={"User-Agent": UA, "Referer": "https://www.tiktok.com/"})
        with urllib.request.urlopen(req, timeout=25) as r:
            data = r.read()
        if len(data) < 2000:
            return ""
        os.makedirs(BILDER, exist_ok=True)
        fn = name + ".jpg"
        with open(os.path.join(BILDER, fn), "wb") as f:
            f.write(data)
        return fn
    except Exception:
        return ""


PROFIL = os.environ.get("CC_BROWSER_PROFIL") or os.path.join(os.path.expanduser("~"), ".command-center-browser")


def finde_browser():
    """Chrome oder Edge auf diesem Computer (Windows, Mac, Linux). Umgebungsvariable CC_BROWSER überschreibt."""
    if os.environ.get("CC_BROWSER"):
        return os.environ["CC_BROWSER"]
    kandidaten = []
    for base in (os.environ.get("PROGRAMFILES"), os.environ.get("PROGRAMFILES(X86)"), os.environ.get("LOCALAPPDATA")):
        if base:
            kandidaten += [os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"),
                           os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe")]
    kandidaten += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                   "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    for k in kandidaten:
        if os.path.isfile(k):
            return k
    for n in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge"):
        w = shutil.which(n)
        if w:
            return w
    return ""


def browser_anmelden(url):
    """Öffnet ein sichtbares Browserfenster mit eigenem Profil, in dem man sich einmal anmeldet."""
    b = finde_browser()
    if not b:
        raise RuntimeError("Weder Chrome noch Edge gefunden")
    if not re.match(r"^https://(www\.)?(tiktok|instagram)\.com/", url):
        raise RuntimeError("Nur TikTok oder Instagram")
    subprocess.Popen([b, "--user-data-dir=" + PROFIL, "--no-first-run", "--no-default-browser-check", url])
    return {"ok": True, "profil": PROFIL}


def seite_mit_login(url):
    """Liest eine Seite mit dem angemeldeten Profil (Chrome oder Edge ohne Fenster)."""
    b = finde_browser()
    if not b:
        raise RuntimeError("Weder Chrome noch Edge gefunden")
    if not os.path.isdir(PROFIL):
        raise RuntimeError("Noch nicht angemeldet")
    r = subprocess.run([b, "--headless=new", "--disable-gpu", "--no-sandbox", "--user-data-dir=" + PROFIL,
                        "--virtual-time-budget=15000", "--dump-dom", url],
                       capture_output=True, timeout=90)
    html = r.stdout.decode("utf-8", "replace")
    if len(html) < 500:
        raise RuntimeError("Browser lieferte nichts (ist das Anmeldefenster noch offen? Bitte schliessen)")
    return html


def cover_aus_html(html):
    for pat in (r'"originCover":"([^"]+)"', r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"',
                r'<meta[^>]+content="([^"]+)"[^>]+property="og:image"',
                r'<img[^>]+src="(https://[^"]*tiktokcdn[^"]+)"'):
        m = re.search(pat, html)
        if m:
            u = m.group(1)
            try:
                u = u.encode().decode("unicode_escape") if "\\u" in u else u
            except Exception:
                pass
            return u.replace("&amp;", "&")
    return ""


def bild_holen(datei):
    """Holt das Vorschaubild zum Link eines Eintrags (TikTok-Cover, sonst og:image) und trägt es ein."""
    e = parse_entry(entry_path(datei))
    link = (e or {}).get("link", "")
    if not link:
        raise RuntimeError("Kein Link im Eintrag")
    cover = fetch_post(link).get("cover", "")
    if not cover:
        try:
            html = http_get(link)
            m = re.search(r'<meta property="og:image" content="([^"]+)"', html)
            cover = m.group(1).replace("&amp;", "&") if m else ""
        except Exception:
            cover = ""
    fn = store_cover(cover, slug(e["titel"])) if cover else ""
    if not fn:
        if re.match(r"https?://(www\.)?(tiktok|instagram)\.com/", link) and not re.search(r"/(video|photo|reel|reels|p|tv)/", link):
            raise RuntimeError("Der Link führt auf ein Profil, nicht auf einen Beitrag (Profilbild wäre kein Vorschaubild)")
        try:
            c2 = cover_aus_html(seite_mit_login(link))
        except Exception as x:
            raise RuntimeError("Ohne Login kein Bild, und mit Login: %s" % x)
        fn = store_cover(c2, slug(e["titel"])) if c2 else ""
    if not fn:
        raise RuntimeError("Auch mit Login kein Bild gefunden")
    update_entry(datei, {"bild": fn}, {})
    return fn


def bilder_fehlen_holen():
    """Versucht für alle Inspo-Karten ohne Bild, aber mit Link, das Vorschaubild zu holen."""
    ok, nein = 0, []
    for e in load_kind("Inspo"):
        if e.get("bild") or not e.get("link"):
            continue
        try:
            bild_holen(e["datei"])
            ok += 1
        except Exception as x:
            nein.append(e["titel"])
    return {"geholt": ok, "nicht": nein}


def save_inspo(res):
    info = res["info"]
    e = {"titel": res["titel"][:200], "marke": [res["marke"]], "account": res.get("account", ""),
         "plattform": [info["plattform"]] if info.get("plattform") else [],
         "format": res.get("format", "") if res.get("format") in ("Reel", "Post", "Karussell", "Story", "Video") else "",
         "status": "Neu", "link": info["url"], "eingang": datetime.date.today().isoformat(),
         "gesehen": info.get("gesehen", "nicht gesehen"), "quelle": "eigene Messung",
         "skizze": res.get("skizze", ""), "beleg": res.get("beleg", ""), "stand": datetime.date.today().isoformat()}
    if info.get("cover"):
        e["bild"] = store_cover(info["cover"], slug(e["titel"]))
    path = write_entry("Inspo", e, INSPO_KEYS, INSPO_PARTS)
    return os.path.relpath(path, ROOT)


# ---- HTTP -------------------------------------------------------------------

TYPES = {".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".svg": "image/svg+xml"}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path
        if path == "/api/data":
            try:
                return self.send(200, load_data())
            except Exception as e:
                return self.send(502, {"fehler": str(e)})
        if path == "/api/status":
            return self.send(200, {"notion": bool(os.environ.get("NOTION_TOKEN") and os.environ.get("NOTION_TASKS_DB")),
                                   "claude": bool(os.environ.get("ANTHROPIC_API_KEY"))})
        if path.startswith("/bilder/"):
            full = os.path.normpath(os.path.join(BILDER, urllib.parse.unquote(path[len("/bilder/"):])))
            if full.startswith(BILDER) and os.path.isfile(full):
                with open(full, "rb") as f:
                    ext = os.path.splitext(full)[1].lower()
                    return self.send(200, f.read(), {".png": "image/png", ".webp": "image/webp", ".gif": "image/gif"}.get(ext, "image/jpeg"))
            return self.send(404, {"fehler": "nicht gefunden"})
        rel = "index.html" if path == "/" else path.lstrip("/")
        full = os.path.normpath(os.path.join(STATIC, rel))
        if not full.startswith(STATIC) or not os.path.isfile(full):
            return self.send(404, {"fehler": "nicht gefunden"})
        with open(full, "rb") as f:
            self.send(200, f.read(), TYPES.get(os.path.splitext(full)[1], "application/octet-stream"))

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(n) or b"{}")
        try:
            if self.path == "/api/analyze":
                return self.send(200, analyze(body["url"].strip(), body.get("marke", "Allgemein")))
            if self.path == "/api/status":
                set_field(body["datei"], body.get("feld", "status"), body["wert"])
                return self.send(200, {"ok": True})
            if self.path == "/api/update":
                update_entry(body["datei"], body.get("felder"), body.get("teile"))
                return self.send(200, {"ok": True})
            if self.path == "/api/create":
                return self.send(200, {"datei": create_entry(body["art"], body.get("felder", {}), body.get("teile"))})
            if self.path == "/api/upload":
                return self.send(200, {"datei": upload_image(body["name"], body["daten"])})
            if self.path == "/api/to_plan":
                return self.send(200, {"datei": to_plan(body["datei"], body["status"], body.get("marke"))})
            if self.path == "/api/gruppe":
                gruppe_speichern(body["name"], body.get("text", ""), body.get("alt"))
                return self.send(200, {"ok": True})
            if self.path == "/api/gruppe_loeschen":
                gruppe_loeschen(body["name"])
                return self.send(200, {"ok": True})
            if self.path == "/api/bulk":
                return self.send(200, {"n": bulk(body["dateien"], body.get("felder"), body.get("marke_dazu"), body.get("tag_dazu"))})
            if self.path == "/api/convert":
                return self.send(200, {"datei": convert(body["datei"], body["art"], body.get("marke"))})
            if self.path == "/api/eingang":
                return self.send(200, eingang(body["items"], body.get("marke", "")))
            if self.path == "/api/chat":
                antwort, geaendert = chat(body["messages"], body.get("kontext", {}))
                return self.send(200, {"antwort": antwort, "geaendert": geaendert})
            if self.path == "/api/bild_holen":
                return self.send(200, {"bild": bild_holen(body["datei"])})
            if self.path == "/api/anmelden":
                return self.send(200, browser_anmelden(body["url"]))
            if self.path == "/api/bilder_fehlen":
                return self.send(200, bilder_fehlen_holen())
            if self.path == "/api/delete":
                delete_entry(body["datei"])
                return self.send(200, {"ok": True})
            if self.path == "/api/save":
                return self.send(200, {"datei": save_inspo(body)})
        except Exception as e:
            return self.send(502, {"fehler": str(e)})
        self.send(404, {"fehler": "nicht gefunden"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8765"))
    print("Command Center: http://127.0.0.1:%d  (Aufgaben aus Notion: %s)" % (
        port, "ja" if os.environ.get("NOTION_TOKEN") and os.environ.get("NOTION_TASKS_DB") else "nein"))
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()

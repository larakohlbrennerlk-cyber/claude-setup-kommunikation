#!/usr/bin/env python3
"""Aus einem Wort-Plan ein HyperFrames-Projekt bauen (Collage-Stil, Motion Graphics automatisch).

    python3 hf_collage.py wortplan.json --out projekt/
    cd projekt && npx hyperframes check && npx hyperframes render --quality draft

Gleicher Plan wie für wortplan.py (siehe dort). Zusätzlich optional:
  "schrift": {"familie": "Archivo", "gewicht": 800},
  "kontur_px": 10,                      # weisse Sticker-Kontur
  "freigestellt": {"video": "assets/person.webm", "farbe": "#7FB0E8",
                   "von": 5.0, "bis": 12.0}   # Person mit Alphakanal auf Flächenfarbe
Das freigestellte Video kommt aus `npx hyperframes remove-background aufnahme.mp4 -o person.webm`.

Sondereffekte (vendor/effekte.js), jeweils auf ein Wort ("wort", "nr") oder eine Zeit ("zeit"):
  "effekte": [
    {"typ": "strass", "text": "name", "wort": "Hi", "y": 0.3, "halten": 1.5, "zerfall": true},
    {"typ": "funkeln", "wort": "Glitzer", "dauer": 2, "bereich": [0.1, 0.2, 0.8, 0.4]},
    {"typ": "strahlen", "wort": "Party", "dauer": 2, "pos": [0.5, 0.4], "farbe": "#FFF8CA"},
    {"typ": "prop", "video": "assets/discokugel.webm", "wort": "Party", "dauer": 3, "pos": [0.5, 0.45], "breite": 0.7},
    {"typ": "peel", "wort": "los", "karte": {"farbe": "#CDE3E8", "titel": "Party", "zeile": "bei Anna", "strass": "anna"}},
    {"typ": "zerknuellen", "wort": "weg", "kugel": "assets/papierkugel-weiss.png", "von": 3.0,
     "karte": {"farbe": "#FFF8CA", "titel": "Tag 1"}}
  ]
Eigene Effekte im selben Stil:
    {"typ": "stempel", "bild": "assets/badge.png", "wort": "gekocht", "pos": [0.7, 0.4], "breite": 0.4, "drehung": -8, "wackeln": true},
    {"typ": "kritzel", "form": "kreis", "wort": "zwanzig", "kasten": [0.3, 0.25, 0.4, 0.06], "farbe": "#6B0B0C", "dauer": 2},
    {"typ": "schreiben", "text": "vorher", "wort": "vorher", "pos": [0.6, 0.6], "groesse": 96, "drehung": -5, "dauer": 2},
    {"typ": "konfetti", "wort": "Party", "dauer": 2.5, "anzahl": 80},
    {"typ": "polaroid", "bild": "assets/ecke.jpg", "wort": "Ecke", "pos": [0.35, 0.62], "breite": 0.46, "text": "unsere Ecke", "dauer": 3, "tape": true},
    {"typ": "wackeln", "wort": "Knall"}
Aus der Effekte-Galerie (Wissen/Video/Effekte-Galerie.md):
    {"typ": "markenwort", "text": "Claude", "wort": "Claude", "pos": [0.5, 0.16], "groesse": 150, "dauer": 1.6},
    {"typ": "faecher", "bilder": ["assets/a.png", "assets/b.png"], "wort": "Bilder", "pos": [0.5, 0.36], "breite": 0.21, "winkel": 150, "dauer": 2.6},
    {"typ": "zahl", "text": "8 STUNDEN", "wort": "acht", "pos": [0.5, 0.3], "groesse": 200, "streichen": 1.2, "dauer": 2.4},
    {"typ": "auswahl", "bilder": ["assets/t1.jpg", "assets/t2.jpg", "assets/t3.jpg"], "wahl": 1, "titel": "best take", "wort": "beste", "y": 0.45, "dauer": 3.2}
  "fuellen": true bei Fotos (Bild füllt die Karte), sonst sitzt ein freigestelltes Bild auf "kartenfarben".
Weitere aus der Galerie; alle Optionen gehen an FX.<typ> in effekte.js, "pos" als Anteil, "breite" ≤ 1 als Anteil der Breite:
    {"typ": "titel", "text": "So schneide ich meine Reels", "kursiv": [4], "wort": "So", "groesse": 104},
    {"typ": "stift", "text": "Claude", "wort": "Claude", "groesse": 150},
    {"typ": "handschrift", "text": "best take", "wort": "beste", "groesse": 130},
    {"typ": "marker", "text": "deine eigenen Reels", "wort": "eigenen", "groesse": 78},
    {"typ": "schreibmaschine", "text": "Kommentiere «SCHNITT»", "wort": "kommentiere", "groesse": 66},
    {"typ": "stapel", "bilder": ["assets/a.png", "assets/b.png"], "wort": "Karten", "breite": 0.26},
    {"typ": "raster", "bilder": ["..."], "spalten": 2, "breite": 0.3, "fuellen": true, "wort": "Bildwelt"},
    {"typ": "verzweigung", "symbol": "assets/kamera.png", "bilder": ["..."], "radius": 400, "wort": "Varianten"},
    {"typ": "textmarker", "zeilen": ["...", "..."], "markieren": {"zeile": 1, "von": 0, "bis": 0.6}, "kreis": {"zeile": 0, "von": 0, "bis": 0.4}, "wort": "Prompt"},
    {"typ": "mauszeiger", "text": "1.1×", "wort": "Tempo"},
    {"typ": "zeitleiste", "bilder": ["..."], "schnitt": 0.55, "wort": "schneiden"},
    {"typ": "wellenform", "wort": "Ton"},
    {"typ": "outro", "titel": "name", "handle": "@name", "zeit": 28.0, "dauer": 3}
Vlog- und Stop-Motion-Effekte (Koordinaten als Anteil der Bildbreite oder -höhe, grösser als 1 sind Pixel):
    {"typ": "fensterwechsel", "person": "assets/person.png", "breite": 0.46, "x": 0.5, "unten": 0.72,
     "fenster": [0, 0.26, 1, 0.38], "bilder": ["assets/a.jpg", "#CDE3E8", "assets/b.jpg"], "zeiten": [0.28, 0.56], "wort": "Vlog", "dauer": 4},
    {"typ": "schriftwechsel", "wort": "Vlog", "dauer": 4, "stufen": [
        {"zeilen": ["vlog"], "stil": "serif", "von": 0.2, "bis": 1.2, "y": [0.3]},
        {"zeilen": ["DAY IN", "MY LIFE"], "stil": "grotesk", "von": 1.2, "bis": 3.8, "y": [0.1, 0.74]}]},
    {"typ": "papierfigur", "bild": "assets/figur.png", "breite": 0.28, "fps": 8, "wort": "los", "dauer": 5,
     "flaeche": [0.06, 0.2, 0.88, 0.6, "#F6F0EA"], "weg": [[0, 0.25, 0.7, -8, 1], [2.5, 0.7, 0.45, 6, 1.1], [5, 0.5, 0.3, 0, 1]]}
  Sticker ("elemente") können zusätzlich "einflug": "pop" haben (aufpoppen statt einfliegen).
  Kleine Serif-Untertitel: "schrift": {"familie": "'Instrument Serif', serif", "gewicht": 400}, "untertitel": {"groesse": 46, "y": 0.9}.
  "form" bei kritzel: "kreis", "unterstrich" oder "pfeil"; "kasten" = [x, y, breite, hoehe] als Anteil.
Jeder Effekt kann "geraeusch" und "pegel_db" haben wie ein Sticker. "peel" und
"zerknuellen" wirken auf eine Karte (Flächenfarbe mit Titel oder "bild" als Vollbild), die ab "von"
(Standard 0) über der Aufnahme liegt und auf das Wort abgezogen oder zerknüllt wird.
"prop" erwartet ein Video mit Alphakanal (Chroma-Key, siehe SKILL.md).

Was der Generator macht: Sprechaufnahme als Basis, Zoom-Sprünge per GSAP,
Untertitel Wort für Wort als getaktete Elemente, Sticker mit weisser Kontur,
Einflug mit Ease-out und einer Bewegungsunschärfe-Spur (Geisterkopie mit
Richtungs-Blur, die beim Einflug ausblendet), Geräusche als Audio-Clips.
"""
import argparse, json, re, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ff import probe
from wortplan import lade_woerter, zeit_fuer, EINFLUG, AUSFLUG, VORLAUF

FONTS = """@font-face{font-family:"Archivo";src:url(assets/archivo-latin-900-normal.woff2);font-weight:900}
@font-face{font-family:"Archivo";src:url(assets/archivo-latin-800-normal.woff2);font-weight:800}
@font-face{font-family:"Instrument Serif";src:url(assets/instrument-serif-latin-400-normal.woff2)}
@font-face{font-family:"Satisfy";src:url(assets/satisfy-latin-400-normal.woff2)}
@font-face{font-family:"Anton";src:url(assets/anton-latin-400-normal.woff2)}"""

RICHTUNG = {"unten": (0, 1), "oben": (0, -1), "links": (-1, 0), "rechts": (1, 0), "fade": (0, 0), "pop": (0, 0)}

# Effekte, deren Optionen fast unverändert an effekte.js gehen (Effekte-Galerie, 28.10.2026), mit Standardposition
GENERISCH = {"titel": [0.5, 0.2], "stift": [0.5, 0.42], "handschrift": [0.5, 0.3], "marker": [0.5, 0.55],
             "schreibmaschine": [0.5, 0.5], "stapel": [0.5, 0.45], "raster": [0.5, 0.45], "verzweigung": [0.5, 0.32],
             "textmarker": [0.5, 0.45], "mauszeiger": [0.5, 0.42], "zeitleiste": [0.5, 0.4], "wellenform": [0.5, 0.4],
             "outro": None, "fensterwechsel": None, "schriftwechsel": None, "papierfigur": None}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("plan")
    p.add_argument("--out", required=True)
    p.add_argument("--name", default="collage")
    a = p.parse_args()

    plan = json.loads(Path(a.plan).read_text())
    basis = Path(a.plan).parent
    out = Path(a.out); (out / "assets").mkdir(parents=True, exist_ok=True)
    br, ho = (int(x) for x in (plan.get("format") or "1080x1920").split("x"))
    fps = plan.get("fps", 30)

    def kopiere(rel: str) -> str:
        q = basis / rel
        if not q.exists():
            raise SystemExit(f"Datei fehlt: {q}")
        ziel = out / "assets" / q.name
        if not ziel.exists():
            shutil.copy(q, ziel)
        return f"assets/{q.name}"

    video = kopiere(plan["video"])
    # GSAP lokal mitliefern, damit der Render nicht vom CDN abhängt
    gsap_lokal = Path(__file__).parent / "vendor" / "gsap.min.js"
    if gsap_lokal.exists():
        shutil.copy(gsap_lokal, out / "assets" / "gsap.min.js")
        gsap_src = "assets/gsap.min.js"
    else:
        gsap_src = "https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"
    dauer = probe(str(basis / plan["video"]))["dauer"]
    woerter = lade_woerter(basis / plan["woerter"])
    ut = plan.get("untertitel", {})
    schrift = plan.get("schrift", {})
    familie = schrift.get("familie", "Archivo, 'DejaVu Sans', sans-serif")
    gewicht = schrift.get("gewicht", 800)
    kontur = int(plan.get("kontur_px", 10))
    gr = int(ut.get("groesse", 54) * ho / 1920)
    y_ut = float(ut.get("y", 0.86))

    html, tl, audio = [], [], []
    zeilen = []

    # Zoom-Sprünge auf dem Bühnen-Wrapper
    for z in plan.get("zoom", []):
        t, _ = zeit_fuer(z, woerter)
        f = float(z.get("faktor", 1.15)); d = float(z.get("dauer", 2.0))
        tl.append(f'tl.set("#stage", {{scale: {f}}}, {t:.3f});')
        tl.append(f'tl.set("#stage", {{scale: 1}}, {t + d:.3f});')
        zeilen.append((t, z.get("wort", ""), f"Zoom ×{f}", "Sprung", d, ""))

    # Freigestellte Person auf Flächenfarbe (optional)
    frei = plan.get("freigestellt")
    frei_html = ""
    if frei:
        fv = kopiere(frei["video"]); von, bis = float(frei["von"]), float(frei["bis"])
        frei_html = (f'<div id="flaeche" class="clip flaeche" data-start="{von:.3f}" data-duration="{bis - von:.3f}" '
                     f'style="background:{frei.get("farbe", "#7FB0E8")}"></div>\n'
                     f'<video id="person" class="clip person" data-start="{von:.3f}" data-duration="{bis - von:.3f}" '
                     f'data-media-start="{frei.get("medienstart", von):.3f}" src="{fv}" muted playsinline></video>\n')

    # Sticker
    sticker_html = []
    for n, el in enumerate(plan.get("elemente", [])):
        t, wort = zeit_fuer(el, woerter)
        d = float(el.get("dauer", 1.5)); ende = t + d
        src = kopiere(el["asset"])
        w_px = int(float(el.get("breite", 0.5)) * br)
        px, py = el.get("pos", [0.5, 0.35])
        richtung = el.get("einflug", "unten")
        rx, ry = RICHTUNG[richtung]
        dx, dy = rx * br, ry * ho
        sticker_html.append(
            f'<div id="e{n}" class="clip wrap" data-start="{t:.3f}" data-duration="{d:.3f}" '
            f'style="left:{px * 100:.2f}%;top:{py * 100:.2f}%;width:{w_px}px">'
            f'<img id="g{n}" class="ghost {"gx" if rx else "gy"}" src="{src}" alt="">'
            f'<img id="s{n}" class="sticker" src="{src}" alt=""></div>')
        if richtung == "pop":
            tl.append(f'tl.fromTo("#s{n}", {{opacity: 0, scale: 0.3}}, {{opacity: 1, scale: 1, duration: {EINFLUG + 0.05}, ease: "back.out(2.2)"}}, {t:.3f});')
            tl.append(f'tl.to("#s{n}", {{opacity: 0, scale: 0.3, duration: {AUSFLUG}, ease: "back.in(2)"}}, {ende - AUSFLUG:.3f});')
            tl.append(f'tl.set("#g{n}", {{opacity: 0}}, 0);')
        elif richtung == "fade":
            tl.append(f'tl.fromTo("#s{n}", {{opacity: 0}}, {{opacity: 1, duration: {EINFLUG}, ease: "power2.out"}}, {t:.3f});')
            tl.append(f'tl.to("#s{n}", {{opacity: 0, duration: {AUSFLUG}, ease: "power2.in"}}, {ende - AUSFLUG:.3f});')
            tl.append(f'tl.set("#g{n}", {{opacity: 0}}, 0);')
        else:
            tl.append(f'tl.fromTo("#s{n}", {{x: {dx}, y: {dy}}}, {{x: 0, y: 0, duration: {EINFLUG}, ease: "power3.out"}}, {t:.3f});')
            tl.append(f'tl.to("#s{n}", {{x: {dx}, y: {dy}, duration: {AUSFLUG}, ease: "power2.in"}}, {ende - AUSFLUG:.3f});')
            # Geisterkopie: gleiche Bahn, Richtungs-Blur, blendet beim Ankommen aus
            tl.append(f'tl.fromTo("#g{n}", {{x: {dx}, y: {dy}, opacity: 0.85}}, '
                      f'{{x: 0, y: 0, opacity: 0, duration: {EINFLUG + 0.08}, ease: "power3.out"}}, {t:.3f});')
            tl.append(f'tl.fromTo("#g{n}", {{x: 0, y: 0, opacity: 0.6}}, '
                      f'{{x: {dx}, y: {dy}, opacity: 0, duration: {AUSFLUG}, ease: "power2.in", immediateRender: false}}, {ende - AUSFLUG:.3f});')
        ger = ""
        if el.get("geraeusch"):
            g = kopiere(el["geraeusch"]); gd = probe(str(basis / el["geraeusch"]))["dauer"]
            bei = max(0.0, t - VORLAUF)
            vol = round(10 ** (float(el.get("pegel_db", -8)) / 20), 3)
            audio.append(f'<audio id="sfx{n}" class="clip" data-start="{bei:.3f}" data-duration="{gd:.3f}" src="{g}" '
                         f'data-volume="{vol}" data-fade-in="0.1" data-fade-out="0.1"></audio>')
            ger = Path(g).name
        zeilen.append((t, wort, Path(src).name, richtung, d, ger))

    # Sondereffekte
    fx_html, karten_html, fx_js = [], [], []
    fx_liste = plan.get("effekte", [])
    vendor = Path(__file__).parent / "vendor"
    for f in (vendor / "fonts").glob("*.woff2"):  # immer, auch für Serif-Untertitel ohne Effekte
        shutil.copy(f, out / "assets" / f.name)
    if fx_liste:
        shutil.copy(vendor / "effekte.js", out / "assets" / "effekte.js")

    def strass_punkte(text: str) -> list:
        import subprocess
        r = subprocess.run(["node", str(Path(__file__).parent / "strass_punkte.js"), text],
                           capture_output=True, text=True, check=True)
        return json.loads(r.stdout)

    def geraeusch(el: dict, t: float, name: str) -> str:
        if not el.get("geraeusch"):
            return ""
        g = kopiere(el["geraeusch"]); gd = probe(str(basis / el["geraeusch"]))["dauer"]
        vol = round(10 ** (float(el.get("pegel_db", -8)) / 20), 3)
        audio.append(f'<audio id="{name}" class="clip" data-start="{max(0.0, t - VORLAUF):.3f}" data-duration="{gd:.3f}" '
                     f'src="{g}" data-volume="{vol}" data-fade-in="0.05" data-fade-out="0.1"></audio>')
        return Path(g).name

    for k, fx in enumerate(fx_liste):
        typ = fx["typ"]
        t, wort = zeit_fuer(fx, woerter)
        d = float(fx.get("dauer", 2.0))
        seed = int(fx.get("seed", 7 + k * 13))
        if typ == "strass":
            pts = strass_punkte(fx["text"])
            y = float(fx.get("y", 0.3)) * ho - 300
            fx_html.append(f'<div id="fxs{k}" style="position:absolute;left:{(br - 1080) / 2:.0f}px;top:{y:.0f}px;width:1080px;height:600px"></div>')
            mix = json.dumps(fx.get("mischung", {"rosewood": 0.55, "gold": 0.2, "kristall": 0.25}))
            zerfall = "true" if fx.get("zerfall", True) else "false"
            fx_js.append(f'FX.strass(tl, {{ziel: document.getElementById("fxs{k}"), punkte: {json.dumps(pts)}, at: {t:.3f}, '
                         f'formen: {float(fx.get("formen", 1.4))}, halten: {float(fx.get("halten", 1.5))}, zerfall: {zerfall}, '
                         f'seed: {seed}, groesse: {int(fx.get("groesse", 15))}, mischung: {mix}}});')
            d = float(fx.get("formen", 1.4)) + float(fx.get("halten", 1.5))
        elif typ == "funkeln":
            bx, by, bw, bh = fx.get("bereich", [0.1, 0.2, 0.8, 0.5])
            fx_js.append(f'FX.funkeln(tl, {{ziel: document.getElementById("fx"), bereich: {{x: {bx * br:.0f}, y: {by * ho:.0f}, '
                         f'w: {bw * br:.0f}, h: {bh * ho:.0f}}}, at: {t:.3f}, dauer: {d}, anzahl: {int(fx.get("anzahl", 10))}, '
                         f'seed: {seed}, farbe: "{fx.get("farbe", "#ffffff")}", groesse: {int(fx.get("groesse", 70))}}});')
        elif typ == "strahlen":
            px, py = fx.get("pos", [0.5, 0.4])
            kontur = fx.get("kontur", "#ffffff")
            fx_js.append(f'FX.strahlen(tl, {{ziel: document.getElementById("fx"), x: {px * br:.0f}, y: {py * ho:.0f}, '
                         f'innen: {int(fx.get("innen", 260))}, aussen: {int(fx.get("aussen", 600))}, anzahl: {int(fx.get("anzahl", 18))}, '
                         f'farbe: "{fx.get("farbe", "#FFF8CA")}", kontur: "{kontur}", at: {t:.3f}, dauer: {d}}});')
        elif typ == "prop":
            src = kopiere(fx["video"])
            px, py = fx.get("pos", [0.5, 0.45])
            w_px = int(float(fx.get("breite", 0.7)) * br)
            fx_html.append(f'<video id="fxp{k}" class="clip" data-start="{t:.3f}" data-duration="{d:.3f}" src="{src}" muted playsinline '
                           f'style="left:{px * br - w_px / 2:.0f}px;top:{py * ho - w_px / 2:.0f}px;width:{w_px}px;height:auto;'
                           f'filter:drop-shadow(0 30px 40px rgba(45,18,13,.35))"></video>')
            fx_js.append(f'tl.fromTo("#fxp{k}", {{scale: 0.3, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)"}}, {t:.3f});')
            fx_js.append(f'tl.to("#fxp{k}", {{scale: 0.2, opacity: 0, duration: 0.2, ease: "power2.in"}}, {t + d - 0.2:.3f});')
        elif typ in ("peel", "zerknuellen"):
            ka = fx.get("karte", {})
            von = float(fx.get("von", 0.0))
            z = 10 + k
            inhalt = []
            if ka.get("titel"):
                inhalt.append(f'<div style="font-family:Archivo,sans-serif;font-weight:900;font-size:{int(ka.get("titel_px", 220))}px;'
                              f'letter-spacing:-.035em;line-height:.86;color:{ka.get("titelfarbe", "#6B0B0C")}">{esc(ka["titel"])}</div>')
            if ka.get("zeile"):
                inhalt.append(f'<div style="font-family:Satisfy,cursive;font-size:{int(ka.get("zeile_px", 120))}px;'
                              f'color:{ka.get("zeilenfarbe", "#2D120D")};margin-top:-10px">{esc(ka["zeile"])}</div>')
            stil = "" if von <= 0 else "opacity:0;"
            hg = ka.get("farbe", "#CDE3E8")
            if ka.get("bild"):  # Karte zeigt ein Bild statt einer Fläche, z. B. das Standbild der Szene
                hg = f'#000 url({kopiere(ka["bild"])}) center/cover no-repeat'
            karten_html.append(f'<div id="karte{k}" style="position:absolute;left:0;top:0;width:{br}px;height:{ho}px;'
                               f'background:{hg};z-index:{z};{stil}">'
                               f'<div style="position:absolute;left:0;right:0;top:{float(ka.get("y", 0.12)) * ho:.0f}px;text-align:center">'
                               f'{"".join(inhalt)}</div>'
                               + (f'<div id="ks{k}" style="position:absolute;left:{(br - 1080) / 2:.0f}px;top:{float(ka.get("strass_y", 0.45)) * ho - 300:.0f}px;width:1080px;height:600px"></div>' if ka.get("strass") else "")
                               + '</div>')
            if von > 0:
                fx_js.append(f'tl.fromTo("#karte{k}", {{opacity: 0, scale: 0.9}}, {{opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)"}}, {von:.3f});')
            if ka.get("strass"):
                pts = strass_punkte(ka["strass"])
                fx_js.append(f'FX.strass(tl, {{ziel: document.getElementById("ks{k}"), punkte: {json.dumps(pts)}, at: {von + 0.1:.3f}, '
                             f'formen: 1.4, halten: {max(0.3, t - von - 1.5):.2f}, zerfall: false, seed: {seed}, groesse: 15, '
                             f'mischung: {{rosewood: 0.55, gold: 0.2, kristall: 0.25}}}});')
            if typ == "peel":
                d = float(fx.get("dauer", 0.9))
                fx_js.append(f'FX.peel(tl, {{szene: document.getElementById("karte{k}"), at: {t:.3f}, dauer: {d}}});')
            else:
                d = float(fx.get("dauer", 0.9))
                kugel = kopiere(fx.get("kugel", "assets/papierkugel-weiss.png"))
                weg = "true" if fx.get("wegfliegen") else "false"
                fx_js.append(f'FX.zerknuellen(tl, {{szene: document.getElementById("karte{k}"), kugel: "{kugel}", wegfliegen: {weg}, at: {t:.3f}, '
                             f'dauer: {d}, x: {br / 2:.0f}, y: {ho / 2:.0f}, kugelGroesse: {int(fx.get("kugel_px", 460))}}});')
        elif typ == "stempel":
            src = kopiere(fx["bild"])
            px, py = fx.get("pos", [0.5, 0.4])
            w_px = int(float(fx.get("breite", 0.4)) * br)
            fx_html.append(f'<img id="fxst{k}" src="{src}" alt="" style="position:absolute;left:{px * br - w_px / 2:.0f}px;top:{py * ho - w_px * 0.35:.0f}px;'
                           f'width:{w_px}px;opacity:0;filter:drop-shadow(0 14px 18px rgba(45,18,13,.25))">')
            wack = ', wackeln: document.getElementById("stage")' if fx.get("wackeln", True) else ""
            fx_js.append(f'FX.stempel(tl, {{element: document.getElementById("fxst{k}"), at: {t:.3f}, dauer: {d}, '
                         f'drehung: {float(fx.get("drehung", -8))}{wack}}});')
        elif typ == "kritzel":
            kx, ky, kb, kh = fx.get("kasten", [0.3, 0.3, 0.4, 0.08])
            fx_js.append(f'FX.kritzel(tl, {{ziel: document.getElementById("fx"), form: "{fx.get("form", "kreis")}", x: {kx * br:.0f}, y: {ky * ho:.0f}, '
                         f'b: {kb * br:.0f}, h: {kh * ho:.0f}, at: {t:.3f}, dauer: {d}, farbe: "{fx.get("farbe", "#6B0B0C")}", '
                         f'breite: {int(fx.get("strich", 12))}, seed: {seed}}});')
        elif typ == "schreiben":
            px, py = fx.get("pos", [0.5, 0.5])
            fx_html.append(f'<div id="fxw{k}" style="position:absolute;left:{px * br:.0f}px;top:{py * ho:.0f}px;transform:translate(-50%,-50%) rotate({float(fx.get("drehung", -4))}deg);'
                           f'font-family:Satisfy,cursive;font-size:{int(fx.get("groesse", 96))}px;color:{fx.get("farbe", "#6B0B0C")};white-space:nowrap;opacity:0;'
                           f'text-shadow:0 2px 0 #fff,0 -2px 0 #fff,2px 0 0 #fff,-2px 0 0 #fff">{esc(fx["text"])}</div>')
            fx_js.append(f'FX.schreiben(tl, {{element: document.getElementById("fxw{k}"), at: {t:.3f}, dauer: {d}, schreiben: {float(fx.get("schreiben", 0.9))}}});')
        elif typ == "konfetti":
            fx_js.append(f'FX.konfetti(tl, {{ziel: document.getElementById("fx"), at: {t:.3f}, dauer: {d}, anzahl: {int(fx.get("anzahl", 80))}, seed: {seed}}});')
        elif typ == "polaroid":
            src = kopiere(fx["bild"])
            px, py = fx.get("pos", [0.35, 0.6])
            w_px = int(float(fx.get("breite", 0.46)) * br)
            text = json.dumps(fx.get("text", ""))
            fx_js.append(f'FX.polaroid(tl, {{ziel: document.getElementById("fx"), bild: "{src}", x: {px * br:.0f}, y: {py * ho:.0f}, breite: {w_px}, '
                         f'drehung: {float(fx.get("drehung", -6))}, at: {t:.3f}, dauer: {d}, text: {text}}});')
            if fx.get("tape", True):
                hoehe = w_px * 1.16
                fx_js.append(f'FX.tape(tl, {{ziel: document.getElementById("fx"), x: {px * br - w_px / 2:.0f}, y: {py * ho - w_px * 0.6:.0f}, '
                             f'b: {w_px}, h: {hoehe:.0f}, at: {t + 0.8:.3f}, dauer: {max(0.3, d - 0.8):.2f}}});')
        elif typ == "wackeln":
            fx_js.append(f'FX.wackeln(tl, {{ziel: document.getElementById("stage"), at: {t:.3f}, staerke: {int(fx.get("staerke", 18))}}});')
            d = 0.25
        elif typ == "markenwort":
            px, py = fx.get("pos", [0.5, 0.16])
            fx_js.append(f'FX.markenwort(tl, {{ziel: document.getElementById("fx"), text: {json.dumps(fx["text"])}, x: {px * br:.0f}, y: {py * ho:.0f}, '
                         f'groesse: {int(fx.get("groesse", 150))}, farbe: "{fx.get("farbe", "#FFF8CA")}", schrift: {json.dumps(fx.get("schrift", "Satisfy, cursive"))}, '
                         f'sterne: {int(fx.get("sterne", 6))}, sternfarbe: "{fx.get("sternfarbe", "#E0705F")}", at: {t:.3f}, dauer: {d}, seed: {seed}}});')
        elif typ in ("faecher", "auswahl"):
            bilder = json.dumps([kopiere(b) for b in fx["bilder"]])
            farben = json.dumps(fx.get("kartenfarben")) if fx.get("kartenfarben") else "undefined"
            fuellen = "true" if fx.get("fuellen") else "false"
            if typ == "faecher":
                px, py = fx.get("pos", [0.5, 0.36])
                fx_js.append(f'FX.faecher(tl, {{ziel: document.getElementById("fx"), bilder: {bilder}, x: {px * br:.0f}, y: {py * ho:.0f}, '
                             f'breite: {int(float(fx.get("breite", 0.21)) * br)}, winkel: {float(fx.get("winkel", 150))}, kartenfarben: {farben}, '
                             f'fuellen: {fuellen}, at: {t:.3f}, dauer: {d}}});')
            else:
                fx_js.append(f'FX.auswahl(tl, {{ziel: document.getElementById("fx"), bilder: {bilder}, y: {float(fx.get("y", 0.45)) * ho:.0f}, '
                             f'breite: {int(float(fx.get("breite", 0.24)) * br)}, wahl: {int(fx.get("wahl", 1))}, wahlNach: {float(fx.get("wahl_nach", 1.0))}, '
                             f'titel: {json.dumps(fx.get("titel", ""))}, farbe: "{fx.get("farbe", "#FFF8CA")}", kartenfarben: {farben}, '
                             f'fuellen: {fuellen}, at: {t:.3f}, dauer: {d}}});')
        elif typ == "zahl":
            px, py = fx.get("pos", [0.5, 0.3])
            streichen = "false" if fx.get("streichen") is False else (f'{float(fx["streichen"])}' if "streichen" in fx else "undefined")
            fx_js.append(f'FX.zahl(tl, {{ziel: document.getElementById("fx"), text: {json.dumps(fx["text"])}, x: {px * br:.0f}, y: {py * ho:.0f}, '
                         f'groesse: {int(fx.get("groesse", 220))}, farbe: "{fx.get("farbe", "#FFF8CA")}", strichfarbe: "{fx.get("strichfarbe", "#D9304C")}", '
                         f'tippen: {float(fx.get("tippen", 0.6))}, streichen: {streichen}, at: {t:.3f}, dauer: {d}}});')
        elif typ == "fensterwechsel" and any(str(b).lower().endswith((".mp4", ".mov", ".m4v", ".webm")) for b in fx["bilder"]):
            # Videos brauchen data-start und data-duration im HTML; das Fenster wird hier gebaut, die Wechsel animiert effekte.js
            def _anteil(v, mx):
                return v * mx if abs(v) <= 1 else v
            wx, wy, wb, wh = (_anteil(v, br if i % 2 == 0 else ho) for i, v in enumerate(fx.get("fenster", [0, 0.24, 1, 0.42])))
            zeiten = [0.0] + list(fx.get("zeiten") or [0.22 * (i + 1) for i in range(len(fx["bilder"]) - 1)])
            ebenen, schichten = [], []
            for i, b in enumerate(fx["bilder"]):
                eid = f"fwe{k}_{i}"; ts = t + zeiten[i]; dd = max(0.1, t + d - ts)
                if str(b).lower().endswith((".mp4", ".mov", ".m4v", ".webm")):
                    schichten.append(f'<video id="{eid}" class="clip" data-start="{ts:.3f}" data-duration="{dd:.3f}" src="{kopiere(b)}" muted playsinline '
                                     f'style="left:0;top:0;width:100%;height:100%;object-fit:cover;z-index:{i + 1}"></video>')
                elif str(b).startswith(("#", "rgb")):
                    schichten.append(f'<div id="{eid}" class="clip" data-start="{ts:.3f}" data-duration="{dd:.3f}" '
                                     f'style="left:0;top:0;width:100%;height:100%;background:{b};z-index:{i + 1}"></div>')
                else:
                    schichten.append(f'<div id="{eid}" class="clip" data-start="{ts:.3f}" data-duration="{dd:.3f}" '
                                     f'style="left:0;top:0;width:100%;height:100%;background:#222 url({kopiere(b)}) center/cover no-repeat;z-index:{i + 1}"></div>')
                ebenen.append(eid)
            fx_html.append(f'<div id="fwg{k}" style="position:absolute;left:0;top:0;width:{br}px;height:{ho}px;background:{fx.get("grund", "#0B0B0B")};z-index:10;opacity:0">'
                           f'<div style="position:absolute;left:{wx:.0f}px;top:{wy:.0f}px;width:{wb:.0f}px;height:{wh:.0f}px;overflow:hidden">'
                           + "".join(schichten) + '</div></div>')
            opts = {"ebenen": ebenen, "grundId": f"fwg{k}", "zeiten": zeiten[1:]}
            for kk in ("breite", "x", "unten"):
                if kk in fx:
                    opts[kk] = fx[kk]
            if "person" in fx:
                opts["person"] = kopiere(fx["person"])
            fx_js.append(f'FX.fensterwechsel(tl, Object.assign({{ziel: document.getElementById("fx"), at: {t:.3f}, dauer: {d}}}, {json.dumps(opts, ensure_ascii=False)}));')
        elif typ in GENERISCH:
            opts = {k: v for k, v in fx.items() if k not in ("typ", "wort", "nr", "zeit", "geraeusch", "pegel_db", "pos", "dauer", "seed")}
            if GENERISCH[typ] is not None:
                px, py = fx.get("pos", GENERISCH[typ])
                opts["x"], opts["y"] = round(px * br), round(py * ho)
            for k in ("bilder",):
                if k in opts:
                    opts[k] = [b if b.startswith(("#", "rgb")) else kopiere(b) for b in opts[k]]
            for k in ("bild", "symbol", "person", "flaecheBild"):
                if k in opts:
                    opts[k] = kopiere(opts[k])
            if isinstance(opts.get("breite"), (int, float)) and opts["breite"] <= 1:
                opts["breite"] = round(opts["breite"] * br)
            opts["seed"] = seed
            fx_js.append(f'FX.{typ}(tl, Object.assign({{ziel: document.getElementById("fx"), at: {t:.3f}, dauer: {d}}}, {json.dumps(opts, ensure_ascii=False)}));')
        else:
            raise SystemExit(f"Unbekannter Effekt: {typ}")
        ger = geraeusch(fx, t, f"fxa{k}")
        zeilen.append((t, wort, f"Effekt {typ}", "-", round(d, 2), ger))

    # Untertitel Wort für Wort
    ut_html = []
    if ut.get("an", True):
        for i, w in enumerate(woerter):
            ende = woerter[i + 1]["start"] if i + 1 < len(woerter) else w["end"] + 0.3
            ende = min(ende, w["end"] + 0.6)
            txt = w["text"].upper() if ut.get("versalien") else w["text"]
            ut_html.append(f'<div id="w{i}" class="clip wort" data-start="{w["start"]:.3f}" '
                           f'data-duration="{max(0.04, ende - w["start"]):.3f}"><span>{esc(txt)}</span></div>')

    seite = f"""<!doctype html>
<html lang="de" data-resolution="{'portrait' if ho > br else 'landscape'}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width={br}, height={ho}">
<script src="{gsap_src}"></script>
{'<script src="assets/effekte.js"></script>' if fx_liste else ''}
<style>
{FONTS}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{br}px; height:{ho}px; overflow:hidden; background:#000; }}
#root {{ position:relative; width:{br}px; height:{ho}px; overflow:hidden; font-family:{familie}; }}
#stage {{ position:absolute; inset:0; transform-origin:50% 50%; }}
.clip {{ position:absolute; }}
.basis {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }}
.flaeche {{ inset:0; width:100%; height:100%; }}
.person {{ inset:0; width:100%; height:100%; object-fit:cover;
  filter: drop-shadow({kontur}px 0 0 #fff) drop-shadow(-{kontur}px 0 0 #fff) drop-shadow(0 {kontur}px 0 #fff) drop-shadow(0 -{kontur}px 0 #fff); }}
.wrap {{ transform:translate(-50%,-50%); }}
.sticker, .ghost {{ display:block; width:100%; height:auto; }}
.sticker {{ position:relative;
  filter: drop-shadow({kontur}px 0 0 #fff) drop-shadow(-{kontur}px 0 0 #fff) drop-shadow(0 {kontur}px 0 #fff) drop-shadow(0 -{kontur}px 0 #fff)
          drop-shadow(0 12px 18px rgba(0,0,0,.25)); }}
.ghost {{ position:absolute; inset:0; opacity:0; }}
.gx {{ filter: url(#blur-x); }}
.gy {{ filter: url(#blur-y); }}
.wort {{ left:0; right:0; top:{y_ut * 100:.2f}%; text-align:center; }}
.wort span {{ display:inline-block; color:#fff; font-size:{gr}px; font-weight:{gewicht}; letter-spacing:-0.01em;
  text-shadow: 0 2px 6px rgba(0,0,0,.55), 0 0 2px rgba(0,0,0,.6); transform:translateY(-50%); }}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <filter id="blur-x" x="-50%" y="-20%" width="200%" height="140%"><feGaussianBlur stdDeviation="38 0"/></filter>
  <filter id="blur-y" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="0 38"/></filter>
</svg>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dauer:.3f}" data-width="{br}" data-height="{ho}">
  <div id="stage">
    <video id="aufnahme" class="clip basis" data-start="0" data-duration="{dauer:.3f}" src="{video}" data-has-audio="true" playsinline></video>
    {frei_html}
    {chr(10).join('    ' + s for s in sticker_html)}
  </div>
  <div id="fx" style="position:absolute;inset:0;pointer-events:none">
    {chr(10).join('    ' + s for s in fx_html)}
  </div>
  <div id="karten" style="position:absolute;inset:0">
    {chr(10).join('    ' + s for s in karten_html)}
  </div>
  {chr(10).join('  ' + u for u in ut_html)}
  {chr(10).join('  ' + x for x in audio)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tl)}
{chr(10).join(fx_js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
"""
    (out / "index.html").write_text(seite, encoding="utf-8")
    (out / "hyperframes.json").write_text(json.dumps({
        "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
        "media": {"autoProxy": True}}, indent=2))
    (out / "package.json").write_text(json.dumps({
        "name": a.name, "private": True, "type": "module",
        "scripts": {"dev": "npx --yes hyperframes@0.8.174 preview", "check": "npx --yes hyperframes@0.8.174 check",
                    "render": "npx --yes hyperframes@0.8.174 render"}}, indent=2))
    (out / "meta.json").write_text(json.dumps({"id": a.name, "name": a.name}, indent=2))
    zeilen.sort(key=lambda z: z[0])
    md = ["| Zeit | Wort | Element | Einflug | Dauer | Geräusch |", "|---|---|---|---|---|---|"]
    md += [f"| {t:.2f} s | {w} | {e} | {r} | {d} s | {g} |" for t, w, e, r, d, g in zeilen]
    (out / "plan.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{len(woerter)} Wörter, {len(sticker_html)} Sticker, {len(fx_liste)} Effekte, {len(audio)} Geräusche, {dauer:.1f}s -> {out}/index.html")
    print(f"Weiter: cd {out} && npx hyperframes check && npx hyperframes render --quality draft")


if __name__ == "__main__":
    main()

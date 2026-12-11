#!/usr/bin/env python3
"""Collage-Stil: Untertitel Wort für Wort, Sticker auf das gesprochene Wort, Geräusch pro Einflug.

    python3 wortplan.py wortplan.json --out vorschau.mp4 [--vorschau] [--tabelle plan.md]

Grundlage ist eine durchlaufende Sprechaufnahme und ihre Wortzeiten (ElevenLabs
Scribe, Datei mit "words": [{"text","start","end"}]). Der Plan sagt pro Element,
auf welches Wort es kommt. Das Skript schreibt die Tabelle zum Nachbauen in
CapCut und rendert eine Vorschau mit ffmpeg.

wortplan.json:
{
  "video": "raw/aufnahme.mp4",
  "woerter": "aufnahme.words.json",
  "format": "1080x1920", "fps": 30,
  "untertitel": {"groesse": 54, "y": 0.86, "schrift": "DejaVu Sans", "versalien": false, "an": true},
  "teile": [{"name": "Hook", "wort": "Spoiler"}, {"name": "Kontext", "wort": "Vorher"},
            {"name": "Inhalt", "wort": "Erstens"}, {"name": "Call to Action", "wort": "Folge"}],
  "zoom": [{"wort": "Spoiler", "nr": 1, "faktor": 1.15, "dauer": 2.5}],
  "elemente": [
    {"wort": "Followern", "nr": 1, "asset": "assets/follower.png",
     "breite": 0.55, "pos": [0.5, 0.30], "einflug": "unten", "dauer": 1.6,
     "geraeusch": "sfx/whoosh.wav", "pegel_db": -8}
  ]
}

"teile" ist optional: Hook, Kontext, Inhalt, Call to Action, jeder beginnt auf einem
Wort ("wort" plus "nr" oder "zeit"). Das Skript meldet, wenn der Hook nach 3 s
beginnt oder endet, ein Teil fehlt oder die Reihenfolge nicht stimmt, und setzt
den Teil in die Tabelle.

"wort" plus "nr" (das wievielte Vorkommen, Standard 1) legt die Zeit fest;
alternativ "zeit" in Sekunden. "einflug": unten, oben, links, rechts oder fade.
Das Geräusch setzt 50 ms vor dem Einflug ein und bekommt 0.10 s Ein- und
Ausblendung. Was ffmpeg nicht kann: Bewegungsunschärfe und Freistellung; das
macht CapCut oder HyperFrames, die Tabelle gilt dort genauso.
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ff import ffmpeg, probe

EINFLUG = 0.25   # s
AUSFLUG = 0.20   # s
VORLAUF = 0.05   # s, Geräusch vor dem Bild


def norm(w: str) -> str:
    return re.sub(r"[^\wäöüß]", "", w.lower())


def lade_woerter(pfad: Path) -> list[dict]:
    d = json.loads(pfad.read_text())
    ws = d["words"] if isinstance(d, dict) else d
    return [w for w in ws if w.get("type", "word") == "word" and w.get("text", "").strip()]


def zeit_fuer(el: dict, woerter: list[dict]) -> tuple[float, str]:
    if el.get("zeit") is not None:
        return float(el["zeit"]), f'{el["zeit"]}s'
    ziel, nr = norm(el["wort"]), int(el.get("nr", 1))
    treffer = [w for w in woerter if norm(w["text"]) == ziel]
    if len(treffer) < nr:
        raise SystemExit(f'Wort «{el["wort"]}» Nr. {nr} nicht im Transkript ({len(treffer)} Treffer)')
    return float(treffer[nr - 1]["start"]), treffer[nr - 1]["text"]


TEILE = ["Hook", "Kontext", "Inhalt", "Call to Action"]


def teile_pruefen(plan: dict, woerter: list[dict], dauer: float) -> tuple[list[tuple[float, float, str]], list[str]]:
    """Gliederung Hook, Kontext, Inhalt, Call to Action (übliche Gliederung für Kurzvideos).
    Gibt (Start, Ende, Name) und Hinweise zurück; Hook-Grenze 3 s Haken in den ersten 3 s."""
    ts = [(zeit_fuer(t, woerter)[0], t["name"]) for t in plan.get("teile", [])]
    if not ts:
        return [], []
    hinweise = []
    namen = [n for _, n in ts]
    for n in TEILE:
        if n not in namen:
            hinweise.append(f"Teil fehlt: {n}")
    reihe = [TEILE.index(n) for n in namen if n in TEILE]
    if reihe != sorted(reihe):
        hinweise.append("Reihenfolge der Teile stimmt nicht (Hook, Kontext, Inhalt, Call to Action)")
    ts.sort()
    bereiche = [(t, ts[i + 1][0] if i + 1 < len(ts) else dauer, n) for i, (t, n) in enumerate(ts)]
    for t, e, n in bereiche:
        if n == "Hook":
            if t > 0.5:
                hinweise.append(f"Hook beginnt erst bei {t:.1f} s")
            if e > 3.0:
                hinweise.append(f"Hook dauert bis {e:.1f} s, Richtwert 3 s")
    return bereiche, hinweise


def ass_datei(woerter: list[dict], cfg: dict, br: int, ho: int, pfad: Path) -> None:
    gr = int(cfg.get("groesse", 54) * ho / 1920)
    schrift = cfg.get("schrift", "DejaVu Sans")
    y = int(cfg.get("y", 0.86) * ho)
    kopf = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {br}
PlayResY: {ho}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Wort,{schrift},{gr},&H00FFFFFF,&H00FFFFFF,&H80000000,&H80000000,-1,0,0,0,100,100,0,0,1,{max(1, gr // 18)},{max(1, gr // 14)},5,20,20,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    def ts(t: float) -> str:
        h, r = divmod(max(0.0, t), 3600); m, s = divmod(r, 60)
        return f"{int(h)}:{int(m):02d}:{s:05.2f}"
    zeilen = []
    for i, w in enumerate(woerter):
        ende = woerter[i + 1]["start"] if i + 1 < len(woerter) else w["end"] + 0.3
        ende = min(ende, w["end"] + 0.6)
        txt = w["text"].upper() if cfg.get("versalien") else w["text"]
        zeilen.append(f"Dialogue: 0,{ts(w['start'])},{ts(ende)},Wort,,0,0,0,,{{\\pos({br // 2},{y})}}{txt}")
    pfad.write_text(kopf + "\n".join(zeilen) + "\n", encoding="utf-8")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("plan")
    p.add_argument("--out", default="wortplan.mp4")
    p.add_argument("--tabelle", default=None)
    p.add_argument("--vorschau", action="store_true", help="zwei Drittel Grösse, schnell")
    a = p.parse_args()

    plan = json.loads(Path(a.plan).read_text())
    basis = Path(a.plan).parent
    video = basis / plan["video"]
    info = probe(str(video))
    woerter = lade_woerter(basis / plan["woerter"])
    br, ho = (int(x) for x in (plan.get("format") or "1080x1920").split("x"))
    if a.vorschau:
        br, ho = int(br * 0.667) // 2 * 2, int(ho * 0.667) // 2 * 2
    fps = plan.get("fps", 30)
    out = Path(a.out)

    # Tabelle: alles, was in CapCut nachgebaut wird
    zeilen, ein, filt = [], ["-i", str(video)], []
    idx = 1
    zooms = []
    for z in plan.get("zoom", []):
        t, _ = zeit_fuer(z, woerter)
        zooms.append((t, t + float(z.get("dauer", 2.0)), float(z.get("faktor", 1.15))))
        zeilen.append({"zeit": t, "wort": z.get("wort", ""), "element": f'Zoom ×{z.get("faktor", 1.15)}',
                       "einflug": "Sprung", "dauer": z.get("dauer", 2.0), "geraeusch": ""})

    v = f"[0:v]fps={fps},scale={br}:{ho}:force_original_aspect_ratio=increase,crop={br}:{ho},setsar=1"
    if zooms:
        zexpr = "1" + "".join(f"+{f-1:.3f}*between(t,{s:.3f},{e:.3f})" for s, e, f in zooms)
        v += f",scale=w='iw*({zexpr})':h='ih*({zexpr})':eval=frame,crop={br}:{ho}"
    v += "[basis]"
    filt.append(v)
    strom = "[basis]"

    ton_teile = []
    for n, el in enumerate(plan.get("elemente", [])):
        t, wort = zeit_fuer(el, woerter)
        dauer = float(el.get("dauer", 1.5))
        ende = t + dauer
        asset = basis / el["asset"]
        if not asset.exists():
            raise SystemExit(f"Asset fehlt: {asset}")
        w_px = int(float(el.get("breite", 0.5)) * br)
        px, py = el.get("pos", [0.5, 0.35])
        einflug = el.get("einflug", "unten")
        ein += ["-loop", "1", "-i", str(asset)]
        filt.append(f"[{idx}:v]scale={w_px}:-1,format=rgba[e{n}]")
        # Zielposition (Mitte des Stickers), Einflug aus Richtung mit Ease-out, Ausflug zurück
        x0, y0 = f"({px}*W-w/2)", f"({py}*H-h/2)"
        dx = {"links": "(0-W)", "rechts": "W", "oben": "0", "unten": "0", "fade": "0"}[einflug]
        dy = {"links": "0", "rechts": "0", "oben": "(0-H)", "unten": "H", "fade": "0"}[einflug]
        p_in = f"min(1,(t-{t:.3f})/{EINFLUG})"
        p_out = f"max(0,(t-{ende - AUSFLUG:.3f})/{AUSFLUG})"
        versatz = f"(pow(1-{p_in},2)+pow({p_out},2))"
        x = f"{x0}+{dx}*{versatz}" if dx != "0" else x0
        y = f"{y0}+{dy}*{versatz}" if dy != "0" else y0
        if einflug == "fade":
            filt[-1] = (f"[{idx}:v]scale={w_px}:-1,format=rgba,"
                        f"fade=t=in:st={t:.3f}:d={EINFLUG}:alpha=1,"
                        f"fade=t=out:st={ende - AUSFLUG:.3f}:d={AUSFLUG}:alpha=1[e{n}]")
        filt.append(f"{strom}[e{n}]overlay=x='{x}':y='{y}':enable='between(t,{t:.3f},{ende:.3f})'"
                    f":eval=frame[s{n}]")
        strom = f"[s{n}]"
        idx += 1
        ger = ""
        if el.get("geraeusch"):
            g = basis / el["geraeusch"]
            if not g.exists():
                raise SystemExit(f"Geräusch fehlt: {g}")
            bei = max(0.0, t - VORLAUF)
            ein += ["-i", str(g)]
            filt.append(f'[{idx}:a]volume={el.get("pegel_db", -8)}dB,'
                        f"afade=t=in:d=0.10,afade=t=out:st=0.10:d=0.10,"
                        f"adelay={int(bei * 1000)}|{int(bei * 1000)}[g{n}]")
            ton_teile.append(f"[g{n}]"); idx += 1
            ger = Path(el["geraeusch"]).name
        zeilen.append({"zeit": t, "wort": wort, "element": Path(el["asset"]).name,
                       "einflug": einflug, "dauer": dauer, "geraeusch": ger})

    ut = plan.get("untertitel", {})
    if ut.get("an", True):
        ass = out.with_suffix(".ass")
        ass_datei(woerter, ut, br, ho, ass)
        filt.append(f"{strom}ass='{ass.as_posix()}'[vid]")
    else:
        filt.append(f"{strom}null[vid]")

    karte = ["-map", "[vid]"]
    if info.get("ton"):
        if ton_teile:
            filt.append("[0:a]aformat=sample_rates=48000:channel_layouts=stereo[o]")
            filt.append("[o]" + "".join(ton_teile) + f"amix=inputs={len(ton_teile) + 1}:normalize=0:duration=first,"
                        "alimiter=limit=-2dB:level=false[aud]")
            karte += ["-map", "[aud]"]
        else:
            filt.append("[0:a]alimiter=limit=-2dB:level=false[aud]")
            karte += ["-map", "[aud]"]
        karte += ["-c:a", "aac", "-b:a", "192k"]

    cmd = [ffmpeg(), "-hide_banner", "-loglevel", "error", *ein,
           "-filter_complex", ";".join(filt), *karte, "-t", str(info["dauer"]),
           "-c:v", "libx264", "-preset", "veryfast" if a.vorschau else "slow",
           "-crf", "26" if a.vorschau else "18", "-pix_fmt", "yuv420p", "-r", str(fps),
           "-y", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:], file=sys.stderr)
        raise SystemExit("ffmpeg ist gescheitert")

    zeilen.sort(key=lambda z: z["zeit"])
    bereiche, hinweise = teile_pruefen(plan, woerter, info["dauer"])

    def teil(t: float) -> str:
        return next((n for s0, e0, n in bereiche if s0 <= t < e0), "")

    md = ["| Zeit | Teil | Wort | Element | Einflug | Dauer | Geräusch |", "|---|---|---|---|---|---|---|"]
    for z in zeilen:
        md.append(f'| {z["zeit"]:.2f} s | {teil(z["zeit"])} | {z["wort"]} | {z["element"]} | {z["einflug"]} | {z["dauer"]} s | {z["geraeusch"]} |')
    if bereiche:
        md += ["", "| Teil | Von | Bis |", "|---|---|---|"] + [f"| {n} | {s0:.1f} s | {e0:.1f} s |" for s0, e0, n in bereiche]
    for h in hinweise:
        print("Hinweis:", h)
    tabelle = Path(a.tabelle) if a.tabelle else out.with_suffix(".plan.md")
    tabelle.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f'{len(woerter)} Wörter als Untertitel, {len(plan.get("elemente", []))} Elemente, '
          f'{len(zooms)} Zooms -> {out}{" (Vorschau)" if a.vorschau else ""}')
    print(f"Tabelle zum Nachbauen: {tabelle}")


if __name__ == "__main__":
    main()

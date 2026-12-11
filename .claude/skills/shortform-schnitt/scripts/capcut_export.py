#!/usr/bin/env python3
"""Aus einem Wort-Plan ein CapCut-Projekt (Draft) erzeugen, das in CapCut nur noch feingeschliffen wird.

    python3 capcut_export.py wortplan.json --out "Drafts/" --name "Video 1" \
        [--medienpfad "C:\\Users\\<Name>\\Videos\\Video 1\\medien"]

Ergebnis: ein Ordner `<out>/<name>/` mit draft_content.json und
draft_meta_info.json (CapCut-Draft) und daneben `<out>/<name>-medien/` mit
allen Mediendateien. Ablauf auf dem Rechner:
  1. Ordner `<name>-medien` an den Ort kopieren, der als --medienpfad angegeben
     wurde (die Draft-Datei zeigt genau dorthin).
  2. Ordner `<name>` in den CapCut-Drafts-Ordner kopieren (CapCut: Einstellungen,
     «Drafts Location»).
  3. CapCut neu starten, Draft öffnen.

Spuren: Aufnahme (Hauptspur, mit Zoom-Keyframes), Sticker (eine Videospur mit
PNG-Segmenten, Position-Keyframes für Ein- und Ausflug), Untertitel (ein
Textsegment pro Wort), Geräusche (Audiospur). Was CapCut danach von Hand
braucht: Hintergrund entfernen (Auto cutout), Bewegungsunschärfe, Feinschnitt.

Baut auf pycapcut (pip install pycapcut pymediainfo imageio). Ungeprüft gegen
die aktuelle CapCut-Version; pycapcut 0.0.4 vom 16.10.2026.
"""
import argparse, json, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ff import probe
from wortplan import lade_woerter, zeit_fuer, EINFLUG, AUSFLUG, VORLAUF

try:
    import pycapcut as cc
    from pycapcut import trange_seconds, ClipSettings, TextStyle, TextShadow, KeyframeProperty, SEC
except ImportError:
    raise SystemExit("pycapcut fehlt: pip install pycapcut pymediainfo imageio")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("plan")
    p.add_argument("--out", required=True, help="Ordner, in dem der Draft-Ordner entsteht")
    p.add_argument("--name", default="Wortplan")
    p.add_argument("--medienpfad", default=None,
                   help="Pfad, unter dem die Medien auf dem eigenen Rechner liegen werden (wird in den Draft geschrieben)")
    a = p.parse_args()

    plan = json.loads(Path(a.plan).read_text())
    basis = Path(a.plan).parent
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    medien = out / f"{a.name}-medien"; medien.mkdir(exist_ok=True)
    br, ho = (int(x) for x in (plan.get("format") or "1080x1920").split("x"))
    fps = int(plan.get("fps", 30))

    def kopiere(rel: str) -> Path:
        q = basis / rel
        if not q.exists():
            raise SystemExit(f"Datei fehlt: {q}")
        ziel = medien / q.name
        if not ziel.exists():
            shutil.copy(q, ziel)
        return ziel

    woerter = lade_woerter(basis / plan["woerter"])
    video = kopiere(plan["video"])
    dauer = probe(str(video))["dauer"]

    folder = cc.DraftFolder(str(out))
    if folder.has_draft(a.name):
        folder.remove(a.name)
    s = folder.create_draft(a.name, br, ho, fps)
    s.add_track(cc.TrackType.video, "Aufnahme", relative_index=0)
    s.add_track(cc.TrackType.video, "Sticker", relative_index=2)
    s.add_track(cc.TrackType.text, "Untertitel")
    s.add_track(cc.TrackType.audio, "Geraeusche")

    # Hauptspur mit Zoom-Sprüngen (Keyframes 1 Frame auseinander = harter Sprung)
    frame = 1.0 / fps
    haupt_mat = cc.VideoMaterial(str(video))
    dauer = min(dauer, haupt_mat.duration / SEC)
    haupt = cc.VideoSegment(haupt_mat, trange_seconds(0, duration=dauer))
    zooms = []
    for z in plan.get("zoom", []):
        t, _ = zeit_fuer(z, woerter); f = float(z.get("faktor", 1.15)); d = float(z.get("dauer", 2.0))
        zooms.append((t, t + d, f))
    if zooms:
        haupt.add_keyframe(KeyframeProperty.uniform_scale, 0, 1.0)
        for t0, t1, f in zooms:
            haupt.add_keyframe(KeyframeProperty.uniform_scale, int((t0 - frame) * SEC), 1.0)
            haupt.add_keyframe(KeyframeProperty.uniform_scale, int(t0 * SEC), f)
            haupt.add_keyframe(KeyframeProperty.uniform_scale, int(t1 * SEC), f)
            haupt.add_keyframe(KeyframeProperty.uniform_scale, int((t1 + frame) * SEC), 1.0)
    s.add_segment(haupt, "Aufnahme")

    # Sticker: PNG als Bildsegment, Position in halben Canvas-Einheiten (x rechts, y oben positiv)
    for el in plan.get("elemente", []):
        t, _ = zeit_fuer(el, woerter); d = float(el.get("dauer", 1.5))
        png = kopiere(el["asset"]); mat = cc.VideoMaterial(str(png))
        w_px = float(el.get("breite", 0.5)) * br
        skala = w_px / mat.width
        px, py = el.get("pos", [0.5, 0.35])
        zx, zy = px * 2 - 1, -(py * 2 - 1)
        richtung = el.get("einflug", "unten")
        ox = {"links": -2.5, "rechts": 2.5}.get(richtung, zx)
        oy = {"unten": -2.5, "oben": 2.5}.get(richtung, zy)
        seg = cc.VideoSegment(mat, trange_seconds(t, duration=d),
                              clip_settings=ClipSettings(scale_x=skala, scale_y=skala, transform_x=zx, transform_y=zy))
        if richtung == "fade":
            seg.add_keyframe(KeyframeProperty.alpha, 0, 0.0)
            seg.add_keyframe(KeyframeProperty.alpha, int(EINFLUG * SEC), 1.0)
            seg.add_keyframe(KeyframeProperty.alpha, int((d - AUSFLUG) * SEC), 1.0)
            seg.add_keyframe(KeyframeProperty.alpha, int(d * SEC), 0.0)
        else:
            for prop, von, zu in ((KeyframeProperty.position_x, ox, zx), (KeyframeProperty.position_y, oy, zy)):
                seg.add_keyframe(prop, 0, von)
                seg.add_keyframe(prop, int(EINFLUG * SEC), zu)
                seg.add_keyframe(prop, int((d - AUSFLUG) * SEC), zu)
                seg.add_keyframe(prop, int(d * SEC), von)
        s.add_segment(seg, "Sticker")
        if el.get("geraeusch"):
            g = kopiere(el["geraeusch"]); gd = probe(str(g))["dauer"]
            bei = max(0.0, t - VORLAUF)
            vol = round(10 ** (float(el.get("pegel_db", -8)) / 20), 3)
            aseg = cc.AudioSegment(str(g), trange_seconds(bei, duration=gd), volume=vol)
            aseg.add_fade("0.1s", "0.1s")
            s.add_segment(aseg, "Geraeusche")

    # Untertitel: ein Textsegment pro Wort
    ut = plan.get("untertitel", {})
    if ut.get("an", True):
        groesse = float(ut.get("capcut_groesse", 6.0))
        ty = -(float(ut.get("y", 0.86)) * 2 - 1)
        for i, w in enumerate(woerter):
            ende = woerter[i + 1]["start"] if i + 1 < len(woerter) else w["end"] + 0.3
            ende = min(ende, w["end"] + 0.6)
            if ende - w["start"] < 0.04:
                ende = w["start"] + 0.04
            txt = w["text"].upper() if ut.get("versalien") else w["text"]
            seg = cc.TextSegment(txt, trange_seconds(w["start"], end=ende),
                                 style=TextStyle(size=groesse, bold=True, color=(1.0, 1.0, 1.0), align=1),
                                 clip_settings=ClipSettings(transform_y=ty),
                                 shadow=TextShadow(alpha=0.6, diffuse=12.0, distance=4.0))
            s.add_segment(seg, "Untertitel")

    s.save()
    draft = out / a.name
    # Medienpfade auf den Zielrechner umschreiben
    if a.medienpfad:
        inhalt = (draft / "draft_content.json").read_text(encoding="utf-8")
        alt = str(medien.resolve())
        neu = a.medienpfad.rstrip("\\/")
        sep = "\\" if ("\\" in neu or ":" in neu[:3]) else "/"
        for datei in medien.iterdir():
            inhalt = inhalt.replace(json.dumps(str((medien / datei.name).resolve()))[1:-1],
                                    json.dumps(neu + sep + datei.name)[1:-1])
        inhalt = inhalt.replace(json.dumps(alt)[1:-1], json.dumps(neu)[1:-1])
        (draft / "draft_content.json").write_text(inhalt, encoding="utf-8")
    d = json.loads((draft / "draft_content.json").read_text(encoding="utf-8"))
    n_text = sum(len(tr["segments"]) for tr in d["tracks"] if tr["type"] == "text")
    n_vid = sum(len(tr["segments"]) for tr in d["tracks"] if tr["type"] == "video")
    n_aud = sum(len(tr["segments"]) for tr in d["tracks"] if tr["type"] == "audio")
    print(f"Draft «{a.name}»: {len(d['tracks'])} Spuren, {n_vid} Bild-, {n_text} Text-, {n_aud} Tonsegmente, "
          f"{d['duration'] / SEC:.1f}s -> {draft}")
    print(f"Medien: {medien} ({len(list(medien.iterdir()))} Dateien)"
          + (f", im Draft verwiesen als {a.medienpfad}" if a.medienpfad else ", im Draft mit absoluten Pfaden dieses Rechners"))


if __name__ == "__main__":
    main()

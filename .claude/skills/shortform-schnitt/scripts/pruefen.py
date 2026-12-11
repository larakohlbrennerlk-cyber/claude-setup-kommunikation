#!/usr/bin/env python3
"""Einen geschnittenen Film gegen die Standards messen, statt ihn anzuschauen.

    python3 pruefen.py schnitt.mp4 [--beatgrid beatgrid.json] [--json bericht.json]

Misst: Anzahl Einstellungen, Cliplängen, Abstand jedes Schnitts zum nächsten
Ton-Einsatz und zum Taktraster, Lautheit in LUFS. Gibt pro Kennzahl aus, ob sie
im Zielbereich liegt. Vor dem Rendern laufen lassen, nicht danach.
"""
import argparse, json, re, subprocess, sys, wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from ff import ffmpeg, probe, run
from beatgrid import HOP, onsets, spektralfluss

# Zielbereiche, kalibriert am Referenzvideo (siehe REFERENZ.md), nicht geraten.
ZIEL = {"median_cliplaenge": (0.25, 1.00),      # Referenz 0.40 s
        "anteil_unter_1s": (0.60, 1.00),        # Referenz 0.84
        "median_ton_versatz_ms": (0, 150),      # Referenz 130 ms, Zufall 350 ms
        "schnitte_auf_ton_100ms": (0.40, 1.00), # Referenz 0.46
        "lufs": (-15.0, -9.0),                  # Referenz -10.9
        "true_peak_db": (-99, -0.5),            # Referenz +2.0 = übersteuert, nicht nachmachen
        "median_raster_versatz_ms": (0, 90)}    # Referenz 77 ms


def schnitte(pfad: str, schwelle: float = 0.30) -> list[float]:
    err = run([ffmpeg(), "-hide_banner", "-i", pfad, "-filter:v",
               f"select='gt(scene,{schwelle})',showinfo", "-f", "null", "-"])
    return [round(float(t), 3) for t in re.findall(r"pts_time:([\d.]+)", err)]


def lautheit(pfad: str) -> tuple[float | None, float | None]:
    err = run([ffmpeg(), "-hide_banner", "-i", pfad, "-af", "ebur128=peak=true", "-f", "null", "-"])
    i = re.search(r"I:\s*(-?[\d.]+) LUFS", err[-2000:])
    p = re.search(r"Peak:\s*(-?[\d.]+) dBFS", err[-2000:])
    return (float(i[1]) if i else None), (float(p[1]) if p else None)


def ton_einsaetze(pfad: str) -> list[float]:
    tmp = Path(pfad).with_suffix(".pruef.wav")
    r = subprocess.run([ffmpeg(), "-hide_banner", "-loglevel", "error", "-i", pfad,
                        "-vn", "-ac", "1", "-ar", "16000", "-y", str(tmp)],
                       capture_output=True, text=True)
    if r.returncode or not tmp.exists():
        return []
    with wave.open(str(tmp)) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    fl, S = spektralfluss(x, sr)
    ts = [o["t"] for o in onsets(fl, S, sr)]
    tmp.unlink(missing_ok=True)
    return ts


def urteil(wert, spanne) -> str:
    if wert is None:
        return "  ?"
    return " ok" if spanne[0] <= wert <= spanne[1] else "  !"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("film")
    p.add_argument("--beatgrid", help="beatgrid.json für die Rasterprüfung")
    p.add_argument("--json", help="Bericht als JSON schreiben")
    a = p.parse_args()

    m = probe(a.film)
    c = schnitte(a.film)
    laengen = np.array([b - x for x, b in zip([0.0] + c, c + [m["dauer"]])])
    ons = np.array(ton_einsaetze(a.film))
    versatz = np.array([min(abs(ons - t)) for t in c]) if len(ons) and c else np.array([])
    lufs, peak = lautheit(a.film) if m["ton"] else (None, None)

    b = {"datei": m["datei"], "dauer": m["dauer"], "format": f'{m["breite"]}x{m["hoehe"]}',
         "fps": m["fps"], "einstellungen": len(laengen),
         "schnitte_pro_minute": round(len(laengen) / m["dauer"] * 60, 1),
         "median_cliplaenge": round(float(np.median(laengen)), 2),
         "kuerzeste": round(float(laengen.min()), 2), "laengste": round(float(laengen.max()), 2),
         "anteil_unter_1s": round(float((laengen < 1.0).mean()), 2),
         "median_ton_versatz_ms": round(float(np.median(versatz)) * 1000) if len(versatz) else None,
         "schnitte_auf_ton_100ms": round(float((versatz < 0.10).mean()), 2) if len(versatz) else None,
         "lufs": lufs, "true_peak_db": peak}

    if a.beatgrid and Path(a.beatgrid).exists():
        g = json.loads(Path(a.beatgrid).read_text())
        h = g["halbbeat_s"]; ph = g["phase_s"]
        ab = [abs(((t - ph + h / 2) % h) - h / 2) for t in c]
        b["median_raster_versatz_ms"] = round(float(np.median(ab)) * 1000) if ab else None
        b["schnitte_auf_raster_60ms"] = round(float(np.mean([x < 0.06 for x in ab])), 2) if ab else None

    print(f'{b["datei"]}  {b["dauer"]}s  {b["format"]}  {b["fps"]}fps')
    for k, v in b.items():
        if k in ("datei", "dauer", "format", "fps"):
            continue
        print(f"{urteil(v, ZIEL[k]) if k in ZIEL else '   '}  {k:28s} {v}")
    if a.json:
        Path(a.json).write_text(json.dumps(b, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

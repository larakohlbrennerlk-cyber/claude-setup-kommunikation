#!/usr/bin/env python3
"""Rohmaterial bewerten: pro Einstellung Schärfe, Wackeln, Belichtung, Bewegung, Gesicht, Sprache.

    python3 scripts/bewerten.py raw/ --out sichtung/            # Ordner oder Datei
    python3 scripts/bewerten.py clip.mp4 --schwelle 0.3

Schreibt sichtung/katalog.json und sichtung/katalog.md plus pro Einstellung ein
Bild in sichtung/szenen/. Der Technik-Wert (0 bis 100) misst nur Bildqualität:
Schärfe 35 %, Ruhe (kein Wackeln) 30 %, Belichtung 25 %, Gesicht scharf im Bild 10 %.
Er sagt nichts über Inhalt oder Gefühl. Die Spalten inhalt, stimmung, einstellung,
richtung füllt Claude nach Ansicht der Szenenbilder; erst danach wird gewählt.

«schnittpunkt» ist der Beginn der Bewegung in der Einstellung (Schnitt auf Bewegungsbeginn,
Smith 2012). Alle Schwellen sind Annahmen vom 30.11.2026, nicht an eigenem Material
kalibriert. Gesichter brauchen opencv-python-headless (4.10, Haar); ohne bleibt die Spalte leer.
"""
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from ff import ffmpeg, probe
from sichten import schnitte, VIDEO

FPS = 10          # Analysebilder pro Sekunde
BREITE = 320
MIN_S = 0.4       # kürzere Einstellungen werden nicht bewertet


def frames(pfad: str, ho_in: int, br_in: int):
    br = BREITE
    ho = max(2, int(round(br * ho_in / br_in / 2)) * 2)
    cmd = [ffmpeg(), "-hide_banner", "-loglevel", "error", "-i", pfad, "-vf",
           f"fps={FPS},scale={br}:{ho},format=gray", "-f", "rawvideo", "-"]
    roh = subprocess.run(cmd, capture_output=True).stdout
    n = len(roh) // (br * ho)
    return np.frombuffer(roh[: n * br * ho], np.uint8).reshape(n, ho, br).astype(np.float32)


def audio(pfad: str) -> np.ndarray:
    cmd = [ffmpeg(), "-hide_banner", "-loglevel", "error", "-i", pfad, "-vn", "-ac", "1",
           "-ar", "16000", "-f", "s16le", "-"]
    roh = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(roh, np.int16).astype(np.float32) / 32768.0 if roh else np.zeros(0, np.float32)


def laplace_var(f: np.ndarray) -> float:
    l = 4 * f[1:-1, 1:-1] - f[:-2, 1:-1] - f[2:, 1:-1] - f[1:-1, :-2] - f[1:-1, 2:]
    return float(l.var())


def verschiebung(a: np.ndarray, b: np.ndarray) -> tuple[float, float]:
    a, b = a[::2, ::2], b[::2, ::2]
    r = np.fft.fft2(a) * np.conj(np.fft.fft2(b))
    r /= np.abs(r) + 1e-9
    c = np.fft.ifft2(r).real
    y, x = np.unravel_index(np.argmax(c), c.shape)
    h, w = c.shape
    return float(x - w if x > w // 2 else x), float(y - h if y > h // 2 else y)


def gesicht_cv():
    try:
        import cv2
    except ImportError:
        return None, None
    return cv2, cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def bewerte_einstellung(fr: np.ndarray, ton: np.ndarray, t0: float, cv):
    n = len(fr)
    schaerfe = float(np.median([laplace_var(f) for f in fr]))
    diffs = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2)) / 255.0 if n > 1 else np.zeros(1)
    bewegung = float(diffs.mean())
    onset = None
    if n > 3 and diffs.max() > 0.01:
        ref = np.percentile(diffs, 90)
        idx = int(np.argmax(diffs > 0.4 * ref))
        onset = round(t0 + (idx + 1) / FPS, 2)
    sh = np.array([verschiebung(fr[i], fr[i + 1]) for i in range(n - 1)]) if n > 2 else np.zeros((2, 2))
    wackeln = float(np.abs(np.diff(sh, n=2, axis=0)).mean()) if len(sh) > 2 else 0.0
    luma = float(fr.mean() / 255.0)
    dunkel = float((fr < 8).mean())
    hell = float((fr > 247).mean())
    sprache = None
    if len(ton):
        s = ton[int(t0 * 16000): int((t0 + n / FPS) * 16000)]
        if len(s) >= 1600:
            fenster = s[: len(s) // 1600 * 1600].reshape(-1, 1600)
            rms = 20 * np.log10(np.sqrt((fenster ** 2).mean(axis=1)) + 1e-9)
            sprache = round(float((rms > -35).mean()), 2)
    gesicht = augen = None
    if cv is not None:
        c2, kaskade = cv
        treffer, ys = 0, []
        proben = fr[:: max(1, n // 5)]
        for f in proben:
            g = kaskade.detectMultiScale(f.astype(np.uint8), 1.1, 5, minSize=(40, 40))
            if len(g):
                treffer += 1
                x, y, w, h = max(g, key=lambda r: r[2] * r[3])
                ys.append((y + 0.4 * h) / f.shape[0])
        gesicht = round(treffer / len(proben), 2)
        augen = round(float(np.median(ys)), 2) if ys else None
    return dict(schaerfe_roh=round(schaerfe, 1), bewegung=round(bewegung, 4), schnittpunkt=onset,
                wackeln_px=round(wackeln, 2), helligkeit=round(luma, 2), zu_dunkel=round(dunkel, 2),
                zu_hell=round(hell, 2), sprache=sprache, gesicht=gesicht, augenlinie=augen)


def technik(werte: list[dict]) -> None:
    sch = np.array([w["schaerfe_roh"] for w in werte])
    rang = sch.argsort().argsort() / max(1, len(sch) - 1) * 100 if len(sch) > 1 else np.array([50.0])
    for w, r in zip(werte, rang):
        ruhe = max(0.0, 100 - w["wackeln_px"] * 40)
        bel = max(0.0, 100 - abs(w["helligkeit"] - 0.45) * 200 - (w["zu_dunkel"] + w["zu_hell"]) * 100)
        gs = 100 * w["gesicht"] * (r / 100) if w["gesicht"] is not None else 0
        gew = (0.35, 0.30, 0.25, 0.10) if w["gesicht"] is not None else (0.40, 0.33, 0.27, 0.0)
        w["technik"] = int(round(gew[0] * r + gew[1] * ruhe + gew[2] * bel + gew[3] * gs))
        flags = []
        if r < 25: flags.append("unscharf")
        if w["wackeln_px"] > 1.5: flags.append("wackelt")
        if w["helligkeit"] < 0.25 or w["zu_dunkel"] > 0.4: flags.append("zu dunkel")
        if w["helligkeit"] > 0.75 or w["zu_hell"] > 0.2: flags.append("zu hell")
        w["hinweise"] = flags


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("quelle")
    ap.add_argument("--out", default="sichtung")
    ap.add_argument("--schwelle", type=float, default=0.30)
    a = ap.parse_args()
    q = Path(a.quelle)
    dateien = sorted(f for f in ([q] if q.is_file() else q.rglob("*")) if f.suffix.lower() in VIDEO)
    if not dateien:
        raise SystemExit(f"Kein Video unter {q}")
    out = Path(a.out); (out / "szenen").mkdir(parents=True, exist_ok=True)
    cv = gesicht_cv()
    alle = []
    for f in dateien:
        m = probe(str(f))
        fr = frames(str(f), m["hoehe"], m["breite"])
        ton = audio(str(f)) if m["ton"] else np.zeros(0, np.float32)
        grenzen = [0.0] + schnitte(str(f), a.schwelle) + [m["dauer"]]
        for i, (t0, t1) in enumerate(zip(grenzen, grenzen[1:]), 1):
            if t1 - t0 < MIN_S:
                continue
            seg = fr[int(t0 * FPS): max(int(t0 * FPS) + 2, int(t1 * FPS))]
            if len(seg) < 2:
                continue
            w = bewerte_einstellung(seg, ton, t0, cv if cv[0] else None)
            bild = out / "szenen" / f"{f.stem}-{i:02d}.jpg"
            subprocess.run([ffmpeg(), "-hide_banner", "-loglevel", "error", "-ss", f"{(t0 + t1) / 2:.2f}",
                            "-i", str(f), "-frames:v", "1", "-vf", "scale=360:-2", "-y", str(bild)])
            alle.append(dict(clip=f.name, nr=i, von=round(t0, 2), bis=round(t1, 2), dauer=round(t1 - t0, 2),
                             bild=str(bild), **w, inhalt="", stimmung="", einstellung="", richtung=""))
    if not alle:
        raise SystemExit("Keine Einstellung lang genug")
    technik(alle)
    (out / "katalog.json").write_text(json.dumps(alle, indent=2, ensure_ascii=False))
    md = ["| Clip | Nr | Von | Bis | Technik | Schnittpunkt | Hinweise | Sprache | Gesicht | Inhalt | Stimmung | Einstellung | Richtung |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for w in sorted(alle, key=lambda x: (x["clip"], x["nr"])):
        md.append(f'| {w["clip"]} | {w["nr"]} | {w["von"]} | {w["bis"]} | {w["technik"]} | {w["schnittpunkt"] or ""} | '
                  f'{", ".join(w["hinweise"])} | {w["sprache"] if w["sprache"] is not None else ""} | '
                  f'{w["gesicht"] if w["gesicht"] is not None else ""} | | | | |')
    (out / "katalog.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{len(alle)} Einstellungen bewertet -> {out / 'katalog.md'}")
    print("Nächster Schritt: Szenenbilder in", out / "szenen", "ansehen und inhalt, stimmung, einstellung, richtung ergänzen.")


if __name__ == "__main__":
    main()

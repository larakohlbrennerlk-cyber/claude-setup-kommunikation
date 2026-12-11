"""Standard-Look für Sprechvideos: dezente Farbkorrektur (Näherung eines gängigen CapCut-Standardlooks).

Werte (CapCut-Regler von -100 bis 100) aus einem Guide für den Collage-Stil:
Saturation 2, Exposure -2, Contrast 7, Highlight 4, Shadow -2, Whites 2,
Blacks -2. Der Guide empfiehlt dezente Anpassungen; es soll natürlich bleiben.

Die Umrechnung auf ffmpeg ist eine Näherung, kein CapCut-Äquivalent:
  Saturation und Contrast -> eq (1 + Wert/100), Exposure -> eq brightness (Wert/100),
  Whites, Blacks, Highlight, Shadow -> curves (Wert/100 * 0.5 Versatz an den Stützpunkten).
Wirkung vor dem Einsatz am eigenen Material anschauen.

  python3 scripts/grade.py clip.mp4 --out clip-g.mp4
  python3 scripts/grade.py clip.mp4 --staerke 1.5      # alle Werte mal 1.5
  python3 scripts/grade.py clip.mp4 --contrast 10 --saturation 0   # einzelne Regler
"""
import argparse, os
from ff import ffmpeg, probe, run

STANDARD = dict(saturation=2, exposure=-2, contrast=7, highlight=4, shadow=-2, whites=2, blacks=-2)


def filterkette(w: dict) -> str:
    f = lambda k: w[k] / 100.0
    eq = f"eq=saturation={1 + f('saturation'):.4f}:contrast={1 + f('contrast'):.4f}:brightness={f('exposure'):.4f}"
    pts = [(0.0, 0.0),
           (max(0.0, -f("blacks") * 0.5) if w["blacks"] < 0 else 0.0, 0.0),
           (0.25, 0.25 + f("shadow") * 0.5),
           (0.75, 0.75 + f("highlight") * 0.5),
           (1.0 - (f("whites") * 0.5 if w["whites"] > 0 else 0.0), 1.0)]
    # Stützpunkte nach x ordnen, doppelte x entfernen
    pts = sorted(dict(pts).items())
    curves = "curves=all='" + " ".join(f"{x:.4f}/{max(0.0, min(1.0, y)):.4f}" for x, y in pts) + "'"
    return eq + "," + curves


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("clip")
    ap.add_argument("--out")
    ap.add_argument("--staerke", type=float, default=1.0, help="alle Werte mal diesen Faktor")
    for k, v in STANDARD.items():
        ap.add_argument(f"--{k}", type=float, default=None, help=f"Standard {v}")
    a = ap.parse_args()
    w = {k: (getattr(a, k) if getattr(a, k) is not None else v) * a.staerke for k, v in STANDARD.items()}
    out = a.out or os.path.splitext(a.clip)[0] + "-g.mp4"
    info = probe(a.clip)
    cmd = [ffmpeg(), "-y", "-hide_banner", "-i", a.clip, "-vf", filterkette(w)]
    cmd += ["-c:a", "copy"] if info["ton"] else ["-an"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", out]
    err = run(cmd)
    if not os.path.exists(out):
        raise SystemExit(err[-800:])
    print(f"{out}: {probe(out)['dauer']} s, Werte {w}")


if __name__ == "__main__":
    main()

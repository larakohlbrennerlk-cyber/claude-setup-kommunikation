"""KI-Clips (Seedance, Kling, Higgsfield) vor dem Einbau nachbearbeiten.

Tempo, Bewegungsunschärfe und Grain, damit Ungenauigkeiten der Animation
weniger auffallen (Vorgehen aus «Timeline 01», Aussage der Autorin, nicht
gemessen). Die Prozentwerte sind Näherungen, kein CapCut-Äquivalent:
Bewegungsunschärfe = Mischung aus Original und Mittel über 5 Bilder,
Grain = zeitlich wechselndes Rauschen mit Stärke = Prozent * 0.4.

Aufruf:
  python3 scripts/ki_nachbearbeitung.py clip.mp4 --out clip-ki.mp4
  python3 scripts/ki_nachbearbeitung.py clip.mp4 --tempo 3.6 --blur 50 --grain 30
Freistellen (Hintergrund entfernen) ist ein eigener Schritt, siehe
`npx hyperframes remove-background`.
"""
import argparse, os
from ff import ffmpeg, probe, run


def atempo(t: float) -> str:
    teile = []
    while t > 2.0:
        teile.append("atempo=2.0"); t /= 2.0
    while t < 0.5:
        teile.append("atempo=0.5"); t /= 0.5
    teile.append(f"atempo={t:.4f}")
    return ",".join(teile)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("clip")
    ap.add_argument("--out")
    ap.add_argument("--tempo", type=float, default=1.0, help="Geschwindigkeit, 1.0 = unverändert")
    ap.add_argument("--blur", type=float, default=50, help="Bewegungsunschärfe in Prozent, 0 = aus")
    ap.add_argument("--grain", type=float, default=30, help="Grain in Prozent, 0 = aus")
    a = ap.parse_args()

    out = a.out or os.path.splitext(a.clip)[0] + "-ki.mp4"
    info = probe(a.clip)
    f = []
    if a.tempo != 1.0:
        f.append(f"setpts=PTS/{a.tempo}")
    if a.blur > 0:
        f.append("split[o][b];[b]tmix=frames=5[bl];[o][bl]blend=all_mode=normal:all_opacity=%.2f" % (a.blur / 100))
    if a.grain > 0:
        f.append("noise=alls=%d:allf=t" % round(a.grain * 0.4))
    vf = ",".join(f) if f else "null"
    cmd = [ffmpeg(), "-y", "-hide_banner", "-i", a.clip, "-vf", vf]
    if info["ton"]:
        cmd += ["-af", atempo(a.tempo) if a.tempo != 1.0 else "anull", "-c:a", "aac"]
    else:
        cmd += ["-an"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", out]
    err = run(cmd)
    if not os.path.exists(out):
        raise SystemExit(err[-800:])
    n = probe(out)
    print(f"{out}: {n['dauer']} s (vorher {info['dauer']} s), {n['breite']}x{n['hoehe']}")


if __name__ == "__main__":
    main()

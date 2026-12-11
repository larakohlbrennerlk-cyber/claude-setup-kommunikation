#!/usr/bin/env python3
"""Aus einem Schnittplan einen Rohschnitt bauen und die Abweichungen melden.

    python3 schnitt.py schnittplan.json --out schnitt.mp4 [--vorschau]

schnittplan.json:
{
  "beatgrid": "beatgrid.json",          # optional, dann wird auf das Raster gerastet
  "format": "1080x1920", "fps": 30,
  "musik":  {"datei": "musik.mp3", "ab": 0.0, "pegel_db": -4},
  "clips": [
    {"quelle": "raw/a.mp4", "von": 12.4, "dauer": 0.5, "tempo": 1.0, "ton": false},
    {"quelle": "raw/b.mp4", "von":  3.0, "dauer": 0.32}
  ],
  "sfx": [{"datei": "sfx/whoosh.wav", "bei": 4.2, "pegel_db": -6}]
}

"bei" ist die Zeit im fertigen Film. Ein Effekt gehört 0.5 s VOR den Schnitt,
den er begründet: also "bei" = Schnittzeit minus 0.5.
"""
import argparse, json, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ff import ffmpeg


def rasten(t: float, grid: dict | None) -> float:
    if not grid:
        return t
    h, ph = grid["halbbeat_s"], grid["phase_s"]
    return round(ph + round((t - ph) / h) * h, 3)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("plan")
    p.add_argument("--out", default="schnitt.mp4")
    p.add_argument("--vorschau", action="store_true", help="720p, schnell statt schön")
    a = p.parse_args()

    plan = json.loads(Path(a.plan).read_text())
    basis = Path(a.plan).parent
    grid = None
    if plan.get("beatgrid"):
        g = basis / plan["beatgrid"]
        grid = json.loads(g.read_text()) if g.exists() else None

    br, ho = (plan.get("format") or "1080x1920").split("x")
    if a.vorschau:
        br, ho = str(int(int(br) * 0.667)), str(int(int(ho) * 0.667))
    fps = plan.get("fps", 30)

    ein, filt, teile, oton, zeit = [], [], [], [], 0.0
    bericht = []
    for i, c in enumerate(plan["clips"]):
        soll = float(c["dauer"])
        ist = rasten(zeit + soll, grid) - zeit if grid else soll
        ist = max(1 / fps, round(ist, 3))
        bericht.append({"nr": i, "quelle": Path(c["quelle"]).name, "start_im_film": round(zeit, 3),
                        "dauer_geplant": soll, "dauer_gerastet": ist,
                        "verschiebung_ms": round((ist - soll) * 1000)})
        tempo = float(c.get("tempo", 1.0))
        ein += ["-ss", str(c["von"]), "-t", str(round(ist * tempo, 3)), "-i", str(basis / c["quelle"])]
        v = (f"[{i}:v]setpts=PTS/{tempo},fps={fps},scale={br}:{ho}:force_original_aspect_ratio=increase,"
             f"crop={br}:{ho},setsar=1,trim=duration={ist},setpts=PTS-STARTPTS[v{i}]")
        filt.append(v)
        teile.append(f"[v{i}]")
        if c.get("ton"):
            oton.append((i, zeit, ist, tempo, float(c.get("pegel_db", 0))))
        zeit += ist

    filt.append("".join(teile) + f"concat=n={len(teile)}:v=1:a=0[vid]")

    idx = len(plan["clips"])
    ton_teile = []
    for i, start, dauer, tempo, pegel in oton:
        filt.append(f"[{i}:a]atempo={min(2.0, max(0.5, tempo))},atrim=duration={dauer:.3f},"
                    f"asetpts=PTS-STARTPTS,volume={pegel}dB,"
                    f"afade=t=in:d=0.01,afade=t=out:st={max(0, dauer-0.01):.3f}:d=0.01,"
                    f"adelay={int(start*1000)}|{int(start*1000)}[o{i}]")
        ton_teile.append(f"[o{i}]")
    if plan.get("musik"):
        m = plan["musik"]
        ein += ["-ss", str(m.get("ab", 0)), "-t", str(round(zeit, 3)), "-i", str(basis / m["datei"])]
        filt.append(f'[{idx}:a]volume={m.get("pegel_db", -4)}dB,'
                    f"atrim=duration={zeit:.3f},asetpts=PTS-STARTPTS[mus]")
        ton_teile.append("[mus]"); idx += 1
    for s in plan.get("sfx", []):
        ein += ["-i", str(basis / s["datei"])]
        filt.append(f'[{idx}:a]volume={s.get("pegel_db", -6)}dB,'
                    f'afade=t=in:d=0.10,afade=t=out:st=0.10:d=0.10,'
                    f'adelay={int(float(s["bei"])*1000)}|{int(float(s["bei"])*1000)}[s{idx}]')
        ton_teile.append(f"[s{idx}]"); idx += 1

    karte = ["-map", "[vid]"]
    if ton_teile:
        filt.append("".join(ton_teile) + f"amix=inputs={len(ton_teile)}:normalize=0:duration=first,"
                    f"alimiter=limit=-1dB:level=false,aresample=48000[aud]")
        karte += ["-map", "[aud]", "-c:a", "aac", "-b:a", "192k"]

    cmd = [ffmpeg(), "-hide_banner", "-loglevel", "error", *ein,
           "-filter_complex", ";".join(filt), *karte,
           "-c:v", "libx264", "-preset", "veryfast" if a.vorschau else "slow",
           "-crf", "26" if a.vorschau else "18", "-pix_fmt", "yuv420p", "-r", str(fps),
           "-y", a.out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:], file=sys.stderr)
        raise SystemExit("ffmpeg ist gescheitert")

    gross = [b for b in bericht if abs(b["verschiebung_ms"]) > 60]
    print(f'{len(bericht)} Einstellungen, {zeit:.2f}s -> {a.out}'
          f'{" (Vorschau)" if a.vorschau else ""}')
    if grid:
        print(f'auf {grid["bpm"]} BPM gerastet, {len(gross)} Clips um mehr als 60 ms verschoben')
        for b in gross:
            print(f'  #{b["nr"]:2d} {b["quelle"]:24s} {b["dauer_geplant"]}s -> '
                  f'{b["dauer_gerastet"]}s ({b["verschiebung_ms"]:+d} ms)')
    Path(a.out).with_suffix(".bericht.json").write_text(
        json.dumps({"dauer": round(zeit, 3), "clips": bericht}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

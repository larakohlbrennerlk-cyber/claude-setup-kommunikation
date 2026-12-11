#!/usr/bin/env python3
"""Rohmaterial sichten: Metadaten, harte Schnitte, Kontaktbogen, Ton als WAV.

    python3 sichten.py raw/ --out sichtung/

Schreibt sichtung/sichtung.json und pro Clip einen Kontaktbogen, damit Claude
das Material anschauen kann, ohne jedes Frame einzeln zu lesen.
"""
import argparse, json, math, os, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ff import ffmpeg, probe, run

VIDEO = {".mp4", ".mov", ".m4v", ".mkv", ".webm", ".avi"}

# Ab hier Selects vorschlagen (Annahmen vom 17.11.2026, nicht gemessen).
GRENZE_GESAMT_S = 20 * 60   # Material gesamt
GRENZE_CLIP_S = 5 * 60      # einzelner Clip: Kontaktbogen zeigt dann nur alle 7.5 s ein Bild
GRENZE_CLIPS = 30           # Zahl der Clips


def schnitte(pfad: str, schwelle: float) -> list[float]:
    err = run([ffmpeg(), "-hide_banner", "-i", pfad, "-filter:v",
               f"select='gt(scene,{schwelle})',showinfo", "-f", "null", "-"])
    return [round(float(t), 3) for t in re.findall(r"pts_time:([\d.]+)", err)]


def kontaktbogen(pfad: str, dauer: float, ziel: Path, spalten: int = 5, max_kacheln: int = 40) -> Path | None:
    n = max(1, min(max_kacheln, int(dauer)))
    fps = n / dauer if dauer else 1
    zeilen = math.ceil(n / spalten)
    ziel.parent.mkdir(parents=True, exist_ok=True)
    run([ffmpeg(), "-hide_banner", "-loglevel", "error", "-i", pfad, "-vf",
         f"fps={fps:.4f},scale=360:-2,tile={spalten}x{zeilen}:padding=4:color=white",
         "-frames:v", "1", "-y", str(ziel)])
    return ziel if ziel.exists() else None


def ton(pfad: str, ziel: Path) -> Path | None:
    ziel.parent.mkdir(parents=True, exist_ok=True)
    run([ffmpeg(), "-hide_banner", "-loglevel", "error", "-i", pfad, "-vn",
         "-ac", "1", "-ar", "16000", "-y", str(ziel)])
    return ziel if ziel.exists() else None


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("quelle", help="Datei oder Ordner mit Rohmaterial")
    p.add_argument("--out", default="sichtung")
    p.add_argument("--schwelle", type=float, default=0.30, help="Scene-Schwelle 0..1")
    a = p.parse_args()

    q = Path(a.quelle)
    dateien = sorted(f for f in ([q] if q.is_file() else q.rglob("*")) if f.suffix.lower() in VIDEO)
    if not dateien:
        raise SystemExit(f"Kein Video unter {q}")

    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    clips = []
    for f in dateien:
        m = probe(str(f))
        c = schnitte(str(f), a.schwelle)
        laengen = [round(b - x, 2) for x, b in zip([0.0] + c, c + [m["dauer"]])]
        m |= {
            "pfad": str(f),
            "schnitte": c,
            "einstellungen": len(laengen),
            "median_einstellung": round(sorted(laengen)[len(laengen) // 2], 2),
            "kontaktbogen": str(kontaktbogen(str(f), m["dauer"], out / f"{f.stem}.jpg") or ""),
            "ton_wav": str(ton(str(f), out / f"{f.stem}.wav") or "") if m["ton"] else "",
        }
        clips.append(m)
        print(f'{f.name:40s} {m["dauer"]:7.2f}s  {m["breite"]}x{m["hoehe"]}  '
              f'{m["fps"]}fps  {m["einstellungen"]} Einstellungen')

    ziel = out / "sichtung.json"
    ziel.write_text(json.dumps({"gesamt_s": round(sum(c["dauer"] for c in clips), 2),
                                "clips": clips}, indent=2, ensure_ascii=False))
    print(f"\n{len(clips)} Clips, {sum(c['dauer'] for c in clips):.1f}s gesamt -> {ziel}")

    # Regel: bei langem Material oder vielen Clips Selects vorschlagen.
    gesamt = sum(c["dauer"] for c in clips)
    laengster = max(c["dauer"] for c in clips)
    gruende = []
    if gesamt > GRENZE_GESAMT_S:
        gruende.append(f"{gesamt / 60:.0f} min Material")
    if laengster > GRENZE_CLIP_S:
        gruende.append(f"ein Clip mit {laengster / 60:.0f} min (Kontaktbogen nur alle {laengster / 40:.0f} s ein Bild)")
    if len(clips) > GRENZE_CLIPS:
        gruende.append(f"{len(clips)} Clips")
    if gruende:
        print("\nHINWEIS: " + ", ".join(gruende) + ". Für Sichtung und Rohschnitt Selects (Cutback) "
              "vorschlagen, siehe SKILL.md, Abschnitt «Langes Material oder viele Clips».")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Taktraster und Ton-Einsätze aus einer Musik- oder Tonspur lesen.

    python3 beatgrid.py musik.mp3 --out beatgrid.json [--bpm 126]

Liefert BPM, Phase (wo der erste Zählzeit-Schlag liegt), das Raster der
Halbbeats als Schnittpunkte und die Liste der Ton-Einsätze (Onsets) mit
Kennzeichnung, ob es ein Whoosh (hochfrequent) oder ein Impact (tief) ist.
Diese Zahlen sind die Grundlage jedes Schnittplans.
"""
import argparse, json, subprocess, sys, wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from ff import ffmpeg

HOP = 0.010  # 10 ms Raster


def laden(pfad: str) -> tuple[np.ndarray, int]:
    if not pfad.lower().endswith(".wav"):
        tmp = Path(pfad).with_suffix(".16k.wav")
        subprocess.run([ffmpeg(), "-hide_banner", "-loglevel", "error", "-i", pfad,
                        "-vn", "-ac", "1", "-ar", "16000", "-y", str(tmp)], check=True)
        pfad = str(tmp)
    with wave.open(pfad) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return x, sr


def spektralfluss(x: np.ndarray, sr: int) -> tuple[np.ndarray, np.ndarray]:
    n, hop = 1024, int(sr * HOP)
    anz = (len(x) - n) // hop
    win = np.hanning(n)
    S = np.abs(np.fft.rfft(np.stack([x[i * hop:i * hop + n] * win for i in range(anz)]), axis=1))
    fl = np.maximum(0, np.diff(S, axis=0)).sum(1)
    return fl / (fl.max() or 1), S


def tempo(fl: np.ndarray, unten=70.0, oben=190.0) -> float:
    d = np.maximum(0, np.diff(fl)); d -= d.mean()
    ac = np.correlate(d, d, "full")[len(d) - 1:]
    best = (0.0, -1e18)
    for bpm in np.arange(unten, oben, 0.1):
        lag = int(round(60 / bpm / HOP))
        if 2 * lag < len(ac):
            v = ac[lag] + 0.6 * ac[2 * lag]
            if v > best[1]:
                best = (float(bpm), v)
    return round(best[0], 1)


def phase(fl: np.ndarray, beat: float) -> float:
    t = np.arange(len(fl)) * HOP
    z = (fl * np.exp(-2j * np.pi * t / beat)).sum()
    return float((-np.angle(z) / (2 * np.pi) * beat) % beat)


def onsets(fl: np.ndarray, S: np.ndarray, sr: int, min_abstand=0.12) -> list[dict]:
    k = 25
    med = np.array([np.median(fl[max(0, i - k):i + k]) for i in range(len(fl))])
    freqs = np.fft.rfftfreq(1024, 1 / sr)
    hoch, tief = freqs > 4000, freqs < 200
    roh = [i for i in range(1, len(fl) - 1)
           if fl[i] > med[i] * 2.2 and fl[i] > fl[i - 1] and fl[i] >= fl[i + 1] and fl[i] > 0.06]
    out: list[dict] = []
    for i in roh:
        t = round(i * HOP, 3)
        if out and t - out[-1]["t"] < min_abstand:
            continue
        sp = S[min(i, len(S) - 1)]; ges = sp.sum() + 1e-9
        hf, tf = sp[hoch].sum() / ges, sp[tief].sum() / ges
        out.append({"t": t, "staerke": round(float(fl[i]), 3),
                    "art": "whoosh" if hf > 0.25 else "impact" if tf > 0.45 else "beat"})
    return out


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("audio")
    p.add_argument("--out", default="beatgrid.json")
    p.add_argument("--bpm", type=float, help="BPM vorgeben statt schätzen")
    a = p.parse_args()

    x, sr = laden(a.audio)
    fl, S = spektralfluss(x, sr)
    bpm = a.bpm or tempo(fl)
    beat = 60 / bpm
    ph = phase(fl, beat)
    dauer = len(x) / sr
    halb = beat / 2
    raster = [round(ph + i * halb, 3) for i in range(int((dauer - ph) / halb) + 1)]
    ons = onsets(fl, S, sr)

    d = {"datei": a.audio, "dauer": round(dauer, 3), "bpm": bpm,
         "beat_s": round(beat, 4), "halbbeat_s": round(halb, 4), "phase_s": round(ph, 3),
         "schnittraster_halbbeats": raster,
         "onsets": ons,
         "onsets_whoosh": [o["t"] for o in ons if o["art"] == "whoosh"]}
    Path(a.out).write_text(json.dumps(d, indent=2, ensure_ascii=False))
    print(f"{bpm} BPM, Beat {beat*1000:.0f} ms, Halbbeat {halb*1000:.0f} ms, Phase {ph*1000:.0f} ms")
    print(f"{len(raster)} Rasterpunkte, {len(ons)} Ton-Einsätze "
          f"({sum(o['art']=='whoosh' for o in ons)} Whoosh) -> {a.out}")


if __name__ == "__main__":
    main()

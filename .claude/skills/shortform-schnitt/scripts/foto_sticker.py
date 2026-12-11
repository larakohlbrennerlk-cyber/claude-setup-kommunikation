#!/usr/bin/env python3
"""Foto freistellen und als Sticker mit weissem Rand speichern (Collage-Stil).

    python3 foto_sticker.py foto.jpg sticker.png [--rand 34] [--max 900]

Freistellen läuft lokal über `npx hyperframes remove-background` (Modell
u2net_human_seg, lädt sich beim ersten Mal, rund 170 MB). Danach bleibt nur die
grösste zusammenhängende Fläche (Person), Löcher werden gefüllt, Fransen mit
einer Öffnung entfernt und eine weisse Kontur von --rand Pixeln um die Person
gelegt. Kein Schatten, den setzt HyperFrames oder CapCut selbst.
"""
import argparse, subprocess, tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("foto"); p.add_argument("ziel")
    p.add_argument("--rand", type=int, default=34, help="weisse Kontur in Pixeln (Originalgrösse)")
    p.add_argument("--max", type=int, default=900, help="längste Kante des Ergebnisses")
    a = p.parse_args()

    frei = Path(tempfile.mkdtemp()) / "frei.png"
    subprocess.run(["npx", "hyperframes", "remove-background", str(Path(a.foto).resolve()), "-o", str(frei)], check=True)

    bild = np.array(Image.open(frei).convert("RGBA"))
    alpha = bild[..., 3].astype(float) / 255
    maske = nd.binary_opening(alpha > 0.75, iterations=6)
    lab, n = nd.label(maske)
    if n > 1:
        maske = lab == (1 + int(np.argmax(nd.sum(maske, lab, range(1, n + 1)))))
    maske = nd.binary_fill_holes(maske)
    weich = np.array(Image.fromarray((maske * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(2))) / 255
    alpha = np.minimum(alpha, weich)

    rand = nd.binary_dilation(maske, iterations=a.rand)
    rand = np.array(Image.fromarray((rand * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(3))) / 255
    rand = np.clip((rand - 0.5) * 4 + 0.5, 0, 1)

    aus = np.zeros(bild.shape, dtype=float)
    aus[..., :3] = 255
    aus[..., 3] = rand * 255
    A = alpha[..., None]
    aus[..., :3] = bild[..., :3] * A + aus[..., :3] * (1 - A)
    aus[..., 3] = np.maximum(aus[..., 3], alpha * 255)
    sticker = Image.fromarray(aus.astype("uint8"), "RGBA")
    sticker = sticker.crop(sticker.getbbox())
    sticker.thumbnail((a.max, a.max))
    sticker.save(a.ziel, optimize=True)
    print(f"{a.ziel}: {sticker.size[0]} x {sticker.size[1]}")


if __name__ == "__main__":
    main()

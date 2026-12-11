#!/usr/bin/env python3
"""Sticker pro Video: Prompt für einen Bogen im Markenstil bauen und den
generierten Bogen in transparente Einzel-PNGs schneiden.

Ablauf (Bildgenerierung läuft über den ElevenLabs-Connector, nicht hier):

  1. motive.json schreiben: Liste von Motiven, die zum gesprochenen Inhalt
     passen, in Reihenfolge der Wörter im Video.
       [{"name": "zwoelf-leute", "motiv": "a cream place card with the number 12 in red", "text": "12"},
        {"name": "ofen", "motiv": "a small red retro oven with the door open"}]
     "text" ist optional und nennt den exakten Text auf dem Sticker.
  2. python3 sticker_bogen.py prompt motive.json
       gibt den Prompt aus (Palette, weisse Kontur, einfarbiger Grund,
       Raster) und sagt, wie viele Spalten und Zeilen der Bogen hat.
  3. Mit dem Prompt im ElevenLabs-Connector generieren (Bildmodell nach Wahl,
     eine Variante reicht; Kosten siehe Anbieter), die PNG herunterladen.
  4. python3 sticker_bogen.py schneiden bogen.png motive.json --out assets/
       schneidet nach dem Raster, stellt jede Zelle gegen den flachen Grund
       frei (Schatten fällt weg, Farbsaum wird entfernt), vergrössert zweifach
       und schreibt assets/<name>.png plus assets/kontrolle.png.
  5. Die Namen in wortplan.json unter "elemente" als "asset" eintragen.

Stil: Palette aus dem Steckbrief der Marke (Option --palette, Beschreibung der
Farben auf Englisch mit Hex-Werten), weisse Stanzkontur, keine Gesichter, kein
Text ausser dem genannten. Ohne --palette steht eine neutrale Vorgabe im Prompt.
"""
import argparse
import json
import math
import sys
from pathlib import Path

PALETTE = ("the brand colours given below, the pale blue of the background, and white; "
           "no other accent colours, no black except as shadow. "
           "BRAND COLOURS: (describe them with hex values, see --palette)")


def raster(n):
    cols = min(5, max(2, math.ceil(math.sqrt(n * 16 / 9))))
    rows = math.ceil(n / cols)
    return cols, rows


def bau_prompt(motive, palette=None):
    n = len(motive)
    cols, rows = raster(n)
    zeilen = []
    texte = []
    for i, m in enumerate(motive, 1):
        z = f"{i} {m['motiv']}"
        if m.get("text"):
            z += f', EXACT TEXT: "{m["text"]}" verbatim, no extra characters'
            texte.append(m["text"])
        zeilen.append(z)
    erlaubt = ("no text at all" if not texte
               else "no text other than " + ", ".join(f'"{t}"' for t in texte))
    return (
        "Intended use: a die-cut sticker pack for a brand, to be "
        "cut out and used as overlay stickers in a short video.\n\n"
        "Background: a flat, even, pale blue surface (#CDE3E8), no texture, no "
        f"gradient, top-down flat lay. Exactly {n} separate stickers arranged in a "
        f"regular grid of {cols} columns and {rows} rows, reading order left to right, "
        "top to bottom, one sticker centred in each cell, none overlapping, generous "
        "spacing, every sticker roughly the same size.\n\n"
        "Each sticker: a thick white die-cut border around the motif (about 3 percent "
        "of the motif size) and a soft grey drop shadow, like a real vinyl sticker on "
        "paper.\n\n"
        "Styles mixed on purpose: mostly photorealistic cut-outs, some glossy chrome 3D "
        "objects, a few hand-drawn single-line illustrations.\n\n"
        f"Strict palette, nothing else: {palette or PALETTE}\n\n"
        "Motifs, one per cell, in this order: " + "; ".join(zeilen) + ".\n\n"
        f"Constraints: no human faces or people anywhere, {erlaubt}, no watermark, "
        "no logos, motifs fully inside their cells."
    ), cols, rows


def schneiden(bogen, motive, out, cols=None, rows=None, schwelle=40):
    import numpy as np
    from PIL import Image, ImageFilter
    from scipy import ndimage

    n = len(motive)
    if not cols:
        cols, rows = raster(n)
    im = Image.open(bogen).convert("RGB")
    A = np.array(im).astype(float)
    H, W, _ = A.shape
    bg = np.median(np.concatenate([A[:10, :10].reshape(-1, 3),
                                   A[-10:, -10:].reshape(-1, 3)]), axis=0)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    cw, ch = W / cols, H / rows
    fertig = []
    for k, m in enumerate(motive):
        r, c = divmod(k, cols)
        x0, y0 = int(c * cw), int(r * ch)
        x1, y1 = int((c + 1) * cw), int((r + 1) * ch)
        cell = A[y0:y1, x0:x1]
        near = np.sqrt(((cell - bg) ** 2).sum(axis=2)) < schwelle
        lab, _ = ndimage.label(near)
        rand = set(lab[0, :]) | set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1])
        rand.discard(0)
        fg = ~np.isin(lab, list(rand))
        lab2, n2 = ndimage.label(fg)
        if n2 == 0:
            print(f"Zelle {k+1} ({m['name']}): nichts gefunden", file=sys.stderr)
            continue
        groessen = ndimage.sum(fg, lab2, range(1, n2 + 1))
        gross = int(np.argmax(groessen)) + 1
        beruehrt = set(lab2[0, :]) | set(lab2[-1, :]) | set(lab2[:, 0]) | set(lab2[:, -1])
        beruehrt.discard(0)
        behalten = [i + 1 for i, s in enumerate(groessen)
                    if (i + 1 == gross) or ((i + 1) not in beruehrt and s > 200)]
        fg = np.isin(lab2, behalten)
        fgd = ndimage.binary_dilation(fg, iterations=1)
        alpha = np.array(Image.fromarray(np.where(fgd, 255, 0).astype(np.uint8))
                         .filter(ImageFilter.GaussianBlur(0.8))).astype(float) / 255
        a = alpha[..., None]
        rgb = np.clip(np.where(a > 0.02, (cell - (1 - a) * bg) / np.maximum(a, 0.02), cell), 0, 255)
        ys, xs = np.where(fgd)
        by0, by1, bx0, bx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        rgba = np.dstack([rgb, alpha * 255]).astype(np.uint8)
        pad = 4
        crop = Image.fromarray(rgba[max(0, by0 - pad):by1 + pad, max(0, bx0 - pad):bx1 + pad], "RGBA")
        crop = crop.resize((crop.width * 2, crop.height * 2), Image.LANCZOS)
        ziel = out / f"{m['name']}.png"
        crop.save(ziel)
        fertig.append((m["name"], crop.size))
    # Kontrollbogen auf dunklem Grund
    sheet = Image.new("RGBA", (1500, 200 * math.ceil(len(fertig) / 6) + 20), (60, 60, 60, 255))
    x = y = 10
    rowh = 0
    for name, _ in fertig:
        s = Image.open(out / f"{name}.png")
        s.thumbnail((230, 170))
        if x + s.width > 1490:
            x = 10
            y += rowh + 10
            rowh = 0
        sheet.alpha_composite(s, (x, y))
        x += s.width + 10
        rowh = max(rowh, s.height)
    sheet.save(out / "kontrolle.png")
    for name, size in fertig:
        print(f"{name}: {size[0]}x{size[1]}")
    print(f"{len(fertig)} von {n} Stickern nach {out}/, Kontrolle in {out}/kontrolle.png")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p1 = sub.add_parser("prompt", help="Prompt im Markenstil ausgeben")
    p1.add_argument("motive")
    p1.add_argument("--palette", help="Farben der Marke als englische Beschreibung mit Hex-Werten")
    p2 = sub.add_parser("schneiden", help="Bogen in Einzel-PNGs schneiden")
    p2.add_argument("bogen")
    p2.add_argument("motive")
    p2.add_argument("--out", default="assets")
    p2.add_argument("--cols", type=int)
    p2.add_argument("--rows", type=int)
    p2.add_argument("--schwelle", type=float, default=40)
    args = ap.parse_args()
    motive = json.loads(Path(args.motive).read_text())
    if args.cmd == "prompt":
        text, cols, rows = bau_prompt(motive, args.palette)
        print(text)
        print(f"\n[Raster {cols} Spalten x {rows} Zeilen, {len(motive)} Motive; "
              f"beim Schneiden --cols {cols} --rows {rows}]", file=sys.stderr)
    else:
        schneiden(args.bogen, motive, args.out, args.cols, args.rows, args.schwelle)


if __name__ == "__main__":
    main()

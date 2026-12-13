#!/usr/bin/env python3
"""
make_thumbnail.py — draw the TPB caption box over a key scene image.

Reproduces the channel's title treatment:
  - optional series pill (white rounded, brown ALL-CAPS text)
  - title line 1: white with dark outline
  - title line 2: mustard/gold text on a dark-brown rounded box
  - handle caption underneath (white, dark outline)

Requires Pillow (pip install pillow). Fonts: a heavy rounded sans
(Fredoka / Baloo 2 / Nunito ExtraBold). Falls back to DejaVu if absent.

Usage:
  python3 make_thumbnail.py key.png out.jpg \
      --line1 "Rahasia" --line2 "Nasi Padang" \
      --handle "@TumbuhPahamBersama" [--series "AGUS & DIMAS · PART 5"] \
      [--font /path/Fredoka-Bold.ttf]
"""
import argparse
from PIL import Image, ImageDraw, ImageFont

GOLD = (224, 163, 46)
BROWN = (36, 26, 16)
WHITE = (255, 255, 255)


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)


def rounded(draw, box, r, fill):
    draw.rounded_rectangle(box, radius=r, fill=fill)


def outlined(draw, xy, text, fnt, fill, outline=(0, 0, 0), w=4):
    x, y = xy
    for dx in range(-w, w + 1):
        for dy in range(-w, w + 1):
            if dx or dy:
                draw.text((x + dx, y + dy), text, font=fnt, fill=outline)
    draw.text((x, y), text, font=fnt, fill=fill)


def center_x(draw, text, fnt, W):
    b = draw.textbbox((0, 0), text, font=fnt)
    return (W - (b[2] - b[0])) // 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--line1", required=True)
    ap.add_argument("--line2", required=True)
    ap.add_argument("--handle", required=True)
    ap.add_argument("--series", default="")
    ap.add_argument("--font", default="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    a = ap.parse_args()

    im = Image.open(a.src).convert("RGB")
    W, Hh = im.size
    d = ImageDraw.Draw(im)
    y = int(Hh * 0.06)

    if a.series:
        fs = font(a.font, int(W * 0.045))
        b = d.textbbox((0, 0), a.series, font=fs)
        tw, th = b[2] - b[0], b[3] - b[1]
        px, py = 28, 16
        x0 = (W - tw) // 2 - px
        rounded(d, [x0, y, x0 + tw + 2 * px, y + th + 2 * py], (th + 2 * py)//2, WHITE)
        d.text(((W - tw)//2, y + py - b[1]), a.series, font=fs, fill=BROWN)
        y += th + 2 * py + 20

    f1 = font(a.font, int(W * 0.11))
    outlined(d, (center_x(d, a.line1, f1, W), y), a.line1, f1, WHITE, w=5)
    b1 = d.textbbox((0, 0), a.line1, font=f1)
    y += (b1[3] - b1[1]) + 24

    f2 = font(a.font, int(W * 0.11))
    b2 = d.textbbox((0, 0), a.line2, font=f2)
    tw2, th2 = b2[2] - b2[0], b2[3] - b2[1]
    px, py = 34, 18
    x0 = (W - tw2)//2 - px
    rounded(d, [x0, y, x0 + tw2 + 2*px, y + th2 + 2*py], 28, BROWN)
    d.text(((W - tw2)//2, y + py - b2[1]), a.line2, font=f2, fill=GOLD)
    y += th2 + 2*py + 24

    fh = font(a.font, int(W * 0.05))
    outlined(d, (center_x(d, a.handle, fh, W), y), a.handle, fh, WHITE, w=3)

    im.save(a.out, quality=92)
    print("wrote", a.out)


if __name__ == "__main__":
    main()

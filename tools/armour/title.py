"""The suit on the main page, from both sides, its infrared lines as a gun sees them, among glow-worms.

sh title.sh ../../pictures/suit.jpg draws the two renders it is made of, one with the lines and one without, and
calls it:  python3 title.py with.png without.png out.jpg. Needs Pillow and numpy.
"""

import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

GLOW, WORM = np.array([168, 92, 255]) / 255, np.array([190, 255, 110]) / 255  # infrared is violet in every picture
FACE = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"
CUT = (200, 90, 2200, 1590)  # of a render of 2400 x 1800


def blurred(a, r):
    im = Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r))) / 255


if __name__ == "__main__":
    lit, dark = (np.asarray(Image.open(f).convert("RGB").crop(CUT)) / 255 for f in sys.argv[1:3])
    h, w, _ = lit.shape
    line = np.clip((lit - dark).max(2) * 1.6, 0, 1)
    y, x = np.mgrid[0:h, 0:w]
    haze = np.exp(-(((x - w / 2) / (0.42 * w)) ** 2) - ((y - 0.45 * h) / (0.5 * h)) ** 2)
    out = dark * 0.92 + 0.10 * haze[..., None] * GLOW
    for r, much in ((3, 0.9), (14, 1.5), (55, 2.2), (150, 2.0)):  # the glow, from the line outwards
        out += much * blurred(line, r)[..., None] * GLOW
    out += line[..., None] * (0.35 * GLOW + 0.65)
    rng, worms = random.Random(7), np.zeros((h, w))
    figure = blurred((np.abs(dark - dark[5, 5]).max(2) > 0.04).astype(float), 6) > 0.15
    for _ in range(34):  # glow-worms behind them
        a, b, r = rng.uniform(0, w), rng.uniform(0, 0.86 * h), rng.choice((3, 4, 5, 7))
        worms = np.maximum(worms, np.exp(-((x - a) ** 2 + (y - b) ** 2) / (2 * r * r)) * rng.uniform(0.35, 1))
    worms[figure] = 0
    for r, much in ((0, 0.9), (12, 2.2), (34, 2.6)):
        out += much * (blurred(worms, r) if r else worms)[..., None] * WORM * (~figure)[..., None]
    out = np.clip(out, 0, 1) * (1 - 0.93 * np.clip((y / h - 0.76) / 0.14, 0, 1) ** 1.3)[..., None]  # into the dark below
    im = Image.fromarray(np.uint8(out * 255)).resize((1200, 900), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    big, small = ImageFont.truetype(FACE % "-Bold", 54), ImageFont.truetype(FACE % "", 21)
    gap, name = 16, "LAMPYRIS"
    wide = sum(d.textlength(c, big) for c in name) + gap * (len(name) - 1)
    at = (1200 - wide) / 2
    for c in name:
        d.text((at, 806), c, font=big, fill="#f2ecff")
        at += d.textlength(c, big) + gap
    under = "a laser game of light and radio"
    d.text(((1200 - d.textlength(under, small)) / 2, 868), under, font=small, fill="#b9a9d6")
    im.save(sys.argv[3], quality=90)

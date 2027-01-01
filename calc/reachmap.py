"""Where on the body a shot finds a sensor: the shots of sensors.py laid on a grid, as a picture.

python3 reachmap.py reach.png
    some ten seconds, needs numpy and Pillow; the body is that of plates.py, the suit that of sensors.py

A calculation, nothing is measured. The gun's light, the sensors' angle and threshold and the body's
shadow are those of sensors.py, unchanged; no sensor is dead. The gun stands 1 m and 2 m before the
player and behind him, 1.35 m high, and aims at every centimetre of the plane through his middle.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import sensors as s
import plates as p
from multiprocessing import Pool

PAR, WIDE = s.PAR, s.WIDE
SRC, MAR, POSE, SEED = 2, 3, "hang", 1  # as the run of sensors.py has them
STEP = 0.01
XS = np.arange(-0.55, 0.5501, STEP)
HS = np.arange(0.02, 1.90, STEP)


def setup():
    rng = np.random.default_rng(SEED)
    B = p.body(POSE)
    P, N, W = s.suit(B, None, rng, dead=0.0)
    return B, np.array(P), np.array(N), np.array(W)


def row(a):
    d, side, h = a
    B, P, N, W = setup()
    ri = PAR[1] / 1000
    al = SRC / 2 / PAR[0]
    k0 = 20 * 20 * MAR
    f = np.arange(48) * 2.39996
    q = np.sqrt(ri**2 + ((PAR[2] / 1000) ** 2 - ri**2) * (np.arange(48) + 0.5) / 48)
    ring = np.c_[q * np.cos(f), q * np.sin(f)]
    q = PAR[3] / 1000 * np.sqrt((np.arange(24) + 0.5) / 24)
    cen = np.c_[q * np.cos(f[:24]), q * np.sin(f[:24])]
    O = np.array([0.0, side * d, 1.35])
    out = np.zeros(len(XS), dtype=np.int8)  # 0 beside the body, 1 no sensor sees it, 2 a sensor does
    for j, x in enumerate(XS):
        D = np.array([x, 0.0, h]) - O
        D /= np.linalg.norm(D)
        t = np.array([p.hit(o, O[None], D[None])[0] for o in B])
        if not np.isfinite(t.min()):
            continue
        V = P - O
        ax = V @ D
        R = V - ax[:, None] * D
        L = np.linalg.norm(V, axis=1)
        w = V / L[:, None]
        c = -(w * N).sum(1)
        seen = c > 0.05
        for b in B:
            seen &= ~(p.hit(b, np.broadcast_to(O, w.shape), w) < L - 0.012)
        e1 = np.cross(D, [0, 0, 1.0])
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(D, e1)
        xy = np.c_[R @ e1, R @ e2]
        r_ = np.linalg.norm(xy, axis=1)
        step = lambda x_, w_: 1 / (1 + np.exp(np.clip(x_ / w_, -50, 50)))
        an = np.linalg.norm((xy[:, None] - ring[None]) / ax[:, None, None], axis=2)
        I = step(an - al, np.radians(0.07)).mean(1)
        ac = np.linalg.norm(xy[:, None] / ax[:, None, None] - (cen[None] / ax[:, None, None]), axis=2)
        I = I + PAR[4] * step(ac - np.radians(WIDE), np.radians(0.3)).mean(1)
        I = I + 0.05 * (0.01 / 0.17) ** 2 * np.exp(-((r_ / ax) ** 2) / 2 / 0.17**2)
        E = k0 * I / ax**2 * np.clip(c, 0, None) ** 2 * seen
        out[j] = 2 if (E >= 1).any() else 1
    return out


def draw(maps, P, N, path):
    from PIL import Image, ImageDraw, ImageFont

    S = 4
    F = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"
    ft, fs = ImageFont.truetype(F % "-Bold", 54), ImageFont.truetype(F % "", 33)
    fl, fc = ImageFont.truetype(F % "-Bold", 34), ImageFont.truetype(F % "", 30)
    GREEN, RED, DOT, INK = (63, 174, 90), (214, 69, 61), (13, 24, 48), (31, 35, 40)
    pw, ph = len(XS) * S, len(HS) * S
    W = 2000
    gap, top = (W - 4 * pw) // 5, 190
    img = Image.new("RGB", (W, top + ph + 210), "white")
    dr = ImageDraw.Draw(img)
    dr.text((56, 40), "From where a shot finds a sensor", font=ft, fill=(0, 0, 0))
    dr.text((56, 112), "calculated: a real barrel, how a sensor sees aside, the body in the way; nine sensors on a piece", font=fs, fill=(87, 96, 106))
    for k, (dist, side, name, M) in enumerate(maps):
        rgb = np.full(M.shape + (3,), 255, np.uint8)
        rgb[M == 2] = GREEN
        rgb[M == 1] = RED
        rgb = rgb[::-1]  # the head on top
        if side == 1:
            rgb = rgb[:, ::-1]  # as the one who shoots sees it
        x0 = gap + k * (pw + gap)
        img.paste(Image.fromarray(rgb).resize((pw, ph), Image.NEAREST), (x0, top))
        O = np.array([0.0, side * dist, 1.35])
        for p_, n_ in zip(P, N):  # the sensors that face the gun, where the gun sees them
            v = O - p_
            if n_ @ v / np.linalg.norm(v) < 0.05:
                continue
            X = O + O[1] / (O[1] - p_[1]) * (p_ - O)
            px, py = (X[0] - XS[0]) / STEP, (X[2] - HS[0]) / STEP
            if side == 1:
                px = len(XS) - 1 - px
            cx, cy = x0 + px * S + S / 2, top + (len(HS) - 1 - py) * S + S / 2
            dr.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=DOT)
        seen = round(100 * (M == 2).sum() / (M > 0).sum())
        dr.text((x0 + pw / 2, top + ph + 14), name, font=fl, fill=INK, anchor="ma")
        dr.text((x0 + pw / 2, top + ph + 60), "a sensor sees %d shots of 100" % seen, font=fc, fill=INK, anchor="ma")
    y, x = top + ph + 150, 56
    for col, text in ((GREEN, "at least one sensor sees the shot"), (RED, "no sensor sees it")):
        dr.rounded_rectangle((x, y - 4, x + 30, y + 26), 4, fill=col, outline=INK)
        dr.text((x + 44, y - 6), text, font=fc, fill=INK)
        x += 44 + dr.textlength(text, font=fc) + 50
    dr.ellipse((x, y, x + 20, y + 20), fill=DOT)
    dr.text((x + 34, y - 6), "sensor", font=fc, fill=INK)
    img.save(path)


if __name__ == "__main__":
    B, P, N, W = setup()
    maps = []
    with Pool() as po:
        for d in (1, 2):
            for side, name in ((1, "from the front"), (-1, "from behind")):
                M = np.array(po.map(row, [(d, side, h) for h in HS], chunksize=4))
                maps.append((d, side, "%s, %d m" % (name, d), M))
                print("%d m, %s: a sensor sees %.0f shots of 100" % (d, "front" if side == 1 else "behind", 100 * (M == 2).sum() / (M > 0).sum()))
    if len(sys.argv) > 1:
        draw(maps, P, N, sys.argv[1])

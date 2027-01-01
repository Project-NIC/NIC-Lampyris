"""One plate of matt plastic, white on its back, black that passes infrared on its face: how it glows.

python3 plate.py
    some seconds, needs numpy; BLACK=0.98 before it, as before pane.py and shine.py, for a better black (OTHERS.md),
    WHITE=0.97 for a whiter white, MIRROR=1 WHITE=0.75 for a chrome spray in its place

Rays from LEDs along two opposite edges are followed until they leave the plate. The white sends them back any way, the
black is passed twice at every bounce from the face, and slantwise. The other two edges, which are white, only help. A
calculation, nothing is measured.
"""

import os
from multiprocessing import Pool

import lens
import numpy as np
import plates

INDEX, LOSS, EDGE = 1.5, 0.3, 0.6  # of acrylic; guesses: lost in a metre, sent back by an edge
WHITE, BLACK = (float(os.environ.get(n, v)) for n, v in (("WHITE", 0.85), ("BLACK", 0.9)))  # sends back; passes: guesses
MIRROR = "MIRROR" in os.environ  # the back as a mirror, not as a white
MATT = np.tan(np.radians(12))  # how slanting the small places of the matt face are, a guess
WINDOW, GAP, RAYS = 0.0021, 0.0003, 12000  # m, the bright part of XL-2835IR-T202 and its distance from the plate
WIDE = {"a small panel": 0.12, "a forearm": 0.24, "a chest": 0.36}  # m, between the lit edges
THICK = 0.005  # m, the plate that is taken
ALSO = 0.003, 0.005, 0.008, 0.010
# the plates of a suit: two of every one of the first six
PANELS = {
    "upper arm": 3, "forearm": 3, "hand": 1, "thigh": 3, "shin": 3, "boot": 1,
    "chest": 1, "belly": 2, "sides": 4, "lower front": 1, "back": 1, "ribs behind": 2, "lower back": 1, "helmet": 3, "neck": 1,
}  # fmt: skip
MANY = 2 * sum(list(PANELS.values())[:6]) + sum(list(PANELS.values())[6:])  # 44
# the sensors of a plate, along it or from above down and across it: nine on every piece of a limb with the glove and the
# boot, eighteen on the chest with the belly, on the back and on the head with the neck
EACH = {
    "upper arm": (3, 1), "forearm": (3, 1), "hand": (3, 3), "thigh": (3, 1), "shin": (3, 1), "boot": (3, 3),
    "chest": (2, 3), "belly": (1, 2), "sides": (1, 1), "lower front": (1, 4), "back": (2, 3), "ribs behind": (2, 2), "lower back": (1, 4), "helmet": (2, 2), "neck": (2, 3),
}  # fmt: skip


def sensors(*names):  # on all the plates of these names
    return sum(PANELS[n] * EACH[n][0] * EACH[n][1] for n in names)


EYES = 2 * sensors(*list(PANELS)[:6]) + sensors(*list(PANELS)[6:])  # 162, on a suit
SIZE, LOW = (0.12, 0.20), 0.05  # m, a panel between its lit edges and along them; along them where it is low
LOWS = "belly", "sides", "ribs behind"
# the strips of 940 nm: LEDs a metre, ohm at every three, V that the converter holds for them. Both bought ones are 8 mm
# wide and made for 12 V; their resistors are read on the shop's photos, 331 and 471, and agree with its 12 and 16 W a metre
STRIPS = {"bought, 120 LEDs a metre": (120, 330, 6.0), "bought, 240 LEDs a metre": (240, 470, 6.0), "made to measure": (45, 20, 4.7)}


def strip(*names):  # m, on all the plates of these names
    return sum(PANELS[n] * 2 * (LOW if n in LOWS else SIZE[1]) for n in names)


METRES = 2 * strip(*list(PANELS)[:6]) + strip(*list(PANELS)[6:])  # 15, on a suit of a middling size


def face(rng, d, light, k):  # those that come to the matt face from inside, k: who gets out; the others are turned back
    lean = np.c_[MATT * rng.standard_normal((len(k), 2)), np.ones(len(k))]
    lean /= np.linalg.norm(lean, axis=1)[:, None]
    c = (d[k] * lean).sum(1)
    lean[c <= 0], c = [0, 0, 1], np.where(c <= 0, d[k, 2], c)
    light[k] *= BLACK ** (1 / np.maximum(d[k, 2], 0.05))
    out = c > np.sqrt(1 - 1 / INDEX**2)
    d[k] -= 2 * c[:, None] * lean
    d[k, 2] = -abs(d[k, 2])
    light[k[~out]] *= BLACK ** (1 / np.maximum(-d[k[~out], 2], 0.05))
    return k[out]


def back(rng, d, light, k):  # those that come to the white go back any way
    if MIRROR:
        d[k, 2], light[k] = -d[k, 2], light[k] * WHITE
        return
    c, f = np.sqrt(rng.random(len(k))), 2 * np.pi * rng.random(len(k))
    d[k] = np.c_[c * np.cos(f), c * np.sin(f), np.sqrt(1 - c * c)]
    light[k] *= WHITE


def glow(a):  # how much of the light gets out, in every twelfth of the way between the lit edges
    thick, wide = a
    rng = np.random.default_rng(1)
    s, f = np.sqrt(rng.random(RAYS)), 2 * np.pi * rng.random(RAYS)
    d = np.c_[np.sqrt(1 - s * s), s * np.cos(f), s * np.sin(f)]
    z = rng.uniform(-WINDOW / 2, WINDOW / 2, RAYS) + thick / 2 + GAP * d[:, 2] / d[:, 0]
    light = 0.95 * ((z > 0) & (z < thick))
    d[:, 1:] /= INDEX
    d[:, 0] = np.sqrt(1 - d[:, 1] ** 2 - d[:, 2] ** 2)
    x, out = np.zeros(RAYS), np.zeros(12)
    leave = lambda k, share: np.add.at(out, np.minimum((x[k] / wide * 12).astype(int), 11), light[k] * share)
    k = np.flatnonzero(light)
    while len(k):
        up, ahead = d[k, 2] > 0, d[k, 0] > 0
        to_face = np.where(up, thick - z[k], z[k]) / np.maximum(abs(d[k, 2]), 1e-9)
        to_edge = np.where(ahead, wide - x[k], x[k]) / np.maximum(abs(d[k, 0]), 1e-9)
        go = np.minimum(to_face, to_edge)
        x[k] = np.clip(x[k] + d[k, 0] * go, 0, wide)
        z[k] = np.clip(z[k] + d[k, 2] * go, 0, thick)
        light[k] *= np.exp(-LOSS * go)
        edge = k[to_edge < to_face]
        light[edge] *= EDGE
        d[edge, 0] *= -1
        plain = to_edge >= to_face
        gone = face(rng, d, light, k[plain & up])
        leave(gone, 0.95)
        light[gone] = 0
        back(rng, d, light, k[plain & ~up])
        k = k[light[k] > 0.003]
    return (out + out[::-1]) / 2 / RAYS


if __name__ == "__main__":
    jobs = [(t, w) for w in WIDE.values() for t in ALSO]
    with Pool() as pool:
        got = dict(zip(jobs, pool.map(glow, jobs)))
    for name, w in WIDE.items():
        for t in ALSO:
            g = got[t, w]
            print(f"{name}, {1e3 * t:.0f} mm: {100 * g.sum():.0f} % of the light gets out, the darkest place has {100 * g.min() / g.max():.0f} % of the brightest")
    whole, leg = MANY, sum(list(PANELS.values())[3:6])
    print(f"{whole} panels with {METRES:.0f} m of strip, three rolls of 5 m")
    for name, (many, ohm, volts) in STRIPS.items():
        row, rows = plates.light(volts, lens.DROP, ohm=ohm)[0], many / 3
        print(
            f"    {name}, at {volts} V {1e3 * row:.1f} mA a row: a panel {2 * SIZE[1] * rows * row:.2f} A, a leg of {leg} "
            f"panels {leg * 2 * SIZE[1] * rows * row:.1f} A, the whole suit {METRES * rows * row:.1f} A"
        )

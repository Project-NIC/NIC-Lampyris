"""A plate pressed of layers: what a thin layer that bends the light less does under the black, and what may stand in the
place of the white.

python3 pressed.py
    some thirty seconds, needs numpy; the plate, its sensors and the gun's four flashes are those of pane.py

Polycarbonate bends the light more than acrylic, so where the two meet, light that runs along the plate is turned back
before it comes to the black; what comes more steeply goes through. A calculation, nothing is measured.
"""

from multiprocessing import Pool

import numpy as np
import pane
from plate import BLACK, MATT, WHITE

PMMA, PC, NONE = 1.49, 1.585, 9.0  # how much they bend the light; NONE: no layer, the paint lies right on the plastic
MIRROR = 0.98  # what the best mirror of many layers sends back, a guess


def made(inside, under_black, under_white, behind):  # pane.py with this plate: what it is of, the two layers, the back
    def face(rng, d, light, k):  # as face() of plate.py, but what runs along the plate does not come to the black
        lean = np.c_[MATT * rng.standard_normal((len(k), 2)), np.ones(len(k))]
        lean /= np.linalg.norm(lean, axis=1)[:, None]
        c = (d[k] * lean).sum(1)
        lean[c <= 0], c = [0, 0, 1], np.where(c <= 0, d[k, 2], c)
        slant = inside * np.sqrt(np.maximum(1 - c * c, 0))
        kept, out = slant > under_black, slant < 1
        light[k[~kept]] *= BLACK ** (1 / np.maximum(d[k[~kept], 2], 0.05))
        d[k] -= 2 * c[:, None] * lean
        d[k, 2] = -abs(d[k, 2])
        again = k[~kept & ~out]
        light[again] *= BLACK ** (1 / np.maximum(-d[again, 2], 0.05))
        return k[out]

    def back(rng, d, light, k):
        kept = inside * np.hypot(d[k, 0], d[k, 1]) > under_white
        m = k[~kept]
        if behind == "white":  # any way, but no more slantwise than the layer lets in
            s, f = min(1, under_white / inside) * np.sqrt(rng.random(len(m))), 2 * np.pi * rng.random(len(m))
            d[m], light[m] = np.c_[s * np.cos(f), s * np.sin(f), -np.sqrt(1 - s * s)], light[m] * WHITE
        else:
            light[m] *= MIRROR if behind == "mirror" else 0
        d[k, 2] = abs(d[k, 2])

    pane.INDEX, pane.out_of, pane.back = inside, face, back


def told(name, *plate):
    made(*plate)
    straight, by, place = pane.reaches((pane.THICK, pane.DEEP, True, pane.FLAT))
    X, Y = ((np.arange(n) + 0.5) / n * m - m / 2 for n, m in zip(pane.GRID, (pane.LONG, pane.WIDE)))
    r = np.hypot(X[:, None] - pane.spot()[0], Y - pane.spot()[1])
    rings = np.array([0, 0.01, 0.02, 0.03, 0.05, 0.07, 0.09, 0.12, r.max() + 1e-6])
    pane.FAR = (rings[1:] + rings[:-1]) / 2
    law = [place[(r >= a) & (r < b)].mean() for a, b in zip(rings, rings[1:])]
    pane.WAYS = {"matt": (law, pane.lobe(True, straight), by)}
    with Pool() as pool:
        got = pool.map(pane.shots, [(q, k, 13, 0) for q in ("aim", "hang") for k in range(1, 13)], chunksize=1)
    on, off = pane.picks(got, "matt", "four times, weaker and weaker")
    whole = pane.tell(sum(on.values(), []))
    print(f"{name}: {whole}; 15 to 35 cm beside counts {100 * np.mean(off):.0f}", flush=True)


if __name__ == "__main__":
    print("of 100 shots right, another part, nothing:")
    told("acrylic, the black and the white right on it", PMMA, NONE, NONE, "white")
    told("polycarbonate, acrylic under the black, the white right on it", PC, PMMA, NONE, "white")
    told("polycarbonate with acrylic on both sides, white", PC, PMMA, PMMA, "white")
    told("the same with nothing white behind", PC, PMMA, PMMA, "nothing")
    told("acrylic, a mirror of many layers in place of the white", PMMA, NONE, NONE, "mirror")

"""Another pair of lenses for the gun: where the small one belongs, how wide the dot is, how many shots are right.

python3 pairs.py
    half a minute, needs numpy: some pairs, in a gun that shines and in one that reads
python3 pairs.py 40 120 20 70
    a pair of one's own, mm: the front lens across and its focal length, then the small one behind it

The LED, or the photodiode, is in the focus of the front lens. The small one is tried at five places and the best of
them is told. The gun that shines does so once, at a suit with nine sensors on every piece (sensors.py); the one that
reads looks at a suit that shines (lens.py). A calculation, nothing is measured.
"""

import math
import sys
from multiprocessing import Pool

import lens
import numpy as np
import sensors
from tube import RIM, cone

OURS = lens.TUBE[:4]
PAIRS = (OURS, (30, 100, 15, 50), (38, 100, 18, 60), (40, 120, 20, 70), (40, 150, 20, 100), (50, 150, 25, 100))
PLACES = (0.5, 0.57, 0.63, 0.7, 0.78)  # of the way from the LED to the front lens
LED = 2.0  # mm, how wide the LED looks


def ring(D, F, d, z):  # the ring of the front lens that the small one leaves free, mm: from, to
    return d / 2 * F / z, D / 2 - RIM


BARE = ring(*OURS[:3], lens.TUBE[4])


def setting(pair, z):  # what sensors.py wants to know of a pair, or None when hardly a ring is left
    D, F, d, f = pair
    a, b = ring(D, F, d, z)
    if a > 0.93 * b:
        return None
    weak, wide = cone(D, F, d, f, z, LED)
    return (F, a, b, 8.5 * d / 16.5, weak), wide, 3 * (b * b - a * a) / (BARE[1] ** 2 - BARE[0] ** 2)


def shine(a):
    key, (par, wide, more), pose, seed = a
    sensors.PAR, sensors.WIDE = par, wide
    return key, sensors.run((None, LED, more, pose, seed, 40, 0.0))[1]


def tell(pairs, pool):
    ways = {(q, s): setting(q, s * q[1]) for q in pairs for s in PLACES}
    jobs = [(k, v, pose, n) for k, v in ways.items() if v for pose in ("aim", "hang") for n in (1, 2)]
    got = {}
    for key, out in pool.map(shine, jobs, chunksize=2):
        got.setdefault(key, []).append(out)
    for q in pairs:
        tried = {s: 100 * np.mean(got[q, s], 0) for s in PLACES if (q, s) in got}
        if not tried:
            print(f"{q}: the small lens leaves no ring of the front one free")
            continue
        s = max(tried, key=lambda s: tried[s][:, 1].mean() - tried[s][:, 0].mean() / 2)
        (F, _, b, _, weak), wide, more = ways[q, s]
        o, dots = tried[s], ", ".join(f"{0.2 * b + 100 * LED * d / F:.0f}" for d in (1, 5, 10, 20))
        looks = [((*q, s * F), pose, n, 25) for pose in ("aim", "hang") for n in (1, 2, 3, 4)]
        r = np.mean([v for _, v in pool.map(read, looks)], 0)
        print(
            f"front {q[0]:g} mm / {F:g} mm, small {q[2]:g} / {q[3]:g}: the small one {s * F:.0f} mm from the LED, "
            f"{F - s * F:.0f} from the front one; the dot at 1, 5, 10, 20 m {dots} cm, {more / 3:.1f} times our light; "
            f"the cone {wide:.1f} degrees, {100 * weak:.1f} %; of 100 shots right, another part and nothing: it shines "
            f"{o[:, 1].mean():.0f}, {o[:, 3].mean():.0f}, {o[:, 0].mean():.0f}; it reads "
            f"{r[0]:.0f}, {r[1]:.0f}, {r[2]:.0f}"
        )


def read(a):  # a rifle with the tube that reads a suit that shines (lens.py)
    tube, pose, seed, shots = a
    lens.TUBE, lens.GUNS, lens.RANGE = tube, {"rifle": lens.GUNS["rifle"]}, sensors.RANGE
    got = lens.trial((pose, seed, False, shots))[1][:, 2]
    return tube, [100 * np.mean(got == k) for k in (1, 2, 0)]


if __name__ == "__main__":
    own = tuple(float(v) for v in sys.argv[1:5])
    with Pool() as pool:
        tell((own,) if own else PAIRS, pool)

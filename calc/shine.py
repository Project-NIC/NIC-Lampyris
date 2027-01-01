"""A suit of the plates of plate.py that shines, every plate brighter at its two lit edges than in its middle: how many
of 100 shots of the gun that reads find the right part. On the edges is one of the strips of plate.py.

python3 shine.py
    under a minute, needs numpy; the plates are those of pane.py, the gun and the least light those of variants.py
python3 shine.py 40 120 20 70 94
    the same with other lenses, mm: the front one across and its focal length, then the small one behind it, and how far
    that one is from the photodiode (pairs.py tells it)

The body has no hands and no feet. A calculation, nothing is measured.
"""

import inspect
import sys
from multiprocessing import Pool

import lens
import numpy as np
import pane
import plate
import plates
import variants as v

def light(many, ohm, volts):  # of a plate, in the light of an LED of the ready strip at 20 mA, as in variants.py
    return 2 * plate.SIZE[1] * many * plates.light(volts, lens.DROP, ohm=ohm)[0] / 0.020


def sources(out, strong, B, rng):  # points all over the plates, as strong as the plate glows there
    P, N, W, K = pane.suit(B)
    G = np.zeros(len(P))
    for k in range(K[-1] + 1):
        i = np.flatnonzero(K == k)
        n, at = N[i].mean(0), P[i] - P[i].mean(0)
        n /= np.linalg.norm(n)
        V = np.linalg.eigh(np.cov((N[i] - N[i].mean(0)).T))[1]
        along = V[:, 0] if abs(V[:, 0] @ n) < 0.5 else V[:, 1]  # where it is not bent
        c = at @ np.cross(along, n)
        g = np.interp((c - c.min()) / max(np.ptp(c), 1e-9), (np.arange(len(out)) + 0.5) / len(out), out)
        G[i] = strong * out.sum() * g / g.sum()
    return P, N, W, G, 0


def job(a):
    name, out, strong, *rest = a
    room = dict(vars(v), V={name: ("plate",)}, sources=lambda spec, B, rng: sources(out, strong, B, rng))
    exec(inspect.getsource(v.trial), room)
    return room["trial"]((name, *rest))


if __name__ == "__main__":
    lens.TUBE = tuple(float(v) for v in sys.argv[1:6]) or lens.TUBE
    glow = plate.glow((plate.THICK, 0.12))
    ways = {name: (glow, light(*strip)) for name, strip in plate.STRIPS.items()}
    jobs = [(n, *g, q, s, b, 20) for n, g in ways.items() for b in (False, True) for q in ("aim", "hang") for s in range(1, 5)]
    with Pool() as pool:
        got = pool.map(job, jobs, chunksize=1)
    for n in ways:
        on, off = (np.concatenate([r[2] for r in got if r[0] == n and r[1] == b]) for b in (False, True))
        share = lambda x: tuple(round(100 * np.mean(x == j)) for j in (1, 2, 0))
        far = off[off[:, 1] >= 0.15][:, 2]
        print(f"{n}: of 100 shots right, another part, nothing {share(on[:, 2])}; read 15 to 30 cm beside {100 * np.mean(far > 0):.0f}")
        print("    " + "; ".join(f"{d} m {share(on[on[:, 0] == d][:, 2])}" for d in v.RANGE))

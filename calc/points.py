"""A suit that shines by points: an LED in the place of every one of the 162 sensors, bare or under a wide lens, and
beside it the pieces that shine over their whole surface.

python3 points.py
    under a minute, needs numpy; the shots, the gun and the least light are those of variants.py

The body has no hands and no feet, so 126 of the points are in it. A calculation, nothing is measured.
"""

import inspect
from multiprocessing import Pool

import howmany
import numpy as np
import sensors
import variants as v

# how strongly it shines by the angle, a bare LED being cos; a lens with the light that there is, 93 % of it passing
LAWS = {
    "bare": lambda c: c,
    "a lens that shines 180 degrees alike": lambda c: 0.93 / 2 * (c > 0),
}
WAYS = {
    "162 points, bare": ("points", "bare"),
    "162 points under a lens that shines 180 degrees alike": ("points", "a lens that shines 180 degrees alike"),
    "the pieces shine over their whole surface": (("strip", (6, 5, 8, 7, 14, 6), 0.04, v.OWN), "bare"),
}
SHOT = inspect.getsource(v.trial).replace("c / L**2 * seen", "LAW(c) / L**2 * seen").replace("def trial", "def shot")


def lights(spec, B, rng):
    sensors.EACH = howmany.NINE
    P, N, W = sensors.suit(B, None, rng, dead=v.p.DEAD)
    return P, N, W, np.full(len(P), float(v.OWN)), 0


def job(a):
    name, *rest = a
    spec, law = WAYS[name]
    room = dict(vars(v), LAW=LAWS[law], V={name: spec}, sources=lights if spec == "points" else v.sources)
    exec(SHOT, room)
    return room["shot"]((name, *rest))


if __name__ == "__main__":
    jobs = [(n, q, s, b, 40) for n in WAYS for b in (False, True) for q in ("aim", "hang") for s in range(1, 5)]
    with Pool() as pool:
        got = pool.map(job, jobs, chunksize=1)
    for n in WAYS:
        on = np.concatenate([r[2] for r in got if r[0] == n and not r[1]])
        off = np.concatenate([r[2] for r in got if r[0] == n and r[1]])
        far = off[off[:, 1] >= 0.15][:, 2]
        share = lambda x: tuple(round(100 * np.mean(x == j)) for j in (1, 2, 0))
        print(f"{n}: of 100 shots right, another part, nothing {share(on[:, 2])}; read 15 to 30 cm beside {100 * np.mean(far > 0):.0f}")
        print("    " + "; ".join(f"{d} m {share(on[on[:, 0] == d][:, 2])}" for d in v.RANGE))

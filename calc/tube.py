"""Two whole lenses in a tube: a dot in the middle and a weak wide cone round it.

python3 tube.py
    some ten seconds, needs numpy

In front a lens of 34.5 mm with a focal length of 106 mm, behind it one of 16.5 mm and 65 mm; the
LED is in the focus of the front one. The light that passes beside the small lens makes the dot,
what goes through it the cone. Both have a rim of 1.25 mm that is no lens (a guess). A calculation,
nothing is measured.
"""

import numpy as np

RIM = 1.25
EDGES = np.array([0, 0.25, 0.6, 1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 8])  # degrees
rng = np.random.default_rng(3)
n = 300000
u = np.sqrt(rng.random(n))
a = 2 * np.pi * rng.random(n)
v = np.sqrt(rng.random(n))
b = 2 * np.pi * rng.random(n)


# brightness by the angle: D, F the front lens; d, f the small one; z from the LED to it; src the LED
def prof(D, F, d, f, z, src):
    R = D / 2 - RIM
    tm = (R + src / 2) / F * 1.05
    X = np.c_[u * np.cos(a), u * np.sin(a)] * src / 2
    T = np.c_[v * np.cos(b), v * np.sin(b)] * tm
    x = X + T * z
    r = np.hypot(*x.T)
    s = r < d / 2 - RIM
    rim = (~s) & (r < d / 2)
    T1 = np.where(s[:, None], T - x / f, T)
    x = x + T1 * (F - z)
    ok = (np.hypot(*x.T) < R) & ~rim
    T2 = T1 - x / F
    th = np.degrees(np.hypot(*T2.T))
    w = tm**2
    return np.histogram(th[ok], EDGES)[0] / np.diff(EDGES**2) * w * 1e3 / n * src**2 / 4


def cone(D, F, d, f, z, src):  # what goes through both: how bright it is against the dot, and how wide, degrees
    wide = np.degrees((d / 2 - RIM) * z / (f * F))
    h = prof(D, F, d, f, z, src)
    return float(np.mean([v for v, e in zip(h[3:], EDGES[4:]) if e <= max(wide, 1.6)]) / h[0]), float(wide)


if __name__ == "__main__":
    print(
        "from the LED to the small lens, mm: brightness in % of the dot at "
        "0.6-1, 1-1.5, 1.5-2, 2-2.5, 2.5-3, 3-3.5, 3.5-4, 4-5 degrees"
    )
    for z in (60, 64, 67, 70, 74):
        h = prof(34.5, 106, 16.5, 65, z, 2)
        print(z, " ".join("%4.1f" % x for x in h[2:10] / h[0] * 100))

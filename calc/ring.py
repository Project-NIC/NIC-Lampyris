"""The nine sensors of a forearm: three round and three along, in line or every three turned against the last.

python3 ring.py
    some ten seconds, needs numpy; the light is that of the tube with two lenses in sensors.py

A calculation, nothing is measured. The piece is whole all round but in the last table, where it has a gap of 60
degrees on its inner side.
"""

import os

os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from howmany import REACH
from multiprocessing import Pool
from sensors import PAR, WIDE

R, LENGTH, SOURCE, FAR = 0.045, 0.26, 2, 50  # m, the forearm; mm, the LED; m, how far the gun reaches
LAYOUTS = {  # sensors along, sensors round, how much of their spacing every row is turned
    "nine in line": (3, 3, 0),
    "nine, every three turned by 40 degrees": (3, 3, 1 / 3),
    "twelve turned, four round": (3, 4, 1 / 2),
    "fifteen turned, five round": (3, 5, 1 / 2),
    "eighteen turned, six round": (3, 6, 1 / 2),
}
AT = (1, 2, 5, 10, 20)
# W/sr of SFH 4725AS A01 at 1 A at the least (its sheet, version 1.2, page 2); how much the lens passes, a guess; W/m2
# that TSDP34156 needs at the most (82667 Rev. 1.8)
LED, PASSES, NEEDS = 0.56, 0.85, 0.15e-3
GAP = np.radians(60)
SEES = {  # the reach every 10 degrees
    "bare": REACH,
    "a plate of our own lenses": [0.72, 0.70, 0.66, 0.57, 0.46, 0.36, 0.19, 0.12, 0.05, 0],  # caps.py, beyond 60 a guess
    "a ready lens that sees 180 degrees alike": [0.46] * 10,  # the light that there is, howmany.py
    "the same, a fifth of the light through its tube": [0.46 * 0.2**0.5] * 10,  # a guess
}
GOLD = np.arange(48) * 2.39996


def disc(a, b, n):  # points spread over a ring of a lens, m
    q = np.sqrt(a**2 + (b**2 - a**2) * (np.arange(n) + 0.5) / n) / 1000
    return np.c_[q * np.cos(GOLD[:n]), q * np.sin(GOLD[:n])]


RING, MIDDLE = disc(PAR[1], PAR[2], 48), disc(0, PAR[3], 24)
step = lambda x, w: 1 / (1 + np.exp(np.clip(x / w, -50, 50)))


def place(along, round_, turn, gap=0):
    a = 2 * np.pi * (np.arange(round_)[None] + turn * np.arange(along)[:, None]).ravel() / round_
    if gap and turn:  # spread evenly over what is covered, the outermost at the gap
        a = np.linspace(gap / 2, 2 * np.pi - gap / 2, along * round_).reshape(round_, along).T.ravel()
    elif gap:
        a = np.tile(gap / 2 + (np.arange(round_) + 0.5) / round_ * (2 * np.pi - gap), along)
    z = np.repeat((np.arange(along) + 0.5) / along * LENGTH, round_)
    n = np.c_[np.cos(a), np.sin(a)]
    return R * n, z, n


def tube(off, d):  # the dot and the weak cone of the two lenses, as in sensors.py
    dot = np.linalg.norm((off[:, None] - RING) / d, axis=2) - SOURCE / 2 / PAR[0]
    cone = np.linalg.norm((off[:, None] - MIDDLE) / d, axis=2) - np.radians(WIDE)
    haze = 0.05 * (0.01 / 0.17) ** 2 * np.exp(-((np.linalg.norm(off, axis=1) / d) ** 2) / 2 / 0.17**2)
    return step(dot, np.radians(0.07)).mean(1) + PAR[4] * step(cone, np.radians(0.3)).mean(1) + haze


palm = lambda off, d: 1.0 * (np.linalg.norm(off, axis=1) < 0.05)  # 10 cm at any distance


def lost(a):
    layout, light, d, sees, gap, far = a
    p, z, n = place(*LAYOUTS[layout], gap)
    see = lambda c: np.interp(np.degrees(np.arccos(np.clip(c, 0, 1))), range(0, 91, 10), SEES[sees]) ** 2 * (c > 0)
    rng, out = np.random.default_rng(3), []
    for side in np.radians(np.arange(0, 360, 7.5)):
        to, across, miss = np.array([np.cos(side), np.sin(side)]), np.array([-np.sin(side), np.cos(side)]), 0
        for _ in range(120):
            off = np.c_[p @ across - rng.uniform(-R, R), z - rng.uniform(0, LENGTH)]
            miss += not (far**2 * light(off, d) / (d - p @ to) ** 2 * see(n @ to) >= 1).any()
        out.append(miss / 1.2)
    return np.mean(out), max(out)


if __name__ == "__main__":
    for name, (along, round_, turn) in LAYOUTS.items():
        worst = 180 / round_ / {0: 1, 1 / 3: 3, 1 / 2: 2}[turn]
        left = 100 * np.interp(worst, range(0, 91, 10), REACH)
        print(f"{name}: the nearest is {worst:.0f} degrees aside at the most, {left:.0f} % of the reach")
    print(f"of 100 shots of a gun of {FAR} m so many are lost, all round and from the worst side:")
    line = lambda got: "; ".join(f"{d} m {m:.0f} ({w:.0f})" for d, (m, w) in zip(AT, got))
    for light, said in ((tube, "the tube with two lenses"), (palm, "a spot of 10 cm at any distance")):
        for name in LAYOUTS:
            jobs = [(name, light, d, "bare", 0, FAR) for d in AT]
            if light is tube:
                with Pool() as pool:
                    got = pool.map(lost, jobs)
            else:
                got = [lost(j) for j in jobs]
            print(f"    {said}, {name}: " + line(got))
    ring = np.pi * (PAR[2] ** 2 - PAR[1] ** 2)  # mm2, the ring of the front lens that makes the dot
    most = np.sqrt(LED / (np.pi * SOURCE**2 / 4) * ring * PASSES / 2 / NEEDS)  # its light is on for half of a period
    print(f"at 1 A the LED reaches a bare sensor from {most:.0f} m; {2 * FAR} m want {1000 * (2 * FAR / most) ** 2:.0f} mA")
    print("the tube with two lenses, a gap on the inner side of the piece, the same little lens on every sensor:")
    for far, layouts in ((FAR, list(LAYOUTS)[:2]), (2 * FAR, list(LAYOUTS)[1:2])):
        for sees in SEES:
            for name in layouts:
                with Pool() as pool:
                    got = pool.map(lost, [(name, tube, d, sees, GAP, far) for d in AT])
                print(f"    a gun of {far} m, {sees}, {name}: " + line(got))

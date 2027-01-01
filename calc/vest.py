"""The gun shines, any hit counts: twelve sensors on a vest and four on a headband.

python3 vest.py
    some seconds, needs numpy; the body is that of plates.py, the light that of tube.py

A calculation, nothing is measured.
"""

import os

os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
import plates as p
from multiprocessing import Pool

RANGE = (1, 2, 3, 5, 10, 15, 20)
# focal length, the ring of the front lens that makes the dot, the middle that makes the wide cone,
# mm; how bright that cone is, its half angle; the LED, mm
LENS = (106, 12.4, 16, 8.5, 0.041, 3.6, 3)
LAYOUT = (2, 6, 4)  # rows and columns on the vest, on the headband


def suit(rows, cols, head):
    P, N = [], []
    t = np.linspace(0, 2 * np.pi, 2001)
    x, y = 0.17 * np.cos(t), 0.11 * np.sin(t)
    arc = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]
    for i in range(rows):
        z = 0.90 + 0.58 * (i + 0.5) / rows
        for j in range(cols):
            a = np.interp((j + 0.5 * (i % 2) + 0.5) / cols * arc[-1] % arc[-1], arc, t)
            P.append((0.17 * np.cos(a), 0.11 * np.sin(a), z))
            N.append((np.cos(a) / 0.17, np.sin(a) / 0.11, 0))
    for j in range(head):
        a = 2 * np.pi * (j + 0.5) / head + np.pi / 4
        d = np.array([np.cos(a), np.sin(a), 0.15])
        d /= np.linalg.norm(d)
        P.append(np.array([0, 0, 1.70]) + d * np.array([0.12, 0.135, 0.14]))
        N.append(d / np.array([0.12, 0.135, 0.14]))
    P, N = np.array(P), np.array(N)
    return P, N / np.linalg.norm(N, axis=1)[:, None]


step = lambda x, w: 1 / (1 + np.exp(np.clip(x / w, -50, 50)))


def run(a):
    mar, pose, seed, shots = a
    F, ri, ro, rc, wa, ws, led = LENS
    rng = np.random.default_rng(seed)
    B = p.body(pose)
    P, N = suit(*LAYOUT)
    al = led / 2 / F
    k0 = 400 * mar
    f = np.arange(48) * 2.39996
    q = np.sqrt(ri**2 + (ro**2 - ri**2) * (np.arange(48) + 0.5) / 48) / 1000
    ring = np.c_[q * np.cos(f), q * np.sin(f)]
    q = rc / 1000 * np.sqrt((np.arange(24) + 0.5) / 24)
    cen = np.c_[q * np.cos(f[:24]), q * np.sin(f[:24])]
    out = np.zeros(
        (len(RANGE), 4)
    )  # vest or head aimed at: shots, hits; an arm or a leg: hits; beside the body: hits
    for i, d in enumerate(RANGE):
        n = [0, 0, 0]
        h = [0, 0, 0]
        while min(n) < shots:
            z = rng.uniform(0, 6.283)
            O = np.array([d * np.cos(z), d * np.sin(z), 1.35])
            D = (
                np.array([rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6), rng.uniform(0.0, 2.1)])
                - O
            )
            D /= np.linalg.norm(D)
            t = np.array([p.hit(o, O[None], D[None])[0] for o in B])
            V = P - O
            ax = V @ D
            R = V - ax[:, None] * D
            if np.isfinite(t.min()):
                g = 0 if B[t.argmin()]["n"] >= 4 else 1
            else:
                # how far the line passes from the body itself
                s = np.linspace(0.3, d + 1, 160)[:, None]
                X = O + s * D
                m = 9
                m = min(
                    m,
                    (
                        np.hypot(
                            np.maximum(np.abs(X[:, 0]) - 0.17, 0),
                            np.maximum(np.abs(X[:, 1]) - 0.11, 0),
                        )
                        + np.maximum(np.maximum(0.9 - X[:, 2], X[:, 2] - 1.48), 0)
                    ).min(),
                    (np.linalg.norm(X - [0, 0, 1.7], axis=1) - 0.13).min(),
                )
                for o in B:
                    if o["n"] < 4:
                        u = o["q"] - o["p"]
                        k = np.clip((X - o["p"]) @ u / (u @ u), 0, 1)[:, None]
                        m = min(m, (np.linalg.norm(X - o["p"] - k * u, axis=1) - o["r"]).min())
                if not 0.15 < m < 0.35:
                    continue
                g = 2
            if n[g] >= shots:
                continue
            n[g] += 1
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
            I = step(
                np.linalg.norm((xy[:, None] - ring[None]) / ax[:, None, None], axis=2) - al,
                np.radians(0.07),
            ).mean(1)
            if wa:
                I = I + wa * step(
                    np.linalg.norm((xy[:, None] - cen[None]) / ax[:, None, None], axis=2)
                    - np.radians(ws),
                    np.radians(0.3),
                ).mean(1)
            h[g] += bool((k0 * I / ax**2 * np.clip(c, 0, None) ** 2 * seen >= 1).any())
        out[i, :3] = np.array(h) / n
    return out


if __name__ == "__main__":
    J = [(3, po, q, 40) for po in ("aim", "hang") for q in (1, 2, 3)]
    with Pool() as po:
        o = 100 * np.mean(po.map(run, J), 0)
    print("of 100 shots aimed at the body or the head, at an arm or a leg, 15 to 35 cm beside:")
    for d, r in zip(RANGE, o):
        print("%2d m: %.0f, %.0f, %.0f" % (d, *r[:3]))

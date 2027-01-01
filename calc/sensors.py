"""The gun shines through the two lenses of tube.py, sensors on the suit see it: which part is hit?

python3 sensors.py
    some seconds, needs numpy; the body is that of plates.py

A calculation, nothing is measured. Nine sensors are on every piece of the armour, three by three;
the body has no hands and no feet, so those on them are not in it. One sensor in twenty is dead.
Two ways to tell the part: the gun shines four times over, each time four times weaker, and the
part that still sees the weakest counts; or it shines once and the part counts of which the most
sensors see it. windows.py counts by the second one at a player who runs.
"""

import os

os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
import plates as p
from multiprocessing import Pool

RANGE = (1, 2, 3, 5, 10, 20)
# the tube: focal length, the ring of the front lens that makes the dot, the middle that makes the
# wide cone, all mm; how bright the wide cone is against the dot, and its half angle
PAR = (106, 12.7, 16, 8.5, 0.026)
WIDE = 3.5
SIGHT = lambda c: np.clip(c, 0, None) ** 2  # what a sensor makes of light at an angle, c its cosine; howmany.py
# rows along and sensors round: an upper arm, a forearm, a thigh, a shin, the trunk with the chest and the
# back; on the helmet with the neck one on top and two rings, in which the face stays open
EACH = {0: (3, 3), 1: (3, 3), 2: (3, 3), 3: (3, 3), 4: (4, 9), 5: (6, 15)}


def suit(B, g, rng, joint=0.04, dead=0.05):  # a sensor for every g metres, or None: nine on every piece
    P, N, W = [], [], []

    def add(x, n, w):
        if rng.random() > dead:
            P.append(x)
            N.append(n / np.linalg.norm(n))
            W.append(w)

    J = lambda: rng.uniform(-0.015, 0.015)
    for o in B:
        if o["n"] < 4:
            u = o["q"] - o["p"]
            L = np.linalg.norm(u)
            u = u / L
            r = o["r"]
            e = np.cross(u, [1.0, 0, 0] if abs(u[0]) < 0.9 else [0, 1.0, 0])
            e /= np.linalg.norm(e)
            f = np.cross(u, e)
            H = L - 2 * joint
            k, m = EACH[o["n"]] if g is None else (max(1, round(H / g)), max(3, round(2 * np.pi * r / g)))
            g0 = rng.uniform(0, 6.28)
            for i in range(k):
                for j in range(m):
                    a = g0 + 2 * np.pi * (j + (i % 2) / 2) / m + J() / r
                    n = np.cos(a) * e + np.sin(a) * f
                    add(o["p"] + u * (joint + (i + 0.5) / k * H + J()) + n * r, n, o["part"])
        elif o["n"] == 4:
            t = np.linspace(0, 2 * np.pi, 2001)
            x, y = o["a"] * np.cos(t), o["b"] * np.sin(t)
            arc = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]
            C = arc[-1]
            H = o["z1"] - o["z0"] - 0.06
            k, m = EACH[4] if g is None else (round(H / g), round(C / g))
            for i in range(k):
                for j in range(m):
                    a = np.interp(((j + 0.25 + (i % 2) / 2) / m * C + J()) % C, arc, t)
                    add(
                        np.array(
                            [
                                o["a"] * np.cos(a),
                                o["b"] * np.sin(a),
                                o["z0"] + 0.03 + (i + 0.5) / k * H + J(),
                            ]
                        ),
                        np.array([np.cos(a) / o["a"], np.sin(a) / o["b"], 0]),
                        "chest" if np.sin(a) >= 0 else "back",
                    )
        else:
            k = 2 if g is None else max(1, round(0.2 / g))
            add(o["c"] + np.array([0, 0, 1]) * o["r3"], np.array([0, 0, 1.0]), "helmet")
            for i in range(k):
                th = (i + 1) / k * 1.45
                m = EACH[5][i] if g is None else max(3, round(2 * np.pi * 0.128 * np.sin(th) / g))
                for j in range(m):
                    a = 2 * np.pi * (j + 0.5) / m
                    d = np.array([np.sin(th) * np.cos(a), np.sin(th) * np.sin(a), np.cos(th)])
                    if d[1] > 0.6 and d[2] < 0.35:
                        continue
                    add(o["c"] + d * o["r3"], d / o["r3"], "helmet")
    return np.array(P), np.array(N), np.array(W)


def run(a):
    g, src, mar, pose, seed, shots, *runs = a
    away = runs[0] if runs else None  # m, how far to a side he gets at the most before the one flash
    ri = PAR[1] / 1000
    al = src / 2 / PAR[0]
    wa = PAR[4]
    rng = np.random.default_rng(seed)
    B = p.body(pose)
    P, N, W = suit(B, g, rng)
    k0 = 20 * 20 * mar  # at 20 m the middle of the beam is mar times the threshold
    f = np.arange(48) * 2.39996
    q = np.sqrt(ri**2 + ((PAR[2] / 1000) ** 2 - ri**2) * (np.arange(48) + 0.5) / 48)
    ring = np.c_[q * np.cos(f), q * np.sin(f)]
    q = PAR[3] / 1000 * np.sqrt((np.arange(24) + 0.5) / 24)
    cen = np.c_[q * np.cos(f[:24]), q * np.sin(f[:24])]
    out = np.zeros((len(RANGE), 5))
    near = np.zeros((len(RANGE), 2))
    for i, d in enumerate(RANGE):
        n = 0
        nb = 0
        while n < shots or nb < shots:
            z = rng.uniform(0, 6.283)
            O = np.array([d * np.cos(z), d * np.sin(z), 1.35])
            D = (
                np.array([rng.uniform(-0.45, 0.45), rng.uniform(-0.2, 0.5), rng.uniform(0.1, 1.84)])
                - O
            )
            D /= np.linalg.norm(D)
            t = np.array([p.hit(o, O[None], D[None])[0] for o in B])
            on = np.isfinite(t.min())
            V = P - O
            ax = V @ D
            R = V - ax[:, None] * D
            if on:
                if n >= shots:
                    continue
                o = B[t.argmin()]
                X = O + D * t.min()
                part = o["part"] or ("chest" if X[1] >= 0 else "back")
                if part == "helmet":
                    e = (X - o["c"]) / o["r3"]
                    if (e[1] > 0.6 and e[2] < 0.35) or e[2] < -0.2:
                        continue
                n += 1
            else:
                r = np.linalg.norm(R, axis=1).min()
                if nb >= shots or not 0.15 < r < 0.35:
                    continue
                nb += 1
            L = np.linalg.norm(V, axis=1)
            w = V / L[:, None]
            c = -(w * N).sum(1)
            seen = c > 0.05
            for b in B:
                seen &= ~(p.hit(b, np.broadcast_to(O, w.shape), w) < L - 0.012)
            e1 = np.cross(D, [0, 0, 1.0])
            e1 /= np.linalg.norm(e1)
            e2 = np.cross(D, e1)
            off = 0 if away is None else rng.uniform(-away, away)
            xy = np.c_[R @ e1 + off, R @ e2]
            r_ = np.linalg.norm(xy, axis=1)
            step = lambda x, w: 1 / (1 + np.exp(np.clip(x / w, -50, 50)))
            an = np.linalg.norm((xy[:, None] - ring[None]) / ax[:, None, None], axis=2)
            I = step(an - al, np.radians(0.07)).mean(1)
            ac = np.linalg.norm(
                xy[:, None] / ax[:, None, None] - (cen[None] / ax[:, None, None]), axis=2
            )
            I = I + wa * step(ac - np.radians(WIDE), np.radians(0.3)).mean(1)
            I = I + 0.05 * (0.01 / 0.17) ** 2 * np.exp(-((r_ / ax) ** 2) / 2 / 0.17**2)
            E = k0 * I / ax**2 * SIGHT(c) * seen
            got = set(W[E >= 1])
            if on and away is not None:
                most, k = np.unique(W[E >= 1], return_counts=True)
                pick = rng.choice(most[k == k.max()]) if len(k) else None
                out[i, 0 if not got else 1 if pick == part else 3] += 1
            elif on:
                # the part that still sees the weakest light counts
                last = got
                for f_ in (4, 16, 64, 256):
                    g2 = set(W[E >= f_])
                    if g2:
                        last = g2
                pick = sorted(last)[0] if last else None
                out[i, 0 if not got else 1 if pick == part else 3] += 1
                out[i, 2] += len(got) > 1
            else:
                near[i, 0] += bool(got)
    return a, out / shots, near[:, 0] / shots, len(P)


if __name__ == "__main__":
    J = [(None, 2, 3, po, q, 60, *w) for w in ((), (0.0,)) for po in ("aim", "hang") for q in range(1, 17)]
    with Pool() as po:
        S = po.map(run, J, chunksize=1)
    for S, how in ((S[: len(J) // 2], "four times over"), (S[len(J) // 2 :], "once")):
        o = 100 * np.mean([r[1] for r in S], 0)
        b = 100 * np.mean([r[2] for r in S], 0)
        print(
            "%.0f sensors, the gun shines %s; of 100 shots: right %.0f, another part %.0f, nothing %.0f"
            % (np.mean([r[3] for r in S]) / 0.95, how, *o.mean(0)[[1, 3, 0]])
        )
        for i, d in enumerate(RANGE):
            print(
                "%2d m: right %.0f, another %.0f, nothing %.0f; 15 to 35 cm beside counts %.0f"
                % (d, o[i, 1], o[i, 3], o[i, 0], b[i])
            )

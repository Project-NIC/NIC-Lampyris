"""One shot said several times over, once in every turn: is the player hit, and is it the right part of him?

python3 repeat.py
    some twenty seconds, needs numpy

The hand trembles. A runner is either followed by the gun, which turns a little too fast or too slowly, or the gun
stays where it was when the trigger was pulled. Where the gun shines, the part counts of which the sensors saw it the
most in all the turns together (sensors.py); where the suit shines, the part from which the most light came (lens.py,
a rifle). Of two codes both have to come, that is how the game counts; it is told at the end. A calculation, nothing is
measured.
"""

from collections import defaultdict
from multiprocessing import Pool

import lens
import numpy as np
import plates as p
import sensors as s

TURN, SPEED = 1 / 16, 3.0  # s; m/s, a run among partitions
TREMBLE, FOLLOW = 0.003, 0.3  # rad, of the hand; the share by which the following gun errs: both guesses
SAY = (1, 2, 4, 8)
HOW = ("he stands", "he runs and the gun follows him", "he runs and the gun stays")


def aim(rng, body, d):  # a gun d metres away pointed at the body: where it is, its way, the part in it
    while True:
        z = rng.uniform(0, 2 * np.pi)
        gun = np.array([d * np.cos(z), d * np.sin(z), 1.35])
        way = np.array([rng.uniform(-0.45, 0.45), rng.uniform(-0.2, 0.5), rng.uniform(0.1, 1.84)]) - gun
        way /= np.linalg.norm(way)
        t = np.array([p.hit(o, gun[None], way[None])[0] for o in body])
        if not np.isfinite(t.min()):
            continue
        o, at = body[t.argmin()], gun + way * t.min()
        part = o["part"] or ("chest" if at[1] >= 0 else "back")
        if part == "helmet":
            e = (at - o["c"]) / o["r3"]
            if (e[1] > 0.6 and e[2] < 0.35) or e[2] < -0.2:  # the open face
                continue
        side = np.cross(way, [0, 0, 1.0])
        side /= np.linalg.norm(side)
        return gun, way, side, np.cross(way, side), part


def visible(P, N, body, gun):  # how squarely every point looks at the gun, 0 when something is between
    V = P - gun
    L = np.linalg.norm(V, axis=1)
    w = V / L[:, None]
    c = -(w * N).sum(1)
    ok = c > 0.05
    for o in body:
        ok &= ~(p.hit(o, np.broadcast_to(gun, w.shape), w) < L - 0.012)
    return V, L, c * ok


def strays(rng, d, how):  # of every turn, m at the player: to a side and up
    t = rng.uniform(0, TURN) + np.arange(max(SAY)) * TURN
    run = (0.0, rng.normal(0, FOLLOW), rng.choice((-1, 1)))[HOW.index(how)] * SPEED * t
    return zip(run + rng.normal(0, TREMBLE * d, len(t)), rng.normal(0, TREMBLE * d, len(t)))


def told(rng, part, parts, add, d, how):  # after so many turns: hit at all, the right part
    total, out, came = np.zeros(len(parts)), [], []
    for n, (x, y) in enumerate(strays(rng, d, how), 1):
        one = add(x, y)
        total += one
        came.append(one.max() > 0)
        if n in SAY:
            out.append((total.max() > 0, total.max() > 0 and parts[total.argmax()] == part))
        if n == 2:
            both = all(came), all(came) and parts[total.argmax()] == part
    return [*out, both]


def gun_shines(a):
    how, pose, seed, shots = a
    rng, body = np.random.default_rng(seed), p.body(pose)
    P, N, W = s.suit(body, None, rng)
    parts, idx = np.unique(W, return_inverse=True)
    F, r0, r1, mid, weak = s.PAR
    f, step = np.arange(48) * 2.39996, lambda x, w: 1 / (1 + np.exp(np.clip(x / w, -50, 50)))
    q = np.sqrt(r0**2 + (r1**2 - r0**2) * (np.arange(48) + 0.5) / 48) / 1000
    ring = np.c_[q * np.cos(f), q * np.sin(f)]
    q = mid / 1000 * np.sqrt((np.arange(24) + 0.5) / 24)
    core, rows = np.c_[q * np.cos(f[:24]), q * np.sin(f[:24])], []
    for d in s.RANGE:
        for _ in range(shots):
            gun, way, e1, e2, part = aim(rng, body, d)
            V, _, c = visible(P, N, body, gun)
            ax = V @ way
            R = V - ax[:, None] * way

            def add(x, y):
                xy = np.c_[R @ e1 + x, R @ e2 + y]
                off = lambda lit: np.linalg.norm((xy[:, None] - lit[None]) / ax[:, None, None], axis=2)  # noqa: E731
                dot = step(off(ring) - 1 / F, np.radians(0.07)).mean(1)
                dot = dot + weak * step(off(core) - np.radians(s.WIDE), np.radians(0.3)).mean(1)
                light = 20 * 20 * 3 * dot / ax**2 * c**2  # at 20 m three times what a sensor needs
                return np.bincount(idx[light >= 1], minlength=len(parts))

            rows.append(told(rng, part, parts, add, d, how))
    return ("the gun shines", how), np.array(rows, float)


def suit_shines(a):
    how, pose, seed, shots = a
    rng, body = np.random.default_rng(seed), p.body(pose)
    sees, need = lens.through(lens.GUNS["rifle"])
    P, N, W, G, _ = p.strips(body, "line", lens.STRIPS, p.WIDE, rng)
    parts, idx = np.unique(W, return_inverse=True)
    far, rows = 0.6 + SPEED * TURN * (max(SAY) + 1) * (how == HOW[2]), []
    for d in s.RANGE:
        for _ in range(shots):
            gun, way, e1, e2, part = aim(rng, body, d)
            V = P - gun
            ax = V @ way
            k = np.where(np.linalg.norm(V - ax[:, None] * way, axis=1) < 0.06 + 0.35 * ax + far)[0]
            V, L, c = visible(P[k], N[k], body, gun)
            ax, who, shine = ax[k], idx[k], c / L**2 * G[k] / p.REF
            R = V - ax[:, None] * way

            def add(x, y):
                r = np.hypot(R @ e1 + x, R @ e2 + y)
                y = np.bincount(who, shine * sees(ax, r), len(parts))
                return y * (y.max() >= need)

            rows.append(told(rng, part, parts, add, d, how))
    return ("the suit shines", how), np.array(rows, float)


if __name__ == "__main__":
    each = [(h, pose, q, 40) for h in HOW for pose in ("aim", "hang") for q in (1, 2, 3)]
    ways = [(f, e) for f in (gun_shines, suit_shines) for e in each]
    got = defaultdict(list)
    with Pool() as pool:
        for a in [pool.apply_async(f, (x,)) for f, x in ways]:
            key, rows = a.get()
            got[key].append(rows)
    print("of 100 shots at 1 to 20 m, said " + ", ".join(f"{n} times" for n in SAY) + "; the last: both of two have to come")
    for (who, how), rows in got.items():
        hit, right = 100 * np.concatenate(rows).mean(0).T
        said = lambda v: ", ".join(f"{x:.0f}" for x in v)  # noqa: E731
        print(f"    {who}, {how}: hit {said(hit)}; the right part {said(right)}")

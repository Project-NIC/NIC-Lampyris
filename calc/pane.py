"""A matt plate, painted on both sides, that gathers a shot for its sensors: the ball of every TSDP34156 in a shallow
pocket drilled into it.

python3 pane.py
    some forty seconds, needs numpy; python3 pane.py 1 does it with one sensor in the middle of every plate

Light goes the same way in both directions, so the rays start from the sensor, as strongly as it sees to every side,
and where they leave the plate a shot that comes there reaches it. Then the gun of sensors.py shoots at a suit of such
plates. One sensor in twenty is dead. The body has no hands and no feet. A calculation, nothing is measured.
"""

import os
import sys

os.environ["OMP_NUM_THREADS"] = "1"
from multiprocessing import Pool

import numpy as np
import plates as p
import sensors as s
from howmany import REACH, SHEET
from plate import INDEX, LOSS, THICK, WHITE, back, face as out_of
from ring import LED, PASSES

LONG, WIDE, EDGE = 0.20, 0.10, WHITE  # m, a plate; what its white edge sends back
BALL, LOW = 2.5e-3, 0.8e-3  # m, the sensor's ball; its middle so deep under the face of the case (82667 Rev. 1.8)
DRILL, DEEP, TIP = 5.1e-3, 2.5e-3, 118  # m, the pocket, deep at the tip; degrees
NEEDS = 0.25e-3  # W/m2 at the most, for short flashes
RAYS, GRID, FLAT = 60000, (20, 10), 50.0
SEEN = 2 * np.pi * np.mean(SHEET((np.arange(20000) + 0.5) / 20000))  # sr, that the sensor sees, its front being 1
BEAM = LED * PASSES * np.pi * (s.PAR[2] ** 2 - s.PAR[1] ** 2) / s.PAR[0] ** 2  # W, in the dot of a gun at 1 A
DOTWIDE = {1: 0.05, 2: 0.07, 5: 0.13, 10: 0.22, 20: 0.41}  # m, at so many metres (pairs.py)
LEVELS = {"once": (0.45,), "four times, weaker and weaker": (0.21, 0.42, 0.84, 1.5)}  # of the whole dot on a plate
DEAD = 0.05  # of the sensors
ALONE = sys.argv[1:] == ["1"]  # one sensor in the middle of every plate
STEP = 0.018  # m, between the points of a plate in the shots


def pocket(rng, deep, tip):  # rays from the ball, where they meet the pocket and which way its wall faces there
    c = rng.random(4 * RAYS)
    c = c[rng.random(4 * RAYS) < SHEET(c)][:RAYS]
    n, f, e = len(c), 2 * np.pi * rng.random(len(c)), np.sqrt(1 - c * c)
    d = np.c_[e * np.cos(f), e * np.sin(f), c]
    a = np.cross(d, [1.0, 0, 0])
    a /= np.linalg.norm(a, axis=1)[:, None]
    q, f = BALL * np.sqrt(rng.random(n)), 2 * np.pi * rng.random(n)
    o = (q * np.cos(f))[:, None] * a + (q * np.sin(f))[:, None] * np.cross(d, a) + np.sqrt(BALL**2 - q**2)[:, None] * d
    o[:, 2] -= LOW
    R, k = DRILL / 2, 1 / np.tan(np.radians(tip / 2))
    wall = deep - R * k  # how high the straight wall is; over it the cone of the tip
    flat, along, r2 = d[:, 0] ** 2 + d[:, 1] ** 2, (o[:, :2] * d[:, :2]).sum(1), (o[:, :2] ** 2).sum(1)
    t = (-along + np.sqrt(np.maximum(along**2 - flat * (r2 - R * R), 0))) / np.maximum(flat, 1e-12)
    side, best = o[:, 2] + d[:, 2] * t < wall, np.full(n, np.inf)
    h = deep - o[:, 2]
    A, B, C = k * k * flat - d[:, 2] ** 2, k * k * along + h * d[:, 2], k * k * r2 - h * h
    for sign in (1, -1):
        u = (-B + sign * np.sqrt(np.maximum(B * B - A * C, 0))) / A
        z = o[:, 2] + d[:, 2] * u
        best = np.where((u > 1e-12) & (z < deep + 1e-9) & (z > wall - 1e-9) & (u < best), u, best)
    t = np.where(side, t, best)
    ok = (o[:, 2] > 0) & np.isfinite(t)
    P = o + d * np.where(ok, t, 0)[:, None]
    r = np.maximum(np.hypot(P[:, 0], P[:, 1]), 1e-9)
    out = np.c_[P[:, 0] / r, P[:, 1] / r, np.zeros(n)]
    face = np.where(side[:, None], out, (out * k + [0, 0, 1]) / np.sqrt(1 + k * k))
    return d, P, face, ok & ((d * face).sum(1) > 0)


def spot():  # m, how far one of its sensors is from the middle of a plate, along and across: between the middle one and an end one
    return (0 if ALONE else LONG / 4), 0


def reaches(a):  # straight out, by the plate, and for every place of it how many times less than on a bare sensor
    thick, deep, matt, r0, *at = a
    ox, oy = at or spot()
    rng = np.random.default_rng(1)
    d, P, face, ok = pocket(rng, deep, TIP)
    n, c = len(d), (d * face).sum(1)
    c2 = np.sqrt(1 - (1 - c * c) / INDEX**2)
    lost = (((c - INDEX * c2) / (c + INDEX * c2)) ** 2 + ((INDEX * c - c2) / (INDEX * c + c2)) ** 2) / 2
    light = np.where(ok, 1 - lost, 0)
    if matt:  # as the drill leaves it: from there on the light goes any way; a fifth goes back, a guess
        e = np.cross(face, [0.3, 0.9, 0.1])
        e /= np.linalg.norm(e, axis=1)[:, None]
        q, f = np.sqrt(rng.random(n)), 2 * np.pi * rng.random(n)
        V = (q * np.cos(f))[:, None] * e + (q * np.sin(f))[:, None] * np.cross(face, e)
        V, light = V + np.sqrt(1 - q * q)[:, None] * face, light * 0.8
    else:
        V = d / INDEX + (c2 - c / INDEX)[:, None] * face
    V = V[:, [1, 0, 2]]  # along the bend, along the limb, outwards
    r1, span = r0 + thick, WIDE / (r0 + thick / 2)
    x, r, at = LONG / 2 + ox + P[:, 0], r0 + P[:, 2], span / 2 + (oy + P[:, 1]) / (r0 + thick / 2)
    out, straight = np.zeros(GRID), 0

    def leave(k, share):
        i, j = (x[k] / LONG * GRID[0]).astype(int), (at[k] / span * GRID[1]).astype(int)
        np.add.at(out, (np.minimum(i, GRID[0] - 1), np.minimum(j, GRID[1] - 1)), light[k] * share)

    k, first = np.flatnonzero(light), True
    while len(k):
        u, v, w = V[k].T
        flat, b = np.maximum(u * u + w * w, 1e-12), r[k] * w
        inner = b * b - flat * (r[k] ** 2 - r0 * r0)
        low = (w < 0) & (inner > 0)
        up = -b + np.sqrt(np.maximum(b * b + flat * (r1 * r1 - r[k] ** 2), 0))
        go = np.maximum(np.where(low, -b - np.sqrt(np.maximum(inner, 0)), up) / flat, 0)
        turn = np.arctan2(u * go, r[k] + w * go)
        end = (at[k] + turn > span) | (at[k] + turn < 0)
        left = np.where(turn > 0, span - at[k], -at[k])
        across = u * np.cos(left) - w * np.sin(left)
        to = np.maximum(r[k] * np.sin(left) / np.where(abs(across) < 1e-12, 1e-12, across), 0)
        go, turn = np.where(end, to, go), np.where(end, left, turn)
        to = np.where(v > 0, LONG - x[k], x[k]) / np.maximum(abs(v), 1e-9)
        side = to < go
        go, turn, end = np.where(side, to, go), np.where(side, np.arctan2(u * to, r[k] + w * to), turn), end & ~side
        r[k], at[k] = np.clip(np.hypot(r[k] + w * go, u * go), r0, r1), np.clip(at[k] + turn, 0, span)
        V[k, 0], V[k, 2] = u * np.cos(turn) - w * np.sin(turn), u * np.sin(turn) + w * np.cos(turn)
        x[k], light[k] = np.clip(x[k] + v * go, 0, LONG), light[k] * np.exp(-LOSS * go)
        light[k[end | side]] *= EDGE
        V[k[end], 0] *= -1
        V[k[side], 1] *= -1
        m = ~(end | side)
        on, low = k[m], low[m]
        r[on] = np.where(low, r0, r1)
        gone = out_of(rng, V, light, on[~low])
        back(rng, V, light, on[low])
        if first:
            straight, first = 0.95 * light[gone].sum() / n, False
        else:
            leave(gone, 0.95)
        light[gone] = 0
        k = k[light[k] > 0.003]
    out /= n
    return straight, out.sum(), SEEN / np.pi * out / (LONG * WIDE / out.size)


def lobe(matt, straight):  # of what comes right at the pocket, against a bare sensor
    return SEEN * straight / np.pi if matt else straight


def room(deep, tip):  # mm, between the ball and the pocket where they are the nearest
    r, k = np.linspace(0, np.sqrt(BALL**2 - LOW**2), 2000), 1 / np.tan(np.radians(tip / 2))
    return 1e3 * (deep - k * r - np.sqrt(BALL**2 - r * r) + LOW).min()


def dot(got, matt, wide, cx, cy):  # a dot so wide, its middle so far from the sensor: times more than the sensor wants
    (straight, _, by), (ox, oy) = got, spot()
    g = np.linspace(-wide / 2, wide / 2, 61)
    a, b = np.meshgrid(g, g)
    k = a * a + b * b < wide * wide / 4
    X, Y = LONG / 2 + ox + cx + a[k], WIDE / 2 + oy + cy + b[k]
    on = (X > 0) & (X < LONG) & (Y > 0) & (Y < WIDE)
    there = by[(X[on] / LONG * GRID[0]).astype(int), (Y[on] / WIDE * GRID[1]).astype(int)].sum() / len(X)
    right_in = lobe(matt, straight) * (np.hypot(cx, cy) < wide / 2)
    return BEAM / NEEDS * (there + right_in / (np.pi * wide * wide / 4))


def suit(B):  # points all over the plates: where, which way they look, on which part and plate
    out, n = [], 0
    for o in B:
        if o["n"] < 4:  # three round every piece of a limb
            u = o["q"] - o["p"]
            L, r = np.linalg.norm(u), o["r"]
            u = u / L
            e = np.cross(u, [1.0, 0, 0] if abs(u[0]) < 0.9 else [0, 1.0, 0])
            e /= np.linalg.norm(e)
            f, arc, high = np.cross(u, e), 2 * np.pi * r / 3 - 0.01, L - 0.06
            many, rows = max(1, round(arc / STEP)), max(1, round(high / STEP))
            for j in range(3):
                for a in (np.arange(many) + 0.5) / many * arc / r + j * 2 * np.pi / 3:
                    w = np.cos(a) * e + np.sin(a) * f
                    for i in range(rows):
                        out.append((o["p"] + u * (0.03 + (i + 0.5) / rows * high) + w * r, w, o["part"], n))
                n += 1
        elif o["n"] == 4:  # two rows of three in front and behind, a wide one under them
            H = (o["z1"] - o["z0"]) / 3
            for part, mid in (("chest", np.pi / 2), ("back", -np.pi / 2)):
                for i in range(3):
                    for lo, hi in ((-1.5, -0.75), (-0.75, 0.75), (0.75, 1.5)) if i < 2 else ((-1.5, 1.5),):
                        many = round((hi - lo) * 0.14 / STEP)
                        for a in mid + lo + (np.arange(many) + 0.5) / many * (hi - lo):
                            w = np.array([np.cos(a) / o["a"], np.sin(a) / o["b"], 0])
                            for z in np.arange(o["z0"] + i * H + 0.005 + STEP / 2, o["z0"] + (i + 1) * H - 0.005, STEP):
                                at = np.array([o["a"] * np.cos(a), o["b"] * np.sin(a), z])
                                out.append((at, w / np.linalg.norm(w), part, n))
                        n += 1
        else:  # three on the helmet, the face is open
            for j in range(3):
                for h in np.arange(0.07, 1.75, 0.135):
                    many = max(1, round(2 * np.pi * np.sin(h) * 0.13 / 3 / STEP))
                    for a in np.pi / 2 + (j + (np.arange(many) + 0.5) / many) * 2 * np.pi / 3:
                        d = np.array([np.sin(h) * np.cos(a), np.sin(h) * np.sin(a), np.cos(h)])
                        if d[1] <= 0.6 or d[2] >= 0.35:
                            w = d / o["r3"]
                            out.append((o["c"] + d * o["r3"], w / np.linalg.norm(w), "helmet", n))
                n += 1
    return [np.array(v) for v in zip(*out)]


def places(P, K, W):  # where the sensors of every plate are, and whose they are: as in plate.py, a trunk of large plates has as many
    near, home = [], []
    for i in range(K[-1] + 1):
        k = np.flatnonzero(K == i)
        V = P[k] - P[k].mean(0)
        u, v = (V @ np.linalg.svd(V, full_matrices=False)[2][:2].T).T
        rows, many = 3, 1  # on a limb
        if W[k[0]] in ("chest", "back", "helmet", "head"):
            rows, many = 2, 2 if W[k[0]] in ("helmet", "head") or np.ptp(v) > 0.15 and np.ptp(u) < 0.3 else 1
        if ALONE:
            rows, many = 1, 1
        for a in (np.arange(rows) + 0.5) / rows:
            for b in (np.arange(many) + 0.5) / many:
                near.append(k[np.hypot(u - u.min() - a * np.ptp(u), v - v.min() - b * np.ptp(v)).argmin()])
                home.append(i)
    return np.array(near), np.array(home)


def shots(a):  # how much of the dot every plate has gathered, as its sensor sees it; he has got so far meanwhile, m
    pose, seed, many, ran = a
    rng, B = np.random.default_rng(seed), p.body(pose)
    P, N, W, K = suit(B)
    size = np.bincount(K) * STEP**2
    near, home = places(P, K, W)
    even = {m: np.zeros((len(near), len(P))) for m in WAYS}  # what comes to every sensor from every point of its plate
    for j, i in enumerate(near):
        on = K == home[j]
        for m, v in WAYS.items():
            e = np.interp(np.linalg.norm(P[on] - P[i], axis=1), FAR, v[0])
            even[m][j, on] = e / e.mean()
    f, half = np.arange(48) * 2.39996, 1 / s.PAR[0]
    q = np.sqrt(s.PAR[1] ** 2 + (s.PAR[2] ** 2 - s.PAR[1] ** 2) * (np.arange(48) + 0.5) / 48) / 1e3
    ring = np.c_[q * np.cos(f), q * np.sin(f)]
    q = s.PAR[3] / 1e3 * np.sqrt((np.arange(24) + 0.5) / 24)
    middle = np.c_[q * np.cos(f[:24]), q * np.sin(f[:24])]
    step = lambda x, w: 1 / (1 + np.exp(np.clip(x / w, -50, 50)))
    out = []
    for d in s.RANGE:
        got = {True: 0, False: 0}
        while min(got.values()) < many:
            z = rng.uniform(0, 2 * np.pi)
            O = np.array([d * np.cos(z), d * np.sin(z), 1.35])
            D = np.array([rng.uniform(-0.45, 0.45), rng.uniform(-0.2, 0.5), rng.uniform(0.1, 1.84)]) - O
            D /= np.linalg.norm(D)
            t = np.array([p.hit(o, O[None], D[None])[0] for o in B])
            V, on = P - O, bool(np.isfinite(t.min()))
            ax = V @ D
            R = V - ax[:, None] * D
            r = np.linalg.norm(R, axis=1)
            if got[on] >= many or not on and not 0.15 < r.min() < 0.35:
                continue
            true = None
            if on:
                o, X = B[t.argmin()], O + D * t.min()
                true = o["part"] or ("chest" if X[1] >= 0 else "back")
                if true == "helmet":
                    e = (X - o["c"]) / o["r3"]
                    if (e[1] > 0.6 and e[2] < 0.35) or e[2] < -0.2:
                        continue
            got[on] += 1
            L = np.linalg.norm(V, axis=1)
            w = -V / L[:, None]
            c = (w * N).sum(1)
            i = np.flatnonzero((c > 0.05) & (r / ax < np.radians(9) + ran / ax))
            for b in B:
                i = i[p.hit(b, P[i] + N[i] * 0.01, w[i]) >= L[i] - 0.02] if len(i) else i
            have = {m: np.zeros(len(near)) for m in WAYS}
            if len(i):
                e1 = np.cross(D, [0, 0, 1.0])
                e1 /= np.linalg.norm(e1)
                xy, x = np.c_[R[i] @ e1 + rng.uniform(-ran, ran), R[i] @ np.cross(D, e1)], ax[i]
                I = step(np.linalg.norm(xy[:, None] - ring, axis=2) / x[:, None] - half, np.radians(0.07)).mean(1)
                weak = np.linalg.norm(xy[:, None] - middle, axis=2) / x[:, None] - np.radians(s.WIDE)
                I += s.PAR[4] * step(weak, np.radians(0.3)).mean(1)
                I += 0.05 * (0.01 / 0.17) ** 2 * np.exp(-((np.hypot(*xy.T) / x) ** 2) / 2 / 0.17**2)
                E = I / x**2 / (np.pi * half**2)  # of the whole dot, on a m2
                for m, (_, lobe, by) in WAYS.items():
                    have[m] += even[m][:, i] @ (E * c[i] * STEP**2)
                    for j in np.flatnonzero(np.isin(i, near)):
                        k, a = near == i[j], np.degrees(np.arccos(min(c[i[j]], 1)))
                        sees = c[i[j]] if m == "matt" else np.interp(a, range(0, 91, 10), REACH) ** 2
                        have[m][k] += lobe * E[j] * sees * size[K[i[j]]] / (SEEN / np.pi * by)
            out.append((d, true, have))
    return out, W[near], len(size)


def picks(shot, m, name, strong=1):  # of every shot at him: the right part, none at all; of those beside: does it count
    rng, on, off = np.random.default_rng(1), {d: [] for d in s.RANGE}, []
    for out, part, _ in shot:
        for d, true, have in out:
            light = have[m] * np.exp(rng.normal(0, 0.25, len(part))) * (rng.random(len(part)) > DEAD)  # no two are alike
            last = None
            for x in np.array(LEVELS[name]) / strong:
                last = light > x if (light > x).any() else last
            pick = None
            if last is not None:
                u, c = np.unique(part[last], return_counts=True)
                pick = rng.choice(u[c == c.max()])
            off.append(pick is not None) if true is None else on[d].append((pick == true, pick is None))
    return on, off


def tell(on):
    right, none = 100 * np.mean(on, 0)
    return f"{right:.0f}/{100 - right - none:.0f}/{none:.0f}"


if __name__ == "__main__":
    for deep, tip in ((2.0e-3, 118), (2.2e-3, 118), (DEEP, 118), (2.2e-3, 135), (2.2e-3, 90)):
        over = f"over the ball {room(deep, tip):.2f} mm"
        print(f"a drill of {1e3 * DRILL:.1f} mm, {1e3 * deep:.1f} deep at its tip of {tip} degrees: {over}")
    jobs = [(t, DEEP, m, r) for t in (0.003, 0.005) for m in (True, False) for r in (FLAT, 0.045, 0.030)]
    with Pool() as pool:
        got = dict(zip(jobs, pool.map(reaches, jobs)))
    for (t, _, m, r), (straight, by, place) in got.items():
        over, bent = BEAM / NEEDS * place, "flat" if r == FLAT else f"bent to {1e3 * r:.0f} mm"
        print(
            f"{1e3 * t:.0f} mm, {'matt' if m else 'clear'}, {bent}: the sensor sees {100 * straight:.0f} % straight out, "
            f"{100 * by:.0f} by the plate; a gun at 1 A gives it {over.min():.0f} times what it wants in the worst "
            f"place, {np.median(over):.0f} in the middle; a blast in front "
            f"{lobe(m, straight) + SEEN / np.pi * by:.2f} of a bare one"
        )
    X, Y = ((np.arange(n) + 0.5) / n * m - m / 2 for n, m in zip(GRID, (LONG, WIDE)))
    r, WAYS = np.hypot(X[:, None] - spot()[0], Y - spot()[1]), {}
    RINGS = np.array([0, 0.01, 0.02, 0.03, 0.05, 0.07, 0.09, 0.12])  # m, round a sensor; then as far as the plate goes
    RINGS = np.append(RINGS[RINGS < r.max() - 0.01], r.max() + 1e-6)
    FAR = (RINGS[1:] + RINGS[:-1]) / 2
    for m in (True, False):
        straight, by, place = got[THICK, DEEP, m, FLAT]
        law = [place[(r >= a) & (r < b)].mean() for a, b in zip(RINGS, RINGS[1:])]
        WAYS["matt" if m else "clear"] = law, lobe(m, straight), by
        for d, w in DOTWIDE.items():
            bare = BEAM / NEEDS / (np.pi * w * w / 4)
            said = [f"{dot(got[THICK, DEEP, m, FLAT], m, w, *at):.0f}" for at in ((0, 0), (-0.07, 0), (-0.14, -0.045))]
            print(
                f"    {'matt' if m else 'clear'}, {d} m: a bare sensor {bare:.0f} times; the dot on the pocket, 7 cm "
                f"aside, in the farthest corner {', '.join(said)}"
            )
    with Pool() as pool:
        R = pool.map(shots, [(q, k, 25, 0) for q in ("aim", "hang") for k in range(1, 17)], chunksize=1)
        jobs = [(q, k, 20) for q in ("aim", "hang") for k in range(1, 9)]
        away = [(3 / t, pool.map(shots, [(*j, 3 / t) for j in jobs], chunksize=1)) for t in (8, 16)]
    print(f"{len(R[0][1])} sensors in {R[0][2]} plates; of 100 shots right, another part, nothing:")
    for m in WAYS:
        for name in LEVELS:
            for strong in (1, 3):
                on, off = picks(R, m, name, strong)
                said = "; ".join(f"{d} m {tell(on[d])}" for d in s.RANGE)
                whole = tell(sum(on.values(), []))
                how = f"{m}, {name}" + (f", the gun {strong} times as strong" if strong > 1 else "")
                print(f"    {how}: {whole}; {said}; 15 to 35 cm beside counts {100 * np.mean(off):.0f}")
    for far, got in away:  # the gun stays where it was, he runs at 3 m/s; any part counts
        on = sum(picks(got, "matt", "once")[0].values(), [])
        print(f"he has run up to {100 * far:.0f} cm away meanwhile: of 100 shots hit him {100 - 100 * np.mean([n for _, n in on]):.0f}")

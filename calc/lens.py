#!/usr/bin/env python3
"""How much of a player a gun that reads sees and how far, through its two lenses in a tube.

python3 lens.py
    the numbers of the soft plates; under a minute, needs numpy and plates.py beside it

What passes beside the small lens sees the dot, what goes through it sees weakly a cone round it. For comparison one
lens, a part of it matt: the clear part makes the dot, the matt one scatters the light. The player wears the foam
plates of plates.py. A calculation, nothing is measured. Every assumption stands below, in tube.py and in plates.py.
"""

from multiprocessing import Pool

import numpy as np
import plates as p
from tube import RIM, cone

# strips on an upper arm, a forearm, a thigh, a shin, the trunk and the helmet: two rolls of 5 m
STRIPS = (3, 2, 4, 3, 6, 2)
RANGE = (1, 2, 3, 5, 10, 20, 30, 40)
# the cells nearly empty, an LED of 940 nm at 20 mA (XL-2835IR-T202 has 1.1 to 1.5 V at 100), how many times the least
# light is asked for
VOLTS, DROP, RESERVE = 5.5, 1.29, 1.5
# below this a gun reads nothing: a white wall 60 cm behind a player reflects so much of one part
WALL = 0.10
# the tube, mm: the front lens and its focal length, the small one and its, how far it stands from the photodiode
TUBE = 34.5, 106, 16.5, 65, 67
# a gun with the tube: how wide the hole before its photodiode is, mm. One with a single lens: the lens, its focal
# length, the width of the clear dot at 1 m, the share of the lens that is matt, how far the matt part scatters
# (degrees, one sigma; a guess, no sheet of a sanded lens was found)
GUNS = {
    'rifle': 1.6,
    'sniper rifle': 0.8,
    'rifle, the front lens alone': (0.032, 0.106, 0.0151, 0.0, 2.0),
    'one lens, half matt': (0.040, 0.100, 0.012, 0.5, 2.0),
    'pistol, one lens': (0.025, 0.075, 0.020, 0.5, 2.0),
    'shotgun, one lens': (0.040, 0.100, 0.012, 1.0, 4.0),
}
MISS = (0, 0.05, 0.10, 0.15, 0.20, 0.30)  # how far a shot goes beside the nearest light


def through(gun):  # how strongly it sees what is so far ahead and so far aside, and the least that it reads
    if isinstance(gun, tuple):
        p.LENS, p.FOCUS, p.VIEW, matt, spread = gun
        M, s, hole = p.lens(), np.radians(spread), np.pi * (p.VIEW / 2) ** 2
        need = max(WALL, RESERVE * p.READ / p.light(VOLTS, DROP)[2])

        def sees(ax, r):
            dot = p.look(M, ax, r) * (r < 0.06 + 0.035 * ax) / hole
            wide = np.exp(-(np.arctan2(r, ax) ** 2) / 2 / s**2) / (2 * np.pi * s * s)
            return (1 - matt) * dot + matt * wide

        return sees, need
    D, F, d, f, z = TUBE
    p.FOCUS, p.VIEW = F / 1000, gun / F
    glass = []  # the front lens, and what the small one shades of it
    for across in (D - 2 * RIM, d * F / z):
        p.LENS = across / 1000
        glass.append((p.lens(), (p.LENS / 0.040) ** 2))
    (big, a), (small, b) = glass
    (weak, wide), hole = cone(D, F, d, f, z, gun), np.pi * (p.VIEW / 2) ** 2
    p.LENS = 0.040  # the brightness is reckoned to this lens; less glass sees less of a wall too
    need = max(0.6 * WALL, RESERVE * p.READ / p.light(VOLTS, DROP)[2] / p.GLASS)

    def sees(ax, r):
        ring = np.clip(a * p.look(big, ax, r) - b * p.look(small, ax, r), 0, None) * (r < 0.06 + 0.035 * ax)
        off = (np.degrees(np.arctan2(r, ax)) - wide + 0.2) / 0.3  # its edge is not quite sharp
        return (ring + weak * (a - b) / (1 + np.exp(np.clip(off, -50, 50)))) / hole

    return sees, need


def trial(a):  # shots at the body and beside it: what every gun reads
    pose, seed, beside, shots, *runs = a  # and how far to a side he gets at the most, m; windows.py
    rng = np.random.default_rng(seed)
    B, T = p.body(pose), [through(g) for g in GUNS.values()]
    P, N, W, G, metres = p.strips(B, 'line', STRIPS, p.WIDE, rng)
    parts, idx = np.unique(W, return_inverse=True)
    rows = []  # the range, how far beside, for every gun 0 nothing, 1 the right part, 2 another
    for i, d in enumerate(RANGE):
        n = 0
        while n < shots:
            z = rng.uniform(0, 2 * np.pi)
            O = np.array([d * np.cos(z), d * np.sin(z), 1.35])
            x, y, h = rng.uniform(-0.45, 0.45), rng.uniform(-0.2, 0.5), rng.uniform(0.1, 1.84)
            D = np.array([x, y, h]) - O
            D /= np.linalg.norm(D)
            t = np.array([p.hit(o, O[None], D[None])[0] for o in B])
            if np.isfinite(t.min()) == beside:
                continue
            part = None
            if not beside:
                o, X = B[t.argmin()], O + D * t.min()
                part = o['part'] or ('chest' if X[1] >= 0 else 'back')
                if part == 'helmet':
                    e = (X - o['c']) / o['r3']
                    if (e[1] > 0.6 and e[2] < 0.35) or e[2] < -0.2:
                        continue
            V = P - O
            if runs:
                side = np.cross(D, [0, 0, 1.0])
                V = V + side / np.linalg.norm(side) * rng.uniform(-runs[0], runs[0])
            ax = V @ D
            r = np.linalg.norm(V - ax[:, None] * D, axis=1)
            if beside and r.min() > MISS[-1]:
                continue
            n += 1
            k = np.where(r < 0.06 + 0.35 * ax)[0]
            axk, rk = ax[k], r[k]
            L = np.linalg.norm(V[k], axis=1)
            w = V[k] / L[:, None]
            c = -(w * N[k]).sum(1)
            seen = c > 0.05
            for q in B:
                seen &= ~(p.hit(q, np.broadcast_to(O, w.shape), w) < L - 0.012)
            E = c / L**2 * seen * G[k] / p.REF
            row = []
            for sees, need in T:
                y = np.bincount(idx[k], E * sees(axk, rk), len(parts))
                row.append(0 if y.max() < need else 1 if parts[y.argmax()] == part else 2)
            rows.append([d, r.min(), *row])
    return beside, np.array(rows), metres


if __name__ == '__main__':
    jobs = [(q, s, b, 60) for b in (False, True) for q in ('aim', 'hang') for s in range(1, 5)]
    with Pool() as pool:
        R = pool.map(trial, jobs, chunksize=1)
    on = np.concatenate([r for b, r, _ in R if not b])
    off = np.concatenate([r for b, r, _ in R if b])
    print(f'{np.mean([m for _, _, m in R]):.1f} m of strip')
    for g, name in enumerate(GUNS):
        print(f'{name}, needs {through(GUNS[name])[1]:.2f}; shots in 100')
        for d in RANGE:
            v, w = on[on[:, 0] == d][:, 2 + g], off[off[:, 0] == d]
            share = [
                100 * np.mean(w[(w[:, 1] >= a) & (w[:, 1] < b)][:, 2 + g] > 0)
                for a, b in zip(MISS, MISS[1:])
            ]
            print(
                f'    {d:2} m: right %3.0f, another %2.0f, nothing %3.0f;'
                % tuple(100 * np.mean(v == j) for j in (1, 2, 0)),
                'read beside the light by 0-5, 5-10, 10-15, 15-20, 20-30 cm:',
                ' '.join(f'{x:3.0f}' for x in share),
            )

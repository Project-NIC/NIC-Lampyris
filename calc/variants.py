#!/usr/bin/env python3
"""A suit that shines, its ways side by side: the ready strip (three LEDs on 330 ohm) and LEDs of our own.

python3 variants.py [a name of V ...]
    a minute, needs numpy; plates.py and lens.py beside it

The body, the rifle's tube and the least light that is read are those of plates.py and lens.py. The ready strip lies
under 5 mm of a white layer, as there; an LED of our own is a bare point. A calculation, nothing is measured.
"""

import sys
from multiprocessing import Pool

import lens
import numpy as np
import plates as p

RANGE = (1, 3, 5, 10, 20)  # m
UNIT = 0.020  # A: the light of one LED of the strip at 20 mA is 1
OWN = 5  # an LED of our own at 100 mA, the most that XL-2835IR-T202 bears for good (its sheet, page 3)
FOAM = p.through_foam
M20 = p.light(10.6, lens.DROP)  # the strip at 20 mA: its current, the share in the resistor, times over the noise
F0 = 9.5 * 120 * 0.9  # the light of two rolls at 20 mA, a tenth of the LEDs out


def amps(volts):  # an LED of the ready strip at so many volts
    return p.light(volts, lens.DROP)[0]


# kind; lines on an upper arm, a forearm, a thigh, a shin, the trunk and the helmet; from LED to LED, m; its light
V = {
    'strip, 2 rolls, 5.5 V': ('strip', (3, 2, 4, 3, 6, 2), 1 / 120, amps(5.5) / UNIT),
    'strip, 2 rolls, 10.6 V': ('strip', (3, 2, 4, 3, 6, 2), 1 / 120, amps(10.6) / UNIT),
    'strip, 3 rolls, 5.5 V': ('strip', (4, 3, 6, 5, 9, 3), 1 / 120, amps(5.5) / UNIT),
    'own, some 60': ('own', (3, 2, 3, 2, 6, 2), 0.125, OWN),
    'own, some 110': ('own', (3, 3, 4, 3, 8, 3), 0.085, OWN),
    'own, some 200': ('own', (4, 3, 5, 4, 10, 3), 0.060, OWN),
}


def sources(spec, B, rng):  # every light: place, direction, part of the body, how strong
    kind, lines, step, units = spec
    p.STEP, p.CUT = step, 3 if kind == 'strip' else 1
    p.through_foam = FOAM if kind == 'strip' else (lambda rng: (np.array([0.0]), np.array([1.0]), 0.88))
    P, N, W, G, metres = p.strips(B, 'line', lines, p.WIDE, rng)
    return P, N, W, G * units, metres


def trial(a):  # shots at the body and beside it: 0 nothing, 1 the right part, 2 another
    name, pose, seed, beside, shots = a
    rng = np.random.default_rng(seed)
    B = p.body(pose)
    P, N, W, G, metres = sources(V[name], B, rng)
    sees, _ = lens.through(1.6)
    # the least that is read: a wall behind the player reflects by the whole light of the suit; the noise in the dark
    need = max(0.6 * lens.WALL * G.sum() / F0, lens.RESERVE * p.READ / M20[2] / p.GLASS)
    parts, idx = np.unique(W, return_inverse=True)
    rows = []
    for d in RANGE:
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
            T = P - O
            ax = T @ D
            r = np.linalg.norm(T - ax[:, None] * D, axis=1)
            if beside and r.min() > 0.30:
                continue
            n += 1
            k = np.where(r < 0.06 + 0.35 * ax)[0]
            L = np.linalg.norm(T[k], axis=1)
            w = T[k] / L[:, None]
            c = -(w * N[k]).sum(1)
            seen = c > 0.05
            for q in B:
                seen &= ~(p.hit(q, np.broadcast_to(O, w.shape), w) < L - 0.012)
            y = np.bincount(idx[k], c / L**2 * seen * G[k] / p.REF * sees(ax[k], r[k]), len(parts))
            rows.append([d, r.min(), 0 if y.max() < need else 1 if parts[y.argmax()] == part else 2])
    return name, beside, np.array(rows), len(P) if V[name][0] == 'own' else 0, metres


if __name__ == '__main__':
    names = sys.argv[1:] or list(V)
    jobs = [(n, q, s, b, 50) for n in names for b in (False, True) for q in ('aim', 'hang') for s in range(1, 5)]
    with Pool() as pool:
        R = pool.map(trial, jobs, chunksize=1)
    volts = (5.5, 7.2, 10.6, 12)
    print(f'the ready strip at {volts} V: {[round(1e3 * amps(v), 1) for v in volts]} mA an LED;')
    print(f'at 10.6 V {100 * M20[1]:.0f} % of the power stays in the resistors, the suit of two rolls takes '
          f'{9.5 * 40 * M20[0] * 10.6:.0f} W while it shines')
    for n in names:
        mine = [r for r in R if r[0] == n]
        on = np.concatenate([r[2] for r in mine if not r[1]])
        off = np.concatenate([r[2] for r in mine if r[1]])
        lit, metres = (np.mean([r[i] for r in mine]) for i in (3, 4))
        print(f'{n}: {metres:.1f} m of lines' + (f', {lit / (1 - p.DEAD):.0f} LEDs' if lit else '') + '; shots in 100')
        for d in RANGE:
            v, w = on[on[:, 0] == d][:, 2], off[off[:, 0] == d]
            far = 100 * np.mean(w[w[:, 1] >= 0.15][:, 2] > 0)
            print(f'    {d:2} m: right %3.0f, another %2.0f, nothing %3.0f;' % tuple(100 * np.mean(v == j) for j in (1, 2, 0)),
                  f'read 15 to 30 cm beside the light {far:2.0f}')
        v = on[:, 2]
        print('    all: right %3.0f, another %2.0f, nothing %3.0f' % tuple(100 * np.mean(v == j) for j in (1, 2, 0)))

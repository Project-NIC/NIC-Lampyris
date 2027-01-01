#!/usr/bin/env python3
"""Soft plates with infrared strips: does the gun read the right part of the body, is there light?

python3 plates.py
    layouts of the strips read through a clear lens; under a minute, needs numpy. The body, the
    strips and the light in here are used by lens.py, which gives the numbers of the status
python3 plates.py ring 2 2 2 2 3 2 near
    another layout: strips on an upper arm, a forearm, a thigh, a shin, the trunk and the helmet;
    "line" along the limb or "ring" round it; "near" for plates that reach nearer to the joints

A calculation, nothing is measured. Every assumption stands below, in metres unless said otherwise.
"""

import sys
from multiprocessing import Pool

import numpy as np

# how far the plates end from a joint, from the trunk's bottom and from its top
WIDE = (0.05, 0.12, 0.04)
NEAR = (0.03, 0.06, 0.02)
# the strip: from LED to LED, how many go out together, the share that is out, how far it lies
# beside its place at most
STEP = 1 / 120
CUT = 3
DEAD = 0.1
SHIFT = 0.015
# the white foam over the strip and how often the light scatters in a metre of it (a guess)
FOAM = 0.005
SCATTER = 150.0
# LEDs a square metre that give the brightness 1; the gun reads from READ on, below are reflections
REF = 120 / 0.22
READ = 0.25
# the gun: one lens, its focal length, the width of its dot at 1 m (a hole of 1.2 mm before the
# photodiode) and the share of the light that passes through the glass
LENS, FOCUS, VIEW, GLASS = 0.040, 0.100, 0.012, 0.92
RANGE = (1, 2, 3, 5, 10, 20)


def body(pose):  # an adult of some 180 cm; a limb is a cylinder, the trunk an oval one
    a = {
        'hang': (
            ((0.215, 0, 1.42), (0.25, 0, 1.14), (0.26, 0.05, 0.88)),
            ((-0.215, 0, 1.42), (-0.25, 0, 1.14), (-0.26, 0.05, 0.88)),
        ),
        'aim': (
            ((0.21, 0, 1.42), (0.27, 0.08, 1.17), (0.08, 0.30, 1.30)),
            ((-0.21, 0.02, 1.42), (-0.20, 0.24, 1.20), (0, 0.46, 1.33)),
        ),
    }[pose]
    limb = lambda part, n, p, q, r: dict(
        part=part, n=n, p=np.array(p, float), q=np.array(q, float), r=r
    )
    B = [
        dict(part=None, n=4, a=0.17, b=0.11, z0=0.90, z1=1.48),
        dict(part='helmet', n=5, c=np.array([0, 0, 1.70]), r3=np.array([0.12, 0.135, 0.14])),
    ]
    for s, (sh, el, ha) in zip('RL', a):
        B += [limb('arm ' + s, 0, sh, el, 0.05), limb('arm ' + s, 1, el, ha, 0.04)]
    for s, x in (('R', 0.10), ('L', -0.10)):
        B += [
            limb('leg ' + s, 2, (x, 0, 0.88), (x * 1.1, 0.02, 0.50), 0.078),
            limb('leg ' + s, 3, (x * 1.1, 0.02, 0.46), (x * 1.2, 0, 0.10), 0.055),
        ]
    return B


def hit(o, O, D):  # how far along the rays O + tD the solid is met, inf when it is not
    if 'r3' in o:
        d, v = D / o['r3'], (O - o['c']) / o['r3']
    elif 'z0' in o:
        s = np.array([1 / o['a'], 1 / o['b']])
        d, v = D[:, :2] * s, O[:, :2] * s
    else:
        u = o['q'] - o['p']
        L = np.linalg.norm(u)
        u = u / L
        w = O - o['p']
        d, v = (D - (D @ u)[:, None] * u) / o['r'], (w - (w @ u)[:, None] * u) / o['r']
    a, b, c = (d**2).sum(1), (d * v).sum(1), (v**2).sum(1) - 1
    q = b * b - a * c
    t = np.where(q > 0, (-b - np.sqrt(np.maximum(q, 0))) / np.maximum(a, 1e-12), np.inf)
    ok = t > 1e-6
    if 'z0' in o:
        z = O[:, 2] + np.where(ok & (q > 0), t, 0) * D[:, 2]
        ok &= (z > o['z0']) & (z < o['z1'])
    elif 'r3' not in o:
        s = w @ u + np.where(q > 0, t, 0) * (D @ u)
        ok &= (s > 0) & (s < L)
    return np.where(ok, t, np.inf)


def through_foam(
    rng, N=30000
):  # where the light leaves the foam beside the strip: shares by 12 mm steps, and how much
    x, z, w = np.zeros(N), np.full(N, 0.0005), np.ones(N)
    c = np.sqrt(rng.random(N))
    f = 2 * np.pi * rng.random(N)
    dx, dz = np.sqrt(1 - c * c) * np.cos(f), c
    out = np.zeros(N)
    a = np.arange(N)
    for _ in range(300):
        free = -np.log(rng.random(len(a))) / SCATTER
        t = np.where(
            dz[a] > 0, (FOAM - z[a]) / np.maximum(dz[a], 1e-9), z[a] / np.maximum(-dz[a], 1e-9)
        )
        s = np.minimum(free, t)
        x[a] += dx[a] * s
        z[a] = np.clip(z[a] + dz[a] * s, 0, FOAM)
        edge = free >= t
        up, down = a[edge & (dz[a] > 0)], a[edge & (dz[a] <= 0)]
        out[up] = w[up]
        w[down] *= 0.75
        a = a[~(edge & (dz[a] > 0))]
        low = np.isin(a, down)
        f = 2 * np.pi * rng.random(len(a))
        c = np.where(low, np.sqrt(rng.random(len(a))), 2 * rng.random(len(a)) - 1)
        dx[a], dz[a] = np.sqrt(1 - c * c) * np.cos(f), c
        if not len(a):
            break
    off = np.arange(-6, 7) * 0.012
    h = np.histogram(x, np.r_[off - 0.006, 0.078], weights=out)[0]
    return off, h / h.sum(), out.mean()


def strips(
    B, way, n, free, rng
):  # every LED: place, direction, part of the body, share of its light; metres of strip
    joint, belly, neck = free
    off, share, _ = through_foam(rng)
    P, N, W, G, total = [], [], [], [], 0.0

    def strip(length, place):  # place(s, o): the point s along the strip, o beside it
        nonlocal total
        k = int(length / STEP)
        live = np.repeat(rng.random(k // CUT + 1) > DEAD, CUT)[:k]
        total += length
        for i in np.where(live)[0]:
            for o, g in zip(off, share):
                if g > 0.002:
                    x, m, w = place((i + 0.5) / k * length, o)
                    P.append(x)
                    N.append(m)
                    W.append(w)
                    G.append(g)

    for o in B:
        m, jit = n[o['n']], lambda: rng.uniform(-SHIFT, SHIFT)
        if o['n'] < 4:
            u = o['q'] - o['p']
            L = np.linalg.norm(u)
            u = u / L
            r, H = o['r'], L - 2 * joint
            e = np.cross(u, [1.0, 0, 0] if abs(u[0]) < 0.9 else [0, 1.0, 0])
            e /= np.linalg.norm(e)
            f = np.cross(u, e)
            nrm = lambda g: np.cos(g) * e + np.sin(g) * f
            g0 = rng.uniform(0, 2 * np.pi)
            for i in range(m):
                j = jit()
                if way == 'line':
                    strip(
                        H,
                        lambda s, o_: (
                            lambda g: (o['p'] + u * (joint + s) + nrm(g) * r, nrm(g), o['part'])
                        )(g0 + 2 * np.pi * i / m + (j + o_) / r),
                    )
                else:
                    strip(
                        2 * np.pi * r,
                        lambda s, o_: (
                            o['p'] + u * (joint + (i + 0.5) / m * H + j + o_) + nrm(g0 + s / r) * r,
                            nrm(g0 + s / r),
                            o['part'],
                        ),
                    )
        elif o['n'] == 4:
            t = np.linspace(0, 2 * np.pi, 4001)
            x, y = o['a'] * np.cos(t), o['b'] * np.sin(t)
            arc = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]
            C = arc[-1]
            H = o['z1'] - o['z0'] - belly - neck

            def trunk(s, z):
                a = np.interp(s % C, arc, t)
                d = np.array([np.cos(a) / o['a'], np.sin(a) / o['b'], 0])
                return (
                    np.array([o['a'] * np.cos(a), o['b'] * np.sin(a), z]),
                    d / np.linalg.norm(d),
                    'chest' if np.sin(a) >= 0 else 'back',
                )

            for i in range(m):
                j = jit()
                if way == 'line':
                    strip(H, lambda s, o_: trunk((i + 0.5) / m * C + j + o_, o['z0'] + belly + s))
                else:
                    strip(C, lambda s, o_: trunk(s, o['z0'] + belly + (i + 0.5) / m * H + j + o_))
        else:
            for i in range(m):  # rings on the helmet either way, the face stays open
                th = (i + 0.75) / m * np.pi / 2 * 1.05
                j = jit()

                def helmet(s, o_):
                    h, g = max(1e-3, th + (o_ + j) / 0.13), s / (0.128 * np.sin(th))
                    d = np.array([np.sin(h) * np.cos(g), np.sin(h) * np.sin(g), np.cos(h)])
                    m_ = d / o['r3']
                    return (
                        o['c'] + d * o['r3'],
                        m_ / np.linalg.norm(m_),
                        'face' if d[1] > 0.6 and d[2] < 0.35 else 'helmet',
                    )

                strip(2 * np.pi * 0.128 * np.sin(th), helmet)
    ok = np.array(W) != 'face'
    return np.array(P)[ok], np.array(N)[ok], np.array(W)[ok], np.array(G)[ok], total


def lens(n=1.507):  # rays through a plain glass lens: the share that reaches the hole
    F, h = FOCUS, LENS / 2
    R = 2 * (n - 1) * F
    T = 2 * (R - np.sqrt(R * R - h * h)) + 0.002
    k = np.arange(1500)
    g = k * 2.399963
    X = np.c_[np.cos(g), np.sin(g)] * (h * np.sqrt((k + 0.5) / 1500))[:, None]

    def after(d, r):
        p = np.c_[X, R - np.sqrt(R * R - (X**2).sum(1))]
        u = p - [r, 0, -d]
        u /= np.linalg.norm(u, axis=1)[:, None]
        m = ([0, 0, R] - p) / R
        c = (u * m).sum(1)
        v = u / n + (np.sqrt(1 - (1 - c * c) / n**2) - c / n)[:, None] * m
        w = p - [0, 0, T - R]
        b = (w * v).sum(1)
        p = p + (-b + np.sqrt(np.maximum(b * b - (w**2).sum(1) + R * R, 0)))[:, None] * v
        m = (p - [0, 0, T - R]) / R
        c = (v * m).sum(1)
        q = 1 - n * n * (1 - c * c)
        return p, n * v + (np.sqrt(np.maximum(q, 0)) - n * c)[:, None] * m, q > 0

    def share(z, p, v, ok):
        return (
            (
                ((p[:, :2] + v[:, :2] * ((z - p[:, 2]) / v[:, 2])[:, None]) ** 2).sum(1)
                < (VIEW / 2 * F) ** 2
            )
            & ok
        ).mean()

    far = after(20.0, 0.0)
    eye = max(np.linspace(0.8 * F, 1.06 * F, 80) + T, key=lambda z: (share(z, *far), z))
    d = np.array([0.4, 0.6, 0.8, 1, 1.3, 1.6, 2, 2.5, 3, 4, 5, 7, 10, 14, 20, 30, 45])
    r = np.linspace(0, 1, 161) ** 1.5 * 0.8
    return d, r, np.array([[share(eye, *after(a, b)) for b in r] for a in d])


def look(M, d, r):  # the table of lens() read between its points
    D, R, S = M
    i = np.clip(np.searchsorted(D, d) - 1, 0, len(D) - 2)
    u = np.clip((d - D[i]) / (D[i + 1] - D[i]), 0, 1)
    j = np.clip(np.searchsorted(R, r) - 1, 0, len(R) - 2)
    w = np.clip((r - R[j]) / (R[j + 1] - R[j]), 0, 1)
    return (1 - u) * ((1 - w) * S[i, j] + w * S[i, j + 1]) + u * (
        (1 - w) * S[i + 1, j] + w * S[i + 1, j + 1]
    )


def trial(
    a,
):  # shots at random points of the body from every side: right part, nothing, another part
    way, n, free, pose, seed, shots = a
    rng = np.random.default_rng(seed)
    B = body(pose)
    P, N, W, G, metres = strips(B, way, n, free, rng)
    M = lens()
    parts, idx = np.unique(W, return_inverse=True)
    res = np.zeros((len(RANGE), 3))
    for i, d in enumerate(RANGE):
        while res[i].sum() < shots:
            z = rng.uniform(0, 2 * np.pi)
            O = np.array([d * np.cos(z), d * np.sin(z), 1.35])
            D = (
                np.array([rng.uniform(-0.45, 0.45), rng.uniform(-0.2, 0.5), rng.uniform(0.1, 1.84)])
                - O
            )
            D /= np.linalg.norm(D)
            t = np.array([hit(o, O[None], D[None])[0] for o in B])
            o = B[t.argmin()]
            if not np.isfinite(t.min()):
                continue
            X = O + D * t.min()
            part = o['part'] or ('chest' if X[1] >= 0 else 'back')
            if part == 'helmet':
                e = (X - o['c']) / o['r3']
                if (e[1] > 0.6 and e[2] < 0.35) or e[2] < -0.2:
                    continue
            V = P - O
            ax = V @ D
            r = np.linalg.norm(V - ax[:, None] * D, axis=1)
            k = np.where(r < LENS / 2 + 0.035 * ax + 0.04)[0]
            ax, r = ax[k], r[k]
            L = np.linalg.norm(V[k], axis=1)
            w = V[k] / L[:, None]
            c = -(w * N[k]).sum(1)
            seen = c > 0.05
            for q in B:
                seen &= ~(hit(q, np.broadcast_to(O, w.shape), w) < L - 0.012)
            E = c / L**2 * seen * G[k] / REF
            y = np.bincount(idx[k], E * look(M, ax, r), len(parts)) / (np.pi * (VIEW / 2) ** 2)
            res[i, 1 if y.max() < READ else 0 if parts[y.argmax()] == part else 2] += 1
    return res / shots * 100, metres


def light(
    volts, drop, mw=3.4, ohm=330.0, baud=19200
):  # light at the lowest brightness that is read, against the least the gun needs
    lo, hi = (
        1e-9,
        0.1,
    )  # three LEDs in a row, a resistor, .1 V for the transistor and the wires
    for _ in range(80):
        i = (lo + hi) / 2
        lo, hi = (
            (lo, i) if i * ohm + 3 * (drop + 0.05 * np.log(i / 0.02)) + 0.1 > volts else (i, hi)
        )
    band = 2.17 * baud
    noise = np.sqrt(
        (
            4 * 1.38e-23 * 300 / 10e6
            + 2 * 1.6e-19 * 20e-9
            + (4.5e-9 * 2 * np.pi * 50e-12 * band) ** 2 / 3
        )
        * 1.57
        * band
    )
    glow = REF * mw * 1e-3 * i / 0.02 / np.pi * READ * through_foam(np.random.default_rng(1))[2]
    seen = np.pi * (LENS / 2) ** 2 * np.pi * (VIEW / 2) ** 2 * GLASS
    return (
        i,
        i * ohm / volts,
        glow * seen * 0.42 / (12 * noise),
    )  # .42 A/W: the photodiode with a filter; 12 times the noise


def show(way, n, free, shots=150):
    jobs = [(way, n, free, pose, seed, shots) for pose in ('aim', 'hang') for seed in range(1, 5)]
    with Pool() as p:
        R = p.map(trial, jobs)
    m = np.mean([r for r, _ in R], 0)
    metres = np.mean([x for _, x in R])
    print(
        f"{way} {' '.join(map(str, n))}, plates end {100 * free[0]:.0f} cm before a joint,",
        f"{metres:.1f} m of strip:",
    )
    print('    right part %.1f, nothing %.1f, another part %.1f shots in 100' % tuple(m.mean(0)))
    print('    right at ' + ', '.join(f'{d} m {v:.0f}' for d, v in zip(RANGE, m[:, 0])), flush=True)


if __name__ == '__main__':
    if len(sys.argv) > 1:
        show(sys.argv[1], [int(v) for v in sys.argv[2:8]], NEAR if 'near' in sys.argv else WIDE)
    else:
        show('line', [3, 2, 4, 3, 6, 2], WIDE)
        show('line', [3, 2, 4, 3, 6, 2], NEAR)
        show('line', [4, 4, 6, 5, 10, 2], WIDE)
        for v, name in ((4.8, 'four cells'), (4.4, 'nearly empty')):
            i, lost, k = light(v, 1.29)
            print(
                f'{name}, {v} V: {1e3 * i:.1f} mA, {100 * lost:.0f} % of power in the resistor,',
                f'{k:.1f} times the light needed',
            )
        print(f'the white foam lets {100 * through_foam(np.random.default_rng(1))[2]:.0f} % out')

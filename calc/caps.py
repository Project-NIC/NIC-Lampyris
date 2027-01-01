"""A little lens laid on the half ball of TSDP34156, air between them: how far the sensor then sees by the angle.

python3 caps.py
    a few seconds, needs numpy

Rays are followed through the lens and the half ball to the chip; the sizes are those of the sheet's drawing
(82667, 6.550-5169.01-4), the chip and the glass of its epoxy are guesses. Bare it comes out as the sheet's figure 11
up to 45 degrees, beyond that it sees less than the sheet says. A calculation, nothing is measured.
"""

import numpy as np

APEX, CENTRE, BALL, FRONT = 5.6, 3.1, 2.5, 3.9  # mm from the sensor's back: the half ball's top and centre, its radius
CHIP, DEPTH, EPOXY, PLASTIC = 1.8, 2.05, 1.55, 1.57  # mm, mm, and how much the two bend the light at 940 nm
RAYS, FIELD, ANGLES = 300000, 16, (0, 20, 30, 45, 60)
LENSES = {  # the curvature outside and inside, 1/mm, + bulging to the sky; the air, the thickness, the lens's radius, mm
    "bare": None,
    "a thin bubble, 0.5 mm all over": (1 / 3.3, 1 / 2.8, 0.2, 0.5, 3.2),
    "flat above, hollowed as the half ball": (0, 1 / 2.8, 0.2, 1.4, 2.7),
    "the best plate found, flat above, r 14 mm below": (-0.03, 0.07, 1.32, 0.93, 4.32),
}
unit = lambda v: v / np.linalg.norm(v, axis=1)[:, None]


def bend(d, n, a, b):  # the direction behind a surface and how much passes it
    c = -(d * n).sum(1)
    s = (a / b) ** 2 * (1 - c**2)
    t = np.sqrt(np.clip(1 - s, 0, 1))
    with np.errstate(all="ignore"):
        lost = (((a * c - b * t) / (a * c + b * t)) ** 2 + ((a * t - b * c) / (a * t + b * c)) ** 2) / 2
    return unit(a / b * d + (a / b * c - t)[:, None] * n), np.where((c > 0) & (s < 1), 1 - lost, 0)


def meet(p, d, top, curve, radius):  # where the rays meet a surface whose vertex is at the height top
    if abs(curve) < 1e-6:
        h, n, ok = p + d * ((top - p[:, 2]) / d[:, 2])[:, None], np.tile([0, 0, 1.0], (len(p), 1)), True
    else:
        r = 1 / abs(curve)
        c = np.array([0, 0, top - np.sign(curve) * r])
        b = ((p - c) * d).sum(1)
        q = b * b - ((p - c) ** 2).sum(1) + r * r
        h = p + d * (-b - np.sign(curve) * np.sqrt(np.clip(q, 0, None)))[:, None]
        n, ok = unit((h - c) * np.sign(curve)), (q > 0) & ((h - c)[:, 2] * np.sign(curve) > 0)
    return h, n, ok & (h[:, 0] ** 2 + h[:, 1] ** 2 < radius**2)


def gets(angle, lens):  # mm², of how much of the beam the light comes to the chip
    rng, a = np.random.default_rng(2), np.radians(angle)
    d = np.tile([np.sin(a), 0, -np.cos(a)], (RAYS, 1))
    u, v = (rng.random((2, RAYS)) - 0.5) * FIELD
    p = np.array([0, 0, APEX]) + np.c_[u * np.cos(a), v, u * np.sin(a)] - 30 * d
    steps = [(APEX, 1 / BALL, np.sqrt(BALL**2 - (FRONT - CENTRE) ** 2), 1, EPOXY)]
    if lens:
        out, inside, air, thick, radius = lens
        steps = [(APEX + air + thick, out, radius, 1, PLASTIC), (APEX + air, inside, radius, PLASTIC, 1)] + steps
    w = np.ones(RAYS)
    for top, curve, radius, x, y in steps:
        p, n, ok = meet(p, d, top, curve, radius)
        d, passed = bend(d, n, x, y)
        w = w * ok * passed
    q = p + d * ((DEPTH - p[:, 2]) / np.minimum(d[:, 2], -1e-9))[:, None]
    return np.nan_to_num(w * (np.abs(q[:, :2]).max(1) < CHIP / 2)).sum() / RAYS * FIELD**2


if __name__ == "__main__":
    front = gets(0, None)
    print("the reach in % of that of the bare sensor in front, at " + ", ".join(f"{a}°" for a in ANGLES))
    for name, lens in LENSES.items():
        print(f"    {name}: " + ", ".join(f"{100 * np.sqrt(gets(a, lens) / front):.0f}" for a in ANGLES))

"""A strip bent round the body, lit from its two straight ends: does the light get round the bend, how evenly it glows.

python3 bend.py
    a few seconds, needs numpy

The same rays as in plate.py, in a clear plate without paint, the white loose under it, bent hot into a part of a
cylinder. The LEDs stand along the straight ends, which run along the axis of the bend, so their strip stays straight. A calculation, nothing is measured.
"""

from multiprocessing import Pool

import numpy as np

from plate import EDGE, GAP, INDEX, LOSS, WINDOW
from plate import WHITE as BACK

RAYS, PARTS = 60000, 12
THICK, LONG = 0.003, 0.12  # m, the plate and its length between the lit ends
RADII = {"flat": 50.0, "belly": 0.14, "thigh": 0.085, "shin": 0.055, "forearm": 0.045, "wrist": 0.030, "sharp": 0.015, "a fold": 0.006}
ROUGH = (0.0, 0.1, 0.2)


def needed(index, thick):  # the smallest inner radius at which nothing of the light from an end leaves in the bend
    steepest = np.sqrt(1 - 1 / index**2)  # the cosine of the steepest ray inside
    return thick / (index * steepest - 1)


def glow(a):
    radius, rough = a
    rng = np.random.default_rng(1)
    r0, r1, span = radius, radius + THICK, LONG / (radius + THICK / 2)
    s, f = np.sqrt(rng.random(RAYS)), 2 * np.pi * rng.random(RAYS)
    d = np.c_[np.sqrt(1 - s * s), s * np.cos(f), s * np.sin(f)]  # along the bend, along the axis, outwards
    h = rng.uniform(-WINDOW / 2, WINDOW / 2, RAYS) + THICK / 2 + GAP * d[:, 2] / d[:, 0]
    light = 0.95 * ((h > 0) & (h < THICK))
    d[:, 1:] /= INDEX
    d[:, 0] = np.sqrt(1 - d[:, 1] ** 2 - d[:, 2] ** 2)
    r, at, out = r0 + h, np.zeros(RAYS), np.zeros(PARTS)

    def leave(k, share):
        np.add.at(out, np.minimum((at[k] / span * PARTS).astype(int), PARTS - 1), light[k] * share)

    k = np.flatnonzero(light)
    while len(k):
        u, w = d[k, 0], d[k, 2]
        flat = np.maximum(u * u + w * w, 1e-12)
        b = r[k] * w
        inner = b * b - flat * (r[k] ** 2 - r0 * r0)
        meets = (w < 0) & (inner > 0)
        go = np.where(meets, (-b - np.sqrt(np.maximum(inner, 0))) / flat, (-b + np.sqrt(np.maximum(b * b + flat * (r1 * r1 - r[k] ** 2), 0))) / flat)
        turn = np.arctan2(u * go, r[k] + w * go)
        end = (at[k] + turn > span) | (at[k] + turn < 0)
        if end.any():  # the way to the plane of that end
            left = np.where(turn > 0, span - at[k], -at[k])
            sine, cosine = np.sin(left), np.cos(left)
            to = r[k] * sine / np.where(abs(u * cosine - w * sine) < 1e-12, 1e-12, u * cosine - w * sine)
            go, turn = np.where(end, np.maximum(to, 0), go), np.where(end, left, turn)
        new = np.hypot(r[k] + w * go, u * go)
        d[k, 0], d[k, 2] = u * np.cos(turn) - w * np.sin(turn), u * np.sin(turn) + w * np.cos(turn)
        r[k], at[k] = np.clip(new, r0, r1), np.clip(at[k] + turn, 0, span)
        light[k] *= np.exp(-LOSS * go)
        e = k[end]
        light[e] *= EDGE
        d[e, 0] *= -1
        face, low = k[~end], meets[~end]
        r[face] = np.where(low, r0, r1)
        hit = ~low & (rng.random(len(face)) < rough)
        dot, plain, plow = face[hit], face[~hit], low[~hit]
        leave(dot, 0.5)
        light[dot] *= 0.5
        c, f = np.sqrt(rng.random(len(dot))), 2 * np.pi * rng.random(len(dot))
        d[dot] = np.c_[np.sqrt(1 - c * c) * np.cos(f), np.sqrt(1 - c * c) * np.sin(f), -c]
        steep = abs(d[plain, 2]) > np.sqrt(1 - 1 / INDEX**2)
        gone = plain[steep & ~plow]
        leave(gone, 0.95)
        light[gone] = 0
        light[plain[steep & plow]] *= BACK
        d[plain, 2] *= -1
        k = k[light[k] > 0.003]
    out = out + out[::-1]
    return out.sum() / 2 / RAYS, out.min() / max(out.max(), 1e-9), out[PARTS // 2] / max(out.mean(), 1e-9)


if __name__ == "__main__":
    for name, index in (("acrylic", 1.49), ("PETG", 1.57), ("polycarbonate", 1.58)):
        print(f"{name}: no light is lost in a bend with an inner radius of {1e3 * needed(index, 0.002):.0f} mm at 2 mm, {1e3 * needed(index, 0.003):.0f} at 3 mm")
    jobs = [(r, q) for r in RADII.values() for q in ROUGH]
    with Pool() as pool:
        got = dict(zip(jobs, pool.map(glow, jobs)))
    for name, r in RADII.items():
        said = "; ".join(f"{100 * q:.0f} % rough: out {100 * got[r, q][0]:.0f}, darkest {100 * got[r, q][1]:.0f}" for q in ROUGH[1:])
        print(f"{name}, {1e3 * r:.0f} mm: smooth lets out {100 * got[r, 0.0][0]:.0f} %; {said}")

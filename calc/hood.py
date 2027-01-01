"""The two lenses of a gun set back into the barrel: what the muzzle cuts off and when the sun shines on them.

python3 hood.py
    some seconds, needs numpy

The rays go backwards, from the hole before the photodiode out. The barrel is as wide inside as the front lens with
its rim. The sun is that of 50 degrees north from the morning to the evening, the gun is aimed level, by 8 degrees up or
down, to every side alike. A calculation, nothing is measured.
"""

import math

import lens
import numpy as np
from tube import RIM

D, F, d, f, z = lens.TUBE
HOLE, BARREL, R = lens.GUNS["rifle"], 35.0, D / 2 - RIM  # mm
DEEP = (0, 30, 50, 100, 150)  # mm
SUN = {"June": 23.4, "March and September": 0, "winter": -20}  # degrees, how high the sun is over the equator
rng = np.random.default_rng(4)


def rays(n=400000):  # where they leave the front lens, their slope, and whether they went through the small one
    def disc(r):
        q, a = np.sqrt(rng.random(n)) * r, 2 * np.pi * rng.random(n)
        return np.c_[q * np.cos(a), q * np.sin(a)]

    X, T = disc(HOLE / 2), disc((R + HOLE / 2) / F * 1.05)
    x = X + T * z
    r = np.hypot(*x.T)
    small = r < d / 2 - RIM
    T1 = np.where(small[:, None], T - x / f, T)
    x = x + T1 * (F - z)
    ok = (np.hypot(*x.T) < R) & (small | (r > d / 2))
    return x[ok], (T1 - x / F)[ok], small[ok]


def lit(deep, dec, n=4000):  # in how many of 100 directions the sun shines on the front lens
    lat, dec = math.radians(50), math.radians(dec)
    hour = np.radians(15 * rng.uniform(-3.5, 5, n))
    high = np.arcsin(np.sin(lat) * np.sin(dec) + np.cos(lat) * np.cos(dec) * np.cos(hour))
    high = high[high > math.radians(3)]
    side, up = rng.uniform(0, 2 * np.pi, len(high)), np.radians(rng.normal(0, 8, len(high)))
    off = np.arccos(np.cos(high) * np.cos(side) * np.cos(up) + np.sin(high) * np.sin(up))
    return 100 * np.mean((off < math.pi / 2) & (deep * np.tan(np.minimum(off, 1.57)) < BARREL / 2 + R))


if __name__ == "__main__":
    x, T, small = rays()
    for deep in DEEP:
        cut = np.hypot(*(x + T * deep).T) > BARREL / 2
        wide = [2 * np.percentile(np.hypot(*(x + T * deep)[k].T), 99.9) for k in (~small, small)]
        angle = math.degrees(math.atan((BARREL / 2 + R) / deep)) if deep else 90
        print(
            f"{deep} mm deep: the dot needs {wide[0]:.0f} mm at the muzzle, the cone {wide[1]:.0f}; cut off "
            f"{100 * cut[~small].mean():.1f} and {100 * cut[small].mean():.1f} %; no sun on the lens from {angle:.0f} "
            "degrees on; of 100 directions it shines on it in "
            + ", ".join(f"{name} {lit(deep, dec):.0f}" for name, dec in SUN.items())
        )

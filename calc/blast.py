"""A blast on the floor and a suit of plates with their sensors: how many parts of the body see it.

python3 blast.py
    some seconds, needs numpy; the body and its plates are those of pane.py, without hands and feet

The thing flashes all round, so its light falls alike on the whole plate, and the plate gathers nothing of it. A
calculation, nothing is measured.
"""

import os

os.environ["OMP_NUM_THREADS"] = "1"
from multiprocessing import Pool

import numpy as np
import pane
import plates as p
from howmany import SHEET

LEDS, FLUX = 33, 0.055  # SFH 4240, W at 100 mA, a usual piece (its sheet, version 1.5)
AHEAD = 0.018  # W/sr, the same right ahead: the tripwire mine has all its LEDs turned one way
NEEDS = pane.NEEDS  # W/m2 that TSDP34156 wants at the most for short flashes (82667 Rev. 1.8, the code XMP)
# W/sr any way, LEDs spread evenly round a ball; while an LED is lit, for so its maker reckons (82666, page 6)
LIGHT = LEDS * FLUX / 4 / np.pi
AT = 1, 2, 5, 8, 10, 15, 20  # m
MORE = {"100 mA an LED": 1, "200 mA": 1.9}  # the light by the current (SFH 4240, page 5)
MORE["200 mA, all the LEDs turned to the player"] = 1.9 * LEDS * AHEAD / LIGHT


def sees(body, P, N, W, K, at, gains, strong=1):  # the parts of the body whose sensors see it
    (straight, by), (near, home) = gains, pane.places(P, K, W)
    V = at - P
    far = np.linalg.norm(V, axis=1)
    w = V / far[:, None]
    c = (w * N).sum(1)
    light = np.where((c > 0) & (P[:, 2] > 0.02), strong * LIGHT / far**2 * c, 0)
    for b in body:
        light[p.hit(b, P + N * 0.012, w) < far] = 0
    mean = np.bincount(K, light) / np.bincount(K)
    return set(W[near][mean[home] * by + light[near] * straight >= NEEDS])


def gains():  # of the light on a bare sensor: right at the pocket, and all over the plate
    straight, by, _ = pane.reaches((pane.THICK, pane.DEEP, True, pane.FLAT))
    return pane.lobe(True, straight), pane.SEEN / np.pi * by


def job(a):
    pose, seed, g, strong = a
    rng, body = np.random.default_rng(seed), p.body(pose)
    suit = pane.suit(body)
    out = []
    for d in AT:
        for z in rng.uniform(0, 2 * np.pi, 20):
            out.append((d, len(sees(body, *suit, np.array([d * np.cos(z), d * np.sin(z), 0.05]), g, strong))))
    return out


if __name__ == "__main__":
    g = gains()
    with Pool() as pool:
        for name, strong in MORE.items():
            got = sum(pool.map(job, [(q, k, g, strong) for q in ("aim", "hang") for k in range(4)]), [])
            front = np.sqrt(strong * LIGHT / NEEDS * np.array((sum(g), 1)))
            said = (np.array([n for at, n in got if at == d]) for d in AT)
            said = (f"{d} m {100 * np.mean(n > 0):.0f} of 100 blasts, {n.mean():.1f} parts" for d, n in zip(AT, said))
            print(f"{name}, seen in front from {front[0]:.0f} m, by a bare sensor from {front[1]:.0f}: {'; '.join(said)}")

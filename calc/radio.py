"""The numbers of UWB: a message, the confirmations, the positions, more anchors than places. The timetable of the
cycle is in cycle.py.

python3 radio.py
    under a minute, needs numpy. A calculation, nothing is measured
"""

import math
import time
from multiprocessing import Pool

import numpy as np

HEAD = 2 + 1 + 1 + 2 + 1 + 4 + 2  # whose, operation, number, register, length, seal, the check
PLACES = 97 + 12  # of a cycle in which a tag may speak
HIGH, OFF, REACH = (
    4.0,
    0.3,
    35.0,
)  # m: how high the anchors hang, how far off each is at the worst, how far it hears
MAKER = 0.1  # m: what the maker of the chip gives in place of OFF (QM33110W)
LEAD = 7  # dB, by so much the nearer of two at once has to be stronger; Lobba, EWSN 2020, figure 9


def message(data, preamble=128, sfd=8):  # us on the air at 6.8 Mb/s, IEEE 802.15.4 HRP, PRF 64 MHz
    bits = 8 * data + 48 * math.ceil(8 * data / 330)  # Reed-Solomon adds 48 bits to every 330
    return (preamble + sfd) * 1.01763 + 21 * 1.02564 + bits * 0.12821


def hang(n, w):  # n anchors over a square of w metres
    q = w / 2
    if n == 5:
        return [(0, 0), (w, 0), (0, w), (w, w), (q, q)]
    a, b = {6: (2, 3), 9: (3, 3), 12: (3, 4), 16: (4, 4)}[n]
    return [(x, y) for x in np.linspace(0, w, a) for y in np.linspace(0, w, b)]


def place(job, m=6000):
    """Share of places heard by four anchors and more; the error in the plane, 95 of 100, m."""
    n, w, hidden, tall = job
    rng = np.random.default_rng(1)
    g = np.c_[np.array(hang(n, w), float), np.full(n, HIGH)]
    err = []
    for _ in range(m):
        v = np.r_[rng.uniform(0.5, w - 0.5, 2), tall] - g
        d = np.linalg.norm(v, axis=1)
        s = (rng.random(n) >= hidden) & (d < REACH)
        if s.sum() < 4:
            continue
        A = np.c_[v[s, :2] / d[s, None], np.ones(s.sum())]  # x, y and the time are sought
        if np.linalg.cond(A) <= 50:
            err.append(np.linalg.norm((np.linalg.pinv(A) @ rng.normal(0, OFF, s.sum()))[:2]))
    return job, 100 * len(err) / m, np.quantile(err, 0.95)


def share(i, j, n):  # which place an anchor of a grid has; from 16 up it is the other cycle
    if n <= 32:
        return i % 4 + 4 * (j % 4)
    u, v = (i + j) % 8, (i - j) % 8
    return u % 2 * 16 + u // 2 * 4 + v // 2


def reads(way, at, lead):  # from whom is each place read, of those who speak in it at once
    power, out = np.where(way > 0, 1 / np.maximum(way, 0.1) ** 2, 0), np.zeros(way.shape, bool)
    for k in np.unique(at):
        g = at == k
        rest = power[:, g].sum(1, keepdims=True) - power[:, g]
        out[:, g] = (
            (power[:, g] > 10 ** (lead / 10) * rest) & (way[:, g] <= REACH) & (way[:, g] > 0)
        )
    return out


def crowd(job, m=3000):
    """More anchors than places: how many others the worst one reads; tags confirmed, of 100."""
    a, b, lead = job
    rng = np.random.default_rng(1)
    i, j = (x.ravel() for x in np.meshgrid(range(a), range(b)))
    at = share(i, j, a * b)
    turns = 1 + at.max() // 16
    heard, soon, two = [], [], []
    for step in (4, 8, 15):  # m between the anchors
        g = np.c_[(i + 0.5) * step, (j + 0.5) * step]
        between = np.linalg.norm(g[:, None] - g, axis=2)
        r = reads(between, at, lead) & (at[:, None] != at)  # who speaks does not hear
        heard.append(r.sum(1).min())
        p = rng.uniform(0.5, np.array([a, b]) * step - 0.5, (m, 2))
        way = np.hypot(np.linalg.norm(p[:, None] - g, axis=2), HIGH - 1.7)
        for hidden in (0, 0.33, 0.5):
            r = reads(np.where(rng.random(way.shape) < hidden, 0, way), at, lead)
            each = [r[:, at // 16 == t].any(1) for t in range(turns)]
            soon.append(100 * np.mean(each))
            two.append(100 * np.any(each, 0).mean())
    return job, np.bincount(at).max(), min(heard), min(soon), min(two)


def solve(
    cycles=50,
):  # how long the server counts the positions of a full cycle, each from 16 anchors
    rng = np.random.default_rng(1)
    g = np.c_[np.array(hang(16, 45), float), np.full(16, HIGH)]
    p = np.c_[rng.uniform(1, 44, (PLACES, 2)), np.full(PLACES, 1.7)]
    r = np.linalg.norm(p[:, None] - g, axis=2) + 7 + rng.normal(0, 0.1, (PLACES, 16))
    t = time.perf_counter()
    for _ in range(cycles):
        x = np.tile([22.0, 22.0, 0.0], (PLACES, 1))
        for _ in range(6):
            v = np.c_[x[:, :2], np.full(PLACES, 1.7)][:, None] - g
            d = np.linalg.norm(v, axis=2)
            A = np.concatenate([v[..., :2] / d[..., None], np.ones((PLACES, 16, 1))], 2)
            At = A.transpose(0, 2, 1)
            x += np.linalg.solve(At @ A, At @ (r - d - x[:, 2:])[..., None])[..., 0]
    t = (time.perf_counter() - t) / cycles * 1000
    assert np.quantile(np.linalg.norm(x[:, :2] - p[:, :2], axis=1), 0.95) < 0.3
    print(f"{PLACES} positions, more than a cycle ever has, are counted in {t:.1f} ms by one core here")


if __name__ == "__main__":
    for n in (5, 9, 16):  # every anchor confirms all that it heard, so one that hears is enough
        print(
            f"{n:2d} anchors, a half of the ways hidden: {100 * (1 - 0.5**n):.1f} % confirmed at once"
        )
    solve()
    jobs = [
        (n, w, h, 1.7)
        for n, w in ((5, 15), (6, 20), (9, 30), (12, 35), (16, 45))
        for h in (0, 0.33, 0.5)
    ]
    jobs += [(9, 30, h, 0.1) for h in (0, 0.33, 0.5)]
    with Pool() as pool:
        for (n, w, h, tall), share, e in pool.map(place, jobs):
            what = "a helmet" if tall > 1 else "on the ground"
            print(f"{n:2d} anchors, {w} x {w} m, hidden {h:.2f}, {what}: {share:.0f} %, {e * MAKER / OFF:.2f} m, "
                  f"at the worst {e:.1f}")
        for (a, b, lead), once, least, one, two in pool.map(
            crowd, [(*g, lead) for g in ((8, 4), (8, 8), (16, 8)) for lead in (LEAD, 10)]
        ):
            print(
                f"{a * b:3d} anchors in 16 places, {once} at once, the nearer {lead} dB stronger: "
                f"each reads {least} others at least; confirmed in the next cycle {one:.1f} %, "
                f"in two {two:.1f} %"
            )

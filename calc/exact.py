"""How exact the position is: everything that spoils it, put together and taken away one by one.

The anchors hang over a hall, a tag on a helmet speaks once a cycle and every anchor stamps when it came. Each stamp is
off by the noise of the chip, by what is left of the anchor's clock, which goes by radio alone, by where the two antennas
look, by how strong the message was, by where the anchor truly hangs, and much more by a body in the way. The server
follows every player from cycle to cycle, and the more an anchor says that he is farther than the others do, the less it
counts, for a message through a body is always late.

    python3 calc/exact.py        under a minute, needs numpy. A calculation, nothing is measured
"""

import numpy as np

C = 0.299792458  # m in a nanosecond
HEAD = 1.7  # m, where the server takes the helmet to be
# one sigma of what spoils a stamp
# the chip's own noise, QM33110W Rev. B, table 18: single-sided ranging on channel 5 has a sigma of 1.6 cm, read off the
# plot; it is half the difference of two stamps, so one has 1.6 x sqrt(2) = 2.3 cm. Table 14 allows twice as much, 3 cm
NOISE = 0.08  # ns
# what is left of a clock that is followed by radio at 50 ms: 0.15 to 0.19 with the older DW1000, whose stamps have 0.15
# (Zhang, IEEE IoT J. 2024, table III; TALLA, IPIN 2019); it goes with the noise of the stamps, so some two thirds here
CLOCK = 0.11  # ns, a guess from those
TURN = 0.07  # m, by where the antennas look: 10 to 15 cm from one end to the other, a maker on Qorvo's forum
POWER = 0.03  # m, by how strong it comes: the whole ranging is within 6 cm after the calibration, table 14
HANG = 0.02  # m, where the anchor truly hangs, measured by a laser
LATE, SPREAD = 0.60, 0.26  # m, by how much a message through a body is late: arXiv 2104.11042, table III
DOUBT = 0.15  # m, by how much an anchor may say farther than the others and still count in full
HALLS = {  # wide, long, how many across and along, how high
    "16 x 24 m, 9 anchors, 5 m high": (16, 24, 3, 3, 5),
    "16 x 24 m, 16 anchors, 5 m high": (16, 24, 4, 4, 5),
    "30 x 30 m, 9 anchors, 4 m high": (30, 30, 3, 3, 4),
}


def anchors(w, l, a, b, h, edge=0.6):
    return np.array([(x, y, h) for x in np.linspace(edge, w - edge, a) for y in np.linspace(edge, l - edge, b)], float)


def follow(rng, hall, hidden, clock=CLOCK, head=HEAD, soft=True, players=400, cycles=96):
    """The error of every player in every cycle after the first second, cm: of 50 places in 100 and of 95."""
    w, l, *_ = HALLS[hall]
    g, dt, n = anchors(*HALLS[hall]), 1 / 16, players
    pos, way = rng.uniform(1, [w - 1, l - 1], (n, 2)), rng.uniform(0, 2 * np.pi, n)
    hang = rng.normal(0, HANG, len(g))
    x = np.c_[pos + rng.normal(0, 1, (n, 2)), np.zeros((n, 3))]  # where, how fast, when he spoke
    P = np.tile(np.diag([1.0, 1, 4, 4, 1e6]), (n, 1, 1))
    F = np.eye(5)
    F[0, 2] = F[1, 3] = dt
    jerk = 3.0**2  # m/s2, how he speeds up
    Q = np.zeros((5, 5))
    for k in (0, 1):
        Q[k, k], Q[k, k + 2], Q[k + 2, k], Q[k + 2, k + 2] = np.array([dt**4 / 4, dt**3 / 2, dt**3 / 2, dt**2]) * jerk
    quick = (NOISE * C) ** 2 + (clock * C) ** 2  # new in every cycle
    sd2, out = quick + TURN**2 + POWER**2 + HANG**2, []
    for c in range(cycles):
        if c % 8 == 0:  # he goes elsewhere, others stand in the way and the antennas look elsewhere
            way = way + rng.normal(0, 0.8, n)
            late = (rng.random((n, len(g))) < hidden) * np.maximum(0, rng.normal(LATE, SPREAD, (n, len(g))))
            look = rng.normal(0, np.hypot(TURN, POWER), (n, len(g)))
        step = pos + 2.0 * dt * np.c_[np.cos(way), np.sin(way)]
        out_ = (step < 1).any(1) | (step > [w - 1, l - 1]).any(1)
        way = np.where(out_, way + np.pi, way)
        pos = np.where(out_[:, None], pos, step)
        r = np.linalg.norm(np.concatenate([pos[:, None] - g[:, :2], np.full((n, len(g), 1), head) - g[:, 2:]], 2), axis=2)
        r = r + late + look + hang + rng.normal(0, quick**0.5, r.shape)
        x, P = x @ F.T, F @ P @ F.T + Q
        x[:, 4], P[:, 4, :], P[:, :, 4], P[:, 4, 4] = 0, 0, 0, 1e6
        I, y = np.linalg.inv(P), x.copy()
        for _ in range(6):
            v = np.concatenate([y[:, None, :2] - g[:, :2], np.full((n, len(g), 1), HEAD) - g[:, 2:]], 2)
            d = np.linalg.norm(v, axis=2)
            e = r - d - y[:, 4:]
            k = np.where(e > DOUBT, DOUBT / np.maximum(e, DOUBT), 1.0) if soft else np.ones_like(e)
            H = np.concatenate([v[..., :2] / d[..., None], np.zeros((n, len(g), 2)), np.ones((n, len(g), 1))], 2)
            A = I + np.einsum("nik,ni,nil->nkl", H, k / sd2, H)
            b = np.einsum("nik,ni,ni->nk", H, k / sd2, e) + np.einsum("nkl,nl->nk", I, x - y)
            y = y + np.linalg.solve(A, b[..., None])[..., 0]
        x, P = y, np.linalg.inv(A)
        if c >= 16:
            out.append(np.linalg.norm(x[:, :2] - pos, axis=1))
    return [100 * np.quantile(out, q) for q in (0.5, 0.95)]


if __name__ == "__main__":
    print("off by less than so many cm in 50 places of 100 and in 95")
    for hall in HALLS:
        print(hall)
        rng = np.random.default_rng(1)
        for hidden in (0, 0.15, 0.3, 0.5):
            a = follow(rng, hall, hidden)
            b = follow(rng, hall, hidden, soft=False)
            print(f"  {100 * hidden:3.0f} of 100 anchors behind a body: {a[0]:3.0f} {a[1]:4.0f}   if all count the same: {b[0]:3.0f} {b[1]:4.0f}")
        a, b, c = follow(rng, hall, 0.15, head=1.1), follow(rng, hall, 0.15, clock=0.0), follow(rng, hall, 0.15, clock=1.0)
        print(f"  15 of 100: he crouches, 1.1 m: {a[0]:.0f} {a[1]:.0f};  perfect clocks: {b[0]:.0f} {b[1]:.0f};  off by 1 ns: {c[0]:.0f} {c[1]:.0f}")
    NOISE, CLOCK = 0.15, 0.17
    a, b = (follow(np.random.default_rng(1), next(iter(HALLS)), h, clock=CLOCK) for h in (0, 0.15))
    print(f"the first hall with the older DW1000: {a[0]:.0f} {a[1]:.0f}, with 15 of 100 behind a body {b[0]:.0f} {b[1]:.0f}")

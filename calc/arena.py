"""An example of an arena with partitions: where do enough anchors see and hear a player?

python3 arena.py
    under a minute, needs numpy. A calculation, nothing is measured

The plan is ours, after built arenas (iCOMBAT, Arena Designs, pages 11 and 14): two starts in
opposite corners, booths of boards with two ways out, streets between them. The boards are of
19 mm (Laserventure, Arena Construction Notes); plywood is the worst of those named there. What a
board takes away: ITU-R P.2040-4, table 3, equations 43b and 44. How far an anchor hears and how
far off it is, radio.py says. Guesses: partitions 2.4 m high, a helmet at 1.7 m, a child's at
1.2 m. Not counted: crates, the players' bodies, a second floor.
"""

from multiprocessing import Pool

import numpy as np
from radio import OFF, REACH

W, L = 16.0, 24.0  # m, the small hall
BOARD, THICK = 1.22, 0.019  # m, how wide and how thick a board is
TALL, GROWN, CHILD = 2.4, 1.7, 1.2  # m: a partition, a grown player's helmet, a child's
WOOD = {"chipboard": (2.58, 0.0217, 0.78), "plywood": (2.71, 0.33, 0.0)}
F = 6.4896  # GHz, channel 5
EDGE = 0.6  # m, an anchor from the walls


def across(x1, x2, y):
    return (x1, y, x2, y)


def along(x, y1, y2):
    return (x, y1, x, y2)


def booth(x, y, there):
    """A square of eight boards from its left upper corner: north, south, west, east, two each."""
    a, b, c, d = x + BOARD, x + 2 * BOARD, y + BOARD, y + 2 * BOARD
    boards = {
        "n1": across(x, a, y),
        "n2": across(a, b, y),
        "s1": across(x, a, d),
        "s2": across(a, b, d),
        "w1": along(x, y, c),
        "w2": along(x, c, d),
        "e1": along(b, y, c),
        "e2": along(b, c, d),
    }
    return [boards[k] for k in there.split()]


HALF = (
    [across(1.4, 4.6, 3.6), along(4.6, 1.5, 3.6)]  # the start, in a corner
    + booth(6.6, 1.5, "n1 n2 w2 s1 s2 e1")
    + [along(11.2, 0.0, 1.8), across(12.7, 15.1, 2.7), along(13.9, 2.7, 4.0)]
    + booth(1.3, 5.4, "n1 w1 w2 s2 e1 e2")
    + booth(6.1, 5.7, "n1 n2 e2 s1 w1 w2")
    + [across(4.88, 6.1, 5.7), along(7.32, 8.14, 9.36)]
    + booth(10.7, 5.4, "n2 e1 e2 s1 s2 w1")
    + [across(14.7, 16.0, 7.0), across(0.0, 2.3, 9.6), along(2.3, 9.6, 10.8)]
    + [along(12.4, 9.9, 11.4), across(12.4, 13.6, 9.9)]
)
MIDDLE = [
    across(6.2, 8.6, 10.8),
    across(7.4, 9.8, 13.2),
    along(6.2, 10.8, 12),
    along(9.8, 12, 13.2),
]
WALLS = HALF + [(W - c, L - d, W - a, L - b) for a, b, c, d in HALF] + MIDDLE  # the rest: turned
CRATES = [(9.6, 4.6, 10.5, 5.2), (3.6, 9.0, 4.8, 9.6), (14.7, 8.8, 15.6, 9.7), (0.3, 4.9, 1.1, 5.7)]
CRATES += [(W - c, L - d, W - a, L - b) for a, b, c, d in CRATES]


def hall(nx=1, ny=1):
    """The plan so many times beside and below itself: its size, the partitions, the crates."""
    moves = [(i * W, j * L) for i in range(nx) for j in range(ny)]
    more = [
        [(a + x, b + y, c + x, d + y) for x, y in moves for a, b, c, d in r]
        for r in (WALLS, CRATES)
    ]
    return nx * W, ny * L, *more


def hang(wide, deep, a, b, edge=EDGE):
    """The anchors evenly: a across, b along, the outer ones that far from the walls."""
    xs, ys = np.linspace(edge, wide - edge, a), np.linspace(edge, deep - edge, b)
    return [(x, y) for y in ys for x in xs]


def places(plan, step, near=0.25):
    """Where a head can be: that far at least from every wall, partition and crate, m."""
    wide, deep, walls, crates = plan
    xs, ys = np.arange(near, wide - near + 1e-9, step), np.arange(near, deep - near + 1e-9, step)
    x, y = np.meshgrid(xs, ys)
    ok = np.ones(x.shape, bool)
    for x1, y1, x2, y2 in walls + crates:
        ok &= np.hypot(np.clip(x, x1, x2) - x, np.clip(y, y1, y2) - y) >= near
    return np.c_[x[ok], y[ok]]


def board(angle, wood):
    """What a board takes away at an angle from its normal, dB; the worse polarisation."""
    eps, c, d = WOOD[wood]
    e = eps - 17.98j * c * F**d / F
    s, k = np.sin(angle), np.cos(angle)
    root = np.sqrt(e - s * s)
    q = 2 * np.pi * THICK * F / 0.299792458 * root
    out = []
    for r in ((k - root) / (k + root), (e * k - root) / (e * k + root)):
        t = (1 - r * r) * np.exp(-1j * q) / (1 - r * r * np.exp(-2j * q))
        out.append(-20 * np.log10(np.abs(t)))
    return np.maximum(*out)


def way(p, tall, anchor, high, walls, wood="chipboard"):
    """From every place to an anchor: the boards in the way, and the reserve of the radio, dB."""
    n, loss = np.zeros(len(p), int), np.zeros(len(p))
    d = np.array(anchor) - p
    far = np.sqrt((d**2).sum(1) + (high - tall) ** 2)
    for x1, y1, x2, y2 in walls:
        k = 0 if x1 == x2 else 1  # it is crossed in x, or in y
        at, lo, hi = (x1, y1, y2) if k == 0 else (y1, x1, x2)
        with np.errstate(divide="ignore", invalid="ignore"):
            t = (at - p[:, k]) / d[:, k]  # the share of the way where it stands
            side = p[:, 1 - k] + t * d[:, 1 - k]
            hit = (t > 0) & (t < 1) & (side > lo) & (side < hi) & (tall + t * (high - tall) < TALL)
        n += hit
        if hit.any():
            loss[hit] += board(np.arccos(np.minimum(np.abs(d[hit, k]) / far[hit], 1)), wood)
    return n, 20 * np.log10(REACH / far) - loss


def look(job):
    """Places seen directly by four, places with a position, of 100; its error, 95 of 100, m."""
    (nx, ny), (a, b), high, tall, wood, edge = job
    plan = hall(nx, ny)
    p = places(plan, 0.1 * max(nx, ny))
    g = hang(*plan[:2], a, b, edge)
    ways = [way(p, tall, q, high, plan[2], wood) for q in g]
    n, more = np.array([w[0] for w in ways]).T, np.array([w[1] for w in ways]).T
    v = np.c_[p, np.full(len(p), tall)][:, None] - np.c_[g, np.full(len(g), high)]
    v /= np.linalg.norm(v, axis=2)[..., None]
    v[..., 2] = 1  # x, y and the time are sought, the height is known
    v *= (more >= 0)[..., None]
    m = v.transpose(0, 2, 1) @ v
    ok = ((more >= 0).sum(1) >= 4) & (np.linalg.cond(m) <= 50**2)
    noise = np.random.default_rng(1).normal(0, OFF, (ok.sum(), len(g), 1))
    e = (np.linalg.inv(m[ok]) @ v[ok].transpose(0, 2, 1) @ noise)[:, :2, 0]
    e = np.quantile(np.linalg.norm(e, axis=1), 0.95)
    return job, 100 * ((n == 0).sum(1) >= 4).mean(), 100 * ok.mean(), e


HIGH = (2.7, 3.2, 4.0, 5.0, 6.0, 8.0)  # m, the anchors under the ceiling
HALLS = (((1, 1), (3, 3)), ((1, 1), (4, 4)), ((2, 1), (4, 3)), ((2, 2), (4, 4)))

if __name__ == "__main__":
    for wood in WOOD:
        r = board(np.radians([0, 45, 60, 75]), wood)
        print(f"a board of {wood}, at 0, 45, 60 and 75 deg:", *(f"{v:.1f}" for v in r), "dB")
    kinds = ((GROWN, "chipboard"), (CHILD, "chipboard"), (GROWN, "plywood"))
    jobs = [(h, s, z, t, w, EDGE) for h, s in HALLS for t, w in kinds for z in HIGH]
    jobs += [(*HALLS[0], z, GROWN, "chipboard", 3.0) for z in HIGH]
    with Pool() as pool:
        r = {x[0]: x[1:] for x in pool.imap_unordered(look, jobs)}
    for h, s in HALLS:
        wide, deep = hall(*h)[:2]
        print(f"\n{wide:.0f} x {deep:.0f} m, {s[0] * s[1]} anchors under", *HIGH, "m")
        for t, wood in kinds:
            v = [r[(h, s, z, t, wood, EDGE)] for z in HIGH]
            if wood == "chipboard":
                print(f"  helmet {t} m, four see it directly:", *(f"{x[0]:3.0f}" for x in v), "%")
            print(f"  helmet {t} m, {wood}, it has a place:", *(f"{x[1]:3.0f}" for x in v), "%")
            print("    off by less than, in 95 of 100:", *(f"{x[2]:.1f}" for x in v), "m")
    v = [r[(*HALLS[0], z, GROWN, "chipboard", 3.0)] for z in HIGH]
    print("\nnine anchors 3 m from the walls: off by", *(f"{x[2]:.1f}" for x in v), "m")

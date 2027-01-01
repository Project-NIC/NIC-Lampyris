"""How many sensors a suit needs, and whether a lens of 180 degrees over each would help.

python3 howmany.py
    under a minute, needs numpy; the body and the gun are those of sensors.py, one flash a shot

A calculation, nothing is measured. The body has no hands and no feet, so the nine sensors on each of them are not in it.
sensors.py takes a sensor as better from the side than its sheet does; here both are told. No lens gathers more light than comes: one that sees 180 degrees alike gives it up in front.
"""

import os

os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
import sensors as s
from multiprocessing import Pool

NINE = dict(s.EACH)
EACH = {  # as EACH of sensors.py
    "nine on a piece": NINE,
    "sixteen on a part": {0: (2, 4), 1: (2, 4), 2: (2, 4), 3: (2, 4), 4: (4, 8), 5: (6, 13)},
    "twelve on a part": {0: (2, 3), 1: (2, 3), 2: (2, 3), 3: (2, 3), 4: (4, 6), 5: (4, 10)},
    "eight on a part": {0: (1, 4), 1: (1, 4), 2: (1, 4), 3: (1, 4), 4: (2, 8), 5: (3, 6)},
}
REACH = [1, 0.96, 0.84, 0.71, 0.57, 0.45, 0.35, 0.24, 0.13, 0]  # every 10 degrees (82667 Rev. 1.8, figure 11)
SHEET = lambda c: np.interp(np.degrees(np.arccos(np.clip(c, 0, 1))), range(0, 91, 10), REACH) ** 2
SIGHTS = {
    "by the sheet": SHEET,
    "a lens of 180 degrees that loses nothing, which there is not": lambda c: np.ones_like(c),
    "a lens of 180 degrees with the light that there is": lambda c: np.full_like(c, 0.21),  # the mean of SHEET
}


def shoot(name, each, sight, far=35):  # far: m, how far the gun reaches; sensors.py has 35
    s.EACH, s.SIGHT = each, sight
    jobs = [(None, 2, (far / 20) ** 2, pose, seed, 50, 0.0) for pose in ("aim", "hang") for seed in range(1, 13)]
    with Pool() as pool:
        got = pool.map(s.run, jobs, chunksize=1)
    o, b = 100 * np.mean([r[1] for r in got], 0), 100 * np.mean([r[2] for r in got])
    print(
        f"{name}: {np.mean([r[3] for r in got]) / 0.95:.0f} in the model; of 100 shots right {o[:, 1].mean():.0f}, "
        f"another part {o[:, 3].mean():.0f}, nothing {o[:, 0].mean():.0f}; nothing at "
        + ", ".join(f"{d} m {x:.0f}" for d, x in zip(s.RANGE, o[:, 0]))
        + f"; 15 to 35 cm beside counts {b:.0f}"
    )


if __name__ == "__main__":
    plain = s.SIGHT
    for name, each in EACH.items():
        shoot(name, each, plain)
    for name, sight in SIGHTS.items():
        for far in (35, 50):
            shoot(f"{name}, a gun of {far} m", NINE, sight, far)

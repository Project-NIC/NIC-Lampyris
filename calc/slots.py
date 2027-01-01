"""The cycle of the light, whoever shines: how many devices have room beside so many people.

python3 slots.py                 at once
python3 slots.py 19040 16        how many frames of a suit a gun reads at that speed and so many looks a bit
    some seconds, needs numpy

The light, the sun and the gun of the second are those of front.py, its converter ADS8864. A calculation, nothing is
measured.
"""

import sys
from multiprocessing import Pool

from windows import BAUD, BITS, PLAYERS, WINDOWS

CYCLE = 2 * BITS * WINDOWS  # half bits of a device in a cycle; so long is a bit of a suit
DEVICE, SUIT = 2 * BITS, 11  # of those: the window of a device, or of a gun that shines; the frame of a suit
MOST = 400e3  # looks a second of ADS8864


def reads(fast, looks):
    import math

    import marks
    import numpy as np

    marks.BAUD, marks.LOOKS = fast, looks
    marks.T = np.arange(marks.NUMBERS * marks.BITS * looks) / looks
    import eye
    import front

    least, sun = eye.lit() * eye.LEAST_SEEN, eye.SUN * eye.WHITE / math.pi * eye.VIEW * eye.USUAL
    jobs = [
        ((front.ADS8864, 1), ((t, s), least * s, sun, 0, t, 3, 1000 * q + 507, 20))
        for t in (60, 200) for s in (1, 0.7) for q in range(10)
    ]  # fmt: skip
    got = {}
    with Pool() as pool:
        for (_, key), good in pool.imap_unordered(front.job, jobs):
            got[key] = got.get(key, 0) + good
    for (turn, share), good in sorted(got.items()):
        how = f"{share} of the weakest light, {turn} degrees a second"
        print(f"{fast} Bd, {looks} looks: {good / 2:.0f} frames of 100 at {how}")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        reads(int(sys.argv[1]), int(sys.argv[2]))
        sys.exit()
    for name, each in (("the gun shines", DEVICE), ("the suit shines", SUIT)):
        said = ", ".join(f"{n}: {(CYCLE - n * each) // DEVICE}" for n in (PLAYERS, 53, 40, 16))
        print(f"{name}: of the {CYCLE} half bits of a cycle a person has {each}, a device {DEVICE}; devices beside {said}")
    print(f"{BAUD} Bd and {2 * BAUD}, at most {MOST / 2 / BAUD:.1f} looks a bit of a suit; a bit {1e6 / BAUD:.0f} us")

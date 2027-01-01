"""The windows of the light: how long a shot waits for its own, how many shots hit a player who runs, and
how exactly everything keeps the time.

python3 windows.py
    under a minute, needs numpy

The gun stays where it was when its trigger was pulled, and the player runs across meanwhile. One flash
a shot; where the gun shines, the part of which the most sensors see it counts. A calculation, nothing is
measured.
"""

import lens
import numpy as np
import sensors  # sets one thread for numpy
from multiprocessing import Pool

CYCLE, WINDOWS = 62.5, 85  # ms, one of UWB; how many people and devices can shine in it, one after another
CODE, BITS = 5, 7  # bits of a code, and with the dark one on each side
BAUD = round(WINDOWS * BITS * 1e3 / CYCLE)  # Bd, 85 x 7 x 16 = 9520: just what the windows need
PERIODS = 6  # of the carrier in a bit, the least that TSDP34156 takes
CARRIER = PERIODS * BAUD  # Hz; the sensor is tuned to 57 600
TICK = 16e6  # Hz, of the timers of the nRF52833
PLAYERS = 56  # at the most, by the numbers over UWB
SPEED = 3.0  # m/s, a run among partitions
TURNS = (8, 16)  # a second
lens.RANGE = sensors.RANGE  # m, 1 to 20
# How exactly everything keeps the time; ISP3080-UX is the module with UWB, its sheet R7
CRYSTAL = 40  # ppm, its 32 MHz crystal at the worst (2.5); the anchor's may be off as much the other way
AVERAGE = 20  # ppm, a common crystal: a guess
KEPT = 1  # ppm, what is left when the program has learnt how fast its crystal runs: a guess
STEP = 1 / 16  # us, of the processor's timer; it catches the radio's interrupt (2.10) without the program
FLIGHT = 35 / 299.8  # us, from the farthest anchor that is heard
CABLES = 0.2  # us, the PPS from the helmet to a wrist (suit/main-unit/README.md)
SHORT = 1.0  # us, the short-range radio from the wrist to the gun: a guess, to be tried


def hits(job):  # of 100 shots at him, how many hit any part of him
    way, away, seed, pose = job
    if way == "gun":
        out = sensors.run((None, 2, 3, pose, seed, 80, away))[1]
        return 100 * (1 - out[:, 0].mean())
    got = lens.trial((pose, seed, False, 32, away))[1]
    return 100 * np.mean(got[:, 2 + list(lens.GUNS).index("rifle")] > 0)


def apart(dark):  # how far two things may be from each other in time, us
    counts = KEPT * CYCLE / 1e3  # by its own crystal from one message to the next
    own = STEP + FLIGHT + counts
    wrist = own + CABLES + 2 * STEP + counts
    gun = wrist + SHORT + STEP + counts
    assert 2 * gun < dark
    print(
        f"it keeps the time within: with UWB of its own {own:.1f} us, a wrist {wrist:.1f}, a gun by the "
        f"wrist {gun:.1f}; two neighbours at the worst {2 * gun:.1f} apart, dark between them {dark:.0f}"
    )
    print(
        f"a crystal left alone runs {2 * CRYSTAL * CYCLE / 1e3:.0f} us off in a cycle at the worst and "
        f"{2 * CRYSTAL} in a second, {2 * CRYSTAL * BAUD / 1e6:.1f} of a bit"
    )


def ticks():  # the same in whole ticks of a processor's timer, that three counters can keep it
    period = int(TICK / CARRIER)
    bit = period * PERIODS
    whole = bit * BITS * WINDOWS
    print(
        f"by a timer of {TICK / 1e6:.0f} MHz: a period {period} ticks, a bit {bit}, a window {bit * BITS}, "
        f"{WINDOWS} windows {whole} of the {TICK * CYCLE / 1e3:.0f} of a cycle, "
        f"{(TICK * CYCLE / 1e3 - whole) / TICK * 1e6:.0f} us are left; "
        f"so really {TICK / bit:.0f} Bd and {TICK / period / 1e3:.2f} kHz"
    )


if __name__ == "__main__":
    code = 1e3 * CODE / BAUD
    apart(1e3 * (CYCLE / WINDOWS - code))
    print(f"{WINDOWS} windows of {BITS} bits sixteen times a second: {BAUD} Bd, the carrier {CARRIER / 1e3:.2f} kHz")
    print(f"a code of {CODE} bits: {CODE * PERIODS} periods, {code:.2f} ms; a window {CYCLE / WINDOWS:.3f} ms")
    ticks()
    print("devices beside so many players: " + ", ".join(f"{n}: {WINDOWS - n}" for n in (PLAYERS, 53, 40)))
    for turns in TURNS:
        turn = 1e3 / turns
        print(
            f"{turns} turns a second: a shot waits {turn / 2:.0f} ms, {turn:.1f} at the most, and he gets "
            f"{SPEED * turn / 10:.0f} cm away"
        )
    away = [0.0] + [SPEED / t for t in TURNS]
    jobs = [(w, a, q, p) for w in ("gun", "suit") for a in away for q in range(1, 9) for p in ("aim", "hang")]
    with Pool() as pool:
        got = np.array(pool.map(hits, jobs, chunksize=1)).reshape(2, len(away), -1).mean(2)
    for way, row in zip(("the gun shines", "the suit shines, a rifle"), got):
        still, *run = row
        print(f"{way}: of 100 shots hit him standing {still:.0f}, running", end=" ")
        print(", ".join(f"{h:.0f} with {t} turns" for h, t in zip(run, TURNS)))

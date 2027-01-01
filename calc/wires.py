"""How much of the STM32H523 on a part of the body the reading of its sensors takes: the 27 of an arm or a leg on
two ports, and 32, the most that a part bears, with five on a third; 24 looks a bit, wires.c run on an emulated core as in load.py (STM32H563 has the same
one).

python3 wires.py
    some seconds; needs what load.py needs

All the sensors are read in every window, whether something shines or not; where nothing does, it is sooner done.
They are at the worst corners of their sheet (reader.py). The looks go into two lines of 17 windows, a fifth of a
cycle; one is filled while the other is searched. A calculation: how the ports are copied into them, is not in it, and
nothing is measured on a real chip.
"""

import math
import random

import load
import numpy as np
from reader import BIT, DARK, DEVICE, LOOKS, PERSON, SIZE, sensor
from windows import BAUD, WINDOWS

WINDOW, LINE, AT = round(SIZE * LOOKS), 17, 0x6A08  # looks in a window; windows in a line; the bits of port B without a sensor
# the windows whose light falls on all the sensors, every turn, and how many times every wire jerks in each
CASES = ([], 0), ([5], 0), (range(0, 80, 10), 0), (range(WINDOWS), 0), (range(WINDOWS), 40)


def line(rng, WIRES, codes, jerks=0):  # what the ports give in a turn, and what is to be read from it
    mine = [w for w in range(32) if WIRES == 32 or not AT << 16 >> w & 1]
    full = sum(1 << w for w in mine)
    port, want = np.full(WINDOWS * WINDOW + 400, 0xFFFFFFFF, np.uint32), np.zeros((WINDOWS, 2), np.uint32)
    for w in mine:
        for a, b in sensor(rng, [(n * SIZE + DARK, c) for n, c in codes.items()], True):
            port[max(0, math.ceil(a * LOOKS)) : max(0, math.ceil(b * LOOKS))] &= ~np.uint32(1 << w)
    for _ in range(jerks * WINDOWS * WIRES):  # a wire jerks for one look or two
        w, i = rng.choice(mine), rng.randrange(WINDOWS * WINDOW)
        port[i : i + rng.randrange(1, 3)] ^= np.uint32(1 << w)
    for n, c in codes.items():
        want[n, (PERSON, DEVICE).index(c)] = full
    return port, want


if __name__ == "__main__":
    core, model, (clock,) = load.CHIPS["STM32H563"]
    chip, rng = load.Chip(core, model, "wires.c"), random.Random(3)
    for wires, ports in ((27, 2), (32, 3)):
        print(
            f"{wires} sensors on {ports} ports, {BAUD * BIT * LOOKS} looks a second; two lines of {LINE} windows for each "
            f"port, two bytes a look: {2 * LINE * WINDOW * 2 * ports} bytes; a line is full in "
            f"{LINE * WINDOW / (BAUD * BIT * LOOKS) * 1e3:.1f} ms"
        )
        for shine, jerks in CASES:
            port, want = line(rng, wires, {n: rng.choice((PERSON, DEVICE)) for n in shine}, jerks)
            chip.used = 0
            low, x = (port & 0xFFFF).astype(np.uint16), port >> 16
            a, b = chip.put(low), chip.put((x & (0xFFFF ^ AT)).astype(np.uint16) if ports == 3 else x.astype(np.uint16))
            third = (x >> 3 & 1) << 1 | (x >> 9 & 1) << 6 | (x >> 13 & 1) << 7 | (x & 0x800) | (x >> 14 & 1) << 12
            third = [chip.put(third.astype(np.uint16))] if ports == 3 else []
            out = chip.put(np.zeros(WINDOWS * 2, np.uint32))
            _, cycles, _ = chip.call("part32" if third else "part", a, b, *third, WINDOWS, out)
            got = np.frombuffer(bytes(chip.uc.mem_read(out, WINDOWS * 8)), np.uint32).reshape(WINDOWS, 2)
            wrong = sum(int(x).bit_count() for x in (got ^ want).ravel())
            print(
                f"    {len(shine)} windows shine at all, {jerks} jerks in each: {wrong} read wrong of {WINDOWS * wires}, "
                f"{cycles:,} cycles a turn, {100 * cycles * 16 * load.MORE / clock:.1f} % at {clock / 1e6:.0f} MHz"
            )

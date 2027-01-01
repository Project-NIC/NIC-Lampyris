"""A board on every part of the suit: how much data goes by its cable, a source of its own for its LEDs, and what the
flashes do to the cable.

python3 feed.py
    some seconds, needs numpy

The leg is reckoned, for it has the most LEDs. A calculation, nothing is measured.
"""

import math

import marks
import numpy as np

FRAME = 2 + 6 + 32 + 4 + 2  # bytes: its start and length, the head, the data, the seal, the check (RADIO.md)
LEDS, LEG = 1070, 225  # tools/light.py
AMP, VOLT = 0.020, 1.29  # A and V of an LED of 940 nm (lens.py)
SPREAD, SLOPE = 0.05, 0.05  # V: a class of XL-2835IR-T202 is 0.1 V wide; how its voltage goes with the current
CELLS, GOOD = 6.4, 0.88  # V; what the converter makes of what it takes, a guess
WIRE, CONTACT, FUSE = 1.5 * 0.134, 0.03, 0.15  # ohm: AWG 26, one contact, the fuse with the coil
LIT = (1, 4, 9)  # the bits of a window in which a part shines
STRIPS = (("bought, 120 LEDs a metre", 0.7), ("bought, 240", 1.1), ("made to measure", 1.4))  # A of an arm or a leg at 6 V
LOW = 5.6  # V of cells nearly empty
WAYS = (
    ("2.2 uH, 1000 uF ordinary", 2.2e-6, 1e-3, 0.35),
    ("2.2 uH, two of 470 uF polymer", 2.2e-6, 940e-6, 0.01),
    ("100 uH, the same", 100e-6, 940e-6, 0.01),
    ("1000 uH, the same", 1e-3, 940e-6, 0.01),
)


def current(volts, own, ohm):  # A, of one LED behind its resistor
    lo, hi = 1e-9, 1.0
    for _ in range(80):
        i = math.sqrt(lo * hi)
        lo, hi = (lo, i) if own + SLOPE * math.log(i / AMP) + i * ohm > volts else (i, hi)
    return i


def peak(coil, farad, esr, take):  # A, the most that goes by the cable during a window
    dt, i, v, most = 1e-7, 0.0, CELLS, 0.0
    loop = 2 * (WIRE + 2 * CONTACT) + FUSE
    for k in range(int(6 / marks.BAUD / dt * 4)):
        load = take if int(k * dt * marks.BAUD) in LIT else 0.0
        i += (CELLS - i * loop - v - esr * (i - load)) / coil * dt
        v += (i - load) / farad * dt
        most = max(most, i)
    return most


if __name__ == "__main__":
    speed = lambda frames, more=0: frames * (FRAME + more) * 10 * 16 / 1e3
    print(
        f"kbit/s at the most, one way: the helmet with all the orders of the server {speed(16):.0f}, with those for "
        f"the suit {speed(2):.0f} there and {speed(3):.0f} back; a wrist {speed(2):.0f}; a part with sensors, lit by "
        f"all the 64 numbers {speed(1, 192):.0f}; one that shines {speed(1):.0f}; the longest message takes "
        f"{FRAME * 10 / 250:.1f} ms at 250 000 Bd, a program of 512 KB {512 * 1024 * 10 / 250e3:.0f} s"
    )
    for ohm in (0, 4.7, 10):
        volts = VOLT + AMP * ohm
        a, b = (1e3 * current(volts, VOLT + s, ohm) for s in (SPREAD, -SPREAD))
        print(f"{ohm} ohm at every LED: {a:.0f} to {b:.0f} mA in one class of them")
    volts = VOLT + AMP * 10
    take = LEG * AMP * volts / GOOD / CELLS
    whole = take * LEDS / LEG
    print(f"at 20 mA: the leg {LEG * AMP:.1f} A at {volts:.1f} V; from the cells {take:.1f}, the suit {whole:.1f}")
    for name, *a in WAYS:
        i = peak(*a, take)
        print(
            f"    {name}: {i:.2f} A by the leg's cable, its ground moves by {i * (WIRE + 2 * CONTACT):.2f} V; "
            f"the suit {i * LEDS / LEG:.1f} A"
        )
    print(f"with the strips of 6 V and cells of {LOW} V, by the cable of an arm or a leg, its board having 2.2 uH and 20 uF:")
    CELLS = LOW
    for name, amps in STRIPS:
        take = amps * 6 / GOOD / CELLS
        alone, whole = peak(2.2e-6, 20e-6, 0.005, take), peak(2.2e-6, 960e-6, 0.01, take)
        print(f"    {name}: it takes {take:.1f} A for a blink; alone {alone:.1f} A by the cable, with two of 470 uF {whole:.2f}")
    print(f"    at switching on they are charged from 7.2 V in {960e-6 * 7.2 / 0.74 * 1e3:.0f} ms by a fuse that gives 0.74 A")

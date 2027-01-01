"""How long three LiFePO4 cells charge over the magnetic connector, what the tower may take, the
heat of the transistors that part its cells, and the turns of its radars.

Nothing is measured. The connector lets 1 A in; what the charger passes on is a guess.
"""

from math import log10, pi, sin

CELLS, NOMINAL, FULL, EMPTY = 3, 3.2, 3.6, 2.8  # V a cell
PASSED, USED = 0.9, 0.9  # of what comes in; of the cells, a tenth stays as a reserve

volts = CELLS * NOMINAL
print(f"three cells: {volts:.1f} V, {CELLS * FULL:.1f} V full, {CELLS * EMPTY:.1f} V empty")
for ah in (6, 13, 20):
    hours = ", ".join(f"{volts * ah / (v * PASSED):.0f} h from {v} V" for v in (12, 9, 5))
    day = ", ".join(f"{USED * volts * ah / h:.1f} W for {h} h" for h in (6, 8, 10, 12))
    print(f"{ah} Ah, {volts * ah:.0f} Wh: full in {hours}; may take {day}")

# The current from the cells and the heat of the guard's transistors, AON7544 by its sheet (Rev 0):
# at the most 5 mOhm at 25 C and 6.8 at 125 C, 75 C/W on 6.5 cm2 of copper of 70 um.
STALLED, FUSE = 4.2 / 12, 2.4  # a servo stalled, A for every volt; A, the most its electronic fuse lets through
# W: the base's radars and its processor, the head's radar, processor and 4 V
LOADS = 3 * 1.09 * 3.3, 0.65 * 3.3, 3 * 5.0, 0.65 * 3.3, 0.3 * 4.0
CASE, AREA = 50, 2  # C in the case, a guess; the copper, in 6.5 cm2
TENTH = 0.9  # a tenth is lost in the converters

for name, cell, fused in ("stalled, full", FULL, 99), ("stalled, empty", EMPTY, 99), ("on the fuses, empty", EMPTY, FUSE):
    converters, servo = sum(LOADS) / TENTH / (CELLS * cell), min(STALLED * CELLS * cell, fused)
    print(f"from {CELLS * cell:.1f} V: converters {converters:.1f} A, a servo {servo:.1f} A")
    amps = 2 * servo + converters
    for pieces in 2, 4:
        hot = CASE
        for _ in range(100):
            ohms = 5e-3 + 1.8e-3 * (hot - 25) / 100
            hot = CASE + amps**2 * ohms * 4 / pieces * 75 / AREA
        print(f"servos {name}: {amps:.1f} A, {pieces} transistors {hot:.0f} C")

# The capacitors on the head when the tower is switched on, through the ring
COILS, FARAD, LOOP = 2 * 2.2e-6, 2 * 470e-6 + 20e-6, 0.10  # H, F, ohm: cells, transistors, wires and contacts, a guess
SLOW = 610  # V/s, TPS25946 with 3.3 nF (its sheet, 6.7)
amps, volts, most, step = 0.0, 0.0, 0.0, 1e-7
for _ in range(20000):
    amps += (CELLS * FULL - amps * LOOP - volts) / COILS * step
    volts += amps / FARAD * step
    most = max(most, amps)
print(f"the head's capacitors: {most:.0f} A at one blow, {FARAD * SLOW:.1f} A for {CELLS * FULL / SLOW * 1e3:.0f} ms by the fuse")

# The turns of the three radars in the base, IWRL6432WMOD
LOOKS, TAKES = 5, 54.46e-3  # looks a second at 15 m and W on average (SWRS350B, table 5-1)
SENDS = 0.69  # W of the chip while it sends, the least (SWRS298B, table 7-12)
OFF = 200e-6  # a crystal may be off by this much (SWRS298B)
turn, look = 1 / LOOKS / 3, TAKES / LOOKS / SENDS
apart = (turn - look) / (2 * OFF)
print(f"a turn {turn * 1e3:.0f} ms, a look sends {look * 1e3:.0f} ms at the most")
print(f"two radars with the worst clocks meet after {apart / 60:.1f} min")

# How strong the base's radar comes to the head's, IWR6843: 78.5 mW EIRP (its FCC grant), 58 GHz,
# the head's antenna 7 dBi (SWRU546E), its receiver bears -12 dBm out of its band
NEAR, WAVE = 0.2, 3e8 / 58e9  # m
comes = 10 * log10(78.5) - 20 * log10(4 * pi * NEAR / WAVE) + 7
print(f"the base at the head {comes:.0f} dBm, {-12 - comes:.0f} dB under what it bears")

# The cover before the head's radar, 60 to 64 GHz: how much of the signal a flat wall sends back
# (TI, SWRA705, 2.3: transparent when it is a half of the wave in it thick; its ABS has 2.8)
print("the cover sends back at the most:", end=" ")
for thick in 1.5, 2.0:
    for er in (2.5, 2.8, 3.1):
        n = er**0.5
        r = ((1 - n) / (1 + n)) ** 2
        back = max(4 * r * sin(2 * pi * n * thick * f / 299.8) ** 2 for f in range(60, 65))
        print(f"{thick} mm of {er}: {100 * back / ((1 - r) ** 2 + back):.1f} %", end="; ")
print(f"\nbetween the antennas and the cover {299.8 / 62:.1f} mm or {1.5 * 299.8 / 62:.1f}")

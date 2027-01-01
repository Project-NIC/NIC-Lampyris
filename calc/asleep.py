"""How long a gun and an explosive lie asleep, and how long switched off.

Typical currents from the makers' sheets, all counted as if taken straight from the cells, which is a
little more than the truth. What the cells lose by themselves is not in it. Nothing is measured.
"""

CELL = 2000  # mAh, one 18650; the two are in series
ASLEEP = {  # uA
    "BQ40Z50-R2 asleep, its discharge transistor on (7.5)": 75,
    "BQ25798 on the cells alone, its ADC off (6.5)": 17,
    "TPS62933, 4.0 V (8.5)": 12,
    "TPS7A2033 (front page)": 6.5,
    "TPS70950, off without the cable (6.5)": 0.15,
    "TPS7A2033 of the motor, switched off (5.5)": 0.07,
    "ISP3080-UX: its clock runs, UWB sleeps (2)": 1.8 + 0.26,
}
EXPLOSIVE = {  # uA, beside what a gun takes
    "two DRV5032ZE (6.5)": 2 * 1.6,
    "their resistors of 1 MOhm, the magnets in place": 2 * 3.3,
    "LTR-329ALS-01 in standby (its electrical table)": 5,
    "TPS62933 of the infrared LEDs (8.5)": 12,
    "UCC27517 of their transistor, still, at 12 V (figure 7)": 220,
    "AL8843, if it takes with CTRL at ground what it takes with CTRL free": 350,
}
HEADS = {  # uA, what the head of a gun adds
    "a head that shines: its TPS62933 (8.5) and UCC27517 (figure 7, at 12 V), which nobody switches off": 12 + 220,
    "a head that reads and sleeps: its TPS62933, its processor in Stop (a guess), its regulators off": 12 + 30,
    "a head that reads and does not sleep: OPA2365 alone, both halves (SBOS365)": 2 * 4600,
}
OFF = 52  # uA, BQ40Z50-R2 with both transistors off (7.5)
PULL = 3.3 / 13e3 * 1e6  # uA through the processor's own pull-up, some 13 kOhm

asleep = sum(ASLEEP.values())
for name, current in ASLEEP.items():
    print(f"{current:6.1f} uA  {name}")
print(f"{asleep:6.1f} uA  a gun asleep: {CELL * 1000 / asleep / 24 / 30.4:.1f} months")
for name, current in HEADS.items():
    more = asleep + current
    print(f"{current:6.1f} uA  {name}: {CELL * 1000 / more / 24 / 30.4:.1f} months")
bolt = asleep + 2 * 1.6  # the sniper rifle's two DRV5032ZE; its pull-ups are off
print(f"{bolt:6.1f} uA  a sniper rifle asleep: {CELL * 1000 / bolt / 24 / 30.4:.1f} months")
for name, current in EXPLOSIVE.items():
    print(f"{current:6.1f} uA  {name}")
print("        the hand transmitter as a gun: it has none of this")
explosive = asleep + sum(EXPLOSIVE.values())
print(f"{explosive:6.1f} uA  an explosive asleep: {CELL * 1000 / explosive / 24 / 30.4:.1f} months")
print(f"        12 hours of it take {explosive * 12 / 1000 / CELL:.1%} of the cells")
print(f"{OFF:6.1f} uA  off: {CELL * 1000 / OFF / 24 / 30.4:.1f} months")
print(f"{PULL:6.1f} uA  a closed switch or a magnet in place, were the processor's own pull-up on")

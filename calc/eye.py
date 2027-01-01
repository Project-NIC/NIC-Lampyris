"""The amplifier of a gun that reads: the bias of its photodiode, what the two halves of OPA2365 make of the light, the
noise, the sun and a gun that moves.

python3 eye.py
    half a minute, needs numpy

The cathode of the photodiode is at the battery's voltage behind a filter, its anode at the first half of the
amplifier, which holds it at half of 3.3 V and makes a voltage of its current. A capacitor behind it takes the steady
light off and the other half gives 33 times more; the program puts back what the capacitor took of the code. The
processor measures both halves, and where the other one is full the first counts. The frame and the program that reads
it are those of marks.py. A calculation, nothing is measured.
"""

import math
from multiprocessing import Pool

import lens
import marks
import numpy as np
import plates as p
from tube import RIM

# Vishay VBPW34FAS, document 81127, Rev. 1.3: at least 45 uA and usually 55 at 1 mW/cm2 of 950 nm, on 7.5 mm2, and
# as much at 940 nm (Fig. 6); its capacitance by the voltage, pF (Fig. 5)
LEAST, USUAL = 45e-6 / 75e-6, 55e-6 / 75e-6
PICO = ((0, 0.1, 1, 2, 3, 5, 10), (70, 69, 41, 31, 25, 20, 15))
# TI OPA2365, SBOS365G: noise, V and A on a root of a hertz; its two inputs, F; it gets within 20 mV of the supply
EN, IN, INPUTS, RAIL = 4.5e-9, 4e-15, 8e-12, 0.02
SUPPLY, STRAY = 3.3, 5e-12  # V, of the amplifier; F, the board round the input, a guess
CELLS = 5.6, 7.5  # V, that the head gets, from empty cells to the charger
FILTER = 10e3, 10e-6  # ohm and F between them and the cathode
SHAKE = 0.05  # V, by which that voltage may jump when the radio or the motor of the gun starts, a guess
RF, CF = 270e3, 12e-12  # the first half: ohm, F
GAIN, R2, C2 = 33, 330e3, 4.7e-12  # the other half, with 10 kohm before it
LOW, PARTS = 159, 0.1  # Hz, 100 nF and 10 kohm between the halves; how far they are from what the program thinks
ADC = 1e-3  # V in every look, the converter's own noise: ten good bits of its twelve, a guess
# the light of the full sun that the photodiode takes, W/m2 by the ASTM G173 spectrum weighted by Fig. 6; how much of
# it a white shirt gives back; half of the front lens and of the hole, m
SUN, WHITE = 206.0, 0.85
OPEN, FOCUS, HOLE = (lens.TUBE[0] / 2 - RIM) / 1e3, lens.TUBE[1] / 1e3, lens.GUNS["rifle"] / 2e3
VIEW = math.pi * (OPEN / FOCUS) ** 2 * math.pi * HOLE**2 * p.GLASS**2  # m2 sr
LEAST_SEEN = lens.through(lens.GUNS["rifle"])[1]  # the least brightness that the gun counts
FLICKER = 0.2  # of the light of halogens, a hundred times a second, a guess
OVER = 2  # steps in a look
LEVELS = (LEAST_SEEN, 0.25, 1)  # the brightness of the part that is read
TURNS = (1, 30)  # degrees a second; 30 follow somebody who runs past some 6 m away
Q, KT = 1.602e-19, 1.38e-23 * 300


def lit():  # A for the brightness 1 of plates.py, the cells nearly empty; the ring and the hole only
    mw = 3.4e-3 * p.light(lens.VOLTS, lens.DROP)[0] / 0.02
    white = mw * p.REF / math.pi * p.through_foam(np.random.default_rng(1))[2]
    return white * math.pi * 0.02**2 * math.pi * (HOLE / FOCUS) ** 2 * p.GLASS**2 * LEAST


def noise(f, steady, bias):  # A on a root of a hertz at the input, at the frequency f
    pf = np.interp(bias, *PICO) * 1e-12 + INPUTS + STRAY + CF
    return np.sqrt(2 * Q * (steady + 2e-9) + 4 * KT / RF + (EN / RF) ** 2 + (EN * 2 * math.pi * f * pf) ** 2 + IN**2)


def chain(x, steady, bias, rng):  # what the processor measures after each half, turned back into A at the input
    x = np.concatenate([x, x[::-1]])  # there and back, so that it begins where it ends
    n = len(x)
    f = np.fft.rfftfreq(n, 1 / (marks.BAUD * marks.LOOKS * OVER))
    one = 1 / (1 + 2j * math.pi * f * RF * CF)
    two = one * 1j * f / (LOW + 1j * f) / (1 + 2j * math.pi * f * R2 * C2)
    white = np.fft.rfft(rng.normal(0, 1, n)) * noise(f, steady, bias) * math.sqrt(f[-1])
    X = np.fft.rfft(x) + white
    top = SUPPLY / 2 - RAIL
    half = slice(OVER // 2, n // 2, OVER)
    first = np.clip(np.fft.irfft(X * one, n) * RF, -top, top)[half]
    more = np.clip(np.fft.irfft(X * two, n) * RF * GAIN, -top, top)[half]
    full = (np.abs(more) > 0.95 * top).reshape(marks.NUMBERS, -1).any(1)  # the windows in which the other half is full
    first, more = first + rng.normal(0, ADC, len(first)), more + rng.normal(0, ADC, len(more))
    slow = 2 * math.pi * LOW * rng.uniform(1 - PARTS, 1 + PARTS) / marks.BAUD / marks.LOOKS
    more = more + np.cumsum(more) * slow  # the program puts back what the capacitor took
    return np.where(np.repeat(full, len(more) // len(full)), first, more / GAIN) / RF, full


def scene(rng, much, turn, n):  # the light round about while the gun turns so many degrees a second: A
    step = math.radians(turn) / (marks.BAUD * marks.LOOKS * OVER)  # rad
    way = np.arange(n) * step
    width = 2 * HOLE / FOCUS
    x = np.full(n, rng.uniform(0.2, 0.6))
    for at in np.cumsum(rng.exponential(0.06, 40)) - 0.1:  # an edge every 60 mrad or so, dark to white at the most
        u = np.clip((way - at) / width * 2, -1, 1)
        x += rng.uniform(-0.6, 0.6) * (0.5 + (u * np.sqrt(1 - u**2) + np.arcsin(u)) / math.pi)
    return much * np.clip(x, 0.05, 1)


def trial(a):  # frames read right, of so many
    key, bright, sun, mains, turn, bias, seed, tries = a
    rng = np.random.default_rng(seed)
    n = len(marks.T) * OVER
    t, good = np.arange(n) / OVER / marks.LOOKS, np.zeros(2, int)
    for _ in range(tries):
        who, k = int(rng.integers(1, marks.NUMBERS - 2)), int(rng.integers(7))
        x = np.zeros(n)
        late = rng.choice((-1, 1)) * marks.CLOCKS[0] * 1e-6 * marks.BAUD
        for b in (marks.START, marks.PARTS + k, marks.STOP):
            since = t - (who * marks.BITS + b + late)
            x += bright * ((since >= 0) & (since < 1))
        round_ = scene(rng, sun, turn, n)
        lamp = mains * FLICKER / 2 * np.sin(2 * math.pi * 100 / marks.BAUD * t + rng.uniform(0, 6))
        x = x + round_ + lamp
        x, full = chain(x - x[0], sun / 2 + mains, bias, rng)
        good += np.array((marks.read(x / bright, True, True) == (who, k), full[who]))
    return key, good


if __name__ == "__main__":
    one, sun = lit(), SUN * WHITE / math.pi * VIEW * USUAL
    halogen = 500 / 15 * 0.2 * WHITE / math.pi * VIEW * USUAL  # 500 lux at 15 lm/W, a fifth of it seen; a guess
    half = SUPPLY / 2
    print(
        f"the light: the least that counts {1e9 * one * LEAST_SEEN:.1f} nA, the brightness 1 {1e9 * one:.0f} nA; "
        f"a white shirt under halogens {1e6 * halogen:.2f} uA, in the full sun {1e6 * sun:.1f}"
    )
    print(
        f"the first half, {RF / 1e3:.0f} kohm and {CF * 1e12:.0f} pF: up to {1e-3 / 2 / math.pi / RF / CF:.0f} kHz, "
        f"the sun takes {sun * RF:.2f} V of its {half:.2f}"
    )
    print(
        f"the other, {GAIN} times more from {LOW} Hz up: {1e3 * one * LEAST_SEEN * RF * GAIN:.0f} mV of the least "
        f"light, {half / RF / GAIN * 1e9:.0f} nA fill it"
    )
    f = np.linspace(100, 1e6, 20000)
    gain = 1 / np.sqrt((1 + (2 * np.pi * f * RF * CF) ** 2) * (1 + (2 * np.pi * f * R2 * C2) ** 2))
    bit = np.sinc(f * 0.75 / marks.BAUD)  # the program takes the middle three quarters of a bit together
    least, most = (v - half for v in CELLS)
    print(
        f"across the photodiode {least:.2f} to {most:.2f} V; a jump of {1e3 * SHAKE:.0f} mV of the cells drives "
        f"{1e12 * SHAKE / math.prod(FILTER) * np.interp(least, *PICO) * 1e-12:.0f} pA through it"
    )
    for bias in (0, half, least, most):
        said = [
            f"{name} {1e12 * math.sqrt(np.trapezoid((noise(f, steady, bias) * gain * bit) ** 2, f)):.0f} pA"
            for name, steady in (("in the dark", 0), ("in the sun", sun))
        ]
        print(f"{bias:.2f} V, {np.interp(bias, *PICO):.0f} pF: noise in a bit " + ", ".join(said))
    places = {
        "a hall with LED lamps": (0, 0),
        "a hall with halogens": (0, halogen),
        "a cloudy day": (sun / 6, 0),
        "the full sun": (sun, 0),
    }
    jobs = [
        ((name, turn, y), one * y, *place, turn, least, 1000 * q + int(100 * y + turn), 25)
        for name, place in places.items()
        for turn in TURNS
        for y in LEVELS
        for q in range(4)
    ]
    got = {}
    with Pool() as pool:
        for key, good in pool.imap_unordered(trial, jobs, chunksize=2):
            got[key] = got.get(key, 0) + good
    print("frames read of 100 at the brightness " + ", ".join(f"{y:g}" for y in LEVELS))
    for name in places:
        for turn in TURNS:
            read = ", ".join(str(got[name, turn, y][0]) for y in LEVELS)
            print(f"    {name}, the gun turns {turn} degrees a second: {read}")

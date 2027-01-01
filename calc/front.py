"""The head of a gun that reads, as it was gone through after eye.py: a capacitor right at the photodiode, a converter
of its own, a differential input, a filter of 940 nm, stronger LEDs, a larger lens.

python3 front.py
    a minute, needs numpy

How many times the weakest light that counts is over the noise of one bit, and how many frames are read in the full sun
from a gun that turns fast. The light, the sun and the frame are those of eye.py. A calculation, nothing is measured.
"""

import math
from multiprocessing import Pool

import eye
import lens
import marks
import numpy as np
import plates as p

# with the capacitor at the photodiode the steady light takes nothing of the range, so the resistor may be larger:
# the amplifier's, ohm and F; that which feeds the photodiode, ohm; 1.5 nF between them
RF, CF, RB = 1e6, 3.3e-12, 680e3
PIN = 22e-12  # F, the photodiode at some 4 V
TIMES = 10  # what the other half of OPA2365 adds before the processor's own converter
# the converters: signal to noise in dB, volts from end to end. ten good bits, a guess of what a processor's own has on
# a real board; STM32H523 by its sheet (DS14540 Rev 3); ADS8864 (SBAS572B) at a reference of 3.3 V; a differential one
# of 16 bits (MCP33131D, DS20005947B)
TEN, H523, ADS8864, DIFF = (62.0, 3.3), (70, 3.3), (90, 3.3), (91, 6.6)
# the filter CBP940 of Commonlands: 80 nm wide, lets 0.9 through; of the LED's light 0.9 lies in it (a guess); the sun
# in it, W/m2, of ASTM G173 from 900 to 980 nm
PASS, SHARE, SUN80 = 0.9, 0.9, 41.7
GOOD = p.light(lens.VOLTS, lens.DROP)[0]  # A, an LED of the strip with the cells nearly empty
F = np.linspace(100, 1e6, 20000)
BIT = np.sinc(F * 0.75 / marks.BAUD)


def converter(c):  # V, its noise in a bit: 24 looks taken together
    return c[1] / 2 / math.sqrt(2) / 10 ** (c[0] / 20) / math.sqrt(marks.LOOKS * 0.75)


def over(light, steady, conv, gain=1, rf=RF, cf=CF, rb=RB, en=eye.EN, two=False):
    """How many times the light, A, is over the noise; two: each end of the photodiode has an amplifier of its own."""
    if two:
        rb = rb / 2
    half, w = 0.5 if two else 1, 2 * math.pi * F
    white = half * (4 * eye.KT * (1 / rf + (1 / rb if rb else 0)) + (en / rf + (en / rb if rb else 0)) ** 2)
    white += (2 if two else 1) * (en * w * (PIN + eye.INPUTS + eye.STRAY + cf)) ** 2 + 2 * eye.Q * (steady + 2e-9)
    amp = np.trapezoid(white * (BIT / np.sqrt(1 + (w * rf * cf) ** 2)) ** 2, F)
    return light / math.sqrt(amp + (converter(conv) / gain / rf / (2 if two else 1)) ** 2)


def chain(x, steady, bias, rng):  # eye.chain with the capacitor in front
    (db, volts), gain = NOW
    x = np.concatenate([x, x[::-1]])
    n = len(x)
    f = np.fft.rfftfreq(n, 1 / (marks.BAUD * marks.LOOKS * eye.OVER))
    white = 2 * eye.Q * (steady + 2e-9) + 4 * eye.KT * (1 / RF + 1 / RB) + (eye.EN * (1 / RF + 1 / RB)) ** 2
    white = np.sqrt(white + (eye.EN * 2 * math.pi * f * (PIN + eye.INPUTS + eye.STRAY + CF)) ** 2)
    X = np.fft.rfft(x) + np.fft.rfft(rng.normal(0, 1, n)) * white * math.sqrt(f[-1])
    v = np.fft.irfft(X * 1j * f / (eye.LOW + 1j * f) / (1 + 2j * math.pi * f * RF * CF), n) * RF
    top, half = eye.SUPPLY / 2 - eye.RAIL, slice(eye.OVER // 2, n // 2, eye.OVER)
    noise = volts / 2 / math.sqrt(2) / 10 ** (db / 20)
    y = np.clip(v, -top, top)[half]
    y, full = y + rng.normal(0, noise, len(y)), np.zeros(marks.NUMBERS, bool)
    if gain > 1:  # two ranges; where the fine one is full, the coarse one counts
        fine = np.clip(v * gain, -top, top)[half]
        full = (np.abs(fine) > 0.95 * top).reshape(marks.NUMBERS, -1).any(1)
        y = np.where(np.repeat(full, len(y) // len(full)), y, (fine + rng.normal(0, noise, len(y))) / gain)
    slow = 2 * math.pi * eye.LOW * rng.uniform(1 - eye.PARTS, 1 + eye.PARTS) / marks.BAUD / marks.LOOKS
    return (y + np.cumsum(y) * slow) / RF, full


def job(a):
    global NOW
    NOW, eye.chain = a[0], chain
    key, good = eye.trial(a[1])
    return (a[0], key), good[0]


if __name__ == "__main__":
    least = eye.lit() * eye.LEAST_SEEN
    shirt = eye.WHITE / math.pi * eye.VIEW * eye.USUAL
    sun, halogen = eye.SUN * shirt, 500 / 15 * 0.2 * shirt
    print(f"the weakest light {1e9 * least:.2f} nA; over the noise in the dark, under halogens, in the full sun:")
    for name, *a in (
        ("270 kohm, the capacitor between the halves, ten bits", TEN, eye.GAIN, eye.RF, eye.CF, None),
        ("the capacitor at the photodiode, one range of ten bits", TEN),
        ("the same, two ranges of ten bits", TEN, TIMES),
        ("the same, two ranges of STM32H523 by its sheet", H523, TIMES),
        ("the same, one range of ADS8864", ADS8864),
    ):
        print(f"    {name}: " + ", ".join(f"{over(least, s, *a):.0f}" for s in (0, halogen, sun)))
    for name, en in (("OPA2365", eye.EN), ("AD8656", 2.7e-9), ("an amplifier without noise", 0)):
        got = ", ".join(f"{over(least, s, DIFF, en=en, two=True):.0f}" for s in (0, halogen, sun))
        print(f"    a differential input, {name}: {got}")
    print("in the full sun by the current of an LED: bare, with the filter, with it and a front lens of 50 mm")
    cut, more = SUN80 * PASS / eye.SUN, (50 / lens.TUBE[0]) ** 2
    for amp in (GOOD, 10e-3, 20e-3):
        x = least * amp / GOOD
        ways = (x, sun), (x * PASS * SHARE, sun * cut), (x * PASS * SHARE * more, sun * cut * more)
        print(f"    {1e3 * amp:.0f} mA: " + ", ".join(f"{over(*w, ADS8864):.0f}" for w in ways))
    turns, tries = (60, 120, 200), 20
    jobs = [
        (way, ((t,), least, sun, 0, t, 3, 1000 * q + 7, tries))
        for way in ((TEN, TIMES), (ADS8864, 1))
        for t in turns
        for q in range(12)
    ]
    got = {}
    with Pool() as pool:
        for key, good in pool.imap_unordered(job, jobs, chunksize=2):
            got[key] = got.get(key, 0) + good
    for way, name in (((TEN, TIMES), "two ranges of ten bits"), ((ADS8864, 1), "ADS8864")):
        said = ", ".join(f"{100 * got[way, (t,)] / 12 / tries:.0f}" for t in turns)
        print(f"{name}, frames read of 100 in the full sun, the gun turns {turns} degrees a second: {said}")

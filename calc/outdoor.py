"""Playing outdoors: what the trees take from UWB and from 2.4 GHz, how many anchors a field wants, whether the bands of
Wi-Fi and of nRF keep apart, whether our messages fit into their places, and how the cycle stands to the pulse of GPS.

python3 outdoor.py
    under a second. A calculation, nothing is measured
"""

import math

APART = 30  # m, from an anchor to the next one
FIELDS = (55, "Opava"), (75, "Turany"), (100, ""), (190, "Trmice")  # m, taken for squares
# GHz; dB: what is sent, both antennas and what is still read, by the sheet of ISP3080 (R7, 2.6) and for Wi-Fi by that
# of ESP32-C6-MINI-1 at 6.5 Mb/s, the antennas taken at -3 dBi
RADIOS = {"UWB": (6.49, -41.3 + 27 + 2 + 93), "nRF": (2.44, 8 - 3.1 - 3.1 + 96), "Wi-Fi": (2.41, 18.5 - 6 + 93.6)}
WIFI = 2402, 2422  # MHz, its channel 1, 20 MHz wide
WRISTS, ANCHORS, HALF = (2428, 2440, 2452, 2478), 2466, 1  # MHz, and a half of the width at 1 Mb/s
PLACE, CYCLE = 500, 62500  # us
AROUND = 1 + 4 + 1 + 3  # bytes of the radio itself: the run-in, the address, the length, its check
OURS = 2 + 1 + 1 + 2 + 1 + 32 + 4  # the longest message with its seal; the radio checks it
START = 40  # us, the fast start of the transmitter of nRF52833 (tTXEN,FAST)


def leaves(f, d):  # dB in d metres of leaves, Weissberger 1982
    return 0.45 * f**0.284 * d if d <= 14 else 1.33 * f**0.284 * d**0.588


def left(name, d, green):  # dB over what is still read, d metres far, of them `green` through leaves
    f, budget = RADIOS[name]
    return budget - 20 * math.log10(4 * math.pi * d * f / 0.299792) - leaves(f, green)


if __name__ == "__main__":
    print("dB left:", *RADIOS)
    for d, green in ((20, 0), (20, 10), (20, 20), (30, 15), (30, 30)):
        print(f"  {d} m, {green} of them leaves:", *(f"{left(k, d, green):.0f}" for k in RADIOS))
    for a, name in FIELDS:
        n = math.ceil(a / APART)
        print(f"{a} x {a} m {name}: {n * n} anchors, {a / n:.0f} m apart, the nearest {a / n / 2**0.5:.0f} m at the most, {n // 2 + (n - 1) // 2} hops from the middle")
    bands = sorted([WIFI] + [(m - HALF, m + HALF) for m in (*WRISTS, ANCHORS)])
    gaps = [b[0] - a[1] for a, b in zip(bands, bands[1:])]
    print("between the bands, MHz:", gaps)
    assert min(gaps) > 0
    print(f"the longest message takes {8 * (AROUND + OURS) + START} us of {PLACE} at 1 Mb/s")
    print(f"a second of GPS has {1e6 / CYCLE:.0f} cycles")

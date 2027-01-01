"""A suit that shines: a frame of eleven plain bits in the window of its number, every part of the body in a bit of
its own, and how the gun reads who it was and where.

python3 marks.py
    some seconds, needs numpy

The gun looks through a photodiode of its own, 32 times a bit. In every window it looks for the start and the stop up
to a bit off and moves its bits by them; it takes off what the two dark bits say of the light round about, and the
part is the bit that shines, of more of them the one that shines the most. At the end the same frame made of pulses,
eight a bit, as the ready sensor wants them. A calculation, nothing is measured.
"""

from collections import defaultdict
from multiprocessing import Pool

import lens
import numpy as np
import plates
import windows

LOOKS, BITS, NUMBERS = 32, 11, windows.PLAYERS  # looks in a bit, bits of a frame, the suits
BAUD = 2 * windows.BAUD  # Bd, twice as fast as the devices round it: 19 040
START, PARTS, STOP = 1, 2, 9  # the first of the bits; the seven parts follow each other
CLOCKS = (2.4, 13, 26, 39, 48)  # us, between the clock of the suit and that of the gun; 2.4 by windows.py
NOISE = 0.37  # white, in every look, a part is 1: over twenty times what plates.py reckons, for the sun and the rest
FULL = 7.2  # V, the strips at the cells when they are full
PULSES = 8  # in a bit, half of each dark
CASES = {  # us between two parts; the light; a lamp and something swept over, so many times as strong as a part
    "the parts in step": (0, 1, 0, 0),
    "the parts 5 us apart": (5, 1, 0, 0),
    "the parts 20 us apart": (20, 1, 0, 0),
    "half the light": (0, 0.5, 0, 0),
    "a tube on its ballast in view, as strong as a part": (0, 1, 1, 0),
    "a tube three times as strong": (0, 1, 3, 0),
    "swept over the edge of something five times as bright": (0, 1, 0, 5),
    "swept over something twenty times as bright": (0, 1, 0, 20),
}
T = np.arange(NUMBERS * BITS * LOOKS) / LOOKS  # one cycle, in bits
TURN = np.exp(-2j * np.pi * PULSES * T)


def shines(rng, plain, off, shift, light, lamp, sweep):  # what the photodiode sees; whom it is aimed at, and where
    n, k = int(rng.integers(1, NUMBERS - 2)), int(rng.integers(7))
    seen = [(n, k, 1.0)]  # often a weaker part beside it, sometimes somebody behind
    if rng.random() < 0.6:
        seen.append((n, int(k + rng.integers(1, 7)) % 7, rng.uniform(0, 0.7)))
    if rng.random() < 0.3:
        seen.append((n + 1, int(rng.integers(7)), rng.uniform(0, 0.7)))
    late = {m: rng.choice((-1, 1)) * off for m in (n, n + 1)}
    x = rng.normal(0, NOISE / light, len(T))
    for m, q, much in seen:
        own = (late[m] + rng.choice((-0.5, 0.5)) * shift) * 1e-6 * BAUD
        for b in (START, PARTS + q, STOP):
            since = T - (m * BITS + b + own)
            lit = (since >= 0) & (since < 1)
            x += much * (lit if plain else lit * (since * PULSES % 1 < 0.5))
    if lamp:  # it flickers 40 000 to 120 000 times a second, and with the mains
        f, deep, u = rng.uniform(40e3, 120e3) / BAUD, rng.uniform(0.3, 1), rng.uniform(0, 2 * np.pi)
        mains = 1 - deep + deep * np.abs(np.sin(2 * np.pi * 50 / BAUD * T + u))
        x += lamp * (1 + deep * np.sin(2 * np.pi * f * T)) * mains
    if sweep:  # its edge goes past in 1.6 to 8 ms, within a window of this one
        at = (n + rng.uniform(-1, 2)) * BITS
        x += sweep * np.clip((T - at) / (rng.uniform(1.6e-3, 8e-3) * BAUD) + 0.5, 0, 1)
    return x, n, k


def read(x, plain, moved):  # the number and the part; the strongest frame of the whole cycle
    places = np.arange(-LOOKS, LOOKS + 1, 2) if moved else np.zeros(1, int)
    at = np.arange(1, NUMBERS - 1)[:, None, None] * BITS * LOOKS + places[:, None] + np.arange(BITS) * LOOKS
    body = slice(PARTS, PARTS + 7)
    if plain:  # the middle of every bit, less a line drawn between the two dark ones and the bow of most parts
        s, q, n = np.concatenate([[0], np.cumsum(x)]), LOOKS // 8, np.arange(BITS)
        bit = (s[at + LOOKS - q] - s[at + q]) / (LOOKS - 2 * q)
        bit = bit - bit[..., :1] * (1 - n / n[-1]) - bit[..., -1:] * n / n[-1]
        bow = n * (n[-1] - n)
        bit = bit - np.median(bit[..., body] / bow[body], -1)[..., None] * bow
        dark = np.sort(np.abs(bit[..., body]))[..., 3]  # four of the seven parts are dark in every frame
    else:
        s = np.concatenate([[0], np.cumsum(x * TURN)])
        bit = np.abs(s[at + LOOKS] - s[at]) / LOOKS * np.pi
        dark = np.maximum(bit[..., 0], bit[..., -1])
    frame = np.minimum(bit[..., START], bit[..., STOP]) - dark
    m, i = np.unravel_index(frame.argmax(), frame.shape)
    bit, much = bit[m, i], frame[m, i]
    if much < 0.4 or bit[body].max() < much / 2:
        return None
    return int(m) + 1, int(bit[body].argmax())


def job(a):
    key, plain, moved, off, case, seed, tries = a
    rng = np.random.default_rng([*(int(10 * v) for v in (off, *case)), seed])
    c = np.zeros(4, int)  # right, another part, another player, nothing
    for _ in range(tries):
        x, *who = shines(rng, plain, off, *case)
        got = read(x, plain, moved)
        k = 3 if got is None else 0 if list(got) == who else 1 if got[0] == who[0] else 2
        c[k] += 1
    return key, c


def show(pool, jobs):  # a line for every key: so many shots of 100
    got = defaultdict(lambda: np.zeros(4, int))
    for key, c in pool.imap(job, [(*j, q, 100) for j in jobs for q in range(8)], chunksize=2):
        got[key] += c
    for key, c in got.items():
        said = ", ".join(
            f"{w} {100 * v / c.sum():.0f}"
            for w, v in zip(("right", "another part", "another player", "nothing"), c)
        )
        print(f"    {key}: {said}")


if __name__ == "__main__":
    light = plates.light(lens.VOLTS, lens.DROP, baud=BAUD)[2]
    print(
        f"{NUMBERS} suits of {BITS} bits: {BAUD} Bd, {1e3 * NUMBERS * BITS / BAUD:.1f} ms of a cycle; {BAUD * LOOKS} looks a second; a bit "
        f"{1e6 / BAUD:.0f} us; light {light:.1f} times the least that the gun needs"
    )
    step, *others = CASES.values()
    with Pool() as pool:
        for moved, how in ((False, "by the clock alone"), (True, "the bits moved by the start and the stop")):
            print(f"{how}, of 100 shots:")
            show(pool, [(f"clocks {o} us apart", True, moved, o, step) for o in CLOCKS])
        for plain, how in ((True, "plain bits"), (False, "pulses")):
            print(f"{how}, of 100 shots:")
            show(pool, [(name, plain, True, CLOCKS[0], case) for name, case in CASES.items()])
    rng = np.random.default_rng(1)
    _, _, who, _, metres = plates.strips(plates.body("aim"), "line", lens.STRIPS, plates.WIDE, rng)
    share = np.unique(who, return_counts=True)[1] / len(who)
    whole = metres / plates.STEP / plates.CUT * plates.light(FULL, lens.DROP)[0]
    print(f"the strips at {FULL} V: the whole suit {whole:.1f} A, its largest part {whole * share.max():.1f} A")

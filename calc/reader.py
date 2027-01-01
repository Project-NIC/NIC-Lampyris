"""The code in the light, 11011 of a person and 11101 of a device, read against the worst its sensor may do.

python3 reader.py
    some ten seconds, needs numpy

The processor looks at the sensor 24 times a bit and writes a whole window down. The sensor moves the edges, so the
bits are not looked at where they should be: two flashes are looked for, and the time from the rise of the first to
the rise of the second tells who it was, 18 periods a person, 24 a device. How much longer the sensor makes a flash,
does not matter so. wires.c does the same for all the sensors at once. A calculation, nothing is measured.
"""

import math
import random
from collections import Counter, defaultdict
from multiprocessing import Pool

import numpy as np
from windows import AVERAGE, CARRIER, CODE, CRYSTAL, CYCLE, KEPT, PERIODS, WINDOWS

PERSON, DEVICE = "11011", "11101"
BIT = PERIODS  # of the carrier
SIZE = CARRIER * CYCLE / 1e3 / WINDOWS  # periods, a window
DARK = (SIZE - CODE * BIT) / 2  # periods, before a code and behind it
# periods: how late TSDP34156 gives a flash out and how much longer (82667, figure 1); by the maker's note it may be 4,
# and every edge jumps about besides (82666, page 6)
LATE, LONGER, JUMP = (4, 9), (-1, 3), 1
LEAST = 6  # periods, the shortest flash that it sees (82667, page 6)
LOOKS = 4  # in a period, 24 in a bit
LIT, OF = 3, 5  # so many of the last looks have to be lit, so a jerk of the wire is nothing
FLASH = 8  # looks; what is shorter at the beginning, was no flash
STARTS = 35, 70  # looks of a window, between which the first flash has to rise
APART = {PERSON: (62, 84), DEVICE: (84, 107)}  # looks from one rise to the other; 72 and 96 as they are sent
WHOLE, END = (105, 151), 218  # looks, the whole code, 120 as it is sent; the last look of a window that is gone through
SLIPS = (0, 0.1, 0.2, 0.3, 0.5)  # bits, how far each of two neighbours strays towards the other


def flashes(at, code):  # from and to, in periods
    edges = np.flatnonzero(np.diff([0, *map(int, code), 0])) * BIT + at
    return list(zip(edges[::2], edges[1::2]))


def sensor(rng, items, worst, longer=LONGER):  # what it gives out for (start, code), one after another
    lit = [(flashes(*i), 10 ** rng.uniform(0.2, 1.5), rng.uniform(0, 2 * math.pi)) for i in items]
    out = []
    for n, (own, a, u) in enumerate(lit):
        late = rng.choice(LATE) if worst else rng.uniform(*LATE)
        for x, y in own:
            for other, b, v in lit[:n] + lit[n + 1 :]:  # two lights at once add up or cancel each other
                if a * a + b * b + 2 * a * b * math.cos(u - v) < 1:
                    for p, q in other:
                        x, y = (q if p <= x < q else x), (p if p < y <= q else y)
            if y - x >= LEAST - 1e-9:
                x, y = x + late, y + late + (rng.choice(longer) if worst else rng.uniform(*longer))
                out.append((x + rng.uniform(-JUMP, JUMP), y + rng.uniform(-JUMP, JUMP)))
    return out


def written(spans, periods, rng=None, jerks=0):  # where the wire goes from dark to light or back, in looks
    r = np.zeros(int(periods * LOOKS), np.int32)
    for a, b in spans:
        r[max(0, math.ceil(a * LOOKS)) : max(0, math.ceil(b * LOOKS))] = 1
    for _ in range(round(jerks * periods / SIZE)):  # something jerks with the wire for one look or two
        i = rng.randrange(len(r))
        r[i : i + rng.randrange(1, 3)] ^= 1
    lit = np.convolve(r, np.ones(OF, int))[: len(r)] >= LIT
    return lit, np.flatnonzero(np.diff(lit)) + 1


def read(line, window):
    lit, edges = line
    zero = round(window * SIZE * LOOKS)
    if zero < 0 or lit[zero + STARTS[0]]:
        return None
    rise = again = last = None  # the edges that no code can have at that time are jerks of the wire
    state = "wait"
    for at in edges[np.searchsorted(edges, zero + STARTS[0], "right") :]:
        if at >= zero + END or state == "wait" and at >= zero + STARTS[1]:
            break
        since = at - rise if rise else 0
        if state == "wait":
            rise, state = at, "one"
        elif state == "one":
            state = "wait" if since < FLASH else "gap"
            rise = None if since < FLASH else rise
        elif state == "gap":
            if since >= APART[DEVICE][1]:
                return None
            again, state = (at, "two") if since >= APART[PERSON][0] else (None, "one")
        elif state == "two":
            last, state = at, "after"
        elif since < WHOLE[0]:
            state = "two"
        else:
            break
    if state != "after" or not WHOLE[0] <= last - rise < WHOLE[1]:
        return None
    return next((code for code, (a, b) in APART.items() if a <= again - rise < b), None)


def job(a):
    case, slip, worst, jerks, seed, tries, *most = a
    longer = (LONGER[0], *most) if most else LONGER
    rng, c = random.Random(repr(a)), Counter()
    if case == "lamp":  # flashes at random, 100 a second, each of 6 to 60 periods
        spans, t = [], 0.0
        while (t := t + rng.expovariate(100 / CARRIER)) < tries * CARRIER:
            if not spans or t > spans[-1][1] + 1:
                spans.append((t, t + rng.uniform(6, 60)))
        got = written(spans, tries * CARRIER + 300)
        near = {int(x // SIZE) - k for x, _ in spans for k in (0, 1)} - {-1, 0}
        c["read"] = sum(read(got, w) is not None for w in near)
        c["of"] = tries
        return (*a[:4], *a[6:]), c
    for _ in range(tries):
        x, y, z = (rng.choice((PERSON, DEVICE)) for _ in range(3))
        off = slip * BIT
        near = [(SIZE + DARK + off, x), (2 * SIZE + DARK - off, y)]
        items, ask = {
            "alone": ([(SIZE + DARK + rng.choice((-off, off)), x)], ((1, x),)),
            "two in a row": (near, ((1, x), (2, y))),
            "three in a row": ([(DARK + off, z), (SIZE + DARK, x), near[1]], ((1, x),)),
            "nobody between two": ([(DARK + off, z), near[1]], ((1, None),)),
            "strayed": ([(SIZE + DARK + off, x)], ((2, None),)),
        }[case]
        got = written(sensor(rng, items, worst, longer), 4 * SIZE + 80, rng, jerks)
        for window, code in ask:
            r = read(got, window)
            c["of"] += 1
            c["lost"] += code is not None and r is None
            c["wrong"] += r is not None and r != code
    return (*a[:4], *a[6:]), c


if __name__ == "__main__":
    print(
        f"{WINDOWS} windows of {SIZE:.2f} periods; a code of {CODE * BIT}, {1e3 * CODE * BIT / CARRIER:.2f} ms; "
        f"dark on each side {DARK:.1f}, {1e6 * DARK / CARRIER:.0f} us; a bit {1e6 * BIT / CARRIER:.0f} us"
    )
    rows = ("alone", "two in a row", "three in a row", "nobody between two")
    jobs = [(c, s, True, 0, q, 125, m) for c in rows for s in SLIPS for q in range(4) for m in (3, 4)]
    jobs += [("two in a row", 0, False, j, q, 500) for j in (3, 10) for q in range(4)]
    jobs += [("strayed", s / 4, True, 0, q, 100) for s in range(12, 25) for q in range(4)]
    jobs += [("lamp", 0, False, 0, q, 200) for q in range(4)]
    got = defaultdict(Counter)
    with Pool() as pool:
        for key, c in pool.imap_unordered(job, jobs):
            got[key] += c
    for most, where in ((3, "sheet"), (4, "maker's note")):
        print(f"at the worst corners of the {where}, each straying towards the other by so many bits:")
        for case in rows:
            each = [got[case, s, True, 0, most] for s in SLIPS]
            said = "; ".join(f"{s}: lost {c['lost']}, wrong {c['wrong']}" for s, c in zip(SLIPS, each))
            print(f"    {case}, of {each[0]['of']}: {said}")
    for j in (3, 10):
        c = got["two in a row", 0, False, j]
        print(f"{j} jerks of the wire in every window: lost {c['lost']}, wrong {c['wrong']} of {c['of']}")
    alone = sum(
        read(written([(2 * SIZE + p, 2 * SIZE + p + n)], 8 * SIZE), w) is not None
        for n in range(5, 220, 3)
        for p in range(0, int(SIZE) + 1, 3)
        for w in range(1, 6)
    )
    c = got["lamp", 0, False, 0]
    print(f"a lone flash of any length read as a code: {alone}; 100 at random a second: {c['read']} in {c['of']} s")
    another = min(s / 4 for s in range(12, 25) if got["strayed", s / 4, True, 0]["wrong"])
    print(f"a code that strays alone is read in its neighbour's window from {another} bits on")
    for ppm, name in ((KEPT, "learnt"), (AVERAGE, "average"), (2 * CRYSTAL, "the worst against the worst")):
        t = [b * BIT / CARRIER / ppm * 1e6 for b in (0.1, another)]
        print(f"a crystal, {name}: a tenth of a bit off in {t[0]:.1f} s, as the neighbour's in {t[1]:.0f}")
    for us in (3.5, 8.7):
        both = 2 * abs(math.cos(math.pi * us * CARRIER / 1e6))
        print(f"two lights as strong, {us} us apart: together {both:.1f} of one")

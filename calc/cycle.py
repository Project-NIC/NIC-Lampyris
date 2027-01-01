"""The cycle of the radio: UWB in places of 0.5 ms, at the wrist a band for every hand.

python3 cycle.py
    some seconds, needs numpy (radio.py does). A calculation with guesses in it, nothing is measured

One number of a thing is its window in the light, its place over UWB and, for a player, his turn at the wrist.
"""

import itertools
import math
import random
import statistics as st

from radio import HEAD, message

CYCLE, HALF, PLACE = 62.5, 31.25, 0.5  # ms
CEILING, THINGS, LAST = 16, 97, 12  # places over UWB: the anchors, the things, the orders and the new ones
PEOPLE, SERVER = 56, 4.0  # ms: an anchor, the server and an anchor again, a guess
BIT = 1680 / 16000  # ms: a bit of a device or of a gun that shines; that of a suit that shines is half as long
BANDS = (2402, 2426, 2450, 2478)  # MHz, for example: the right hand has the first and the third, the left the others


def uwb(n):  # the place of thing n begins
    return (CEILING + n - 1) * PLACE


def light(n, suits, people=PEOPLE):  # its window in the light begins
    if not suits:
        return (n - 1) * 7 * BIT
    return (n - 1) * 5.5 * BIT if n <= people else (people * 5.5 + (n - people - 1) * 7) * BIT


def after(t, place, every=CYCLE):  # the first place that begins at t or later
    return place + every * math.ceil((t - place) / every - 1e-9)


def say(what, values):
    print(f"{what}: {st.mean(values):.0f} ms on average, {max(values):.0f} at the most")


def places():
    assert (CEILING + THINGS + LAST) * PLACE == CYCLE
    end = uwb(THINGS + 1)
    print(f"UWB: the ceiling to {uwb(1):.1f} ms, the things to {end:.1f}, orders and new ones to {CYCLE}")
    for what, data in (("only the clocks or one hit", 4), ("what an anchor heard", 29), ("the longest", 32)):
        assert message(HEAD + data) < 1000 * PLACE - 40  # a pause for the receiver
        print(f"  {what}: {data} bytes of data last {message(HEAD + data):.0f} us of 500")
    both = ", ".join(f"{p} and {(1190 - 11 * p) // 14}" for p in (56, 53, 40, 30, 16))
    print(f"if the suits shine, so many people and devices: {both}")
    assert light(85, False) + 7 * BIT <= CYCLE and light(97, True) + 7 * BIT <= CYCLE


def wrist():
    one = (1 + 4 + 12 + 3) * 8 / 1000  # ms at 1 Mb/s: the run-in, the address, 8 bytes with the seal, the check
    slow = (80 + 256 + 16 + 24 + (12 * 8 + 24 + 3) * 2) / 1000  # the same at 500 kb/s, Bluetooth's long range
    pair = 2 * one + 0.15  # the wrist, a pause, what the hand holds
    assert pair <= PLACE and PEOPLE * PLACE < HALF
    print(f"the wrist at 1 Mb/s: {one:.2f} ms a message, {pair:.2f} there and back of a place of {PLACE}, all the "
          f"players {PEOPLE * PLACE:.0f} ms, twice a cycle; free for pairing 2 x {HALF - PEOPLE * PLACE:.2f}")
    print(f"  at 500 kb/s: {slow:.2f} ms a message, all the players {PEOPLE * (2 * slow + 0.04):.0f} ms, over a cycle")
    worst = max(sum(abs(b - w) <= 11 for b in BANDS) for w in range(2412, 2473))
    print(f"  one Wi-Fi of 20 MHz, wherever it is, takes {worst} of the four bands at the most")
    for n in (1, 2):
        lost = [({0, 2} <= set(hit)) + ({1, 3} <= set(hit)) for hit in itertools.combinations(range(4), n)]
        print(f"  {n} of them jammed: {100 * sum(lost) / 2 / len(lost):.0f} of 100 hands hear nothing")
    print(f"  to new bands in {7 * CYCLE / 1000:.2f} s: two cycles to notice it, one for the server, said in four")
    far = lambda hand: 10 ** ((-40 + 95 - 3 - hand - 40.2) / 20)  # m: nRF52840 hears -95 dBm, 3 dB for the aerials
    print(f"  at -40 dBm, the least there is, heard {far(0):.1f} m far, through a hand of 10 dB {far(10):.1f}")


def suit(cable, board=1e6):  # ms from the wrist to UWB: two cables, two lines on the boards, four programs
    longest = 48 * 10 * (2 / cable + 2 / board) * 1000
    return 2 * longest + 1.0  # on every piece it waits behind another as long


def ways():
    for cable in (250e3, 500e3):
        t = suit(cable)
        print(f"a longest message through the suit at {cable / 1000:.0f} 000 Bd: {t:.1f} ms; between a player's place "
              f"at the wrist and over UWB are {uwb(1) - PLACE:.1f}")
        hit = []
        for s in range(1, PEOPLE + 1):
            at = (s - 1) * PLACE
            over = lambda x: after(after(x, at, HALF) + PLACE + t, uwb(s)) + 0.3 + SERVER  # the server knows
            for v in range(1, PEOPLE + 1):
                if v != s:
                    x = light(v, True) + 5.5 * BIT + 1.0  # the gun has read the suit of v
                    hit.append(after(over(x), 0) + uwb(1) - x)
        say("  the suits shine, who was hit knows it", hit)
    fire = []
    for n in range(PEOPLE + 1, THINGS + 1):  # the transmitter has the place of its charge in every other cycle
        for x in range(2 * 63):  # when the button is pressed; the order is said in two cycles, then the blast
            over = after(x + 1.0, uwb(n), 2 * CYCLE) + 0.3 + SERVER
            fire.append(after(over, 0) + 2 * CYCLE + 60 - x)
    say("from the hand transmitter to the blast", fire)
    know = []
    for s, v in itertools.permutations(range(1, PEOPLE + 1), 2):
        x = light(s, False) + 7 * BIT + 0.5  # the suit of v has read the gun of s
        know.append(after(after(x + 2, uwb(v)) + 0.3 + SERVER, 0) + uwb(1) - x)
    say("the guns shine, the shooter knows it", know)


def load():  # from the sheets and guesses: SPI at 32 MHz, AES 7.2 us a block, 30 us for the rest
    total = HEAD + 32
    work = (total + 33) * 8 / 32 + 20 + (2 * math.ceil((total - 6) / 16) + 2) * 8.2 + 30  # us, one message received
    told = total - 6 + 9  # bytes to the ESP32: without the seal and the check, with the time and the quality
    heard = THINGS + LAST
    busy = lambda messages: 100 * messages * work / 1000 / CYCLE
    print(f"everybody with the longest message: the nRF52833 of an anchor {busy(CEILING - 1 + heard):.0f} %, with "
          f"places of 0.2 ms it was {100 * work / 200:.0f}; its line to the ESP32 at 1 MBd "
          f"{100 * heard * told / 100 / CYCLE:.0f} %; a helmet or a mine {busy(CEILING + LAST):.0f} %; "
          f"128 anchors to the server {128 * heard * told * 8 * 16 / 1e6:.0f} Mb/s")
    said = (CEILING + LAST) / 5  # with five anchors, each of the places
    print(f"an anchor of five is on the air {said * message(total) / CYCLE / 10:.1f} % of the time at the most, of "
          f"sixteen {(CEILING + LAST) / 16 * message(total) / CYCLE / 10:.1f}")
    print(f"messages a second: {PEOPLE * 8 + 41 * 2} when nothing happens, {THINGS * 16} at the most")


def sign_in(new, deaf, seed):  # cycles until all have said their code; who was not heard, waits longer and longer
    r = random.Random(seed)
    wait, tries, cycles = dict.fromkeys(range(new), 0), [0] * new, 0
    hides = [[r.random() < deaf for _ in range(new)] for _ in range(new)]
    while wait:
        cycles += 1
        at = {}
        for u in wait:
            if wait[u]:
                wait[u] -= 1
            else:
                at.setdefault(r.randrange(LAST), []).append((r.randrange(13), u))  # it listens for so many 20 us
        for asked in at.values():
            talk = []
            for start, u in sorted(asked):
                if any(s < start and not hides[max(u, w)][min(u, w)] for s, w in talk):
                    wait[u] = r.randrange(2 ** min(tries[u], 4))
                else:
                    talk.append((start, u))
            if len(talk) == 1:
                del wait[talk[0][1]]
                continue
            for _, u in talk:
                tries[u] += 1
                wait[u] = r.randrange(2 ** min(tries[u], 4))
    return cycles


def nearest(others, tries=4000):  # of 100 pairings so many find a stranger's wrist the strongest; all of it a guess
    r = random.Random(2)

    def heard(near, far, hand):  # dB: the way, a hand in it, fading on sixteen channels
        fade = [(0.866 + r.gauss(0, 0.354)) ** 2 + r.gauss(0, 0.354) ** 2 for _ in range(16)]
        return 10 * math.log10(sum(fade) / 16) - 20 * math.log10(r.uniform(near, far)) - r.uniform(*hand)

    return 100 / tries * sum(
        max(heard(0.5, 1.2, (0, 10)) for _ in range(others)) > heard(0.15, 0.3, (5, 15)) for _ in range(tries))


if __name__ == "__main__":
    places()
    wrist()
    ways()
    load()
    for new, deaf in ((THINGS, 0.3), (209, 0.3), (209, 0.6)):  # 209: 56 suits, 112 guns and 41 other things
        t = [sign_in(new, deaf, seed) / 16 for seed in range(12)]
        print(f"{new} new ones at once, {100 * deaf:.0f} of 100 pairs do not hear each other: "
              f"{st.mean(t):.1f} s on average, {max(t):.1f} at the most")
    print(f"the strongest wrist is a stranger's in {nearest(1):.0f} of 100 pairings with one other close by, "
          f"in {nearest(4):.0f} with four")

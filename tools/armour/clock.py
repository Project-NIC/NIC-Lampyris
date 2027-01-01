"""The clock of a suit that shines and what every part of the body makes of it: the pulses of the PPS, the frame of
eleven bits and what the gun sees.

python3 clock.py ../../suit/armour/clock.svg
"""

import sys

from electronics import BLUE, GREEN, GREY, INK, LINK, PALE, RED, Picture

PARTS = "hlava", "hruď", "záda", "levá ruka", "pravá ruka", "levá noha", "pravá noha"
LEFT, STEP, SHORT, WIDE = 236, 82, 0.19, 0.57  # px; how much of a bit a pulse takes, 10 and 30 us of 52.5
FIRST = LEFT + 1.0 * STEP  # where the frame begins


def lane(p, y, name, lit, colour, note=""):
    p.text(LEFT - 16, y + 20, name, 15, 700, INK, "end")
    p.line([(LEFT, y + 30), (LEFT + 13 * STEP, y + 30)], "#c5ccd3", 1.4)
    for b in lit:
        p.out.append(f'<rect x="{FIRST + b * STEP:g}" y="{y}" width="{STEP}" height="30" fill="{colour}"/>')
    if note:
        p.text(LEFT + 13 * STEP, y - 6, note, 13, 400, GREY, "end")


def draw(name):
    p = Picture(1420, 800)
    p.text(28, 46, "Jedny hodiny pro celý oblek", 27, 700, INK, "start")
    p.text(28, 74, "přilba posílá jeden puls na každý bit, 19 040 za vteřinu; široký puls říká: teď začíná rámec tohohle hráče", 15.5, 400, GREY, "start")
    top = 118
    for b in range(14):
        x = LEFT + b * STEP
        edge = b in (1, 12)
        p.line([(x, top), (x, 640)], RED if edge else "#e1e5e9", 2 if edge else 1.2)
    for b in range(11):
        p.text(FIRST + (b + 0.5) * STEP, top + 14, str(b + 1), 14, 700, GREY)
    words = ["tma", "start", *["část"] * 7, "stop", "tma"]
    for b, w in enumerate(words):
        p.text(FIRST + (b + 0.5) * STEP, top + 32, w, 12.5, 400, GREY)
    y = 176  # the pulses: every one ends where a bit begins
    p.text(LEFT - 16, y + 24, "hodiny (PPS)", 15, 700, LINK, "end")
    d = [(LEFT, y + 34)]
    for b in range(1, 14):
        x, w = LEFT + b * STEP, (WIDE if b in (1,) else SHORT) * STEP
        d += [(x - w, y + 34), (x - w, y), (x, y), (x, y + 34)]
    p.line(d, LINK, 3)
    p.text(LEFT + 0.62 * STEP, y + 54, "široký", 13, 700, LINK)
    y = 256
    for k, part in enumerate(PARTS):
        lane(p, y + 43 * k, part, (1, 2 + k, 9), GREEN)
    lane(p, 584, "co vidí puška", (1, 5, 9), BLUE)
    p.text(LEFT - 16, 624, "míří na levou ruku", 13, 400, GREY, "end")
    p.text(28, 678, "Každý procesor jen počítá pulsy od konce širokého a rozsvítí tři bity: start, ten svůj a stop.", 15.5, 700, INK, "start")
    p.text(28, 706, "Puška vidí rozsvícený bit 6, a to je levá ruka. Kdo to je, pozná podle okna: každý oblek má široký puls jindy.", 15, 400, INK, "start")
    p.text(28, 734, "Od jednoho širokého pulsu k druhému je jich vždycky 1190. Když to nesedí, procesor jede dál podle svého krystalu a počká na další široký.", 15, 400, GREY, "start")
    p.text(28, 762, "Rámec trvá 0,58 ms a jeden bit 52,5 µs. Zařízení svítí za obleky, dvakrát pomaleji: na jejich bit připadnou dva pulsy.", 15, 400, GREY, "start")
    p.write(name)


if __name__ == "__main__":
    draw(sys.argv[1] if len(sys.argv) > 1 else "clock.svg")

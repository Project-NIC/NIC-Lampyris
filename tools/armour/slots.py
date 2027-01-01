"""One cycle of the light, whoever shines: the people first, the devices behind them, and the codes that they send.

python3 slots.py ../../suit/armour/slots.svg
"""

import sys

from electronics import BLUE, GREY, INK, LINK, Picture

CYCLE, WINDOW, SUIT, PEOPLE = 595, 7, 5.5, 56  # bits of 9520 Bd; a window, the frame of a suit; calc/slots.py
LEFT, WIDE, DARK, PALE = 28, 1364, "#2b2f35", "#c9d1d9"


def cycle(p, y, head, sub, each, who, much):  # one row: so many people, the rest devices
    p.text(LEFT, y, head, 19, 700, INK, "start")
    p.text(LEFT, y + 23, sub, 14.5, 400, GREY, "start")
    one, top, high = WIDE / CYCLE, y + 38, 82
    devices = int((CYCLE - PEOPLE * each) // WINDOW)
    edge = LEFT + PEOPLE * each * one
    p.out.append(f'<rect x="{LEFT}" y="{top}" width="{WIDE}" height="{high}" fill="{PALE}"/>')
    for x, n, size, fill, name in (
        (LEFT, PEOPLE, each, BLUE, f"{PEOPLE} {who}"),
        (edge, devices, WINDOW, LINK, f"{devices} zařízení"),
    ):
        wide = n * size * one
        p.out.append(f'<rect x="{x:.1f}" y="{top}" width="{wide:.1f}" height="{high}" fill="{fill}"/>')
        for i in range(1, n):
            p.line([(x + i * size * one, top + high - 12), (x + i * size * one, top + high)], "#ffffff", 1)
        p.text(x + wide / 2, top + 34, name, 19, 700, "#fff")
        p.text(x + wide / 2, top + 57, much if fill == BLUE else "rychlost 9 520", 14.5, 400, "#fff")


def code(p, x, y, head, sub, cells, each):
    p.text(x, y, head, 19, 700, INK, "start")
    p.text(x, y + 23, sub, 14.5, 400, GREY, "start")
    for i, (bit, fill, name) in enumerate(cells):
        at = x + i * each
        p.out.append(
            f'<rect x="{at}" y="{y + 38}" width="{each - 5}" height="50" rx="6" fill="{fill}" stroke="{INK}" '
            'stroke-width="1.3"/>'
        )
        p.text(at + (each - 5) / 2, y + 70, bit, 20, 700, "#fff")
        if name:
            p.text(at + (each - 5) / 2, y + 108, name, 13, 400, GREY)


def draw(name):
    p = Picture(1420, 850)
    p.text(LEFT, 46, "Jeden cyklus světla: 62,5 ms, šestnáctkrát za sekundu", 27, 700, INK, "start")
    p.text(LEFT, 74, "každý má svoje okénko, čas všem dává UWB, nikdy nesvítí dva naráz", 15.5, 400, GREY, "start")
    cycle(p, 116, "Když svítí pušky", "85 stejných okének po 7 bitech: 7 × 16 × 85 = 9 520 za sekundu", WINDOW,
          "hráčů", "rychlost 9 520")  # fmt: skip
    cycle(p, 276, "Když svítí obleky", "oblek svítí dvakrát rychleji, jeho 11 bitů zabere místo pěti a půl", SUIT,
          "obleků", "rychlost 19 040")  # fmt: skip
    p.text(LEFT, 428, "Poměr si zvolíte před zápasem a UWB ho řekne všem: 16 hráčů a 69 zařízení, nebo 53 a 32, když svítí pušky; s obleky 72 a 43.", 16, 700, INK, "start")  # fmt: skip
    seven = lambda bits, fill: [(b, fill if b == "1" else DARK, "tma" if i in (0, 6) else "") for i, b in enumerate(bits)]
    code(p, LEFT, 480, "Člověk: 11011", "vystřelila puška", seven("0110110", BLUE), 92)
    code(p, 730, 480, "Zařízení: 11101", "granát, mina, nálož, věž", seven("0111010", LINK), 92)
    parts = "hlava", "hruď", "záda", "l. ruka", "p. ruka", "l. noha", "p. noha"
    suit = [("0", DARK, "tma"), ("1", BLUE, "začátek"), *(("1", BLUE, t) for t in parts)]
    code(p, LEFT, 640, "Oblek, když svítí: 11 bitů", "začátek a konec svítí celý oblek, mezi tím jedna část těla po druhé; "
         "čte ho puška a věž", [*suit, ("1", BLUE, "konec"), ("0", DARK, "tma")], 112)  # fmt: skip
    p.text(LEFT, 800, "Zařízení čtou čidla na obleku, ať svítí kdokoli. Čí to zařízení je, ví hra.", 16, 700, INK, "start")
    p.text(LEFT, 828, "Spočítáno, nic není změřené.", 14.5, 400, GREY, "start")
    p.write(name)


if __name__ == "__main__":
    draw(sys.argv[1] if len(sys.argv) > 1 else "slots.svg")

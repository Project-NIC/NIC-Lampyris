"""The plate of the armour cut across, two of its sensors in their pockets, how it shines and what it does.

python3 plate.py ../../suit/armour/plate.svg
"""

import os
import random
import sys

from electronics import BLUE, GREY, INK, LINK, Picture

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../calc"))
from plate import THICK, glow  # noqa: E402

LIGHT = "#8e44ad"


def draw(name):
    p = Picture(1420, 850)
    p.text(28, 46, "Jeden plát pro oba způsoby", 27, 700, INK, "start")
    p.text(28, 74, "světlo v něm jde oběma směry: LED z hran ho rozsvítí, nebo čidla uvidí, co na něj padne", 15.5, 400, GREY, "start")
    p.text(28, 122, "řez plátem", 18, 700, INK, "start")
    x0, x1, y = 150, 820, 232
    k = 20  # px a millimetre of its thickness
    high = round(THICK * 1e3 * k)
    plate = y, y + high
    p.out.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{high}" fill="#dcebfb" stroke="#5b7fa6" stroke-width="1.4"/>')
    for fill, top, h in (("#2b2f35", y - 7, 7), ("#fff", plate[1], 9)):  # the black on its face, the white on its back
        p.out.append(f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{h}" fill="{fill}" stroke="#2b2f35" stroke-width="1"/>')
    # the pockets as an ordinary drill leaves them, the sensors in them
    R, cone = 2.55, 1.53
    deep = plate[1] - 2.5 * k
    wall = deep + cone * k
    case, ball = plate[1] + 1, 2.37 * k
    for mid in (x0 + (x1 - x0) / 4, x1 - (x1 - x0) / 4):
        p.out.append(f'<path d="M{mid - R * k} {plate[1] + 1} V{wall} L{mid} {deep} L{mid + R * k} {wall} V{plate[1] + 1} Z" fill="#fff" stroke="#5b7fa6" stroke-width="1.4"/>')
        p.out.append(f'<rect x="{mid - 3 * k}" y="{case}" width="{6 * k}" height="{3.9 * k}" rx="5" fill="{BLUE}"/>')
        p.out.append(f'<path d="M{mid - ball} {case} A{2.5 * k} {2.5 * k} 0 0 1 {mid + ball} {case} Z" fill="{BLUE}"/>')
        p.text(mid, case + 46, "TSDP34156", 14, 700, "#fff")
    rng = random.Random(4)
    steps = int((x1 - x0) / 9)  # the matt face
    p.line([(x0 + (x1 - x0) * n / steps, plate[0] + 1 + rng.uniform(0, 5)) for n in range(steps + 1)], "#5b7fa6", 1.6)
    for side, x in ((1, x0), (-1, x1)):  # the LEDs along the two straight edges
        p.out.append(f'<rect x="{min(x - side * 26, x - side * 20):g}" y="{plate[0]}" width="6" height="{high}" fill="{LINK}"/>')
        p.out.append(f'<rect x="{min(x - side * 20, x - side * 4):g}" y="{plate[0] + (high - 42) / 2:g}" width="16" height="42" rx="2" fill="{LIGHT}"/>')
    p.line([(x0 + 2, y + high / 2), (x0 + 48, plate[1] - 2), (x0 + 96, plate[0] + 3)], LIGHT, 2.5)
    for u in (-44, 0, 44):
        p.line([(x0 + 96, plate[0] + 2), (x0 + 96 + u, plate[0] - 62)], LIGHT, 2.5, "7 5")
    p.text(x0 + 96, plate[0] - 72, "svítí oblek", 13.5, 700, LIGHT)
    hit = (x0 + x1) / 2 + 60
    p.line([(hit, plate[0] - 62), (hit, plate[0] + 2)], BLUE, 2.5, "7 5")
    p.line([(hit, plate[0] + 2), (hit - 50, plate[1] - 2), (hit - 110, plate[0] + 3), (x0 + (x1 - x0) / 4 + R * k + 4, wall + 12)], BLUE, 2.5)
    p.text(hit, plate[0] - 72, "svítí puška", 13.5, 700, BLUE)
    notes = (
        (y - 8, "nahoře nátěr, který pustí infračervené", "černý nebo maskáčový"),
        (y + high / 2, f"jeden kus čirého akrylu, {1e3 * THICK:.0f} mm", "matný z obou stran už od výroby, ne od spreje"),
        (y + high + 12, "dole a na hranách bílý nástřik", "odráží světlo zpátky; nepřijde do důlků a na hrany s LED"),
    )
    for at, one, two in notes:
        p.text(x1 + 60, at, one, 14.5, 700, INK, "start")
        p.text(x1 + 60, at + 19, two, 13.5, 400, GREY, "start")
    p.text(x0 - 26, 448, "pásek s LED, jen když svítí oblek, na dvou rovných hranách", 14, 700, LIGHT, "start")
    p.text(x0 - 26, 470, "důlky: vrták 5,1 mm se špičkou 118°, 2,5 mm hluboko, stěna zůstane matná", 14, 700, BLUE, "start")
    # the plate from above, as it shines
    top = 522
    p.text(28, top, "plát shora, když svítí oblek", 18, 700, INK, "start")
    out = glow((THICK, 0.12))
    out = out / out.max()
    stops = "".join(f'<stop offset="{(n + 0.5) / len(out):.3f}" stop-color="{LIGHT}" stop-opacity="{0.08 + 0.8 * v:.2f}"/>' for n, v in enumerate(out))
    p.out.append(f'<defs><linearGradient id="g">{stops}</linearGradient></defs>')
    p.out.append(f'<rect x="28" y="{top + 24}" width="420" height="170" rx="8" fill="url(#g)" stroke="{INK}" stroke-width="1.6"/>')
    p.text(238, top + 222, "kraje svítí, střed je tmavší", 15.5, 700)
    p.text(238, top + 244, "zbrani to nevadí, vidí kus velký jako dlaň", 14, 400, GREY)
    for i, (head, right, other, none, colour) in enumerate((("svítí oblek", 88, 6, 6, LIGHT), ("svítí puška, jeden kód", 82, 16, 2, BLUE))):
        x = 490 + i * 462
        p.box(x, top + 24, 420, 170, colour, "#ffffff", 2)
        p.text(x + 210, top + 56, head, 16, 700, colour)
        p.text(x + 210, top + 112, f"{right} ze 100", 34, 700, INK)
        p.text(x + 210, top + 140, "ran pozná správnou část těla", 14.5, 400, GREY)
        p.text(x + 210, top + 172, f"jinou část {other}, nic {none}", 14.5, 400, GREY)
    p.text(28, 812, f"Spočítáno pro plát široký 12 cm, silný {1e3 * THICK:.0f} mm a nátěr, který pustí 90 % infračerveného. Nic není změřené.", 14.5, 400, GREY, "start")
    p.write(name)


if __name__ == "__main__":
    draw(sys.argv[1] if len(sys.argv) > 1 else "plate.svg")

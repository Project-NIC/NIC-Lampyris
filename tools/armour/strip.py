"""A strip of the trunk: bent hot to the body, lit from straight ends, held on the overall by hook and loop.

python3 strip.py ../../suit/armour/strip.svg
"""

import math
import sys

from electronics import BLUE, GREEN, GREY, INK, LINK, Picture

CLOTH, LIT, BLACK, WHITE, SKIN = "#8e3b46", "#cfe4fb", "#2b2f35", "#ffffff", "#f1d9c7"
EYE, LED, PLUG = BLUE, "#8e44ad", LINK  # a sensor is blue and infrared light violet in every picture


def arc(p, cx, cy, r, a, b, w, colour, cap="butt"):  # 0 is up, clockwise, degrees
    pts = [(cx + r * math.sin(math.radians(a + (b - a) * i / 120)), cy - r * math.cos(math.radians(a + (b - a) * i / 120))) for i in range(121)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    p.out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="{cap}"/>')


def key(p, x, y, colour, one, two):
    p.out.append(f'<rect x="{x}" y="{y - 13}" width="22" height="16" rx="3" fill="{colour}" stroke="{INK}" stroke-width="1"/>')
    p.text(x + 34, y, one, 15.5, 700, INK, "start")
    p.text(x + 34, y + 19, two, 13.5, 400, GREY, "start")


def draw(name):
    p = Picture(1420, 800)
    p.text(28, 46, "Pásek na suchý zip", 27, 700, INK, "start")
    p.text(28, 74, "středně tuhý, ohnutý za tepla podle těla; vycvaknout konektor, strhnout, overal vyprat", 15.5, 400, GREY, "start")
    # the belly from above
    p.text(28, 122, "břicho shora", 18, 700, INK, "start")
    cx, cy = 330, 430
    p.out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="196" ry="196" fill="{SKIN}"/>')
    p.text(cx, cy + 6, "tělo", 16, 700, "#8a6a55")
    arc(p, cx, cy, 200, -180, 180, 7, CLOTH)
    ends = (-74, -25.4, 25.4, 74)
    for a in (-62, -37, -12, 12, 37, 62):
        arc(p, cx, cy, 209, a - 5, a + 5, 11, GREEN)
    for a, b in zip(ends, ends[1:]):
        arc(p, cx, cy, 217, a + 1, b - 1, 6, INK)
        arc(p, cx, cy, 217, a + 1.2, b - 1.2, 4, WHITE)
        arc(p, cx, cy, 226, a + 1.8, b - 1.8, 12, LIT)
        arc(p, cx, cy, 234, a + 1, b - 1, 4, BLACK)
        for m in (a + (b - a) / 4, b - (b - a) / 4) if a < 0 < b else ((a + b) / 2,):
            arc(p, cx, cy, 217, m - 1.3, m + 1.3, 15, EYE)
        for e in (a + 1.2, b - 1.2):
            t = math.radians(e)
            p.line([(cx + 220 * math.sin(t), cy - 220 * math.cos(t)), (cx + 232 * math.sin(t), cy - 232 * math.cos(t))], LED, 6)
    for a in range(-68, 69, 8):
        if min(abs(a - e) for e in ends) > 4:
            t = math.radians(a)
            p.line([(cx + 241 * math.sin(t), cy - 241 * math.cos(t)), (cx + 258 * math.sin(t), cy - 258 * math.cos(t))], LED, 2)
    t = math.radians(79)
    x, y = cx + 226 * math.sin(t), cy - 226 * math.cos(t)
    p.out.append(f'<rect x="{x - 9:.0f}" y="{y - 2:.0f}" width="22" height="30" rx="4" fill="{PLUG}" stroke="{INK}" stroke-width="1.2"/>')
    p.text(x + 32, y + 46, "konektor", 14, 700, PLUG)
    p.text(cx, 664, "jeden pásek = tři pláty po 12 cm vedle sebe, jeden konektor", 15, 700)
    p.text(cx, 687, "každý plát má na zádech svůj suchý zip", 14, 400, GREY)
    # the strips over each other, cut from the side
    p.text(690, 122, "pásky nad sebou, řez z boku", 18, 700, INK, "start")
    x0 = 760
    p.out.append(f'<rect x="{x0 - 56}" y="150" width="50" height="482" fill="{SKIN}"/>')
    p.line([(x0, 150), (x0, 632)], CLOTH, 7)
    for i in range(3):
        top = 168 + 148 * i
        g = []
        for dx, w, h, fill in ((17, 5, 132, WHITE), (22, 14, 132, LIT), (36, 5, 132, BLACK)):
            g.append(f'<rect x="{dx}" y="0" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="1"/>')
        g += [f'<rect x="6" y="{h}" width="22" height="16" rx="2" fill="{EYE}"/>' for h in (58,)]
        p.out.append(f'<g transform="translate({x0} {top})">' + "".join(g) + "</g>")
        for y in (top + 12, top + 84):
            p.out.append(f'<rect x="{x0 + 4}" y="{y}" width="13" height="36" fill="{GREEN}" stroke="{INK}" stroke-width="1"/>')
    p.text(690, 664, "plát je z jednoho kusu, nic nepřečnívá", 15, 700, INK, "start")
    p.text(690, 687, "ohýbá se pružný overal mezi pásky", 14, 400, GREY, "start")
    # what is what
    for k, a in enumerate(
        (
            (BLACK, "nátěr nahoře", "černý nebo maskáčový, pustí infračervené"),
            (LIT, "matný plast 5 mm", "matný z obou stran od výroby, z jednoho kusu"),
            (EYE, "čidla v důlcích", "uprostřed dvě, v bocích po jednom, ať svítí kdokoli"),
            (LED, "LED", "jen když svítí oblek, a jen na rovných koncích"),
            (WHITE, "bílý nástřik dole", "odráží světlo zpátky do plátu"),
            (GREEN, "suchý zip", "háčky na pásku, smyčky na overalu"),
            (CLOTH, "pružný overal", "jde sundat a vyprat"),
            (PLUG, "konektor", "jeden na pásek"),
        )
    ):
        key(p, 1010, 166 + 58 * k, *a)
    p.text(28, 754, "Na rukou a nohou zůstávají tři pláty dokola, také ohnuté za tepla; LED jsou na jejich rovných hranách po délce.", 15.5, 700, INK, "start")
    p.text(28, 780, "Spočítáno, nic není změřené.", 14, 400, GREY, "start")
    p.write(name)


if __name__ == "__main__":
    draw(sys.argv[1] if len(sys.argv) > 1 else "strip.svg")

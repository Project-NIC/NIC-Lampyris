"""A limb's piece as old armour had it: three plates round, opened on the inner side, a cup over the elbow.

python3 plates.py ../../suit/armour/plates.svg
"""

import math
import sys

from electronics import BLUE, GREEN, GREY, INK, LINK, PALE, RED, Picture

STEEL, SKIN = "#5b6470", "#f1d9c7"


def arc(cx, cy, r, a, b, w, colour):  # a bent plate cut across, from the angle a to b, 0 is up, clockwise
    q = [math.radians(a + (b - a) * i / 24) for i in range(25)]
    pts = [(cx + r * math.sin(t), cy - r * math.cos(t)) for t in q]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def spot(cx, cy, r, a):
    t = math.radians(a)
    return cx + r * math.sin(t), cy - r * math.cos(t)


def ball(p, x, y, r, fill, edge="#fff", w=1.6):
    p.out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="{w}"/>')


def ring(p, cx, cy, spread, head):  # three plates; spread is how far the two outer ones are opened
    r, w = 92, 17
    p.out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="64" ry="60" fill="{SKIN}" stroke="#c9a58c" stroke-width="1.5"/>')
    p.text(cx, cy + 5, "ruka", 14, 700, "#8a6a55")
    p.out.append(arc(cx, cy, r, -54, 54, w, STEEL))  # the outer plate stays
    for side in (-1, 1):
        hx, hy = spot(cx, cy, r, side * 60)
        t = math.radians(-side * spread)
        moved = []
        for i in range(25):
            x, y = spot(cx, cy, r, side * (66 + (174 - 66) * i / 24))
            dx, dy = x - hx, y - hy
            moved.append((hx + dx * math.cos(t) - dy * math.sin(t), hy + dx * math.sin(t) + dy * math.cos(t)))
        p.out.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in moved) + f'" fill="none" stroke="{STEEL}" stroke-width="{w}" stroke-linecap="round"/>')
        ball(p, hx, hy, 7, "#fff", INK, 2.5)
        ball(p, *moved[12], 6, BLUE)
        ex, ey = moved[24]
        if spread:
            ball(p, ex, ey, 7, RED)
    ball(p, *spot(cx, cy, r, 0), 6, BLUE)
    if not spread:
        x, y = spot(cx, cy, r, 180)
        p.out.append(f'<rect x="{x - 19:.1f}" y="{y - 11:.1f}" width="38" height="22" rx="5" fill="{RED}" stroke="#fff" stroke-width="1.6"/>')
    p.text(cx, cy - 122, head, 16, 700)


def draw(name):
    p = Picture(1420, 850)
    p.text(28, 46, "Ruka jako u staré zbroje", 27, 700, INK, "start")
    p.text(28, 74, "tři pláty dokola, otevírají se na vnitřní straně; loket kryje miska na páscích", 15.5, 400, GREY, "start")
    # the arm from the side: upper arm, elbow, forearm, glove
    p.text(28, 122, "celá ruka zvenku", 18, 700, INK, "start")
    y = 220
    p.out.append(f'<path d="M60 {y - 62} L470 {y - 50} L560 {y - 46} L960 {y - 30} L1090 {y - 28} L1090 {y + 40} L960 {y + 44} L560 {y + 58} L470 {y + 60} L60 {y + 74} Z" fill="{SKIN}" stroke="#c9a58c" stroke-width="1.5"/>')
    def bands(x0, x1, t0, b0, t1, b1, label):  # a piece of three plates; two seams are seen
        p.out.append(f'<path d="M{x0} {t0} L{x1} {t1} L{x1} {b1} L{x0} {b0} Z" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>')
        for k in (0.27, 0.76):
            p.line([(x0, t0 + (b0 - t0) * k), (x1, t1 + (b1 - t1) * k)], "#d0d7de", 2.4)
        p.text((x0 + x1) / 2, (t0 + b0 + t1 + b1) / 4 + 6, label, 16, 700, "#fff")
    bands(90, 400, y - 76, y + 88, y - 66, y + 74, "nadloktí: 3 pláty")
    bands(640, 940, y - 60, y + 70, y - 44, y + 56, "předloktí: 3 pláty")
    for x in (424, 452, 588, 616):  # the straps of the cup
        p.line([(x, y - 58), (x, y + 66)], "#8a5a2b", 9)
    p.out.append(f'<ellipse cx="520" cy="{y + 4}" rx="56" ry="76" fill="#78828f" stroke="{INK}" stroke-width="2"/>')
    p.text(520, y + 1, "miska", 15, 700, "#fff")
    p.text(520, y + 20, "lokte", 15, 700, "#fff")
    p.out.append(f'<rect x="972" y="{y - 34}" width="112" height="78" rx="12" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>')
    p.text(1028, y + 10, "rukavice", 15, 700, "#fff")
    p.text(520, y + 108, "dva pásky nad loktem a dva pod ním: ruka se ohne a miska jede s ní", 14, 400, GREY)
    p.text(1120, y - 40, "Proč je to dobré:", 15.5, 700, INK, "start")
    for k, t in enumerate(("nic se nenavléká přes ruku", "sedne na tlustou i tenkou ruku", "loket zůstane volný")):
        p.text(1120, y - 14 + 24 * k, "· " + t, 14.5, 400, INK, "start")
    # the piece cut across
    top = 560
    p.text(28, top - 168, "řez předloktím", 18, 700, INK, "start")
    ring(p, 210, top + 20, 0, "zavřené")
    ring(p, 600, top + 20, 62, "otevřené")
    x = 860
    for k, (c, one, two) in enumerate((("hinge", "kloub", "dva na každém dílu, plát se na něm odklopí"), (RED, "zámek na vnitřní straně", "dva až tři po délce"), (BLUE, "čidla", "v důlcích zespodu, v každém plátu tři po délce, na dílu devět"), (STEEL, "plát", "matný plast 5 mm, zvenku černý, zespodu a na hranách bílý"))):
        yy = top - 96 + 50 * k
        if c == "hinge":
            ball(p, x, yy - 5, 8, "#fff", INK, 2.5)
        else:
            ball(p, x, yy - 5, 8, c)
        p.text(x + 22, yy - 2, one, 15.5, 700, INK, "start")
        p.text(x + 22, yy + 17, two, 14, 400, GREY, "start")
    p.box(838, top + 108, 560, 74, LINK, "#fff8f0")
    p.text(1118, top + 138, "každý plát má jeden konektůrek, tady o 7 kontaktech", 16, 700)
    p.text(1118, top + 162, "čidla 3, jejich napájení 2, LED 2; když svítí zbraň, ty dva zůstanou prázdné", 13.5, 400, GREY)
    p.text(28, 800, "Lýtko a stehno jsou stejné: tři pláty dokola a přes koleno miska na páscích. Drátky mezi pláty vedou přes klouby.", 15.5, 700, INK, "start")
    p.text(28, 828, "Zavřené pláty obejmou ruku celou, takže vnitřní strana už není slepá.", 14.5, 400, GREY, "start")
    p.write(name)


if __name__ == "__main__":
    draw(sys.argv[1] if len(sys.argv) > 1 else "plates.svg")

"""How a plate is held on the elastic overall: studs, points welded by ultrasound, a sandwich with a hem of cloth.

python3 attach.py ../../suit/armour/attach.svg
"""

import sys

from electronics import GREEN, GREY, INK, LINK, RED, Picture

CLOTH, LIT = "#8e3b46", "#dcebfb"


def plate(p, x, y, w, hem=0):  # one piece of plastic, black on its face, white on its back
    for dy, h, fill in ((14, 9, "#2b2f35"), (23, 28, LIT), (51, 9, "#ffffff")):
        p.out.append(f'<rect x="{x}" y="{y + dy}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>')


def cloth(p, x0, x1, y, wave=5):
    d, n = f"M{x0} {y}", 14
    for i in range(1, n + 1):
        a = x0 + (x1 - x0) * i / n
        d += f" Q{a - (x1 - x0) / n / 2:.1f} {y + (wave if i % 2 else -wave)} {a:.1f} {y}"
    p.out.append(f'<path d="{d}" fill="none" stroke="{CLOTH}" stroke-width="6" stroke-linecap="round"/>')


def draw(name):
    p = Picture(1420, 640)
    p.text(28, 46, "Jak pláty drží na pružném overalu", 27, 700, INK, "start")
    p.text(28, 74, "řez plátem; světlo svítí nahoru, tělo je dole", 15.5, 400, GREY, "start")
    ways = (
        ("1. cvoky", "plát se na overal nacvakne", (("plát jde sundat a vyměnit", 1), ("overal jde vyprat", 1), ("dá se vyrobit doma", 1), ("cvok nesmí tlačit do těla", 0)), "na první obleky"),
        ("2. navařený v bodech", "ultrazvukem, jen v několika místech", (("tenké a rovné, nic netlačí", 1), ("bílá vrstva zůstane celá", 1), ("plát už nejde sundat", 0), ("chce stroj", 0)), "pro velkou výrobu"),
        ("3. sendvič s lemem", "látka je součást plátu a kouká 10 cm ven", (("oblek se z dílů sešije", 1), ("nic neprochází plátem", 1), ("po rozbití se díl vypárá", 0), ("chce lis a šicí dílnu", 0)), "pro velkou výrobu"),
    )
    for i, (head, what, points, use) in enumerate(ways):
        x, y, w = 28 + i * 462, 208, 260
        px = x + 80
        p.box(x, 100, 436, 510, "#d0d7de", "#ffffff", 1.4)
        p.text(x + 218, 134, head, 19, 700)
        p.text(x + 218, 160, what, 14, 400, GREY)
        plate(p, px, y, w)
        if i == 0:
            cloth(p, x + 18, x + 418, y + 78)
            for k in (0.14, 0.5, 0.86):
                a = px + w * k
                p.line([(a, y + 60), (a, y + 90)], "#c9a227", 7)
                p.out.append(f'<rect x="{a - 15:.0f}" y="{y + 88}" width="30" height="8" rx="4" fill="#c9a227" stroke="{INK}" stroke-width="1"/>')
        elif i == 1:
            cloth(p, x + 18, x + 418, y + 68, 4)
            for k in (0.08, 0.36, 0.64, 0.92):
                a = px + w * k
                p.out.append(f'<ellipse cx="{a:.0f}" cy="{y + 64}" rx="13" ry="7" fill="{LINK}" stroke="{INK}" stroke-width="1"/>')
        else:
            for side in (x + 18, px + w):
                cloth(p, side, side + (px - x - 18 if side < px else x + 418 - px - w), y + 53, 4)
            p.out.append(f'<rect x="{px - 2}" y="{y + 48}" width="{w + 4}" height="9" fill="{CLOTH}"/>')
            for a in (x + 30, x + 406):
                p.line([(a, y + 40), (a, y + 66)], INK, 2.5, "4 4")
            p.text(x + 218, y + 92, "tady se díly sešijí po obou stranách", 13, 400, GREY)
        for k, (words, good) in enumerate(points):
            yy = 352 + 32 * k
            p.text(x + 40, yy, "+" if good else "–", 22, 700, GREEN if good else RED, "start")
            p.text(x + 66, yy - 1, words, 15, 400, INK, "start")
        p.out.append(f'<rect x="{x + 118}" y="522" width="200" height="30" rx="8" fill="{GREEN if i == 0 else GREY}"/>')
        p.text(x + 218, 542, use, 14.5, 700, "#fff")
        p.text(x + 218, 584, ("cvoky jsou jen na pár místech bílé strany", "body jsou jen na pár místech bílé strany", "látka je na bílé straně")[i], 13.5, 400, GREY)
    p.write(name)


if __name__ == "__main__":
    draw(sys.argv[1] if len(sys.argv) > 1 else "attach.svg")

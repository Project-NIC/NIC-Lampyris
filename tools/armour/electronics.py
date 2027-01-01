"""The electronics of the suit as blocks: seven links from the main unit, one processor on every part of the body, and the
inside of an arm whoever shines. Writes two SVGs; the counts under the picture are summed from the tables.

python3 electronics.py ../../suit/armour/electronics.svg ../../suit/armour/arm.svg
"""

import html
import sys

import words

LINK, PIECE, RED, GREEN, BLUE = "#f08a1f", "#d2a800", "#d6453d", "#2fa84f", "#2f6fd8"
INK, GREY, PALE, DASH = "#1f2328", "#57606a", "#f6f8fa", "#8b949e"
SMALL, BIG = "STM32H523RET6", "STM32H563VGT6"
MOST = 9  # sensors that hang on a cable between two pieces
WIRES = MOST + 2 + 6  # of that cable: the sensors, 3.3 V and the ground, six for the LEDs
# a part of the body: its name, the piece with the board, its radio, the other pieces above and below; then how many
# sensors the three have (calc/plate.py)
ARM = "předloktí s loktem", "E73: zbraň", "nadloktí s ramenem", "rukavice", (9, 9, 9)
LEG = "bérec s kolenem", "", "stehno", "bota", (9, 9, 9)
PARTS = [
    ("levá ruka", *ARM),
    ("levá noha", *LEG),
    ("hlava", "přilba", "ISP3080: UWB", None, "nákrčník", (12, 0, 6)),
    ("hruď", "hruď, břicho, boky", "", None, "pod pasem", (14, 0, 4)),
    ("záda", "záda a žebra", "", None, "bedra", (14, 0, 4)),
    ("pravá noha", *LEG),
    ("pravá ruka", *ARM),
]


class Picture:
    def __init__(self, w, h):
        self.w, self.h, self.out = w, h, [f'<rect width="{w}" height="{h}" fill="#fff"/>']

    def text(self, x, y, s, size=14, weight=400, fill=INK, anchor="middle"):
        s = words.say(s)
        self.out.append(
            f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{html.escape(s)}</text>'
        )

    def line(self, pts, colour, width=4, dash=""):
        d = "M" + " L".join(f"{x:g} {y:g}" for x, y in pts)
        self.out.append(
            f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" '
            f'stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
        )

    def box(self, x, y, w, h, edge=INK, fill=PALE, width=1.6, dash=""):
        self.out.append(
            f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="9" fill="{fill}" stroke="{edge}" '
            f'stroke-width="{width}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
        )

    def chip(self, x, y, w, name, colour=GREEN, h=20):
        self.out.append(f'<rect x="{x - w / 2:g}" y="{y:g}" width="{w:g}" height="{h}" rx="4" fill="{colour}"/>')
        self.text(x, y + h / 2 + 4.3, name, 12, 700, "#fff")

    def count(self, x, y, n, colour):
        self.out.append(f'<rect x="{x - 13:g}" y="{y - 11:g}" width="26" height="19" rx="4" fill="#fff"/>')
        self.text(x, y + 4, str(n), 14, 700, colour)

    def write(self, name):
        with open(name, "w") as f:
            f.write(
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" font-family="DejaVu Sans, Verdana, sans-serif">'
                + "".join(self.out)
                + "</svg>\n"
            )


def sensors(n):
    return f"{n} čidlo" if n == 1 else f"{n} čidla" if n < 5 else f"{n} čidel"


def whole(name):
    p, w, bw = Picture(1420, 800), 198, 172
    p.text(28, 46, "Sedm linek, na každé části těla jeden procesor", 27, 700, INK, "start")
    p.text(28, 74, "procesor ruky je v předloktí a procesor nohy v bérci, tedy uprostřed; sousední díly k němu vedou svůj kabel", 15, 400, GREY, "start")
    top, hub = 100, 62
    p.box(20, top, 7 * w - 6, hub)
    mid = 20 + 3.5 * w - 3
    p.text(mid - 90, top + 38, "hlavní jednotka na zádech", 16, 700, INK, "end")
    p.chip(mid, top + 20, 150, BIG, GREEN, 24)
    p.text(mid + 90, top + 38, "napájení a nabíjení, sama žádná čidla nečte", 13.5, 400, GREY, "start")
    p.box(1190, 22, 216, 46, RED, "#fff")
    p.text(1298, 50, "články na opasku", 14.5, 700)
    p.line([(1298, 68), (1298, top)], RED)
    p.text(1322, 90, "8", 14, 700, RED)
    ya, yb, yc = 246, 354, 524  # the piece above, the one with the board, the one below
    total = pieces = 0
    for i, (part, board, radio, above, below, (here, over, under)) in enumerate(PARTS):
        x = 20 + w * i + w / 2 - 3
        own = here + over + under
        total += own
        p.text(x, 216, f"{part}: {sensors(own)}", 14, 700, GREY)
        side = x - bw / 2 - 8
        p.line([(x, top + hub), (x, 198)], LINK)
        if above:  # the link goes past the piece above
            p.line([(x, 198), (side, 198), (side, yb + 40), (x - bw / 2, yb + 40)], LINK)
            p.box(x - bw / 2 + 4, ya, bw - 4, 62)
            p.text(x + 2, ya + 26, above, 14, 700)
            p.text(x + 2, ya + 46, sensors(over), 13, 400, GREY)
            p.line([(x, ya + 62), (x, yb)], PIECE)
            p.count(x + 20, ya + 86, WIRES, PIECE)
            pieces += 1
        else:
            p.line([(x, 226), (x, yb)], LINK)
        p.count(x + 18, 180, 8, LINK)
        p.box(x - bw / 2, yb, bw, 128, INK, "#eef6f0")
        p.text(x, yb + 24, board, 14.5, 700)
        p.text(x, yb + 43, sensors(here), 13, 400, GREY)
        p.chip(x, yb + 56, 142, SMALL)
        if radio:
            p.line([(x, yb + 76), (x, yb + 92)], LINK, 3)
            p.chip(x, yb + 92, 142, radio, BLUE)
        p.line([(x, yb + 128), (x, yc)], PIECE)
        p.count(x + 20, yb + 150, WIRES, PIECE)
        p.box(x - bw / 2, yc, bw, 62)
        p.text(x, yc + 26, below, 14, 700)
        p.text(x, yc + 46, sensors(under), 13, 400, GREY)
        pieces += 1
    y = 624
    p.text(28, y, f"{len(PARTS) + 1} procesorů  ·  {len(PARTS)} linek  ·  {pieces} kabelů dílů  ·  44 plátů  ·  {total} čidel", 16.5, 700, INK, "start")
    p.text(28, y + 27, "u svítícího obleku je zapojení stejné, jen mají pláty na hranách LED", 14.5, 400, INK, "start")
    y += 66
    for x, colour, what in ((28, LINK, "linka: napájení, data tam, data zpět, časový puls"), (478, PIECE, "kabel dílu: čidla, 3,3 V a zem; u svítícího obleku i proud pro LED"), (1090, RED, "kabel k článkům")):
        p.line([(x, y - 5), (x + 26, y - 5)], colour)
        p.text(x + 36, y, what, 14, 400, INK, "start")
    p.text(28, y + 30, "číslo u čáry je počet žil; rádio visí na procesoru svého dílu, vlastní kabel do hlavní jednotky nemá", 14, 400, GREY, "start")
    p.text(28, y + 58, "časový puls: jeden budič THVD1424 v přilbě, jeho pár jde linkami do hvězdy v hlavní jednotce; přijímač THVD1424 je v ní a na ostatních šesti deskách", 14, 400, GREY, "start")
    p.write(name)
    print(f"{len(PARTS) + 1} processors, {len(PARTS)} links, {pieces} cables of the pieces, {total} sensors")


def arm(name):
    p = Picture(1420, 780)
    p.text(28, 46, "Uvnitř jedné ruky", 27, 700, INK, "start")
    p.text(28, 74, "deska v předloktí je v obou případech stejná; když oblek svítí, osadí se navíc měnič, ovladač a tranzistor. Noha je stejná, jen bez rádia.", 15, 400, GREY, "start")
    for left, head, shines in ((20, "oblek má čidla, svítí zbraň", False), (720, "oblek svítí a výbuchy přijímá", True)):
        p.text(left + 340, 116, head, 18, 700)
        p.box(left + 190, 136, 300, 470, INK, "#eef6f0")
        p.text(left + 340, 160, "deska v předloktí", 14.5, 700)
        cx = left + 340
        # what is on the board
        p.chip(cx, 176, 220, "TPS62933 a TPS7A2033: 3,3 V", GREY, 24)
        p.chip(cx, 212, 220, "THVD1424: přijímač hodin", GREY, 24)
        p.out.append(f'<rect x="{cx - 110}" y="252" width="220" height="64" rx="6" fill="{GREEN}"/>')
        p.text(cx, 279, SMALL, 15.5, 700, "#fff")
        p.text(cx, 301, "řídí LED a čte výbuchy" if shines else f"čte {sensors(sum(ARM[-1]))}", 13, 400, "#fff")
        p.line([(cx, 236), (cx, 252)], INK, 2)
        p.line([(cx, 316), (cx, 338)], LINK, 3)
        p.chip(cx - 39, 338, 142, "E73: rádio, LED", BLUE, 26)
        p.chip(cx + 76, 338, 68, "motorek", GREY, 26)
        if shines:
            p.line([(cx - 110, 300), (cx - 128, 300), (cx - 128, 412), (cx - 110, 412)], INK, 2)
            p.text(cx, 392, "napětí nastavuje procesor", 12.5, 400, GREY)
            p.chip(cx, 400, 220, "TPS62933: proud pro LED", RED, 26)
            p.line([(cx + 110, 284), (cx + 128, 284), (cx + 128, 453), (cx + 110, 453)], INK, 2)
            p.chip(cx, 440, 220, "UCC27517: ovladač", RED, 26)
            p.line([(cx, 466), (cx, 480)], INK, 2)
            p.chip(cx, 480, 220, "AO3400A: jeden tranzistor", RED, 26)
            p.text(cx, 530, "celá ruka bliká naráz,", 13.5, 400, INK)
            p.text(cx, 550, "proto stačí od každého jeden", 13.5, 400, INK)
        else:
            p.box(cx - 110, 394, 220, 92, DASH, "#fff", 1.4, "5 5")
            p.text(cx, 426, "místo pro měnič, ovladač", 13, 400, GREY)
            p.text(cx, 446, "a tranzistor LED,", 13, 400, GREY)
            p.text(cx, 466, "neosazené", 13, 400, GREY)
        what = f"LED a {sensors(ARM[-1][0])} výbuchů" if shines else sensors(ARM[-1][0])
        p.text(cx, 584, f"předloktí: {what}", 13.5, 700)
        # the link from the back
        p.line([(left + 60, 188), (left + 190, 188)], LINK, 5)
        p.count(left + 164, 190, 8, LINK)
        p.text(left + 6, 172, "z hlavní jednotky", 14, 700, INK, "start")
        for k, t in enumerate(("napájení 2", "data tam 2", "data zpět 2", "hodiny 2")):
            p.text(left + 6, 216 + 19 * k, t, 13, 400, GREY, "start")
        # the two pieces
        for px, py, piece, n in ((left + 6, 420, "nadloktí", ARM[-1][1]), (left + 516, 420, "rukavice", ARM[-1][2])):
            p.box(px, py, 158, 88)
            p.text(px + 79, py + 26, piece, 14, 700)
            p.text(px + 79, py + 48, "LED" if shines else sensors(n), 13, 400, GREY)
            p.text(px + 79, py + 67, f"a {sensors(n)} výbuchů" if shines else "TSDP34156", 13, 400, GREY)
        p.line([(left + 164, 464), (left + 190, 464)], PIECE, 5)
        p.line([(left + 490, 464), (left + 516, 464)], PIECE, 5)
        p.count(left + 177, 444, WIRES, PIECE)
        p.count(left + 503, 444, WIRES, PIECE)
        rows = ("LED 6", "3,3 V a zem 2", f"čidla až {MOST}") if shines else (f"čidla až {MOST}", "3,3 V a zem 2", "na LED 6, prázdné")
        for k, t in enumerate(rows):
            p.text(left + 6, 532 + 19 * k, t, 13, 400, GREY, "start")
            p.text(left + 516, 532 + 19 * k, t, 13, 400, GREY, "start")
    p.line([(710, 106), (710, 616)], "#d0d7de", 1.5)
    y = 654
    p.text(28, y, f"Kabel dílu je v obou případech stejný, {WIRES} žil. Do rukavice vede přes zápěstí, do nadloktí přes loket.", 15, 700, INK, "start")
    p.text(28, y + 28, "Hodiny z přijímače jdou na procesor i na rádio. Zbraň má přesný čas sama, ze stropu.", 14.5, 400, INK, "start")
    for x, colour, what in ((28, LINK, "linka; i mezi procesorem a rádiem je sériová linka"), (480, PIECE, "kabel dílu"), (640, RED, "jen u svítícího obleku")):
        p.line([(x, y + 63), (x + 26, y + 63)], colour)
        p.text(x + 36, y + 68, what, 14, 400, INK, "start")
    p.text(880, y + 68, "číslo u čáry je počet žil", 14, 400, GREY, "start")
    p.write(name)


def head(name):  # the head of a gun that reads a suit that shines
    p = Picture(1420, 396)
    p.text(28, 46, "Hlava pušky, která čte svítící oblek", 27, 700, INK, "start")
    p.text(28, 74, "tubus se dvěma čočkami je stejný jako u pušky, která svítí; v ohnisku je místo LED fotodioda PIN", 15, 400, GREY, "start")
    x, y, w = 28, 112, 206
    rows = (
        ("dvě čočky", "stejné jako vždy", "34,5 a 16,5 mm", GREY, "tubus"),
        ("filtr 940 nm", "pustí jen naše světlo", "a dírka 1,6 mm", GREY, "CBP940"),
        ("fotodioda PIN", "světlo na proud", "předpětí přes 680 kΩ", BLUE, "VBPW34FAS"),
        ("zesilovač", "proud na napětí", "1 MΩ, vazba 1,5 nF", RED, "OPA2365"),
        ("převodník 16 bitů", "16 vzorků na bit", "304 640 za vteřinu", RED, "ADS8864"),
        ("procesor", "drží tři rámce", "a hledá v nich řadu", GREEN, "STM32H523"),
    )
    for i, (head_, one, two, colour, part) in enumerate(rows):
        a = x + i * (w + 24)
        if i:
            p.line([(a - 24, y + 70), (a, y + 70)], INK, 3)
        p.box(a, y, w, 140)
        p.text(a + w / 2, y + 28, head_, 15.5, 700)
        p.text(a + w / 2, y + 52, one, 13.5, 400, GREY)
        p.text(a + w / 2, y + 72, two, 13.5, 400, GREY)
        p.chip(a + w / 2, y + 94, 150, part, colour, 26)
    a = x + 5 * (w + 24) + w / 2
    p.line([(a, y + 140), (a, y + 176)], LINK, 3)
    p.chip(a, y + 176, 190, "rádio zbraně", BLUE, 26)
    p.text(a, y + 226, "komu a kam", 14, 700)
    p.text(28, y + 196, "Procesor si ze vzorků udělá jedničky a nuly, najde start a stop a bit mezi nimi řekne část těla.", 15.5, 700, INK, "start")
    p.text(28, y + 226, "Kdo je zasažený, řekne okno. Přesný čas dostává od rádia zbraně jedním drátem.", 15, 400, INK, "start")
    p.text(28, y + 254, "Druhá půlka zesilovače drží střed napájení 1,65 V. Tmavé bity ukazují světlo okolo a procesor ho odečte.", 15, 400, GREY, "start")
    p.write(name)


if __name__ == "__main__":
    a = sys.argv[1:] + ["electronics.svg", "arm.svg", "head.svg"][len(sys.argv) - 1 :]
    whole(a[0])
    arm(a[1])
    head(a[2])

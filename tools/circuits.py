"""The circuits of the light in blocks, with large letters for a phone and the types of the parts: what may come into the
head of a gun, what may come on a part of the body, the blast of a mine. Both ways of a thing have the same places, so
that it is seen at once in what they differ. In English beside the pages, in Czech for the page of questions.

    python3 tools/circuits.py           write the English ones beside their pages
    python3 tools/circuits.py --check   exit 1 if one differs, or if a word does not fit

tools/czech.py draws the Czech ones with the rest of its page, and the Russian. White is what the thing has already,
yellow is what comes with the light, a dashed box is not decided. Needs what czech.py needs.
"""

import os
import sys

import light
import russky
from light import FILL, INK, LIGHT, MARK, SENSE, SOFT, dots, plate, say  # noqa: F401,I001
from blocks import KIND, ROOT  # isort: skip

COLOUR = {k: v[0] for k, v in KIND.items()}
ENGLISH = RUSSIAN = False
A, B, C, W = 24, 260, 496, 200  # three columns and how wide they are
RIGHT = 709  # a supply goes up along this edge


def _(czech, english):  # the same word in both, side by side, so that neither is forgotten; the Russian is in russky.py
    return russky.picture(english) if RUSSIAN else english if ENGLISH else czech


class Sheet:
    def __init__(self, title, under, w=720):
        self.w, self.o, self.b, self.front = w, [say(24, 40, title, 26, bold=True, room=680)], {}, []
        self.o.append(say(24, 70, under, 18, fill=SOFT, room=680))

    def box(self, name, x, y, w, h, title, *rows, own=False, open=False, big=19, small=16):
        dash = " stroke-dasharray='8 5'" if open else ""
        self.o.append(
            f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='{MARK if own else FILL}' stroke='{INK}' "
            f"stroke-width='2'{dash}/>"
        )
        top = y + h / 2 - len(rows) * (small + 5) / 2 + 7
        for i, s in enumerate((title, *rows)):
            size = small if i else big
            self.o.append(say(x + w / 2, top + (small + 5.5) * i, s, size, "middle", not i, SOFT if i else INK, w - 10))
        self.b[name] = x, y, w, h

    def way(self, points, kind, word="", at=None, both=False):  # an arrow along the points, with a word on it
        c = COLOUR[kind]
        tail = f" marker-start='url(#{kind})'" if both else ""
        dots_ = " stroke-dasharray='7 5'" if kind == "light" else ""
        pts = " ".join(f"{x},{y}" for x, y in points)
        ends = f"marker-end='url(#{kind})'{tail}"
        self.o.append(f"<polyline points='{pts}' fill='none' stroke='{c}' stroke-width='3'{dots_} {ends}/>")
        if word:
            x, y = at or [(a + b) / 2 for a, b in zip(points[0], points[-1])]
            for i, s in enumerate(word.split("|")):
                self.word(x, y + 19 * i, s, c)

    def word(self, x, y, s, colour):  # on a white patch over the lines
        w = 0.6 * 16 * len(s) + 10
        self.front.append(f"<rect x='{x - w / 2:.0f}' y='{y - 9:.0f}' width='{w:.0f}' height='19' fill='#ffffff'/>")
        self.front.append(say(x, y + 5, s, 16, "middle", fill=colour))

    def down(self, a, b, kind, word="", x=None, both=False, lab=0.5):  # straight from the bottom of a to the top of b
        ax, ay, aw, ah = self.b[a]
        bx, by, bw, _h = self.b[b]
        x = x or (max(ax, bx) + min(ax + aw, bx + bw)) / 2
        y0, y1 = ay + ah, by
        self.way([(x, y0), (x, y1)], kind, word, (x, y0 + (y1 - y0) * lab), both)

    def up(self, a, b, kind, word="", x=None, lab=0.5):
        ax, ay, aw, _h = self.b[a]
        bx, by, bw, bh = self.b[b]
        x = x or (max(ax, bx) + min(ax + aw, bx + bw)) / 2
        self.way([(x, ay), (x, by + bh)], kind, word, (x, ay + (by + bh - ay) * lab))

    def side(self, a, b, kind, word="", both=False, dy=0, raise_=0):  # from the side of a to the side of b
        ax, ay, aw, ah = self.b[a]
        bx, by, bw, bh = self.b[b]
        y = (max(ay, by) + min(ay + ah, by + bh)) / 2 + dy
        ends = [(ax + aw, y), (bx, y)] if bx > ax else [(ax, y), (bx + bw, y)]
        self.way(ends, kind, word, ((ends[0][0] + ends[1][0]) / 2, y - raise_), both)

    def svg(self, h, *foot):
        y = h
        for s in foot:
            self.o.append(say(24, y, s, 17, fill=SOFT, room=680))
            y += 26
        marks = "".join(
            f"<marker id='{k}' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='5.5' markerHeight='5.5' "
            f"orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' fill='{c}'/></marker>"
            for k, c in COLOUR.items()
        )
        y += 2
        size = f"width='{self.w}' height='{y}'"
        head = f"<svg xmlns='http://www.w3.org/2000/svg' {size} viewBox='0 0 {self.w} {y}'>"
        white = f"<defs>{marks}</defs><rect {size} fill='#ffffff'/>"
        return "\n".join([head, white, *self.o, *self.front, "</svg>"]) + "\n"


# ------------------------------------------------------------------ a part of the body: it sees, or it shines


def body(d):
    """What the board of a part has whoever shines, under its processor."""
    d.box("radio", 62, 706, 168, 106, _("rádio", "radio"), _("E73 na rukou,", "E73 on the arms,"),
          _("ISP3080-UX: hlava", "ISP3080-UX: head"), small=15)  # fmt: skip
    d.box("beat", B, 706, W, 106, "THVD1424", _("slyší takt PPS;", "hears the PPS;"), _("na hlavě ho dává", "on the head gives it"))
    d.box("motor", C, 706, W, 106, _("motorek", "motor"), "LCM1027A2445F,", "TPS7A2033;",
          _("hruď ho nemá", "not on the chest"))
    d.down("cpu", "radio", "data", "UART", both=True)
    d.up("beat", "cpu", "data", _("takt", "PPS"))
    d.side("beat", "radio", "data", dy=34)
    d.down("cpu", "motor", "part", _("zapni", "on"))
    d.box("volts", 400, 866, 296, 72, "TPS62933, TPS7A2033", _("měnič 4,0 V, pak LDO 3,3 V", "buck 4.0 V, then LDO 3.3 V"))
    d.way([(478, 866), (478, 636)], "power")
    d.up("volts", "motor", "power")
    d.box("cable", A, 1010, 672, 66, "Molex Picoflex, 8 " + _("žil", "wires"),
          _("linka k hlavní jednotce: baterka, data tam a zpět, takt", "the link to the main unit: battery, data, PPS"))  # fmt: skip
    d.up("cable", "volts", "power", _("napětí baterky", "battery"))
    d.way([(330, 1010), (330, 812)], "data", _("takt", "PPS"), (330, 900))
    d.way([(42, 636), (42, 1010)], "data", "UART", (48, 940), both=True)


def foot(*rows):
    return (
        *rows,
        _("K tomu krystal 16 MHz a konektor JST GH na první program.", "And a crystal of 16 MHz, and JST GH for the first program."),
    )


def sees():
    d = Sheet(_("Část těla, která přijímá", "A part of the body that sees"), _("platí, když svítí zbraň; deska je na všech sedmi částech stejná", "if the gun shines; the same board on all seven parts"))
    d.box("eyes", A, 92, 672, 104, "TSDP34156", "", _("27 na ruce a na noze, 18 jinde; nejvýš 32",
          "27 on an arm and on a leg, else 18; 32 at the most"), own=True)  # fmt: skip
    d.o += dots([(106 + 196 * i + 14 * j, 146) for i in range(3) for j in range(9)], SENSE, 4, True)
    d.box("no", B, 262, 436, 210, _("neosazené", "not fitted"), _("místo pro světlo obleku:", "room for the suit's light:"),
          "TPS62933, AO3400A, UCC27517")  # fmt: skip
    rows = (
        _("čte všechna čidla naráz, 228 480× za vteřinu,", "looks at all the sensors, 228 480 times a second,"),
        _("najde v nich 11011 nebo 11101 a podle okna pozná, kdo to byl", "finds 11011 or 11101, and the window says who it was"),
    )
    d.box("cpu", A, 540, 672, 96, "STM32H523RET6", *rows, big=21)
    d.down("eyes", "cpu", "data", _("každé má|svůj drát", "a wire|for each"), x=124)
    body(d)
    return d.svg(1106, *foot(_("Procesor pošle hlavní jednotce: kdo mě trefil a kdy.", "It tells the main unit who hit this part, and when.")))


def shines():
    d = Sheet(_("Část těla, která vysílá", "A part of the body that shines"), _("platí, když svítí oblek; deska je na všech sedmi částech stejná", "if the suit shines; the same board on all seven parts"))
    d.box("eyes", A, 92, W, 104, "TSDP34156", _("stejná čidla,", "the same sensors,"), _("vidí jen výbuchy", "see only the blasts"), own=True)
    d.box("led", B, 92, 436, 104, _("infračervený pásek", "an infrared strip"),
          _("940 nm, na dvou rovných hranách každého plátu;", "940 nm, on two straight edges of every plate;"),
          _("koupený, nebo vyrobený na míru", "bought, or made to measure"), own=True)  # fmt: skip
    d.box("sw", B, 262, W, 72, "AO3400A", _("jeden na celou část", "one for the part"), own=True)
    d.box("buck", C, 262, W - 18, 72, "TPS62933", _("drží pásku 6 V,", "holds 6 V for it,"), _("před ním 2 × 470 µF", "2 × 470 µF before it"), own=True)
    d.box("drive", B, 400, W, 72, "UCC27517", _("budí tranzistor", "drives the transistor"), own=True)
    rows = (
        _("počítá pulzy taktu a rozsvítí tři bity: start, ten svůj, stop;", "counts the pulses and lights three bits: start, its own, stop;"),
        _("v čidlech hledá jen výbuchy, 11101", "in the sensors it looks only for blasts, 11101"),
    )
    d.box("cpu", A, 540, 672, 96, "STM32H523RET6", *rows, big=21)
    d.down("eyes", "cpu", "data", _("výbuchy", "blasts"), x=124)
    d.down("led", "sw", "power", x=360)
    d.up("buck", "led", "power")
    d.up("drive", "sw", "data")
    d.up("cpu", "drive", "data", _("kód", "code"))
    d.way([(596, 540), (596, 334)], "data", _("síla", "strength"), (596, 436))
    d.way([(696, 1043), (RIGHT, 1043), (RIGHT, 298), (678, 298)], "power")
    body(d)
    return d.svg(1106, *foot(_("Bit každé části je jiný: podle něj zbraň pozná, kam trefila.", "Every part has a bit of its own: by it the gun knows where it hit.")))


# ------------------------------------------------------------------ the head of a gun: it shines, or it reads


def gun(d, *rows):
    """What the gun has whoever shines: its processor and its battery, under the head."""
    d.box("gun", A, 760, 436, 92, "ISP3080-UX", *rows, big=21)
    d.box("bat", C, 760, W, 92, "BQ25798", _("nabíječka zbraně,", "the gun's charger,"), _("5,6 až 7,5 V", "5.6 to 7.5 V"))
    d.box("lens", A, 92, 436, 72, _("dvojitá čočka", "two lenses"), _("malá 16,5 mm a velká 34,5 mm", "16.5 mm and 34.5 mm across"), own=True)


SAME = "zbytek zbraně se nemění", "the rest of the gun stays the same"


def shining():
    d = Sheet(_("Hlava, která vysílá", "The head that shines"), _(f"platí, když svítí zbraň; {SAME[0]}", f"if the gun shines; {SAME[1]}"))
    gun(d, _("procesor zbraně s UWB: zná čas, sám tvaruje", "the gun's processor with UWB: it has the time"),
        _("kód 11011 a vyšle ho ve svém okně", "and sends 11011 in its window by itself"))  # fmt: skip
    d.box("led", A, 250, W, 92, "SFH 4725AS A01", _("infračervená LED,", "infrared LED,"), _("před ní odpor 10 Ω", "10 Ω before it"), own=True)
    d.box("buck", B, 250, W, 92, "TPS62933", _("měnič, dělá napětí", "buck, the voltage"), _("pro LED", "of the LED"), own=True)
    d.box("sw", A, 430, W, 72, "AO3400A", _("spíná bliknutí", "switches the flashes"), own=True)
    d.box("drive", A, 580, W, 92, "UCC27517", _("budí tranzistor,", "drives the transistor,"), _("napájí ho baterka", "fed by the battery"), own=True)
    d.box("pot", B, 500, W, 72, "MCP4017", _("nastavuje sílu", "sets the strength"), own=True)
    d.box("temp", C, 500, W, 72, "TMP1075", _("teploměr, nepovinný", "warmth, optional"), own=True, open=True)
    d.up("led", "lens", "light", _("světlo", "light"))
    d.way([(460, 128), (690, 128)], "light", _("na oblek", "to the suit"))
    d.side("buck", "led", "power")
    d.down("led", "sw", "power")
    d.up("pot", "buck", "data", _("nastaví", "sets"))
    d.up("drive", "sw", "data")
    d.up("gun", "drive", "data", _("kód, 57 kHz", "code, 57 kHz"), x=124)
    d.up("gun", "pot", "data", "I2C", x=360)
    d.way([(C + 60, 572), (C + 60, 690), (440, 690), (440, 760)], "data")
    d.way([(696, 806), (RIGHT, 806), (RIGHT, 296), (460, 296)], "power")
    return d.svg(
        886,
        _("Sílu nastavuje napětí z měniče přes ten odpor, délka bliknutí se nemění.", "The voltage sets how strongly it shines; the flashes stay as long."),
        _("Takt PPS nepotřebuje: svítí přímo procesor, který má UWB.", "It needs no PPS: the processor that has the UWB shines itself."),
    )


def reading():
    d = Sheet(_("Hlava, která čte", "The head that reads"), _(f"platí, když svítí oblek; {SAME[0]}", f"if the suit shines; {SAME[1]}"))
    gun(d, _("procesor zbraně s UWB: zná čas a dělá z něj takt", "the gun's processor with UWB: makes the PPS"),
        _("PPS, 16× za vteřinu; zásah pošle dál rádiem", "of its time, 16 a second; passes the hit on"))  # fmt: skip
    d.box("hole", A, 250, W, 104, _("dírka 1,6 mm", "a hole of 1.6 mm"), _("a před ní filtr", "and before it a filter"), _("940 nm, CBP940", "940 nm, CBP940"), own=True)
    d.box("eye", B, 250, W, 104, "VBPW34FAS", _("PIN fotodioda; baterka", "PIN photodiode, fed by"), _("přes filtr a 680 kΩ", "battery and 680 kΩ"), own=True)
    d.box("amp", C, 250, W, 104, "OPA2365", _("proud na napětí, 1 MΩ;", "current to volts, 1 MΩ;"), _("2. půlka drží 1,65 V", "2nd half holds 1.65 V"), own=True)
    d.box("adc", C, 430, W, 92, "ADS8864", _("převodník 16 bitů,", "converter of 16 bits,"), _("304 640× za vteřinu", "304 640 a second"), own=True)
    d.box("cpu", A, 430, 436, 138, "STM32H523CCU6", _("jen čte světlo: 16 vzorků na každý bit,", "only reads the light: 16 looks a bit,"),
          _("skládá z nich rámec obleku a pozná,", "puts the suit's frame together and finds"), _("čí okno a která část těla to byla", "whose window and which part it was"),
          own=True, big=21)  # fmt: skip
    d.box("volts", C, 612, W, 76, "TPS62933", _("a 2× TPS7A2033, 3,3 V", "and two TPS7A2033"), own=True)
    d.way([(690, 128), (460, 128)], "light", _("z obleku", "from the suit"))
    d.down("lens", "hole", "light", _("světlo", "light"), x=124)
    d.side("hole", "eye", "light")
    d.side("eye", "amp", "data")
    d.front.append(say(478, 290, _("1,5 nF", "1.5 nF"), 11, "middle", fill=COLOUR["data"]))
    d.down("amp", "adc", "data")
    d.side("adc", "cpu", "data", "SPI", raise_=14)
    d.up("volts", "adc", "power")
    d.way([(C, 650), (420, 650), (420, 568)], "power")
    d.up("bat", "volts", "power")
    d.way([(100, 760), (100, 568)], "data", _("takt PPS", "PPS"), (100, 664))
    d.way([(230, 568), (230, 760)], "data", _("UART:|kdo a kam", "UART:|who, where"), (230, 655))
    d.way([(350, 760), (350, 568)], "data", _("I2C:|nastavení", "I2C:|settings"), (350, 700))
    return d.svg(
        886,
        _("Když puška usne, usne i hlava. Filtr a typ převodníku jsou návrh.", "It sleeps with the gun. The filter and the type of the converter are proposed."),
        _("K tomu krystal 16 MHz a konektor JST GH na první program.", "And a crystal of 16 MHz, and JST GH for the first program."),
    )


# ------------------------------------------------------------------ the blast, the same whoever shines


def flash():
    d = Sheet(_("Výbuch: čím mina svítí", "The blast: what a mine shines with"),
              _("stejné v granátu, minách i náloži, ať svítí kdokoli", "the same in the grenade, the mines, the charge, whoever shines"))  # fmt: skip
    d.box("cpu", A, 92, 672, 70, "ISP3080-UX", _("procesor s UWB: zná čas a vyšle 11101 ve svém okně", "the processor with UWB: it sends 11101 in its window"))
    d.box("drive", A, 250, W, 92, "UCC27517", _("budí tranzistor,", "drives the transistor,"), _("napájí ho baterka", "fed by the battery"), own=True)
    d.box("sw", A, 430, W, 72, "AO3400A", _("spíná bliknutí", "switches the flashes"), own=True)
    d.box("pot", B, 250, W, 92, "MCP4017", _("nastavuje sílu", "sets the strength"), own=True)
    d.box("white", C, 250, W, 92, "AL8843SP-13", _("drží proud bílých", "feeds the white LEDs,"), _("a spíná si je sám", "switches them itself"))
    d.down("cpu", "drive", "data", _("kód, 57 kHz", "code, 57 kHz"))
    d.down("drive", "sw", "data")
    d.down("cpu", "pot", "data", "I2C")
    d.down("cpu", "white", "data", _("zapni", "on"))
    hits = _("11 řad po třech,", "11 rows of three,"), _("řada má svůj odpor,", "a resistor a row,"), _("200 mA; ty trefují", "200 mA; these hit")
    d.box("ir", A, 590, W, 116, "33 × SFH 4240", *hits, own=True, big=18)
    d.box("buck", B, 590, W, 116, "TPS62933", _("měnič, dělá napětí", "buck, the voltage"), _("pro infračervené", "of the infrared"), own=True)
    d.box("led", C, 590, W, 116, _("32 × bílá 2835", "32 × white 2835"), "HL-AM-2835H421W,", _("každá má odpor;", "a resistor each;"), _("jen pro oči", "only for the eyes"), big=18)
    d.up("ir", "sw", "power")
    d.down("pot", "buck", "data", _("nastaví", "sets"))
    d.side("buck", "ir", "power")
    d.down("white", "led", "power")
    d.box("bat", B, 786, 436, 62, "BQ25798", _("nabíječka miny, 5,6 až 7,5 V", "the charger, 5.6 to 7.5 V"))
    d.up("bat", "buck", "power", x=360)
    d.way([(478, 786), (478, 296), (496, 296)], "power")
    return d.svg(888, _("Kolik je infračervených LED, je první odhad.", "How many infrared LEDs there are, is a first reckoning."))


# the Czech name in questions/, where the English one stands, who draws it
ALL = (
    ("circuit-part.svg", "suit/part-sees.svg", sees),
    ("circuit-glowing.svg", "suit/part-shines.svg", shines),
    ("circuit-shining.svg", "guns/head-shines.svg", shining),
    ("circuit-reading.svg", "guns/head-reads.svg", reading),
    ("circuit-flash.svg", "explosives/blast.svg", flash),
)


def files():
    return {czech: draw() for czech, _page, draw in ALL}


def russian():
    global RUSSIAN
    RUSSIAN = True
    out = {page.replace(".svg", ".ru.svg"): draw() for _czech, page, draw in ALL}
    RUSSIAN = False
    return out


if __name__ == "__main__":
    ENGLISH, wrong = True, []
    for _czech, page, draw in ALL:
        svg, path = draw(), os.path.join(ROOT, page)
        if "--check" not in sys.argv:
            open(path, "w", encoding="utf-8").write(svg)
        elif not os.path.exists(path) or open(path, encoding="utf-8").read() != svg:
            wrong.append(f"{page} differs from tools/circuits.py")
    sys.exit("\n".join(wrong + light.bad) or 0)

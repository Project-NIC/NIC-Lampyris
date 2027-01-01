"""Lampyris in block diagrams, drawn as SVG: every thing has its own, beside its page.

One function draws all the guns, one all the explosives, one the power of everything. A thing that
gets something more says so in its line of the table at the end, and only its picture changes.

    python3 tools/blocks.py           write every diagram beside its page
    python3 tools/blocks.py --check   exit 1 if a file differs, or if boxes or labels collide

A buck is a switching converter, an LDO a linear one.

A picture for the reader, not a schematic: the parts and the values are the page's, this script only
places them. A box is (x, y, w, h, title, lines); a link joins two boxes by their names. A dashed
box is not decided.
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = "font-family='DejaVu Sans, Arial, sans-serif'"
INK, SOFT, FILL, MARK = "#1f2328", "#57606a", "#f6f8fa", "#fff4d6"
DASH = " stroke-dasharray='8 5'"
KIND = {
    "power": ("#b42318", "", "supply"),
    "data": ("#175cd3", "", "signals and data"),
    "light": ("#6941c6", "7 4", "light"),
    "radio": ("#067647", "2 4", "radio"),
    "part": ("#57606a", "", "switch, lamp or motor"),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def wide(s, size, bold=False):
    return len(s) * size * (0.66 if bold else 0.59)


def text(x, y, s, size=13, anchor="middle", bold=False, fill=INK):
    return (
        f"<text x='{x:g}' y='{y:g}' font-size='{size}' text-anchor='{anchor}' "
        f"font-weight='{'bold' if bold else 'normal'}' fill='{fill}' {FONT}>{esc(s)}</text>"
    )


class Diagram:
    def __init__(self, title, w, h, note="", own="", same=""):
        """`own` and `same`: what the yellow and what the grey boxes mean, said under the picture."""
        self.title, self.w, self.h, self.note = title, w, h, note
        self.own, self.same = own, same
        self.boxes, self.links, self.bad = {}, [], []

    def box(self, name, x, y, w, h, title, *lines, mark=False, open=False):
        self.boxes[name] = (x, y, w, h, title, lines, mark, open)
        for s, size, bold in [(title, 14, True)] + [(l, 12, False) for l in lines]:
            if wide(s, size, bold) > w - 8:
                self.bad.append(f"text too wide in {name}: {s}")
        if 18 * (len(lines) + 1) + 6 > h:
            self.bad.append(f"too many lines in {name}")

    def link(self, a, b, kind, label="", both=False, at=None, shift=0, lab=0.5, ldy=0):
        """From a to b. `at`: where the elbow turns, a share of the way; `shift`: moves the line."""
        self.links.append((a, b, kind, label, both, at, shift, lab, ldy))

    def path(self, a, b, at, shift):
        ax, ay, aw, ah = self.boxes[a][:4]
        bx, by, bw, bh = self.boxes[b][:4]
        lo, hi = max(ay, by), min(ay + ah, by + bh)
        if hi - lo >= 10:
            y = (lo + hi) / 2 + shift
            return [(ax + aw, y), (bx, y)] if bx > ax else [(ax, y), (bx + bw, y)]
        lo, hi = max(ax, bx), min(ax + aw, bx + bw)
        if hi - lo >= 10:
            x = (lo + hi) / 2 + shift
            return [(x, ay + ah), (x, by)] if by > ay else [(x, ay), (x, by + bh)]
        t = 0.5 if at is None else at
        y1, y2 = ay + ah / 2 + shift, by + bh / 2 + shift
        x1, x2 = (ax + aw, bx) if bx > ax else (ax, bx + bw)
        xm = x1 + (x2 - x1) * t
        return [(x1, y1), (xm, y1), (xm, y2), (x2, y2)]

    def svg(self):
        used = [k for k in KIND if any(l[2] == k for l in self.links)]
        out = [
            f"<svg xmlns='http://www.w3.org/2000/svg' width='{self.w}' height='{self.h}' "
            f"viewBox='0 0 {self.w} {self.h}'>",
            "<defs>",
        ]
        for k in used:
            out.append(
                f"<marker id='{k}' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' "
                f"markerHeight='7' orient='auto-start-reverse'>"
                f"<path d='M0,0 L10,5 L0,10 z' fill='{KIND[k][0]}'/></marker>"
            )
        out += [
            "</defs>",
            f"<rect width='{self.w}' height='{self.h}' fill='#ffffff'/>",
            text(20, 30, self.title, 17, "start", True),
        ]
        labels = []
        for a, b, kind, label, both, at, shift, lab, ldy in self.links:
            colour, dash, _ = KIND[kind]
            pts = self.path(a, b, at, shift)
            for p, q in zip(pts, pts[1:]):
                for n, (x, y, w, h, *_r) in self.boxes.items():
                    if n in (a, b):
                        continue
                    if (
                        max(p[0], q[0]) > x + 1
                        and min(p[0], q[0]) < x + w - 1
                        and max(p[1], q[1]) > y + 1
                        and min(p[1], q[1]) < y + h - 1
                    ):
                        self.bad.append(f"link {a}-{b} runs through {n}")
            start = f" marker-start='url(#{kind})'" if both else ""
            d = f" stroke-dasharray='{dash}'" if dash else ""
            out.append(
                f"<polyline points='{' '.join(f'{x:g},{y:g}' for x, y in pts)}' fill='none' "
                f"stroke='{colour}' stroke-width='2'{d}{start} marker-end='url(#{kind})'/>"
            )
            if label:
                seg = max(zip(pts, pts[1:]), key=lambda s: abs(s[0][0] - s[1][0]) + abs(s[0][1] - s[1][1]))
                (x1, y1), (x2, y2) = seg
                labels.append((x1 + (x2 - x1) * lab, y1 + (y2 - y1) * lab + ldy, label, colour, y1 == y2))
        for x, y, w, h, title, lines, mark, undecided in self.boxes.values():
            out.append(
                f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='8' "
                f"fill='{MARK if mark else '#ffffff' if undecided else FILL}' stroke='{INK}' "
                f"stroke-width='1.4'{DASH if undecided else ''}/>"
            )
            y0 = y + h / 2 - len(lines) * 9 + 5
            out.append(text(x + w / 2, y0, title, 14, bold=True))
            out += [text(x + w / 2, y0 + 18 * (i + 1), s, 12, fill=SOFT) for i, s in enumerate(lines)]
        seen = []
        for x, y, s, colour, flat in labels:
            rows = s.split("|")
            hh = 16 * len(rows)
            ww = max(wide(r, 12) for r in rows) + 8
            cy = y - hh / 2 - 5 if flat else y
            area = (x - ww / 2, cy - hh / 2, x + ww / 2, cy + hh / 2)
            for n, (bx, by, bw, bh, *_r) in self.boxes.items():
                if area[2] > bx and area[0] < bx + bw and area[3] > by and area[1] < by + bh:
                    self.bad.append(f"label '{s}' lies on {n}")
            for t, o in seen:
                if area[2] > o[0] and area[0] < o[2] and area[3] > o[1] and area[1] < o[3]:
                    self.bad.append(f"labels '{s}' and '{t}' collide")
            seen.append((s, area))
            out.append(f"<rect x='{area[0]:g}' y='{area[1]:g}' width='{ww:g}' height='{hh}' fill='#ffffff'/>")
            out += [text(x, cy - hh / 2 + 12 + 16 * i, r, 12, fill=colour) for i, r in enumerate(rows)]
        x = 20
        for k in used:
            colour, dash, name = KIND[k]
            d = f" stroke-dasharray='{dash}'" if dash else ""
            out += [
                f"<line x1='{x}' y1='{self.h - 34}' x2='{x + 34}' y2='{self.h - 34}' "
                f"stroke='{colour}' stroke-width='2'{d}/>",
                text(x + 42, self.h - 30, name, 12, "start", fill=SOFT),
            ]
            x += 62 + wide(name, 12)
        x = 20
        for colour, name in ((FILL, self.same), (MARK, self.own)):
            if name:
                out += [
                    f"<rect x='{x}' y='{self.h - 76}' width='34' height='18' rx='4' fill='{colour}' "
                    f"stroke='{INK}' stroke-width='1.4'/>",
                    text(x + 42, self.h - 62, name, 12, "start", fill=SOFT),
                ]
                x += 62 + wide(name, 12)
        if self.note:
            y = self.h - (90 if self.own else 54)
            out.append(text(20, y, self.note, 12, "start", fill=SOFT))
        out += [
            text(
                20,
                self.h - 10,
                (
                    "A dashed box is not decided. "
                    if any(b[7] and "?" not in b[4] for b in self.boxes.values())
                    else ""
                )
                + ("A question mark: optional. " if any("?" in b[4] for b in self.boxes.values()) else "")
                + "The parts and the values: the page beside this picture.",
                10,
                "start",
                fill=SOFT,
            ),
            "</svg>",
        ]
        return "\n".join(out) + "\n"


# ------------------------------------------------------------------ the whole game


def whole():
    """Who speaks with whom. What shines stands at the sides with a free way down to the others, the suit and the flag
    between the gun and the explosives, for its wrist speaks with all three: so no two lines cross."""
    d = Diagram(
        "Lampyris — what talks to what",
        1080,
        940,
        "Tag: whatever has UWB and is not an anchor. Light goes one way or the other, as is chosen: the gun shines or "
        "the suit.",
    )
    d.box("server", 300, 60, 175, 60, "Server", "Raspberry Pi 5")
    d.box("switch", 605, 60, 175, 60, "Switch", "feeds the anchors")
    d.box("anchor", 30, 180, 1020, 60, "Anchors, 5 to 128 on the ceiling", "hear the tags, confirm, keep one clock")
    d.box("tower", 30, 310, 115, 60, "Tower", "tag")
    d.box("gun", 170, 310, 145, 60, "Gun", "tag, only listens")
    d.box("head", 575, 310, 150, 60, "Head", "the helmet; tag")
    d.box("flag", 755, 310, 100, 60, "Flag", "tag")
    d.box("mun", 910, 310, 140, 60, "Explosives", "tags; transmitter")
    d.box("belt", 360, 440, 175, 60, "Belt", "cells, button")
    d.box("leg", 360, 530, 175, 60, "Chest, back, legs", "what is wanted of them")
    d.box("back", 575, 440, 150, 150, "Main unit", "on the back")
    d.box("wrist", 360, 650, 505, 60, "Arms", "radio: the wrist")
    d.box("others", 30, 790, 1020, 60, "The suits of the others", "their plates: sensors, or LEDs too, if the suit shines")
    d.link("server", "switch", "data", "Ethernet", both=True)
    d.link("switch", "anchor", "data", "Ethernet", both=True)
    for k in ("tower", "gun", "head", "flag", "mun"):
        d.link("anchor", k, "radio", "UWB", both=True)
    d.link("head", "back", "data", "cable", both=True)
    d.link("belt", "back", "power", "", both=True)
    d.link("leg", "back", "data", "", both=True)
    d.link("back", "wrist", "data", "cable", both=True)
    d.link("gun", "wrist", "radio", "2.4 GHz", both=True, lab=0.22)
    d.link("flag", "wrist", "radio", "", both=True)
    d.link("mun", "wrist", "radio", "whose|hand", both=True)
    d.link("tower", "others", "light", "light", both=True, lab=0.6)
    d.link("gun", "others", "light", "light", both=True, lab=0.6)
    d.link("mun", "others", "light", "the blast", lab=0.6)
    return d


# ------------------------------------------------------------------ the power, one for everything


def top_row(d, items, w=1000):
    """What a processor speaks with and what hangs on it: a row over its bar.

    An item is (key, title, lines, kind, label, way), and "own" or "open" after it; the way is
    "in", "out" or "both".
    """
    step = (w - 38) / len(items)
    high = 80 if any(len(i[2]) > 2 for i in items) else 60
    for i, (key, title, lines, kind, label, way, *more) in enumerate(items):
        d.box(
            key,
            round(30 + step * i),
            130 - high,
            round(step - 22),
            high,
            title,
            *lines,
            mark="own" in more,
            open="open" in more,
        )
        if way == "in":
            d.link(key, "cpu", kind, label)
        else:
            d.link("cpu", key, kind, label, both=way == "both")


def chain(d, bar, x, w, supply, load, sign, volts="", mark=False, open=False):
    """A supply that the processor switches, and what it feeds; `bar`: what feeds the supply."""
    k, m = f"s{x}", f"l{x}"
    d.box(k, x, 440, w, 60, *supply, mark=mark)
    d.box(m, x + 55, 325, w - 55, 60, *load, mark=mark, open=open)
    d.link("cpu", k, "data", sign, shift=35 - w / 2, lab=0.17)
    d.link(bar, k, "power")
    d.link(k, m, "power", volts)


def warmth(where):
    """The optional thermometer: dashed, with a question mark."""
    return ("temp", "TMP1075 ?", (where, "optional"), "data", "I2C", "in", "open")


MOTOR = (("TPS7A2033", "LDO, 3.3 V"), ("Motor", "with a diode"), "EN: on, off", "3.3 V")


def thing(name, own, row, same, w=1000, cells="18650", tester=True, inside="USB"):
    """The whole circuit of a thing with cells of its own: a gun, an explosive.

    The processor and the charger are two bars; whatever joins them stands between in a column of its
    own, so no two lines cross. `own` and `same`: what the yellow and the grey boxes mean.
    """
    low = 80 if tester else 0
    d = Diagram(
        f"{name} — the whole circuit",
        w,
        1085 + low,
        own=own,
        same=same,
    )
    red = ("red", "LED", ("one, red",), "part", "", "out")
    d.box(
        "cpu",
        30,
        190,
        w - 60,
        70,
        "ISP3080-UX",
        f"the processor nRF52833, UWB, the short-range radio, {inside}",
    )
    top_row(d, row + [red], w)
    d.box("niv", 90, 325, 180, 60, "NIV1161", "guards the data")
    d.box("mag", 90, 555, 180, 60, "Magnetic connector", "charging and USB")
    d.box(
        "v5",
        330,
        325,
        120,
        290,
        "TPS70950",
        "LDO, 5.0 V,",
        "for USB; runs",
        "only with",
        "the cable",
    )
    d.box("v3", 490, 440, 120, 60, "TPS7A2033", "LDO, 3.3 V")
    d.box("v4", 490, 555, 290, 60, "TPS62933", "buck, 4.0 V")
    d.box(
        "chg",
        90,
        675,
        w - 120,
        70,
        "BQ25798",
        "the charger; from the cable or from the cells it feeds everything above, 5.6 to 7.5 V",
    )
    d.box("guard", 30, 805, 230, 160 + low, "BQ40Z50-R2", "guard of the cells")
    d.box("fets", 370, 805, 190, 60, "Two AON7544", "part the cells")
    d.box("btn", 370, 905, 190, 60, "Button", "held a second: on, off")
    d.box(
        "cells",
        w - 300,
        805,
        270,
        160 + low,
        f"Two {cells}",
        "LiFePO4, in series,",
        "two thermistors on them",
        mark=cells != "18650",
    )
    if tester:
        d.box("led", 370, 985, 190, 60, "Tester", "five LEDs")
        d.link("guard", "led", "part")
    d.link("cpu", "guard", "data", "SMBus", both=True, shift=-85, lab=0.08)
    d.link("cpu", "niv", "data", "USB", both=True)
    d.link("niv", "mag", "data", "D+, D−", both=True)
    d.link("mag", "chg", "power", "5, 9 or 12 V")
    d.link("cpu", "chg", "data", "I2C", both=True, shift=440 - w / 2, lab=0.11)
    d.link("chg", "v4", "power")
    d.link("v4", "v3", "power")
    d.link("v3", "cpu", "power", "3.3 V", lab=0.82)
    d.link("chg", "v5", "power")
    d.link("mag", "v5", "part", "on")
    d.link("v5", "niv", "power", "gate")
    d.link("v5", "cpu", "power", "5.0 V")
    d.link("chg", "fets", "power", "charge, or run", both=True)
    d.link("fets", "cells", "power", "fuse, 5 A", both=True)
    d.link("guard", "fets", "data", "opens, shuts")
    d.link("cells", "guard", "data", "voltage, warmth", lab=0.16, shift=-low / 2)
    d.link("btn", "guard", "part")
    d.link("cells", "chg", "data", "warmth")
    chain(d, "v4", 630, 150, *MOTOR)
    return d


def head(d, x=800):
    d.box(
        "head",
        x,
        325,
        d.w - 30 - x,
        290,
        "The head",
        "behind two lenses;",
        "shines on the suit",
        "or reads it: both are",
        "drawn apart",
        mark=True,
        open=True,
    )
    d.link("cpu", "head", "data", "", both=True)
    d.link("chg", "head", "power")


def anchors(*lines):
    return ("st", "The anchors", lines, "radio", "UWB", "both")


def hand(line):
    return ("wrist", "The wrist", (line,), "radio", "2.4 GHz", "both")


def switch(key, title, *lines):
    return (key, title, lines, "part", "", "in", "own")


# ------------------------------------------------------------------ the guns


SWITCHES = (("Safety", "on safe: no shot"), ("Selector", "single, automatic"))
BOLT = (
    ("Hall sensor 1", "DRV5032ZE:", "the bolt drawn"),
    ("Hall sensor 2", "DRV5032ZE:", "the bolt home"),
)


def gun(name, first, second):
    """The one board of all the guns. What is on the wire of the safety and on the selector's."""
    row = [
        anchors("time, orders"),
        hand("whose it is, hits"),
        switch("trig", "Trigger", "fires, wakes it"),
        switch("safe", *first),
        switch("mode", *second),
        warmth("in the head,"),
    ]
    d = thing(
        name,
        "only on the guns' board; all four guns have the same one",
        row,
        "the same as on the explosives' board",
        w=1180,
        tester=False,
    )
    head(d)
    return d


# ------------------------------------------------------------------ the explosives


def blast(d, x, lit, way=""):
    """The infrared light that hits, the same whoever shines. `lit`: whether it is fitted; `way`: where it looks."""
    no = "not fitted here"
    d.box("drive", x, 325, 150, 60, "UCC27517", *(("drives AO3400A,", "fed by the battery") if lit else (no,)))
    d.box("code", x, 417, 150, 42, "AO3400A", "blinks the code" if lit else no)
    d.box("pot", x + 180, 325, 150, 60, "MCP4017", "how strongly" if lit else no)
    d.box("ir", x, 490, 150, 105, "33 × SFH 4240", *(("infrared, 940 nm:", "the blast,", way or "all round") if lit else (no,)), mark=bool(way))
    d.box("v6", x + 180, 490, 150, 105, "TPS62933", *(("buck, the voltage", "of the infrared") if lit else (no,)))
    d.link("cpu", "drive", "data", "11101")
    d.link("drive", "code", "data")
    d.link("cpu", "pot", "data", "I2C")
    d.link("pot", "v6", "data", "sets")
    d.link("v6", "ir", "power")
    d.link("ir", "code", "power")
    d.link("chg", "v6", "power")


def explosive(name, *used):
    """The one board of all the explosives and of the transmitter.

    `used`: what is before the first Hall sensor, before the second, on the wire for switches and on
    the wire for the white LEDs; None: not fitted in this one.
    """
    whole_board = name == "The explosives' board"
    flag = name == "The flag"
    pin, cord, wire, leds = used
    row = [
        anchors("time, orders"),
        *([] if name == "The hand transmitter" else [hand("who carries it" if flag else "whose hand it is")]),
        *(
            (
                key,
                title,
                (*kind, *(lines or ("not fitted here",))),
                "part",
                "",
                "in",
                *(["own"] if lines else []),
            )
            for key, title, kind, lines in (
                ("pin", "Hall sensor 1", ("DRV5032ZE:",), pin),
                ("cord", "Hall sensor 2", ("DRV5032ZE:",), cord),
                ("wire", "Switch", (), wire),
            )
        ),
        (
            "als",
            "LTR-329ALS-01",
            ("how dark it is" if leds else "not fitted here",),
            "data",
            "I2C",
            "in",
        ),
        (
            warmth("how warm it is,")
            if leds and not flag
            else ("temp", "TMP1075", ("not fitted here",), "data", "I2C", "in")
        ),
    ]
    d = thing(
        name,
        "what differs from one to another" if whole_board else "what this one uses in its own way",
        row,
        "the board, the same in the grenade, both mines, the charge, the transmitter and the flag",
        w=1500,
        inside="USB, the sensor of movement",
    )
    chain(
        d,
        "chg",
        800,
        170,
        ("AL8843", "holds their current" if leds else "not fitted here"),
        ("White LEDs", *(leds or ("not fitted", "here"))),
        "CTRL: on, off",
    )
    blast(d, 1000, bool(leds) and not flag, {"Tripwire mine": "all to the front"}.get(name, "round, or ahead" if whole_board else ""))
    d.box("beep", 1360, 325, 110, 60, "FUET-1230", "the beeper")
    d.link("cpu", "beep", "data", "two pins")
    return d


FLASH = ("32, one flash", "of 0.1 s")


# ------------------------------------------------------------------ the suit


def suit():
    d = Diagram(
        "The suit — one main unit and seven parts of the body",
        1000,
        715,
        "Every part has a board with a processor of its own and one link, all seven alike. What is not wanted, is not "
        "plugged in.",
    )
    d.box("helmet", 370, 60, 260, 70, "Head", "UWB, light sensor, motor")
    d.box(
        "main",
        370,
        195,
        260,
        290,
        "Main unit",
        "between the shoulder blades:",
        "processor, charger, supplies,",
        "a fuse for every link,",
        "the star of the PPS",
    )
    d.box("belt", 370, 550, 260, 70, "Belt", "cells, guard, button")
    d.box("al", 30, 195, 230, 65, "Left arm", "radio to the gun, motor")
    d.box("ar", 740, 195, 230, 65, "Right arm", "radio to the gun, motor")
    d.box("chest", 30, 270, 230, 65, "Chest", "with the belly")
    d.box("back", 740, 270, 230, 65, "Back", "with the loins")
    d.box("ll", 30, 345, 230, 65, "Left leg", "motor")
    d.box("lr", 740, 345, 230, 65, "Right leg", "motor")
    d.box("mag", 740, 420, 230, 65, "Magnetic connector", "charging and USB")
    d.link("helmet", "main", "data", "data, PPS", both=True)
    d.link("belt", "main", "power", "7 V, SMBus", both=True)
    for k in ("al", "ar", "chest", "back", "ll", "lr"):
        d.link("main", k, "data", "data, PPS", both=True)
    d.link("mag", "main", "power", "5, 9 or 12 V")
    return d


NO = "not fitted here"


def part(name, own, wires, radio=None, row=(), head=False, motor="with a diode"):
    """A part of the body: its board, its link and, on the head and on an arm, its radio.

    `wires`: how many sensors it has, each with its own; `motor`: what is said of it, "?" when that is open.
    """
    up = 0 if radio else 140  # without a radio there is no row for it
    d = Diagram(
        f"{name} — the whole circuit",
        1000,
        1005 - up,
        own=own,
        same="the board, the same on all the seven parts",
    )
    x = 30
    for key, title, lines, w, *more in [
        ("light", "Its light", ("it sees the guns, or it", "shines: both drawn apart"), 300),
        *row,
    ]:
        d.box(key, x, 50, w, 80, title, *lines, mark=key != "light", open=key == "light")
        if more:
            kind, label, way = more
            d.link(*(("radio", key) if way == "out" else (key, "radio")), kind, label, both=way == "both")
        x += w + 20
    d.box("cpu", 30, 330 - up, 720, 70, "STM32H523RET6", "reads the sensors of this part, or makes it shine")
    d.link("light", "cpu", "data", f"{wires} wires", both=True, shift=-60)
    d.box("beat", 800, 330 - up, 170, 70, "THVD1424", "gives the PPS" if head else "hears the PPS", mark=head)
    if radio:
        d.box("radio", 350, 190, 620, 70, *radio, mark=True)
        d.link("radio", "cpu", "data", "UART, PPS" if head else "UART", both=True)
        d.link(*(("radio", "beat") if head else ("beat", "radio")), "data", "PPS")
    if not head:
        d.link("beat", "cpu", "data")
    d.box(
        "end",
        30,
        800 - up,
        940,
        70,
        "The link to the main unit",
        "the battery's voltage and ground, data there, data back, a pair for the PPS",
    )
    d.link("cpu", "end", "data", "TX, RX", both=True, shift=-330, lab=0.08)
    d.link(*(("beat", "end") if head else ("end", "beat")), "data", "the pair of the PPS")
    d.box("v3", 230, 575 - up, 170, 60, "TPS7A2033", "LDO, 3.3 V")
    d.box("v4", 230, 690 - up, 520, 60, "TPS62933", "buck, 4.0 V")
    d.link("end", "v4", "power", "battery")
    d.link("v4", "v3", "power")
    d.link("v3", "cpu", "power", "3.3 V")
    no, ask = motor == NO, motor == "?"
    d.box("v3m", 550, 575 - up, 200, 60, "TPS7A2033", NO if no else "LDO, 3.3 V", open=ask)
    d.box("motor", 610, 465 - up, 140, 60, "Motor ?" if ask else "Motor", "not decided" if ask else motor, open=ask)
    d.link("cpu", "v3m", "data", "EN: on, off", shift=-75, lab=0.3)
    d.link("v4", "v3m", "power")
    d.link("v3m", "motor", "power")
    return d


def helmet():
    return part(
        "The head",
        "only on the head",
        18,
        ("ISP3080-UX", "UWB and the processor nRF52833, on a small board of its own: the time, the reports", "a TPS7A2033 of its own feeds that board"),
        [
            ("st", "The anchors", ("time, place,", "orders"), 130, "radio", "UWB", "both"),
            ("als", "LTR-329ALS-01", ("the light", "round about"), 140, "data", "I2C", "in"),
            ("temp", "TMP1075", ("the thermometer",), 120, "data", "I2C", "in"),
            ("gps", "DAN-F10N", ("GPS on its own board,", "only outdoors"), 170, "data", "UART", "in"),
        ],
        head=True,
    )


def arm():
    return part(
        "An arm",
        "only on an arm",
        27,
        ("E73-2G4M08S1C", "the short-range radio and the processor nRF52840: the wrist"),
        [
            ("gun", "The gun", ("in this hand",), 190, "radio", "2.4 GHz", "both"),
            ("held", "What asks whose hand it is", ("a grenade, mine, charge", "or a flag"), 270, "radio", "2.4 GHz", "both"),
            ("led", "LED", ("red, blinks", "with the gun's"), 120, "part", "", "out"),
        ],
    )


def chest():
    return part("The chest", "", 18, motor=NO)


def back():
    return part("The back", "", 18, motor="?")


def leg():
    return part("A leg", "", 27)


def main_unit():
    d = Diagram(
        "The main unit — the blocks",
        1000,
        765,
        "The cells, their guard, the charger and the magnetic connector have a picture of their own.",
        own="only in the main unit",
        same="the same elsewhere, or on a cable",
    )
    ports = [
        ("helm", "Head"),
        ("chest", "Chest"),
        ("back", "Back"),
        ("al", "Left arm"),
        ("ar", "Right arm"),
        ("ll", "Left leg"),
        ("lr", "Right leg"),
    ]
    step = 962 / len(ports)
    d.box(
        "con",
        30,
        190,
        940,
        60,
        "The connectors",
        "in every link: data there, data back, a pair for the PPS, the battery's voltage",
    )
    for i, (k, title) in enumerate(ports):
        d.box(k, round(30 + step * i), 70, round(step - 22), 60, title)
        d.link("con", k, "data", "", both=True)
    d.box(
        "cpu",
        30,
        320,
        330,
        90,
        "STM32H563VGT6",
        "the cycle, the links,",
        "the supplies",
        mark=True,
    )
    d.box("sup", 130, 470, 230, 60, "TPS62933, TPS7A2033", "buck 4.0 V, then LDO 3.3 V")
    d.box(
        "buf",
        420,
        320,
        250,
        90,
        "THVD1424",
        "hears the PPS; its pair goes",
        "from the head to all",
    )
    d.box(
        "fuse",
        730,
        320,
        240,
        210,
        "Seven TPS25961",
        "electronic fuses,",
        "one for every link,",
        "switched on one by one",
        mark=True,
    )
    d.box("pow", 30, 590, 940, 50, "The battery and its charging")
    d.link("cpu", "con", "data", "TX, RX seven times", both=True, shift=-55)
    d.link("con", "buf", "data", "PPS")
    d.link("buf", "cpu", "data", "")
    d.link("fuse", "con", "power", "battery")
    d.link("sup", "cpu", "power", "3.3 V")
    d.link("pow", "sup", "power", "battery")
    d.link("pow", "fuse", "power", "battery")
    d.link("cpu", "pow", "data", "USB,|I2C,|SMBus", both=True, shift=-125)
    return d


def suit_power():
    d = Diagram(
        "The suit — the battery and its charging",
        1000,
        600,
        "On the belt: the cells, their guard, the button, the tester. The rest is on the main unit's board.",
    )
    d.box("mag", 20, 80, 200, 80, "Magnetic connector", "5, 9 or 12 V, 1 A", "and USB")
    d.box("niv", 400, 60, 200, 60, "NIV1161", "guards the data")
    d.box("chg", 400, 190, 200, 100, "BQ25798", "charger,", "ends at 7.2 V")
    d.box("main", 780, 60, 200, 230, "The main unit", "its own picture")
    d.box("guard", 400, 390, 200, 100, "BQ40Z50-R2", "guard of the cells,", "two AON7544")
    d.box("cells", 20, 390, 200, 100, "Two 26700", "LiFePO4, in series,", "on a connector")
    d.box("btn", 780, 375, 200, 55, "Button", "held a second: on, off")
    d.box("led", 780, 450, 200, 55, "Tester", "five LEDs")
    d.link("mag", "niv", "data", "D+, D−", both=True)
    d.link("niv", "main", "data", "USB", both=True)
    d.link("mag", "chg", "power", "supply", at=0.5)
    d.link("chg", "main", "power", "5.6 to 7.5 V")
    d.link("chg", "guard", "power", "charge, or run", both=True)
    d.link("cells", "guard", "power", "", both=True)
    d.link("btn", "guard", "part")
    d.link("guard", "led", "part")
    return d


def belt():
    d = Diagram(
        "The belt — the battery and where its wires go",
        1000,
        715,
        "Between the belt and the main unit goes one cable of eight wires.",
        own="in the main unit",
        same="on the belt",
    )
    d.box("btn", 380, 60, 110, 50, "Button", "on, off")
    d.box("led", 510, 60, 110, 50, "Tester", "five LEDs")
    d.box(
        "cells",
        20,
        160,
        200,
        405,
        "Two 26700",
        "LiFePO4, in series,",
        "5 Ah, 5.6 to 7.2 V",
    )
    d.box(
        "guard",
        380,
        160,
        240,
        100,
        "BQ40Z50-R2",
        "the guard: voltage, current,",
        "warmth, how full",
    )
    d.box("fet", 380, 310, 240, 60, "Two AON7544", "part the plus from the suit")
    d.box("res", 380, 410, 240, 60, "A resistor", "by it the guard measures current")
    d.box("th", 380, 510, 240, 55, "Second thermistor", "on the cells, for the charger")
    d.box("cpu", 790, 160, 190, 100, "STM32H563", "the processor,", "in the main unit", mark=True)
    d.box("chg", 790, 310, 190, 255, "BQ25798", "the charger,", "in the main unit", mark=True)
    d.link("btn", "guard", "part")
    d.link("guard", "led", "part")
    d.link("cells", "guard", "data", "+, middle, −,|first thermistor")
    d.link("cells", "fet", "power", "+, fuse 5 A", both=True)
    d.link("cells", "res", "power", "−", both=True)
    d.link("cells", "th", "data", "warmth")
    d.link("guard", "fet", "data")
    d.link("guard", "cpu", "data", "SMBus, 2 wires", both=True)
    d.link("fet", "chg", "power", "+, 2 wires", both=True)
    d.link("res", "chg", "power", "−, 3 wires", both=True)
    d.link("th", "chg", "data", "1 wire")
    return d


# ------------------------------------------------------------------ the arena


def arena():
    d = Diagram(
        "The arena — a switch for sixteen anchors, a cable to everything",
        1000,
        480,
        "Anchor: UWB on the ceiling, its place is known. Tag: UWB on everything else.",
    )
    d.box(
        "srv",
        20,
        190,
        170,
        100,
        "Server",
        "Raspberry Pi 5, 8 GB:",
        "finds the places,",
        "gives the orders",
    )
    d.box(
        "sw",
        300,
        90,
        170,
        300,
        "TL-SG1218MP",
        "switch: 16 ports",
        "with PoE and one",
        "for the server",
    )
    d.box("a1", 590, 90, 170, 60, "Anchor 1", "ISP3080-UX")
    d.box("a2", 590, 210, 170, 60, "Anchor 2", "ISP3080-UX")
    d.box("an", 590, 330, 170, 60, "Anchor 5 to 128", "by the arena")
    d.box(
        "tag",
        860,
        90,
        125,
        300,
        "Tags",
        "helmets,",
        "guns,",
        "explosives,",
        "transmitters,",
        "flags,",
        "towers",
    )
    d.link("srv", "sw", "data", "one cable", both=True)
    for k in ("a1", "a2", "an"):
        d.link("sw", k, "power", "cat 6, PoE", both=True)
        d.link(k, "tag", "radio", "UWB", both=True)
    d.link("a1", "a2", "radio", "UWB, the clocks", both=True)
    d.link("a2", "an", "radio", "UWB, the clocks", both=True)
    return d


def anchor():
    d = Diagram(
        "An anchor — the blocks",
        1000,
        440,
        "The UWB board is the helmet's one without its two sensors. The nRF52833 also watches the band of the wrists.",
    )
    d.box("sw", 20, 115, 150, 70, "The switch", "one cable to each")
    d.box("esp", 290, 80, 200, 230, "ESP32-POE-IND", "Olimex, ESP32:", "Ethernet to UWB")
    d.box("isp", 610, 80, 190, 100, "ISP3080-UX", "UWB, nRF52833")
    d.box("ldo", 610, 245, 190, 65, "TPS7A2033", "LDO, 3.3 V")
    d.box("play", 880, 80, 110, 100, "The tags", "and the other", "anchors")
    d.link("sw", "esp", "power", "cat 6, PoE", both=True)
    d.link("esp", "isp", "data", "TX, RX", both=True)
    d.link("esp", "ldo", "power", "+5 V")
    d.link("ldo", "isp", "power")
    d.link("isp", "play", "radio", "UWB", both=True)
    return d


def server():
    d = Diagram(
        "The server — the blocks",
        1000,
        400,
        "The program of the link is ours, the application is not a part of the project.",
    )
    d.box("sw", 30, 80, 220, 80, "The switch", "one cable; from it", "to the anchors")
    d.box("sup", 30, 230, 220, 70, "USB-C supply", "5 V, 5 A")
    d.box(
        "pi",
        480,
        80,
        300,
        220,
        "Raspberry Pi 5",
        "8 GB, a microSD card:",
        "the places, the messages,",
        "the keys, the games",
    )
    d.link("sw", "pi", "data", "Ethernet", both=True)
    d.link("sup", "pi", "power")
    return d


# ------------------------------------------------------------------ what is drawn where

# folder: the name, then what it has beside the trigger
GUNS = {
    "pistol": ("Pistol", *SWITCHES),
    "shotgun": ("Shotgun, sawn off", *SWITCHES),
    "assault-rifle": ("Assault rifle", *SWITCHES),
    "sniper-rifle": ("Sniper rifle", *BOLT),
}
# file: the name, then what hangs on the board: the first Hall sensor, the second, the wires
PIN = ("the pin; pulled,", "wakes and arms")
EXPLOSIVES = {
    "": (
        "The explosives' board",
        PIN,
        ("another pin,", "or the cord"),
        ("one or four,", "sets it off"),
        ("32, by wire;", "or none"),
    ),
    "grenade/": ("Grenade", PIN, None, ("the lever; let go,", "starts the time"), FLASH),
    "pressure-mine/": (
        "Pressure mine",
        PIN,
        ("the second pin,", "the same"),
        ("four in parallel", "under the lid"),
        FLASH,
    ),
    "tripwire-mine/": ("Tripwire mine", PIN, ("the cord; torn", "off, sets it off"), None, FLASH),
    "remote-charge/": ("Remote charge", PIN, None, None, FLASH),
    "transmitter/": (
        "The hand transmitter",
        None,
        None,
        ("one, for firing;", "wakes it, fires"),
        None,
    ),
}
FILES = {
    "blocks.svg": whole,
    "suit/blocks.svg": suit,
    "suit/main-unit/blocks.svg": main_unit,
    "suit/helmet/blocks.svg": helmet,
    "suit/arm/blocks.svg": arm,
    "suit/chest/blocks.svg": chest,
    "suit/back/blocks.svg": back,
    "suit/leg/blocks.svg": leg,
    "suit/belt/blocks.svg": belt,
    "suit/power.svg": suit_power,
    "arena/blocks.svg": arena,
    "arena/anchor/blocks.svg": anchor,
    "arena/server/blocks.svg": server,
}
for k, v in GUNS.items():
    FILES[f"guns/{k}/blocks.svg"] = lambda v=v: gun(*v)
for k, v in EXPLOSIVES.items():
    FILES[f"explosives/{k}blocks.svg"] = lambda v=v: explosive(*v)
FILES["flag/blocks.svg"] = lambda: explosive("The flag", ("a magnet: it", "stands at home"), None, None, ("32, dimmed,", "its colour"))

if __name__ == "__main__":
    bad = False
    for name, draw in FILES.items():
        d = draw()
        svg = d.svg()
        for b in d.bad:
            print(f"{name}: {b}")
            bad = True
        path = os.path.join(ROOT, name)
        if "--check" in sys.argv:
            if not os.path.exists(path) or open(path, encoding="utf-8").read() != svg:
                print(f"{name} differs from tools/blocks.py")
                bad = True
        else:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "w", encoding="utf-8").write(svg)
    sys.exit(1 if bad else 0)

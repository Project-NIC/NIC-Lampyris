"""The tower in pictures, drawn as SVG beside its page: the whole circuit, and the tower itself.

    python3 tools/tower.py           write both pictures
    python3 tools/tower.py --check   exit 1 if a file differs, or if boxes or labels collide

The boxes and the links are those of blocks.py.
"""

import os
import sys

from blocks import FILL, INK, MARK, ROOT, SOFT, Diagram, text, wide

# ------------------------------------------------------------------ the block diagram

SERVO = "Feetech STS3250"


def blocks():
    d = Diagram(
        "The tower — the whole circuit",
        1200,
        1200,
        note="Above the slip ring: the fixed base; its processor also sets the guard and the charger. "
        "Below it: the part that turns on and on.",
        own="only the tower has it",
        same="the same as in the other things of the game",
    )
    d.box("button", 40, 70, 200, 70, "Button, tester", "on and off, how full")
    d.box("plug", 340, 70, 220, 70, "Magnetic connector", "charging, USB; NIV1161")
    d.box("led", 660, 70, 240, 70, "Red LED", "its state")
    d.box("bat", 40, 200, 200, 70, "3 × LiFePO4", "BQ40Z50-R2, BQ25798")
    d.box("pan", 340, 200, 220, 70, "Servo of the turning", SERVO, mark=True)
    d.box("proc", 660, 200, 240, 70, "STM32H743", "the base's processor", mark=True)
    d.box("light", 960, 200, 200, 70, "LTR-329ALS-01", "the light round about")
    d.box("v33", 40, 350, 170, 70, "3 × TPS62933", "3.3 V, one a radar")
    d.box("v4", 340, 295, 220, 50, "TPS62933", "3.3 V")
    d.box("near", 660, 350, 220, 70, "3 × IWRL6432WMOD", "60 GHz, fixed, all round", mark=True)
    d.box("ring", 40, 500, 1120, 50, "The slip ring", "12 circuits of 2 A: battery, with a filter on each side, and RS-485 by a THVD1424 on each side", mark=True)
    d.box("v5", 300, 620, 200, 60, "TPS62933", "5 V")
    d.box(
        "v4h",
        600,
        620,
        200,
        60,
        "2 × TPS62933",
        "3.3 V; 4.0 V, 2 × TPS7A2033",
        "for UWB and the lidar",
    )
    d.box("tilt", 40, 800, 200, 70, "Servo of the tilt", SERVO, mark=True)
    d.box("fine", 300, 740, 200, 60, "IWR6843ISK", "60–64 GHz, to 15 m", mark=True)
    d.box("head", 600, 740, 300, 190, "STM32H743", "the head's processor", mark=True)
    d.box("uwb", 990, 740, 135, 60, "ISP3080-UX", "UWB, the time")
    d.box("barrel", 990, 820, 180, 70, "The barrel", "it shines, or reads", "TMP1075: optional", open=True)
    d.box("targ", 300, 870, 200, 100, "The target ring", "16 × TSDP34156; if the", "suit shines, a strip, too,", "with a TPS62933", mark=True)
    d.box("beacon", 580, 1010, 160, 60, "White LED", "the beacon", mark=True)
    d.box("lidar", 780, 1010, 190, 60, "SDM18", "the map of partitions", mark=True)

    d.link("button", "bat", "part")
    d.link("plug", "bat", "power", shift=-25)
    d.link("plug", "proc", "data", "USB", both=True, shift=-25)
    d.link("proc", "led", "part")
    d.link("light", "proc", "data", "I2C", both=True)
    d.link("bat", "pan", "power", "TPS25946")
    d.link("bat", "v33", "power", shift=-40)
    d.link("bat", "v4", "power", shift=20)
    d.link("bat", "ring", "power", "TPS25946|4 + 4 circuits", shift=90, lab=0.8)
    d.link("v33", "near", "power", "3.3 V")
    d.link("v4", "proc", "power", shift=20)
    d.link("proc", "pan", "data", "servo bus", both=True)
    d.link("near", "proc", "data", "SPI", both=True)
    d.link("proc", "ring", "data", "RS-485", both=True, shift=110, lab=0.8)
    d.link("ring", "tilt", "power", "TPS25946", shift=-65)
    d.link("ring", "v5", "power")
    d.link("ring", "v4h", "power")
    d.link("ring", "head", "data", "RS-485", both=True, shift=100)
    d.link("v5", "fine", "power")
    d.link("v4h", "head", "power", "3.3 V")
    d.link("head", "fine", "data", "2 × UART", both=True)
    d.link("head", "tilt", "data", "servo bus", both=True)
    d.link("head", "uwb", "data", "UART, PPS", both=True)
    d.link("head", "barrel", "data", both=True)
    d.link("ring", "barrel", "power", "battery", shift=70, lab=0.3)
    d.link("head", "targ", "data", "16 wires", both=True)
    d.link("head", "beacon", "part")
    d.link("head", "lidar", "data", "UART", both=True)
    return d


# ------------------------------------------------------------------ the tower itself

SHELL, RIM, GLASS, SLOT = "#e6eaee", "#c3cad1", "#9db8dc", "#59636d"
AXIS = " stroke-dasharray='9 5 2 5'"
PARTS = (  # the numbers of the drawing: the thing, a word about it
    ("Barrel", "in the middle, tilts in its slot"),
    ("Tilt servo", "inside, on one side"),
    ("Board and UWB", "behind the radar, up by the barrel"),
    ("Radar", "in front, looks through the cover"),
    ("Lidar", "in a small window on the side"),
    ("Cover", "smooth; the beacon on top"),
    ("Collar", "over the gap, nothing winds up in it"),
    ("Base", "stands: 3 radars, cells, servo"),
    ("Target ring", "on the collar all round: hit it"),
)


class Drawing:
    """The tower from the front and from the side, not to scale; large letters, to be read on a phone."""

    def __init__(self):
        self.bad, self.out = [], []

    def rect(self, x, y, w, h, fill=MARK, r=5, inside=False):
        d = " stroke-dasharray='7 5'" if inside else ""
        self.out.append(
            f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{INK}' "
            f"stroke-width='2.2'{d}/>"
        )

    def path(self, d, fill="none", colour=INK, thick=2.2):
        self.out.append(
            f"<path d='{d}' fill='{fill}' stroke='{colour}' stroke-width='{thick}' stroke-linejoin='round'/>"
        )

    def line(self, x1, y1, x2, y2, colour=SOFT, thick=1.6, more=""):
        self.out.append(
            f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{colour}' stroke-width='{thick}'{more}/>"
        )

    def circle(self, x, y, r, fill):
        self.out.append(
            f"<circle cx='{x}' cy='{y}' r='{r}' fill='{fill}' stroke='{INK}' stroke-width='2.2'/>"
        )

    def number(self, n, x, y):
        self.circle(x, y, 15, INK)
        self.out.append(text(x, y + 6.5, str(n), 18, bold=True, fill="#ffffff"))

    def stand(self, c, name, back, front):
        """The tripod, the base and the cover; how far its collar reaches to the left and to the right."""
        self.out.append(text(c, 116, name, 21, bold=True))
        for x, top in ((c - 105, c - 18), (c, c), (c + 105, c + 18)):
            self.line(top, 672, x, 790, INK, 7, " stroke-linecap='round'")
        self.rect(c - 88, 540, 176, 134, FILL, 14)
        left = f"M{c - back} 572 Q{c - 100} 530 {c - 94} 458 L{c - 94} 284 Q{c - 94} 172 {c} 172 "
        right = f"Q{c + 94} 172 {c + 94} 284 L{c + 94} 462 Q{c + 98} 530 {c + front} 572 "
        self.path(left + right + f"Q{c} 590 {c - back} 572 Z", SHELL)
        self.path(f"M{c - 94} 462 Q{c} 478 {c + 94} 462", colour=SOFT, thick=1.4)
        self.path(f"M{c - 17} 173 A17 15 0 0 1 {c + 17} 173 Q{c} 169 {c - 17} 173 Z", "#ffffff")  # the beacon

    def ring(self, c, left, right):
        """The plates of the target ring, as many as are seen of the eight."""
        for a, b in ((left, -64), (-61, -1.5), (1.5, 61), (64, right)):
            self.path(f"M{c + a} 494 H{c + b} V546 H{c + a} Z", MARK)

    def front(self, c):
        self.stand(c, "from the front", 122, 122)
        self.ring(c, -98, 98)
        self.rect(c - 26, 592, 52, 60)  # the radars of the base
        self.rect(c - 93, 598, 10, 46, r=3)
        self.rect(c + 83, 598, 10, 46, r=3)
        self.rect(c - 37, 214, 74, 166, SLOT, 37)
        self.line(c - 88, 296, c + 88, 296, more=AXIS)  # the axis of the tilt
        self.rect(c - 86, 268, 40, 56, inside=True)  # the servo of the tilt
        board = f"M{c - 46} 388 H{c + 46} V250 H{c + 84} V460 H{c - 46} Z"  # of the head, behind its radar
        self.out.append(
            f"<path d='{board}' fill='#ffffff' stroke='{INK}' stroke-width='2.2' stroke-dasharray='7 5'/>"
        )
        self.circle(c, 296, 32, RIM)  # the barrel with its lens
        self.circle(c, 296, 23, GLASS)
        self.rect(c - 38, 395, 76, 57, r=6, inside=True)  # the radar of the head
        self.rect(c + 90, 392, 9, 26, r=3)  # the lidar
        at = (0, 296), (-66, 346), (65, 388), (0, 425), (118, 405), (-84, 184), (-136, 566), (-114, 640), (0, 520)
        for n, (x, y) in enumerate(at, 1):
            self.number(n, c + x, y)

    def side(self, c):
        self.stand(c, "from the side", 136, 112)
        self.ring(c, -100, 96)
        self.rect(c + 83, 598, 10, 46, r=3)  # a radar of the base
        self.rect(c - 60, 598, 58, 54, inside=True)  # the servo of the turning
        self.out.append(f"<g transform='rotate(-9 {c} 296)'>")
        self.rect(c - 80, 268, 164, 56, "none", 10, True)  # the barrel
        self.path(f"M{c + 84} 274 Q{c + 94} 296 {c + 84} 318", GLASS)
        self.out.append("</g>")
        self.circle(c, 296, 7, INK)
        self.rect(c + 78, 396, 9, 58, r=3, inside=True)  # the radar of the head, the board behind it
        self.rect(c + 66, 390, 6, 70, "#ffffff", 2, True)
        self.rect(c - 13, 392, 26, 26)  # the lidar
        self.line(c, 142, c, 700, more=AXIS)  # it turns round this, on and on
        self.path(f"M{c - 46} 142 A46 13 0 1 0 {c + 46} 142", colour=SOFT, thick=2.4)
        for n, x, y in (1, 116, 268), (4, 114, 425), (5, 0, 440), (6, 84, 184), (7, 134, 566), (8, 114, 640), (9, -32, 520):
            self.number(n, c + x, y)

    def svg(self):
        w, h = 720, 1220
        self.out = [
            f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>",
            f"<rect width='{w}' height='{h}' fill='#ffffff'/>",
            text(24, 42, "The tower", 28, "start", True),
            text(24, 72, "not to scale; a dashed outline is inside", 18, "start", fill=SOFT),
        ]
        self.front(180)
        self.side(515)
        self.line(24, 796, w - 24, 796)
        for n, (name, says) in enumerate(PARTS, 1):
            y = 842 + 42 * (n - 1)
            self.number(n, 40, y - 7)
            self.out += [text(66, y, name, 20, "start", True), text(272, y, says, 19, "start", fill=SOFT)]
            if wide(name, 20, True) > 200 or wide(says, 19) > w - 24 - 272:
                self.bad.append(f"too wide: {name}, {says}")
        return "\n".join([*self.out, "</svg>"]) + "\n"


def drawing():
    return Drawing()


FILES = {"tower/blocks.svg": blocks, "tower/drawing.svg": drawing}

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
                print(f"{name} differs from tools/tower.py")
                bad = True
        else:
            open(path, "w", encoding="utf-8").write(svg)
    sys.exit(1 if bad else 0)

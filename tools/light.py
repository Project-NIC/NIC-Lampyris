"""The pictures of the light, in Czech, with large letters for a phone: where the sensors of a suit are and how many,
where its infrared LEDs are and how many, the two heads of a gun, why a shot may miss the right part, what a blast
does, and all the numbers together. tools/czech.py draws them with the rest of the page's pictures.

The lenses are drawn in English too, for the page of the guns:

    python3 tools/light.py           write guns/lenses.svg
    python3 tools/light.py --check   exit 1 if it differs

Every sensor and every LED stands where calc/sensors.py and calc/plates.py have it, the same that the shots are
counted with; only what is moved there by chance stands still here.
"""

import math
import os
import sys

from czech import BODY, bad, fits, line, page, rect  # first, for calc/ has a tower.py too
from blocks import FILL, INK, KIND, MARK, ROOT, SOFT, text  # isort: skip

sys.path.insert(0, os.path.join(ROOT, "calc"))
import lens  # noqa: E402
import numpy as np  # noqa: E402
import plate  # noqa: E402
import plates  # noqa: E402
import russky  # noqa: E402
import sensors  # noqa: E402

LIGHT, SENSE = KIND["light"][0], KIND["data"][0]  # infrared light; whatever sees it
POSE, SCALE, TOP = "hang", 385, 150  # px a metre; where a man of 1.86 m begins
BLASTS = 33  # infrared LEDs of a blast, eleven rows of three: a proposal
HEAD_LEDS, EYES = 1, 1  # the LED of a gun that shines, the photodiode of one that reads
WHITE = 32
SMALL = 67  # mm, from the LED to the small lens; the front one is in its focal length (tube.py)
NEAR, FAR = 9, 25  # of 100 shots another part than the right one, at 1 m and at 20 (pane.py, one flash)
MANY = plate.MANY  # the plates of a suit
OWN = plate.EACH  # the sensors of a plate, from above down and across
REACH, SPARE = 20, 3  # m, where the middle of a gun's dot is still so many times over what a sensor needs (sensors.py)


def more(kw):
    return "".join(f" {k.replace('_', '-')}='{v}'" for k, v in kw.items())


def path(d, fill="none", **kw):
    return f"<path d='{d}' fill='{fill}'{more(kw)}/>"


def disc(x, y, rx, ry, fill, **kw):
    return f"<ellipse cx='{x:.1f}' cy='{y:.1f}' rx='{rx:.1f}' ry='{ry:.1f}' fill='{fill}'{more(kw)}/>"


def dots(points, colour, r, ring=False):
    edge = {"stroke": colour, "stroke_width": 3} if ring else {}
    return [disc(x, y, r, r, "#ffffff" if ring else colour, **edge) for x, y in points]


ENGLISH = RUSSIAN = False
EN = {  # the words of the lenses
    "Dvojitá čočka ve zbrani": "The double lens in a gun",
    "dvě celé čočky za sebou v jedné trubce, z boku a v měřítku": "two whole lenses one behind the other in a tube, from the side, to scale",
    "Zbraň, která svítí": "A gun that shines", "slabý kužel kolem": "a weak cone round it", "silná tečka": "a strong dot",
    "LED": "LED", "SFH 4725AS A01": "SFH 4725AS A01", "infračervená, 940 nm": "infrared, 940 nm",
    "Malá": "Small", "průměr 16,5 mm, ohnisko 65 mm": "16.5 mm across, focal length 65 mm", "prostředek světla roztáhne do kužele": "spreads the middle of the light in a cone",
    "Velká": "Large", "průměr 34,5 mm, ohnisko 106 mm": "34.5 mm across, focal length 106 mm", "okraj světla srovná do tečky": "straightens its rim into the dot",
    "kužel": "cone", "tečka": "dot", "zepředu": "from the front", "nedosvítí": "too weak", "slabý kužel": "the weak cone",
    "Zbraň, která čte: ta samá trubka, místo LED fotodioda": "A gun that reads: the same tube, a photodiode for the LED",
    "slabě vidí i okolí": "sees a little round it too", "nejlíp vidí tečku": "sees the dot the best",
    "PIN fotodioda": "Photodiode", "VBPW34FAS za dírkou 1,6 mm, filtr má v sobě": "VBPW34FAS behind a hole of 1.6 mm, its filter inside",
}  # fmt: skip


def say(x, y, s, size=18, anchor="start", bold=False, fill=INK, room=0):
    if (ENGLISH or RUSSIAN) and not s[0].isdigit():  # a missing word stops it
        s = f"at {s[3:]}" if s.startswith("na ") else EN[s]
    if RUSSIAN:
        s = f"на {russky.units(s[3:])}" if s.startswith("at ") else russky.picture(s)
    if room:
        fits(s, size, bold, room)
    return text(x, y, s, size, anchor, bold, fill)


def tag(x, y, s, colour=INK, size=18):  # a word on a white patch
    w = 0.66 * size * len(s) + 14
    patch = rect(round(x - w / 2), y - size, round(w), size + 9, "#ffffff", 6)
    return [patch, say(x, y, s, size, "middle", True, colour)]


def seen(cx, back, k=SCALE, top=TOP):  # a point of the body on the picture, from the front or from behind
    way = 1 if back else -1
    return lambda p: (cx + way * p[0] * k, top + (1.86 - p[2]) * k)


def man(cx, back, SCALE=SCALE, TOP=TOP):
    at, o = seen(cx, back, SCALE, TOP), []
    body = plates.body(POSE)
    for b in sorted((b for b in body if b["n"] < 4), key=lambda b: -b["n"]):
        o.append(line((at(b["p"]), at(b["q"])), BODY, 2 * b["r"] * SCALE))
    for b in body:
        if b["n"] in (1, 3):  # the hands and the feet
            hand = b["n"] == 1
            x, y = at(b["q"] + (b["q"] - b["p"]) * (0.22 if hand else 0.17))
            o.append(disc(x, y, 0.04 * SCALE, (0.045 if hand else 0.03) * SCALE, BODY))
    x0, x1 = cx - 0.215 * SCALE, cx + 0.215 * SCALE
    y0, y1 = (TOP + (1.86 - z) * SCALE for z in (1.47, 0.86))
    a = 0.185 * SCALE
    top, low = y0 - 0.067 * SCALE, y1 + 0.04 * SCALE
    trunk = f"M{x0:.0f} {y0:.0f} Q{cx} {top:.0f} {x1:.0f} {y0:.0f} L{cx + a:.0f} {y1:.0f}"
    o.append(path(f"{trunk} Q{cx} {low:.0f} {cx - a:.0f} {y1:.0f} Z", BODY))
    w, h = 0.1 * SCALE, 0.12 * SCALE
    o.append(path(f"M{cx - w / 2:.0f} {y0 - h + 4:.0f} h{w:.0f} v{h:.0f} h{-w:.0f} Z", BODY))
    x, y = at((0, 0, 1.70))
    o.append(disc(x, y, 0.13 * SCALE, 0.155 * SCALE, BODY))
    if not back:
        o.append(disc(x, y + 0.036 * SCALE, 0.083 * SCALE, 0.093 * SCALE, "#ffffff", opacity=0.75))
    return o


PLATE, SHELL = "#424a53", "#afb8c1"  # a plate from outside, black; grey
TRUNK = {  # the plates of the trunk from the front and from behind, m: from side to side, from below up; whose sensors
    False: [
        (-0.15, 0.15, 1.24, 1.44, "chest"), (-0.10, 0.10, 1.12, 1.23, "belly"), (-0.10, 0.10, 1.00, 1.11, "belly"),
        (-0.165, -0.11, 1.12, 1.23, "sides"), (0.11, 0.165, 1.12, 1.23, "sides"), (-0.165, -0.11, 1.00, 1.11, "sides"),
        (0.11, 0.165, 1.00, 1.11, "sides"), (-0.14, 0.14, 0.88, 0.99, "lower front"), (-0.055, 0.055, 1.475, 1.525, "neck"),
    ],
    True: [
        (-0.15, 0.15, 1.22, 1.44, "back"), (-0.15, -0.005, 1.01, 1.21, "ribs behind"), (0.005, 0.15, 1.01, 1.21, "ribs behind"),
        (-0.14, 0.14, 0.88, 1.0, "lower back"),
    ],
}  # fmt: skip
HELMET = {  # the sensors of its three plates
    False: [(s * x, z) for s in (-1, 1) for x in (0.097, 0.120) for z in (1.70, 1.755)],
    True: [(x, z) for x in (-0.045, 0.045) for z in (1.67, 1.77)],
}


def shown(back):  # the plates that are seen from that side, m: four corners each, and how many sensors
    out = []
    for b in plates.body(POSE):
        if b["n"] > 3:
            continue
        p, q = b["p"][[0, 2]], b["q"][[0, 2]]
        u = (q - p) / np.linalg.norm(q - p)
        side, half = np.array([u[1], -u[0]]), b["r"] * 1.12
        a, c = p + u * 0.035, q - u * 0.035
        for lo, hi in ((-half, -0.004), (0.004, half)) if back else ((-half, half),):  # of three round, one is in front
            out.append(((a + side * lo, a + side * hi, c + side * hi, c + side * lo), OWN["forearm"]))
        if b["n"] in (1, 3) and not back:  # the hands and the boots
            c, size = q + (q - p) * (0.22 if b["n"] == 1 else 0.17), np.array((0.036, 0.036 if b["n"] == 1 else 0.026))
            out.append((tuple(c + size * v for v in ((-1, 1), (1, 1), (1, -1), (-1, -1))), OWN["hand"]))
    for x0, x1, z0, z1, name in TRUNK[back]:
        out.append((tuple(np.array(v) for v in ((x0, z1), (x1, z1), (x1, z0), (x0, z0))), OWN[name]))
    return out


def eyes(corners, many):  # where the sensors of a plate are
    a, b, c, d = corners
    at = [[(k + 0.5) / n for k in range(n)] for n in many]
    return [(1 - v) * ((1 - u) * a + u * b) + v * ((1 - u) * d + u * c) for v in at[0] for u in at[1]]


def wears(at, k, back, shines, r=3):  # the plates on a man, the sensors in them
    to = lambda v: at((v[0], 0, v[1]))  # noqa: E731
    (x, y), fill = to((0, 1.70)), LIGHT if shines else PLATE
    look = {"stroke": INK, "stroke_width": 1.5, "fill_opacity": 0.55 if shines else 1}
    o = [disc(x, y, 0.137 * k, 0.16 * k, fill, **look)]
    if not back:
        o += [disc(x, y + 0.036 * k, 0.083 * k, 0.093 * k, c, opacity=q) for c, q in ((BODY, 1), ("#ffffff", 0.75))]
    pockets = dots([to(v) for v in HELMET[back]], SENSE, r, True)
    for corners, many in shown(back):
        pts = [to(c) for c in corners]
        o.append(path("M" + " L".join(f"{u:.1f} {v:.1f}" for u, v in pts) + " Z", fill, stroke_linejoin="round", **look))
        if shines:  # the LEDs on its two straight edges: along a limb, at the ends of a strip of the trunk
            o += [line((pts[i], pts[j]), LIGHT, 3.5) for i, j in ((0, 3), (1, 2))]
        small = r if many != OWN["hand"] else r * 0.7
        pockets += dots([to(v) for v in eyes(corners, many)], SENSE, small, True)
    return o + pockets


def worn(title, under, shines, unit, count, foot):  # two men, the plates that they wear, how much of it where
    o = [say(24, 40, title, 27, bold=True, room=680), say(24, 70, under, 18, fill=SOFT, room=680)]
    for cx, back, name in ((150, False, "zepředu"), (570, True, "zezadu")):
        o += [say(cx, 112, name, 19, "middle", True), *man(cx, back), *wears(seen(cx, back), SCALE, back, shines)]
    leads = (  # the name, how many, how high, where the lines to both men end; None: only one of them
        ("Hlava a krk", count("helmet", "neck"), 1.74, (0.13, 1.74), (0.13, 1.74)),
        ("Hruď, břicho", count("chest", "belly", "sides", "lower front"), 1.42, (0.15, 1.33), None),
        ("Záda", count("back", "ribs behind", "lower back"), 1.24, None, (0.15, 1.28)),
        ("Každá ruka", count("upper arm", "forearm", "hand"), 1.02, (0.28, 1.02), (0.28, 1.02)),
        ("Každá noha", count("thigh", "shin", "boot"), 0.60, (0.19, 0.60), (0.19, 0.60)),
    )
    for name, many, z, left, right in leads:
        y = TOP + (1.86 - z) * SCALE
        for end, cx, way in ((left, 150, 1), (right, 570, -1)):
            if end:
                x, h = cx + way * end[0] * SCALE, TOP + (1.86 - end[1]) * SCALE
                o += [line(((x, h), (360 - way * 66, y)), SOFT, 1.5), *dots([(x, h)], SOFT, 3.5)]
        o += [say(360, y - 6, name, 19, "middle", True, room=138)]
        words = f"{many} {unit(many)}"
        o += [say(360, y + 22, words, 20, "middle", True, LIGHT if shines else SENSE, 138)]
    y = TOP + 1.86 * SCALE + 40
    for i, (mark, words) in enumerate(foot):
        if mark:
            o += mark(34, y + 32 * i - 5)
        o.append(say(56 if mark else 24, y + 32 * i, words, 18, room=664 if not mark else 632))
    return page(720, int(y + 32 * len(foot)), *o)


POCKET = (lambda x, y: dots([(x, y)], SENSE, 5, True), "čidla TSDP34156, každé ve svém důlku")


def the_sensors():
    foot = [
        POCKET,
        (lambda x, y: [rect(x - 9, y - 9, 18, 18, PLATE, 4)], "plát: světlo na něj padne kamkoli a čidla ho uvidí"),
        (None, "Ve zbrani k tomu svítí jedna infračervená LED za dvěma čočkami."),
    ]
    under = f"{MANY} plátů, dohromady {plate.EYES} čidel"
    return worn("Svítí zbraň: čidla na obleku", under, False, lambda n: "čidla" if n < 5 else "čidel", plate.sensors, foot)


def the_strips():
    bar = lambda x, y: [line(((x - 9, y), (x + 9, y)), LIGHT, 4)]  # noqa: E731
    foot = [
        (bar, f"infračervený pásek na dvou rovných hranách plátu"),
        POCKET,
        (None, "Střední velikost, na větší je ho víc. Čidla vidí výbuchy."),
    ]
    under = f"stejných {MANY} plátů, na hranách asi {plate.METRES:.0f} m infračerveného pásku"
    return worn("Svítí oblek: pásek na obleku", under, True, lambda n: "m pásku", lambda *names: f"{plate.strip(*names):.1f}".replace(".", ","), foot)


def glass(x, y, h, w, matt=False):  # a lens from the side
    edge = {"stroke": INK, "stroke_width": 2}
    o = [path(f"M{x} {y - h / 2} Q{x + w} {y} {x} {y + h / 2} Q{x - w} {y} {x} {y - h / 2} Z", "#cfe3ff", **edge)]
    if matt:
        low, side = y + h / 2, w * 0.42
        right = f"M{x} {y} L{x + w / 2:.0f} {y} Q{x + side:.0f} {y + h / 4} {x} {low}"
        o.append(path(f"{right} Q{x - side:.0f} {y + h / 4} {x - w / 2:.0f} {y} Z", "#8c959f", **edge))
    return o


def tube(y, eye):  # the two lenses of a gun from the side, to scale; an LED at their end or a photodiode
    F, shade, r, cen, _ = sensors.PAR
    x0, k, colour = 74, 2.9, SENSE if eye else LIGHT
    a, b = x0 + SMALL * k, x0 + F * k  # where the small lens and the front one stand
    o = [rect(x0 - 26, y - 64, round(b - x0 + 40), 128, FILL, 8)]
    o.append(path(f"M{b} {y - cen * 2} L706 {y - 108} L706 {y + 108} L{b} {y + cen * 2} Z", colour, opacity=0.12))
    for w in (-1, 1):  # the ring round the small lens makes the dot, what goes through it the cone
        ring = f"M{x0} {y} L{b} {y + w * shade * k} L706 {y + w * (shade * k + 8)} L706 {y + w * (r * k + 12)}"
        o.append(path(f"{ring} L{b} {y + w * r * k} Z", colour, opacity=0.4))
        o.append(line(((x0, y), (a, y + w * 6.5 * k), (b, y + w * 3 * k)), colour, 1.6, " stroke-dasharray='6 5'"))
    o += [*glass(a, y, 16.5 * k, 16), *glass(b, y, 34.5 * k, 24)]
    o += [rect(x0 - 9, y - 14, 13, 28, "#ffffff", 3)] if eye else dots([(x0, y)], LIGHT, 8)
    return o, x0, a, b


def heads():  # the double lens of a gun, either way
    F, _, r, cen, weak = sensors.PAR
    ends = REACH * math.sqrt(SPARE * weak)  # m, how far a sensor sees the weak cone
    dot = lambda d: 100 * (2 * r / 1000 + 2 * d / F)  # noqa: E731  cm, how wide the dot is d metres away
    cone = lambda d: 100 * (2 * cen / 1000 + 2 * math.tan(math.radians(sensors.WIDE)) * d)  # noqa: E731
    o = [say(24, 40, "Dvojitá čočka ve zbrani", 27, bold=True, room=680)]
    o.append(say(24, 70, "dvě celé čočky za sebou v jedné trubce, z boku a v měřítku", 18, fill=SOFT, room=680))
    y = 190
    o.append(say(24, 108, "Zbraň, která svítí", 20, bold=True))
    more_, x0, a, b = tube(y, False)
    o += more_
    o += [say(470, y - 70, "slabý kužel kolem", 17, fill=SOFT), say(470, y + 6, "silná tečka", 19, bold=True)]
    for u, v, s in ((x0, a, f"{SMALL} mm"), (a, b, f"{F - SMALL} mm")):  # how far apart
        h = y + 90
        o += [line(((u, h), (v, h)), INK, 1.8), *(line(((w, h - 7), (w, h + 7)), INK, 1.8) for w in (u, v))]
        o.append(say((u + v) / 2, h + 24, s, 18, "middle", True))
    # what it is made of, and the lenses from the front
    y = 346
    rows = (
        ("LED", "SFH 4725AS A01", "infračervená, 940 nm"),
        ("Malá", "průměr 16,5 mm, ohnisko 65 mm", "prostředek světla roztáhne do kužele"),
        ("Velká", "průměr 34,5 mm, ohnisko 106 mm", "okraj světla srovná do tečky"),
    )
    aside = 126 if RUSSIAN else 92
    for i, (name, what, why_) in enumerate(rows):
        o += [say(24, y + 52 * i, name, 18, bold=True), say(aside, y + 52 * i, what, 18, room=400)]
        o.append(say(aside, y + 52 * i + 23, why_, 17, fill=SOFT, room=400))
    cx, cy, k = 600, y + 44, 4.2
    edge = {"stroke": INK, "stroke_width": 2}
    for r_, fill in ((17.25 * k, "#b9a7e6"), (8.25 * k, "#e7dff5")):
        o.append(disc(cx, cy, r_, r_, fill, **edge))
    o += [say(cx, cy + 5, "kužel", 16, "middle"), say(cx, cy - 47, "tečka", 16, "middle")]
    o.append(say(cx, cy + 98, "zepředu", 17, "middle", fill=SOFT))
    y = 528
    o.append(rect(24, y, 672, 118, FILL, 8))
    for i, d in enumerate((1, 5, 10, 20)):
        o.append(say(300 + 110 * i, y + 30, f"na {d} m", 18, "middle", True))
        o.append(say(300 + 110 * i, y + 64, f"{dot(d):.0f} cm", 18, "middle"))
        o.append(say(300 + 110 * i, y + 98, f"{cone(d):.0f} cm" if d < ends else "nedosvítí", 18, "middle", fill=SOFT))
    o += [say(40, y + 64, "silná tečka", 18), say(40, y + 98, "slabý kužel", 18, fill=SOFT)]
    y = 806
    o.append(say(24, 692, "Zbraň, která čte: ta samá trubka, místo LED fotodioda", 20, bold=True, room=680))
    more_, x0, a, b = tube(y, True)
    o += more_
    o += [say(470, y - 70, "slabě vidí i okolí", 17, fill=SOFT), say(470, y + 6, "nejlíp vidí tečku", 19, bold=True)]
    o.append(say(24, y + 100, "PIN fotodioda", 18, bold=True))
    o.append(say(170, y + 100, "VBPW34FAS za dírkou 1,6 mm, filtr má v sobě", 18, room=530))
    return page(720, y + 126, *o)


def why():  # the two reasons why a shot at the body is not always the right part
    r_, F = sensors.PAR[2], sensors.PAR[0]
    o = [say(24, 40, "Proč to není vždycky 100 ze 100", 27, bold=True, room=680)]
    o.append(say(24, 70, "svítí zbraň, pláty na hrudi a rukách zepředu", 18, fill=SOFT))
    near = "Tečka má jen 5 cm. Splete se,", "když padne na hranu dvou částí:", f"{NEAR} ran ze 100."
    both = "Tečka má 41 cm a vidí ji hruď", "i ruka. Platí ta, kam jí padne víc,", f"a {FAR}× ze 100 je to ta druhá."
    for x0, d, aim, head, rows in (
        (24, 1, (0.168, 1.30), "Zblízka, 1 metr", near),
        (372, 20, (0.17, 1.22), "Zdálky, 20 metrů", both),
    ):
        frame = f"<rect x='{x0}' y='122' width='324' height='330' rx='8'"
        k, top, cx = 560, -65, x0 + 162
        at = seen(cx, False, k, top)
        o.append(say(x0, 108, head, 20, bold=True))
        o.append(f"<clipPath id='c{d}'>{frame}/></clipPath><g clip-path='url(#c{d})'>{frame} fill='{FILL}'/>")
        o += [*man(cx, False, k, top), *wears(at, k, False, False, 4)]
        x, y = at((aim[0], 0, aim[1]))
        size = (r_ / 1000 + d / F) * k
        o.append(disc(x, y, size, size, LIGHT, opacity=0.5))
        cross = f"M{x - 9:.0f} {y:.0f} H{x + 9:.0f} M{x:.0f} {y - 9:.0f} V{y + 9:.0f}"
        o += [path(cross, stroke="#ffffff", stroke_width=3), "</g>"]
        o.append(f"{frame} fill='none' stroke='{INK}' stroke-width='2'/>")
        for i, row in enumerate(rows):
            o.append(say(x0, 484 + 27 * i, row, 17, room=324))
    o += [*dots([(34, 583)], SENSE, 7, True), say(52, 589, "čidla v plátu; vidí světlo, které padne kamkoli na něj", 18)]
    o.append(say(24, 621, "Křížek je místo, kam míří hlaveň.", 18, fill=SOFT))
    return page(720, 643, *o)


def blast():  # a mine from above
    cx, cy, o = 360, 330, []
    o += [say(24, 40, "Výbuch: jeden záblesk do všech stran", 27, bold=True, room=680)]
    o.append(say(24, 70, "pohled shora; platí, ať svítí zbraň, nebo oblek", 18, fill=SOFT, room=680))
    o.append(disc(cx, cy, 215, 215, LIGHT, opacity=0.16))
    wall = ((468, 250), (468, 410))
    far = [(cx + (w[0] - cx) * 4, cy + (w[1] - cy) * 4) for w in wall]
    o.append(path("M" + " L".join(f"{x} {y}" for x, y in (wall[0], *far, wall[1])) + " Z", "#ffffff"))  # its shadow
    for i in range(24):
        w = 2 * math.pi * (i + 0.5) / 24
        end = 215
        if abs(math.sin(w)) < 0.62 and math.cos(w) > 0:
            end = min(215, 104 / math.cos(w))
        ray = [(cx + e * math.cos(w), cy + e * math.sin(w)) for e in (40, end)]
        o.append(line(ray, LIGHT, 2.5, " stroke-dasharray='7 6'"))
    o += [line(wall, INK, 9), *tag(500, 232, "přepážka")]
    o.append(disc(cx, cy, 32, 32, MARK, stroke=INK, stroke_width=2.5))
    o.append(say(cx, cy + 6, "mina", 17, "middle", True))
    for x, y, what, hit in ((205, 240, "trefený", True), (590, 322, "přežije", False), (300, 470, "trefený", True)):
        o.append(disc(x, y, 21, 21, BODY, stroke=LIGHT if hit else SOFT, stroke_width=4))
        o += tag(x, y + 46, what, LIGHT if hit else SOFT)
    y = 600
    for i, (mark, a, b) in enumerate((
        (dots([(38, y - 6)], LIGHT, 8), f"{BLASTS} infračervených LED", "ty trefují; počet je návrh"),
        (dots([(38, y + 32)], "#d4a72c", 8), f"{WHITE} bílých LED", "záblesk pro oči, nic nedělají"),
    )):
        o += [*mark, say(58, y + 38 * i, a, 20, bold=True, room=270)]
        o.append(say(330, y + 38 * i, b, 18, fill=SOFT, room=370))
    o.append(say(24, y + 86, "Kód je stejný jako u rány, jen říká, že svítilo zařízení.", 18, room=680))
    return page(720, y + 112, *o)


def numbers():  # everything together
    o = [say(24, 40, "Kolik čeho kde je", 27, bold=True)]
    o.append(say(24, 70, "infračervené LED a co je vidí", 18, fill=SOFT))
    cols = (170, 445)
    for x, s in zip(cols, ("Svítí zbraň", "Svítí oblek")):
        o += [rect(x, 92, 262, 42, FILL, 8), say(x + 131, 120, s, 20, "middle", True)]
    eye = f"{EYES} fotodioda"
    rows = (
        ("Oblek", (f"{plate.EYES} čidel", "27 na ruce i na noze", SENSE), (f"{plate.METRES:.0f} m pásku", f"a {plate.EYES} čidel na výbuchy", LIGHT)),
        ("Zbraň", (f"{HEAD_LEDS} LED", "za dvěma čočkami", LIGHT), (eye, "za dvěma čočkami", SENSE)),
        (
            "Výbušnina",
            (f"{BLASTS} LED", "návrh; trefuje světlem", LIGHT),
            (f"{BLASTS} LED", "vidí je ta čidla na výbuchy", LIGHT),
        ),
        ("Věž", ("LED za čočkou", "počet není rozhodnutý", LIGHT), (eye, "za čočkou", SENSE)),
    )
    for i, (name, *both) in enumerate(rows):
        y = 150 + 92 * i
        o.append(say(24, y + 46, name, 20, bold=True, room=140))
        for x, (a, b, colour) in zip(cols, both):
            o += [rect(x, y, 262, 78, "#ffffff", 8), say(x + 131, y + 34, a, 23, "middle", True, colour, 250)]
            o.append(say(x + 131, y + 60, b, 17, "middle", fill=SOFT, room=250))
    y = 150 + 92 * len(rows) + 22
    o += [*dots([(34, y - 5)], LIGHT, 7), say(52, y, "svítí infračerveně", 18)]
    o += dots([(262, y - 5)], SENSE, 6, True)
    o.append(say(280, y, "vidí světlo", 18))
    o.append(say(24, y + 34, f"Výbušnina má k tomu {WHITE} bílých LED jen pro oči.", 18, fill=SOFT, room=680))
    return page(720, y + 56, *o)




def armour():  # the rigid plates of the suit from the front, and one plate cut through, either way
    o = [say(24, 40, "Zbroj z plátů", 27, bold=True, room=680)]
    o += [say(24, 70, f"{MANY} plátů, klouby zůstávají volné", 18, fill=SOFT, room=680)]
    o += [say(150, 112, "zepředu", 19, "middle", True), *man(150, False), *wears(seen(150, False), SCALE, False, False)]
    for (x, z), name in (((0.13, 1.74), "helma"), ((0.15, 1.34), "hruď"), ((0.28, 1.27), "nadloktí"), ((0.30, 1.02), "předloktí"),
                         ((0.19, 0.70), "stehno"), ((0.17, 0.30), "bérec")):  # fmt: skip
        u, v = seen(150, False)((-x, 0, z))
        o += [line(((u, v), (290, v)), SOFT, 1.5), say(296, v + 6, name, 18, bold=True, room=124)]
    X, W, GLASS = 430, 250, "#cfe3ff"
    o.append(say(X, 150, "Plát v řezu", 21, bold=True, room=W))

    def cut(y, title, shines):  # the plate painted on both sides, two of its sensors in their pockets
        top, mid = y + 52, X + W / 2
        g = [say(X, y, title, 19, bold=True, room=W), rect(X, top + 12, W, 34, INK, 2), rect(X, top + 18, W, 22, GLASS, 0), rect(X + 1, top + 40, W - 2, 5, "#fff", 1)]
        if shines:
            g += [rect(x, top + 21, 8, 16, LIGHT, 2) for x in (X - 11, X + W + 3)]
        for c in (mid, mid + 84):
            g += [rect(round(c - 13), top + 40, 26, 22, SENSE, 3), path(f"M{c - 9} {top + 41} A9 9 0 0 1 {c + 9} {top + 41} Z", SENSE)]
        way = (X + 46, top - 36), (X + 46, top + 20), (X + 78, top + 38), (X + 104, top + 20), (mid - 9, top + 36)
        if shines:
            way = (X - 3, top + 29), (X + 30, top + 20), (X + 62, top + 38), (X + 88, top + 20), (X + 104, top - 36)
        g.append(line(way, LIGHT, 2.5))
        (a, b), (c, d) = way[-2:]
        n = math.hypot(c - a, d - b)
        u, v = (c - a) / n * 10, (d - b) / n * 10
        tip = f"M{c:.1f} {d:.1f} L{c - u + v / 2:.1f} {d - v - u / 2:.1f} L{c - u - v / 2:.1f} {d - v + u / 2:.1f} Z"
        return g + [path(tip, LIGHT), say(mid, top + 92, "tělo", 16, "middle", fill=SOFT)]

    o += cut(190, "Když oblek svítí", True)
    o.append(say(X, 364, "čidla pak vidí výbuchy", 16, fill=SOFT, room=W + 30))
    o += cut(410, "Když oblek přijímá", False)
    key = (
        (GLASS, "matný plast 5 mm"),
        (LIGHT, "LED 940 nm na hranách"),
        (SENSE, "čidla TSDP34156 v důlcích"),
        (INK, "nátěr, pustí infračervené"),
        ("#fff", "bílý nástřik, odráží"),
    )
    for i, (fill, words) in enumerate(key):
        o += [rect(X, 590 + 28 * i, 18, 18, INK, 4), rect(X + 1, 591 + 28 * i, 16, 16, fill, 3), say(X + 28, 605 + 28 * i, words, 17, room=W)]
    y = TOP + 1.86 * SCALE + 40
    foot = (
        "Každý plát má jeden konektor. Poškozený se vymění celý.",
        "Plát je z jednoho kusu. Nahoře je černý nebo maskáčový, dole bílý.",
        "Oba způsoby mají stejné pláty. Liší se jen tím, jestli mají LED.",
    )
    o += [say(24, y + 32 * i, words, 18, room=680) for i, words in enumerate(foot)]
    return page(720, int(y + 32 * len(foot)), *o)


def files():
    return {
        "light-sensors.svg": the_sensors(),
        "light-strips.svg": the_strips(),
        "light-heads.svg": heads(),
        "light-why.svg": why(),
        "light-blast.svg": blast(),
        "light-numbers.svg": numbers(),
        "light-armour.svg": armour(),
    }


def russian():
    global RUSSIAN
    RUSSIAN = True
    svg = heads()
    RUSSIAN = False
    return svg


if __name__ == "__main__":
    ENGLISH, where = True, os.path.join(ROOT, "guns", "lenses.svg")
    svg = heads()
    if bad:
        sys.exit("\n".join(bad))
    if "--check" in sys.argv:
        same = os.path.exists(where) and open(where, encoding="utf-8").read() == svg
        sys.exit(0 if same else "guns/lenses.svg differs from tools/light.py")
    open(where, "w", encoding="utf-8").write(svg)

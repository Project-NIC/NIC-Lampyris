"""The example of an arena, drawn from above and in a section, beside the arena's page.

    python3 tools/plan.py           write arena/plan.svg
    python3 tools/plan.py --check   exit 1 if it differs

The plan, and which anchors see the player over the partitions or hear him through a board, are of
calc/arena.py; this script only draws them. Needs numpy.
"""

import os
import sys

import numpy as np
from blocks import FILL, FONT, INK, KIND, ROOT, SOFT, esc

sys.path.insert(0, os.path.join(ROOT, "calc"))
import arena as A  # noqa: E402

M, LEFT, TOP, WIDE = 53, 98, 226, 1000  # units a metre; where the hall begins; the picture
RADIO, CABLE, PLAYER, CRATE = KIND["radio"][0], KIND["data"][0], "#c2410c", "#d8dee4"
WHERE, HIGH = (2.0, 7.3), 5.0  # m: the player, inside a booth, and the anchors
DOTS, WIRE = " stroke-dasharray='2 12'", " stroke-dasharray='1 11'"


def x_(m):
    return round(LEFT + M * m, 1)


def y_(m):
    return round(TOP + M * m, 1)


def text(x, y, s, size=27, anchor="middle", bold=False, fill=INK, turn=False):
    turned = f" transform='rotate(-90 {x:g} {y:g})'" if turn else ""
    return (
        f"<text x='{x:g}' y='{y:g}' font-size='{size}' text-anchor='{anchor}' "
        f"font-weight='{'bold' if bold else 'normal'}' fill='{fill}' {FONT}{turned}>{esc(s)}</text>"
    )


def line(x1, y1, x2, y2, colour=INK, thick=3, more=""):
    return (
        f"<line x1='{x1:g}' y1='{y1:g}' x2='{x2:g}' y2='{y2:g}' stroke='{colour}' "
        f"stroke-width='{thick}' stroke-linecap='round'{more}/>"
    )


def rect(x, y, w, h, fill, more=""):
    return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' fill='{fill}'{more}/>"


def dot(x, y, r, fill, rim="#ffffff", thick=4):
    return (
        f"<circle cx='{x:g}' cy='{y:g}' r='{r}' fill='{fill}' stroke='{rim}' "
        f"stroke-width='{thick}'/>"
    )


def size():
    """How wide and how long the hall is."""
    mid, side, y, x = x_(A.W / 2), y_(A.L / 2), TOP - 34, LEFT - 40
    out = [text(mid, y + 10, f"{A.W:.0f} m", fill=SOFT)]
    out.append(text(x + 10, side, f"{A.L:.0f} m", fill=SOFT, turn=True))
    for a, b in ((x_(0), mid - 56), (mid + 56, x_(A.W))):
        out.append(line(a, y, b, y, SOFT, 2))
    for a, b in ((y_(0), side - 56), (side + 56, y_(A.L))):
        out.append(line(x, a, x, b, SOFT, 2))
    out += [line(a, y - 9, a, y + 9, SOFT, 2) for a in (x_(0), x_(A.W))]
    return out + [line(x - 9, b, x + 9, b, SOFT, 2) for b in (y_(0), y_(A.L))]


def floor():
    """The hall with the starts, the crates and the partitions, and the rooms before it."""
    w, h, deep = M * A.W, M * A.L, 1.9
    out = [rect(x_(0), y_(0), w, h, FILL)]
    for x, y, colour, ink, name in (
        (0, 0, "#dbe8f9", "#1b4b8a", "blue"),
        (A.W - 4.6, A.L - 3.6, "#fbdfda", "#a3301a", "red"),
    ):
        out.append(rect(x_(x), y_(y), M * 4.6, M * 3.6, colour))
        a, b = (2.85, 1.95) if y == 0 else (13.0, 22.2)
        out += [
            text(x_(a), y_(b + 0.65 * i), s, 29, "middle", True, ink)
            for i, s in enumerate((name, "start"))
        ]
    out.append(rect(x_(0), y_(A.L), w, M * deep, "#ffffff", f" stroke='{INK}' stroke-width='6'"))
    out.append(line(x_(8.2), y_(A.L), x_(8.2), y_(A.L + deep), INK, 6))
    for x, names in (
        (4.1, ("changing room", "and charging")),
        (12.1, ("the staff:", "switch, server")),
    ):
        out += [text(x_(x), y_(A.L + 0.85 + 0.65 * i), s) for i, s in enumerate(names)]
    edge = f" stroke='{SOFT}' stroke-width='2' rx='4'"
    for x1, y1, x2, y2 in A.CRATES:
        out.append(rect(x_(x1), y_(y1), M * (x2 - x1), M * (y2 - y1), CRATE, edge))
    out += [line(x_(x1), y_(y1), x_(x2), y_(y2), INK, 8) for x1, y1, x2, y2 in A.WALLS]
    frame = f" stroke='{INK}' stroke-width='10'"
    out.append(rect(x_(0) - 4, y_(0) - 4, w + 8, h + 8, "none", frame))
    out.append(rect(x_(5.6), y_(A.L) - 2, M * 1.4, 13, "#ffffff"))
    out.append(text(x_(6.3), y_(A.L - 0.95), "entrance", 24, fill=SOFT))
    out.append(text(x_(1.6), y_(14.92), "crate 1.2 m", 24, "start", fill=SOFT))
    out.append(text(x_(12.9), y_(4.72), f"partition {A.TALL} m", 25))
    return out + [text(x_(12.1), y_(8.5), "booth 2.4 × 2.4 m", 25)]


def radio():
    """The anchors with their cables, and the ways to the player."""
    anchors, far = A.hang(A.W, A.L, 3, 3), A.W - A.EDGE
    out = [
        line(x_(A.EDGE), y_(y), x_(far), y_(y), CABLE, 5, WIRE)
        for y in (A.EDGE, A.L / 2, A.L - A.EDGE)
    ]
    out.append(line(x_(far), y_(A.EDGE), x_(far), y_(A.L + 0.3), CABLE, 5, WIRE))
    here = x_(WHERE[0]), y_(WHERE[1])
    for a in anchors:
        n, more = A.way(np.array([WHERE]), A.GROWN, a, HIGH, A.WALLS)
        assert more[0] > 0, a  # all of them hear him
        out.append(line(*here, x_(a[0]), y_(a[1]), RADIO, 5, DOTS if n[0] else ""))
    for i, (x, y) in enumerate(anchors):
        out += [
            dot(x_(x), y_(y), 26, RADIO),
            text(x_(x), y_(y) + 10, str(i + 1), 28, bold=True, fill="#ffffff"),
        ]
    return out + [dot(*here, 19, PLAYER)]


def legend(y):
    out, x, step = [], x_(0), 46
    lines = (
        ("an anchor under the ceiling", dot(x + 44, y - 9, 19, RADIO)),
        ("a player, here inside a booth", dot(x + 44, y + step - 9, 17, PLAYER)),
        ("seen directly, over the partitions", ("", RADIO, 2)),
        ("heard through a board, weaker", (DOTS, RADIO, 3)),
        ("a cable from every anchor to the switch", (WIRE, CABLE, 4)),
    )
    for i, (s, mark) in enumerate(lines):
        if not isinstance(mark, str):
            more, colour, k = mark
            mark = line(x + 6, y + k * step - 9, x + 84, y + k * step - 9, colour, 5, more)
        out += [mark, text(x + 112, y + i * step, s, 27, "start")]
    return out, y + len(lines) * step


def section(y):
    """Across the hall: the way from an anchor to a player behind a partition, two ceilings."""
    out = [text(x_(0), y, "Why a high ceiling helps", 34, "start", True)]
    ground = y + 36 + M * HIGH
    up = lambda z: round(ground - M * z, 1)  # noqa: E731
    wall, man, anchor, low = 8.6, 11.4, 0.7, 3.3
    out.append(rect(x_(0), up(HIGH), M * A.W, M * HIGH, FILL, f" stroke='{INK}' stroke-width='9'"))
    out.append(line(x_(0) + 6, up(low), x_(A.W) - 6, up(low), SOFT, 3, " stroke-dasharray='12 12'"))
    out += [line(x_(x), up(A.TALL), x_(x), ground - 9, "#afb8c1", 8) for x in (4.2, 13.9)]
    out.append(line(x_(wall), up(A.TALL), x_(wall), ground - 9, INK, 8))
    x, head = x_(man), up(A.GROWN)
    out.append(
        f"<path d='M{x - 17:g} {ground - 6:g} L{x - 13:g} {up(0.85)} L{x - 20:g} {up(1.36)} "
        f"Q{x:g} {up(1.5)} {x + 20:g} {up(1.36)} L{x + 13:g} {up(0.85)} L{x + 17:g} {ground - 6:g} "
        f"L{x + 5:g} {ground - 6:g} L{x:g} {up(0.72)} L{x - 5:g} {ground - 6:g} Z' fill='{SOFT}'/>"
    )
    for top, more, fill in ((HIGH, "", RADIO), (low, DOTS, "#ffffff")):
        z = top - 0.35
        over = A.GROWN + (z - A.GROWN) * (man - wall) / (man - anchor) > A.TALL
        assert over == (more == "")  # over the partition, or through it
        out.append(line(x_(anchor), up(z), x, head, RADIO, 5, more))
        out.append(dot(x_(anchor), up(z), 16, fill, RADIO, 5))
    out.append(dot(x, head, 14, PLAYER, thick=3))
    out.append(text(x_(A.W) - 20, up(HIGH) + 42, "ceiling 5 m: over the partition", 25, "end"))
    out.append(
        text(x_(A.W) - 20, up(low) - 12, f"ceiling {low} m: through it", 25, "end", fill=SOFT)
    )
    return out, ground + 40


def draw():
    out = [text(x_(0), 52, "An arena from above, an example", 36, "start", True)]
    for i, s in enumerate(
        (
            "A hall for some 35 to 40 players with nine UWB",
            "anchors as high as they go, here at 5 m",
        )
    ):
        out.append(text(x_(0), 96 + 36 * i, s, 27, "start", fill=SOFT))
    out += size() + floor() + radio()
    more, y = legend(y_(A.L + 1.9) + 58)
    last, y = section(y + 34)
    head = (
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{WIDE * 0.7:g}' height='{y * 0.7:g}' "
        f"viewBox='0 0 {WIDE} {y:g}'>"
    )
    return "\n".join([head, rect(0, 0, WIDE, y, "#ffffff"), *out, *more, *last, "</svg>"]) + "\n"


if __name__ == "__main__":
    path, svg = os.path.join(ROOT, "arena", "plan.svg"), draw()
    if "--check" in sys.argv:
        same = os.path.exists(path) and open(path, encoding="utf-8").read() == svg
        sys.exit(0 if same else "arena/plan.svg differs from tools/plan.py")
    open(path, "w", encoding="utf-8").write(svg)

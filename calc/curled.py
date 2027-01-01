"""A blast beside somebody who curls up on his knees, his head towards it and his arms under him: how much of a suit of
plates with their sensors sees it.

python3 curled.py
    some seconds, needs numpy

The thing lies on the floor and flashes all round, as in blast.py. A calculation, nothing is measured.
"""

import blast
import numpy as np

AT, STEP = (2, 5, 8, 10, 12), 0.02  # m; m, between the points of a plate


def curled():  # n: how many plates are round a piece; the trunk lies, so it is two round pieces here, the chest below and the back above
    limb = lambda part, a, b, r, many=3: dict(part=part, n=many, p=np.array(a, float), q=np.array(b, float), r=r)
    body = [dict(part="head", n=5, c=np.array([0, 0.55, 0.20]), r3=np.array([0.12, 0.14, 0.135]))]
    body += [limb("trunk", (0, y, 0.30), (0, y + 0.30, 0.30), 0.14, 6) for y in (0.08, -0.22)]
    for s, x in (("R", 1), ("L", -1)):
        body += [
            limb("arm " + s, (x * 0.15, 0.34, 0.24), (x * 0.16, 0.10, 0.10), 0.05),
            limb("arm " + s, (x * 0.16, 0.08, 0.08), (x * 0.08, 0.30, 0.06), 0.04),
            limb("arm " + s, (x * 0.08, 0.31, 0.06), (x * 0.05, 0.40, 0.06), 0.04, 1),
            limb("leg " + s, (x * 0.10, -0.18, 0.22), (x * 0.11, 0.22, 0.12), 0.078),
            limb("leg " + s, (x * 0.11, 0.22, 0.06), (x * 0.11, -0.20, 0.06), 0.055),
            limb("leg " + s, (x * 0.11, -0.22, 0.06), (x * 0.11, -0.42, 0.05), 0.045, 1),
        ]
    return body


def wear(body):  # points all over the plates
    out, k = [], 0
    for o in body:
        if "r3" in o:  # the helmet
            for j in range(3):
                for h in np.arange(0.07, 1.75, 0.135):
                    many = max(1, round(2 * np.pi * np.sin(h) * 0.13 / 3 / STEP))
                    for a in (j + (np.arange(many) + 0.5) / many) * 2 * np.pi / 3:
                        d = np.array([np.sin(h) * np.cos(a), np.sin(h) * np.sin(a), np.cos(h)])
                        n = d / o["r3"]
                        out.append((o["c"] + d * o["r3"], n / np.linalg.norm(n), "head", k))
                k += 1
            continue
        u = o["q"] - o["p"]
        long = np.linalg.norm(u)
        e = np.cross(u, [1.0, 0, 0] if abs(u[0]) < 0.9 * long else [0, 1.0, 0])
        e /= np.linalg.norm(e)
        f = np.cross(u / long, e)
        many, rows = o["n"], max(1, round(long / STEP))
        for j in range(many):
            arc = 2 * np.pi / many if many > 1 else np.pi  # a hand and a boot have it on one side
            steps = max(1, round(arc * o["r"] / STEP))
            turn = (j + 0.25) * 2 * np.pi / many
            mid = np.cos(turn + arc / 2) * e + np.sin(turn + arc / 2) * f
            part = ("back" if mid[2] >= 0 else "chest") if o["part"] == "trunk" else o["part"]
            for a in turn + (np.arange(steps) + 0.5) / steps * arc:
                n = np.cos(a) * e + np.sin(a) * f
                out += [(o["p"] + u * (i + 0.5) / rows + n * o["r"], n, part, k) for i in range(rows)]
            k += 1
    return [np.array(v) for v in zip(*out)]


if __name__ == "__main__":
    body, g = curled(), blast.gains()
    suit = wear(body)
    print(f"{suit[3][-1] + 1} plates")
    for name, strong in blast.MORE.items():
        for where, ways in (
            ("the blast before his head", np.pi / 2 + np.linspace(-0.3, 0.3, 13)),
            ("from any side", np.linspace(0, 2 * np.pi, 48, endpoint=False)),
        ):
            said = []
            for d in AT:
                at = [np.array([d * np.cos(z), d * np.sin(z), 0.05]) for z in ways]
                n = [len(blast.sees(body, *suit, x, g, strong)) for x in at]
                said.append(f"{d} m {100 * np.mean(np.array(n) > 0):.0f} of 100, {np.mean(n):.1f} parts")
            print(f"    {name}, {where}: " + "; ".join(said))

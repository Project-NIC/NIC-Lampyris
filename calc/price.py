"""What the electronics of every thing cost: the parts of its list, no boards, no fitting, no cables, no
case and nothing of the light. At the end the light of one player by itself, whoever shines.

python3 price.py

The lists are those of tools/parts.py. The prices are JLCPCB's for ten things at once, where the part has
its number; the others from the shops named here. They move, so the sums are only rough.
"""

import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import numpy as np  # noqa: E402
import parts  # noqa: E402
import plate  # noqa: E402

USD, EUR = 23.1, 24.5  # CZK, the Czech National Bank at the end of 2026
JLC = {  # USD a piece
    "C114409": 10.096, "C13738": 0.092, "C140573": 0.011, "C144395": 0.05, "C144403": 0.026, "C144404": 0.026,
    "C157991": 0.092, "C17451611": 0.307, "C17695965": 0.386, "C18221950": 8.398, "C189893": 0.335,
    "C19077506": 0.032, "C210317": 0.013, "C2286": 0.008, "C2297": 0.016, "C265111": 0.404, "C266118": 0.248,
    "C2759984": 0.447, "C2843756": 6.147, "C2845123": 1.553, "C284894": 0.435, "C2862740": 0.191,
    "C2864807": 0.301, "C2876593": 2.434, "C2902289": 2.07, "C315567": 0.106, "C3200405": 0.304,
    "C356849": 7.613, "C3662776": 1.87, "C48467": 0.209, "C391037": 0.38, "C392186": 0.484, "C507866": 0.589,
    "C5359161": 1.566, "C5571272": 2.583, "C588744": 0.604, "C68245": 0.38, "C8598": 0.024, "C8678": 0.034,
    "C2900322": 0.6618, "C20917": 0.079, "C48820138": 0.482,  # the infrared LED at a hundred: ten explosives have 330
    "C96028": 0.499, "C22456086": 7.009, "C98733": 0.327, "C99395": 0.30, "C133065": 0.152, "C98734": 0.357, "C99101": 0.229, "C99102": 0.206,
}  # fmt: skip
ELSEWHERE = {  # CZK a piece; a name is compared by its beginning
    "Insight SiP ISP3080-UX": 16.35 * USD,  # Mouser; at JLCPCB it is 52
    "LiFePO4 cell FBTECH IFR18650": 45,  # the cells: PARTS.md
    "LiFePO4 cell FBTECH 26700": 99,
    "LiFePO4 cell EVE C40": 299,
    "TI IWRL6432WMOD": 10.989 * USD,  # TI, by the reel
    "TI IWR6843ISK": 210 * USD,  # Arrow, DigiKey
    "YDLIDAR SDM18": 29.95 * EUR,  # Elektor
    "Feetech STS3250": 75.85 * EUR,  # OpenELAB
    "slip ring": 19.50 * EUR,  # Botland
    # guesses: a magnetic connector of five contacts is some 7 USD a pair elsewhere
    "Promax NF2347-05B": 80,
    "thermistor": 25,
    "switch": 15,
    "magnet": 5,
    "a larger fuse": 40,
    "33 µH": 10,
    "resistor": 0.1,
}
LIGHT = "the head", "sensors", "the barrel", "the light of"  # not decided
SENSOR, SENSORS = 1.232, plate.EYES  # USD, TSDP34156 (C511551) at a hundred; on a suit
GLOW = {240: 47.98 + 3, 120: 26.98 + 3}  # USD a roll of 5 m, the bought strips by their LEDs a metre: 8 mm wide, 940 nm
ROLLS = np.ceil(plate.METRES / 5 - 0.1)
READER = 163 + 137  # CZK, STM32H523CCU6 and ADS8864IDGSR, the reader in the gun
UWB = (16.35 + 0.191 + 0.435 + 0.301 + 0.404) * USD  # the small board of the helmet
LENSES = 90  # CZK, the two lenses of the gun's tube, whoever shines
EYE = 1.028 * USD + 43  # VBPW34FAS (C413453) at ten, LCSC; OPA2365


def cost(rows):
    out = 0
    for name, key, pieces, _ in rows:
        many = 0 if pieces.startswith("0 or") else max([int(n) for n in re.findall(r"\d+", pieces)] or [0])
        if name.startswith(LIGHT) or not many:
            continue
        found = [p for n, p in ELSEWHERE.items() if name.startswith(n)]
        out += many * (found[0] if found else USD * sum(JLC[n] for n in re.findall(r"C\d{4,}", parts.number(key))))
    return out


def small(tester):
    return parts.power("FBTECH IFR18650, 2 Ah", tester=tester) + parts.SUPPLY


if __name__ == "__main__":
    suit = {f: cost(rows) for f, (rows, _) in parts.SUIT.items()}
    for f, crowns in suit.items():
        print(f"{f}: {crowns:.0f} CZK")
    whole = sum(suit.values()) + suit["arm"] + suit["leg"]
    print(f"the whole suit, with two arms and two legs: {whole:.0f}")
    print(f"the smallest, the chest, the back, one arm and the UWB board: {whole - 2 * suit['leg'] - suit['arm'] - suit['helmet'] + UWB:.0f}")
    for name, own, _ in parts.GUNS.values():
        print(f"{name}: {cost(parts.gun(own) + small(False)):.0f}")
    for v in parts.EXPLOSIVES.values():
        print(f"{v[0]}: {cost(parts.explosive(*v) + small(True)):.0f}")
    print(f"flag: {cost(parts.flag() + small(True)):.0f}")
    tower = parts.TOWER + parts.CELLS + parts.power("", fets="4", small=False)[len(parts.CELLS) :] + parts.VOLTS
    print(f"tower: {cost(tower):.0f}")
    sees = SENSORS * SENSOR * USD
    print(f"the light of a player without the plastic of the plates, the gun shines: {sees + LENSES:.0f}")
    for many, roll in GLOW.items():
        print(f"the suit shines with {many} LEDs a metre, a reader in the gun: {sees + roll * USD * ROLLS + LENSES + EYE + READER:.0f}, the strip {roll * USD * ROLLS:.0f}")

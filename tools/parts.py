"""The list of parts of every thing and what its LED blinks, written into its page between marks.

What a thing has and how many pieces is here and nowhere else; JLCPCB's numbers are read from
PARTS.md. The guns' and the explosives' pages get one table of what differs inside each kind. A blink
means the same everywhere, so the codes are here too. The Czech and the Russian pages get the same by cesky.py.

    python3 tools/parts.py           write the lists into the pages
    python3 tools/parts.py --check   exit 1 if a page differs
"""

import os
import re
import sys
import textwrap

import cesky

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST = "<!-- the list: tools/parts.py -->", "<!-- the list ends -->"
CODES = "<!-- the codes: tools/parts.py -->", "<!-- the codes end -->"
OPEN = "not chosen"  # a part whose type is not chosen yet
ANY = "any"  # an ordinary part of which any does (PARTS.md)
NONE = "–"  # it has a type, but no number of JLCPCB's

# A line of a list: what it is, where its number is (a name in PARTS.md, or OPEN, or NONE), the
# pieces, what for. "/" before a page in a link: from the root of Lampyris.


def power(cell, tester=True, guard=True, charger=True, small=True, fets="2"):
    """The common power; the suit has the guard on its belt and the charger in its main unit."""
    rows = []
    if guard:
        rows += [
            (f"LiFePO4 cell {cell}", NONE, "2", "[the supply](/POWER.md#the-cells), in series"),
            ("thermistor 103AT-2", NONE, "2", "on the cells: for the guard, for the charger"),
            ("Amass XT30U-F", "Amass XT30U-F", "1", "on the cells: their current"),
            ("Amass XT30U-M", "Amass XT30U-M", "1", "on the wires soldered into the board"),
            ("JST XHP-4", "JST XHP-4", "1", "on the cells: their thin wires"),
            ("JST XH, 4 contacts", "JST XH, 4 contacts", "1", "its other half, on the board"),
            (
                "Littelfuse 0451005.MRL",
                "Littelfuse 0451005.MRL",
                "1",
                "[the fuse of the cells](/POWER.md#the-cells), 5 A, right at their connector",
            ),
            (
                "BQ40Z50-R2",
                "BQ40Z50-R2",
                "1",
                "[guards the cells](/POWER.md#the-guard-and-the-button)",
            ),
            ("AON7544", "AON7544", fets, "part the cells from the rest"),
            ("switch", ANY, "1", "the button: held for a second, on or off"),
        ]
        if tester:
            rows.append(("green LED KT-0805G", "KT-0805G", "5", "the tester: how full the cells are"))
    if charger:
        rows += [
            ("BQ25798", "BQ25798", "1", "[the charger](/POWER.md#the-charger)"),
            ("Promax NF2347-05B", NONE, "1", "the magnetic connector: charging and USB"),
            ("NIV1161MTWTAG", "NIV1161MTWTAG", "1", "guards the USB data against 12 V"),
            ("SMF12A", "SMF12A", "1", "takes the spikes on the connector's supply"),
        ]
    if small:
        rows.append(("TPS70950", "TPS70950", "1", "5.0 V for the USB, only with the cable on"))
    return rows


SUPPLY = [
    ("TPS62933", "TPS62933", "1", "[4.0 V](/POWER.md#the-converters)"),
    ("TPS7A2033", "TPS7A2033", "1", "3.3 V for the chips"),
]
MOTOR = [
    ("LCM1027A2445F", "LCM1027A2445F", "1", "[the motor](/POWER.md#the-motor)"),
    ("TPS7A2033", "TPS7A2033", "1", "3.3 V for the motor; its pin EN switches it"),
    ("B5819W", "B5819W", "1", "the diode at the motor"),
]
UWB = "Insight SiP ISP3080-UX"
GH = "JST GH, 8 contacts"
GPS = "[GPS, only outdoors](/suit/helmet/README.md#gps-for-playing-outdoors)"
FIRST = (GH, GH, "1", "[the first program](/PROGRAM.md#the-first-program), with 10 kΩ")
THERMO = "[the thermometer](/PRINCIPLE.md#the-thermometer)"
CABLE = (
    "Molex Picoflex, 8 contacts",
    "Molex Picoflex 90327-0308",
    "1",
    "[the cable](/suit/README.md#the-cables) to the main unit",
)

# ------------------------------------------------------------------ the guns


def gun(own):
    return [
        (UWB, UWB, "1", "the processor nRF52833, UWB, the short-range radio, USB"),
        FIRST,
        ("switch", ANY, "1", "the trigger: fires, wakes the gun"),
        *own,
        *MOTOR,
        ("red LED KT-0603R", "KT-0603R", "1", "shows the state"),
        ("TMP1075DGKR", "TMP1075DGKR", "0 or 1", f"{THERMO}, in the head; optional"),
        ("the head", OPEN, "1", "[not decided](/guns/README.md#the-head)"),
    ]


SWITCHES = [
    ("switch", ANY, "1", "the safety"),
    ("switch", ANY, "1", "[the selector](/guns/README.md#the-selector): single shots or automatic"),
]
HALL = "Hall sensor DRV5032ZEDBZR"
BOLT = [
    (HALL, "DRV5032ZEDBZR", "1", "[the bolt](/guns/README.md#the-bolt) is drawn to the end"),
    (HALL, "DRV5032ZEDBZR", "1", "the bolt is home"),
    ("magnet, 6 × 6 mm", NONE, "1", "in the bolt"),
]
NOT_GUN = (
    "white LEDs, the beeper, the tester's LEDs; no light sensor either, the wrist "
    "tells the gun how light it is"
)
# folder: the name, what it has beside the trigger, what it has not
GUNS = {
    "pistol": ("pistol", SWITCHES, f"Hall sensors, {NOT_GUN}"),
    "shotgun": ("shotgun", SWITCHES, f"Hall sensors, {NOT_GUN}"),
    "assault-rifle": ("assault rifle", SWITCHES, f"Hall sensors, {NOT_GUN}"),
    "sniper-rifle": ("sniper rifle", BOLT, f"a safety, a selector, {NOT_GUN}"),
}

# ------------------------------------------------------------------ the explosives

FLASH = "[the white flash](/explosives/README.md#the-white-flash)"
# folder: its name; what each Hall sensor has before it; the switches, how many and what for; the
# flash with the light sensor
EXPLOSIVES = {
    "grenade": ("grenade", ["the pin"], (1, "the lever: let go, it starts the time"), True),
    "pressure-mine": (
        "pressure mine",
        ["the pin", "the second pin"],
        (4, "the foot; in parallel, on one wire"),
        True,
    ),
    "tripwire-mine": ("tripwire mine", ["the pin", "the cord"], None, True),
    "remote-charge": ("remote charge", ["the pin"], None, True),
    "transmitter": ("hand transmitter", [], (1, "the firing button: wakes it, fires"), False),
}
GLOW = "its glow, through a plastic of the team's colour"


def flash(what, down="the flash", of="the flash"):
    return [
        ("white LED 2835, 5000 K", "HL-AM-2835H421W-S1-08-HR3, 5000 K", "32", what),
        ("resistor 10 Ω", NONE, "32", "one at every white LED"),
        ("AL8843SP-13", "AL8843SP-13", "1", f"holds the current of {of}"),
        ("SS34", "SS34", "1", "the diode of AL8843"),
        ("33 µH, 0.05 Ω, 10 µF", NONE, "1 of each", "the coil, resistor and capacitor of AL8843"),
        (
            "LTR-329ALS-01",
            "LTR-329ALS-01",
            "1",
            f"the light round about: turns {down} down in the dark",
        ),
    ]


BLAST = [  # the infrared light that hits, the same whoever shines in the game
    ("infrared LED SFH 4240-Z", "ams OSRAM SFH 4240-Z", "33", "[the blast](/explosives/README.md#whom-it-hits): it hits the suits"),
    ("resistor of some 1 Ω", NONE, "11", "one at every row of three infrared LEDs"),
    ("TPS62933", "TPS62933", "1", "the voltage of the infrared LEDs"),
    ("MCP4017", "MCP4017", "1", "sets that voltage: how strongly they shine"),
    ("AO3400A", "AO3400A", "1", "blinks them the code"),
    ("UCC27517DBVR", "UCC27517DBVR", "1", "drives that transistor, with 1 µF; holds it off until the program runs"),
]


def explosive(name, halls, wire, light):
    rows = [(UWB, UWB, "1", "the processor nRF52833, UWB, the short-range radio, USB"), FIRST]
    rows += [(HALL, "DRV5032ZEDBZR", "1", what) for what in halls]
    if halls:
        rows.append(("resistor 1 MΩ", NONE, str(len(halls)), "holds the Hall sensor's output up"))
        rows.append(("magnet, 6 × 6 mm", NONE, str(len(halls)), "before the Hall sensor: in the pin, at the cord"))
    if wire:
        rows.append(("switch", ANY, str(wire[0]), wire[1]))
        rows.append(("JST GH, 2 contacts", "JST GH, 2 contacts", "1", "the wires to the switches"))
    if light:
        rows += BLAST + flash(FLASH, "the flash and the red LED")
    rows += [
        ("red LED KT-0603R", "KT-0603R", "1", "shows the state"),
        (
            "FUET-1230",
            "FUET-1230",
            "1",
            "[the beeper](/explosives/README.md#the-beeper), with two resistors",
        ),
        *MOTOR,
    ]
    if name == "remote charge":
        rows.append(("a magnet at its back", OPEN, "1", "holds it on metal"))
    if light:
        rows.append(("TMP1075DGKR", "TMP1075DGKR", "0 or 1", f"{THERMO}; optional"))
    return rows


def flag():  # the explosives' board without the infrared light
    rows = explosive("flag", ["it stands at home"], None, False)
    rows[4] = (*rows[4][:3], "in the stand, before the Hall sensor")
    at = next(i for i, row in enumerate(rows) if row[0].startswith("red LED"))
    return rows[:at] + flash(GLOW, "the glow and the red LED", "the glow") + rows[at:]


def not_explosive(name, halls, wire, light):
    out = []
    if not halls:
        out.append("both Hall sensors")
    elif len(halls) == 1:
        out.append("the second Hall sensor")
    if not wire:
        out.append("a switch and its connector")
    if not light:
        out.append("the infrared LEDs and the white ones with what feeds them, the light sensor, the thermometer")
    return ", ".join(out) or "nothing, this one uses the whole board"


# ------------------------------------------------------------------ the tower and the suit

LOST = "not found there"  # it has a type, but JLCPCB does not list it
TOWER = [
    ("TI IWRL6432WMOD", LOST, "3", "[in the base, all round](/tower/README.md#how-it-finds-a-player)"),
    ("TI IWR6843ISK", NONE, "1", "on the head: tracks the player to 15 m"),
    (
        "Samtec QTH-030-01-L-D-A",
        "Samtec QTH-030-01-L-D-A",
        "1",
        "on the head's board: [IWR6843ISK plugs into it](/tower/README.md#how-the-radar-of-the-head-is-joined)",
    ),
    (
        "YDLIDAR SDM18",
        NONE,
        "1",
        "on the side of the head: [the map of the partitions](/tower/README.md#the-map-of-the-partitions)",
    ),
    ("Feetech STS3250, 1 : 345", NONE, "2", "[the turning and the tilt](/tower/README.md#the-servos)"),
    (
        "slip ring, capsule of 22 mm, 12 circuits of 2 A",
        NONE,
        "1",
        "[battery and RS-485](/tower/README.md#the-slip-ring) into the turning part; such as Adafruit 1196",
    ),
    ("Amass XT30U-F", "Amass XT30U-F", "2", "before the ring and behind it: the battery's current"),
    ("Amass XT30U-M", "Amass XT30U-M", "2", "the other halves"),
    ("JST XH, 4 contacts", "JST XH, 4 contacts", "2", "RS-485, before the ring and behind it, on the boards"),
    ("JST XHP-4", "JST XHP-4", "2", "the other halves, on the ring's wires"),
    ("TPS259461L", "TPS259461L", "3", "the fuses of [the two servos](/tower/README.md#when-a-servo-jams) and, before the ring, of [the head](/tower/README.md#the-slip-ring)"),
    ("2.2 µH, 20 µF", NONE, "3 of each", "[the filters](/tower/README.md#the-slip-ring): before the ring, behind it and before the base's converters"),
    ("polymer capacitor 470 µF, 16 V", OPEN, "2", "to the filter behind the ring"),
    ("STM32H743VIT6", "STM32H743VIT6", "2", "the base's processor and the head's"),
    ("crystal 16 MHz", "crystal 16 MHz", "2", "their clocks, each with two capacitors of 10 pF"),
    ("THVD1424", "THVD1424", "2", "RS-485 in full duplex, one each side of the ring"),
    (UWB, UWB, "1", "on the head: UWB, the time, the results and the settings"),
    (GH, GH, "3", "one a processor: " + FIRST[3]),
    (
        "the barrel",
        OPEN,
        "1",
        "[one path, the game's](/tower/README.md#the-barrel): an infrared LED behind a lens, or the whole head of a gun that "
        "reads",
    ),
    ("sensors TSDP34156", "Vishay TSDP34156", "16", "[the target ring](/tower/README.md#the-target-ring), two in each of its eight plates"),
    (
        "the light of the target ring",
        OPEN,
        "0 or 1",
        "only if the suit shines: some 1.6 m of the [suit's strip](/suit/README.md#the-armour) and what feeds it",
    ),
    ("TMP1075DGKR", "TMP1075DGKR", "0 or 1", f"{THERMO}, on the head beside the diode; optional"),
    ("red LED KT-0603R", "KT-0603R", "1", "on the base: [its state](/tower/README.md#what-the-led-says)"),
    (
        "white LED 2835, 5000 K",
        "HL-AM-2835H421W-S1-08-HR3, 5000 K",
        "1",
        "on top of the head: [the beacon](/tower/README.md#the-beacon), with a resistor",
    ),
    (
        "LTR-329ALS-01",
        "LTR-329ALS-01",
        "1",
        "on the base: the light round about, turns the red LED down in the dark",
    ),
]
CELLS = [
    ("LiFePO4 cell EVE C40, 20 Ah", NONE, "3", "[the battery](/tower/README.md#the-battery), in series"),
    ("thermistor 103AT-2", NONE, "2", "on the cells: for the guard, for the charger"),
    ("Amass XT60-F", "Amass XT60-F", "1", "on the cells: their current"),
    ("Amass XT60-M", "Amass XT60-M", "1", "on the wires soldered into the base's board"),
    ("JST XHP-5", "JST XHP-5", "1", "on the cells: their thin wires"),
    ("JST XH, 5 contacts", "JST XH, 5 contacts", "1", "its other half, on the board"),
    (
        "a larger fuse",
        OPEN,
        "1",
        "[the fuse of the cells](/tower/README.md#the-battery), right at their connector",
    ),
]
VOLTS = [
    ("TPS62933", "TPS62933", "3", "[3.3 V in the base](/tower/README.md#the-supplies), one a radar"),
    ("TPS62933", "TPS62933", "2", "3.3 V for the processors, one each, with what is small and THVD1424"),
    ("TPS62933", "TPS62933", "1", "5 V on the head, for IWR6843ISK"),
    ("TPS62933", "TPS62933", "1", "4.0 V on the head"),
    ("TPS7A2033", "TPS7A2033", "2", "3.3 V from the 4.0 V: ISP3080-UX and the lidar, one each"),
]
OWN = "[its own supply](/POWER.md#the-converters) from the battery's voltage: 4.0 V"
LINK = (*CABLE[:3], "[the link](/suit/README.md#the-cables) to the main unit")
BOTH = (GH, GH, "2", "one for each of its two processors: " + FIRST[3])


def part(eyes, motor=True, radio=(), first=FIRST, beat="hears [the PPS](/suit/main-unit/README.md#the-links)"):
    """The board of a part of the body, the same on all seven: what is fitted on it, and what is not here."""
    rows = [
        ("STM32H523RET6", "STM32H523RET6", "1", "[reads the sensors of this part or makes it shine](/suit/README.md#the-board-of-a-part)"),
        first,
        ("crystal 16 MHz", "crystal 16 MHz", "1", "its clock, with two capacitors of 10 pF"),
        *radio,
        ("THVD1424", "THVD1424", "1", beat),
        ("TPS62933", "TPS62933", "1", OWN),
        ("2.2 µH, 20 µF", NONE, "1 of each", "[the filter](/suit/README.md#the-board-of-a-part) at the input of the board"),
        ("polymer capacitor 470 µF, 10 V", OPEN, "0 or 2", "to that filter, only if the suit shines"),
        SUPPLY[1],
        *(MOTOR if motor else ()),
        ("sensors TSDP34156", "Vishay TSDP34156", str(eyes), "[in the plates](/suit/README.md#the-armour) of this part; 32 at the most"),
        ("the light of this part", OPEN, "0 or 1", "[only if the suit shines](/suit/README.md#the-board-of-a-part): the strips on the plates and what feeds them"),
        LINK,
    ]
    return rows


SUIT = {
    "helmet": (
        part(
            18,
            radio=[
                (UWB, UWB, "1", "UWB and a processor nRF52833, both antennas inside, on a small board of its own"),
                ("TPS7A2033", "TPS7A2033", "1", "3.3 V for that board"),
                (
                    "LTR-329ALS-01",
                    "LTR-329ALS-01",
                    "1",
                    "on that board: the [light round about](/suit/helmet/README.md#the-light-sensor)",
                ),
                ("TMP1075DGKR", "TMP1075DGKR", "1", f"on that board: {THERMO} of the suit, beside the light sensor"),
                ("u-blox DAN-F10N", NONE, "0 or 1", f"{GPS}, on a board of its own, 70 × 70 mm"),
                ("JST GH, 6 contacts", "JST GH, 6 contacts", "1 or 2", "the wires between that board and the one with UWB"),
            ],
            first=BOTH,
            beat="gives [the PPS](/suit/main-unit/README.md#the-links) to the whole suit",
        ),
        "cells, a button, a magnetic connector",
    ),
    "chest": (part(18, motor=False), "a radio, a motor, cells, a button, a thermometer, a magnetic connector"),
    "back": (
        [*part(18, motor=False), ("the motor", OPEN, "0 or 1", "[not decided](/POWER.md#the-motor)")],
        "a radio, cells, a button, a thermometer, a magnetic connector; the main unit "
        "is another board",
    ),
    "arm": (
        part(
            27,
            radio=[
                (
                    "Ebyte E73-2G4M08S1C",
                    "Ebyte E73-2G4M08S1C",
                    "1",
                    "the wrist: the short-range radio and the processor nRF52840",
                ),
                ("red LED KT-0603R", "KT-0603R", "1", "blinks with that of the gun that asks whose hand it is, with a resistor"),
            ],
            first=BOTH,
        ),
        "UWB, cells, a button, a thermometer, a magnetic connector",
    ),
    "leg": (part(27), "a radio, cells, a button, a thermometer, a magnetic connector"),
    "main-unit": (
        [
            ("STM32H563VGT6", "STM32H563VGT6", "1", "the processor of the whole suit"),
            FIRST,
            ("crystal 16 MHz", "crystal 16 MHz", "1", "its clock, with two capacitors of 10 pF"),
            ("THVD1424", "THVD1424", "1", "hears [the PPS](/suit/main-unit/README.md#the-links)"),
            (
                "TPS25961",
                "TPS25961",
                "7",
                "the [fuses](/suit/main-unit/README.md#the-fuses), one for every link",
            ),
            *power("", guard=False, small=False),
            *SUPPLY,
            (
                "Molex Picoflex, 8 contacts",
                "Molex Picoflex 90327-0308",
                "7",
                "the links: the head, the chest, the back, two arms, two legs",
            ),
            ("Molex Picoflex, 10 contacts", "Molex Picoflex 90327-0310", "1", "the belt"),
        ],
        "a radio, a motor, sensors, cells, a button; the cells and their guard are on the belt",
    ),
    "belt": (
        [
            *power("FBTECH 26700, 5 Ah", charger=False, small=False),
            (
                "Molex Picoflex, 10 contacts",
                "Molex Picoflex 90327-0310",
                "1",
                "[the cable](/suit/README.md#the-cables) up to the main unit",
            ),
        ],
        "a processor, a charger, a converter, a magnetic connector; all that is in the main unit",
    ),
}

# ------------------------------------------------------------------ writing


def numbers():
    """The first cell of every row of PARTS.md, and JLCPCB's numbers beside it."""
    out = {}
    for line in open(os.path.join(ROOT, "PARTS.md"), encoding="utf-8"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cells) == 4 and re.match(r"C\d", cells[1]):
            out[cells[0]] = cells[1]
    return out


# ------------------------------------------------------------------ what the LEDs say

TESTER = (
    "the tester's LEDs, after a short press of the button",
    "the more of them are lit, the fuller the cells; then they go dark again",
)


def codes(three, seeks, one, armed, dark, tester=True, more=()):
    """What the red LED says. `seeks`: it looks for a wrist, `one`: what one blink means; None: this
    thing does not use it."""
    rows = [("three blinks", three), ("then five quick ones", "its cells run low")]
    if seeks:
        rows.append(("a blink every two seconds", seeks))
    if one:
        rows.append(("one blink", one))
    rows += [
        *more,
        *([("two short weak ones every 5 seconds", f"it is armed{armed}")] if armed is not None else []),
        ("a second lit, a second dark", "it charges"),
        ("lit all the time", "it is on the cable and full"),
        ("dark", dark),
    ]
    return table(rows + [TESTER] if tester else rows)


def table(rows):
    return "\n".join(["| LED | what it says |", "|---|---|"] + [f"| {a} | {b} |" for a, b in rows])


def blinks():
    """Every page of a thing with an LED, and its codes."""
    seeks = "it is awake and there is no wrist by it"
    for f in GUNS:
        one, armed, dark = None, ": the safety is off and it may fire", "it is on safe"
        if f == "sniper-rifle":
            one, armed, dark = "the bolt has loaded it", ": it is loaded", "it is not loaded"
        dark += ", may not fire, sleeps or is off"
        more = (
            ("it blinks together with a wrist", "it asks whether this hand is its"),
            ("a long blink, the wrist too", "it is nobody's again"),
        )
        yield f"guns/{f}/README.md", codes("it is awake, or has its hand", seeks, one, armed, dark, False, more)
    page = "suit/arm/README.md"
    rows = [
        ("it blinks together with a gun", "the gun asks whether this hand is its; the trigger again says yes"),
        ("three blinks, the gun too", "the gun is his"),
        ("a long blink, the gun too", "the gun is nobody's again"),
        ("dark", "nothing is being asked"),
    ]
    yield page, table(rows)
    for f in EXPLOSIVES:
        three, seek = "it is on and has its number", "it is on and the ceiling has not taken it in yet"
        one, armed = "the pin pulled: it is armed; the pin put back: it is safe", ""
        if f == "transmitter":
            three, seek = "it is awake and has its number", "it is awake and does not hear the ceiling"
            one, armed = "an anchor has taken the order", ": it may set off its charges"
        rows = codes(three, seek, one, armed, "it sleeps or is off")
        yield f"explosives/{f}/README.md", rows
    seek = "it is on and the ceiling has not taken it in yet"
    yield "flag/README.md", codes("it is on and has its number", seek, None, None, "nothing of these, or it is off")
    yield "suit/belt/README.md", table([TESTER])
    page = "tower/README.md"
    armed = ": it shoots at whoever it has [in its sight](/tower/README.md#when-it-shoots)"
    lost = [("quick ones without end, three a second", "its [head is switched off](/tower/README.md#the-slip-ring) for a fault")]
    rows = codes("it is on", None, None, armed, "it is not armed and does not shoot, has been shot down, or is off", more=lost)
    yield page, links(rows, page)


NUMBERS = numbers()


def number(key):
    if key in (OPEN, ANY, NONE, LOST):
        return key
    found = [n for name, n in NUMBERS.items() if name.startswith(key)]
    if len(found) != 1:
        sys.exit(f"{key}: {len(found)} rows in PARTS.md")
    return found[0]


def links(s, page):
    """A link from the root of Lampyris made one from the page's own folder."""
    here = os.path.dirname(page)

    def one(m):
        path, _, mark = m[1].partition("#")
        to = "" if path == page else os.path.relpath(path, here)
        return f"]({to}{'#' + mark if mark else ''})"

    return re.sub(r"\]\(/([^)]+)\)", one, s)


def full(page, rows, without):
    out = ["| part | JLCPCB | pieces | what for |", "|---|---|---|---|"]
    out += [f"| {n} | {number(k)} | {p} | {links(w, page)} |" for n, k, p, w in rows]
    return "\n".join(out + ["", *textwrap.wrap(f"**Not here:** {without}.", 100)])


def matrix(page, folders, lists):
    """What differs inside a kind: a row for every part with its purpose, a column for every thing."""
    rows = []
    for one in lists:
        at = len(rows)
        for n, _, _, w in reversed(one):  # a row that is new goes before the one after it
            if (n, w) not in rows:
                rows.insert(at, (n, w))
            at = rows.index((n, w))
    out = [
        "| part | what for | " + " | ".join(f"[{t}]({f}/README.md)" for f, t in folders) + " |",
        "|---|---|" + "---|" * len(folders),
    ]
    for n, w in rows:
        cells = []
        for one in lists:
            cells.append(next((p for a, _, p, b in one if (a, b) == (n, w)), "–"))
        out.append(f"| {n} | {links(w, page)} | " + " | ".join(cells) + " |")
    out.append(
        "| the [common power](../POWER.md#the-parts-of-the-circuit) | cells, guard, charger, supplies | "
        + " | ".join("1" for _ in folders)
        + " |"
    )
    return "\n".join(out)


def pages():
    small = power("FBTECH IFR18650, 2 Ah", tester=False) + SUPPLY
    for f, (_, own, without) in GUNS.items():
        page = f"guns/{f}/README.md"
        yield page, full(page, gun(own) + small, without)
    yield (
        "guns/README.md",
        matrix(
            "guns/README.md",
            [(f, v[0]) for f, v in GUNS.items()],
            [gun(v[1]) for v in GUNS.values()],
        ),
    )
    small = power("FBTECH IFR18650, 2 Ah") + SUPPLY
    for f, v in EXPLOSIVES.items():
        page = f"explosives/{f}/README.md"
        yield page, full(page, explosive(*v) + small, not_explosive(*v))
    yield (
        "explosives/README.md",
        matrix(
            "explosives/README.md",
            [(f, v[0]) for f, v in EXPLOSIVES.items()],
            [explosive(*v) for v in EXPLOSIVES.values()],
        ),
    )
    page = "flag/README.md"
    yield page, full(page, flag() + small, "the infrared LEDs with what feeds them, the second Hall sensor, a switch, the thermometer")
    page = "tower/README.md"
    yield page, full(
        page,
        TOWER + CELLS + power("", fets="4", small=False)[len(CELLS) :] + VOLTS,  # CELLS in place of the first
        "a trigger, a safety, Hall sensors, the beeper, the motor of the recoil, a camera",
    )
    for f, (rows, without) in SUIT.items():
        page = f"suit/{f}/README.md"
        yield page, full(page, rows, without)


if __name__ == "__main__":
    bad = False
    todo = [(page, body, LIST) for page, body in pages()]
    todo += [(page, body, CODES) for page, body in blinks()]
    todo += [
        (cesky.other(page, tongue), cesky.local(cesky.table(body, tongue), page, tongue), marks)
        for tongue in cesky.TONGUES
        for page, body, marks in todo
    ]
    if cesky.missing:
        sys.exit("cesky.py or russky.py has no word for:\n" + "\n".join(dict.fromkeys(cesky.missing)))
    for page, body, (BEGIN, END) in todo:
        path = os.path.join(ROOT, page)
        old = open(path, encoding="utf-8").read()
        if old.count(BEGIN) != 1 or old.count(END) != 1:
            print(f"{page}: {BEGIN} is missing, or its end")
            bad = True
            continue
        head, rest = old.split(BEGIN)
        new = f"{head}{BEGIN}\n\n{body}\n\n{END}{rest.split(END)[1]}"
        if new == old:
            continue
        if "--check" in sys.argv:
            print(f"{page} differs from tools/parts.py")
            bad = True
        else:
            open(path, "w", encoding="utf-8").write(new)
    sys.exit(1 if bad else 0)

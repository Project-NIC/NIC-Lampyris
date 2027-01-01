"""The registers of the whole game, one table for every thing, written into REGISTERS.md and, in Czech,
REGISTERS.cs.md; and REGISTERS.ru.md; the Czech cells are in cesky.py, the Russian in russky.py.

What can be read and set is here and nowhere else. One number means one thing everywhere; a thing
that has not the function leaves the place empty.

    python3 tools/registers.py           write both pages
    python3 tools/registers.py --check   exit 1 if one of them differs
"""

import os
import sys

import cesky

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, "REGISTERS.md")
THINGS = ["suit", "guns", "explosives", "hand transmitter", "flag", "tower"]
HAS = "sgehft"  # a letter for each of them
OPEN = "not decided"

# A line: the number, the name, bytes, R, W or RW, who has it (the letters of HAS), what it says,
# as delivered.
SAFE = "/explosives/README.md#who-makes-it-safe"
MOVED = "/explosives/README.md#when-somebody-moves-it"
OFF = "/POWER.md#how-long-until-it-switches-itself-off"
WHO = (
    "4 bytes: whom it lets, added up, 1 a player, 2 a team, 4 a role, 8 anybody; then which player, which team "
    "and which role"
)
GROUPS = [
    (
        0x00,
        "What it is",
        [
            (1, "code", 4, "R", HAS, "the piece's own, no other has it", "from its making"),
            (2, "kind", 2, "R", HAS, "what product it is: a suit, a pistol, a mine, a flag, a tower", "from its making"),
            (
                3,
                "number",
                1,
                "RW",
                HAS,
                "1 to 97: [its window in the light and its place over UWB](/RADIO.md#the-cycle), the people first, the "
                "devices behind them; a gun has that of its player, a hand transmitter that of its charge; 0 it has "
                "none yet",
                "0",
            ),
            (4, "hand", 1, "R", "g", "in which hand of its player the gun is: 0 none, 1 the left, 2 the right", "0"),
            (5, "system", 1, "RW", HAS, "0 the gun shines, 1 the suit shines", OPEN),
            (
                6,
                "people",
                1,
                "RW",
                HAS,
                "how many of the numbers are the people's, [the border](/RADIO.md#the-cycle) to the devices",
                "56",
            ),
            (7, "key", 16, "W", HAS, "[that of the match](/RADIO.md#the-lock)", "none"),
            (
                8,
                "bands",
                4,
                "RW",
                "sg",
                "[the four of the wrists](/RADIO.md#the-short-range-radio), in MHz over 2400; [outdoors](/RADIO.md#outdoors-without-uwb) 28, 40, 52, 78",
                "2, 26, 50, 78",
            ),
            (9, "channel", 1, "RW", HAS, "[of UWB](/RADIO.md#the-channel): 5 or 9; [outdoors](/RADIO.md#outdoors-without-uwb) the band of 2.4 GHz, 66, in MHz over 2400", "5"),
            (
                10,
                "turn",
                2,
                "RW",
                "e",
                "the charges: [which one in turn](/RADIO.md#the-cycle) it is in its set, and how many of them there are",
                "1 of 1",
            ),
        ],
    ),
    (
        0x01,
        "The power",
        [
            (1, "cells", 1, "R", HAS, "how full they are, in hundredths", "–"),
            (
                2,
                "off by itself",
                1,
                "RW",
                HAS,
                f"after how many hours [it goes off]({OFF}); 0 at once, 255 never",
                "explosives, the hand transmitter and the flag 12, guns 255, the suit and the tower not decided",
            ),
            (
                3,
                "off without a number",
                1,
                "RW",
                "ehf",
                f"after how many minutes [it goes off]({OFF}) when the ceiling has not taken it in",
                "5",
            ),
            (
                4,
                "asleep",
                1,
                "RW",
                "gh",
                "after how many minutes [it falls asleep](/POWER.md#asleep-and-awake): a gun without a wrist, a hand "
                "transmitter without a press",
                "5",
            ),
            (
                5,
                "head's current",
                1,
                "RW",
                "t",
                "above how many tenths of an ampere the base [switches the head off](/tower/README.md#the-slip-ring), 55 at the most; "
                "the fuse holds 6 A by itself",
                "55",
            ),
        ],
    ),
    (
        0x02,
        "What it shows",
        [
            (
                1,
                "armed blink",
                1,
                "RW",
                "geht",
                "how many seconds between [the red LED's](/explosives/README.md#how-it-is-armed) "
                "blinks when it is armed; 0 dark",
                "5",
            ),
            (
                2,
                "beacon",
                1,
                "RW",
                "t",
                "how many seconds between the blinks of [the white LED](/tower/README.md#the-beacon) "
                "on its head; 0 off",
                "0",
            ),
            (3, "motor", "–", "RW", "sgehf", "when [it shakes](/POWER.md#the-motor)", OPEN),
            (4, "beeper", "–", "RW", "ehf", "when [it beeps](/explosives/README.md#the-beeper)", OPEN),
            (5, "glow", 1, "RW", "f", "how strongly [the flag shines](/flag/README.md), in hundredths; 0 dark", "from a trial"),
        ],
    ),
    (
        0x03,
        "The shooting",
        [
            (
                1,
                "armed",
                1,
                "R, in the tower RW",
                "geht",
                "0 it does nothing, 1 it is armed, 2 it has gone off; the tower is armed from afar and shoots at whoever "
                "it has [in its sight](/tower/README.md#when-it-shoots), the others by hand",
                "0",
            ),
            (
                2,
                "burst",
                1,
                "RW",
                "g",
                "how many shots [a burst](/guns/README.md#the-selector) has at the most, 0 as long as the trigger is held; "
                "not in the sniper rifle",
                "0",
            ),
            (3, "burst pace", 1, "RW", "g", "how many shots a second in it: 8, two codes each, or 16, one code each", "8"),
            (4, "wait", 1, "RW", "t", "how many tenths of a second between two shots", OPEN),
            (5, "reach", 1, "RW", "t", "how many metres far it shoots, 14 at the most", "14"),
            (
                6,
                "bolt",
                1,
                "RW",
                "g",
                "the sniper rifle: how many tenths of a second [its bolt](/guns/README.md#the-bolt) is held "
                "at the end",
                "5",
            ),
            (7, "light", 1, "RW", "sget", "how strongly it shines, in hundredths, if it shines", "from a trial"),
            (8, "without its wrist", 1, "RW", "g", "how many seconds [it shoots on](/RADIO.md#the-short-range-radio) when it does not hear it", OPEN),
            (9, "who takes it", 4, "RW", "g", f"[whose hand may have it](/RADIO.md#pairing-and-unlocking), {WHO}", "anybody"),
            (10, "shots", 2, "R", "gt", "how many it has fired since the match began", "0"),
            (
                11,
                "codes of a shot",
                1,
                "RW",
                "sgt",
                "how many of [the two codes of a shot](/PRINCIPLE.md#the-code-in-the-light) have to come for a hit: 2 both, 1 one "
                "of them is enough",
                "2",
            ),
        ],
    ),
    (
        0x04,
        "The blast",
        [
            (
                1,
                "delay",
                1,
                "RW",
                "e",
                "after how many tenths of a second it goes off: the grenade since its lever is let go, the pressure "
                "mine since [the foot leaves it](/explosives/pressure-mine/README.md); 0 at once",
                "the mine 20, the grenade not decided",
            ),
            (
                2,
                "tilt",
                1,
                "RW",
                "e",
                f"the mines, the charge: by how many degrees [it may be tilted]({MOVED}); 0 it does "
                "not watch",
                "from a trial",
            ),
            (
                3,
                "lying still",
                1,
                "RW",
                "e",
                "the mines, the charge: how many seconds it has to lie still before it watches",
                "from a trial",
            ),
            (
                4,
                "who makes it safe",
                4,
                "RW",
                "e",
                f"the mines, the charge: [whose hand]({SAFE}), as in who arms it; where no player and no team is given, "
                "those of whoever armed it",
                "who armed it, and a pyrotechnician",
            ),
            (
                5,
                "a stranger's pin",
                1,
                "RW",
                "e",
                "the mines, the charge: 0 nothing, 1 it goes off",
                "1",
            ),
            (6, "who arms it", 4, "RW", "e", f"[whose hand](/explosives/README.md#how-it-is-armed), {WHO}", "anybody"),
            (7, "armed by", 1, "R", "e", "the number of the player at whose hand it was armed", "0"),
            (8, "go off", 4, "W", "e", "the charge: in which cycle; all the charges of a set at once", "–"),
            (9, "pressed", 1, "R", "h", "1 its firing button is pressed: set off the charges of my set", "0"),
        ],
    ),
    (
        0x05,
        "The finding and the turning",
        [
            (
                1,
                "turning speed",
                1,
                "RW",
                "t",
                "how fast it turns and tilts, in hundredths of what the servos can",
                "from a trial",
            ),
            (
                2,
                "reaction",
                1,
                "RW",
                "t",
                "how many tenths of a second from finding a player until it begins to turn; 0 at once",
                "from a trial",
            ),
            (
                3,
                "cleverness",
                1,
                "RW",
                "t",
                "[how the tower thinks](/tower/README.md#how-clever-it-is): 0 aims at where the player "
                "is, 1 at where he will be, 2 also waits for him behind a partition",
                OPEN,
            ),
            (
                4,
                "look round",
                1,
                "RW",
                "t",
                "1 written: it makes [the map of the partitions]"
                "(/tower/README.md#the-map-of-the-partitions); read: 0 it has none, 1 it is making it, "
                "2 it has it",
                "0 after every switching on",
            ),
            (
                5,
                "guarded direction",
                2,
                "RW",
                "t",
                "the middle of what it guards, 0 to 359 degrees from the mark on its base",
                "0",
            ),
            (
                6,
                "guarded width",
                2,
                "RW",
                "t",
                "how wide it guards, in degrees; 360 all round",
                "360",
            ),
            (
                7,
                "servo fault",
                1,
                "RW",
                "t",
                "[a servo that jams](/tower/README.md#when-a-servo-jams) is switched off: 0 none, 1 the "
                "turning, 2 the tilt, 3 both; the tower reports it by itself and is no more armed; 0 "
                "written switches the servos on",
                "0",
            ),
            (
                8,
                "servo hard",
                1,
                "R",
                "t",
                "a servo that [takes more current or turns more slowly](/tower/README.md#when-a-servo-jams) than it "
                "should but still runs: 0 none, 1 the turning, 2 the tilt, 3 both; the tower reports it by itself",
                "0",
            ),
            (
                9,
                "zero",
                1,
                "RW",
                "t",
                "1 written: where [the servos](/tower/README.md#the-servos) stand now is their zero, and they keep it",
                "0",
            ),
            (
                10,
                "servo current",
                1,
                "RW",
                "t",
                "above how many tenths of an ampere [a servo](/tower/README.md#when-a-servo-jams) is switched off, 22 at the most; the "
                "start of a servo is not counted",
                "22",
            ),
            (
                11,
                "head fault",
                1,
                "RW",
                "t",
                "1 [the head has been switched off](/tower/README.md#the-slip-ring) for its current and runs again; the tower reports it "
                "by itself and is no more armed; 0 written clears it",
                "0",
            ),
        ],
    ),
    (
        0x06,
        "The player",
        [
            (1, "role", 1, "RW", "s", "1 to 16; what it means, knows [the server](/arena/server/README.md) alone", "1"),
            (2, "team", 1, "RW", "s", "which one, 0 none", "0"),
            (
                3,
                "forbidden",
                1,
                "RW",
                "s",
                "added up: 1 the gun of the left hand, 2 of the right, 4 the left arm with its wrist, 8 the right one, "
                "16 the whole suit",
                "0",
            ),
            (4, "in his hands", 8, "R", "s", "the codes of the guns in the left and in the right hand, 0 none", "0"),
        ],
    ),
    (
        0x07,
        "What it feels",
        [
            (1, "light round about", 2, "R", "seft", "by LTR-329ALS-01; the suit tells it to its guns", "–"),
            (
                2,
                "warmth",
                1,
                "R",
                "sget",
                "in degrees, where [the thermometer](/PRINCIPLE.md#the-thermometer) is fitted",
                "–",
            ),
            (3, "moved", 1, "R", "ef", "1 somebody has moved it", "0"),
            (
                4,
                "place by GPS",
                12,
                "R",
                "s",
                "[outdoors](/suit/helmet/README.md#gps-for-playing-outdoors): the latitude and the longitude, 4 bytes "
                "each, in ten-millionths of a degree; the height, 2, in tenths of a metre; how far off it may be, 1, in "
                "tenths of a metre; the last byte of the cycle",
                "no data",
            ),
        ],
    ),
    (
        0x08,
        "The match",
        [
            (
                1,
                "match",
                5,
                "RW",
                HAS,
                "1 it begins, 0 it ends; then the number of the cycle from which that holds",
                "0",
            ),
            (
                2,
                "hit",
                4,
                "R",
                "sgt",
                "who shone, or who was hit if the suit shines; which parts of the body, a bit each; the part that got "
                "the most, 3 bits, and how strong the light was, 5; the last byte of the cycle",
                "–",
            ),
            (
                3,
                "hits of all",
                "4 to 32",
                "W",
                "sgt",
                "[the list](/RADIO.md#what-the-anchors-say) that the ceiling says: who, whom, which parts, the last byte "
                "of the cycle, four bytes each",
                "–",
            ),
            (4, "cycle", 29, "W", HAS, "[what every cycle begins with](/RADIO.md#what-the-anchors-say)", "–"),
        ],
    ),
    (
        0x09,
        "The flag",
        [
            (1, "carried by", 1, "R", "f", "the number of the player whose wrist is the nearest, 0 nobody", "0"),
            (2, "at home", 1, "R", "f", "1 it stands in its stand", "–"),
            (3, "whose", 1, "RW", "f", "whose flag it is, the number of the team", "0"),
        ],
    ),
]

HEAD = """<div align="center">

# {title}

**{under}**

↑ [{up}](README.md)

</div>

---
"""
WHOLE = """<!-- written by tools/registers.py -->

**A register is a numbered box in a thing with one value in it.** It is read and written [by two
ways](RADIO.md#two-ways-to-set-a-thing): from afar over UWB with [the key](RADIO.md#the-lock), or by
the cable over USB, always by [the same message](RADIO.md#one-message-for-everything). What can be
set is here and nowhere else; a new function is a new line.

**Every rule of a game is a register,** and a kind of game is a set of their values that [the
server](arena/server/README.md) keeps and writes into all the things at once.

**One table for every thing, with empty places.** A number means the same everywhere. What a thing
has not, stays empty in it, and asked for it, it answers with no data. So a program that reads one
thing reads them all.

- **R** can only be read, **W** only written, **RW** both; ● the thing has it.
- **The first byte of the number is the group, the second the line.** Every group has room for 255,
  so what comes later finds its place beside its like.
- A value of more bytes goes with the lowest first.
- **What is only planned** has its number already and no size yet.
"""

CZECH = """<!-- píše tools/registers.py -->

**Registr je očíslovaná krabička ve věci a v ní jedna hodnota.** Čte se a zapisuje [dvěma
způsoby](RADIO.md#two-ways-to-set-a-thing): na dálku přes UWB s [klíčem](RADIO.md#the-lock), nebo
kabelem přes USB, pokaždé [stejnou zprávou](RADIO.md#one-message-for-everything). Co se dá nastavit,
je tady a nikde jinde; nová funkce je nový řádek.

**Každé pravidlo hry je registr** a druh hry je sada jejich hodnot, kterou má [server](arena/server/README.md)
uloženou a zapíše ji do všech věcí naráz.

**Jedna tabulka pro všechny věci, s prázdnými místy.** Číslo znamená všude totéž. Co věc nemá, to
v ní zůstane prázdné, a když se na to někdo zeptá, odpoví bez dat. Program, který přečte jednu věc,
tak přečte všechny.

- **R** se dá jen číst, **W** jen zapsat, **RW** obojí; ● věc ho má.
- **První bajt čísla je skupina, druhý řádek.** V každé skupině je místo pro 255 řádků, takže i to,
  co přibude později, přijde ke svým.
- Hodnota z více bajtů jde od nejnižšího.
- **Co je jen v plánu,** má svoje číslo už teď, ale ještě nemá velikost.
"""

RUSSIAN = """<!-- его пишет tools/registers.py -->

**Регистр — это пронумерованная ячейка в вещи, и в ней одно значение.** Его читают и записывают [двумя
способами](RADIO.md#two-ways-to-set-a-thing): издалека по UWB с [ключом](RADIO.md#the-lock) или по кабелю
через USB, всегда [одним и тем же сообщением](RADIO.md#one-message-for-everything). Всё, что можно
настроить, стоит здесь и больше нигде; новая функция — это новая строка.

**Каждое правило игры — это регистр,** а вид игры — набор их значений, который хранит
[сервер](arena/server/README.md) и записывает сразу во все вещи.

**Одна таблица на все вещи, с пустыми местами.** Номер везде значит одно и то же. Чего у вещи нет, то
остаётся в ней пустым, и на вопрос о нём она отвечает, что данных нет. Поэтому программа, которая
читает одну вещь, читает и все остальные.

- **R** можно только читать, **W** только записывать, **RW** и то и другое; ● у вещи это есть.
- **Первый байт номера — группа, второй — строка.** В каждой группе есть место на 255 строк, поэтому
  то, что появится позже, встанет рядом со своими.
- Значение из нескольких байтов идёт начиная с младшего.
- **У того, что только запланировано,** номер уже есть, а размера ещё нет.
"""
TITLES = {
    "": ("The registers", "What can be read from every thing and what can be set in it.", WHOLE),
    "cs": ("Registry", "Co se dá z každé věci přečíst a co se v ní dá nastavit.", CZECH),
    "ru": ("Регистры", "Что можно прочитать из каждой вещи и что в ней можно настроить.", RUSSIAN),
}


def links(s):
    return s.replace("](/", "](")


def game(tongue=""):
    w = (lambda c: cesky.word(c, cesky.TONGUES[tongue][2])) if tongue else str
    title, under, whole = TITLES[tongue]
    out = [HEAD.format(title=title, under=under, up="Lampyris"), whole]
    for group, title, lines in GROUPS:
        out += [f"## {w(title)}", ""]
        out.append(f"| {w('number')} | {w('name')} | {w('bytes')} | | " + " | ".join(map(w, THINGS)) + f" | {w('what it says')} | {w('as delivered')} |")
        out.append("|---|---|---|---|" + "---|" * len(THINGS) + "---|---|")
        for n, name, size, rw, who, says, given in lines:
            has = " | ".join("●" if c in who else "" for c in HAS)
            out.append(f"| 0x{group:02X}{n:02X} | {w(name)} | {w(str(size))} | {w(rw)} | {has} | {links(w(says))} | {w(given)} |")
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    bad = False
    for _, title, lines in GROUPS:
        if len({l[0] for l in lines}) != len(lines):
            sys.exit(f"{title}: a number twice")
    page = game()
    if "--check" not in sys.argv:  # the links of the others are looked up in it
        open(PAGE, "w", encoding="utf-8").write(page)
    others = [(cesky.other(PAGE, t), cesky.local(game(t), "REGISTERS.md", t)) for t in cesky.TONGUES]
    for path, text in (PAGE, page), *others:
        if "--check" not in sys.argv:
            open(path, "w", encoding="utf-8").write(text)
        elif not os.path.exists(path) or open(path, encoding="utf-8").read() != text:
            print(f"{os.path.basename(path)} differs from tools/registers.py")
            bad = True
    if cesky.missing:
        sys.exit("cesky.py or russky.py has no word for:\n" + "\n".join(dict.fromkeys(cesky.missing)))
    sys.exit(1 if bad else 0)

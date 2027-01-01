"""The pictures of the page of questions and answers, which is in Czech, and those of the Czech and the Russian pages.

The project's own drawings with every word taken through the dictionary below, and two drawn anew with
large letters for a phone: who speaks with whom, what a player wears. Those of the light are drawn by
light.py, its circuits by circuits.py. A word that the dictionary has not stops it, so nothing English
slips through; so does one that does not fit into its box. The Russian dictionary is russky.py.

    python3 tools/czech.py             draw the pages' pictures as X.cs.svg and X.ru.svg beside them, and into questions/, if it is there
    python3 tools/czech.py --check     are they still as they would be drawn now
    python3 tools/czech.py <folder>    write them there, as SVG and, for the page, as PNG of twice the size

Needs numpy, Pillow, the DejaVu fonts and, for the PNG, Node with Playwright.
"""

import os
import re
import subprocess
import sys

import blocks
import russky
import tower  # before plan, which puts calc/ first, and there is another tower.py
import plan  # isort: skip
from blocks import FILL, INK, KIND, MARK, SOFT, text
from PIL import ImageFont

FACES = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"
FOOT = "The parts and the values: the page beside this picture."
CS = {
    # what the lines mean, the lines at the foot
    "supply": "napájení",
    "signals and data": "signály a data",
    "radio": "rádio",
    "switch, lamp or motor": "spínač, světlo nebo motorek",
    FOOT: "",
    "A dashed box is not decided. " + FOOT: "Čárkovaná krabička není rozhodnutá.",
    "A question mark: optional. " + FOOT: "Otazník: nepovinné.",
    "A dashed box is not decided. A question mark: optional. "
    + FOOT: "Čárkovaná krabička není rozhodnutá. Otazník: nepovinné.",
    # the units of the suit
    "Head": "Hlava",
    "Chest": "Hruď",
    "Back": "Záda",
    "Left arm": "Levá ruka",
    "Right arm": "Pravá ruka",
    "Left leg": "Levá noha",
    "Right leg": "Pravá noha",
    "The head — the whole circuit": "Hlava: celé zapojení",
    "An arm — the whole circuit": "Ruka: celé zapojení",
    "The chest — the whole circuit": "Hruď: celé zapojení",
    "The back — the whole circuit": "Záda: celé zapojení",
    "A leg — the whole circuit": "Noha: celé zapojení",
    "the board, the same on all the seven parts": "deska, stejná na všech sedmi částech těla",
    "only on the head": "jen na hlavě",
    "only on an arm": "jen na ruce",
    "Its light": "Světlo téhle části",
    "it sees the guns, or it": "vidí zbraně, nebo sama",
    "shines: both drawn apart": "svítí: obojí má svůj obrázek",
    "18 wires": "18 drátů",
    "27 wires": "27 drátů",
    "reads the sensors of this part, or makes it shine": "čte čidla téhle části, nebo ji rozsvěcí",
    "hears the PPS": "slyší takt PPS",
    "gives the PPS": "dává takt PPS",
    "the pair of the PPS": "pár s taktem PPS",
    "UART, PPS": "UART, PPS",
    "The link to the main unit": "Linka k hlavní jednotce",
    "the battery's voltage and ground, data there, data back, a pair for the PPS": (
        "napětí baterky a zem, data tam, data zpět, pár pro takt PPS"
    ),
    "UWB and the processor nRF52833, on a small board of its own: the time, the reports": (
        "UWB a procesor nRF52833 na vlastní malé destičce: čas, hlášení"
    ),
    "a TPS7A2033 of its own feeds that board": "destičku napájí vlastní TPS7A2033",
    "the thermometer": "teploměr",
    "GPS on its own board,": "GPS na vlastní desce,",
    "time, place,": "čas, místo,",
    "orders": "povely",
    "the light": "světlo",
    "round about": "v okolí",
    "only outdoors": "jen venku",
    "the short-range radio and the processor nRF52840: the wrist": (
        "zápěstí: rádio na krátkou vzdálenost a procesor nRF52840"
    ),
    "The gun": "Zbraň",
    "in this hand": "v této ruce",
    "What asks whose hand it is": "Kdo se ptá, čí je ruka",
    "a grenade, mine, charge": "granát, mina, nálož",
    "or a flag": "nebo vlajka",
    "red, blinks": "červená, bliká",
    "with the gun's": "spolu se zbraní",
    "not fitted here": "tady není",
    "not decided": "není rozhodnuto",
    "Motor ?": "Motorek ?",
    "in every link: data there, data back, a pair for the PPS, the battery's voltage": (
        "v každé lince: data tam, data zpět, pár pro takt PPS a napětí baterky"
    ),
    "hears the PPS; its pair goes": "slyší takt PPS; jeho pár jde",
    "from the head to all": "z hlavy ke všem",
    "Seven TPS25961": "7× TPS25961",
    "Magnetic connector": "Magnetický konektor",
    "charging and USB": "nabíjení a USB",
    "5, 9 or 12 V": "5, 9 nebo 12 V",
    "The anchors": "Anchory",
    "time, place, orders": "čas, místo, povely",
    "the light round about": "světlo v okolí",
    "the thermometer, beside it": "teploměr vedle něj",
    "LDO, 3.3 V": "LDO, 3,3 V",
    "buck, 4.0 V": "měnič, 4,0 V",
    "Motor": "Motorek",
    "with a diode": "s diodou",
    "battery": "baterka",
    "EN: on, off": "EN: zap., vyp.",
    "The main unit — the blocks": "Hlavní jednotka: bloky",
    "The connectors": "Konektory",
    "the cycle, the links,": "cyklus, spojení,",
    "the supplies": "napájení",
    "buck 4.0 V, then LDO 3.3 V": "měnič 4,0 V, pak LDO 3,3 V",
    "electronic fuses,": "elektronické pojistky,",
    "one for every link,": "jedna na každou linku,",
    "switched on one by one": "zapínají se postupně",
    "The battery and its charging": "Baterky a jejich nabíjení",
    "TX, RX seven times": "7× TX, RX",
    "the same elsewhere, or on a cable": "stejné i jinde, nebo na kabelu",
    "only in the main unit": "jen v hlavní jednotce",
    "The cells, their guard, the charger and the magnetic connector have a picture of their own.": (
        "Baterky, jejich hlídač, nabíječka a magnetický konektor mají vlastní obrázek."
    ),
    "The belt — the battery and where its wires go": "Opasek: baterky a kam jdou jejich dráty",
    "on, off": "zap., vyp.",
    "Button": "Tlačítko",
    "Tester": "Tester",
    "five LEDs": "pět LED",
    "Two 26700": "2× 26700",
    "LiFePO4, in series,": "LiFePO4, v sérii,",
    "5 Ah, 5.6 to 7.2 V": "5 Ah, 5,6 až 7,2 V",
    "the guard: voltage, current,": "hlídač: napětí, proud,",
    "warmth, how full": "teplota, nabití",
    "Two AON7544": "2× AON7544",
    "part the plus from the suit": "odpojí plus od obleku",
    "A resistor": "Odpor",
    "by it the guard measures current": "hlídač na něm měří proud",
    "Second thermistor": "Druhý termistor",
    "on the cells, for the charger": "na baterkách, pro nabíječku",
    "the processor,": "procesor,",
    "in the main unit": "v hlavní jednotce",
    "the charger,": "nabíječka,",
    "+, middle, −,": "+, střed, −,",
    "first thermistor": "první termistor",
    "warmth": "teplota",
    "SMBus, 2 wires": "SMBus, 2 dráty",
    "+, 2 wires": "+, 2 dráty",
    "+, fuse 5 A": "+, pojistka 5 A",
    "fuse, 5 A": "pojistka 5 A",
    "−, 3 wires": "−, 3 dráty",
    "1 wire": "1 drát",
    "on the belt": "na opasku",
    "Between the belt and the main unit goes one cable of eight wires.": (
        "Mezi opaskem a hlavní jednotkou vede jeden kabel s osmi dráty."
    ),
    "The suit — the battery and its charging": "Oblek: baterky a nabíjení",
    "5, 9 or 12 V, 1 A": "5, 9 nebo 12 V, 1 A",
    "and USB": "a USB",
    "guards the data": "hlídá data",
    "charger,": "nabíječka,",
    "ends at 7.2 V": "končí na 7,2 V",
    "The main unit": "Hlavní jednotka",
    "its own picture": "má svůj obrázek",
    "guard of the cells,": "hlídač baterek,",
    "two AON7544": "dva AON7544",
    "on a connector": "na konektoru",
    "held a second: on, off": "podržet 1 s: zap., vyp.",
    "charge, or run": "nabíjí, napájí",
    "5.6 to 7.5 V": "5,6 až 7,5 V",
    "On the belt: the cells, their guard, the button, the tester. The rest is on the main unit's "
    "board.": ("Na opasku jsou baterky, hlídač, tlačítko a tester. Zbytek je na desce hlavní jednotky."),
    # the guns
    "Pistol — the whole circuit": "Pistole: celé zapojení",
    "Sniper rifle — the whole circuit": "Odstřelovací puška: celé zapojení",
    "the processor nRF52833, UWB, the short-range radio, USB": (
        "procesor nRF52833, UWB, rádio na krátkou vzdálenost, USB"
    ),
    "the processor nRF52833, UWB, the short-range radio, USB, the sensor of movement": (
        "procesor nRF52833, UWB, rádio na krátkou vzdálenost, USB, čidlo pohybu"
    ),
    "The wrist": "Zápěstí",
    "whose it is, hits": "čí je, zásahy",
    "Trigger": "Spoušť",
    "fires, wakes it": "střílí, budí ji",
    "Safety": "Pojistka",
    "on safe: no shot": "zajištěná nestřílí",
    "Selector": "Přepínač",
    "single, automatic": "rána, nebo dávka",
    "in the head,": "v hlavě,",
    "optional": "nepovinné",
    "one, red": "jedna, červená",
    "LDO, 5.0 V,": "LDO, 5,0 V,",
    "for USB; runs": "pro USB;",
    "only with": "běží jen",
    "the cable": "s kabelem",
    "the charger; from the cable or from the cells it feeds everything above, 5.6 to 7.5 V": (
        "nabíječka; z kabelu nebo z baterek napájí všechno nad sebou, 5,6 až 7,5 V"
    ),
    "guard of the cells": "hlídač baterek",
    "part the cells": "odpojí baterky",
    "Two 18650": "2× 18650",
    "two thermistors on them": "a na nich dva termistory",
    "The head": "Hlava",
    "behind two lenses;": "za dvěma čočkami;",
    "shines on the suit": "svítí na oblek,",
    "or reads it: both are": "nebo ho čte: obojí má",
    "drawn apart": "svůj obrázek",
    "on": "zap.",
    "gate": "hradlo",
    "opens, shuts": "spíná",
    "voltage, warmth": "napětí, teplota",
    "the same as on the explosives' board": "stejné jako na desce výbušnin",
    "only on the guns' board; all four guns have the same one": (
        "jen na desce zbraní; všechny čtyři mají stejnou"
    ),
    "Hall sensor 1": "Hallovo čidlo 1",
    "Hall sensor 2": "Hallovo čidlo 2",
    "the bolt drawn": "závěr je vzadu",
    "the bolt home": "závěr je zavřený",
    # the explosives
    "The explosives' board — the whole circuit": "Deska výbušnin: celé zapojení",
    "time, orders": "čas, povely",
    "whose hand it is": "čí je ruka",
    "the pin; pulled,": "kolík; vytažený",
    "wakes and arms": "budí a odjistí",
    "another pin,": "druhý kolík,",
    "or the cord": "nebo lanko",
    "Switch": "Spínač",
    "one or four,": "jeden, nebo čtyři,",
    "sets it off": "odpálí ji",
    "how dark it is": "jaká je tma",
    "how warm it is,": "jak je teplo,",
    "holds their current": "drží jejich proud",
    "White LEDs": "Bílé LED",
    "32, by wire;": "32 na drátech,",
    "or none": "nebo žádná",
    "the beeper": "pípák",
    "blinks the code": "spíná kód",
    "drives AO3400A,": "budí AO3400A,",
    "fed by the battery": "napájí ho baterka",
    "how strongly": "jak silně",
    "infrared, 940 nm:": "infračervené, 940 nm:",
    "the blast,": "výbuch,",
    "round, or ahead": "dokola, nebo dopředu",
    "buck, the voltage": "měnič, napětí",
    "of the infrared": "pro infračervené",
    "sets": "nastaví",
    "11101": "11101",
    "33 × SFH 4240": "33× SFH 4240",
    "CTRL: on, off": "CTRL: zap., vyp.",
    "two pins": "dva vývody",
    "the board, the same in the grenade, both mines, the charge, the transmitter and the flag": (
        "deska, stejná v granátu, obou minách, náloži, odpalovači i vlajce"
    ),
    "what differs from one to another": "v čem se kusy liší",
    # the tower
    "The tower — the whole circuit": "Věž: celé zapojení",
    "Button, tester": "Tlačítko, tester",
    "on and off, how full": "zap., vyp., nabití",
    "charging, USB; NIV1161": "nabíjení, USB; NIV1161",
    "Red LED": "Červená LED",
    "its state": "v jakém je stavu",
    "Servo of the turning": "Servo otáčení",
    "the base's processor": "procesor podstavce",
    "3.3 V, one a radar": "3,3 V, jeden na radar",
    "4.0 V, then 3.3 V": "4,0 V, pak 3,3 V",
    "60 GHz, fixed, all round": "60 GHz, stojí, dokola",
    "The slip ring": "Sběrací kroužky (slip ring)",
    "12 circuits of 2 A: battery, with a filter on each side, and RS-485 by a THVD1424 on each side": (
        "12 okruhů po 2 A: baterka s filtrem na každé straně a RS-485 s THVD1424 na každé straně"
    ),
    "3.3 V; 4.0 V, 2 × TPS7A2033": "3,3 V; 4,0 V, 2× TPS7A2033",
    "for UWB and the lidar": "pro UWB a lidar",
    "Servo of the tilt": "Servo náklonu",
    "60–64 GHz, to 15 m": "60–64 GHz, do 15 m",
    "the head's processor": "procesor hlavy",
    "UWB, the time": "UWB, čas",
    "The barrel": "Hlaveň",
    "it shines, or reads": "svítí, nebo čte",
    "TMP1075: optional": "TMP1075: nepovinné",
    "White LED": "Bílá LED",
    "the beacon": "maják",
    "the map of partitions": "mapa přepážek",
    "The target ring": "Kroužek na sestřelení",
    "16 × TSDP34156; if the": "16× TSDP34156; když",
    "suit shines, a strip, too,": "svítí oblek, i LED pásek",
    "with a TPS62933": "s měničem TPS62933",
    "16 wires": "16 drátů",
    "Target ring": "Kroužek",
    "on the collar all round: hit it": "na límci dokola, tam se věž trefuje",
    "4 + 4 circuits": "4 + 4 okruhy",
    "servo bus": "sběrnice serv",
    "the same as in the other things of the game": "stejné jako v ostatních věcech hry",
    "only the tower has it": "má to jen věž",
    "Above the slip ring: the fixed base; its processor also sets the guard and the charger. Below "
    "it: the part that turns on and on.": (
        "Nad kroužky je pevný podstavec; jeho procesor nastavuje i hlídač a nabíječku. Pod nimi je "
        "část, která se točí pořád dokola."
    ),
    "The tower": "Věž",
    "not to scale; a dashed outline is inside": "není v měřítku; čárkovaně je, co je uvnitř",
    "from the front": "zepředu",
    "from the side": "z boku",
    "Barrel": "Hlaveň",
    "in the middle, tilts in its slot": "uprostřed, naklání se ve štěrbině",
    "Tilt servo": "Servo náklonu",
    "inside, on one side": "uvnitř na jedné straně",
    "Board and UWB": "Deska a UWB",
    "behind the radar, up by the barrel": "za radarem a nahoru vedle hlavně",
    "Radar": "Radar",
    "in front, looks through the cover": "vepředu, kouká skrz kryt",
    "Lidar": "Lidar",
    "in a small window on the side": "v okénku na boku",
    "Cover": "Kryt",
    "smooth; the beacon on top": "hladký, látka z něj sjede; nahoře maják",
    "Collar": "Límec",
    "over the gap, nothing winds up in it": "přes mezeru, nic se v ní nenamotá",
    "Base": "Podstavec",
    "stands: 3 radars, cells, servo": "stojí: 3 radary, baterky, servo otáčení",
    # the arena
    "The arena — a switch for sixteen anchors, a cable to everything": (
        "Aréna: switch pro šestnáct Anchorů, ke všemu kabel"
    ),
    "Anchor: UWB on the ceiling, its place is known. Tag: UWB on everything else.": (
        "Anchor je UWB na stropě a jeho místo známe. Tag je UWB na všem ostatním."
    ),
    "finds the places,": "počítá místa,",
    "gives the orders": "dává povely",
    "switch: 16 ports": "switch: 16 portů",
    "with PoE and one": "s PoE a jeden",
    "for the server": "pro server",
    "Anchor 1": "Anchor 1",
    "Anchor 2": "Anchor 2",
    "Anchor 5 to 128": "Anchor 5 až 128",
    "by the arena": "podle arény",
    "Tags": "Tagy",
    "helmets,": "helmy,",
    "guns,": "zbraně,",
    "explosives,": "výbušniny,",
    "transmitters,": "odpalovače,",
    "flags,": "vlajky,",
    "towers": "věže",
    "one cable": "jeden kabel",
    "cat 6, PoE": "kat. 6, PoE",
    "UWB, the clocks": "UWB, hodiny",
    "An anchor — the blocks": "Anchor: bloky",
    "The UWB board is the helmet's one without its two sensors. The nRF52833 also watches the band of the wrists.": (
        "Deska s UWB je ta z helmy, bez obou čidel. nRF52833 navíc hlídá pásmo zápěstí."
    ),
    "The switch": "Switch",
    "one cable to each": "ke každému jeden",
    "Ethernet to UWB": "z Ethernetu na UWB",
    "The tags": "Tagy",
    "and the other": "a ostatní",
    "anchors": "Anchory",
    # the hall from above
    "An arena from above, an example": "Příklad arény shora",
    "A hall for some 35 to 40 players with nine UWB": "Hala asi pro 35 až 40 hráčů s devíti",
    "anchors as high as they go, here at 5 m": "Anchory UWB co nejvýš, tady v 5 m",
    "blue": "modrý",
    "red": "červený",
    "changing room": "šatna",
    "and charging": "a nabíjení",
    "the staff:": "obsluha:",
    "entrance": "vchod",
    "crate 1.2 m": "bedna 1,2 m",
    "partition 2.4 m": "přepážka 2,4 m",
    "booth 2.4 × 2.4 m": "kóje 2,4 × 2,4 m",
    "an anchor under the ceiling": "Anchor pod stropem",
    "a player, here inside a booth": "hráč, tady uvnitř kóje",
    "seen directly, over the partitions": "vidí ho přímo, nad přepážkami",
    "heard through a board, weaker": "slyší ho skrz desku, slaběji",
    "a cable from every anchor to the switch": "kabel od každého Anchoru ke switchi",
    "Why a high ceiling helps": "Proč pomůže vysoký strop",
    "ceiling 5 m: over the partition": "strop 5 m: nad přepážkou",
    "ceiling 3.3 m: through it": "strop 3,3 m: skrz ni",
    # the whole game
    "Lampyris — what talks to what": "Lampyris: co s čím mluví",
    "Tag: whatever has UWB and is not an anchor. Light goes one way or the other, as is chosen: the gun shines or the suit.": (
        "Tag je všechno, co má UWB a není Anchor. Světlo jde jedním, nebo druhým směrem, podle výběru: svítí zbraň, nebo oblek."
    ),
    "light": "světlo",
    "feeds the anchors": "napájí Anchory",
    "Anchors, 5 to 128 on the ceiling": "Anchory, 5 až 128 na stropě",
    "hear the tags, confirm, keep one clock": "slyší tagy, potvrzují, drží společný čas",
    "Tower": "Věž",
    "tag": "tag",
    "the helmet; tag": "helma; tag",
    "Gun": "Zbraň",
    "tag, only listens": "tag, jen poslouchá",
    "Explosives": "Výbušniny",
    "tags; transmitter": "tagy; odpalovač",
    "Flag": "Vlajka",
    "Main unit": "Hlavní jednotka",
    "on the back": "na zádech",
    "Arms": "Ruce",
    "radio: the wrist": "rádio: zápěstí",
    "Belt": "Opasek",
    "cells, button": "články, tlačítko",
    "Chest, back, legs": "Hruď, záda, nohy",
    "what is wanted of them": "co z nich kdo chce",
    "The suits of the others": "Obleky ostatních",
    "their plates: sensors, or LEDs too, if the suit shines": "jejich pláty: čidla, a když svítí oblek, tak i LED",
    "cable": "kabel",
    "whose": "čí je",
    "hand": "ruka",
    "the blast": "výbuch",
    # the suit
    "The suit — one main unit and seven parts of the body": "Oblek: jedna hlavní jednotka a sedm částí těla",
    "Every part has a board with a processor of its own and one link, all seven alike. What is not wanted, is not plugged in.": (
        "Každá část má desku s vlastním procesorem a jednu linku, všech sedm stejně. Co kdo nechce, to nezapojí."
    ),
    "between the shoulder blades:": "mezi lopatkami:",
    "processor, charger, supplies,": "procesor, nabíječka, napájení,",
    "a fuse for every link,": "pojistka na každou linku,",
    "the star of the PPS": "hvězda taktu PPS",
    "UWB, light sensor, motor": "UWB, čidlo světla, motorek",
    "radio to the gun, motor": "rádio ke zbrani, motorek",
    "with the belly": "i s břichem",
    "with the loins": "i s bedry",
    "cells, guard, button": "články, hlídač, tlačítko",
    "data, PPS": "data, PPS",
    "motor": "motorek",
    # the guns, the explosives, the flag
    "Shotgun, sawn off — the whole circuit": "Upilovaná brokovnice: celé zapojení",
    "Assault rifle — the whole circuit": "Útočná puška: celé zapojení",
    "Grenade — the whole circuit": "Granát: celé zapojení",
    "Pressure mine — the whole circuit": "Nášlapná mina: celé zapojení",
    "Tripwire mine — the whole circuit": "Mina s lankem: celé zapojení",
    "Remote charge — the whole circuit": "Nálož na dálku: celé zapojení",
    "The hand transmitter — the whole circuit": "Odpalovač: celé zapojení",
    "The flag — the whole circuit": "Vlajka: celé zapojení",
    "what this one uses in its own way": "co má tahle věc po svém",
    "the lever; let go,": "páka; puštěná",
    "starts the time": "spustí čas",
    "under the lid": "pod víkem",
    "all round": "dokola",
    "all to the front": "všechny dopředu",
    "the cord; torn": "lanko; vytržené",
    "off, sets it off": "ji odpálí",
    "the second pin,": "druhý kolík,",
    "here": "tady",
    "not fitted": "není osazené",
    "one, for firing;": "jeden, na odpálení;",
    "wakes it, fires": "budí ho, odpálí",
    "32, one flash": "32, jeden záblesk",
    "of 0.1 s": "0,1 s",
    "four in parallel": "čtyři paralelně",
    "a magnet: it": "magnet: vlajka",
    "stands at home": "stojí doma",
    "who carries it": "kdo ji nese",
    "32, dimmed,": "32, tlumené,",
    "its colour": "její barva",
    "the same": "stejné",
    # the server
    "The server — the blocks": "Server: bloky",
    "5 V, 5 A": "5 V, 5 A",
    "USB-C supply": "zdroj USB-C",
    "8 GB, a microSD card:": "8 GB, karta microSD:",
    "the places, the messages,": "místa, zprávy,",
    "the keys, the games": "klíče, hry",
    "one cable; from it": "jeden kabel; z něj",
    "to the anchors": "k Anchorům",
    "7 V, SMBus": "7 V, SMBus",
    "The program of the link is ours, the application is not a part of the project.": (
        "Program spojení je náš, samotná aplikace do projektu nepatří."
    ),
}
# the same in both languages: names of parts, buses, plain figures
SAME = re.compile(
    r"^(|[+−\d]|\d+ m|\d+ V|\+5 V|D\+, D−|TX, RX|USB,?|I2C,?|SMBus|PPS|UWB|SPI|UART|RS-485|UART, PPS|"
    r"2 × UART|Ethernet|LED|Server|Raspberry Pi 5(, 8 GB:)?|"
    r"TMP1075 \?|DRV5032ZE:|Feetech STS3250|Olimex, ESP32:|UWB, nRF52833|start|switch, server|"
    r"(\d × )?[A-Z][A-Z0-9\-]*\d[A-Z0-9\-]*(, [A-Z0-9\-]+)?|3 × LiFePO4)$"
)
WANT = [
    "suit/power.svg",
    "suit/main-unit/blocks.svg",
    "suit/helmet/blocks.svg",
    "suit/arm/blocks.svg",
    "suit/leg/blocks.svg",
    "suit/belt/blocks.svg",
    "guns/pistol/blocks.svg",
    "guns/sniper-rifle/blocks.svg",
    "explosives/blocks.svg",
    "arena/blocks.svg",
    "arena/anchor/blocks.svg",
]
missing, bad, fonts = set(), [], {}
RUSSIAN = False


def cs(s):  # a word in Czech, or in Russian
    if RUSSIAN:
        return russky.picture(s)
    if s in CS:
        return CS[s]
    if re.fullmatch(r"\d\.\d (V|GHz)", s):
        return s.replace(".", ",")
    if not SAME.match(s) and s not in CS.values():
        missing.add(s)
    return s


def long(s, size, bold=False):  # how wide it really is, by the font
    k = size, bold
    if k not in fonts:
        fonts[k] = ImageFont.truetype(FACES % ("-Bold" if bold else ""), size * 10)
    return fonts[k].getlength(s) / 10


# ------------------------------------------------------------------ two for a phone

BODY, CABLE, RADIO = "#d8dee4", KIND["data"][0], KIND["radio"][0]
DOTS = " stroke-dasharray='2 7' stroke-linecap='round'"
ROUND = " stroke-linecap='round' stroke-linejoin='round'"


def fits(s, size, bold, room):
    if long(s, size, bold) > room:
        bad.append(f"too wide by {long(s, size, bold) - room:.0f}: {s}")


def rect(x, y, w, h, fill=MARK, r=10):
    return (
        f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{INK}' "
        "stroke-width='2'/>"
    )


def line(points, colour, thick, more=ROUND):
    pts = " ".join(f"{x:g},{y:g}" for x, y in points)
    return f"<polyline points='{pts}' fill='none' stroke='{colour}' stroke-width='{thick}'{more}/>"


def box(x, y, w, h, title, *lines, mark=False, big=19):
    out, y0 = [rect(x, y, w, h, MARK if mark else FILL)], y + h / 2 - len(lines) * 12 + 7
    for i, (s, size) in enumerate([(title, big)] + [(row, 17) for row in lines]):
        fits(s, size, not i, w - 12)
        out.append(text(x + w / 2, y0 + 24 * i, s, size, bold=not i, fill=SOFT if i else INK))
    return out


def way(a, b, radio=False):  # an arrow both ways, straight
    m = "r" if radio else "c"
    ends = f" marker-start='url(#{m})' marker-end='url(#{m})'"
    return line((a, b), RADIO if radio else CABLE, 3.5, ends + (DOTS if radio else ""))


def label(x, y, s, colour):
    w = long(s, 18) + 14
    white = f"<rect x='{x - w / 2:g}' y='{y - 19}' width='{w:g}' height='26' fill='#ffffff'/>"
    return [white, text(x, y, s, 18, fill=colour)]


def page(w, h, *out):
    marks = "".join(
        f"<marker id='{i}' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='5' markerHeight='5' "
        f"orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' fill='{c}'/></marker>"
        for i, c in (("c", CABLE), ("r", RADIO))
    )
    head = f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>"
    white = f"<rect width='{w}' height='{h}' fill='#ffffff'/>"
    return "\n".join([head, f"<defs>{marks}</defs>", white, *out, "</svg>"]) + "\n"


def system():
    """Who speaks with whom."""
    o = [text(24, 40, "Kdo s kým mluví", 27, "start", True)]
    o += box(24, 70, 230, 80, "Server", "počítá místa", big=21)
    o += box(466, 70, 230, 80, "Switch", "napájí Anchory", big=21)
    o += [way((254, 110), (466, 110)), *label(360, 116, "kabel", CABLE)]
    many = "5 až 128 podle velikosti haly; slyší všechno, co má UWB"
    o += box(24, 230, 672, 84, "Anchory na stropě", many, big=21)
    o += [way((581, 150), (581, 230)), *label(581, 197, "kabel ke každému", CABLE)]
    for i, name in enumerate(("Hlava", "Zbraň", "Výbušniny", "Vlajka", "Věž")):
        x = 24 + i * 136
        o += [way((x + 64, 314), (x + 64, 430), True), *box(x, 430, 128, 64, name, mark=i == 0)]
    o += label(360, 378, "rádio UWB", RADIO)
    o += box(24, 620, 196, 96, "Hlavní jednotka", "na zádech", mark=True)
    o += box(276, 620, 290, 96, "Ruce", "na nich rádio, zápěstí", mark=True)
    o += [way((88, 494), (88, 620)), *label(88, 563, "kabel", CABLE)]
    o += [way((x, 494), (x, 620), True) for x in (282, 360, 496)]
    o += [*label(428, 563, "rádio 2,4 GHz", RADIO), way((220, 668), (276, 668))]
    o += box(24, 800, 160, 84, "Opasek", "baterky", mark=True)
    o += box(204, 800, 362, 84, "Hruď, záda, nohy", "každá část má svou desku", mark=True)
    o += [way((x, 716), (x, 800)) for x in (100, 212)]
    o += [rect(24, 920, 40, 22, r=5), line(((230, 931), (280, 931)), CABLE, 3.5)]
    o.append(line(((380, 931), (430, 931)), RADIO, 3.5, DOTS))
    for x, s in ((76, "oblek hráče"), (292, "kabel"), (442, "rádio")):
        o.append(text(x, 938, s, 18, "start", fill=SOFT))
    return page(720, 962, *o)


def wears():
    """What a player wears, from behind."""
    title = text(24, 40, "Co má hráč na sobě", 27, "start", True)
    o = [title, text(24, 68, "pohled zezadu", 18, "start", fill=SOFT)]
    side = lambda pts: (pts, [(430 - x, y) for x, y in pts])  # noqa: E731  the other half is the same
    for limb, thick in (([(142, 268), (84, 400), (60, 520)], 46), ([(180, 500), (170, 670), (164, 838)], 62)):
        o += [line(pts, BODY, thick) for pts in side(limb)]
    trunk = "M118 262 Q215 214 312 262 L296 500 Q215 520 134 500 Z"
    o += [
        f"<path d='{trunk}' fill='{BODY}'/>",
        f"<rect x='192' y='196' width='46' height='50' fill='{BODY}'/>",
    ]
    o.append(f"<circle cx='215' cy='162' r='50' fill='{BODY}'/>")
    for wire in ([(178, 300), (142, 290), (92, 400), (80, 442)], [(194, 400), (184, 470), (168, 716)]):
        o += [line(pts, CABLE, 4) for pts in side(wire)]
    o += [line(((x, y1), (x, y2)), CABLE, 4) for x, y1, y2 in ((215, 282, 200), (180, 400, 458), (215, 400, 412))]
    dome = "M160 168 A55 58 0 0 1 270 168 L270 186 L160 186 Z"
    o.append(f"<path d='{dome}' fill='{MARK}' stroke='{INK}' stroke-width='2' stroke-linejoin='round'/>")
    for x, y, w, h in (
        (172, 278, 86, 122),
        (128, 458, 174, 36),
        (50, 440, 46, 44),
        (334, 440, 46, 44),
        (146, 714, 48, 66),
        (236, 714, 48, 66),
        (186, 410, 58, 34),
    ):
        o.append(rect(x, y, w, h, r=7))
    for (px, py), y, *rows in (
        ((270, 150), 120, "Helma", "deska hlavy, rádio UWB", "a čidlo světla"),
        ((258, 320), 230, "Hlavní jednotka", "procesor, nabíječka;", "vede z ní sedm linek"),
        ((302, 476), 440, "Opasek", "baterky a tlačítko"),
        ((380, 462), 536, "Ruce", "deska v předloktí, na ní", "rádio, mluví se zbraní"),
        ((244, 424), 346, "Hruď a záda", "každá má svou desku"),
        ((284, 746), 700, "Nohy", "deska v bérci"),
    ):
        o += [line(((px, py), (438, y - 7)), SOFT, 1.5), f"<circle cx='{px}' cy='{py}' r='4' fill='{SOFT}'/>"]
        for i, s in enumerate(rows):
            fits(s, 19 if i else 23, not i, 258)
            o.append(text(448, y + 27 * i, s, 19 if i else 23, "start", not i, SOFT if i else INK))
    foot = "linky; na overalu je 44 plátů, v každém jsou čidla"
    fits(foot, 18, False, 620)
    o += [line(((24, 904), (74, 904)), CABLE, 4), text(86, 911, foot, 18, "start", fill=SOFT)]
    return page(720, 936, *o)


# ------------------------------------------------------------------ all of them

PNG = """
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const dir = process.argv[1], b = await chromium.launch(), p = await b.newPage({ deviceScaleFactor: 2 });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.svg'))) {
    const svg = fs.readFileSync(path.join(dir, f), 'utf8');
    const [w, h] = ['width', 'height'].map(k => Number(svg.match(new RegExp(`${k}='([\\\\d.]+)'`))[1]));
    await p.setViewportSize({ width: Math.ceil(w), height: Math.ceil(h) });
    await p.setContent(`<style>body{margin:0}svg{display:block}</style>${svg}`);
    await p.screenshot({ path: path.join(dir, f.replace('.svg', '.png')) });
  }
  await b.close();
})();
"""


PLAIN, LARGE = blocks.text, plan.text


def translated(tongue="cs"):
    """The project's drawings: their own scripts draw them, only the words go through the dictionary. Those of the
    questions, and all of them for the pages of that tongue.
    """
    global RUSSIAN
    RUSSIAN = tongue == "ru"
    blocks.wide = tower.wide = lambda s, size, bold=False: long(cs(s), size, bold)
    blocks.text = tower.text = lambda x, y, s, *a, **k: PLAIN(x, y, cs(s), *a, **k)
    plan.text = lambda x, y, s, *a, **k: LARGE(x, y, cs(s), *a, **k)
    out, beside = {}, {}
    for name, draw in {**blocks.FILES, **tower.FILES}.items():
        d = draw()
        its = name.replace(".svg", f".{tongue}.svg")
        beside[its] = d.svg()
        if name in WANT or name in tower.FILES:
            out[name.replace("/", "-")] = beside[its]
        bad.extend(f"{its}: {b}" for b in d.bad)
    one, net = ("Переключатель", "Коммутатор") if RUSSIAN else ("Spínač", "Switch")  # there it is the network's
    beside[f"blocks.{tongue}.svg"] = beside[f"blocks.{tongue}.svg"].replace(f">{one}<", f">{net}<")
    # the longer word would touch the way to anchor 9, so the red start's words stand a little to the left
    out["arena-plan.svg"] = re.sub(r"<text x='787'(?=[^>]*>(červený|красные|start|старт)<)", "<text x='772'", plan.draw())
    beside[f"arena/plan.{tongue}.svg"] = out["arena-plan.svg"]
    RUSSIAN = False
    return out, beside


if __name__ == "__main__":
    home = os.path.join(blocks.ROOT, "questions")
    import circuits  # they draw with what stands above, so they come only now
    import light

    ours, beside = translated()
    files = {"system.svg": system(), "wears.svg": wears(), **ours, **light.files(), **circuits.files()}
    beside["guns/lenses.cs.svg"] = files["light-heads.svg"]
    beside.update((page.replace(".svg", ".cs.svg"), files[czech]) for czech, page, _draw in circuits.ALL)
    beside.update(translated("ru")[1])
    beside["guns/lenses.ru.svg"] = light.russian()
    beside.update(circuits.russian())
    bad += light.bad
    bad += [f"not in the dictionary: {m}" for m in sorted(missing)]
    bad += [f"not in russky.py: {m}" for m in sorted(russky.missing)]
    if bad:
        sys.exit("\n".join(bad))
    if not os.path.isdir(home) and len(sys.argv) < 2 + ("--check" in sys.argv):
        files = {}  # the page of questions is not kept everywhere
    if "--check" in sys.argv:
        for name, svg in files.items():
            path = os.path.join(home, name)
            if not os.path.exists(path) or open(path, encoding="utf-8").read() != svg:
                bad.append(f"questions/{name} differs from tools/czech.py")
        for name, svg in beside.items():
            path = os.path.join(blocks.ROOT, name)
            if not os.path.exists(path) or open(path, encoding="utf-8").read() != svg:
                bad.append(f"{name} differs from tools/czech.py")
        sys.exit("\n".join(bad) or 0)
    folder = sys.argv[1] if len(sys.argv) > 1 else home
    if files:
        os.makedirs(folder, exist_ok=True)
    for name, svg in files.items():
        open(os.path.join(folder, name), "w", encoding="utf-8").write(svg)
    if folder == home:
        for name, svg in beside.items():
            open(os.path.join(blocks.ROOT, name), "w", encoding="utf-8").write(svg)
    else:
        subprocess.run(["node", "-e", PNG, os.path.abspath(folder)], check=True)

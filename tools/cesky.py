"""The Czech and the Russian pages: what stands in a table that a script writes, and where a link leads.

Every page X.md has X.cs.md and X.ru.md beside it, with the same headings in the same order, and a picture Y.svg or
Y.png may have Y.cs.svg and Y.ru.svg. parts.py and registers.py take their cells through the dictionary here and the one
in russky.py and write all three pages; a cell that is missing stops them. Called by itself it turns the links of the
Czech pages to the Czech ones and of the Russian to the Russian.

    python3 tools/cesky.py           turn the links
    python3 tools/cesky.py --check   exit 1 if a link is left, a page has other headings, or there is none
"""

import glob
import os
import re
import sys
import textwrap

import russky

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALONE = ("STATUS.md", "questions/", "tools/", ".github/")  # these stand alone
PARTS = {  # a link's target is left out, ()
    "part": "díl", "pieces": "kusů", "what for": "na co", "JLCPCB": "JLCPCB", "LED": "LED", "what it says": "co říká",
    "switch": "spínač", "any": "libovolný", "not chosen": "nevybráno", "not found there": "nemají", "0 or 1": "0 nebo 1", "1 of each": "od každého 1",
    "JST GH, 8 contacts": "JST GH, 8 kontaktů", "JST GH, 2 contacts": "JST GH, 2 kontakty", "JST GH, 6 contacts": "JST GH, 6 kontaktů", "u-blox DAN-F10N": "u-blox DAN-F10N", "1 or 2": "1 nebo 2",
    "[GPS, only outdoors](), on a board of its own, 70 × 70 mm": "[GPS, jen venku](), na vlastní desce 70 × 70 mm", "the wires between that board and the one with UWB": "dráty mezi tou deskou a deskou s UWB", "JST XH, 4 contacts": "JST XH, 4 kontakty", "JST XH, 5 contacts": "JST XH, 5 kontaktů",
    "Molex Picoflex, 8 contacts": "Molex Picoflex, 8 kontaktů", "Molex Picoflex, 10 contacts": "Molex Picoflex, 10 kontaktů",
    "red LED KT-0603R": "červená LED KT-0603R", "green LED KT-0805G": "zelená LED KT-0805G", "white LED 2835, 5000 K": "bílá LED 2835, 5000 K", "infrared LED SFH 4240-Z": "infračervená LED SFH 4240-Z",
    "Hall sensor DRV5032ZEDBZR": "Hallovo čidlo DRV5032ZEDBZR", "magnet, 6 × 6 mm": "magnet, 6 × 6 mm", "resistor 1 MΩ": "odpor 1 MΩ", "resistor 10 Ω": "odpor 10 Ω", "resistor of some 1 Ω": "odpor asi 1 Ω",
    "thermistor 103AT-2": "termistor 103AT-2", "crystal 16 MHz": "krystal 16 MHz", "sensors TSDP34156": "čidla TSDP34156", "33 µH, 0.05 Ω, 10 µF": "33 µH, 0,05 Ω, 10 µF", "2.2 µH, 20 µF": "2,2 µH, 20 µF", "polymer capacitor 470 µF, 10 V": "polymerový kondenzátor 470 µF, 10 V", "0 or 2": "0 nebo 2",
    "[the filter]() at the input of the board": "[filtr]() na vstupu desky", "to that filter, only if the suit shines": "k tomu filtru, jen když svítí oblek",
    "LiFePO4 cell FBTECH IFR18650, 2 Ah": "článek LiFePO4 FBTECH IFR18650, 2 Ah", "LiFePO4 cell FBTECH 26700, 5 Ah": "článek LiFePO4 FBTECH 26700, 5 Ah", "LiFePO4 cell EVE C40, 20 Ah": "článek LiFePO4 EVE C40, 20 Ah",
    "slip ring, capsule of 22 mm, 12 circuits of 2 A": "sběrací kroužky, pouzdro 22 mm, 12 okruhů po 2 A", "a larger fuse": "větší tavná pojistka", "a magnet at its back": "magnet na zádech",
    "the head": "hlava", "the barrel": "hlaveň", "the motor": "motorek", "the light of this part": "světlo téhle části", "the light of the target ring": "světlo kroužku na sestřelení",
    "the processor nRF52833, UWB, the short-range radio, USB": "procesor nRF52833, UWB, rádio na krátkou vzdálenost, USB",
    "[the first program](), with 10 kΩ": "[první program](), s 10 kΩ",
    "the trigger: fires, wakes the gun": "spoušť: střílí a budí zbraň", "the safety": "pojistka", "[the selector](): single shots or automatic": "[přepínač](): jednotlivé rány, nebo dávka",
    "[the motor]()": "[motorek]()", "3.3 V for the motor; its pin EN switches it": "3,3 V pro motorek; spíná se jeho vývodem EN", "the diode at the motor": "dioda u motorku", "shows the state": "ukazuje stav",
    "[the thermometer](), in the head; optional": "[teploměr](), v hlavě; nepovinný", "[the thermometer](); optional": "[teploměr](); nepovinný", "[the thermometer](), on the head beside the diode; optional": "[teploměr](), na hlavě vedle diody; nepovinný",
    "[not decided]()": "[není rozhodnuto]()", "[the bolt]() is drawn to the end": "[závěr]() je natažený až dozadu", "the bolt is home": "závěr je zavřený", "in the bolt": "v závěru",
    "the pin": "kolík", "the second pin": "druhý kolík", "the cord": "lanko", "holds the Hall sensor's output up": "drží výstup Hallova čidla nahoře", "before the Hall sensor: in the pin, at the cord": "před Hallovým čidlem: v kolíku, na lanku",
    "the lever: let go, it starts the time": "páka: když se pustí, začne běžet čas", "the foot; in parallel, on one wire": "noha; paralelně, na jednom drátu", "the firing button: wakes it, fires": "odpalovací tlačítko: budí ho a odpálí", "the wires to the switches": "dráty ke spínačům",
    "[the blast](): it hits the suits": "[výbuch](): trefuje obleky", "one at every row of three infrared LEDs": "u každé řady tří infračervených LED jeden", "the voltage of the infrared LEDs": "napětí infračervených LED", "sets that voltage: how strongly they shine": "nastavuje to napětí: jak silně svítí", "blinks them the code": "bliká jimi kód", "UCC27517DBVR": "UCC27517DBVR", "drives that transistor, with 1 µF; holds it off until the program runs": "budí ten tranzistor, k němu 1 µF; než naběhne program, drží ho vypnutý",
    "[the white flash]()": "[bílý záblesk]()", "one at every white LED": "u každé bílé LED jeden", "holds the current of the flash": "drží proud záblesku", "the diode of AL8843": "dioda k AL8843", "the coil, resistor and capacitor of AL8843": "cívka, odpor a kondenzátor k AL8843",
    "the light round about: turns the flash and the red LED down in the dark": "světlo v okolí: ve tmě ztlumí záblesk i červenou LED", "the light round about: turns the glow and the red LED down in the dark": "světlo v okolí: ve tmě ztlumí vlajku i červenou LED",
    "[the beeper](), with two resistors": "[pípák](), se dvěma odpory", "holds it on metal": "drží ji na kovu",
    "it stands at home": "stojí doma", "in the stand, before the Hall sensor": "ve stojanu, před Hallovým čidlem", "its glow, through a plastic of the team's colour": "svit vlajky přes plast v barvě týmu", "holds the current of the glow": "drží proud svitu",
    "[the supply](), in series": "[napájení](), v sérii", "on the cells: for the guard, for the charger": "na článcích: pro hlídač a pro nabíječku", "on the cells: their current": "na článcích: jejich proud", "on the wires soldered into the board": "na drátech připájených do desky", "on the wires soldered into the base's board": "na drátech připájených do desky podstavce", "on the cells: their thin wires": "na článcích: jejich tenké dráty", "its other half, on the board": "jeho druhá půlka, na desce",
    "[the fuse of the cells](), 5 A, right at their connector": "[tavná pojistka článků](), 5 A, hned u jejich konektoru", "[the fuse of the cells](), right at their connector": "[tavná pojistka článků](), hned u jejich konektoru", "[guards the cells]()": "[hlídá články]()", "part the cells from the rest": "odpojí články od zbytku", "the button: held for a second, on or off": "tlačítko: podržet vteřinu, zapnout nebo vypnout", "the tester: how full the cells are": "tester: jak jsou články plné",
    "[the charger]()": "[nabíječka]()", "the magnetic connector: charging and USB": "magnetický konektor: nabíjení a USB", "guards the USB data against 12 V": "chrání data USB před 12 V", "takes the spikes on the connector's supply": "bere špičky na napájení z konektoru", "5.0 V for the USB, only with the cable on": "5,0 V pro USB, jen se zapojeným kabelem", "[4.0 V]()": "[4,0 V]()", "3.3 V for the chips": "3,3 V pro čipy",
    "[in the base, all round]()": "[v podstavci, dokola]()", "on the head: tracks the player to 15 m": "na hlavě: sleduje hráče do 15 m", "on the head's board: [IWR6843ISK plugs into it]()": "na desce hlavy: [do něj se zasune IWR6843ISK]()", "on the side of the head: [the map of the partitions]()": "na boku hlavy: [mapa přepážek]()", "[the turning and the tilt]()": "[otáčení a náklon]()", "[battery and RS-485]() into the turning part; such as Adafruit 1196": "[baterka a RS-485]() do otočné části; třeba Adafruit 1196",
    "before the ring and behind it: the battery's current": "před sběracími kroužky a za nimi: proud baterky", "the other halves": "druhé půlky", "RS-485, before the ring and behind it, on the boards": "RS-485, před sběracími kroužky a za nimi, na deskách", "the other halves, on the ring's wires": "druhé půlky, na drátech sběracích kroužků", "the fuses of [the two servos]() and, before the ring, of [the head]()": "elektronické pojistky [obou serv]() a před kroužky [hlavy]()", "3 of each": "od každého 3", "[the filters](): before the ring, behind it and before the base's converters": "[filtry](): před kroužky, za nimi a před měniči podstavce", "polymer capacitor 470 µF, 16 V": "polymerový kondenzátor 470 µF, 16 V", "to the filter behind the ring": "k filtru za kroužky", "the base's processor and the head's": "procesor podstavce a procesor hlavy", "their clocks, each with two capacitors of 10 pF": "jejich hodiny, u každého dva kondenzátory 10 pF", "RS-485 in full duplex, one each side of the ring": "RS-485 v plném duplexu, na každé straně sběracích kroužků jeden", "on the head: UWB, the time, the results and the settings": "na hlavě: UWB, čas, výsledky a nastavení", "one a processor: [the first program](), with 10 kΩ": "jeden na procesor: [první program](), s 10 kΩ",
    "[one path, the game's](): an infrared LED behind a lens, or the whole head of a gun that reads": "[jedna cesta světla, ta ze hry](): infračervená LED za čočkou, nebo celá hlava zbraně, která čte", "[the target ring](), two in each of its eight plates": "[kroužek na sestřelení](), dvě v každém z osmi plátů", "only if the suit shines: some 1.6 m of the [suit's strip]() and what feeds it": "jen když svítí oblek: asi 1,6 m [pásku z obleku]() a co ho napájí", "on the base: [its state]()": "na podstavci: [její stav]()", "on top of the head: [the beacon](), with a resistor": "na vršku hlavy: [maják](), s odporem", "on the base: the light round about, turns the red LED down in the dark": "na podstavci: světlo v okolí, ve tmě ztlumí červenou LED", "[the battery](), in series": "[baterka](), v sérii",
    "[3.3 V in the base](), one a radar": "[3,3 V v podstavci](), jeden na radar", "3.3 V for the processors, one each, with what is small and THVD1424": "3,3 V pro procesory, každý svůj, i pro drobnosti a THVD1424", "5 V on the head, for IWR6843ISK": "5 V na hlavě, pro IWR6843ISK", "4.0 V on the head": "4,0 V na hlavě", "3.3 V from the 4.0 V: ISP3080-UX and the lidar, one each": "3,3 V ze 4,0 V: ISP3080-UX a lidar, každý svůj",
    "[reads the sensors of this part or makes it shine]()": "[čte čidla téhle části, nebo ji rozsvěcí]()", "one for each of its two processors: [the first program](), with 10 kΩ": "pro každý ze dvou procesorů jeden: [první program](), s 10 kΩ", "its clock, with two capacitors of 10 pF": "jeho hodiny, se dvěma kondenzátory 10 pF", "UWB and a processor nRF52833, both antennas inside, on a small board of its own": "UWB a procesor nRF52833, obě antény uvnitř, na vlastní malé desce", "3.3 V for that board": "3,3 V pro tu desku", "on that board: the [light round about]()": "na té desce: [světlo v okolí]()", "on that board: [the thermometer]() of the suit, beside the light sensor": "na té desce: [teploměr]() obleku, vedle čidla světla", "gives [the PPS]() to the whole suit": "dává [takt PPS]() celému obleku", "hears [the PPS]()": "slyší [takt PPS]()", "[its own supply]() from the battery's voltage: 4.0 V": "[vlastní napájení]() z napětí baterky: 4,0 V", "[in the plates]() of this part; 32 at the most": "[v plátech]() téhle části; nejvýš 32", "[only if the suit shines](): the strips on the plates and what feeds them": "[jen když svítí oblek](): pásky na plátech a co je napájí", "[the link]() to the main unit": "[linka]() do hlavní jednotky", "the wrist: the short-range radio and the processor nRF52840": "zápěstí: rádio na krátkou vzdálenost a procesor nRF52840", "blinks with that of the gun that asks whose hand it is, with a resistor": "bliká s diodou zbraně, která se ptá, čí je ruka; s odporem", "the processor of the whole suit": "procesor celého obleku", "the [fuses](), one for every link": "[elektronické pojistky](), na každou linku jedna", "the links: the head, the chest, the back, two arms, two legs": "linky: hlava, hruď, záda, dvě ruce, dvě nohy", "the belt": "opasek", "[the cable]() up to the main unit": "[kabel]() nahoru do hlavní jednotky",
    "the [common power]()": "[společné napájení]()", "cells, guard, charger, supplies": "články, hlídač, nabíječka, měniče",
    "[pistol]()": "[pistole]()", "[shotgun]()": "[brokovnice]()", "[assault rifle]()": "[útočná puška]()", "[sniper rifle]()": "[odstřelovací puška]()", "[grenade]()": "[granát]()", "[pressure mine]()": "[nášlapná mina]()", "[tripwire mine]()": "[mina s lankem]()", "[remote charge]()": "[nálož na dálku]()", "[hand transmitter]()": "[odpalovač]()",
    # what the LEDs say
    "three blinks": "tři bliknutí", "it is awake, or has its hand": "je vzhůru, nebo našla svou ruku", "then five quick ones": "pak pět rychlých", "its cells run low": "dochází jí články", "a blink every two seconds": "bliknutí každé dvě vteřiny", "it is awake and there is no wrist by it": "je vzhůru a není u ní žádné zápěstí", "it blinks together with a wrist": "bliká spolu se zápěstím", "it asks whether this hand is its": "ptá se, jestli je tahle ruka její", "a long blink, the wrist too": "dlouhé bliknutí, zápěstí taky", "it is nobody's again": "zase nikomu nepatří", "two short weak ones every 5 seconds": "dvě krátká slabá každých 5 vteřin", "it is armed: the safety is off and it may fire": "je odjištěná a smí střílet", "a second lit, a second dark": "vteřinu svítí, vteřinu ne", "it charges": "nabíjí se", "lit all the time": "svítí pořád", "it is on the cable and full": "je na kabelu a nabitá", "dark": "nesvítí", "it is on safe, may not fire, sleeps or is off": "je na pojistce, nesmí střílet, spí, nebo je vypnutá", "one blink": "jedno bliknutí", "the bolt has loaded it": "závěr ji nabil", "it is armed: it is loaded": "je odjištěná: je nabitá", "it is not loaded, may not fire, sleeps or is off": "není nabitá, nesmí střílet, spí, nebo je vypnutá",
    "it blinks together with a gun": "bliká spolu se zbraní", "the gun asks whether this hand is its; the trigger again says yes": "zbraň se ptá, jestli je tahle ruka její; druhé stisknutí spouště řekne ano", "three blinks, the gun too": "tři bliknutí, zbraň taky", "the gun is his": "zbraň je jeho", "a long blink, the gun too": "dlouhé bliknutí, zbraň taky", "the gun is nobody's again": "zbraň zase nikomu nepatří", "nothing is being asked": "nikdo se na nic neptá",
    "it is on and has its number": "je zapnutá a má svoje číslo", "it is on and the ceiling has not taken it in yet": "je zapnutá a strop ji ještě nepřijal", "the pin pulled: it is armed; the pin put back: it is safe": "kolík vytažený: je odjištěná; kolík zpátky: je zajištěná", "it is armed": "je odjištěná", "it sleeps or is off": "spí, nebo je vypnutá", "the tester's LEDs, after a short press of the button": "LED testeru po krátkém stisknutí tlačítka", "the more of them are lit, the fuller the cells; then they go dark again": "čím víc jich svítí, tím plnější články; pak zase zhasnou",
    "it is awake and has its number": "je vzhůru a má svoje číslo", "it is awake and does not hear the ceiling": "je vzhůru a neslyší strop", "an anchor has taken the order": "Anchor povel přijal", "it is armed: it may set off its charges": "je odjištěný: může odpálit svoje nálože", "nothing of these, or it is off": "nic z toho, nebo je vypnutá", "it is on": "je zapnutá", "it is armed: it shoots at whoever it has [in its sight]()": "je odjištěná: střílí na každého, koho má [na mušce]()", "quick ones without end, three a second": "rychle pořád dokola, třikrát za vteřinu", "its [head is switched off]() for a fault": "má kvůli poruše [vypnutou hlavu]()", "it is not armed and does not shoot, has been shot down, or is off": "není odjištěná a nestřílí, je sestřelená, nebo je vypnutá",
}  # fmt: skip
WITHOUT = {  # after "Not here:"
    "Hall sensors, white LEDs, the beeper, the tester's LEDs; no light sensor either, the wrist tells the gun how light it is": "Hallova čidla, bílé LED, pípák, LED testeru; ani čidlo světla, jak je světlo, řekne zbrani zápěstí",
    "a safety, a selector, white LEDs, the beeper, the tester's LEDs; no light sensor either, the wrist tells the gun how light it is": "pojistka, přepínač, bílé LED, pípák, LED testeru; ani čidlo světla, jak je světlo, řekne zbrani zápěstí",
    "the second Hall sensor": "druhé Hallovo čidlo", "nothing, this one uses the whole board": "nic, tahle využije celou desku", "a switch and its connector": "spínač a jeho konektor", "the second Hall sensor, a switch and its connector": "druhé Hallovo čidlo, spínač a jeho konektor",
    "both Hall sensors, the infrared LEDs and the white ones with what feeds them, the light sensor, the thermometer": "obě Hallova čidla, infračervené a bílé LED s tím, co je napájí, čidlo světla, teploměr",
    "the infrared LEDs with what feeds them, the second Hall sensor, a switch, the thermometer": "infračervené LED s tím, co je napájí, druhé Hallovo čidlo, spínač, teploměr",
    "a trigger, a safety, Hall sensors, the beeper, the motor of the recoil, a camera": "spoušť, pojistka, Hallova čidla, pípák, motorek zpětného rázu, kamera",
    "cells, a button, a magnetic connector": "články, tlačítko, magnetický konektor", "a radio, a motor, cells, a button, a thermometer, a magnetic connector": "rádio, motorek, články, tlačítko, teploměr, magnetický konektor",
    "a radio, cells, a button, a thermometer, a magnetic connector; the main unit is another board": "rádio, články, tlačítko, teploměr, magnetický konektor; hlavní jednotka je jiná deska", "UWB, cells, a button, a thermometer, a magnetic connector": "UWB, články, tlačítko, teploměr, magnetický konektor", "a radio, cells, a button, a thermometer, a magnetic connector": "rádio, články, tlačítko, teploměr, magnetický konektor",
    "a radio, a motor, sensors, cells, a button; the cells and their guard are on the belt": "rádio, motorek, čidla, články, tlačítko; články a jejich hlídač jsou na opasku", "a processor, a charger, a converter, a magnetic connector; all that is in the main unit": "procesor, nabíječka, měnič, magnetický konektor; to všechno je v hlavní jednotce",
}  # fmt: skip
REGISTERS = {
    "number": "číslo", "name": "jméno", "bytes": "bajtů", "what it says": "co říká", "as delivered": "z výroby",
    "suit": "oblek", "guns": "zbraně", "explosives": "výbušniny", "hand transmitter": "odpalovač", "flag": "vlajka", "tower": "věž",
    "What it is": "Co to je", "The power": "Napájení", "What it shows": "Co ukazuje", "The shooting": "Střelba", "The blast": "Výbuch", "The finding and the turning": "Hledání a otáčení",
    "The player": "Hráč", "What it feels": "Co cítí", "The match": "Hra", "The flag": "Vlajka",
    "–": "–", "none": "žádný", "not decided": "není rozhodnuto", "from a trial": "podle zkoušky", "from its making": "z výroby", "anybody": "kdokoliv", "R, in the tower RW": "R, ve věži RW", "4 to 32": "4 až 32",
    "code": "kód", "the piece's own, no other has it": "vlastní kód kusu, žádný jiný ho nemá",
    "kind": "druh", "what product it is: a suit, a pistol, a mine, a flag, a tower": "co je to za výrobek: oblek, pistole, mina, vlajka, věž",
    "1 to 97: [its window in the light and its place over UWB](), the people first, the devices behind them; a gun has that of its player, a hand transmitter that of its charge; 0 it has none yet": "1 až 97: [okénko ve světle a přihrádka přes UWB](), nejdřív lidi, za nimi zařízení; zbraň má číslo svého hráče, odpalovač číslo svojí nálože; 0 ještě žádné nemá",
    "hand": "ruka", "in which hand of its player the gun is: 0 none, 1 the left, 2 the right": "ve které ruce svého hráče zbraň je: 0 v žádné, 1 v levé, 2 v pravé",
    "system": "systém", "0 the gun shines, 1 the suit shines": "0 svítí zbraň, 1 svítí oblek",
    "people": "lidi", "how many of the numbers are the people's, [the border]() to the devices": "kolik čísel patří lidem, [hranice]() k zařízením",
    "key": "klíč", "[that of the match]()": "[klíč hry]()",
    "bands": "pásma", "[the four of the wrists](), in MHz over 2400; [outdoors]() 28, 40, 52, 78": "[čtyři pásma zápěstí](), v MHz nad 2400; [venku]() 28, 40, 52, 78",
    "channel": "kanál", "turn": "pořadí", "1 of 1": "1 z 1", "the charges: [which one in turn]() it is in its set, and how many of them there are": "nálože: [kolikátá na řadě]() v sadě je a kolik jich celkem je", "[of UWB](): 5 or 9; [outdoors]() the band of 2.4 GHz, 66, in MHz over 2400": "[kanál UWB](): 5 nebo 9; [venku]() pásmo na 2,4 GHz, 66, v MHz nad 2400",
    "cells": "články", "how full they are, in hundredths": "jak jsou plné, v setinách",
    "off by itself": "samo se vypne", "after how many hours [it goes off](); 0 at once, 255 never": "po kolika hodinách [se vypne](); 0 hned, 255 nikdy",
    "explosives, the hand transmitter and the flag 12, guns 255, the suit and the tower not decided": "výbušniny, odpalovač a vlajka 12, zbraně 255, oblek a věž není rozhodnuto",
    "off without a number": "vypne se bez čísla", "after how many minutes [it goes off]() when the ceiling has not taken it in": "po kolika minutách [se vypne](), když ji strop nepřijal",
    "asleep": "usne", "after how many minutes [it falls asleep](): a gun without a wrist, a hand transmitter without a press": "po kolika minutách [usne](): zbraň bez zápěstí, odpalovač bez stisknutí",
    "armed blink": "bliknutí odjištěné", "how many seconds between [the red LED's]() blinks when it is armed; 0 dark": "kolik vteřin je mezi bliknutími [červené LED](), když je odjištěná; 0 nesvítí",
    "beacon": "maják", "how many seconds between the blinks of [the white LED]() on its head; 0 off": "kolik vteřin je mezi bliknutími [bílé LED]() na hlavě věže; 0 vypnuto",
    "motor": "motorek", "when [it shakes]()": "kdy [vibruje]()", "beeper": "pípák", "when [it beeps]()": "kdy [pípá]()",
    "glow": "svit", "how strongly [the flag shines](), in hundredths; 0 dark": "jak silně [vlajka svítí](), v setinách; 0 nesvítí",
    "armed": "odjištěná", "0 it does nothing, 1 it is armed, 2 it has gone off; the tower is armed from afar and shoots at whoever it has [in its sight](), the others by hand": "0 nic nedělá, 1 je odjištěná, 2 vybuchla; věž se odjišťuje na dálku a střílí na každého, koho má [na mušce](), ostatní se odjišťují rukou",
    "burst": "dávka", "how many shots [a burst]() has at the most, 0 as long as the trigger is held; not in the sniper rifle": "kolik ran má [dávka]() nejvýš, 0 dokud se drží spoušť; odstřelovací puška ji nemá",
    "burst pace": "rychlost dávky", "how many shots a second in it: 8, two codes each, or 16, one code each": "kolik ran za vteřinu: 8, každá dva kódy, nebo 16, každá jeden kód",
    "wait": "čekání", "how many tenths of a second between two shots": "kolik desetin vteřiny je mezi dvěma ranami",
    "reach": "dosah", "how many metres far it shoots, 14 at the most": "na kolik metrů střílí, nejvýš 14",
    "head's current": "proud hlavy", "above how many tenths of an ampere the base [switches the head off](), 55 at the most; the fuse holds 6 A by itself": "nad kolika desetinami ampéru podstavec [vypne hlavu](), nejvýš 55; pojistka sama drží 6 A",
    "servo current": "proud serva", "head fault": "porucha hlavy",
    "1 [the head has been switched off]() for its current and runs again; the tower reports it by itself and is no more armed; 0 written clears it": "1 [hlava byla kvůli proudu vypnutá]() a zase běží; věž to sama ohlásí a už není odjištěná; zápis 0 to smaže", "above how many tenths of an ampere [a servo]() is switched off, 22 at the most; the start of a servo is not counted": "nad kolika desetinami ampéru se [servo]() vypne, nejvýš 22; rozběh serva se nepočítá",
    "bolt": "závěr", "the sniper rifle: how many tenths of a second [its bolt]() is held at the end": "odstřelovací puška: kolik desetin vteřiny se [závěr]() drží vzadu",
    "light": "světlo", "how strongly it shines, in hundredths, if it shines": "jak silně svítí, v setinách, pokud svítí",
    "without its wrist": "bez zápěstí", "how many seconds [it shoots on]() when it does not hear it": "kolik vteřin [střílí dál](), když ho neslyší",
    "who takes it": "kdo ji vezme", "[whose hand may have it](), 4 bytes: whom it lets, added up, 1 a player, 2 a team, 4 a role, 8 anybody; then which player, which team and which role": "[čí ruka ji smí mít](), 4 bajty: koho pustí, sečteno, 1 hráče, 2 tým, 4 roli, 8 kohokoliv; pak který hráč, který tým a která role",
    "shots": "rány", "how many it has fired since the match began": "kolikrát vystřelila od začátku hry",
    "codes of a shot": "kódů na ránu", "how many of [the two codes of a shot]() have to come for a hit: 2 both, 1 one of them is enough": "kolik ze [dvou kódů rány]() musí přijít, aby to byl zásah: 2 oba, 1 stačí jeden",
    "delay": "zpoždění", "after how many tenths of a second it goes off: the grenade since its lever is let go, the pressure mine since [the foot leaves it](); 0 at once": "po kolika desetinách vteřiny vybuchne: granát od puštění páky, nášlapná mina od chvíle, kdy [z ní noha sejde](); 0 hned",
    "the mine 20, the grenade not decided": "mina 20, granát není rozhodnuto",
    "tilt": "náklon", "the mines, the charge: by how many degrees [it may be tilted](); 0 it does not watch": "miny a nálož: o kolik stupňů [se smí naklonit](); 0 nehlídá",
    "lying still": "klid", "the mines, the charge: how many seconds it has to lie still before it watches": "miny a nálož: kolik vteřin musí ležet v klidu, než začne hlídat",
    "who makes it safe": "kdo ji zajistí", "the mines, the charge: [whose hand](), as in who arms it; where no player and no team is given, those of whoever armed it": "miny a nálož: [čí ruka](), stejně jako u toho, kdo ji odjistí; když není daný hráč ani tým, platí ti od toho, kdo ji odjistil",
    "who armed it, and a pyrotechnician": "kdo ji odjistil, a pyrotechnik",
    "a stranger's pin": "cizí kolík", "the mines, the charge: 0 nothing, 1 it goes off": "miny a nálož: 0 nic, 1 vybuchne",
    "who arms it": "kdo ji odjistí", "[whose hand](), 4 bytes: whom it lets, added up, 1 a player, 2 a team, 4 a role, 8 anybody; then which player, which team and which role": "[čí ruka](), 4 bajty: koho pustí, sečteno, 1 hráče, 2 tým, 4 roli, 8 kohokoliv; pak který hráč, který tým a která role",
    "armed by": "odjistil ji", "the number of the player at whose hand it was armed": "číslo hráče, v jehož ruce se odjistila",
    "go off": "odpálit", "the charge: in which cycle; all the charges of a set at once": "nálož: ve kterém cyklu; všechny nálože jedné sady naráz",
    "pressed": "stisknuto", "1 its firing button is pressed: set off the charges of my set": "1 odpalovací tlačítko je stisknuté: odpal nálože mojí sady",
    "turning speed": "rychlost otáčení", "how fast it turns and tilts, in hundredths of what the servos can": "jak rychle se otáčí a naklání, v setinách toho, co serva umí",
    "reaction": "reakce", "how many tenths of a second from finding a player until it begins to turn; 0 at once": "kolik desetin vteřiny uplyne od nalezení hráče, než se začne otáčet; 0 hned",
    "cleverness": "chytrost", "[how the tower thinks](): 0 aims at where the player is, 1 at where he will be, 2 also waits for him behind a partition": "[jak věž přemýšlí](): 0 míří tam, kde hráč je, 1 tam, kde bude, 2 na něj i čeká za přepážkou",
    "look round": "rozhlédnout se", "1 written: it makes [the map of the partitions](); read: 0 it has none, 1 it is making it, 2 it has it": "zápis 1: udělá si [mapu přepážek](); čtení: 0 nemá ji, 1 právě ji dělá, 2 má ji", "0 after every switching on": "0 po každém zapnutí",
    "guarded direction": "hlídaný směr", "the middle of what it guards, 0 to 359 degrees from the mark on its base": "střed toho, co hlídá, 0 až 359 stupňů od značky na podstavci",
    "guarded width": "hlídaná šířka", "how wide it guards, in degrees; 360 all round": "jak široko hlídá, ve stupních; 360 dokola",
    "servo fault": "porucha serva", "[a servo that jams]() is switched off: 0 none, 1 the turning, 2 the tilt, 3 both; the tower reports it by itself and is no more armed; 0 written switches the servos on": "[servo, které se zasekne](), se vypne: 0 žádné, 1 otáčení, 2 náklon, 3 obě; věž to sama ohlásí a už není odjištěná; zápis 0 serva zase zapne",
    "servo hard": "servo jde ztuha", "a servo that [takes more current or turns more slowly]() than it should but still runs: 0 none, 1 the turning, 2 the tilt, 3 both; the tower reports it by itself": "servo, které [bere víc proudu nebo se otáčí pomaleji](), než má, ale ještě běží: 0 žádné, 1 otáčení, 2 náklon, 3 obě; věž to sama ohlásí",
    "zero": "nula", "1 written: where [the servos]() stand now is their zero, and they keep it": "zápis 1: kde [serva]() právě stojí, tam mají nulu a pamatují si ji",
    "role": "role", "1 to 16; what it means, knows [the server]() alone": "1 až 16; co znamená, ví jen [server]()",
    "team": "tým", "which one, 0 none": "který, 0 žádný",
    "forbidden": "zakázáno", "added up: 1 the gun of the left hand, 2 of the right, 4 the left arm with its wrist, 8 the right one, 16 the whole suit": "sečteno: 1 zbraň v levé ruce, 2 v pravé, 4 levá ruka i se zápěstím, 8 pravá, 16 celý oblek",
    "in his hands": "v rukách", "the codes of the guns in the left and in the right hand, 0 none": "kódy zbraní v levé a v pravé ruce, 0 žádná",
    "light round about": "světlo v okolí", "by LTR-329ALS-01; the suit tells it to its guns": "měří LTR-329ALS-01; oblek ho řekne svým zbraním",
    "warmth": "teplota", "in degrees, where [the thermometer]() is fitted": "ve stupních, kde je osazený [teploměr]()",
    "place by GPS": "poloha z GPS", "no data": "bez dat", "[outdoors](): the latitude and the longitude, 4 bytes each, in ten-millionths of a degree; the height, 2, in tenths of a metre; how far off it may be, 1, in tenths of a metre; the last byte of the cycle": "[venku](): zeměpisná šířka a délka, každá 4 bajty, v desetimiliontinách stupně; výška, 2, v desetinách metru; o kolik může být vedle, 1, v desetinách metru; poslední bajt cyklu",
    "moved": "pohnuto", "1 somebody has moved it": "1 někdo s ní pohnul",
    "match": "hra", "1 it begins, 0 it ends; then the number of the cycle from which that holds": "1 začíná, 0 končí; pak číslo cyklu, od kterého to platí",
    "hit": "zásah", "who shone, or who was hit if the suit shines; which parts of the body, a bit each; the part that got the most, 3 bits, and how strong the light was, 5; the last byte of the cycle": "kdo svítil, nebo koho trefili, když svítí oblek; které části těla, každá jeden bit; část, která dostala nejvíc, 3 bity, a jak silné bylo světlo, 5 bitů; poslední bajt cyklu",
    "hits of all": "zásahy všech", "[the list]() that the ceiling says: who, whom, which parts, the last byte of the cycle, four bytes each": "[seznam](), který říká strop: kdo, koho, které části, poslední bajt cyklu, každý zásah čtyři bajty",
    "cycle": "cyklus", "[what every cycle begins with]()": "[čím začíná každý cyklus]()",
    "carried by": "nese ji", "the number of the player whose wrist is the nearest, 0 nobody": "číslo hráče, jehož zápěstí je nejblíž, 0 nikdo",
    "at home": "doma", "1 it stands in its stand": "1 stojí ve svém stojanu",
    "whose": "čí je", "whose flag it is, the number of the team": "čí je vlajka, číslo týmu",
}  # fmt: skip
LINK = re.compile(r"\]\(([^)\s]*)\)")
TONGUES = {  # the cells, what is not here, the registers, "Not here"
    "cs": (PARTS, WITHOUT, REGISTERS, "Tady není"),
    "ru": (russky.PARTS, russky.WITHOUT, russky.REGISTERS, "Здесь нет"),
}
missing = []


def word(s, book=PARTS):
    """A cell in the other tongue: the targets of its links stay as they are."""
    key, targets = LINK.sub("]()", s), iter(LINK.findall(s))
    if key not in book:
        if re.search(r"[a-z]{3}", key) and not re.match(r"^[A-Z][\w ,/µΩ×.:-]*$", key):
            missing.append(key)
        return s
    return re.sub(r"\]\(\)", lambda _: f"]({next(targets)})", book[key])


def table(body, tongue):
    """A list of parts or of blinks that parts.py has written, in the other tongue."""
    book, without, _registers, not_here = TONGUES[tongue]
    rows, _, rest = body.partition("\n\n**Not here:** ")
    out = []
    for line in rows.split("\n"):
        cells = line.strip().strip("|").split(" | ") if line.startswith("|") else None
        out.append(line if not cells or set(line) <= set("|-") else "| " + " | ".join(word(c.strip(), book) for c in cells) + " |")
    if rest:
        what = " ".join(rest.split()).rstrip(".")
        if what not in without:
            missing.append(what)
        out += ["", *textwrap.wrap(f"**{not_here}:** {without.get(what, what)}.", 100)]
    return "\n".join(out)


def slugs(path):
    s = re.sub(r"```.*?```", "", open(os.path.join(ROOT, path), encoding="utf-8").read(), flags=re.S)
    plain = (re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h) for h in re.findall(r"^#+ (.*)$", s, re.M))
    return [re.sub(r"[^\w\- ]", "", h).strip().lower().replace(" ", "-") for h in plain]


def other(path, tongue):
    a, b = os.path.splitext(path)
    return f"{a}.{tongue}{b}"


def local(text, page, tongue):
    """The links of a page, turned to the pages and pictures of its tongue; `page`: its English one, from the root."""
    here = os.path.dirname(page)

    def turn(target):
        if re.match(r"[a-z]+:", target) or f".{tongue}." in target:
            return target
        path, _, mark = target.partition("#")
        full = os.path.normpath(os.path.join(here, path)) if path else page
        if not re.search(r"\.(md|svg|png)$", full) or not os.path.exists(os.path.join(ROOT, other(full, tongue))):
            return target
        if mark:
            old, new = slugs(full), slugs(other(full, tongue))
            if mark in old:  # one that is not there any more is turned already
                mark = new[old.index(mark)]
        return (other(path, tongue) if path else "") + (f"#{mark}" if mark else "")

    turned = LINK.sub(lambda m: f"]({turn(m[1])})", text)
    return turned.replace(f"[English]({os.path.basename(other(page, tongue))})", f"[English]({os.path.basename(page)})")


def pages():
    for path in sorted(glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)):
        page = os.path.relpath(path, ROOT)
        if not page.startswith(ALONE) and not re.search(r"\.(cs|ru)\.md$", page):
            yield page


if __name__ == "__main__":
    bad = False
    for page, tongue in ((p, t) for p in pages() for t in TONGUES):
        its = other(page, tongue)
        if not os.path.exists(os.path.join(ROOT, its)):
            print(f"{its} is missing")
            bad = True
            continue
        if page != "README.md" and len(slugs(page)) != len(slugs(its)):
            print(f"{its}: {len(slugs(its))} headings, {page} has {len(slugs(page))}")
            bad = True
            continue
        path = os.path.join(ROOT, its)
        old = open(path, encoding="utf-8").read()
        new = local(old, page, tongue)
        if new != old:
            if "--check" in sys.argv:
                print(f"{its}: a link leads to an English page")
                bad = True
            else:
                open(path, "w", encoding="utf-8").write(new)
    sys.exit(1 if bad else 0)

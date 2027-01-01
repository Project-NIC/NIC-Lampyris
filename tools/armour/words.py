"""The words of the pictures of the armour in English. The scripts hold them in Czech; here every one has its English, and
a word that is missing stops the script, so nothing Czech slips through. With --cs on the command line they stay Czech, with --ru they are
Russian, from words_ru.py.
"""

import re
import sys

import words_ru

CZECH = "--cs" in sys.argv
if CZECH:
    sys.argv.remove("--cs")
RUSSIAN = "--ru" in sys.argv
if RUSSIAN:
    sys.argv.remove("--ru")
EN = {
    # electronics.py, the links
    "Sedm linek, na každé části těla jeden procesor": "Seven links, one processor on every part of the body",
    "procesor ruky je v předloktí a procesor nohy v bérci, tedy uprostřed; sousední díly k němu vedou svůj kabel": "the processor of an arm is in the forearm, that of a leg in the shin, in the middle; the pieces beside it have a cable to it",
    "hlavní jednotka na zádech": "the main unit on the back",
    "napájení a nabíjení, sama žádná čidla nečte": "the supply and the charging, it reads no sensors itself",
    "články na opasku": "the cells on the belt",
    "levá ruka": "left arm", "pravá ruka": "right arm", "levá noha": "left leg", "pravá noha": "right leg",
    "hlava": "head", "hruď": "chest", "záda": "back", "přilba": "the helmet", "nákrčník": "the neck guard",
    "předloktí s loktem": "forearm", "nadloktí s ramenem": "upper arm", "rukavice": "glove",
    "bérec s kolenem": "shin", "stehno": "thigh", "bota": "boot",
    "hruď, břicho, boky": "chest, belly, sides", "pod pasem": "below the belt", "záda a žebra": "back and ribs", "bedra": "loins",
    "E73: zbraň": "E73: the gun", "ISP3080: UWB": "ISP3080: UWB",
    "u svítícího obleku je zapojení stejné, jen mají pláty na hranách LED": "on a suit that shines it is the same, only the plates have LEDs on their edges",
    "linka: napájení, data tam, data zpět, časový puls": "a link: supply, data there, data back, the PPS",
    "kabel dílu: čidla, 3,3 V a zem; u svítícího obleku i proud pro LED": "a piece's cable: sensors, 3.3 V, ground; the LEDs' current too, if the suit shines",
    "kabel k článkům": "the cable to the cells",
    "číslo u čáry je počet žil; rádio visí na procesoru svého dílu, vlastní kabel do hlavní jednotky nemá": "the number at a line says how many wires; a radio hangs on the processor of its part and has no cable of its own to the main unit",
    "časový puls: jeden budič THVD1424 v přilbě, jeho pár jde linkami do hvězdy v hlavní jednotce; přijímač THVD1424 je v ní a na ostatních šesti deskách": "the PPS: one driver THVD1424 in the helmet, its pair goes by the links to a star in the main unit; a receiver THVD1424 is there and on the other six boards",
    # electronics.py, the inside of an arm
    "Uvnitř jedné ruky": "Inside an arm",
    "deska v předloktí je v obou případech stejná; když oblek svítí, osadí se navíc měnič, ovladač a tranzistor. Noha je stejná, jen bez rádia.": "the board in the forearm is the same either way; if the suit shines, a converter, a driver and a transistor are fitted too. A leg is the same without the radio.",
    "oblek má čidla, svítí zbraň": "the suit has sensors, the gun shines",
    "oblek svítí a výbuchy přijímá": "the suit shines and sees the blasts",
    "deska v předloktí": "the board in the forearm",
    "TPS62933 a TPS7A2033: 3,3 V": "TPS62933, TPS7A2033: 3.3 V",
    "THVD1424: přijímač hodin": "THVD1424: hears the PPS",
    "řídí LED a čte výbuchy": "drives the LEDs, reads blasts",
    "E73: rádio, LED": "E73: radio, LED", "motorek": "motor",
    "napětí nastavuje procesor": "the processor sets the voltage",
    "TPS62933: proud pro LED": "TPS62933: the LEDs' supply", "UCC27517: ovladač": "UCC27517: the driver", "AO3400A: jeden tranzistor": "AO3400A: one transistor",
    "celá ruka bliká naráz,": "the whole arm blinks at once,", "proto stačí od každého jeden": "so one of each is enough",
    "místo pro měnič, ovladač": "room for the converter, the", "a tranzistor LED,": "driver and the transistor,", "neosazené": "not fitted",
    "z hlavní jednotky": "from the main unit",
    "napájení 2": "supply 2", "data tam 2": "data there 2", "data zpět 2": "data back 2", "hodiny 2": "PPS 2",
    "nadloktí": "upper arm", "LED": "LED", "TSDP34156": "TSDP34156",
    "LED 6": "LEDs 6", "3,3 V a zem 2": "3.3 V, ground 2", "na LED 6, prázdné": "for LEDs 6, empty",
    "Hodiny z přijímače jdou na procesor i na rádio. Zbraň má přesný čas sama, ze stropu.": "From the receiver the PPS goes to the processor and to the radio. The gun has the exact time itself, from the ceiling.",
    "linka; i mezi procesorem a rádiem je sériová linka": "a link; a serial line to the radio too", "kabel dílu": "a piece's cable", "jen u svítícího obleku": "only if the suit shines",
    "číslo u čáry je počet žil": "the number at a line: how many wires",
    # electronics.py, the head that reads
    "Hlava pušky, která čte svítící oblek": "The head of a gun that reads a suit that shines",
    "tubus se dvěma čočkami je stejný jako u pušky, která svítí; v ohnisku je místo LED fotodioda PIN": "the tube with two lenses is the same as in a gun that shines; in place of the LED is a PIN photodiode",
    "dvě čočky": "two lenses", "stejné jako vždy": "the same as ever", "34,5 a 16,5 mm": "34.5 and 16.5 mm", "tubus": "the tube",
    "filtr 940 nm": "a filter of 940 nm", "pustí jen naše světlo": "only our light passes", "a dírka 1,6 mm": "and a hole of 1.6 mm", "CBP940": "CBP940",
    "fotodioda PIN": "PIN photodiode", "světlo na proud": "light to current", "předpětí přes 680 kΩ": "bias by 680 kΩ", "VBPW34FAS": "VBPW34FAS",
    "zesilovač": "amplifier", "proud na napětí": "current to voltage", "1 MΩ, vazba 1,5 nF": "1 MΩ, coupled by 1.5 nF", "OPA2365": "OPA2365",
    "převodník 16 bitů": "converter, 16 bits", "16 vzorků na bit": "16 looks a bit", "304 640 za vteřinu": "304 640 a second", "ADS8864": "ADS8864",
    "procesor": "processor", "drží tři rámce": "keeps three frames", "a hledá v nich řadu": "and looks for the code", "STM32H523": "STM32H523",
    "rádio zbraně": "the gun's radio", "komu a kam": "whom and where",
    "Procesor si ze vzorků udělá jedničky a nuly, najde start a stop a bit mezi nimi řekne část těla.": "The processor finds the start and the stop in the looks, and the bit between them says the part of the body.",
    "Kdo je zasažený, řekne okno. Přesný čas dostává od rádia zbraně jedním drátem.": "Who is hit, says the window. It gets the exact time from the gun's radio by one wire.",
    "Druhá půlka zesilovače drží střed napájení 1,65 V. Tmavé bity ukazují světlo okolo a procesor ho odečte.": "The other half of the amplifier holds the middle of the supply, 1.65 V. The dark bits show the light round about and the processor takes it off.",
    # attach.py
    "Jak pláty drží na pružném overalu": "How the plates hold on the elastic overall",
    "řez plátem; světlo svítí nahoru, tělo je dole": "a plate cut across; the light goes up, the body is below",
    "1. cvoky": "1. studs", "plát se na overal nacvakne": "the plate snaps on the overall",
    "plát jde sundat a vyměnit": "the plate comes off and can be changed", "overal jde vyprat": "the overall can be washed", "dá se vyrobit doma": "it can be made at home", "cvok nesmí tlačit do těla": "a stud must not press the body", "na první obleky": "for the first suits",
    "2. navařený v bodech": "2. welded in points", "ultrazvukem, jen v několika místech": "by ultrasound, only in a few places",
    "tenké a rovné, nic netlačí": "thin and flat, nothing presses", "bílá vrstva zůstane celá": "the white layer stays whole", "plát už nejde sundat": "the plate does not come off any more", "chce stroj": "wants a machine", "pro velkou výrobu": "for a series",
    "3. sendvič s lemem": "3. a sandwich with a hem", "látka je součást plátu a kouká 10 cm ven": "the cloth is a part of the plate, 10 cm stand out",
    "oblek se z dílů sešije": "the suit is sewn of the pieces", "nic neprochází plátem": "nothing goes through the plate", "po rozbití se díl vypárá": "a broken piece is unpicked", "chce lis a šicí dílnu": "wants a press and a sewing shop",
    "tady se díly sešijí po obou stranách": "here the pieces are sewn together, on both sides",
    "cvoky jsou jen na pár místech bílé strany": "the studs are only in a few places of the white side", "body jsou jen na pár místech bílé strany": "the points are only in a few places of the white side", "látka je na bílé straně": "the cloth is on the white side",
    # clock.py
    "Jedny hodiny pro celý oblek": "One clock for the whole suit",
    "přilba posílá jeden puls na každý bit, 19 040 za vteřinu; široký puls říká: teď začíná rámec tohohle hráče": "the helmet gives a pulse for every bit, 19 040 a second; a wide one says: now the frame of this player begins",
    "tma": "dark", "start": "start", "část": "part", "stop": "stop", "hodiny (PPS)": "the clock (PPS)", "široký": "wide",
    "co vidí puška": "what the gun sees", "míří na levou ruku": "aimed at the left arm",
    "Každý procesor jen počítá pulsy od konce širokého a rozsvítí tři bity: start, ten svůj a stop.": "Every processor only counts the pulses from the end of the wide one and lights three bits: the start, its own and the stop.",
    "Puška vidí rozsvícený bit 6, a to je levá ruka. Kdo to je, pozná podle okna: každý oblek má široký puls jindy.": "The gun sees bit 6 lit, and that is the left arm. Who it is, it knows by the window: every suit has its wide pulse at another time.",
    "Od jednoho širokého pulsu k druhému je jich vždycky 1190. Když to nesedí, procesor jede dál podle svého krystalu a počká na další široký.": "From one wide pulse to the next there are always 1190. If not, the processor goes on by its own crystal and waits for the next wide one.",
    "Rámec trvá 0,58 ms a jeden bit 52,5 µs. Zařízení svítí za obleky, dvakrát pomaleji: na jejich bit připadnou dva pulsy.": "The frame lasts 0.58 ms and a bit 52.5 µs. The devices shine after the suits, twice as slowly: a bit of theirs takes two pulses.",
    # plate.py
    "Jeden plát pro oba způsoby": "One plate for both ways",
    "světlo v něm jde oběma směry: LED z hran ho rozsvítí, nebo čidla uvidí, co na něj padne": "light goes both ways in it: LEDs on its edges make it glow, or its sensors see what falls on it",
    "řez plátem": "a plate cut across", "svítí oblek": "the suit shines", "svítí puška": "the gun shines",
    "nahoře nátěr, který pustí infračervené": "above, a paint that passes infrared", "černý nebo maskáčový": "black or a camouflage",
    "matný z obou stran už od výroby, ne od spreje": "matt on both sides as it is made, not by a spray",
    "dole a na hranách bílý nástřik": "below and on the edges, white paint", "odráží světlo zpátky; nepřijde do důlků a na hrany s LED": "sends the light back; not in the pockets, not on the edges with LEDs",
    "pásek s LED, jen když svítí oblek, na dvou rovných hranách": "a strip with LEDs, only if the suit shines, on two straight edges",
    "důlky: vrták 5,1 mm se špičkou 118°, 2,5 mm hluboko, stěna zůstane matná": "pockets: a drill of 5.1 mm with a tip of 118°, 2.5 mm deep, the wall stays matt",
    "plát shora, když svítí oblek": "a plate from above, if the suit shines", "kraje svítí, střed je tmavší": "the edges shine, the middle is darker", "zbrani to nevadí, vidí kus velký jako dlaň": "the gun does not mind, it sees a piece as large as a palm",
    "svítí puška, jeden kód": "the gun shines, one code", "ran pozná správnou část těla": "shots find the right part of the body",
    # plates.py
    "ruka": "arm", "Ruka jako u staré zbroje": "An arm as in old armour",
    "tři pláty dokola, otevírají se na vnitřní straně; loket kryje miska na páscích": "three plates round it, opened on the inner side; a cup on straps covers the elbow",
    "celá ruka zvenku": "the whole arm from outside", "nadloktí: 3 pláty": "upper arm: 3 plates", "předloktí: 3 pláty": "forearm: 3 plates", "miska": "elbow", "lokte": "cup",
    "dva pásky nad loktem a dva pod ním: ruka se ohne a miska jede s ní": "two straps above the elbow and two below: the arm bends and the cup goes with it",
    "Proč je to dobré:": "What it is good for:", "· nic se nenavléká přes ruku": "· nothing is drawn over the hand", "· sedne na tlustou i tenkou ruku": "· fits a thick arm and a thin one", "· loket zůstane volný": "· the elbow stays free",
    "řez předloktím": "a forearm cut across", "zavřené": "closed", "otevřené": "open",
    "kloub": "a hinge", "dva na každém dílu, plát se na něm odklopí": "two on every piece, the plate opens on it", "zámek na vnitřní straně": "a lock on the inner side", "dva až tři po délce": "two or three along it",
    "čidla": "sensors", "v důlcích zespodu, v každém plátu tři po délce, na dílu devět": "in pockets from below, three along every plate, nine on a piece",
    "plát": "a plate", "matný plast 5 mm, zvenku černý, zespodu a na hranách bílý": "matt plastic of 5 mm, black outside, white below and on its edges",
    "každý plát má jeden konektůrek, tady o 7 kontaktech": "every plate has one small connector, here of 7 contacts", "čidla 3, jejich napájení 2, LED 2; když svítí zbraň, ty dva zůstanou prázdné": "3 sensors, their supply 2, LEDs 2; if the gun shines, those two stay empty",
    "Lýtko a stehno jsou stejné: tři pláty dokola a přes koleno miska na páscích. Drátky mezi pláty vedou přes klouby.": "The shin and the thigh are the same: three plates round and a cup on straps over the knee. The wires between the plates go over the hinges.",
    "Zavřené pláty obejmou ruku celou, takže vnitřní strana už není slepá.": "Closed, the plates go all round the arm, so its inner side is covered too.",
    # slots.py
    "Jeden cyklus světla: 62,5 ms, šestnáctkrát za sekundu": "One cycle of the light: 62.5 ms, sixteen times a second",
    "každý má svoje okénko, čas všem dává UWB, nikdy nesvítí dva naráz": "everybody has a window of his own, UWB gives the time to all, no two ever shine at once",
    "Když svítí pušky": "If the guns shine", "85 stejných okének po 7 bitech: 7 × 16 × 85 = 9 520 za sekundu": "85 equal windows of 7 bits: 7 × 16 × 85 = 9 520 a second",
    "Když svítí obleky": "If the suits shine", "oblek svítí dvakrát rychleji, jeho 11 bitů zabere místo pěti a půl": "a suit shines twice as fast, its 11 bits take the room of five and a half",
    "rychlost 9 520": "speed 9 520", "rychlost 19 040": "speed 19 040",
    "Poměr si zvolíte před zápasem a UWB ho řekne všem: 16 hráčů a 69 zařízení, nebo 53 a 32, když svítí pušky; s obleky 72 a 43.": "The ratio is chosen before a match and UWB tells it to all: 16 players and 69 devices, or 53 and 32, if the guns shine; with the suits 72 and 43.",
    "Člověk: 11011": "A person: 11011", "vystřelila puška": "a gun has fired", "Zařízení: 11101": "A device: 11101", "granát, mina, nálož, věž": "a grenade, a mine, a charge, a tower",
    "l. ruka": "left arm", "p. ruka": "right arm", "l. noha": "left leg", "p. noha": "right leg", "začátek": "start", "konec": "stop",
    "Oblek, když svítí: 11 bitů": "A suit, if it shines: 11 bits", "začátek a konec svítí celý oblek, mezi tím jedna část těla po druhé; čte ho puška a věž": "the start and the stop light the whole suit, between them one part of the body after another; a gun and a tower read it",
    "Zařízení čtou čidla na obleku, ať svítí kdokoli. Čí to zařízení je, ví hra.": "The devices are read by the sensors of the suit, whoever shines. Whose a device is, knows the game.",
    "Spočítáno, nic není změřené.": "Calculated, nothing is measured.",
    # strip.py
    "Pásek na suchý zip": "A strip on hook and loop", "středně tuhý, ohnutý za tepla podle těla; vycvaknout konektor, strhnout, overal vyprat": "medium stiff, bent hot to the body; unclip the connector, tear it off, wash the overall",
    "břicho shora": "the belly from above", "tělo": "the body", "konektor": "connector", "jeden pásek = tři pláty po 12 cm vedle sebe, jeden konektor": "a strip = three plates of 12 cm side by side, one connector", "každý plát má na zádech svůj suchý zip": "every plate has hook and loop of its own at its back",
    "pásky nad sebou, řez z boku": "strips over each other, cut from the side", "plát je z jednoho kusu, nic nepřečnívá": "a plate is one piece, nothing stands out", "ohýbá se pružný overal mezi pásky": "the elastic overall between the strips bends",
    "nátěr nahoře": "the paint above", "černý nebo maskáčový, pustí infračervené": "black or a camouflage, passes infrared", "matný plast 5 mm": "matt plastic, 5 mm", "matný z obou stran od výroby, z jednoho kusu": "matt on both sides as it is made, one piece",
    "čidla v důlcích": "sensors in pockets", "uprostřed dvě, v bocích po jednom, ať svítí kdokoli": "two in the middle, one at each side, whoever shines", "jen když svítí oblek, a jen na rovných koncích": "only if the suit shines, only on the straight ends",
    "bílý nástřik dole": "white paint below", "odráží světlo zpátky do plátu": "sends the light back into the plate", "suchý zip": "hook and loop", "háčky na pásku, smyčky na overalu": "the hooks on the strip, the loops on the overall",
    "pružný overal": "the elastic overall", "jde sundat a vyprat": "comes off and can be washed", "jeden na pásek": "one a strip",
    "Na rukou a nohou zůstávají tři pláty dokola, také ohnuté za tepla; LED jsou na jejich rovných hranách po délce.": "On the arms and the legs there are three plates round, bent hot too; their LEDs are on the straight edges along them.",
    # turned.py
    "Devět čidel na ruce: v řadách, nebo natočená": "Nine sensors on an arm: in line, or turned", "čidel je v obou případech devět, tři po obvodu a tři na délku; mění se jen natočení druhé a třetí trojice": "nine sensors either way, three round and three along; only how the second and the third three are turned differs",
    "ruka zepředu": "the arm from the front", "plné čidlo je na naší straně": "a full one is on our side", "řez rukou": "cut across", "kam čidla koukají": "where the sensors look", "barva je trojice": "a colour is a three", "střela zepředu": "a shot from the front",
    "v řadách za sebou": "in line", "nejbližší čidlo je až 60° stranou, dosáhne na 35 %": "the nearest sensor is up to 60° aside, it reaches 35 %", "na 20 m z téhle strany: ztracená každá rána": "at 20 m from this side: every shot is lost",
    "každá trojice pootočená o 40°": "every three turned by 40°", "nejbližší čidlo je nejvýš 20° stranou, dosáhne na 84 %": "the nearest sensor is 20° aside at the most, it reaches 84 %", "na 20 m z kterékoli strany: ztracená žádná": "at 20 m from any side: none is lost",
    "Hlaveň se dvěma čočkami. Kreslené a počítané pro pušku s dosahem 50 m a ruku krytou dokola; nic není změřené. Do 10 m chytí skoro každou ránu obě uspořádání.": "A barrel with two lenses. Drawn and calculated for a rifle that reaches 50 m and an arm covered all round; nothing is measured. Up to 10 m both catch nearly every shot.",
}  # fmt: skip
SENSORS = r"(\d+) čid(?:lo|la|el)"
RULES = [  # what has a number in it
    (rf"^{SENSORS}$", r"\1 sensors"),
    (rf"^čte {SENSORS}$", r"reads \1 sensors"),
    (rf"^a {SENSORS} výbuchů$", r"and \1 for the blasts"),
    (rf"^předloktí: {SENSORS}$", r"forearm: \1 sensors"),
    (rf"^předloktí: LED a {SENSORS} výbuchů$", r"forearm: LEDs, \1 sensors"),
    (r"^čidla až (\d+)$", r"sensors up to \1"),
    (r"^Kabel dílu je v obou případech stejný, (\d+) žil\. Do rukavice vede přes zápěstí, do nadloktí přes loket\.$", r"A piece's cable is the same either way, \1 wires. To the glove it goes over the wrist, to the upper arm over the elbow."),
    (r"^(\d+) procesorů  ·  (\d+) linek  ·  (\d+) kabelů dílů  ·  44 plátů  ·  (\d+) čidel$", r"\1 processors  ·  \2 links  ·  \3 cables of pieces  ·  44 plates  ·  \4 sensors"),
    (r"^jeden kus čirého akrylu, (\d+) mm$", r"one piece of clear acrylic, \1 mm"),
    (r"^(\d+) ze 100$", r"\1 of 100"),
    (r"^jinou část (\d+), nic (\d+)$", r"another part \1, nothing \2"),
    (r"^Spočítáno pro plát široký 12 cm, silný (\d+) mm a nátěr, který pustí 90 % infračerveného\. Nic není změřené\.$", r"Calculated for a plate 12 cm wide, \1 mm thick, and a paint that passes 90 % of infrared. Nothing is measured."),
    (r"^(\d+) hráčů$", r"\1 players"), (r"^(\d+) obleků$", r"\1 suits"), (r"^(\d+) zařízení$", r"\1 devices"),
    (r"^(\d+\.)$", r"\1"),
]  # fmt: skip


def russian(s):
    if s in words_ru.RU:
        return words_ru.RU[s]
    part = re.fullmatch(rf"(.+): {SENSORS}", s)
    if part and part[1] in words_ru.RU:
        return f"{words_ru.RU[part[1]]}: {part[2]}"  # the word for the sensors would touch the next
    for rule, to in words_ru.RULES:
        if re.match(rule, s):
            return words_ru.many(re.sub(rule, to, s))
    if re.fullmatch(r"[A-Z0-9:, ]+", s):
        return s
    sys.exit(f"words_ru.py has no Russian for: {s}")


def say(s):
    if CZECH or not re.search(r"[^\W\d_]{2}", s):
        return s
    if RUSSIAN:
        return russian(s)
    if s in EN:
        return EN[s]
    part = re.fullmatch(rf"(.+): {SENSORS}", s)
    if part and part[1] in EN:
        return f"{EN[part[1]]}: {part[2]} sensors"
    for rule, to in RULES:
        if re.match(rule, s):
            return re.sub(rule, to, s)
    if re.fullmatch(r"[A-Z0-9:, ]+", s):
        return s
    sys.exit(f"words.py has no English for: {s}")

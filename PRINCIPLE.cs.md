<div align="center">

# Princip

**Jak Lampyris funguje: jedna deska pro každý druh věci a co a kdy říká světlo.**

↑ [Lampyris](README.cs.md)

</div>

---

## Pravidlo návrhu

**Každý druh má jednu desku:** všechny zbraně jednu, všechny výbušniny s odpalovačem a vlajkou
druhou. Co ta věc je, ví její program podle nastavení. Všechny obleky mají jeden obvod a napájení je
jedno pro všechno; jen [věž](tower/README.cs.md) má třetí článek a vlastní desky. Každá věc má přitom
svou složku s vlastním obrázkem a na něm celý obvod. **Šedé je to, co má věc společné s ostatními,
žluté to, co má jen ona nebo co používá po svém;** co je v čárkovaném rámečku, není rozhodnuté,
co je v rámečku s otazníkem, je volitelné.

- **UWB je v helmě, v každé zbrani, v každé výbušnině, v odpalovači, ve vlajce a ve věži,** vždycky
  stejný modul ISP3080-UX. Má v sobě i rádio na krátkou vzdálenost a procesor.
- **Na deskách rukou je levný modul** s nRF52840, zápěstí, které mluví s tím, co ruka drží.
- **Žádné jiné rádio tu není.**

## Kód ve světle

**Člověk posílá 11011 a zařízení 11101.** Člověk je zbraň v něčí ruce; zařízení je to, co pracuje
samo, když se to hodí, položí nebo postaví: granát, mina, nálož a věž. Světlo je 1, tma je 0.
S tmavým bitem na každé straně je to sedm bitů a každý má svých sedm bitů šestnáctkrát za sekundu.

| bit | | co to je |
|---|---|---|
| 1 | 0 | tma |
| 2 | 1 | start |
| 3 až 5 | 101 nebo 110 | co svítilo: člověk, nebo zařízení |
| 6 | 1 | stop |
| 7 | 0 | tma |

- **Kdo to byl, neříká světlo, ale okénko.** Všechno vysílá ve vlastním okénku, člověk v tom podle
  svého čísla, a čas okének dává UWB. Proto má UWB všechno.
- **Rána jsou dva kódy,** po jednom ve dvou cyklech, oba stejně silné. Z výroby musí přijít oba:
  potvrzují jeden druhého a běžící hráč se trefuje hůř, jako ve skutečnosti. Podle
  [registru](REGISTERS.cs.md#střelba) stačí jeden ze dvou a to
  [trefí mnohem častěji](#co-dělají-dva-kódy).
- **Při dávce zbraň svítí v každém cyklu, dokud se drží spoušť,** a každé dva kódy jsou další rána,
  osm za sekundu; podle [registru](REGISTERS.cs.md#střelba) každý jeden, šestnáct za sekundu.
- **Obě zbraně hráče svítí v jeho okénku naráz.** Drží spolu na asi 0,4 µs ze 17,5 µs, co trvá
  perioda nosné, takže se jejich světla sčítají. Která z nich trefila, světlo neříká; zásah je
  jeden zásah.
- **Vlastní světlo se nepočítá:** oblek přeskakuje okénko svého hráče, které se může vrátit odrazem
  od zdi, a zbraň, která čte, přeskakuje okénko svého obleku.
- **Start i stop svítí,** takže kód ohraničují: kód, který přišel jen zčásti, se zahodí a osamocený
  záblesk lampy kódem nikdy není.
- **Oba kódy se liší tím, kdy začne druhý záblesk:** u člověka 18 period nosné po prvním,
  u zařízení 24.
- **Co 3 sekundy neslyší čas, to nesvítí.** S nejhoršími krystaly by se jeho kód asi po 7 sekundách
  četl jako sousedův.
- **Žádný UART:** bity tvaruje časovač, šest period nosné 57,1 kHz na bit, na
  [9520 Bd](PARTS.cs.md#světlo), stejně u člověka i u zařízení. Kód trvá 30 period, 0,53 ms.
- **Na každé části těla ho čte vlastní STM32H523.** Čidla sedí v
  [plátech zbroje](suit/README.cs.md#zbroj), které posbírají, co na ně kamkoli dopadne: 27 na ruce
  s rukavicí a na noze s botou, 18 na hrudi s břichem a boky, 18 na zádech a 18 na hlavě s krkem,
  dohromady 162. Čidla jedné části visí na dvou portech, takže je všechna přečtou dvě čtení, 24krát
  za bit, 228 480krát za sekundu. Čtení se ukládají do dvou dlouhých řad po 17 okénkách pro každý
  port, i s tmou, dohromady 23 KB: jedna se plní a ve druhé se hledá. Čtení časuje taky UWB, takže
  podle místa kódu v řadě je jasné, čí je to okénko.
- **Program měří čas od začátku prvního záblesku do začátku druhého** a nehledá bity tam, kde by
  měly být: čidlo vydá každou hranu [o trochu dřív nebo později](sheets/README.cs.md) a záblesky
  prodlouží, ale čas mezi dvěma začátky se skoro nemění. V každém okénku čeká na první záblesk, na
  mezeru, na druhý záblesk a na jeho konec. Hrana, kterou v tu chvíli nemůže mít žádný kód, je jen
  cuknutí na drátu. Čidlo dává ve světle 0 a ve tmě 1; program to otočí zpátky, všechna čidla jednou
  instrukcí a bez hradel. Kde se svítí, tam se neotáčí nic: 1 rozsvítí.
- **Nikdy nepřestane číst, protože nikdo neví, kdo vystřelí.** Počítá všechna čidla naráz, obvykle
  27 a nejvýš 32, a projde každé okénko, ať v něm něco svítí, nebo ne. S 27 čidly na ruce to vezme
  2 % procesoru, když nikdo nesvítí, 4 % při osmi střelcích naráz a 22 %, když na všechna čidla
  svítí všech 85 okének ([`calc/wires.py`](calc/wires.py)).
- **Co našel, pošle po sériové lince hlavní jednotce,** jeden krátký paket; hlavní jednotka sama
  žádná čidla nečte. Jmenuje všechny části těla, které světlo viděly, a tu, která ho viděla nejvíc,
  takže brokovnice se pozná sama.

**Oblek, který svítí, toho musí říct víc.** Tenhle kód by řekl, kdo byl trefený, ale ne kam, takže
oblek posílá rámec jedenácti bitů, dvakrát rychleji, a každá část těla v něm má svůj bit:

| bit | | co svítí |
|---|---|---|
| 1 | 0 | nic, je tma |
| 2 | 1 | start: celý oblek |
| 3 až 9 | 1 | v každém jedna část: helma, hruď, záda, levá ruka, pravá ruka, levá noha, pravá noha |
| 10 | 1 | stop: celý oblek |
| 11 | 0 | nic, je tma |

- **Zbraň podle času pozná, kdo to byl a kam to šlo:** okénko řekne hráče, bit, který svítí, řekne
  část jeho těla. Když vidí víc částí naráz, jmenuje všechny a k nim tu, která svítí nejvíc.
- **Bity jsou hladké:** rozsvícený bit svítí celou dobu, 19 040 Bd, bez pulzů, které chce hotové
  čidlo. Zbraň je čte fotodiodou a [procesorem jen na to](guns/README.cs.md#hlava), který se na
  každý bit podívá 16krát, 304 640krát za sekundu.
- **Tmavé bity řeknou, kolik světla je kolem,** a program ho odečte: slunce i lampy.
- **Start a stop jsou i kvůli hodinám:** zbraň si podle nich bity posune, takže oblek, který je
  vedle o 48 µs, skoro o celý bit, se pořád přečte správně. Ani části obleku nemusí svítit úplně
  naráz, 20 µs mezi nimi nic nepokazí.
- **Celý oblek bere při bliknutí asi 4 až 7,5 A** podle toho, [jaký
  pásek](suit/README.cs.md#zbroj) na něm je, a dá se ubrat napětím jeho LED.
- **Tenhle rámec nikdo jiný neposílá,** takže nemusí říkat, že je to člověk. Zbraň a hlaveň věže ho
  jen čtou; granáty, miny a nálože posílají dál svých 11101 na 9520 Bd a oblek, který svítí, je vidí
  stejnými čidly v plátech. [Kroužek věže](tower/README.cs.md#kroužek-na-sestřelení) posílá taky 11101, pro
  zbraně, ale bez pulzů, aby ho obleky nebraly za výbuch.
- **Rána jsou dva rámce, které zbraň přečetla,** a při dávce čte, dokud se drží spoušť, jak je psáno
  výš.

**Šestnáct cyklů za sekundu, 85 okének,** v každém cyklu UWB jeden cyklus světla. Dělí se o ně lidi
a zařízení: první jsou lidi, každý v okénku podle svého čísla [po UWB](RADIO.cs.md#cyklus), 1 až 56,
a hned za nimi zařízení, každé ve svém; číslo má i vlajka a sada nálože s odpalovačem. Okénko nemají
společné žádní dva. Kolik okének patří lidem, je [registr](REGISTERS.cs.md#co-to-je), který UWB všem
rozdá před hrou. Je to jen poměr a každý jiný je stejně dobrý; kde hraje míň lidí, může být víc
granátů a min:

| lidi | zařízení, když svítí zbraň | zařízení, když svítí oblek |
|---|---|---|
| 56 | 29 | 41 |
| 53 | 32 | 43 |
| 40 | 45 | 53 |
| 16 | 69 | 72 |

**Z toho se přesně spočítá rychlost:** okénka krát bity jednoho krát cykly, 85 × 7 × 16 = 9520 Bd.
Jeden cyklus má tedy 595 bitů a cyklů je za sekundu šestnáct.

**Na obě rychlosti stačí jedny hodiny.** Oblek, který svítí, jede přesně dvakrát rychleji, 19 040
Bd. Hodiny pak běží na téhle rychlosti, 1190 pulzů na cyklus, a co je pomalejší, počítá po dvou:
oblek má bit v každém pulzu, zařízení drží každý bit dva pulzy. Nejsou tu dva druhy rámců, mezi
kterými by se přepínalo. S 53 lidmi:

| pulzy | kdo | jak počítá |
|---|---|---|
| 1 až 583 | 53 lidí | každý 11 pulzů, v každém jeden bit |
| 584 až 1185 | 43 zařízení | každé 14 pulzů, sedm bitů po dvou pulzech |
| 1186 až 1190 | nikdo | tma |

- **Začátek každého cyklu určuje UWB,** odtud už každý jen počítá.
- **Mezeru mezi sebou nepotřebují:** každý kód začíná i končí tmou, takže mezi posledním oblekem
  a prvním zařízením je asi 157 µs tma.
- **Když svítí zbraň, je rychlost jen jedna:** 595 bitů, 85 okének po sedmi
  ([`calc/slots.py`](calc/slots.py)).

**Drží to tři počítadla** za sebou: bit, sedm na okénko; okénko, 85 na cyklus; cyklus, šestnáct za
sekundu. Každé, které je plné, přičte jedničku dalšímu a UWB je v každém svém cyklu pustí znovu od
začátku. V ticích 16 MHz vychází všechno celé: perioda nosné má 280 tiků, bit 1680, okénko 11 760
a všech 85 okének 999 600 z milionu na cyklus; posledních 25 µs je tma. nRF52833 tak počítá samo,
bez programu: jeho časovače mají režim, ve kterém počítají události jiného časovače, spojené přes
PPI ([jeho specifikace](sheets/README.cs.md), 6.15 a 6.28). Vedle programu UWB se to musí vyzkoušet.

**Tma je tam kvůli hodinám.** Všechno slyší strop samo, i zbraň, a drží čas asi na 0,2 µs; bit trvá
105 µs. Ani v nejhorších mezích podle listu čidla se nic neztratí, dokud se dva sousedi neposunou
proti sobě každý o víc než desetinu bitu, 10 µs. Nejhorším krystalům to trvá dva cykly a UWB říká
čas v každém; program, který se naučil, jak jeho krystal běží, vydrží 10 sekund. A světla dvou hráčů
se nikdy nepotkají, protože by se mohla navzájem zhasnout: obě blikají na 57,1 kHz a jedno může
svítit zrovna ve chvíli, kdy je druhé zhasnuté.

## Co dělají dva kódy

Ze 100 ran na 1 až 20 m jich trefí tolik ([`calc/repeat.py`](calc/repeat.py)). Která z obou možností
platí, je [registr](REGISTERS.cs.md#střelba):

| | stojí | běží a zbraň ho sleduje | běží a zbraň stojí |
|---|---|---|---|
| svítí zbraň, musí přijít oba | 97 | 91 | 42 |
| svítí zbraň, stačí jeden | 98 | 98 | 88 |
| svítí oblek, musí přijít oba | 86 | 76 | 26 |
| svítí oblek, stačí jeden | 94 | 93 | 76 |

## Proč šestnáct cyklů

Rána čeká na své okénko, průměrně 31 ms a nejvýš 62 ms. S osmi cykly by čekala dvakrát tak dlouho
a hráč, který běží napříč rychlostí 3 m/s, se za tu dobu dostane o 38 cm dál. Ze 100 ran mířených
tam, kde byl, ho jedním kódem trefí tolik:

| | 8 cyklů | 16 cyklů | stojí |
|---|---|---|---|
| svítí zbraň | 61 | 87 | 98 |
| svítí oblek | 38 | 56 | 92 |

Oblek, který svítí, je tu počítaný s pásky, a ten, na který svítí zbraň, se svými
[pláty](suit/README.cs.md#zbroj). Všechno to počítají [`calc/windows.py`](calc/windows.py),
[`calc/pane.py`](calc/pane.py), [`calc/reader.py`](calc/reader.py),
[`calc/slots.py`](calc/slots.py), [`calc/wires.py`](calc/wires.py) a
[`calc/marks.py`](calc/marks.py).

## Teploměr

**Oblek má jeden, TMP1075, v helmě vedle čidla světla,** na stejné I2C. Říká programu, jak je teplo,
protože v teple svítí infračervená LED míň, o půl procenta na každý stupeň
([ta pro zbraně](PARTS.cs.md#světlo)).

- **Ve zbraních, ve výbušninách a ve věži je volitelný;** jestli se osadí, se rozhodne spolu se
  světlem. Ve zbrani a ve věži je v hlavě vedle diody, ve výbušninách na desce vedle čidla světla.
  Odpalovač ho nepotřebuje.
- **Čipy na jedné I2C si nepřekážejí,** každý má vlastní adresu: TMP1075 0x48, když má všechny tři
  adresní vývody na zemi, LTR-329ALS-01 0x29, MCP4017 0x2F, BQ25798 0x6B.
- **Je přesný na 1 °C** ([list](https://www.ti.com/lit/ds/symlink/tmp1075.pdf)) a stojí asi 8 Kč.
- **[Termistory na článcích](POWER.cs.md#články) jsou něco jiného.**

## Z čeho se to skládá

| | věc | její obrázek | čím se liší |
|---|---|---|---|
| **[oblek](suit/README.cs.md)** | [hlavní jednotka](suit/main-unit/README.cs.md), na zádech | [bloky](suit/main-unit/blocks.cs.svg) | řídí oblek, nabíjí ho |
| | [opasek](suit/belt/README.cs.md) | [bloky](suit/belt/blocks.cs.svg) | články |
| | [hlava](suit/helmet/README.cs.md), v helmě | [celý obvod](suit/helmet/blocks.cs.svg) | UWB, čidlo světla, teploměr |
| | [hruď](suit/chest/README.cs.md) | [celý obvod](suit/chest/blocks.cs.svg) | – |
| | [záda](suit/back/README.cs.md) | [celý obvod](suit/back/blocks.cs.svg) | – |
| | [ruka](suit/arm/README.cs.md), dvě | [celý obvod](suit/arm/blocks.cs.svg) | rádio na krátkou vzdálenost, kterému se říká zápěstí |
| | [noha](suit/leg/README.cs.md), dvě | [celý obvod](suit/leg/blocks.cs.svg) | – |
| | oblek dohromady | [bloky](suit/blocks.cs.svg), [napájení](suit/power.cs.svg) | |
| | [deska jedné části](suit/README.cs.md#deska-části-těla) těla, sedm | buď [vidí](suit/part-sees.cs.svg), nebo [svítí](suit/part-shines.cs.svg) | není rozhodnuto, co z toho |
| **[zbraně](guns/README.cs.md)** | [pistole](guns/pistol/README.cs.md) | [celý obvod](guns/pistol/blocks.cs.svg) | – |
| | [brokovnice](guns/shotgun/README.cs.md), upilovaná | [celý obvod](guns/shotgun/blocks.cs.svg) | – |
| | [útočná puška](guns/assault-rifle/README.cs.md) | [celý obvod](guns/assault-rifle/blocks.cs.svg) | – |
| | [odstřelovací puška](guns/sniper-rifle/README.cs.md) | [celý obvod](guns/sniper-rifle/blocks.cs.svg) | nabíjí se závěrem, hlídají ho dvě Hallova čidla |
| | [hlava](guns/README.cs.md#hlava) všech zbraní | buď [svítí](guns/head-shines.cs.svg), nebo [čte](guns/head-reads.cs.svg) | není rozhodnuto, co z toho |
| **[výbušniny](explosives/README.cs.md)** | [granát](explosives/grenade/README.cs.md) | [celý obvod](explosives/grenade/blocks.cs.svg) | kolík a páka, pak čas |
| | [nášlapná mina](explosives/pressure-mine/README.cs.md) | [celý obvod](explosives/pressure-mine/blocks.cs.svg) | dva kolíky, noha |
| | [mina s lankem](explosives/tripwire-mine/README.cs.md) | [celý obvod](explosives/tripwire-mine/blocks.cs.svg) | kolík, lanko; její výbuch jde na jednu stranu |
| | [nálož na dálku](explosives/remote-charge/README.cs.md) | [celý obvod](explosives/remote-charge/blocks.cs.svg) | kolík, rozkaz po UWB |
| | [odpalovač](explosives/transmitter/README.cs.md) | [celý obvod](explosives/transmitter/blocks.cs.svg) | dává ten rozkaz, s náloží je to jedna sada |
| | [výbuch](explosives/README.cs.md#koho-zasáhne) všech výbušnin | [jeho světlo](explosives/blast.cs.svg) | stejný, ať svítí kdokoli |
| **[vlajka](flag/README.cs.md)** | vlajka, jedna nebo dvě na tým | [celý obvod](flag/blocks.cs.svg) | říká, kdo ji nese a jestli je doma |
| **[věž](tower/README.cs.md)** | věž | [celý obvod](tower/blocks.cs.svg), [její tvar](tower/drawing.cs.svg) | střílí sama: radary, dvě serva, vlastní procesory, třetí článek, kroužek na sestřelení |
| **[aréna](arena/README.cs.md)** | [Anchor](arena/anchor/README.cs.md), 5 až 128 | [bloky](arena/anchor/blocks.cs.svg) | na stropě, slyší tagy |
| | [server](arena/server/README.cs.md) | [bloky](arena/server/blocks.cs.svg) | spojuje je dohromady |
| | [hala s přepážkami](arena/README.cs.md#příklad-s-přepážkami) | [shora](arena/plan.cs.svg) | příklad, kde Anchory visí |

Pro všechny platí: [rádio](RADIO.cs.md), [registry](REGISTERS.cs.md), [napájení](POWER.cs.md),
[program](PROGRAM.cs.md) a jak se dostane dovnitř, [součástky](PARTS.cs.md). Co se odložilo, je v
[Proč ne](WHY.cs.md).

**Ve složce každé věci je její obrázek a seznam jejích součástek:** co je osazené, kolik kusů a co
tam nepatří. Jen v seznamech jsou konektory článků a prvního programu a nejmenší součástky. Obrázky
kreslí [`tools/blocks.py`](tools/blocks.py), ty o světle
[`tools/circuits.py`](tools/circuits.py), ty pro věž [`tools/tower.py`](tools/tower.py), halu shora
[`tools/plan.py`](tools/plan.py), seznamy píše [`tools/parts.py`](tools/parts.py) a registry
[`tools/registers.py`](tools/registers.py). Když věc dostane něco navíc, přidá se to tam na její
vlastní řádek a změní se jen její obrázek a její seznam.

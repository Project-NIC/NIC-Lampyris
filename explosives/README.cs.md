<div align="center">

# Výbušniny

**Granát, dvě miny, nálož a její odpalovač: jedna deska, jeden program.**

↑ [Lampyris](../README.cs.md)

</div>

---

![Deska výbušnin](blocks.cs.svg)

**Jedna deska pro všech pět,** s jedním programem, a má ji i [vlajka](../flag/README.cs.md). Granát,
obě miny, nálož a odpalovač se liší tím, co je na ní osazené: součástka, kterou věc nepotřebuje, se
neosadí a její místo zůstane prázdné. Co je to za věc, říká nastavení, které se do ní zapíše spolu
s [klíčem](../RADIO.cs.md#zámek) arény: podle něj program ví, kterých vstupů si má všímat a co má
dělat.

| | co ji odpálí | její obrázek | její pojistka | její spínače |
|---|---|---|---|---|
| [granát](grenade/README.cs.md) | čas od chvíle, kdy se pustí páka | [celé zapojení](grenade/blocks.cs.svg) | jeden kolík | jeden, páka |
| [nášlapná mina](pressure-mine/README.cs.md) | čas od chvíle, kdy z ní sejde noha, která na ni šlápla | [celé zapojení](pressure-mine/blocks.cs.svg) | dva kolíky | čtyři paralelně, noha |
| [mina s lankem](tripwire-mine/README.cs.md) | kdo zakopne o její lanko; výbuch jde jedním směrem | [celé zapojení](tripwire-mine/blocks.cs.svg) | jeden kolík | žádný, lanko má druhé Hallovo čidlo |
| [nálož na dálku](remote-charge/README.cs.md) | její odpalovač, na dálku | [celé zapojení](remote-charge/blocks.cs.svg) | jeden kolík | žádný |
| [odpalovač](transmitter/README.cs.md) | – | [celé zapojení](transmitter/blocks.cs.svg) | žádná | jeden, odpalovací tlačítko |

## Deska

<!-- the list: tools/parts.py -->

| díl | na co | [granát](grenade/README.cs.md) | [nášlapná mina](pressure-mine/README.cs.md) | [mina s lankem](tripwire-mine/README.cs.md) | [nálož na dálku](remote-charge/README.cs.md) | [odpalovač](transmitter/README.cs.md) |
|---|---|---|---|---|---|---|
| Insight SiP ISP3080-UX | procesor nRF52833, UWB, rádio na krátkou vzdálenost, USB | 1 | 1 | 1 | 1 | 1 |
| JST GH, 8 kontaktů | [první program](../PROGRAM.cs.md#první-program), s 10 kΩ | 1 | 1 | 1 | 1 | 1 |
| Hallovo čidlo DRV5032ZEDBZR | kolík | 1 | 1 | 1 | 1 | – |
| Hallovo čidlo DRV5032ZEDBZR | druhý kolík | – | 1 | – | – | – |
| Hallovo čidlo DRV5032ZEDBZR | lanko | – | – | 1 | – | – |
| odpor 1 MΩ | drží výstup Hallova čidla nahoře | 1 | 2 | 2 | 1 | – |
| magnet, 6 × 6 mm | před Hallovým čidlem: v kolíku, na lanku | 1 | 2 | 2 | 1 | – |
| spínač | páka: když se pustí, začne běžet čas | 1 | – | – | – | – |
| spínač | noha; paralelně, na jednom drátu | – | 4 | – | – | – |
| spínač | odpalovací tlačítko: budí ho a odpálí | – | – | – | – | 1 |
| JST GH, 2 kontakty | dráty ke spínačům | 1 | 1 | – | – | 1 |
| infračervená LED SFH 4240-Z | [výbuch](#koho-zasáhne): trefuje obleky | 33 | 33 | 33 | 33 | – |
| odpor asi 1 Ω | u každé řady tří infračervených LED jeden | 11 | 11 | 11 | 11 | – |
| TPS62933 | napětí infračervených LED | 1 | 1 | 1 | 1 | – |
| MCP4017 | nastavuje to napětí: jak silně svítí | 1 | 1 | 1 | 1 | – |
| AO3400A | bliká jimi kód | 1 | 1 | 1 | 1 | – |
| UCC27517DBVR | budí ten tranzistor, k němu 1 µF; než naběhne program, drží ho vypnutý | 1 | 1 | 1 | 1 | – |
| bílá LED 2835, 5000 K | [bílý záblesk](#bílý-záblesk) | 32 | 32 | 32 | 32 | – |
| odpor 10 Ω | u každé bílé LED jeden | 32 | 32 | 32 | 32 | – |
| AL8843SP-13 | drží proud záblesku | 1 | 1 | 1 | 1 | – |
| SS34 | dioda k AL8843 | 1 | 1 | 1 | 1 | – |
| 33 µH, 0,05 Ω, 10 µF | cívka, odpor a kondenzátor k AL8843 | od každého 1 | od každého 1 | od každého 1 | od každého 1 | – |
| LTR-329ALS-01 | světlo v okolí: ve tmě ztlumí záblesk i červenou LED | 1 | 1 | 1 | 1 | – |
| červená LED KT-0603R | ukazuje stav | 1 | 1 | 1 | 1 | 1 |
| FUET-1230 | [pípák](#pípák), se dvěma odpory | 1 | 1 | 1 | 1 | 1 |
| LCM1027A2445F | [motorek](../POWER.cs.md#motorek) | 1 | 1 | 1 | 1 | 1 |
| TPS7A2033 | 3,3 V pro motorek; spíná se jeho vývodem EN | 1 | 1 | 1 | 1 | 1 |
| B5819W | dioda u motorku | 1 | 1 | 1 | 1 | 1 |
| magnet na zádech | drží ji na kovu | – | – | – | 1 | – |
| TMP1075DGKR | [teploměr](../PRINCIPLE.cs.md#teploměr); nepovinný | 0 nebo 1 | 0 nebo 1 | 0 nebo 1 | 0 nebo 1 | – |
| [společné napájení](../POWER.cs.md#z-čeho-se-obvod-skládá) | články, hlídač, nabíječka, měniče | 1 | 1 | 1 | 1 | 1 |

<!-- the list ends -->

- **Celý seznam** s čísly pro objednání je ve složce každé z nich a je tam i tabulka, co která
  bliká červenou LED. Stejné bliknutí znamená všude totéž, i ve
  [zbraních](../guns/README.cs.md#deska).
- **Na drátech je to, co má každá jinde:** infračervené a bílé LED, spínače a motorek.
- **Deska se musí vejít do nejmenší z těch pěti,** její velikost vyjde až s krabičkami.
- Modul sedí na kraji desky a pod anténami nemá žádný kov. Čidlo pohybu LIS2DE12 je uvnitř něj a
  nebere žádný vývod desky.

## Hallova čidla

**DRV5032ZE, druh, který chce silný magnet.** Od 63 mT ho určitě vidí a pod 30 mT ho určitě pustí
([list](https://www.ti.com/lit/ds/symlink/drv5032.pdf), 6.6), takže obyčejný magnet přiložený na
krabičku ho neošálí.

- **Magnet musí být silný a blízko:** neodymový váleček 6 × 6 mm vidí čidlo asi do 4,9 mm a pustí ho
  asi od 7,3 mm (spočítáno v [`calc/magnet.py`](../calc/magnet.py)), takže se mezi ně vejde stěna
  tlustá 2 mm.
- **Bere asi 1,6 µA** a podívá se 20krát za vteřinu.
- **Každé má odpor 1 MΩ na 3,3 V,** protože jeho výstup umí jen stáhnout dolů. Vlastní pull-up
  procesoru by bral asi 250 µA celou dobu, co je kolík zastrčený, odpor bere 3,3
  ([`calc/asleep.py`](../calc/asleep.py)).
- **Motorek a magnetický konektor mají v sobě magnet,** takže se drží od čidla dál.

**Spínače** jsou obyčejné a všechny, které věc má, jsou na jednom drátu. Páka granátu drží ten svůj
stisknutý, i když granát jen leží, takže pull-up procesoru na tom drátu se zapne, až když se vytáhne
kolík.

## Koho zasáhne

**Infračerveným světlem, stejně, ať svítí zbraně, nebo obleky.** Výbušnina vždycky jen vysílá a
nikdy nečte, takže má na obojí jedno zapojení.

![Čím mina svítí](blast.cs.svg)

- **33 infračervených LED SFH 4240,** jedenáct řad po třech, každá s odporem asi 1 Ω. Při 200 mA na
  řadu berou 2,2 A, dokud svítí. Všechny výbušniny jich mají stejně.
- **Nejdřív jde infračervený kód, hned po něm bílý záblesk.** Kód trvá půl milisekundy, takže ho oko
  nevidí, a články nikdy nenapájejí obojí najednou. I ze skoro prázdných článků dostanou řady asi
  5,0 V a tři LED chtějí 4,8.
- **V granátu, nášlapné mině a náloži koukají dokola. V [mině s
  lankem](tripwire-mine/README.cs.md) koukají všechny dopředu:** ta je směrová a stejné světlo jedním
  směrem dosáhne dvakrát dál, každý výbuch až na 15 m.
- **Napájí je TPS62933 a jeho napětí nastavuje MCP4017,** tedy i to, jak silně svítí. AO3400A,
  který budí UCC27517, jimi bliká [kód zařízení](../PRINCIPLE.cs.md#kód-ve-světle), 11101, v okénku
  téhle výbušniny.
- **Oblek je vidí čidly ve svých [plátech](../suit/README.cs.md#zbroj),** a ta má, ať svítí
  kdokoli. Do 8 m chytí každý výbuch, který jde dokola, z kterékoli strany: na 5 m šesti ze svých
  sedmi částí, na 8 pěti; zepředu ho vidí asi z 11 m. To platí pro běžný kus LED, s nejslabší třídou
  je to všechno o pětinu kratší ([`calc/level.py`](../calc/level.py),
  [`calc/blast.py`](../calc/blast.py)).

## Jak se odjistí

1. **Tlačítko ji zapne** a ona se [přihlásí](../RADIO.cs.md#přihlášení): dostane své číslo, nastavení a
   klíč a **červená LED třikrát blikne.** Dokud ji strop nepřijal, odjistit nejde, protože by jen
   blikla a nikoho nezasáhla; po 5 minutách se pak
   [sama vypne](../POWER.cs.md#za-jak-dlouho-se-sama-vypne).
2. Spí, připravená na 12 hodin, a kolík ji [probudí](../POWER.cs.md#spánek-a-probuzení).
3. Vytáhne se kolík, u nášlapné miny oba; u granátu drží ruka páku. Výbušnina se zeptá,
   [čí zápěstí je u ní](../RADIO.cs.md#párování-a-odemknutí), a zápěstí řekne hráče, jeho roli a jeho
   tým. Když ji odjistit smí, **červená LED jednou blikne: je odjištěná** a nahlásí, u čí ruky.
   Když neblikne, žádné takové zápěstí neviděla a zůstává zamčená.
4. Od té chvíle LED každých 5 vteřin dvakrát krátce a slabě blikne, takže každý, kdo se pořádně
   dívá, vidí, že je odjištěná. Jak často, je [registr](../REGISTERS.cs.md#co-ukazuje); 0 znamená
   tma. Čidlo světla LED potmě ztlumí. Dokud nevybuchne,
   [vypnout nejde](../POWER.cs.md#hlídač-a-tlačítko).
5. **Vrácený kolík ji zajistí,** když ten, [kdo ho tam dá, smí](#kdo-ji-zajistí). LED ještě
   jednou blikne.

**Kdo ji smí odjistit, je [registr](../REGISTERS.cs.md#výbuch):** hráč, tým, role, nebo kdokoli,
z výroby kdokoli. Takže kdo se dostane k výbušnině, která není odjištěná, může ji nastražit na ty,
kdo ji přinesli.

**Čí je, výbušnina neví.** Řekne své číslo a co se s ní stalo a její výbuch zasáhne každého, kdo ho
vidí, i toho, kdo ji položil, a jeho tým. Jestli zabíjí i vlastní a komu se to počítá, rozhoduje hra
na [serveru](../arena/server/README.cs.md).

Odpalovač kolík nemá, budí ho jeho [odpalovací tlačítko](transmitter/README.cs.md).

## Když s ní někdo hne

**Odjištěná mina nebo nálož vybuchne, když ji někdo zvedne nebo nakloní,** takže ji nikdo jen tak
neodnese. Pozná to čidlo pohybu uvnitř modulu, žádná součástka se nepřidává.

1. Vytáhne se kolík a věc se položí.
2. Když pár vteřin leží v klidu, začne hlídat, jak leží. Takže nevybuchne, zatímco se pokládá.
3. Kdo ji od té chvíle nakloní, ten ji odpálí.
4. Kdo smí, nejdřív vrátí kolík, a to ji [zajistí](#kdo-ji-zajistí), a pak ji odnese.

- **Hlídá náklon, ne otřesy:** ty dělá každý, kdo běží kolem.
- **Nášlapné mině náklon nevadí od chvíle, kdy na ni přijde noha,** ani pod ní, ani ve vteřinách po
  tom, co z ní sejde, protože odpálit ji má jen její [vlastní čas](pressure-mine/README.cs.md).
- **Nálož** vybuchne i tehdy, když ji někdo utrhne od kovu, na kterém drží.
- **Granát nehlídá,** je od toho, aby se házel.
- **Dva [registry](../RADIO.cs.md#jedna-zpráva-na-všechno):** o kolik stupňů se smí naklonit, 0
  znamená, že nehlídá vůbec, a jak dlouho musí předtím ležet v klidu. Čísla vzejdou ze zkoušky.

## Kdo ji zajistí

**Ten, komu to dovolí [registr](../REGISTERS.cs.md#výbuch): hráč, tým, role, nebo kdokoli.**
Z výroby je to ten, kdo ji odjistil, a pyrotechnik. Protože s odjištěnou minou nejde hnout, je
pyrotechnik způsob, jak se zbavit cizí. Nosí vlastní kolík, což je jen magnet, a zastrčí ho, aniž
minu nakloní; u nášlapné miny stačí jeden ze dvou.

Mina se zeptá, [čí zápěstí je u ní](../RADIO.cs.md#párování-a-odemknutí), stejně jako při odjištění:

| kdo zastrčil kolík | co udělá odjištěná mina nebo nálož |
|---|---|
| někdo, kdo smí | je zajištěná, LED jednou blikne |
| kdokoli jiný | vybuchne |
| žádné zápěstí neslyší | nic: zůstane odjištěná a zeptá se znovu |

- **Poslední řádek** je tam proto, aby nikoho nezabila vlastní mina jen kvůli tomu, že ho rádio
  neslyšelo.
- **Zajištěnou může znovu odjistit** ten, kdo ji smí odjistit, takže ji pyrotechnik může nastražit
  na ty, kdo ji položili.
- **Kdo je pyrotechnik,** říká zápěstí, je to jedna ze šestnácti [rolí](../REGISTERS.cs.md#hráč).
  Zapíše se před hrou, nebo během ní přes UWB a oblek. Mina se ptá jen zápěstí, nikdy serveru, takže
  to funguje i tam, kde neslyší žádný Anchor.
- **Co udělá, když kolík zastrčí někdo jiný,** je taky registr: vybuchne, tak je to z výroby, nebo
  nic.

## Bílý záblesk

Je jen pro oči, žádná věc ho nečte: 32 obyčejných bílých LED na 5 000 K, dohromady 2 A, asi 1 000 lm
(spočítáno), **jeden záblesk dlouhý asi 0,1 s, nikdy několik za sebou,** kvůli epilepsii.

- **AL8843 drží proud,** ať jsou teplota, články a kusy LED jakékoli
  ([list](https://jlcpcb.com/partdetail/C507866), DS40367 Rev. 2). Jede z SYS nabíječky, z 5,6 až
  7,2 V. Odpor 10 Ω u každé LED jen rozdělí proud rovnoměrně.
- **Zapíná a stmívá ho jeden drát,** jeho vývod CTRL. Když se nechá být, znamená to plné světlo,
  takže ho odpor na zem drží zhasnutý, dokud procesor startuje.
- **Potmě ho ztlumí** LTR-329ALS-01, aby neoslnil.

## Pípák

FUET-1230 ([stránka](https://jlcpcb.com/partdetail/C391037)), piezo 12 × 12 mm, asi za 10 Kč. Nemá
magnet, takže neruší Hallova čidla, a nemá ani oscilátor: tón 4 kHz dělá program.

- **Visí mezi dvěma vývody procesoru,** na každém přes odpor. Když jde jeden nahoru, druhý jde dolů,
  takže z 3,3 V dostane 6,6 V od špičky ke špičce a nepotřebuje tranzistor.
- **Nejmíň 75 dB na 10 cm ze 3 V** podle svého listu, z 6,6 V asi 82 dB (spočítáno).
- Kdy pípá, je pravidlo hry, stejně jako u motorku; třeba před výbuchem.

## Vývody procesoru

[Stejné jako ve zbraních](../guns/README.cs.md#vývody-procesoru), až na tyhle:

| plošky | vývody | co |
|---|---|---|
| 56 | P0.09 | Hallovo čidlo 1: kolík |
| 73, 74 | P0.21, P0.06 | I2C k BQ25798, LTR-329ALS-01, MCP4017 a TMP1075 |
| 79 | P0.26 | bílý záblesk: CTRL na AL8843 |
| 80 | P0.02 | Hallovo čidlo 2: druhý kolík nebo lanko |
| 82 | P0.03 | drát pro spínače: páka, noha nebo odpalovací tlačítko |
| 84, 86 | P0.11, P0.07 | pípák |
| 61 | P0.22 | výbuch: kód, k UCC27517 |
| 67, 69 | P0.14, P0.28 | volné, hlava tu není |

**Patnáct z 21 je obsazených,** stejně ve všech pěti i ve vlajce; vývod součástky, která není
osazená, nic nedělá.

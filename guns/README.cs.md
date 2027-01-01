<div align="center">

# Zbraně

**Čtyři zbraně, jedna deska.**

↑ [Lampyris](../README.cs.md)

</div>

---

| zbraň | třeba | její obrázek | kromě spouště |
|---|---|---|---|
| [pistole](pistol/README.cs.md) | ČZ 75 | [celé zapojení](pistol/blocks.cs.svg) | pojistka, přepínač |
| [brokovnice](shotgun/README.cs.md), upilovaná | Brno ZP 49, zkrácená | [celé zapojení](shotgun/blocks.cs.svg) | pojistka, přepínač |
| [útočná puška](assault-rifle/README.cs.md) | sa vz. 58 | [celé zapojení](assault-rifle/blocks.cs.svg) | pojistka, přepínač |
| [odstřelovací puška](sniper-rifle/README.cs.md) | – | [celé zapojení](sniper-rifle/blocks.cs.svg) | závěr |

Zbraň ve druhém sloupci je jen příklad svého druhu.

## Deska

**Jedna deska pro všechny čtyři zbraně,** se stejnými součástkami a stejným programem. Která zbraň
to je, je nastavení, které se do ní zapíše spolu s [klíčem](../RADIO.cs.md#zámek) arény.

<!-- the list: tools/parts.py -->

| díl | na co | [pistole](pistol/README.cs.md) | [brokovnice](shotgun/README.cs.md) | [útočná puška](assault-rifle/README.cs.md) | [odstřelovací puška](sniper-rifle/README.cs.md) |
|---|---|---|---|---|---|
| Insight SiP ISP3080-UX | procesor nRF52833, UWB, rádio na krátkou vzdálenost, USB | 1 | 1 | 1 | 1 |
| JST GH, 8 kontaktů | [první program](../PROGRAM.cs.md#první-program), s 10 kΩ | 1 | 1 | 1 | 1 |
| spínač | spoušť: střílí a budí zbraň | 1 | 1 | 1 | 1 |
| spínač | pojistka | 1 | 1 | 1 | – |
| spínač | [přepínač](#přepínač): jednotlivé rány, nebo dávka | 1 | 1 | 1 | – |
| Hallovo čidlo DRV5032ZEDBZR | [závěr](#závěr) je natažený až dozadu | – | – | – | 1 |
| Hallovo čidlo DRV5032ZEDBZR | závěr je zavřený | – | – | – | 1 |
| magnet, 6 × 6 mm | v závěru | – | – | – | 1 |
| LCM1027A2445F | [motorek](../POWER.cs.md#motorek) | 1 | 1 | 1 | 1 |
| TPS7A2033 | 3,3 V pro motorek; spíná se jeho vývodem EN | 1 | 1 | 1 | 1 |
| B5819W | dioda u motorku | 1 | 1 | 1 | 1 |
| červená LED KT-0603R | ukazuje stav | 1 | 1 | 1 | 1 |
| TMP1075DGKR | [teploměr](../PRINCIPLE.cs.md#teploměr), v hlavě; nepovinný | 0 nebo 1 | 0 nebo 1 | 0 nebo 1 | 0 nebo 1 |
| hlava | [není rozhodnuto](#hlava) | 1 | 1 | 1 | 1 |
| [společné napájení](../POWER.cs.md#z-čeho-se-obvod-skládá) | články, hlídač, nabíječka, měniče | 1 | 1 | 1 | 1 |

<!-- the list ends -->

- **Ve zbrani je jeden procesor** a dělá všechno, jen světlo nečte, pokud ho bude číst
  [hlava](#hlava).
- **Všechno je v rukojeti nebo v pažbě:** články, ta jedna deska, tlačítko a magnetický konektor.
  Vpředu je jen hlava.
- **Modul je na horním konci desky, nad rukou,** a v jeho blízkosti není žádný kov. Tam ho zápěstí
  slyší kolem palce a Anchory shora; níž by ho zakryla ruka.
- **Celý seznam** i s čísly k objednání je ve složce každé zbraně.
- **Tlačítko je pro napájení, spoušť pro procesor** a ani jedno nemá drát k čipu toho druhého.
  Tlačítko, [schované v prohlubni](../POWER.cs.md#hlídač-a-tlačítko), zbraň zapne a vypne, když
  se vteřinu podrží; zbraň, která spí, probudí spoušť, a tímhle zmáčknutím se ještě nevystřelí.
- **Pojistka** je pod páčkou tam, kde ji má skutečná zbraň. Zajištěná zbraň nestřílí a nekope.
  Pojistka zbraň nebudí: procesor se na ni podívá před každou ránou a předtím, než blikne LED. Její
  pull-up je zapnutý jen na tu chvilku; kdyby zůstal zapnutý, bral by 250 µA, víc než celá spící
  zbraň ([`calc/asleep.py`](../calc/asleep.py)). Spínač je sepnutý v poloze střelba, takže přetržený
  drát znamená zajištěno. Odstřelovací puška pojistku nemá, zastane ji [závěr](#závěr).
- **Motorek** je [stejný jako v obleku](../POWER.cs.md#motorek) a spíná ho jeden vývod.
- **Jedna LED,** červená. Co bliká, je v tabulce ve složce každé zbraně. **Dvě krátká slabá bliknutí
  každých 5 vteřin znamenají, že je odjištěná,** stejně jako u
  [výbušnin](../explosives/README.cs.md#jak-se-odjistí); zbraň, která nebliká, nestřílí. Jak často, to
  je [registr](../RADIO.cs.md#jedna-zpráva-na-všechno); 0 blikání vypne. LED kouká dozadu na hráče a
  ztlumuje se podle světla kolem, které zbrani řekne zápěstí. Žádný zvuk.
- **Čí je:** na zajištěné zbrani se u zápěstí zmáčkne spoušť, LED zbraně a LED zápěstí blikají spolu
  a druhé zmáčknutí spouště [to potvrdí](../RADIO.cs.md#párování-a-odemknutí). Jedna ruka, jedna
  zbraň. Kdo si ji vůbec smí vzít, je [registr](../REGISTERS.cs.md#střelba).
- **Přes UWB jen poslouchá:** čas, start, příkazy. Co chce říct sama, jde [přes
  zápěstí](../RADIO.cs.md#rádio-na-krátkou-vzdálenost) a oblek. Sama mluví přes UWB, jen když se přihlašuje
  nebo když nemá zápěstí.
- **Nastavuje se kabelem nebo ze stropu,** [podle toho, co je zrovna po
  ruce](../RADIO.cs.md#dvě-cesty-jak-věc-nastavit): jak dlouhá a jak rychlá je dávka, za jak dlouho zbraň
  usne, kdy zavibruje, jak bliká. Všechno, co se dá nastavit, je v [registrech](../REGISTERS.cs.md).

## Přepínač

Přepínač se dvěma polohami na každé zbrani kromě odstřelovací pušky: **jednotlivé rány,** jedna na
každé zmáčknutí spouště, nebo **dávka,** dokud se spoušť drží. Procesor se na přepínač podívá stejně
jako na pojistku, před ránou; sepnutý je v poloze dávka, takže po přetržení drátu zůstanou
jednotlivé rány.

- **Rána jsou [dva kódy](../PRINCIPLE.cs.md#kód-ve-světle),** vyslané nebo přečtené jeden po
  druhém.
- **V dávce zbraň svítí nebo čte v každém cyklu světla,** šestnáctkrát za vteřinu. Když se kódy
  počítají po dvou, je to osm ran za vteřinu, po jednom šestnáct, je na to
  [registr](../REGISTERS.cs.md#střelba). AK-47 vystřelí asi deset, [sa vz.
  58](https://en.wikipedia.org/wiki/Vz._58) třináct a [M4 dvanáct až
  šestnáct](https://en.wikipedia.org/wiki/M4_carbine).
- **Kolik ran má dávka nejvýš,** je taky registr; 0 znamená, dokud se spoušť drží.

## Závěr

**Odstřelovací puška se po každé ráně nabíjí ručně.** Její závěr je maketa s magnetem uvnitř a dvě
[Hallova čidla](../explosives/README.cs.md#hallova-čidla) poznají, kde je: jedno vzadu, jedno
vpředu. Jsou to DRV5032ZE, stejná jako ve výbušninách, a potřebují silný magnet.

1. Po ráně zbraň nestřílí.
2. Závěr se natáhne až dozadu a půl vteřiny se tam podrží; jak dlouho, je
   [registr](../REGISTERS.cs.md).
3. Závěr se dorazí zpátky dopředu. **Červená LED jednou blikne: nabito.** Když neblikne, musí se
   natáhnout znovu.

- **Cuknout nestačí** a nestačí ani natáhnout závěr nadoraz a hned ho vrátit. Nikdo tak nemůže jen
  stát a mačkat spoušť.
- **Závěr je zároveň pojistka:** dokud není zavřený, zbraň nestřílí.
- **Pojistku ani přepínač nemá,** takže jejich dráty a vývody dostanou ta dvě čidla; co na nich
  visí, řekne nastavení zbraně. Navíc k nim jde jen 3,3 V. Deska je stejná jako v ostatních
  zbraních.
- **Čidlo stáhne svůj drát k zemi, když vidí magnet,** stejně jako sepnutý spínač. Když se tedy
  kterýkoli drát přetrhne, zbraň nestřílí.
- **Procesor se na obě podívá jednou za [cyklus](../RADIO.cs.md#cyklus)** a jejich pull-up je
  zapnutý jen na tu chvilku, jako u pojistky. Půl vteřiny je osm pohledů za sebou. Čidlo se na
  magnet podívá asi dvacetkrát za vteřinu, v nejhorším jednou za 75 ms ([jeho
  list](https://www.ti.com/lit/ds/symlink/drv5032.pdf), 6.6), takže ho nepropásne.
- **Musí být dál od motorku a od magnetického konektoru,** protože v obou je magnet.

## Hlava

**Buď svítí na oblek, nebo oblek čte; co z toho, není rozhodnuto.** Všechny zbraně jsou až k ní
stejné. Hlava sedí za čočkami na konci hlavně a vede k ní jeden kabel: napětí baterky, I2C s 3,3 V a
dva rychlé dráty z procesoru zbraně.

| když svítí zbraň | když svítí oblek |
|---|---|
| ![Hlava, která svítí](head-shines.cs.svg) | ![Hlava, která čte](head-reads.cs.svg) |

**Hlava, která svítí, nemá procesor.** Kód 11011 vytvoří přímo procesor zbraně a pošle ho v okénku
svého hráče, na jednu ránu ve dvou cyklech za sebou. Jeden rychlý drát bliká LED přes budič
UCC27517 a tranzistor AO3400A, jako všude ve hře; než naběhne program, budič [drží tmu
sám](https://www.ti.com/lit/ds/symlink/ucc27517.pdf). Po
I2C nastavuje MCP4017 napětí jejího TPS62933, a tím i to, jak silně svítí. Takt PPS nepotřebuje,
protože procesor, který svítí, má čas sám.

**Hlava, která čte, má vlastní procesor,** STM32H523CCU6, a ten nedělá nic jiného, než že ve světle
hledá [rámec obleku](../PRINCIPLE.cs.md#kód-ve-světle). OPA2365 udělá z proudu fotodiody napětí
a 16bitový převodník se na něj podívá 16krát za bit, 304 640krát za vteřinu.

- **Takt PPS pro ni dělá procesor zbraně** po jednom z těch dvou drátů: jeden puls na začátku
  každého cyklu, 16 za vteřinu. Čas má ze stropu přes vlastní UWB. Mezi dvěma pulsy počítá hlava
  podle svého krystalu.
- **Po druhém drátu, po UARTu, se zbraň dozví, kdo to byl a kam:** čí to bylo okénko a která část
  těla. Předá to dál přes zápěstí.
- **Po I2C ji zbraň nastavuje:** kolik okének patří lidem, jaké světlo se ještě počítá, jak silně
  teď obleky svítí; tudy přijde i [pozdější program](../PROGRAM.cs.md).
- **Spí se zbraní.** Když se takt PPS zastaví, vypne její procesor stabilizátor zesilovače a
  převodníku a sám usne: jen ten zesilovač by články vybil za devět dní
  ([`calc/asleep.py`](../calc/asleep.py)).
- **Fotodioda se napájí z napětí baterky,** přes filtr a 680 kΩ. Na plném slunci se na nich ztratí
  0,6 V, pokud je před fotodiodou filtr na 940 nm, bez něj 3,4.
- **Ještě není domluvené:** filtr na 940 nm před dírkou, CBP940, a typ převodníku, ADS8864.

### Dvě čočky

**Hlaveň je trubka se dvěma celými čočkami, stejná, ať zbraň svítí, nebo čte.** Obě se koupí hotové,
nic se neřeže ani nelepí.

![Dvě čočky ve zbrani, která svítí, a ve zbrani, která čte](lenses.cs.svg)

| od ústí hlavně | co | kde |
|---|---|---|
| 1 | velká čočka, průměr 34,5 mm, ohnisko 106 mm | vpředu |
| 2 | malá čočka, průměr 16,5 mm, ohnisko 65 mm | 4 cm za ní |
| 3 | LED, nebo fotodioda za dírkou 1,6 mm | 6,7 cm za malou |

- **Velká čočka dělá tečku:** světlo, které projde kolem malé, letí ven skoro rovně. Tečka má na 1 m
  5 cm, na 5 m 13, na 10 m 22 a na 20 m 41 cm.
- **Malá dělá kolem tečky slabý kužel,** 3,5° na každou stranu, ze světla, které projde skrz ni. Je
  tam kvůli střelbě zblízka, kde je tečka tak malá, že se může trefit mezi dva pláty.
- **Ve zbrani, která čte, je to obráceně:** dobře vidí místo tečky a trochu i to, co je kolem.
- **Na 3 mm sem nebo tam** v trubce nezáleží. Uvnitř je matně černá.
- **Čočky můžou být v hlavni i hlouběji,** až 10 cm za ústím, aby na ně nesvítilo slunce. V pušce na
  to místo je, v pistoli skoro ne.

#### Které čočky

**Dvojice nahoře je základ a jiné poslouží stejně nebo líp;** kdo zbraň staví, vybere podle toho,
jakou má hlaveň. Všechny jsou celé, průměr a ohnisko v mm:

| | 34,5 / 106 a 16,5 / 65 | 37 / 147 a 18 / 97 | 40 / 120 a 20 / 70 | 50 / 150 a 25 / 100 |
|---|---|---|---|---|
| kde koupit | [přední](https://pgi-shop.de/en/acrylic-lens-oe-34.5-mm-f-106-mm/), [malá](https://pgi-shop.de/acrylglas-linse-oe-16-5-mm-f-65-mm/), asi 90 Kč | [přední](https://pgi-shop.de/en/achromat-2-lens-oe-37-mm-f-147-3-mm/), [malá](https://pgi-shop.de/en/achromat-2-lens-oe-18-mm-f-97-mm/), asi 350 Kč | zatím nenalezeno | zatím nenalezeno |
| malá je za přední | 4 cm | 5,5 cm | 2,6 cm | 4,5 cm |
| od přední k LED nebo k fotodiodě | 10,6 cm | 14,7 cm | 12 cm | 15 cm |
| tečka na 5, 10, 20 m | 13, 22, 41 cm | 10, 17, 31 cm | 12, 20, 37 cm | 11, 18, 31 cm |
| správných ran ze 100 na oblek s [páskem se 120 LED na metr](../suit/README.cs.md#zbroj) | 78 | 86 | **90** | **92** |
| totéž s páskem s 240 | 88 | 91 | 92 | 92 |
| pro | nejlevnější a nejkratší, vejde se do nejtenčí hlavně | nejmenší tečka, koupí se ve stejném obchodě | nejlepší z krátkých | najde skoro každou ránu |
| proti | s řidším páskem polovina ran na 20 m nenajde nic | dlouhá a dražší | hlaveň širší o půl centimetru | hlaveň 5 cm, a dlouhá |

**Když svítí zbraň, je to jedno:** s kteroukoli z nich 80 až 82 ran ze 100. Jakoukoli jinou dvojici
spočítá [`calc/pairs.py`](../calc/pairs.py) a na obleku s pásky [`calc/shine.py`](../calc/shine.py).

### LED

**V hlavě, která svítí, je před LED 10 Ω.** V hale stačí jen asi 10 až 60 mA z 1,5 A, které LED
unese, a samotným napětím se tak malý proud nastavit nedá: mezi těmi hodnotami se změní o desetinu
voltu a o stejně se liší jedna LED od druhé ([`calc/level.py`](../calc/level.py)).

## Vývody procesoru

ISP3080-UX má kromě resetu a USB vyvedených 21 vývodů ([list
R7](https://www.insightsip.com/fichiers_insightsip/pdf/ble/ISP3080/isp_uwb_DS3080.pdf), 3). Co mají
zbraně, [výbušniny](../explosives/README.cs.md#vývody-procesoru) a
[odpalovač](../explosives/transmitter/README.cs.md) společné, to je všude na stejných vývodech.

| plošky | vývody | co |
|---|---|---|
| 57 | P0.10 | motorek: EN jeho stabilizátoru |
| 61 | P0.22 | hlava, rychlý: kód, když svítí; takt PPS k ní, když čte |
| 67 | P0.14 | hlava, rychlý: její UART, kdo a kam, když čte |
| 69 | P0.28 | schovaný pro hlavu: měří napětí, AIN4 |
| 73, 74 | P0.21, P0.06 | I2C k BQ25798 a k hlavě: k MCP4017 a TMP1075, když svítí, k jejímu procesoru, když čte |
| 75 | P0.25 | BQ25798: zapnutí nabíjení; jeho přerušení není zapojené, procesor se ho ptá |
| 76 | P0.05 | červená LED |
| 77, 78 | P0.27, P0.04 | SMBus k BQ40Z50-R2 |
| 79 | P0.26 | pojistka; v odstřelovací pušce závěr natažený nadoraz |
| 80 | P0.02 | spoušť |
| 82 | P0.03 | přepínač; v odstřelovací pušce zavřený závěr |
| 94 | P1.00 | SWO, ke [konektoru pro první program](../PROGRAM.cs.md#první-program) |

**Čtrnáct je zabraných, sedm volných** pro to, co zbraň ještě dostane.

- **Šest vývodů je jen pro pomalé signály,** do 10 kHz: P0.02, P0.03, P0.09, P0.10, P0.25 a P0.28
  ([Nordic, vývody nRF52833](https://docs.nordicsemi.com/r/bundle/ps_nrf52833/page/pin.html),
  aQFN73).
- **P0.09 a P0.10 jsou po startu vývody NFC,** obyčejné z nich udělá program.

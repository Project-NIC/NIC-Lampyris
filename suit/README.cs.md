<div align="center">

# Oblek

**Jedna hlavní jednotka s články na opasku a sedm částí těla, každá se svou vlastní deskou.**

↑ [Lampyris](../README.cs.md)

</div>

---

<p align="center"><img src="../pictures/suit.jpg" width="600" alt="Oblek zepředu a zezadu"/></p>

*Pracovní obrázek obleku, jak je navržený: jeho infračervené světlo je nakreslené fialově, okem ho
vidět není.*

![Oblek v blocích](blocks.cs.svg)

![Napájení obleku](power.cs.svg)

| část | co v ní je | co dělá |
|---|---|---|
| [hlavní jednotka](main-unit/README.cs.md), mezi lopatkami | procesor, nabíječka, zdroje, konektory všech linek | bez ní neběží nic |
| [opasek](belt/README.cs.md) | články, jejich hlídač, tlačítko | napájí oblek, zapíná ho a vypíná |
| [hlava](helmet/README.cs.md) | deska části těla, motorek, malá deska s UWB a čidlem světla | drží čas, mluví za oblek |
| [hruď](chest/README.cs.md) | deska části těla | vidí, nebo svítí |
| [záda](back/README.cs.md) | deska části těla; o motorku není rozhodnuto | vidí, nebo svítí |
| [ruka](arm/README.cs.md), levá a pravá | deska části těla s rádiem na krátkou vzdálenost, motorek | vidí, nebo svítí, drží zbraň a řekne výbušninám, čí ruka je u nich |
| [noha](leg/README.cs.md), levá a pravá | deska části těla, motorek | vidí, nebo svítí |

**Je [modulární](../README.cs.md#co-z-toho-postavit):** jen hruď a záda, jak to mají dnešní laser
game, nebo celý člověk. Co nikdo nechce, to se nezapojí.

**Všechny obleky mají stejné zapojení,** ať se postaví částí kolik chce: každá část je jedna linka,
a co chybí, po tom zůstane v hlavní jednotce prázdný konektor.

## Zbroj

**44 plátů, stejných, ať svítí kdokoli.** Světlo v nich jde oběma směry: od LED na hranách se plát
celý rozsvítí a čidla v něm vidí, co na něj dopadne.

![Řez plátem](armour/plate.cs.svg)

| část těla | plátů | kde | čidel | v plátu |
|---|---|---|---|---|
| každá ruka | 7 | tři kolem nadloktí, tři kolem předloktí, jeden na rukavici | 27 | tři podél každého plátu kolem ruky, nejvýš devět na rukavici |
| každá noha | 7 | tři kolem stehna, tři kolem bérce, jeden na botě | 27 | totéž, nejvýš devět na botě |
| hruď a břicho | 8 | hruď, dva na břiše, dva na každém boku, jeden pod opaskem | 18 | šest; po dvou; po jednom; čtyři |
| záda | 4 | záda, dva na žebrech, bedra | 18 | šest; po čtyřech; čtyři |
| hlava a krk | 4 | tři na helmě, nákrčník | 18 | po čtyřech; šest |

![Kde je všech 162 čidel](armour/sensors.cs.png)

- **Plát je jeden kus plastu,** čiré plexi silné 5 mm, matné z obou stran, za tepla ohnuté podle
  těla. Na předloktí má asi 9 × 22 cm a všechny dohromady váží asi 6 kg. Silné je 5 mm a ne 3 kvůli
  pevnosti: v ohybu vydrží skoro třikrát tolik a nad čidlem zbude 2,5 mm místo 0,5.
- **Zadní strana a hrany jsou natřené na bílo,** takže vracejí světlo zpátky do plátu. Čiré zůstanou
  jen dvě hrany s LED, pokud svítí oblek.
- **Na líci je černá nebo maskáčová barva, která propouští infračervené světlo.**
- **Počet čidel TSDP34156 se řídí oblekem, ne plátem:** devět na každém dílu ruky a nohy, 18 na
  hrudi s břichem, 18 na zádech a 18 na hlavě s krkem, dohromady 162, rozložených rovnoměrně po
  plátech toho dílu. Na rukavici a na botě jich je nejvýš devět: když má rukavice i zápěstí nebo je
  bota vyšší, část čidel se přesune na zápěstí a ke kolenu a končetina má pořád svých 27. **Část
  těla je udělaná na tenhle počet a unese jich nejvýš 32:** větší oblek dostane pár navíc tam, kde
  má větší pláty. Každé čidlo sedí v důlku vyvrtaném zespodu a jeho pouzdro zůstává pod plátem, asi
  4 mm.
- **Pokud svítí oblek,** je na obou rovných hranách plátu ještě pásek s infračervenými LED na
  940 nm, na středně velkém obleku asi 15 m, na větším víc. Jeho zdroj drží 6 V, takže svítí stejně
  od plných článků až po skoro prázdné. Čidla pak vidí výbuchy.

  **Hodí se kterýkoli z těchhle pásků,** na stejné hrany a ke stejné desce; vybere si ten, kdo oblek
  staví:

  | | kupovaný, 120 LED na metr | kupovaný, 240 LED na metr | na míru |
  |---|---|---|---|
  | co to je | [široký 8 mm](https://www.superlightingled.com/850nm-security-near-infrared-flood-light-strip-600led-2835-ir-tape-p-7088.html), na 12 V, stříhá se po 25 mm, 330 Ω na každé tři LED | [široký 8 mm](https://www.superlightingled.com/high-ir-emittance-smd2835-940nm-ir-led-strip-light-p-7253.html), na 12 V, stříhá se po 12,5 mm, 470 Ω na každé tři LED | široký 5 mm, jednotlivé LED asi po 2 cm, na napětí, které máme, 20 Ω na každé tři |
  | pro | nejlevnější, bere nejmíň a každá LED svítí víc: 6,7 mA | celkem víc světla a líp se vejde na krátké hrany | široký jako hrana a v odporech se ztratí málo |
  | proti | na 20 m slabý, pokud má zbraň čočku 34,5 mm | dražší a na každou LED zbude míň: 4,8 mA | musí se nakreslit a vyrobit |
  | oblek, když bliká | asi 4 A | asi 6 A | asi 7,5 A |
  | ruka nebo noha | 0,7 A | 1,1 A | 1,4 A |
  | správných ran ze 100, podle [čoček zbraně](../guns/README.cs.md#které-čočky) | 78 až 92 | 88 až 92 | 90 až 92 |
  | na jeden oblek | asi 2 100 Kč | asi 3 500 Kč | asi 4 500 Kč za první |

  Odpory jsou přečtené z fotek v obchodě; u prvního pásku z jeho verze na 850 nm, ta na 940 nm se
  vybírá na téže stránce. Kupovaný pásek široký 5 nebo 6 mm by na hranu sedl líp.
- **Jeden malý konektor na plát,** na trupu jeden na pás plátů: kontakt pro každé čidlo, 3,3 V, zem
  a dva pro LED, které zůstanou prázdné, když svítí zbraň; na ruce sedm, na rukavici 13. Každé čidlo
  má vlastní drát: dvě na jednom by mohla zaplnit tmu mezi dvěma záblesky kódu, šest period, protože
  jedno je vydá [až o pět period později](../sheets/README.cs.md) než druhé. Rozbitý plát se vymění.
- **Trup je z [pásů na suchý zip](armour/strip.cs.svg)** na pružném overalu, v pásu kolem břicha
  jsou tři pláty; **[končetina](armour/plates.cs.svg) má kolem sebe tři pláty** na pantech a přes
  loket a koleno misku na páscích.

**Co to dokáže,** ze 100 ran z pušky na 1 až 20 m, když je jedno čidlo z dvaceti mrtvé:

| | správná část | jiná | nic | započítá se i 15 až 35 cm vedle |
|---|---|---|---|---|
| svítí zbraň, jeden kód | 82 | 16 | 2 | 2 |
| svítí oblek, pásek se 120 LED na metr | 78 | 4 | 18 | 0 |
| svítí oblek, pásek s 240 | 88 | 6 | 6 | 0 |
| svítí oblek, pásek na míru | 90 | 7 | 3 | 0 |

Zbraň má čočky 34,5 a 16,5 mm; [jiné](../guns/README.cs.md#které-čočky) najdou víc. Spočítaly to
[`calc/pane.py`](../calc/pane.py), [`calc/plate.py`](../calc/plate.py) a
[`calc/shine.py`](../calc/shine.py) s černou, která propustí 90 %. Co je v tom ještě otevřené,
[ukáže odřezek](#jak-se-plát-vyrobí).

### Jak se plát vyrobí

| | co | proč zrovna tohle |
|---|---|---|
| deska | Plexiglas Satinice DC, litý, čirý, 5 mm | [matný z obou stran](https://www.zenit.cz/public/media/Plasty/Zenit_Cenik_Plasty_Plexiglas_Satinice_CZ.pdf) už z obchodu; výrobce říká, že [matný zůstane i po tvarování za tepla](https://cdn.shopify.com/s/files/1/0325/6857/3996/files/3773_Satinice_Tech_Data.pdf). Na drsné zadní straně by měla barva držet líp než na hladké; pod bílou je to světlu jedno |
| bílá | akrylový sprej Molotow One4All, signální bílá | je hlavně z vody, dobře kryje a podle [obchodu](https://modulor.de/en/molotow-one4all-acrylic-spray.html) drží na skle, plastu i polystyrenu; od silného rozpouštědla by plexi popraskalo |
| černá | Magic Black, matná, sprej | okem je černá a podle [prodejce](https://www.ebay.com/itm/176690783097) propouští 700 až 1 400 nm; v obyčejné černé jsou saze a ty [infračervené světlo zastaví](../OTHERS.cs.md#černá-a-maskáč) |

1. Deska se uřízne a za tepla ohne podle těla, je jedno, kterou stranou ven.
2. Zespodu se vyvrtají důlky, široké 5,1 mm a hluboké 2,5 mm ve špičce 118°, pomalu a vrtákem na
   plexi. Zůstanou matné, tak jak je vrták nechá.
3. Plát se vyžíhá, tedy ohřeje a pomalu ochladí: po ohýbání a vrtání v něm zůstane pnutí a to musí
   pryč [ještě před
   lakováním](https://www.zenit.cz/public/media/Plasty/Zenit_Montaz_Plasty_Plexiglas_Upravy_Povrchu.pdf)
   (1.2), jinak může pod barvou popraskat.
4. Umyje se v teplé vodě s trochou prostředku na nádobí a osuší hadrem, který nepouští chlupy.
5. Důlky se zaslepí; pokud svítí oblek, obě hrany, na které přijdou LED, se zalepí páskou.
6. Zadní strana a všechny ostatní hrany se nastříkají na bílo, v tenkých vrstvách, dokud přes ně
   ještě prosvítá lampa.
7. Líc se nastříká na černo, jen tolik, aby to krylo: každá vrstva navíc ubírá světlo.
8. Zaslepení se vyndá a zespodu přijdou čidla.

**Nejdřív na odřezku, ohnutém a vyžíhaném:** jestli plexi od černé nepopraská, protože její
rozpouštědlo není známé; jestli černá propouští infračervené světlo, což prozradí televizní ovladač
za ní, když se na něj kouká foťákem telefonu; a jestli obě barvy vydrží škrábání a rány. Potom jeden
celý plát s čidly na stole.

### Lisované, pro sérii

**Pláty se dají místo stříkání slisovat z vrstev.** Oblek, čidla i místa důlků zůstanou stejné.
První obleky jsou z kupovaných desek a sprejů, protože ty nepotřebují formu; každý druh plátu by
chtěl vlastní a druhů je patnáct.

| zvenku | co | proč |
|---|---|---|
| 1 | černá fólie z polykarbonátu, která propouští infračervené světlo, [Makrofol ST](https://solutions.covestro.com/-/media/covestro/solution-center/story/brochures/makrofol_st_automotive_flyer_en_digital.pdf) | místo černého spreje; výrobce ji určuje k zastřikování: vloží se do formy a plast se vstříkne za ni |
| 2 | tenká vrstva plexi | láme světlo míň než polykarbonát, takže co běží podél plátu, otočí se zpátky dřív, než dojde k černé |
| 3 | polykarbonát, asi 5 mm | samotný plát; neláme se jako plexi |
| 4 | bílá, fólie nebo druhý plast | vrací světlo zpátky a rozptyluje ho k čidlům |

**Vyrobit se to dá dvěma způsoby:**

- **Desky slisované za tepla,** na pár kusů: položí se na sebe, ohřejí a forma je najednou slisuje i
  ohne. Důlky se vyvrtají až potom, zespodu přes bílou; ta pak chybí jen nad čidlem.
- **Vstříknuté do formy,** na stovky obleků: tvar, matný líc i důlky vzniknou najednou, fólie se
  vloží předem. **Důlky musí vyjít matné:** s leštěnými najde správnou část 79 ran ze 100 místo 86
  ([`calc/pane.py`](../calc/pane.py)).

**Co udělají vrstvy,** čtyři záblesky, podle [`calc/pressed.py`](../calc/pressed.py):

| plát | správná část | jiná | započítá se i 15 až 35 cm vedle |
|---|---|---|---|
| plexi, černá i bílá přímo na něm, jako při stříkání | 87 | 13 | 10 |
| **polykarbonát, pod černou plexi, bílá přímo na něm** | 89 | 11 | 5 |
| polykarbonát s plexi z obou stran, bílá | 88 | 12 | 8 |
| totéž bez bílé vzadu | 54 | 46 | 82 |
| plexi, místo bílé zrcadlo z mnoha vrstev | 86 | 14 | 30 |

- **Bílá zůstane, ať jsou vrstvy jakékoli.** Vrstva otočí zpátky jen světlo, které běží podél plátu;
  rána na něj přijde zpříma a prošla by skrz. Bílá ji zachytí a rozptýlí do stran, což žádné zrcadlo
  neudělá.
- **Polykarbonát a plexi drží pevně u sebe,** aspoň podle
  [patentu](https://patents.google.com/patent/US12571940), kde se fólie z obou za tepla ohne, vloží
  do formy a nastříkne se na ni plast. Index lomu mají podle něj 1,59 a 1,49, stejně se s nimi
  počítá i tady.
- **Otevřené:** která fólie bude ta bílá a které druhy obou plastů.

### Deska části těla

**Všech sedm částí má stejnou desku.** Co se na ni osadí a co dělá její program, záleží na tom, kdo
svítí, a to není rozhodnuto.

| když svítí zbraň, část těla vidí | když svítí oblek, část těla svítí |
|---|---|
| ![Část těla, která vidí](part-sees.cs.svg) | ![Část těla, která svítí](part-shines.cs.svg) |

| část | její čidla, nejvýš 32 | její pásek, když svítí oblek, na střední velikosti | její [bit rámce](../PRINCIPLE.cs.md#kód-ve-světle) | rádio na ní |
|---|---|---|---|---|
| hlava s krkem | 18 | 1,6 m | 3 | ISP3080-UX, UWB |
| hruď s břichem | 18 | 1,4 m | 4 | – |
| záda | 18 | 1 m | 5 | – |
| levá ruka | 27 | 2,8 m | 6 | E73, ke zbrani |
| pravá ruka | 27 | 2,8 m | 7 | E73, ke zbrani |
| levá noha | 27 | 2,8 m | 8 | – |
| pravá noha | 27 | 2,8 m | 9 | – |

- **Která část to je, jí řekne [hlavní jednotka](main-unit/README.cs.md#linky)** podle konektoru,
  protože všech sedm desek je stejných.
- **Program je pokaždé jiný.** Když svítí zbraň, kouká pořád na všechna čidla, hledá v nich kódy a
  řekne hlavní jednotce, čí to bylo okénko. Když svítí oblek, počítá pulsy taktu PPS a rozsvítí tři
  bity rámce: start, svůj vlastní a stop; v čidlech hledá jen výbuchy.
- **Na vstupu každé desky je filtr,** tlumivka 2,2 µH a 20 µF keramiky, aby její měniče nerušily
  kabel a ostatní desky. **Na desce, která svítí, k němu patří dva polymerové kondenzátory 470 µF na
  10 V:** ruka nebo noha si na bliknutí vezme až 1,7 A, dodají to ony a kabelem jde nejvýš 0,3 A.
  Samotná tlumivka s keramikou by to pustila všechno (spočítal to
  [`calc/feed.py`](../calc/feed.py)).
- **Když svítí zbraň,** měnič, budič a tranzistor pro LED se neosadí a ty dva polymerové
  kondenzátory taky ne.

### Vývody procesoru v části těla

**Všechno se vejde: ruka, která toho má nejvíc, zabere 40 ze 49 vývodů STM32H523RET6, s 32 čidly
45.** Každý vývod a jeho funkce jsou ověřené podle listu ST (DS14540 Rev 3, tabulka 13, LQFP64).
Stejná deska je na každé části; co některá část nemá, to zůstane volné.

| vývody | jména | co |
|---|---|---|
| 8 až 11, 24, 25, 37 až 40, 51 až 53, 2 až 4 | PC0 až PC15 | čidla 1 až 16: celý port C |
| 26 až 28, 56 až 59, 61, 29, 33, 36 | PB0 až PB2, PB4 až PB8, PB10, PB12, PB15 | čidla 17 až 27 |
| 15, 22, 23, 44, 45 | PA1, PA6, PA7, PA11, PA12 | čidla 28 až 32, na větším obleku |
| 42, 43 | PA9, PA10 | hlavní jednotka, USART1: TX, RX |
| 16, 17 | PA2, PA3 | rádio té části, USART2: TX, RX; na ruce a na hlavě |
| 14 | PA0 | takt PPS, TIM2_CH1 |
| 21 | PA5 | motorek: EN jeho stabilizátoru |
| 41 | PA8 | když svítí oblek: kód, TIM1_CH1 |
| 20 | PA4 | když svítí oblek: jak silně, DAC1_OUT1 |
| 5, 6 | PH0, PH1 | krystal, 16 MHz |
| 46, 49, 55 | PA13, PA14, PB3 | SWDIO, SWCLK, SWO, [první program](../PROGRAM.cs.md#první-program) |
| 34, 35, 50, 54 | PB13, PB14, PA15, PD2 | volné |

- **27 čidel je na dvou portech,** takže na všechna stačí dvě čtení; když jich je víc, čte se i
  třetí port. V jakém pořadí na nich visí, je jedno, program si je srovná. 32 čidel zabere 3 až 27 %
  procesoru a 34 KB ([`calc/wires.py`](../calc/wires.py)).
- **Na všech jsou zapnuté vnitřní odpory procesoru nahoru,** takže nezapojený plát nebo utržený drát
  dá 1, tedy tmu, a oblek si ho nevšimne. Stejně je to s čidly [kroužku
  věže](../tower/README.cs.md#kroužek-na-sestřelení).
- **PB13 a PB14 zůstávají bez čidel:** jsou to vývody čipu pro USB-C. PB9 a PB11 na tomhle pouzdru
  nejsou.
- **PC13 až PC15** jsou jako výstupy slabé (poznámka 2 v listu), jako vstupy stačí. Krystal na
  32 kHz tu proto není, nikdo ho nepotřebuje.
- **PB4** je od začátku vývod JTAG s pull-upem; program si ho převezme, protože SWD se bez něj
  obejde.

## Kabely

Všechny ze stejného patch kabelu: kategorie 5e, čtyři kroucené páry, **lankové vodiče, AWG 26,**
izolace nejvýš 1,00 mm. U krabičky je kabel zalisovaný do konektoru **Molex Picoflex PF-50** s
8 kontakty, 90327-0308 na kabelu a 90814-0808 na desce: 1,2 A na kontakt, 30 zapojení, takže se
rozpojuje jen kvůli opravě. Konektory jsou uvnitř krabiček a každý kabel je hned vedle svého
konektoru pevně přichycený.

| kabel | kolik | pár 1 | pár 2 | pár 3 | pár 4 |
|---|---|---|---|---|---|
| linka části těla | nejvýš 7 | napětí baterky a zem | data k ní a zem | data od ní a zem | dva dráty [taktu PPS](main-unit/README.cs.md#linky): od hlavy, ke všem ostatním |
| opasek | 1 | [vlastní dráty](belt/README.cs.md#kabel-nahoru) | | | |

- **Všech sedm linek je stejných** a když se jedna zapojí do konektoru jiné, nic neshoří.
- **Jeden pár na napájení bohatě stačí:** hlava bere nejvýš asi 0,4 A, a to když jsou články skoro
  prázdné, a na 1,5 m tam a zpátky ztratí kabel 0,2 V (spočítáno); měniče v částech těla běží už od
  3,8 V.
- **Z dílu na díl jedné části** vedou čidla sousedních dílů k její desce vlastním kabelem, třeba z
  nadloktí a z rukavice na předloktí; navržený je se 17 dráty až pro devět čidel, na větším obleku s
  pár dráty navíc. Ani ten kabel, ani jeho konektor nejsou vybrané.
- **Každý kabel kromě toho k opasku má [vlastní pojistku](main-unit/README.cs.md#pojistky)** v
  hlavní jednotce.
- **Opasek má napájení po dvou párech,** takže jeden přetržený drát nic nezastaví.
- **Kabel opasku má 10 kontaktů,** 90327-0310 a 90814-0810, dva z nich volné: jeho páry vedou něco
  jiného, takže se do ostatních konektorů nesmí vejít.

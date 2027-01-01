<div align="center">

# Hlavní jednotka

**Jediná deska na zádech, bez které neběží nic.**

↑ [Oblek](../README.cs.md) · [Lampyris](../../README.cs.md)

</div>

---

![Hlavní jednotka v blocích](blocks.cs.svg)

**Jedna plochá deska mezi lopatkami,** všechny součástky na jedné straně: procesor, nabíječka,
zdroje a všechny konektory obleku. Magnetický konektor je na její spodní hraně.

<!-- the list: tools/parts.py -->

| díl | JLCPCB | kusů | na co |
|---|---|---|---|
| STM32H563VGT6 | C18221950 | 1 | procesor celého obleku |
| JST GH, 8 kontaktů | C265111 | 1 | [první program](../../PROGRAM.cs.md#první-program), s 10 kΩ |
| krystal 16 MHz | C13738 | 1 | jeho hodiny, se dvěma kondenzátory 10 pF |
| THVD1424 | C5359161 | 1 | slyší [takt PPS](#linky) |
| TPS25961 | C5571272 | 7 | [elektronické pojistky](#pojistky), na každou linku jedna |
| BQ25798 | C2876593 | 1 | [nabíječka](../../POWER.cs.md#nabíječka) |
| Promax NF2347-05B | – | 1 | magnetický konektor: nabíjení a USB |
| NIV1161MTWTAG | C2902289 | 1 | chrání data USB před 12 V |
| SMF12A | C19077506 | 1 | bere špičky na napájení z konektoru |
| TPS62933 | C3200405 | 1 | [4,0 V](../../POWER.cs.md#měniče) |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro čipy |
| Molex Picoflex, 8 kontaktů | C17451611, C17695965 | 7 | linky: hlava, hruď, záda, dvě ruce, dvě nohy |
| Molex Picoflex, 10 kontaktů | C392186, C588744 | 1 | opasek |

**Tady není:** rádio, motorek, čidla, články, tlačítko; články a jejich hlídač jsou na opasku.

<!-- the list ends -->

- **Ať se postaví částí těla kolik chce,** deska je stejná; co chybí, po tom zůstane prázdný
  konektor.
- **Nabíječka** a měniče jsou popsané v [napájení](../../POWER.cs.md).

## Linky

- **Sedm linek, jedna ke každé části těla, všechny stejné:** obyčejné dráty z procesoru do
  procesoru, 3,3 V na obou koncích, 500 000 Bd, jeden na data tam a jeden na data zpátky. Každý je
  zkroucený se svou vlastní zemí a na každém konci má v sérii 1 kΩ. Vývod, který přijímá, má zapnutý
  svůj pull-up, takže utržený kabel mlčí. Hlavní jednotka sama žádná čidla nečte.
- **Zásah, který musí cestou počkat za jinými dlouhými zprávami,** při téhle rychlosti dojde ze
  zápěstí do helmy nejvýš za 6,8 ms, a hráčova přihrádka přes UWB je 7,5 ms potom, co byl na řadě na
  zápěstí ([`calc/cycle.py`](../../calc/cycle.py)).
- **Hlavní jednotka řekne každé desce, která část těla je,** podle konektoru, do kterého je
  zapojená, protože desky jsou stejné. Dva prohozené kabely by tak prohodily i ruce, proto jsou
  konektory označené.
- **Z toho, co její části viděly, udělá jeden zásah:** kdo to byl a všechny části, které ho viděly.
- **Takt PPS je jeden signál pro všechny, po RS-485.** Dělá ho modul UWB v helmě: jeden puls na
  každý bit [světla](../../PRINCIPLE.cs.md#kód-ve-světle), 19 040 za vteřinu, když svítí oblek,
  a 9 520, když svítí zbraň, a jeden široký tam, kde začíná rámec tohohle hráče. Každá část pulsy
  počítá, takže blikají všechny spolu.
- **Posílá ho jeden THVD1424 v helmě po jednom páru,** rychlostí 500 kbit/s. V hlavní jednotce se
  čtvrté páry všech linek sejdou do hvězdy a žádný program v cestě není; slyší ho jeden THVD1424 v
  hlavní jednotce a po jednom na každé z dalších šesti částí. U každého THVD1424 je v každém drátu
  10 Ω a přes pár 2 kΩ. Kdyby pulsy přestaly, počítá každá část dál podle svého krystalu.
- **Tu hvězdu je potřeba vyzkoušet:** pravidlo TI je napsané pro odbočky z hlavního vedení, ne pro
  samotnou hvězdu.

## Zdroje

| zdroj | dělá ho, z výstupu SYS nabíječky | co napájí |
|---|---|---|
| napětí baterky | přímo ze SYS | sedm částí těla, které mají vlastní měniče |
| 4,0 V | TPS62933 | TPS7A2033 procesoru |
| 3,3 V | TPS7A2033 ze 4,0 V | procesor a malé čipy jednotky |

## Pojistky

**Každá větev jde z hlavní jednotky přes vlastní malou elektronickou pojistku,** všech sedm je v
řadě vedle konektorů. Když se kabel přimáčkne nebo na něm něco odejde, vypne se jen ta větev a
zbytek obleku hraje dál.

- **TPS25961** ([list](https://www.ti.com/lit/ds/symlink/tps25961.pdf)) bere 2,7 až 19 V a je ve
  všech sedmi větvích stejná. Zkrat zastaví asi za 5 µs, třikrát to zkusí znovu a pak zůstane
  vypnutá, dokud se její vývod EN nestáhne dolů.
- **Každá je na 0,9 A,** nastavuje to 56 kΩ: je to víc než dvojnásobek toho, co bere nejvýš hlava, a
  míň než 1,2 A na kontakt. Stačí to i pro část, která svítí: co si vezme na bliknutí, to dodá
  [filtr na její desce](../README.cs.md#deska-části-těla) a kabelem jde nejvýš 0,3 A. Když se oblek
  zapne, kondenzátory se tam nabijí asi za 9 ms a pojistka jich i horká vydrží přes 20 (její list,
  obrázek 8-2).
- **Procesor je zapíná jednu po druhé,** každou vývodem EN: nejdřív hlavu, pak hruď, záda, ruce a
  nohy, po 20 ms, takže je celý oblek nahoře asi za 0,15 s. Kondenzátory si tak z článků berou míň
  než 1 A místo přes 6 naráz. Do té doby drží každou pojistku vypnutou odpor. Spadlou pojistku
  procesor stejně zase zapne a oblek se kvůli tomu nevypíná.
- **Její hranici napětí** posouvají dva odpory asi na 9 V, protože sama od sebe vypíná už při 6 V.

Kabel opasku žádnou nepotřebuje, na jeho druhém konci je hlídač článků.

## Vývody procesoru

**Všechno se vejde: z 80 vývodů je zabraných 35.** Každý vývod a jeho funkce jsou ověřené podle
listu ST (DS14258 Rev 6, tabulka 14, LQFP100) a každá sběrnice má svoje vývody vedle sebe.

| vývody | jména | co |
|---|---|---|
| 23 | PA0 | takt PPS z THVD1424, TIM2_CH1 |
| 25, 26 | PA2, PA3 | hlava, USART2: TX, RX |
| 38, 39 | PE7, PE8 | hruď, UART7: RX, TX |
| 78, 79 | PC10, PC11 | záda, UART4: TX, RX |
| 55, 56 | PD8, PD9 | levá ruka, USART3: TX, RX |
| 61, 62 | PD14, PD15 | pravá ruka, UART9: RX, TX |
| 63, 64 | PC6, PC7 | levá noha, USART6: TX, RX |
| 68, 69 | PA9, PA10 | pravá noha, USART1: TX, RX |
| 40 až 46 | PE9 až PE15 | EN [pojistek](#pojistky): hlava, hruď, záda, levá a pravá ruka, levá a pravá noha |
| 92, 93 | PB6, PB7 | I2C1 k BQ25798 |
| 90, 91 | PB4, PB5 | BQ25798: jeho přerušení, zapnutí nabíjení |
| 95, 96 | PB8, PB9 | I2C4 jako SMBus k BQ40Z50-R2 na opasku |
| 70, 71 | PA11, PA12 | USB |
| 12, 13 | PH0, PH1 | krystal |
| 72, 76, 89 | PA13, PA14, PB3 | SWD: data a hodiny, a SWO, ke [konektoru](../../PROGRAM.cs.md#první-program) |

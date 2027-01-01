<div align="center">

# Ruka

**Nadloktí, předloktí a rukavice a zápěstí, které drží zbraň téhle ruky.**

↑ [Oblek](../README.cs.md) · [Lampyris](../../README.cs.md)

</div>

---

![Ruka, celé zapojení](blocks.cs.svg)

Oblek má dvě, levou a pravou, obě stejné. **Čárkovaný rámeček je jeden ze dvou:** tahle část buď
[vidí](../part-sees.cs.svg), nebo [svítí](../part-shines.cs.svg), jako [každá část
těla](../README.cs.md#deska-části-těla).

<!-- the list: tools/parts.py -->

| díl | JLCPCB | kusů | na co |
|---|---|---|---|
| STM32H523RET6 | C22456086 | 1 | [čte čidla téhle části, nebo ji rozsvěcí](../README.cs.md#deska-části-těla) |
| JST GH, 8 kontaktů | C265111 | 2 | pro každý ze dvou procesorů jeden: [první program](../../PROGRAM.cs.md#první-program), s 10 kΩ |
| krystal 16 MHz | C13738 | 1 | jeho hodiny, se dvěma kondenzátory 10 pF |
| Ebyte E73-2G4M08S1C | C356849 | 1 | zápěstí: rádio na krátkou vzdálenost a procesor nRF52840 |
| červená LED KT-0603R | C2286 | 1 | bliká s diodou zbraně, která se ptá, čí je ruka; s odporem |
| THVD1424 | C5359161 | 1 | slyší [takt PPS](../main-unit/README.cs.md#linky) |
| TPS62933 | C3200405 | 1 | [vlastní napájení](../../POWER.cs.md#měniče) z napětí baterky: 4,0 V |
| 2,2 µH, 20 µF | – | od každého 1 | [filtr](../README.cs.md#deska-části-těla) na vstupu desky |
| polymerový kondenzátor 470 µF, 10 V | nevybráno | 0 nebo 2 | k tomu filtru, jen když svítí oblek |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro čipy |
| LCM1027A2445F | C2759984 | 1 | [motorek](../../POWER.cs.md#motorek) |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro motorek; spíná se jeho vývodem EN |
| B5819W | C8598 | 1 | dioda u motorku |
| čidla TSDP34156 | C511551 | 27 | [v plátech](../README.cs.md#zbroj) téhle části; nejvýš 32 |
| světlo téhle části | nevybráno | 0 nebo 1 | [jen když svítí oblek](../README.cs.md#deska-části-těla): pásky na plátech a co je napájí |
| Molex Picoflex, 8 kontaktů | C17451611, C17695965 | 1 | [linka](../README.cs.md#kabely) do hlavní jednotky |

**Tady není:** UWB, články, tlačítko, teploměr, magnetický konektor.

<!-- the list ends -->

- **Její deska je [stejná jako na každé části](../README.cs.md#deska-části-těla),** leží na
  předloktí a má na sobě rádio na krátkou vzdálenost. **Zápěstí na těchhle stránkách znamená právě to
  rádio:** mluví s tím, co ruka drží.
- **Drží zbraň své ruky.** Jedna ruka, jedna zbraň: spoušť se zmáčkne u zápěstí, LED zbraně a LED
  zápěstí blikají spolu a druhé zmáčknutí spouště [to
  potvrdí](../../RADIO.cs.md#párování-a-odemknutí). Se zbraní v každé ruce pracují obě, s jednou
  zbraní nemá rádio druhé ruky co dělat.
- **Její LED** je za malou dírkou v plátu předloktí, protože
  [černá](../README.cs.md#jak-se-plát-vyrobí) propouští světlo až od 700 nm a LED svítí na 615 až 630.
- **Výbušnině a [vlajce](../../flag/README.cs.md)** vedle sebe řekne, čí ruka to je: hráče, jeho roli a
  jeho tým.
- **Zbrani řekne,** čí je, jestli smí střílet a kolik je kolem světla, a předává dál její zásahy a
  rány. Jak spolu mluví, je na stránce [o rádiu](../../RADIO.cs.md#rádio-na-krátkou-vzdálenost).
- **Rádio má takt PPS po vlastním drátu,** ze stejného THVD1424 jako procesor ruky, takže ví, kdy je
  na řadě. Zbraň má čas sama ze stropu.
- **UWB nemá,** za oblek mluví hlava.

## Vývody rádia

Pět z 31, které má E73 vyvedené ([příručka
1.9](https://www.rcscomponents.kiev.ua/datasheets/e73-2g4m08s1c_usermanual_v1_9.pdf), 3). Vývody
druhého procesoru jsou [stejné na každé části
těla](../README.cs.md#vývody-procesoru-v-části-těla).

| plošky | vývody | co |
|---|---|---|
| 14 | P0.06 | takt PPS z THVD1424 |
| 15, 16 | P0.05, P0.08 | data k procesoru ruky a od něj: TX, RX |
| 20 | P0.12 | červená LED se svým odporem |
| 36 | P1.00 | SWO, ke [konektoru pro první program](../../PROGRAM.cs.md#první-program) |

## Co říká LED

<!-- the codes: tools/parts.py -->

| LED | co říká |
|---|---|
| bliká spolu se zbraní | zbraň se ptá, jestli je tahle ruka její; druhé stisknutí spouště řekne ano |
| tři bliknutí, zbraň taky | zbraň je jeho |
| dlouhé bliknutí, zbraň taky | zbraň zase nikomu nepatří |
| nesvítí | nikdo se na nic neptá |

<!-- the codes end -->

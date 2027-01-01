<div align="center">

# Hruď

**Hruď s břichem a boky: osm plátů, jedna deska.**

↑ [Oblek](../README.cs.md) · [Lampyris](../../README.cs.md)

</div>

---

![Hruď, celé zapojení](blocks.cs.svg)

**Čárkovaný rámeček je jeden ze dvou:** tahle část buď [vidí](../part-sees.cs.svg), nebo
[svítí](../part-shines.cs.svg), jako [každá část těla](../README.cs.md#deska-části-těla).

<!-- the list: tools/parts.py -->

| díl | JLCPCB | kusů | na co |
|---|---|---|---|
| STM32H523RET6 | C22456086 | 1 | [čte čidla téhle části, nebo ji rozsvěcí](../README.cs.md#deska-části-těla) |
| JST GH, 8 kontaktů | C265111 | 1 | [první program](../../PROGRAM.cs.md#první-program), s 10 kΩ |
| krystal 16 MHz | C13738 | 1 | jeho hodiny, se dvěma kondenzátory 10 pF |
| THVD1424 | C5359161 | 1 | slyší [takt PPS](../main-unit/README.cs.md#linky) |
| TPS62933 | C3200405 | 1 | [vlastní napájení](../../POWER.cs.md#měniče) z napětí baterky: 4,0 V |
| 2,2 µH, 20 µF | – | od každého 1 | [filtr](../README.cs.md#deska-části-těla) na vstupu desky |
| polymerový kondenzátor 470 µF, 10 V | nevybráno | 0 nebo 2 | k tomu filtru, jen když svítí oblek |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro čipy |
| čidla TSDP34156 | C511551 | 18 | [v plátech](../README.cs.md#zbroj) téhle části; nejvýš 32 |
| světlo téhle části | nevybráno | 0 nebo 1 | [jen když svítí oblek](../README.cs.md#deska-části-těla): pásky na plátech a co je napájí |
| Molex Picoflex, 8 kontaktů | C17451611, C17695965 | 1 | [linka](../README.cs.md#kabely) do hlavní jednotky |

**Tady není:** rádio, motorek, články, tlačítko, teploměr, magnetický konektor.

<!-- the list ends -->

- **Její deska je [stejná jako na každé části](../README.cs.md#deska-části-těla).** Sedí za pláty na
  hrudi a její linka vede přes rameno na záda.
- **Rádio nemá.** V [nejmenším obleku](../../README.cs.md#co-z-toho-postavit), který nemá helmu, se do ní dá
  zapojit malá deska s UWB.

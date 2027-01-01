<div align="center">

# Odpalovač

**Odpaluje nálože přes UWB.**

↑ [Výbušniny](../README.cs.md) · [Lampyris](../../README.cs.md)

</div>

---

![Celé zapojení](blocks.cs.svg)

<!-- the list: tools/parts.py -->

| díl | JLCPCB | kusů | na co |
|---|---|---|---|
| Insight SiP ISP3080-UX | C40602885 | 1 | procesor nRF52833, UWB, rádio na krátkou vzdálenost, USB |
| JST GH, 8 kontaktů | C265111 | 1 | [první program](../../PROGRAM.cs.md#první-program), s 10 kΩ |
| spínač | libovolný | 1 | odpalovací tlačítko: budí ho a odpálí |
| JST GH, 2 kontakty | C189893 | 1 | dráty ke spínačům |
| červená LED KT-0603R | C2286 | 1 | ukazuje stav |
| FUET-1230 | C391037 | 1 | [pípák](../README.cs.md#pípák), se dvěma odpory |
| LCM1027A2445F | C2759984 | 1 | [motorek](../../POWER.cs.md#motorek) |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro motorek; spíná se jeho vývodem EN |
| B5819W | C8598 | 1 | dioda u motorku |
| článek LiFePO4 FBTECH IFR18650, 2 Ah | – | 2 | [napájení](../../POWER.cs.md#články), v sérii |
| termistor 103AT-2 | – | 2 | na článcích: pro hlídač a pro nabíječku |
| Amass XT30U-F | C99102 | 1 | na článcích: jejich proud |
| Amass XT30U-M | C99101 | 1 | na drátech připájených do desky |
| JST XHP-4 | C144403, C140573 | 1 | na článcích: jejich tenké dráty |
| JST XH, 4 kontakty | C144395 | 1 | jeho druhá půlka, na desce |
| Littelfuse 0451005.MRL | C48467 | 1 | [tavná pojistka článků](../../POWER.cs.md#články), 5 A, hned u jejich konektoru |
| BQ40Z50-R2 | C2845123 | 1 | [hlídá články](../../POWER.cs.md#hlídač-a-tlačítko) |
| AON7544 | C315567 | 2 | odpojí články od zbytku |
| spínač | libovolný | 1 | tlačítko: podržet vteřinu, zapnout nebo vypnout |
| zelená LED KT-0805G | C2297 | 5 | tester: jak jsou články plné |
| BQ25798 | C2876593 | 1 | [nabíječka](../../POWER.cs.md#nabíječka) |
| Promax NF2347-05B | – | 1 | magnetický konektor: nabíjení a USB |
| NIV1161MTWTAG | C2902289 | 1 | chrání data USB před 12 V |
| SMF12A | C19077506 | 1 | bere špičky na napájení z konektoru |
| TPS70950 | C96028 | 1 | 5,0 V pro USB, jen se zapojeným kabelem |
| TPS62933 | C3200405 | 1 | [4,0 V](../../POWER.cs.md#měniče) |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro čipy |

**Tady není:** obě Hallova čidla, infračervené a bílé LED s tím, co je napájí, čidlo světla,
teploměr.

<!-- the list ends -->

Cívky, kondenzátory a malé odpory přijdou se schématem.

Je to [deska výbušnin](../README.cs.md#deska) s odpalovacím tlačítkem pod krytem, na drátu pro
spínače. Nemá infračervené světlo ani bílý záblesk, takže ani nic z toho, co je napájí, a nemá ani
čidlo světla. Stav ukazuje červená LED.

**Patří ke své náloži, ne k hráči.** Na [serveru](../../arena/server/README.cs.md) se oba přidají
jako jedna sada, s týmem, ke kterému patří, a zůstanou spolu, i když se vypnou. Jeden odpalovač může
mít náloží víc.

- **Stisknout ho může kdokoli,** i cizí, který ho sebere. Kdo ho stiskl, nikdo neví.
- **Zápěstí nepotřebuje,** mluví přes UWB sám,
  [v přihrádce své nálože](../../RADIO.cs.md#cyklus): v jednom cyklu nálož, v dalším odpalovač. Víc
  náloží se ve svých cyklech střídá.

**Cesta povelu:**

1. Stiskne se odpalovací tlačítko. Odpalovač řekne přes UWB, že nálože jeho sady mají vybuchnout, a
   opakuje to, dokud mu to některý Anchor nepotvrdí.
2. Server dá povel Anchorům a řekne, ve kterém cyklu mají vybuchnout.
3. Anchory to říkají jeden po druhém, takže to nálož slyší několikrát, a všechny nálože vybuchnou
   naráz.

Od tlačítka k výbuchu to trvá nejvýš 0,34 s (spočítáno v
[`calc/cycle.py`](../../calc/cycle.py)). Funguje všude, kde ho slyší nějaký Anchor.

**Usne,** když ho 5 minut nikdo nestiskl, je to [registr](../../REGISTERS.cs.md). Odpalovací
tlačítko ho pak [probudí](../../POWER.cs.md#spánek-a-probuzení) a tím samým stiskem i odpálí, asi o
půl vteřiny později. To je odhad, protože nejdřív musí chytit čas ze stropu.

## Co říká LED

<!-- the codes: tools/parts.py -->

| LED | co říká |
|---|---|
| tři bliknutí | je vzhůru a má svoje číslo |
| pak pět rychlých | dochází jí články |
| bliknutí každé dvě vteřiny | je vzhůru a neslyší strop |
| jedno bliknutí | Anchor povel přijal |
| dvě krátká slabá každých 5 vteřin | je odjištěný: může odpálit svoje nálože |
| vteřinu svítí, vteřinu ne | nabíjí se |
| svítí pořád | je na kabelu a nabitá |
| nesvítí | spí, nebo je vypnutá |
| LED testeru po krátkém stisknutí tlačítka | čím víc jich svítí, tím plnější články; pak zase zhasnou |

<!-- the codes end -->

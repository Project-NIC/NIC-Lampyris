<div align="center">

# Odstřelovací puška

**Střílí po jedné ráně a nabíjí se závěrem.**

↑ [Zbraně](../README.cs.md) · [Lampyris](../../README.cs.md)

</div>

---

![Celé zapojení](blocks.cs.svg)

**Čárkovaný rámeček je jedna ze [dvou hlav](../README.cs.md#hlava):** buď
[svítí](../head-shines.cs.svg), nebo [čte](../head-reads.cs.svg).

<!-- the list: tools/parts.py -->

| díl | JLCPCB | kusů | na co |
|---|---|---|---|
| Insight SiP ISP3080-UX | C40602885 | 1 | procesor nRF52833, UWB, rádio na krátkou vzdálenost, USB |
| JST GH, 8 kontaktů | C265111 | 1 | [první program](../../PROGRAM.cs.md#první-program), s 10 kΩ |
| spínač | libovolný | 1 | spoušť: střílí a budí zbraň |
| Hallovo čidlo DRV5032ZEDBZR | C266118 | 1 | [závěr](../README.cs.md#závěr) je natažený až dozadu |
| Hallovo čidlo DRV5032ZEDBZR | C266118 | 1 | závěr je zavřený |
| magnet, 6 × 6 mm | – | 1 | v závěru |
| LCM1027A2445F | C2759984 | 1 | [motorek](../../POWER.cs.md#motorek) |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro motorek; spíná se jeho vývodem EN |
| B5819W | C8598 | 1 | dioda u motorku |
| červená LED KT-0603R | C2286 | 1 | ukazuje stav |
| TMP1075DGKR | C2864807 | 0 nebo 1 | [teploměr](../../PRINCIPLE.cs.md#teploměr), v hlavě; nepovinný |
| hlava | nevybráno | 1 | [není rozhodnuto](../README.cs.md#hlava) |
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
| BQ25798 | C2876593 | 1 | [nabíječka](../../POWER.cs.md#nabíječka) |
| Promax NF2347-05B | – | 1 | magnetický konektor: nabíjení a USB |
| NIV1161MTWTAG | C2902289 | 1 | chrání data USB před 12 V |
| SMF12A | C19077506 | 1 | bere špičky na napájení z konektoru |
| TPS70950 | C96028 | 1 | 5,0 V pro USB, jen se zapojeným kabelem |
| TPS62933 | C3200405 | 1 | [4,0 V](../../POWER.cs.md#měniče) |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro čipy |

**Tady není:** pojistka, přepínač, bílé LED, pípák, LED testeru; ani čidlo světla, jak je světlo,
řekne zbrani zápěstí.

<!-- the list ends -->

Cívky, kondenzátory a malé odpory přijdou až se schématem.

**Po každé ráně se [závěr](../README.cs.md#závěr) natáhne nadoraz, půl vteřiny se tam podrží a
dorazí se zpátky dopředu.** Magnet v něm poznají dvě Hallova čidla; jsou na drátech, na kterých mají
ostatní zbraně pojistku a přepínač. Deska je [ve všech zbraních stejná](../README.cs.md#deska).

## Co říká LED

<!-- the codes: tools/parts.py -->

| LED | co říká |
|---|---|
| tři bliknutí | je vzhůru, nebo našla svou ruku |
| pak pět rychlých | dochází jí články |
| bliknutí každé dvě vteřiny | je vzhůru a není u ní žádné zápěstí |
| jedno bliknutí | závěr ji nabil |
| bliká spolu se zápěstím | ptá se, jestli je tahle ruka její |
| dlouhé bliknutí, zápěstí taky | zase nikomu nepatří |
| dvě krátká slabá každých 5 vteřin | je odjištěná: je nabitá |
| vteřinu svítí, vteřinu ne | nabíjí se |
| svítí pořád | je na kabelu a nabitá |
| nesvítí | není nabitá, nesmí střílet, spí, nebo je vypnutá |

<!-- the codes end -->

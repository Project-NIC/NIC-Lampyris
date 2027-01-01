<div align="center">

# Mina s lankem

**Vybuchne, když někdo zakopne o její lanko, a celý výbuch jde jedním směrem.**

↑ [Výbušniny](../README.cs.md) · [Lampyris](../../README.cs.md)

</div>

---

![Celé zapojení](blocks.cs.svg)

<!-- the list: tools/parts.py -->

| díl | JLCPCB | kusů | na co |
|---|---|---|---|
| Insight SiP ISP3080-UX | C40602885 | 1 | procesor nRF52833, UWB, rádio na krátkou vzdálenost, USB |
| JST GH, 8 kontaktů | C265111 | 1 | [první program](../../PROGRAM.cs.md#první-program), s 10 kΩ |
| Hallovo čidlo DRV5032ZEDBZR | C266118 | 1 | kolík |
| Hallovo čidlo DRV5032ZEDBZR | C266118 | 1 | lanko |
| odpor 1 MΩ | – | 2 | drží výstup Hallova čidla nahoře |
| magnet, 6 × 6 mm | – | 2 | před Hallovým čidlem: v kolíku, na lanku |
| infračervená LED SFH 4240-Z | C2900322 | 33 | [výbuch](../README.cs.md#koho-zasáhne): trefuje obleky |
| odpor asi 1 Ω | – | 11 | u každé řady tří infračervených LED jeden |
| TPS62933 | C3200405 | 1 | napětí infračervených LED |
| MCP4017 | C48820138 | 1 | nastavuje to napětí: jak silně svítí |
| AO3400A | C20917 | 1 | bliká jimi kód |
| UCC27517DBVR | C99395 | 1 | budí ten tranzistor, k němu 1 µF; než naběhne program, drží ho vypnutý |
| bílá LED 2835, 5000 K | C210317 | 32 | [bílý záblesk](../README.cs.md#bílý-záblesk) |
| odpor 10 Ω | – | 32 | u každé bílé LED jeden |
| AL8843SP-13 | C507866 | 1 | drží proud záblesku |
| SS34 | C8678 | 1 | dioda k AL8843 |
| 33 µH, 0,05 Ω, 10 µF | – | od každého 1 | cívka, odpor a kondenzátor k AL8843 |
| LTR-329ALS-01 | C284894 | 1 | světlo v okolí: ve tmě ztlumí záblesk i červenou LED |
| červená LED KT-0603R | C2286 | 1 | ukazuje stav |
| FUET-1230 | C391037 | 1 | [pípák](../README.cs.md#pípák), se dvěma odpory |
| LCM1027A2445F | C2759984 | 1 | [motorek](../../POWER.cs.md#motorek) |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro motorek; spíná se jeho vývodem EN |
| B5819W | C8598 | 1 | dioda u motorku |
| TMP1075DGKR | C2864807 | 0 nebo 1 | [teploměr](../../PRINCIPLE.cs.md#teploměr); nepovinný |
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

**Tady není:** spínač a jeho konektor.

<!-- the list ends -->

Cívky, kondenzátory a malé odpory přijdou se schématem.

- **Lanko** má na konci magnet, před druhým Hallovým čidlem. Kdo o lanko zakopne, magnet odtáhne a
  mina vybuchne. Obyčejný spínač by stačil taky, na drátu, kde má granát páku; deska má místo na
  obojí.
- **Kolík** je její jediná pojistka, na dobu, než se lanko natáhne. Dokud je zastrčený, mina si
  lanka nevšímá.
- **Je to ta směrová.** LED má stejně jako ostatní, infračervených i bílých, ale všechny koukají
  dopředu, takže celý výbuch jde jedním směrem a dosáhne dvakrát dál: oblek před ní chytí každý
  výbuch až na 15 m a na 20 skoro každý, zatímco ostatní jsou
  [jisté do 8](../README.cs.md#koho-zasáhne). Za ní nikoho nezasáhne
  ([`calc/blast.py`](../../calc/blast.py)).

Deska je [stejná ve všech výbušninách](../README.cs.md#deska).

## Co říká LED

<!-- the codes: tools/parts.py -->

| LED | co říká |
|---|---|
| tři bliknutí | je zapnutá a má svoje číslo |
| pak pět rychlých | dochází jí články |
| bliknutí každé dvě vteřiny | je zapnutá a strop ji ještě nepřijal |
| jedno bliknutí | kolík vytažený: je odjištěná; kolík zpátky: je zajištěná |
| dvě krátká slabá každých 5 vteřin | je odjištěná |
| vteřinu svítí, vteřinu ne | nabíjí se |
| svítí pořád | je na kabelu a nabitá |
| nesvítí | spí, nebo je vypnutá |
| LED testeru po krátkém stisknutí tlačítka | čím víc jich svítí, tím plnější články; pak zase zhasnou |

<!-- the codes end -->

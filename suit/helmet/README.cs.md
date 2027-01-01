<div align="center">

# Hlava

**Lehká helma a nákrčník: drží čas a mluví za oblek.**

↑ [Oblek](../README.cs.md) · [Lampyris](../../README.cs.md)

</div>

---

![Hlava, celé zapojení](blocks.cs.svg)

V helmě jsou dvě desky: [ta, kterou má každá část těla](../README.cs.md#deska-části-těla), a malá s
UWB. **Čárkovaný rámeček je jeden ze dvou:** tahle část buď [vidí](../part-sees.cs.svg), nebo
[svítí](../part-shines.cs.svg), jako [každá část těla](../README.cs.md#deska-části-těla).

<!-- the list: tools/parts.py -->

| díl | JLCPCB | kusů | na co |
|---|---|---|---|
| STM32H523RET6 | C22456086 | 1 | [čte čidla téhle části, nebo ji rozsvěcí](../README.cs.md#deska-části-těla) |
| JST GH, 8 kontaktů | C265111 | 2 | pro každý ze dvou procesorů jeden: [první program](../../PROGRAM.cs.md#první-program), s 10 kΩ |
| krystal 16 MHz | C13738 | 1 | jeho hodiny, se dvěma kondenzátory 10 pF |
| Insight SiP ISP3080-UX | C40602885 | 1 | UWB a procesor nRF52833, obě antény uvnitř, na vlastní malé desce |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro tu desku |
| LTR-329ALS-01 | C284894 | 1 | na té desce: [světlo v okolí](#čidlo-světla) |
| TMP1075DGKR | C2864807 | 1 | na té desce: [teploměr](../../PRINCIPLE.cs.md#teploměr) obleku, vedle čidla světla |
| u-blox DAN-F10N | – | 0 nebo 1 | [GPS, jen venku](#gps-na-hraní-venku), na vlastní desce 70 × 70 mm |
| JST GH, 6 kontaktů | C133065 | 1 nebo 2 | dráty mezi tou deskou a deskou s UWB |
| THVD1424 | C5359161 | 1 | dává [takt PPS](../main-unit/README.cs.md#linky) celému obleku |
| TPS62933 | C3200405 | 1 | [vlastní napájení](../../POWER.cs.md#měniče) z napětí baterky: 4,0 V |
| 2,2 µH, 20 µF | – | od každého 1 | [filtr](../README.cs.md#deska-části-těla) na vstupu desky |
| polymerový kondenzátor 470 µF, 10 V | nevybráno | 0 nebo 2 | k tomu filtru, jen když svítí oblek |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro čipy |
| LCM1027A2445F | C2759984 | 1 | [motorek](../../POWER.cs.md#motorek) |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro motorek; spíná se jeho vývodem EN |
| B5819W | C8598 | 1 | dioda u motorku |
| čidla TSDP34156 | C511551 | 18 | [v plátech](../README.cs.md#zbroj) téhle části; nejvýš 32 |
| světlo téhle části | nevybráno | 0 nebo 1 | [jen když svítí oblek](../README.cs.md#deska-části-těla): pásky na plátech a co je napájí |
| Molex Picoflex, 8 kontaktů | C17451611, C17695965 | 1 | [linka](../README.cs.md#kabely) do hlavní jednotky |

**Tady není:** články, tlačítko, magnetický konektor.

<!-- the list ends -->

- **Bere si [čas](../../RADIO.cs.md#jedny-hodiny-pro-všechny-anchory) z Anchorů** a dává celému
  obleku [takt PPS](../main-unit/README.cs.md#linky), jeden puls na každý bit světla. Z toho, co
  hlava vysílá, server pozná, [kde hráč je](../../RADIO.cs.md#kdo-dělá-co).
- **Nosí na server, co oblek hlásí,** a zpátky to, co server nařídí. Modul UWB mluví s procesorem
  hlavy po sériové lince a ten s [hlavní jednotkou](../main-unit/README.cs.md#linky).
- **Deska s UWB je samostatná,** protože je i v každém [Anchoru](../../arena/anchor/README.cs.md),
  tam bez čidla světla a teploměru. Je nahoře na helmě, kde mezi ní a stropem nic z hráče nestojí.
  Kdo hraje bez helmy, nosí ji na rameni, zapojenou do desky jiné části těla, a takt PPS pak dává
  THVD1424 té části; tam mu ale vlastní tělo zakryje asi polovinu Anchorů a [poloha se plete asi
  dvakrát tolik](../../RADIO.cs.md#jak-přesná-je-poloha). Konektor mezi oběma deskami není vybraný.
  Zbraně, výbušniny a věž mají modul na vlastní desce.
- **K anténě nesmí žádný kov ani článek,** proto je motorek dál od ní. Na desce je modul u kraje,
  nejvýš 1 mm od něj, a kolem antény, na ploše 22 × 5 mm, není měď v žádné vrstvě ([jeho
  list](https://www.mouser.com/datasheet/3/1572/1/isp_uwb_DS3080.pdf), R7, 4.3).

## Vývody modulu UWB

Deset z 21, které má ISP3080-UX [vyvedené](../../guns/README.cs.md#vývody-procesoru), z toho čtyři
jen pro [GPS](#gps-na-hraní-venku), takže se všechno vejde. Vývody druhého procesoru jsou [stejné na
každé části těla](../README.cs.md#vývody-procesoru-v-části-těla).

| plošky | vývody | co |
|---|---|---|
| 73, 74 | P0.21, P0.06 | I2C k LTR-329ALS-01 a TMP1075 |
| 76 | P0.05 | GPS: její reset, jen se stahuje k zemi |
| 77, 78 | P0.27, P0.04 | data do GPS a z ní: TX, RX |
| 79 | P0.26 | pulz z GPS, jen vstup |
| 86, 88 | P0.07, P1.09 | data k procesoru hlavy a od něj: TX, RX |
| 90 | P0.08 | takt PPS k tomu procesoru a k THVD1424 |
| 94 | P1.00 | SWO, ke [konektoru pro první program](../../PROGRAM.cs.md#první-program) |

## GPS na hraní venku

**Malá deska s modulem u-blox DAN-F10N nahoře na helmě,** zapojená do desky s UWB. V hale tam není.
K čemu je dobrá, je u [arény](../../arena/README.cs.md#venku).

- **Modul má anténu rovnou na sobě** a poslouchá GPS, Galileo a BeiDou ve dvou pásmech, L1 a L5,
  takže mu odrazy od zdí vadí míň než přijímači s jedním pásmem. 20 × 20 × 8 mm, 17,5 g, asi 17 USD
  ([Future](https://www.futureelectronics.com/p/semiconductors--wireless-rf--rf-modules-solutions--gps/dan-f10n-00b-u-blox-5204624)).
- **Jeho deska má 70 × 70 mm a pod ním samou měď,** modul je uprostřed. Měď je součástí antény a
  drží od ní hlavu; pod 40 × 40 mm slyší o hodně hůř. Do 10 mm od modulu nesmí nic stát a kryt je
  nejmíň 5 mm nad ním ([návod k
  zapojení](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_IntegrationManual_UBXDOC-963802114-13252.pdf),
  R03, 4.3 a 4.5).
- **Leží vedle desky s UWB, žádná není nad druhou.** Jak blízko u sebe můžou být, to se musí
  zkusit: antény tam [nechtějí u sebe žádný kov](#hlava).
- **Z jejího pulzu dělá modul UWB takt PPS pro celý oblek,** stejně jako ho v hale dělá z Anchorů;
  zbytek obleku rozdíl nepozná.
- **Polohu dává až sedmkrát za vteřinu**
  ([list](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf),
  R05, tabulka 1) procesoru u UWB a helma ji řekne, [když mluví](../../RADIO.cs.md#kdo-co-říká),
  jako registr [poloha z GPS](../../REGISTERS.cs.md#co-cítí).
- **Po zapnutí** hledá družice asi půl minuty, a to pod volným nebem.

JST GH se šesti kontakty, na každé desce jeden, dráty jdou rovně:

| kontakt | co |
|---|---|
| 1 | 3,3 V z napájení desky s UWB |
| 2 | zem |
| 3 | data do GPS |
| 4 | data z ní |
| 5 | její pulz, jednou za vteřinu: [čas](../../RADIO.cs.md#venku-bez-uwb) |
| 6 | její reset |

- **Napájení stačí na obojí:** GPS bere 24 mA, při startu nejvýš 100 (tabulka 14), UWB 72, když
  poslouchá; TPS7A2033 dá 300.
- **Zapojuje se, jen když je oblek vypnutý.** Napájení jí nesmí naskočit rychleji než 25 µs na volt
  (tabulka 11), a kontakt spojený rukou to umí.
- **Drát s pulzem nesmí při startu nic držet u země,** jinak modul místo práce čeká na nový program
  (tabulka 9, poznámka 13).

## Čidlo světla

Je nahoře na helmě pod čirým okénkem. Čte ho ISP3080-UX a posílá to dolů s ostatními daty. Podle něj
se nastavují světla, ať už to nakonec budou kterákoli.

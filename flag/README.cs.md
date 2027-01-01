<div align="center">

# Vlajka

**Jedna nebo dvě na tým: řekne, kdo ji nese a jestli je doma.**

↑ [Lampyris](../README.cs.md)

</div>

---

![Celé zapojení](blocks.cs.svg)

<!-- the list: tools/parts.py -->

| díl | JLCPCB | kusů | na co |
|---|---|---|---|
| Insight SiP ISP3080-UX | C40602885 | 1 | procesor nRF52833, UWB, rádio na krátkou vzdálenost, USB |
| JST GH, 8 kontaktů | C265111 | 1 | [první program](../PROGRAM.cs.md#první-program), s 10 kΩ |
| Hallovo čidlo DRV5032ZEDBZR | C266118 | 1 | stojí doma |
| odpor 1 MΩ | – | 1 | drží výstup Hallova čidla nahoře |
| magnet, 6 × 6 mm | – | 1 | ve stojanu, před Hallovým čidlem |
| bílá LED 2835, 5000 K | C210317 | 32 | svit vlajky přes plast v barvě týmu |
| odpor 10 Ω | – | 32 | u každé bílé LED jeden |
| AL8843SP-13 | C507866 | 1 | drží proud svitu |
| SS34 | C8678 | 1 | dioda k AL8843 |
| 33 µH, 0,05 Ω, 10 µF | – | od každého 1 | cívka, odpor a kondenzátor k AL8843 |
| LTR-329ALS-01 | C284894 | 1 | světlo v okolí: ve tmě ztlumí vlajku i červenou LED |
| červená LED KT-0603R | C2286 | 1 | ukazuje stav |
| FUET-1230 | C391037 | 1 | [pípák](../explosives/README.cs.md#pípák), se dvěma odpory |
| LCM1027A2445F | C2759984 | 1 | [motorek](../POWER.cs.md#motorek) |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro motorek; spíná se jeho vývodem EN |
| B5819W | C8598 | 1 | dioda u motorku |
| článek LiFePO4 FBTECH IFR18650, 2 Ah | – | 2 | [napájení](../POWER.cs.md#články), v sérii |
| termistor 103AT-2 | – | 2 | na článcích: pro hlídač a pro nabíječku |
| Amass XT30U-F | C99102 | 1 | na článcích: jejich proud |
| Amass XT30U-M | C99101 | 1 | na drátech připájených do desky |
| JST XHP-4 | C144403, C140573 | 1 | na článcích: jejich tenké dráty |
| JST XH, 4 kontakty | C144395 | 1 | jeho druhá půlka, na desce |
| Littelfuse 0451005.MRL | C48467 | 1 | [tavná pojistka článků](../POWER.cs.md#články), 5 A, hned u jejich konektoru |
| BQ40Z50-R2 | C2845123 | 1 | [hlídá články](../POWER.cs.md#hlídač-a-tlačítko) |
| AON7544 | C315567 | 2 | odpojí články od zbytku |
| spínač | libovolný | 1 | tlačítko: podržet vteřinu, zapnout nebo vypnout |
| zelená LED KT-0805G | C2297 | 5 | tester: jak jsou články plné |
| BQ25798 | C2876593 | 1 | [nabíječka](../POWER.cs.md#nabíječka) |
| Promax NF2347-05B | – | 1 | magnetický konektor: nabíjení a USB |
| NIV1161MTWTAG | C2902289 | 1 | chrání data USB před 12 V |
| SMF12A | C19077506 | 1 | bere špičky na napájení z konektoru |
| TPS70950 | C96028 | 1 | 5,0 V pro USB, jen se zapojeným kabelem |
| TPS62933 | C3200405 | 1 | [4,0 V](../POWER.cs.md#měniče) |
| TPS7A2033 | C2862740 | 1 | 3,3 V pro čipy |

**Tady není:** infračervené LED s tím, co je napájí, druhé Hallovo čidlo, spínač, teploměr.

<!-- the list ends -->

Cívky, kondenzátory a malé odpory přijdou se schématem.

Je to [deska výbušnin](../explosives/README.cs.md#deska) bez infračervených LED a bez toho, co je
napájí, takže se pro ni nic nového nekreslí.

- **Kdo ji nese:** když se s ní hne, zeptá se, [čí zápěstí je u
  ní](../RADIO.cs.md#párování-a-odemknutí), a ptá se znovu, dokud ji někdo nese. V hloučku to může být
  nesprávné zápěstí, proto to server porovná s tím, [kde hráči
  jsou](../RADIO.cs.md#jak-přesná-je-poloha).
- **Kde je,** řekne UWB, jako u každého tagu.
- **Jestli je doma:** magnet ve stojanu a Hallovo čidlo, které má mina na kolík. V čím stojanu je,
  řekne její poloha.
- **Svítí barvou svého týmu:** jsou to bílé LED, kterými blýskají výbušniny, ztlumené stejným
  drátem, za plastem té barvy. Na dvacetinu svého světla berou z článků asi 60 mA, takže vydrží přes
  den (spočítáno). Jak silně svítí, je [registr](../REGISTERS.cs.md#co-ukazuje).
- **Ozve se** pípákem a motorkem, když ji někdo vezme nebo upustí; že se s ní hýbe, pozná čidlo
  pohybu uvnitř modulu.
- **Co říká:** stojím doma, vzal mě hráč 12, upustil mě, jsem zpátky, články. Jakou to má cenu,
  rozhoduje hra.
- **Přes UWB má číslo a přihrádku** jako mina, takže dvě vlajky pro každý ze dvou týmů vezmou čtyři
  čísla [zařízení](../PRINCIPLE.cs.md#kód-ve-světle). Její okénko ve světle zůstává tmavé.
- **Neusíná.** Když se na ni zapomene, [sama se
  vypne](../POWER.cs.md#za-jak-dlouho-se-sama-vypne) jako ostatní věci.

## Co říká LED

<!-- the codes: tools/parts.py -->

| LED | co říká |
|---|---|
| tři bliknutí | je zapnutá a má svoje číslo |
| pak pět rychlých | dochází jí články |
| bliknutí každé dvě vteřiny | je zapnutá a strop ji ještě nepřijal |
| vteřinu svítí, vteřinu ne | nabíjí se |
| svítí pořád | je na kabelu a nabitá |
| nesvítí | nic z toho, nebo je vypnutá |
| LED testeru po krátkém stisknutí tlačítka | čím víc jich svítí, tím plnější články; pak zase zhasnou |

<!-- the codes end -->

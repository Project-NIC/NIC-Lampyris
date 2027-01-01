<div align="center">

# Opasek

**Články, jejich hlídač, tlačítko a tester, a jeden kabel nahoru.**

↑ [Oblek](../README.cs.md) · [Lampyris](../../README.cs.md)

</div>

---

![Opasek v blocích](blocks.cs.svg)

<!-- the list: tools/parts.py -->

| díl | JLCPCB | kusů | na co |
|---|---|---|---|
| článek LiFePO4 FBTECH 26700, 5 Ah | – | 2 | [napájení](../../POWER.cs.md#články), v sérii |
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
| Molex Picoflex, 10 kontaktů | C392186, C588744 | 1 | [kabel](../README.cs.md#kabely) nahoru do hlavní jednotky |

**Tady není:** procesor, nabíječka, měnič, magnetický konektor; to všechno je v hlavní jednotce.

<!-- the list ends -->

- **Nic jiného na opasku není.** Nabíječka a magnetický konektor jsou v [hlavní
  jednotce](../main-unit/README.cs.md), takže se oblek nabije, aniž by na opasek někdo sáhl.
- **Střed článků zůstává tady,** kabel nahoru vede jen plus, minus, termistor nabíječky a SMBus, po
  kterém procesor čte hlídač.
- Jak pracuje hlídač, tlačítko a tester, je na stránce [o
  napájení](../../POWER.cs.md#hlídač-a-tlačítko), všude je to stejné.

## Co říkají LED

<!-- the codes: tools/parts.py -->

| LED | co říká |
|---|---|
| LED testeru po krátkém stisknutí tlačítka | čím víc jich svítí, tím plnější články; pak zase zhasnou |

<!-- the codes end -->

## Kabel nahoru

Osm drátů ve čtyřech kroucených párech, v barvách, které takové kabely mají:

| pár | drát | co | odkud | kam, v hlavní jednotce |
|---|---|---|---|---|
| oranžový | oranžový | plus | AON7544 | BQ25798, BAT |
| | bílooranžový | minus | odpor hlídače | zem |
| modrý | modrý | plus | AON7544 | BQ25798, BAT |
| | bílomodrý | minus | odpor hlídače | zem |
| zelený | zelený | SMBus, data | BQ40Z50-R2 | procesor, PB9 |
| | bílozelený | minus | odpor hlídače | zem |
| hnědý | hnědý | SMBus, hodiny | BQ40Z50-R2 | procesor, PB8 |
| | bílohnědý | druhý termistor | články | BQ25798, TS |

Samotné články mají na opasku [vlastní konektory](../../POWER.cs.md#články): XT30 na plus a minus,
JST XH na střed, oba termistory a jejich zem.

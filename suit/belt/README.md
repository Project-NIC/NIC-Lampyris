<div align="center">

# The belt

**The cells, their guard, the button and the tester, with one cable up.**

↑ [The suit](../README.md) · [Lampyris](../../README.md)

</div>

---

![The belt in blocks](blocks.svg)

<!-- the list: tools/parts.py -->

| part | JLCPCB | pieces | what for |
|---|---|---|---|
| LiFePO4 cell FBTECH 26700, 5 Ah | – | 2 | [the supply](../../POWER.md#the-cells), in series |
| thermistor 103AT-2 | – | 2 | on the cells: for the guard, for the charger |
| Amass XT30U-F | C99102 | 1 | on the cells: their current |
| Amass XT30U-M | C99101 | 1 | on the wires soldered into the board |
| JST XHP-4 | C144403, C140573 | 1 | on the cells: their thin wires |
| JST XH, 4 contacts | C144395 | 1 | its other half, on the board |
| Littelfuse 0451005.MRL | C48467 | 1 | [the fuse of the cells](../../POWER.md#the-cells), 5 A, right at their connector |
| BQ40Z50-R2 | C2845123 | 1 | [guards the cells](../../POWER.md#the-guard-and-the-button) |
| AON7544 | C315567 | 2 | part the cells from the rest |
| switch | any | 1 | the button: held for a second, on or off |
| green LED KT-0805G | C2297 | 5 | the tester: how full the cells are |
| Molex Picoflex, 10 contacts | C392186, C588744 | 1 | [the cable](../README.md#the-cables) up to the main unit |

**Not here:** a processor, a charger, a converter, a magnetic connector; all that is in the main
unit.

<!-- the list ends -->

- **Nothing else is on the belt.** The charger and the magnetic connector are in the [main
  unit](../main-unit/README.md), so the suit is charged without touching the belt.
- **The cells' middle stays here,** the cable up carries only plus, minus, the charger's
  thermistor and the SMBus, by which the processor reads the guard.
- How the guard, the button and the tester work is in [the
  power](../../POWER.md#the-guard-and-the-button), the same for everything.

## What the LEDs say

<!-- the codes: tools/parts.py -->

| LED | what it says |
|---|---|
| the tester's LEDs, after a short press of the button | the more of them are lit, the fuller the cells; then they go dark again |

<!-- the codes end -->

## The cable up

Eight wires in four twisted pairs, the colours as such cables have them:

| pair | wire | what | from | to, in the main unit |
|---|---|---|---|---|
| orange | orange | plus | AON7544 | BQ25798, BAT |
| | white and orange | minus | the resistor of the guard | ground |
| blue | blue | plus | AON7544 | BQ25798, BAT |
| | white and blue | minus | the resistor of the guard | ground |
| green | green | SMBus data | BQ40Z50-R2 | the processor, PB9 |
| | white and green | minus | the resistor of the guard | ground |
| brown | brown | SMBus clock | BQ40Z50-R2 | the processor, PB8 |
| | white and brown | the second thermistor | the cells | BQ25798, TS |

The cells themselves have [connectors of their own](../../POWER.md#the-cells) on the belt: XT30 for
plus and minus, JST XH for the middle, both thermistors and their ground.

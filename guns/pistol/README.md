<div align="center">

# The pistol

**For example ČZ 75.**

↑ [The guns](../README.md) · [Lampyris](../../README.md)

</div>

---

![The whole circuit](blocks.svg)

**The dashed box is one of [two heads](../README.md#the-head):** it [shines](../head-shines.svg) or
it [reads](../head-reads.svg).

<!-- the list: tools/parts.py -->

| part | JLCPCB | pieces | what for |
|---|---|---|---|
| Insight SiP ISP3080-UX | C40602885 | 1 | the processor nRF52833, UWB, the short-range radio, USB |
| JST GH, 8 contacts | C265111 | 1 | [the first program](../../PROGRAM.md#the-first-program), with 10 kΩ |
| switch | any | 1 | the trigger: fires, wakes the gun |
| switch | any | 1 | the safety |
| switch | any | 1 | [the selector](../README.md#the-selector): single shots or automatic |
| LCM1027A2445F | C2759984 | 1 | [the motor](../../POWER.md#the-motor) |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the motor; its pin EN switches it |
| B5819W | C8598 | 1 | the diode at the motor |
| red LED KT-0603R | C2286 | 1 | shows the state |
| TMP1075DGKR | C2864807 | 0 or 1 | [the thermometer](../../PRINCIPLE.md#the-thermometer), in the head; optional |
| the head | not chosen | 1 | [not decided](../README.md#the-head) |
| LiFePO4 cell FBTECH IFR18650, 2 Ah | – | 2 | [the supply](../../POWER.md#the-cells), in series |
| thermistor 103AT-2 | – | 2 | on the cells: for the guard, for the charger |
| Amass XT30U-F | C99102 | 1 | on the cells: their current |
| Amass XT30U-M | C99101 | 1 | on the wires soldered into the board |
| JST XHP-4 | C144403, C140573 | 1 | on the cells: their thin wires |
| JST XH, 4 contacts | C144395 | 1 | its other half, on the board |
| Littelfuse 0451005.MRL | C48467 | 1 | [the fuse of the cells](../../POWER.md#the-cells), 5 A, right at their connector |
| BQ40Z50-R2 | C2845123 | 1 | [guards the cells](../../POWER.md#the-guard-and-the-button) |
| AON7544 | C315567 | 2 | part the cells from the rest |
| switch | any | 1 | the button: held for a second, on or off |
| BQ25798 | C2876593 | 1 | [the charger](../../POWER.md#the-charger) |
| Promax NF2347-05B | – | 1 | the magnetic connector: charging and USB |
| NIV1161MTWTAG | C2902289 | 1 | guards the USB data against 12 V |
| SMF12A | C19077506 | 1 | takes the spikes on the connector's supply |
| TPS70950 | C96028 | 1 | 5.0 V for the USB, only with the cable on |
| TPS62933 | C3200405 | 1 | [4.0 V](../../POWER.md#the-converters) |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the chips |

**Not here:** Hall sensors, white LEDs, the beeper, the tester's LEDs; no light sensor either, the
wrist tells the gun how light it is.

<!-- the list ends -->

Coils, capacitors and the small resistors come with the schematic.

The board is [the same in all the guns](../README.md#the-board). It has the
[selector](../README.md#the-selector) too, for a small gun can fire bursts as well.

## What the LED says

<!-- the codes: tools/parts.py -->

| LED | what it says |
|---|---|
| three blinks | it is awake, or has its hand |
| then five quick ones | its cells run low |
| a blink every two seconds | it is awake and there is no wrist by it |
| it blinks together with a wrist | it asks whether this hand is its |
| a long blink, the wrist too | it is nobody's again |
| two short weak ones every 5 seconds | it is armed: the safety is off and it may fire |
| a second lit, a second dark | it charges |
| lit all the time | it is on the cable and full |
| dark | it is on safe, may not fire, sleeps or is off |

<!-- the codes end -->

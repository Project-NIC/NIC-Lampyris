<div align="center">

# The pressure mine

**Goes off a set time after the foot that stepped on it leaves it.**

↑ [The explosives](../README.md) · [Lampyris](../../README.md)

</div>

---

![The whole circuit](blocks.svg)

<!-- the list: tools/parts.py -->

| part | JLCPCB | pieces | what for |
|---|---|---|---|
| Insight SiP ISP3080-UX | C40602885 | 1 | the processor nRF52833, UWB, the short-range radio, USB |
| JST GH, 8 contacts | C265111 | 1 | [the first program](../../PROGRAM.md#the-first-program), with 10 kΩ |
| Hall sensor DRV5032ZEDBZR | C266118 | 1 | the pin |
| Hall sensor DRV5032ZEDBZR | C266118 | 1 | the second pin |
| resistor 1 MΩ | – | 2 | holds the Hall sensor's output up |
| magnet, 6 × 6 mm | – | 2 | before the Hall sensor: in the pin, at the cord |
| switch | any | 4 | the foot; in parallel, on one wire |
| JST GH, 2 contacts | C189893 | 1 | the wires to the switches |
| infrared LED SFH 4240-Z | C2900322 | 33 | [the blast](../README.md#whom-it-hits): it hits the suits |
| resistor of some 1 Ω | – | 11 | one at every row of three infrared LEDs |
| TPS62933 | C3200405 | 1 | the voltage of the infrared LEDs |
| MCP4017 | C48820138 | 1 | sets that voltage: how strongly they shine |
| AO3400A | C20917 | 1 | blinks them the code |
| UCC27517DBVR | C99395 | 1 | drives that transistor, with 1 µF; holds it off until the program runs |
| white LED 2835, 5000 K | C210317 | 32 | [the white flash](../README.md#the-white-flash) |
| resistor 10 Ω | – | 32 | one at every white LED |
| AL8843SP-13 | C507866 | 1 | holds the current of the flash |
| SS34 | C8678 | 1 | the diode of AL8843 |
| 33 µH, 0.05 Ω, 10 µF | – | 1 of each | the coil, resistor and capacitor of AL8843 |
| LTR-329ALS-01 | C284894 | 1 | the light round about: turns the flash and the red LED down in the dark |
| red LED KT-0603R | C2286 | 1 | shows the state |
| FUET-1230 | C391037 | 1 | [the beeper](../README.md#the-beeper), with two resistors |
| LCM1027A2445F | C2759984 | 1 | [the motor](../../POWER.md#the-motor) |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the motor; its pin EN switches it |
| B5819W | C8598 | 1 | the diode at the motor |
| TMP1075DGKR | C2864807 | 0 or 1 | [the thermometer](../../PRINCIPLE.md#the-thermometer); optional |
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
| green LED KT-0805G | C2297 | 5 | the tester: how full the cells are |
| BQ25798 | C2876593 | 1 | [the charger](../../POWER.md#the-charger) |
| Promax NF2347-05B | – | 1 | the magnetic connector: charging and USB |
| NIV1161MTWTAG | C2902289 | 1 | guards the USB data against 12 V |
| SMF12A | C19077506 | 1 | takes the spikes on the connector's supply |
| TPS70950 | C96028 | 1 | 5.0 V for the USB, only with the cable on |
| TPS62933 | C3200405 | 1 | [4.0 V](../../POWER.md#the-converters) |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the chips |

**Not here:** nothing, this one uses the whole board.

<!-- the list ends -->

Coils, capacitors and the small resistors come with the schematic.

- **A flat disc,** 30 cm across. The cells and the electronics are in the middle; from there it
  slopes down all round to an edge of half a centimetre, so that nobody trips over it.
- **The foot** is felt by the four switches under the lid, in parallel on one pin of the processor.
  Wherever it comes down, at least one of them is pressed. When all of them are let go, the time
  begins to run.
- **It goes off two seconds after that,** so he who stepped on it has gone on and others are near
  too. How long it waits, is the [register](../../REGISTERS.md) that the grenade has for its lever;
  0 is at once, 25 seconds are the most. Stepping back does not stop it.
- **The weight goes into the ground, not into the electronics:** the lid gives way a little, presses
  the switches and then rests on the ribs of the case.
- **Two pins** are its two safeties, each with a magnet before a Hall sensor of its own. It is armed
  when both are out; either of them put back [makes it safe](../README.md#who-makes-it-safe).
- **The white LEDs** sit in the slope all round, behind a clear cover.

The board is [the same in all the explosives](../README.md#the-board).

## What the LED says

<!-- the codes: tools/parts.py -->

| LED | what it says |
|---|---|
| three blinks | it is on and has its number |
| then five quick ones | its cells run low |
| a blink every two seconds | it is on and the ceiling has not taken it in yet |
| one blink | the pin pulled: it is armed; the pin put back: it is safe |
| two short weak ones every 5 seconds | it is armed |
| a second lit, a second dark | it charges |
| lit all the time | it is on the cable and full |
| dark | it sleeps or is off |
| the tester's LEDs, after a short press of the button | the more of them are lit, the fuller the cells; then they go dark again |

<!-- the codes end -->

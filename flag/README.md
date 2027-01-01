<div align="center">

# The flag

**One or two a team: it says who carries it and whether it is at home.**

↑ [Lampyris](../README.md)

</div>

---

![The whole circuit](blocks.svg)

<!-- the list: tools/parts.py -->

| part | JLCPCB | pieces | what for |
|---|---|---|---|
| Insight SiP ISP3080-UX | C40602885 | 1 | the processor nRF52833, UWB, the short-range radio, USB |
| JST GH, 8 contacts | C265111 | 1 | [the first program](../PROGRAM.md#the-first-program), with 10 kΩ |
| Hall sensor DRV5032ZEDBZR | C266118 | 1 | it stands at home |
| resistor 1 MΩ | – | 1 | holds the Hall sensor's output up |
| magnet, 6 × 6 mm | – | 1 | in the stand, before the Hall sensor |
| white LED 2835, 5000 K | C210317 | 32 | its glow, through a plastic of the team's colour |
| resistor 10 Ω | – | 32 | one at every white LED |
| AL8843SP-13 | C507866 | 1 | holds the current of the glow |
| SS34 | C8678 | 1 | the diode of AL8843 |
| 33 µH, 0.05 Ω, 10 µF | – | 1 of each | the coil, resistor and capacitor of AL8843 |
| LTR-329ALS-01 | C284894 | 1 | the light round about: turns the glow and the red LED down in the dark |
| red LED KT-0603R | C2286 | 1 | shows the state |
| FUET-1230 | C391037 | 1 | [the beeper](../explosives/README.md#the-beeper), with two resistors |
| LCM1027A2445F | C2759984 | 1 | [the motor](../POWER.md#the-motor) |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the motor; its pin EN switches it |
| B5819W | C8598 | 1 | the diode at the motor |
| LiFePO4 cell FBTECH IFR18650, 2 Ah | – | 2 | [the supply](../POWER.md#the-cells), in series |
| thermistor 103AT-2 | – | 2 | on the cells: for the guard, for the charger |
| Amass XT30U-F | C99102 | 1 | on the cells: their current |
| Amass XT30U-M | C99101 | 1 | on the wires soldered into the board |
| JST XHP-4 | C144403, C140573 | 1 | on the cells: their thin wires |
| JST XH, 4 contacts | C144395 | 1 | its other half, on the board |
| Littelfuse 0451005.MRL | C48467 | 1 | [the fuse of the cells](../POWER.md#the-cells), 5 A, right at their connector |
| BQ40Z50-R2 | C2845123 | 1 | [guards the cells](../POWER.md#the-guard-and-the-button) |
| AON7544 | C315567 | 2 | part the cells from the rest |
| switch | any | 1 | the button: held for a second, on or off |
| green LED KT-0805G | C2297 | 5 | the tester: how full the cells are |
| BQ25798 | C2876593 | 1 | [the charger](../POWER.md#the-charger) |
| Promax NF2347-05B | – | 1 | the magnetic connector: charging and USB |
| NIV1161MTWTAG | C2902289 | 1 | guards the USB data against 12 V |
| SMF12A | C19077506 | 1 | takes the spikes on the connector's supply |
| TPS70950 | C96028 | 1 | 5.0 V for the USB, only with the cable on |
| TPS62933 | C3200405 | 1 | [4.0 V](../POWER.md#the-converters) |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the chips |

**Not here:** the infrared LEDs with what feeds them, the second Hall sensor, a switch, the
thermometer.

<!-- the list ends -->

Coils, capacitors and the small resistors come with the schematic.

It is [the board of the explosives](../explosives/README.md#the-board) without the infrared LEDs and
what feeds them, so nothing new is drawn for it.

- **Who carries it:** when it is moved, it asks [whose wrist is by
  it](../RADIO.md#pairing-and-unlocking), and again as long as it is carried. In a crowd that may be
  a wrong one, so the server compares it with [where the players
  are](../RADIO.md#how-exact-the-position-is).
- **Where it is,** tells UWB, as with every tag.
- **Whether it is at home:** a magnet in its stand and the Hall sensor that a mine has for its pin.
  In whose stand it is, tells its place.
- **It shines in the colour of its team:** the white LEDs of the explosives' flash, turned down by
  the same wire, behind a plastic of that colour. At a twentieth of their light they take some 60 mA
  from the cells, so they last over a day (calculated). How strongly, is a
  [register](../REGISTERS.md#what-it-shows).
- **It makes itself heard** by the beeper and the motor when somebody takes it or drops it; that it
  is moved, feels the sensor of movement inside the module.
- **What it says:** I stand at home, player 12 has taken me, he has dropped me, I am back, the
  cells. What it is worth, decides the game.
- **Over UWB it has a number and a place** as a mine has, so two flags for each of two teams take
  four numbers of [the devices](../PRINCIPLE.md#the-code-in-the-light). Its window in the light stays
  dark.
- **It does not sleep.** Forgotten, it [switches itself
  off](../POWER.md#how-long-until-it-switches-itself-off) as the other things do.

## What the LED says

<!-- the codes: tools/parts.py -->

| LED | what it says |
|---|---|
| three blinks | it is on and has its number |
| then five quick ones | its cells run low |
| a blink every two seconds | it is on and the ceiling has not taken it in yet |
| a second lit, a second dark | it charges |
| lit all the time | it is on the cable and full |
| dark | nothing of these, or it is off |
| the tester's LEDs, after a short press of the button | the more of them are lit, the fuller the cells; then they go dark again |

<!-- the codes end -->

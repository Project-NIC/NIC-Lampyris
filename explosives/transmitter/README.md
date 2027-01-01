<div align="center">

# The hand transmitter

**Sets the charges off, over UWB.**

↑ [The explosives](../README.md) · [Lampyris](../../README.md)

</div>

---

![The whole circuit](blocks.svg)

<!-- the list: tools/parts.py -->

| part | JLCPCB | pieces | what for |
|---|---|---|---|
| Insight SiP ISP3080-UX | C40602885 | 1 | the processor nRF52833, UWB, the short-range radio, USB |
| JST GH, 8 contacts | C265111 | 1 | [the first program](../../PROGRAM.md#the-first-program), with 10 kΩ |
| switch | any | 1 | the firing button: wakes it, fires |
| JST GH, 2 contacts | C189893 | 1 | the wires to the switches |
| red LED KT-0603R | C2286 | 1 | shows the state |
| FUET-1230 | C391037 | 1 | [the beeper](../README.md#the-beeper), with two resistors |
| LCM1027A2445F | C2759984 | 1 | [the motor](../../POWER.md#the-motor) |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the motor; its pin EN switches it |
| B5819W | C8598 | 1 | the diode at the motor |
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

**Not here:** both Hall sensors, the infrared LEDs and the white ones with what feeds them, the
light sensor, the thermometer.

<!-- the list ends -->

Coils, capacitors and the small resistors come with the schematic.

It is [the board of the explosives](../README.md#the-board) with a firing button under a cover on
the wire for switches. It has neither the infrared light nor the white flash, so nothing of what
feeds them either and no light sensor. The red LED shows its state.

**It belongs to its charge, not to a player.** On the [server](../../arena/server/README.md) both
are added as one set, with the team that they belong to, and stay together, switched off too. One
transmitter may have several charges.

- **Anybody may press it,** a stranger who picks it up too. Who pressed it, nobody knows.
- **It needs no wrist,** it speaks over UWB itself, in [the place of its
  charge](../../RADIO.md#the-cycle): in one cycle a charge, in the next the transmitter.
  Several charges take turns in theirs.

**The way of the order:**

1. The firing button is pressed. The transmitter says over UWB that the charges of its set are to go
   off and repeats it until an anchor confirms it.
2. The server gives the order to the anchors and names the cycle in which to go off.
3. The anchors say it one after another, so a charge hears it several times, and all the charges go
   off at once.

From the button to the blast it takes 0.34 s at the most (calculated by
[`calc/cycle.py`](../../calc/cycle.py)). It works wherever an anchor hears it.

**It falls asleep** when nobody has pressed it for 5 minutes, a [register](../../REGISTERS.md). Then
the firing button [wakes it](../../POWER.md#asleep-and-awake) and sets off by the same press, some
half a second later, a guess, for it has to catch the time from the ceiling first.

## What the LED says

<!-- the codes: tools/parts.py -->

| LED | what it says |
|---|---|
| three blinks | it is awake and has its number |
| then five quick ones | its cells run low |
| a blink every two seconds | it is awake and does not hear the ceiling |
| one blink | an anchor has taken the order |
| two short weak ones every 5 seconds | it is armed: it may set off its charges |
| a second lit, a second dark | it charges |
| lit all the time | it is on the cable and full |
| dark | it sleeps or is off |
| the tester's LEDs, after a short press of the button | the more of them are lit, the fuller the cells; then they go dark again |

<!-- the codes end -->

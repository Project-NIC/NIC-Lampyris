<div align="center">

# The head

**A light helmet and a neck guard: they keep the time and speak for the suit.**

↑ [The suit](../README.md) · [Lampyris](../../README.md)

</div>

---

![The head, the whole circuit](blocks.svg)

Two boards are in the helmet: [the one that every part of the body
has](../README.md#the-board-of-a-part) and a small one with UWB. **The dashed box is one of two:**
this part [sees](../part-sees.svg) or it [shines](../part-shines.svg), as [every part of the
body](../README.md#the-board-of-a-part).

<!-- the list: tools/parts.py -->

| part | JLCPCB | pieces | what for |
|---|---|---|---|
| STM32H523RET6 | C22456086 | 1 | [reads the sensors of this part or makes it shine](../README.md#the-board-of-a-part) |
| JST GH, 8 contacts | C265111 | 2 | one for each of its two processors: [the first program](../../PROGRAM.md#the-first-program), with 10 kΩ |
| crystal 16 MHz | C13738 | 1 | its clock, with two capacitors of 10 pF |
| Insight SiP ISP3080-UX | C40602885 | 1 | UWB and a processor nRF52833, both antennas inside, on a small board of its own |
| TPS7A2033 | C2862740 | 1 | 3.3 V for that board |
| LTR-329ALS-01 | C284894 | 1 | on that board: the [light round about](#the-light-sensor) |
| TMP1075DGKR | C2864807 | 1 | on that board: [the thermometer](../../PRINCIPLE.md#the-thermometer) of the suit, beside the light sensor |
| u-blox DAN-F10N | – | 0 or 1 | [GPS, only outdoors](#gps-for-playing-outdoors), on a board of its own, 70 × 70 mm |
| JST GH, 6 contacts | C133065 | 1 or 2 | the wires between that board and the one with UWB |
| THVD1424 | C5359161 | 1 | gives [the PPS](../main-unit/README.md#the-links) to the whole suit |
| TPS62933 | C3200405 | 1 | [its own supply](../../POWER.md#the-converters) from the battery's voltage: 4.0 V |
| 2.2 µH, 20 µF | – | 1 of each | [the filter](../README.md#the-board-of-a-part) at the input of the board |
| polymer capacitor 470 µF, 10 V | not chosen | 0 or 2 | to that filter, only if the suit shines |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the chips |
| LCM1027A2445F | C2759984 | 1 | [the motor](../../POWER.md#the-motor) |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the motor; its pin EN switches it |
| B5819W | C8598 | 1 | the diode at the motor |
| sensors TSDP34156 | C511551 | 18 | [in the plates](../README.md#the-armour) of this part; 32 at the most |
| the light of this part | not chosen | 0 or 1 | [only if the suit shines](../README.md#the-board-of-a-part): the strips on the plates and what feeds them |
| Molex Picoflex, 8 contacts | C17451611, C17695965 | 1 | [the link](../README.md#the-cables) to the main unit |

**Not here:** cells, a button, a magnetic connector.

<!-- the list ends -->

- **It takes the [time](../../RADIO.md#one-clock-for-all-the-anchors) from the anchors** and gives
  [the PPS](../main-unit/README.md#the-links) to the whole suit, a pulse for every bit of the light.
  From what it says the server finds [where the player is](../../RADIO.md#who-does-what).
- **It carries what the suit reports** to the server and what the server orders. The UWB module
  speaks with the processor of the head by a serial line, that one with [the main
  unit](../main-unit/README.md#the-links).
- **The UWB board is a board of its own,** because it is also in every
  [anchor](../../arena/anchor/README.md), there without the light sensor and the thermometer. It is
  on the top of the helmet, where nothing of the player stands between it and the ceiling. Who plays
  without a helmet wears it on a shoulder, plugged into the board of another part, whose THVD1424
  then gives the PPS; there his own body hides about a half of the anchors, and [his place is about
  twice as far off](../../RADIO.md#how-exact-the-position-is). The connector between the two is not
  chosen. The guns, the explosives and the tower have the module on their own board.
- **No metal and no cell comes near the antenna,** so the motor sits away from it. On the board the
  module is at the edge, at most 1 mm from it, and round the antenna, 22 × 5 mm, there is no copper
  on any layer ([its sheet](https://www.mouser.com/datasheet/3/1572/1/isp_uwb_DS3080.pdf), R7, 4.3).

## The pins of the UWB module

Ten of the 21 that ISP3080-UX [brings out](../../guns/README.md#the-processors-pins), four of them
only for [GPS](#gps-for-playing-outdoors), so everything fits. The pins of the other processor are
[the same on every part](../README.md#the-pins-of-the-processor-on-a-part).

| pads | pins | what |
|---|---|---|
| 73, 74 | P0.21, P0.06 | I2C to LTR-329ALS-01 and TMP1075 |
| 76 | P0.05 | GPS: its reset, pulled only low |
| 77, 78 | P0.27, P0.04 | the data to GPS and from it: TX, RX |
| 79 | P0.26 | the pulse of GPS, only an input |
| 86, 88 | P0.07, P1.09 | the data to the processor of the head and from it: TX, RX |
| 90 | P0.08 | the PPS, to that processor and to THVD1424 |
| 94 | P1.00 | SWO, to [the connector of the first program](../../PROGRAM.md#the-first-program) |

## GPS, for playing outdoors

**A small board with u-blox DAN-F10N on the top of the helmet,** plugged into the UWB board. In a
hall it is not there. What it is good for, is with [the arena](../../arena/README.md#outdoors).

- **The module has its antenna on itself** and hears GPS, Galileo and BeiDou on two bands, L1 and
  L5, so echoes from walls spoil it less than a receiver of one band. 20 × 20 × 8 mm, 17.5 g, some
  17 USD
  ([Future](https://www.futureelectronics.com/p/semiconductors--wireless-rf--rf-modules-solutions--gps/dan-f10n-00b-u-blox-5204624)).
- **Its board is 70 × 70 mm, all copper under it,** the module in the middle. The copper is a part
  of the antenna and keeps the head away from it; under 40 × 40 mm it hears much worse. Nothing
  stands within 10 mm of the module and the cover is at least 5 mm above it ([integration
  manual](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_IntegrationManual_UBXDOC-963802114-13252.pdf),
  R03, 4.3 and 4.5).
- **Beside the UWB board, neither over the other.** How near they may be, has to be tried: the
  antennas there want [no metal at them](#the-head).
- **The UWB module makes of its pulse the PPS for the whole suit,** the same as it makes of the
  anchors in a hall; the rest of the suit does not know the difference.
- **Its place goes up to seven times a second** ([data
  sheet](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf),
  R05, table 1) to the processor of the UWB, and the helmet says it [when it
  speaks](../../RADIO.md#who-says-what), as the register [the place by
  GPS](../../REGISTERS.md#what-it-feels).
- **After it is switched on** it looks for the satellites for some half a minute, under the open
  sky.

JST GH with six contacts, one on either board, the wires straight through:

| contact | what |
|---|---|
| 1 | 3.3 V from the supply of the UWB board |
| 2 | ground |
| 3 | the data to GPS |
| 4 | the data from it |
| 5 | its pulse, once a second: [the time](../../RADIO.md#outdoors-without-uwb) |
| 6 | its reset |

- **The supply does for both:** GPS takes 24 mA, at the start 100 at the most (table 14), UWB 72
  when it listens; TPS7A2033 gives 300.
- **It is plugged in only when the suit is off.** Its supply must not rise faster than 25 µs a volt
  (table 11), and a contact made by hand may.
- **Nothing may hold the line of the pulse low at the start,** else the module waits for a new
  program in place of working (table 9, note 13).

## The light sensor

It is on top of the helmet under a clear window. The ISP3080-UX reads it and sends it down with the
other data. By it the lights are set, whichever they will be.

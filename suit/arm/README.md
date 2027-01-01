<div align="center">

# An arm

**The upper arm, the forearm and the glove, and the wrist that holds the gun of this hand.**

↑ [The suit](../README.md) · [Lampyris](../../README.md)

</div>

---

![An arm, the whole circuit](blocks.svg)

A suit has two of them, left and right, the same. **The dashed box is one of two:** this part
[sees](../part-sees.svg) or it [shines](../part-shines.svg), as [every part of the
body](../README.md#the-board-of-a-part).

<!-- the list: tools/parts.py -->

| part | JLCPCB | pieces | what for |
|---|---|---|---|
| STM32H523RET6 | C22456086 | 1 | [reads the sensors of this part or makes it shine](../README.md#the-board-of-a-part) |
| JST GH, 8 contacts | C265111 | 2 | one for each of its two processors: [the first program](../../PROGRAM.md#the-first-program), with 10 kΩ |
| crystal 16 MHz | C13738 | 1 | its clock, with two capacitors of 10 pF |
| Ebyte E73-2G4M08S1C | C356849 | 1 | the wrist: the short-range radio and the processor nRF52840 |
| red LED KT-0603R | C2286 | 1 | blinks with that of the gun that asks whose hand it is, with a resistor |
| THVD1424 | C5359161 | 1 | hears [the PPS](../main-unit/README.md#the-links) |
| TPS62933 | C3200405 | 1 | [its own supply](../../POWER.md#the-converters) from the battery's voltage: 4.0 V |
| 2.2 µH, 20 µF | – | 1 of each | [the filter](../README.md#the-board-of-a-part) at the input of the board |
| polymer capacitor 470 µF, 10 V | not chosen | 0 or 2 | to that filter, only if the suit shines |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the chips |
| LCM1027A2445F | C2759984 | 1 | [the motor](../../POWER.md#the-motor) |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the motor; its pin EN switches it |
| B5819W | C8598 | 1 | the diode at the motor |
| sensors TSDP34156 | C511551 | 27 | [in the plates](../README.md#the-armour) of this part; 32 at the most |
| the light of this part | not chosen | 0 or 1 | [only if the suit shines](../README.md#the-board-of-a-part): the strips on the plates and what feeds them |
| Molex Picoflex, 8 contacts | C17451611, C17695965 | 1 | [the link](../README.md#the-cables) to the main unit |

**Not here:** UWB, cells, a button, a thermometer, a magnetic connector.

<!-- the list ends -->

- **Its board is [the same as on every part](../README.md#the-board-of-a-part),** in the forearm,
  with the short-range radio on it. **The wrist, on these pages, is that radio:** it speaks with
  what the hand holds.
- **It holds the gun of its hand.** One hand, one gun: the trigger is pulled at the wrist, the LED
  of the gun and that of the wrist blink together and the trigger again [confirms
  it](../../RADIO.md#pairing-and-unlocking). With a gun in each hand both arms work, with one the
  other arm's radio has nothing to do.
- **Its LED** is behind a small hole in the plate of the forearm, for [the
  black](../README.md#how-a-plate-is-made) lets light through only from 700 nm on and it shines at
  615 to 630.
- **It tells an explosive and a [flag](../../flag/README.md)** beside it whose hand it is: the
  player, his role and his team.
- **It tells the gun** whose it is, whether it may fire and how light it is round about, and passes
  its hits and its shots on. How they speak, is on [the
  radio](../../RADIO.md#the-short-range-radio).
- **The radio has the PPS by a wire of its own,** from the same THVD1424 as the processor of the
  arm, so it knows when its turn is. The gun has the time from the ceiling itself.
- **It has no UWB,** the head speaks for the suit.

## The pins of the radio

Five of the 31 that the E73 brings out ([manual
1.9](https://www.rcscomponents.kiev.ua/datasheets/e73-2g4m08s1c_usermanual_v1_9.pdf), 3). The pins
of the other processor are [the same on every
part](../README.md#the-pins-of-the-processor-on-a-part).

| pads | pins | what |
|---|---|---|
| 14 | P0.06 | the PPS from THVD1424 |
| 15, 16 | P0.05, P0.08 | the data to the processor of the arm and from it: TX, RX |
| 20 | P0.12 | the red LED, with its resistor |
| 36 | P1.00 | SWO, to [the connector of the first program](../../PROGRAM.md#the-first-program) |

## What the LED says

<!-- the codes: tools/parts.py -->

| LED | what it says |
|---|---|
| it blinks together with a gun | the gun asks whether this hand is its; the trigger again says yes |
| three blinks, the gun too | the gun is his |
| a long blink, the gun too | the gun is nobody's again |
| dark | nothing is being asked |

<!-- the codes end -->

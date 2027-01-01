<div align="center">

# A leg

**The thigh, the shin and the boot.**

↑ [The suit](../README.md) · [Lampyris](../../README.md)

</div>

---

![A leg, the whole circuit](blocks.svg)

A suit has two of them, left and right, the same. **The dashed box is one of two:** this part
[sees](../part-sees.svg) or it [shines](../part-shines.svg), as [every part of the
body](../README.md#the-board-of-a-part).

<!-- the list: tools/parts.py -->

| part | JLCPCB | pieces | what for |
|---|---|---|---|
| STM32H523RET6 | C22456086 | 1 | [reads the sensors of this part or makes it shine](../README.md#the-board-of-a-part) |
| JST GH, 8 contacts | C265111 | 1 | [the first program](../../PROGRAM.md#the-first-program), with 10 kΩ |
| crystal 16 MHz | C13738 | 1 | its clock, with two capacitors of 10 pF |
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

**Not here:** a radio, cells, a button, a thermometer, a magnetic connector.

<!-- the list ends -->

- **Its board is [the same as on every part](../README.md#the-board-of-a-part),** in the shin.
- **Only one cable goes down from the back,** however many sensors the leg has. What breaks on a leg
  stops that leg, the rest plays on.
- No cell and no button, it goes on and off with the suit.

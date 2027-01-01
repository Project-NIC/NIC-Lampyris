<div align="center">

# The main unit

**The one board on the back, without which nothing runs.**

↑ [The suit](../README.md) · [Lampyris](../../README.md)

</div>

---

![The main unit in blocks](blocks.svg)

**One flat board between the shoulder blades,** all parts on one side: the processor, the charger,
the supplies and every connector of the suit. The magnetic connector is on its lower edge.

<!-- the list: tools/parts.py -->

| part | JLCPCB | pieces | what for |
|---|---|---|---|
| STM32H563VGT6 | C18221950 | 1 | the processor of the whole suit |
| JST GH, 8 contacts | C265111 | 1 | [the first program](../../PROGRAM.md#the-first-program), with 10 kΩ |
| crystal 16 MHz | C13738 | 1 | its clock, with two capacitors of 10 pF |
| THVD1424 | C5359161 | 1 | hears [the PPS](#the-links) |
| TPS25961 | C5571272 | 7 | the [fuses](#the-fuses), one for every link |
| BQ25798 | C2876593 | 1 | [the charger](../../POWER.md#the-charger) |
| Promax NF2347-05B | – | 1 | the magnetic connector: charging and USB |
| NIV1161MTWTAG | C2902289 | 1 | guards the USB data against 12 V |
| SMF12A | C19077506 | 1 | takes the spikes on the connector's supply |
| TPS62933 | C3200405 | 1 | [4.0 V](../../POWER.md#the-converters) |
| TPS7A2033 | C2862740 | 1 | 3.3 V for the chips |
| Molex Picoflex, 8 contacts | C17451611, C17695965 | 7 | the links: the head, the chest, the back, two arms, two legs |
| Molex Picoflex, 10 contacts | C392186, C588744 | 1 | the belt |

**Not here:** a radio, a motor, sensors, cells, a button; the cells and their guard are on the belt.

<!-- the list ends -->

- **However many parts of the body are built,** the board is the same; what is not there, leaves its
  connector empty.
- **The charger** and the converters as in [the power](../../POWER.md).

## The links

- **Seven links, one to every part of the body, all alike:** plain wires from processor to
  processor, 3.3 V at both ends, 500 000 Bd, one for the data there and one for the data back. Each
  is twisted with a ground of its own, has 1 kΩ in series at each end, and the pin that receives has
  its own pull-up on, so a cable torn off is silent. The main unit reads no sensors itself.
- **At that speed a hit that waits on the way behind other long messages** comes from the wrist to
  the helmet in 6.8 ms at the most, and the player's place over UWB is 7.5 ms after his turn at the
  wrist ([`calc/cycle.py`](../../calc/cycle.py)).
- **The main unit tells every board which part of the body it is,** by the connector that it is
  plugged into, for the boards are alike. Two cables changed over would change the arms too, so the
  connectors are marked.
- **It makes one hit of what its parts saw:** who, and all the parts that saw him.
- **The PPS is one signal for all, by RS-485.** It is made by the UWB module in the helmet: a pulse
  for every bit of [the light](../../PRINCIPLE.md#the-code-in-the-light), 19 040 a second if the
  suit shines and 9520 if the gun does, and a wide one where the frame of this player begins. Every
  part counts the pulses, so all blink together.
- **One THVD1424 in the helmet gives it on a pair,** at 500 kbit/s. In the main unit the fourth
  pairs of all the links meet, a star, and no program is in the way; one THVD1424 in the main unit
  and one on each of the other six parts hear it. 10 Ω stand in each wire at every THVD1424 and 2 kΩ
  across the pair. Should the pulses stop, each part counts on by its own crystal.
- **The star is to be tried:** TI's rule is written for branches of a trunk, not for a bare star.

## The supplies

| supply | made by, from the charger's output SYS | feeds |
|---|---|---|
| the battery's voltage | straight from SYS | the seven parts of the body, which have converters of their own |
| 4.0 V | TPS62933 | the processor's TPS7A2033 |
| 3.3 V | TPS7A2033 from 4.0 V | the processor and the unit's small chips |

## The fuses

**Every branch leaves the main unit through a small electronic fuse of its own,** all seven in a row
beside the connectors. When a cable is crushed or something on it fails, only that branch goes off
and the rest of the suit plays on.

- **TPS25961** ([sheet](https://www.ti.com/lit/ds/symlink/tps25961.pdf)) takes 2.7 to 19 V and is
  the same in all seven branches. It stops a short in some 5 µs,
  tries again three times and then stays off until its pin EN is pulled low.
- **Each has 0.9 A,** set by 56 kΩ: over twice what the head takes at the most, and under the 1.2 A
  of a contact. It is enough for a part that shines too: what it takes for a blink, [the filter of
  its board](../README.md#the-board-of-a-part) gives, and by the cable goes 0.3 A at the most. When
  the suit is switched on, the capacitors there are charged in some 9 ms, and the fuse bears over 20
  even when hot (the sheet, figure 8-2).
- **The processor switches them on one after another,** each by its pin EN: the head first, then the
  chest, the back, the arms and the legs, 20 ms apart, so the whole suit is up in some 0.15 s. So
  the capacitors take under 1 A from the cells in place of over 6 all at once. A resistor holds
  every fuse off until then. One that has fallen off is switched on again in the same way, without
  switching the suit off.
- **Its limit of the voltage** is moved by two resistors to some 9 V, for by itself it cuts off at
  6 V.

The belt's cable needs none, the guard of the cells is at its other end.

## The processor's pins

**Everything fits: of the 80 pins 35 are taken.** Every pin and its
function are checked against ST's sheet (DS14258 Rev 6, Table 14, LQFP100), and a bus has its pins
side by side.

| pins | names | what |
|---|---|---|
| 23 | PA0 | the PPS from THVD1424, TIM2_CH1 |
| 25, 26 | PA2, PA3 | the head, USART2: TX, RX |
| 38, 39 | PE7, PE8 | the chest, UART7: RX, TX |
| 78, 79 | PC10, PC11 | the back, UART4: TX, RX |
| 55, 56 | PD8, PD9 | the left arm, USART3: TX, RX |
| 61, 62 | PD14, PD15 | the right arm, UART9: RX, TX |
| 63, 64 | PC6, PC7 | the left leg, USART6: TX, RX |
| 68, 69 | PA9, PA10 | the right leg, USART1: TX, RX |
| 40 to 46 | PE9 to PE15 | EN of [the fuses](#the-fuses): the head, the chest, the back, the left and the right arm, the left and the right leg |
| 92, 93 | PB6, PB7 | I2C1 to BQ25798 |
| 90, 91 | PB4, PB5 | BQ25798: its interrupt, charging on |
| 95, 96 | PB8, PB9 | I2C4 as SMBus to BQ40Z50-R2 on the belt |
| 70, 71 | PA11, PA12 | USB |
| 12, 13 | PH0, PH1 | crystal |
| 72, 76, 89 | PA13, PA14, PB3 | SWD: data and clock, and SWO, to [the connector](../../PROGRAM.md#the-first-program) |

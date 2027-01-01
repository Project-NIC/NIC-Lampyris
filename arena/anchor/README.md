<div align="center">

# The anchor

**UWB on the ceiling: hears the tags, confirms them and passes them on.**

↑ [The arena](../README.md) · [Lampyris](../../README.md)

</div>

---

![The anchor in blocks](blocks.svg)

In a plastic box, one cable of category 6 to each: Ethernet with the supply in it. The Olimex speaks
at 100 Mb/s; an anchor needs under one.

| part | pieces | what for |
|---|---|---|
| Olimex ESP32-POE-IND | 1 | Ethernet with the supply in it, and the processor ESP32 |
| Insight SiP ISP3080-UX | 1 | UWB and the processor nRF52833 |
| TPS7A2033 | 1 | 3.3 V for it from the Olimex's 5 V |
| u-blox DAN-F10N | 0 or 1 | [GPS, only outdoors](../../suit/helmet/README.md#gps-for-playing-outdoors), on a board of its own |
| JST GH, 8 contacts | 1 | [its first program](../../PROGRAM.md#the-first-program), with 10 kΩ |

- **The UWB board,** with ISP3080-UX, its supply and its connector, is the [small one of the
  helmet](../../suit/helmet/README.md) without the light sensor and the thermometer. Its data are on
  the Olimex's connector UEXT and its supply on the pin +5V of EXT1, for UEXT gives 3.3 V only
  ([manual](https://raw.githubusercontent.com/OLIMEX/ESP32-POE/master/DOCUMENTS/ESP32-POE-user-manual.pdf),
  2.2 and 2.6).
- **It does its work by itself:** it unlocks what it hears, [confirms
  it](../../RADIO.md#what-the-anchors-say) over UWB and passes it on to the server with the time
  when it came. What the server gives it, it says in its own place of the cycle.
- **Its two processors speak over TX and RX at 1 MBd,** the most that the nRF52833 has. With
  everybody saying the longest message it is busy for 84 % of the time
  ([`calc/cycle.py`](../../calc/cycle.py)).
- **Its clock** it keeps by the [other anchors'
  messages](../../RADIO.md#one-clock-for-all-the-anchors).
- **In a hall the ESP32's Wi-Fi and Bluetooth stay off:** 2.4 GHz belongs to the wrists and what
  they hold.
- **USB and Ethernet never together:** the Olimex is not isolated from the Ethernet's supply.
- **It hangs half a metre under the ceiling and from the walls,** never under 15 cm, all of them at
  about one height and seeing each other ([advice of those who built
  it](https://arxiv.org/pdf/2112.04839), 6.3); no metal within a few centimetres. Its place is then
  measured by a laser to 2 cm, for by as much as it is off, [the players are
  too](../../RADIO.md#how-exact-the-position-is).
- **The UWB board stands upright in the box,** the antenna with [no copper round
  it](../../suit/helmet/README.md). Which way it is to look, has to be measured first.
- **The box is not only against dust:** in moving air a crystal strays by nearly 1 ppm, in a box by
  0.1 ([TALLA](https://pablocorbalan.com/files/papers/talla-ipin19.pdf), section V).
- **In a hall** they hang from the ceiling, a field has them [without a
  cable](#outdoors-without-a-cable).

## It watches the band

**The nRF52833 has a radio of its own for 2.4 GHz beside UWB,** the same chip as in the guns, and in
an anchor it has nothing else to do. So every anchor listens how strong the band is, a piece of it
at a time, and tells the server.

- **One channel takes 0.13 ms** ([nRF52833
  v1.0](https://datasheet.lcsc.com/datasheet/pdf/6ce5772b3d1ea845598860cb92d0e562.pdf?productCode=C504799),
  6.18.13.3). With five of them in every cycle it has gone round the whole band in a second.
- **The server knows beforehand which bands are clean,** so when one [is
  jammed](../../RADIO.md#the-short-range-radio), it only says where to go. The wrists say nothing
  but that they lose messages.

## Outdoors, without a cable

The same anchor gets a battery, [the board with
GPS](../../suit/helmet/README.md#gps-for-playing-outdoors) and its Wi-Fi is on. [How many of them
and why](../README.md#outdoors) is with the arena.

- **With the players it speaks by nRF at 2.4 GHz,** not by UWB, in [the same
  cycle](../../RADIO.md#outdoors-without-uwb). It does not watch the band there.
- **With the other anchors it speaks by Wi-Fi of the ESP32.** Its maker has a ready program for it,
  [ESP-WIFI-MESH](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/esp-wifi-mesh.html):
  every piece passes on what the others say, and when one goes silent, they find another way by
  themselves within some seconds. A hop takes 10 to 30 ms, so from the far end of the biggest field
  in the table it is under 0.2 s.
- **Wi-Fi has channel 1 alone, 2402 to 2422 MHz, 20 MHz wide,** and every band of nRF [lies above
  it](../../RADIO.md#outdoors-without-uwb). The ESP32 has no Wi-Fi at 5 GHz.
- **While its Wi-Fi speaks, its nRF is deaf,** whatever the channel, for they are in one box. It is
  a fraction of a millisecond; who was not heard says it again in the next cycle.
- **The battery:** a power bank on the USB of the Olimex. The ESP32 takes [100
  mA](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf) when it
  listens, nRF and GPS some 30, its Ethernet is off; so one of 10 Ah does for two days, by
  calculation.
- **A bigger antenna** has the same board as
  [ESP32-POE-EA-IND](https://raw.githubusercontent.com/OLIMEX/ESP32-POE/master/DOCUMENTS/ESP32-POE-user-manual.pdf).
- **Not tried:** how far it is heard in a wood, and how the two radios bear each other in one box.

<div align="center">

# The program

**How a program comes into every unit, the first one and every later one.**

↑ [Lampyris](README.md)

</div>

---

None is written yet. Every radio gets the arena's [key](RADIO.md#the-lock) together with its
program; it is not in the public one.

**The guns have one program, the explosives with the hand transmitter and the flag another.** Which
gun or which explosive it is, is a setting written in together with the key.

| unit | magnetic connector | a later program comes |
|---|---|---|
| main unit | yes | from the computer |
| gun, explosive, hand transmitter, flag | yes | from the computer |
| the seven parts of the body | no, only their link | from the main unit by it |
| the UWB module of the head, the radio of an arm | no | from the processor of their part over UART |
| the processor in the head of a gun that reads, if the suit shines | no | from the gun's processor over I2C |
| [tower](tower/README.md), its base | yes | from the computer |
| tower, the processor on its head | no | from the base through the slip ring |
| tower, the ISP3080-UX on its head | no | from the head's processor over UART |
| anchor, its ESP32 | no, it has a USB of its own | over Ethernet |
| UWB board of an anchor | no | from its ESP32 over TX and RX |

The main unit only passes the program of the units on its cables on, it does not store it, and the
tower's base does the same for its head. It takes some 10 to 20 seconds a unit. The passing on has
to be written.

## What fits

| processor | where | flash | a program may have | copies |
|---|---|---|---|---|
| nRF52833 | gun, explosive, hand transmitter, flag, the UWB board of the head and of an anchor, the tower's UWB module | 512 KB | some 440 KB | one |
| nRF52840 | the radio of an arm | 1 MB | some 470 KB | two |
| STM32H563VGT6 | main unit | 1 MB | some 440 KB | two |
| STM32H523RET6, STM32H523CCU6 | the seven parts of the body; the head of a gun that reads | 512 and 256 KB | some 200 and 90 KB | two |
| STM32H743VIT6 | the tower's base and head | 2 MB | some 890 KB | two |

The loader and the settings are off already (reckoned). A program of ours of much the same work,
a unit worn on the body with one radio, takes 291 to 331 KB as built, so one goes in with some
room and two into an nRF52833 do not.

- **Where there are two copies,** the unit writes the new program beside the old one, tries it, and
  goes back to the old one by itself if the new one does not work
  ([MCUboot](https://github.com/mcu-tools/mcuboot/blob/main/docs/design.md)).
- **Where there is one,** the new one is written over the old. Should it break off, the loader
  stays, waits, and whoever sent the program sends it again; a pulled cable spoils nothing.
- **Bluetooth would fit in as well,** but [it is not needed](WHY.md#radio).
- **Should the main unit ever be short,** STM32H563VIT6 has twice the flash on the same pins.

## The first program

All the processors come empty. The first program goes in once, before the case is closed, through a
small connector that is the same on every board, the main unit's and the tower's too: JST's GH of
eight pins, which locks, with the eight wires of the table. The tower's head, the head and the arms
of a suit have it twice, once for each of their processors.

| pin | wire | E73 pin | ISP3080-UX pin | the STM32: the main unit, the parts of the body, the head of a gun that reads, the tower's base and head |
|---|---|---|---|---|
| 1 | reset | 26 | 66 | NRST |
| 2, 5 | the two resistors | 10 kΩ to ground from each | the same | the same |
| 3 | the supply, 3.3 V | 19 and 23 | 60 | VDD |
| 4 | SWCLK | 39 | 64 | PA14 |
| 6 | SWO | 36 | 94 | PB3 |
| 7 | ground | 21 | 63 | VSS |
| 8 | SWDIO | 37 | 62 | PA13 |

- **Who loads it:** a programmer of our own, which is not built yet;
  a Raspberry Pi Pico with [Debugprobe](https://github.com/raspberrypi/debugprobe) does it as well,
  or the maker of the boards after fitting them
  ([JLCPCB](https://jlcpcb.com/help/article/pcba-programming-service), some $8 and $8 an hour).
- **The main unit before the parts of the body, the tower's base before its head:** without its
  program it does not switch [their fuses](suit/main-unit/README.md#the-fuses) on and they have no
  supply.
- **The board runs from its own cells or cable meanwhile.** Its two 10 kΩ tell the programmer never
  to feed it, as a voltage on the output of a TPS7A2033 with none on its input can damage it
  ([SBVS338H](https://www.ti.com/lit/ds/symlink/tps7a20.pdf), 6.3.7). There are two of them, so that
  a bad contact shows: it reads both and they have to agree.
- **In everything with a magnetic connector but the main unit and the tower** the first program is
  [Adafruit's bootloader](https://github.com/adafruit/Adafruit_nRF52_Bootloader) for the nRF52833:
  it shows the board on USB as a disk and takes the program as a file. **Every later program is
  asked for by the computer over the cable,** so a closed thing stays closed: the program in it gets
  the command and starts the bootloader. Should a program be broken so that it does not obey, the
  thing has to be opened, for there two quick resets do the same.
- **In the main unit, on the parts of the body, in their radios, on the UWB boards, in the head of a
  gun that reads and in all three processors of the tower** it is MCUboot.

**The ESP32 of an anchor** needs none: it takes its first program over its own USB, with the
Ethernet cable [pulled out](arena/anchor/README.md).

**Should SWD ever fail,** the main unit and the tower's base have ST's bootloader from the factory
as well: on USB at PA11 and PA12, started by BOOT0 held high at power-up
([AN2606](https://www.st.com/resource/en/application_note/an2606-stm32-microcontroller-system-memory-boot-mode-stmicroelectronics.pdf)
Rev 71, 60). While it waits, nothing may speak to the processor but the USB, for it listens at other
pins too and stays with the first one that calls it:

- **The main unit** then has the suit's links unplugged, because those of the head, the left arm,
  the right leg and the back are on such pins.
- **In the tower's base** the radars and the servo only answer; whether it listens at the ring's PC6
  and PC7, is to be read there, 60 being the main unit's section.

## The tower

**One cable into the base serves all three processors.** Every program says for which of them it is:
the base keeps its own and sends the others up through the slip ring, the head keeps its own and
passes the last one to the UWB module.

- **The tower runs on meanwhile.** STM32H743 has its flash in two independent banks (DS12110 Rev 7,
  3.3.1): it writes into one and runs from the other. Then it starts anew and, as after every
  switching on, is not armed.
- **Even the longest program, 890 KB, crosses the ring in some 18 s** at 500 kbit/s, the slower
  speed of its RS-485 (calculated).
- **The radars are left alone:** IWRL6432WMOD comes with TI's program in it, IWR6843ISK gets TI's
  [once, before it is built in](tower/README.md#how-the-radar-of-the-head-is-joined).

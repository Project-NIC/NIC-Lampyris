<div align="center">

# The guns

**Four guns, one board.**

↑ [Lampyris](../README.md)

</div>

---

| gun | for example | its picture | beside the trigger |
|---|---|---|---|
| [pistol](pistol/README.md) | ČZ 75 | [the whole circuit](pistol/blocks.svg) | the safety, the selector |
| [shotgun](shotgun/README.md), sawn off | Brno ZP 49, shortened | [the whole circuit](shotgun/blocks.svg) | the safety, the selector |
| [assault rifle](assault-rifle/README.md) | sa vz. 58 | [the whole circuit](assault-rifle/blocks.svg) | the safety, the selector |
| [sniper rifle](sniper-rifle/README.md) | – | [the whole circuit](sniper-rifle/blocks.svg) | the bolt |

The gun in the second column is only an example of its kind.

## The board

**One board for all four guns,** with the same parts and the same program. Which gun it is, is a
setting written into it together with the arena's [key](../RADIO.md#the-lock).

<!-- the list: tools/parts.py -->

| part | what for | [pistol](pistol/README.md) | [shotgun](shotgun/README.md) | [assault rifle](assault-rifle/README.md) | [sniper rifle](sniper-rifle/README.md) |
|---|---|---|---|---|---|
| Insight SiP ISP3080-UX | the processor nRF52833, UWB, the short-range radio, USB | 1 | 1 | 1 | 1 |
| JST GH, 8 contacts | [the first program](../PROGRAM.md#the-first-program), with 10 kΩ | 1 | 1 | 1 | 1 |
| switch | the trigger: fires, wakes the gun | 1 | 1 | 1 | 1 |
| switch | the safety | 1 | 1 | 1 | – |
| switch | [the selector](#the-selector): single shots or automatic | 1 | 1 | 1 | – |
| Hall sensor DRV5032ZEDBZR | [the bolt](#the-bolt) is drawn to the end | – | – | – | 1 |
| Hall sensor DRV5032ZEDBZR | the bolt is home | – | – | – | 1 |
| magnet, 6 × 6 mm | in the bolt | – | – | – | 1 |
| LCM1027A2445F | [the motor](../POWER.md#the-motor) | 1 | 1 | 1 | 1 |
| TPS7A2033 | 3.3 V for the motor; its pin EN switches it | 1 | 1 | 1 | 1 |
| B5819W | the diode at the motor | 1 | 1 | 1 | 1 |
| red LED KT-0603R | shows the state | 1 | 1 | 1 | 1 |
| TMP1075DGKR | [the thermometer](../PRINCIPLE.md#the-thermometer), in the head; optional | 0 or 1 | 0 or 1 | 0 or 1 | 0 or 1 |
| the head | [not decided](#the-head) | 1 | 1 | 1 | 1 |
| the [common power](../POWER.md#the-parts-of-the-circuit) | cells, guard, charger, supplies | 1 | 1 | 1 | 1 |

<!-- the list ends -->

- **There is one processor in the gun** and it does everything but read the light, should [the
  head](#the-head) read it.
- **Everything is in the grip or in the stock:** the cells, the one board, the button and the
  magnetic connector. Only the head is at the front.
- **The module is at the top end of the board, above the hand,** with no metal near. There the wrist
  hears it past the thumb and the anchors from above; lower down the hand would cover it.
- **The full list,** with the numbers for ordering, is in the folder of every gun.
- **The button is for the supply, the trigger for the processor,** and neither has a wire to the
  other's chip. The button, [hidden in a hollow](../POWER.md#the-guard-and-the-button) and held for
  a second, switches the gun on and off; a gun that sleeps is woken by the trigger, and that pull
  does not fire.
- **The safety** is under a lever where the real gun has it. On safe the gun does not fire and does
  not kick. It does not wake the gun: the processor looks at it before every shot and before the LED
  blinks. Its pull-up is on just for that moment; left on it would take 250 µA, more than the whole
  gun asleep ([`calc/asleep.py`](../calc/asleep.py)). The switch is closed on fire, so a torn wire
  means safe. The sniper rifle has none, its [bolt](#the-bolt) does that.
- **The motor** is [the same as in the suit](../POWER.md#the-motor) and is switched by one pin.
- **One LED,** red. What it blinks, is in a table in the folder of every gun. **Two short weak
  blinks every 5 seconds mean that it is armed,** as at the
  [explosives](../explosives/README.md#how-it-is-armed); a gun that does not blink does not fire.
  How often, is a [register](../RADIO.md#one-message-for-everything); 0 turns it off. The LED looks
  back at the player and is dimmed by the light round about, which the wrist tells the gun. No
  sound.
- **Whose it is:** on safe the trigger is pulled at the wrist, its LED and that of the wrist blink
  together, the trigger again [confirms it](../RADIO.md#pairing-and-unlocking). One hand, one gun.
  Who may take it at all, is a [register](../REGISTERS.md#the-shooting).
- **Over UWB it only listens:** the time, the start, the orders. What it has to say, goes [by the
  wrist](../RADIO.md#the-short-range-radio) and the suit. It speaks over UWB itself only to sign in
  or when it has no wrist.
- **It is set by the cable or by the ceiling,** [whichever is at
  hand](../RADIO.md#two-ways-to-set-a-thing): how long and how fast a burst is, after how long it
  sleeps, when it shakes, how it blinks. All that can be set, is in [the
  registers](../REGISTERS.md).

## The selector

A switch of two positions, on every gun but the sniper rifle: **single shots,** one for every pull
of the trigger, or **automatic,** as long as the trigger is held. The processor looks at the switch
as at the safety, before a shot; it is closed on automatic, so a torn wire leaves single shots.

- **A shot is [two codes](../PRINCIPLE.md#the-code-in-the-light),** sent or read one after the other.
- **On automatic the gun shines or reads in every turn of the light,** sixteen a second. Counted by
  twos that is eight shots a second, by ones sixteen, [a register](../REGISTERS.md#the-shooting). An
  AK-47 fires some ten, an [sa vz. 58](https://en.wikipedia.org/wiki/Vz._58) thirteen, an [M4 twelve
  to sixteen](https://en.wikipedia.org/wiki/M4_carbine).
- **How many shots a burst has at the most,** is a register too; 0 is as long as the trigger is
  held.

## The bolt

**The sniper rifle is loaded by hand after every shot.** Its bolt is a dummy with a magnet in it,
and two [Hall sensors](../explosives/README.md#the-hall-sensors) feel where it is: one at the back,
one at the front. They are the DRV5032ZE of the explosives, which wants a strong magnet.

1. After a shot the gun does not fire.
2. The bolt is drawn to the end and held there for half a second; how long, is [a
   register](../REGISTERS.md).
3. It is pushed home. **The red LED blinks once: it is loaded.** No blink means drawing it again.

- **A tug is not enough,** and neither is drawing it to the end and straight back. So nobody just
  stands and pulls the trigger.
- **The bolt is the safety as well:** until it is home, the gun does not fire.
- **It has no safety and no selector,** so the two sensors take their wires and their pins; the
  setting of the gun says what hangs on them. Only 3.3 V go to them beside. The board is the same as
  in the other guns.
- **A sensor pulls its wire down when it sees the magnet,** as a closed switch does. So with any
  wire torn the gun does not fire.
- **The processor looks at both once a [cycle](../RADIO.md#the-cycle),** with its pull-up on just
  for that moment, as at the safety. Half a second is eight looks in a row. A sensor looks at the
  magnet some 20 times a second, at the slowest once in 75 ms ([its
  sheet](https://www.ti.com/lit/ds/symlink/drv5032.pdf), 6.6), so it does not miss it.
- **They stay away from the motor and the magnetic connector,** which have a magnet in them.

## The head

**It shines on the suit, or it reads the suit; which of the two, is not decided.** All the guns are
the same up to it. The head sits behind the lenses at the end of the barrel and one cable goes to
it: the battery's voltage, the I2C with 3.3 V and two fast wires from the gun's processor.

| if the gun shines | if the suit shines |
|---|---|
| ![The head that shines](head-shines.svg) | ![The head that reads](head-reads.svg) |

**The head that shines has no processor.** The gun's own shapes the code, 11011, and sends it in the
window of its player, in two turns one after the other for a shot. One fast wire blinks the LED
through the driver UCC27517 and the transistor AO3400A, as everywhere in the game; until the program
runs, the driver [holds it dark by itself](https://www.ti.com/lit/ds/symlink/ucc27517.pdf). By
the I2C MCP4017 sets the voltage of its TPS62933, and so how strongly it shines.
It needs no PPS, for the processor that shines has the time itself.

**The head that reads has a processor of its own,** STM32H523CCU6, which does nothing but look for
[the suit's frame](../PRINCIPLE.md#the-code-in-the-light) in the light. OPA2365 makes a voltage of the
photodiode's current and a converter of 16 bits looks at it 16 times a bit, 304 640 times a second.

- **The gun's processor makes the PPS for it,** by one of the two wires: a pulse where every cycle
  begins, 16 a second. It has the time from the ceiling by its own UWB. Between two pulses the head
  counts by its crystal.
- **By the other wire, a UART, the gun hears who it was and where:** whose window and which part of
  the body. It passes that on by the wrist.
- **By the I2C the gun sets it:** how many windows are the people's, what light still counts, how
  strongly the suits shine now; by it comes [a later program](../PROGRAM.md) too.
- **It sleeps with the gun.** When the PPS stops, its processor switches off the regulator of the
  amplifier and the converter and sleeps itself: the amplifier alone would empty the cells in nine
  days ([`calc/asleep.py`](../calc/asleep.py)).
- **The photodiode is fed from the battery's voltage,** through a filter and 680 kΩ. In the full sun
  they lose 0.6 V behind the filter of 940 nm, without it 3.4.
- **Not agreed yet:** the filter of 940 nm before the hole, CBP940, and the type of the converter,
  ADS8864.

### The two lenses

**The barrel is a tube with two whole lenses, the same whether the gun shines or reads.** Both are
bought ready, nothing is cut or glued.

![The two lenses in a gun that shines and in one that reads](lenses.svg)

| from the muzzle | what | where |
|---|---|---|
| 1 | the large lens, 34.5 mm across, focal length 106 mm | in front |
| 2 | the small lens, 16.5 mm across, focal length 65 mm | 4 cm behind it |
| 3 | the LED, or the photodiode behind a hole of 1.6 mm | 6.7 cm behind the small one |

- **The large lens makes the dot:** the light that passes beside the small one goes out nearly
  straight. The dot is 5 cm across at 1 m, 13 at 5 m, 22 at 10 m and 41 at 20 m.
- **The small one makes a weak cone round the dot,** 3.5° to every side, of the light that goes
  through it. It is there for near by, where the dot is so small that it may fall between two
  plates.
- **In a gun that reads it is the other way round:** it sees the place of the dot well and a little
  of what is round it.
- **3 mm more or less do not matter** in the tube. It is matt black inside.
- **The lenses may sit deeper in the barrel,** up to 10 cm behind the muzzle, so that the sun does
  not shine on them. A rifle has the room, a pistol hardly.

#### Which lenses

**The pair above is the base, and others do as well or better;** who builds the gun, chooses by the
barrel that he has. All are whole ones, across and focal length in mm:

| | 34.5 / 106 and 16.5 / 65 | 37 / 147 and 18 / 97 | 40 / 120 and 20 / 70 | 50 / 150 and 25 / 100 |
|---|---|---|---|---|
| bought | [front](https://pgi-shop.de/en/acrylic-lens-oe-34.5-mm-f-106-mm/), [small](https://pgi-shop.de/acrylglas-linse-oe-16-5-mm-f-65-mm/), some 90 CZK | [front](https://pgi-shop.de/en/achromat-2-lens-oe-37-mm-f-147-3-mm/), [small](https://pgi-shop.de/en/achromat-2-lens-oe-18-mm-f-97-mm/), some 350 CZK | not found yet | not found yet |
| the small one is behind the front one | 4 cm | 5.5 cm | 2.6 cm | 4.5 cm |
| from the front one to the LED or the photodiode | 10.6 cm | 14.7 cm | 12 cm | 15 cm |
| the dot at 5, 10, 20 m | 13, 22, 41 cm | 10, 17, 31 cm | 12, 20, 37 cm | 11, 18, 31 cm |
| right of 100 shots at a suit with [a strip of 120 LEDs a metre](../suit/README.md#the-armour) | 78 | 86 | **90** | **92** |
| the same with one of 240 | 88 | 91 | 92 | 92 |
| for it | the cheapest and the shortest, goes into the thinnest barrel | the smallest dot, bought in the same shop | the best of those that are short | finds nearly every shot |
| against it | with the sparser strip half of the shots at 20 m find nothing | long and dearer | a barrel wider by half a centimetre | a barrel of 5 cm, and long |

**If the gun shines, it is all the same:** 80 to 82 shots of 100 by any of them. Any other pair is
told by [`calc/pairs.py`](../calc/pairs.py), and by [`calc/shine.py`](../calc/shine.py) at a suit
with strips.

### The LED

**In the one that shines there are 10 Ω before the LED.** In a hall it needs only some 10 to 60 mA
of the 1.5 A that it bears, and the voltage alone cannot set so little: between them it changes by a
tenth of a volt, and by as much one LED differs from another ([`calc/level.py`](../calc/level.py)).

## The processor's pins

ISP3080-UX brings out 21 beside its reset and its USB ([sheet
R7](https://www.insightsip.com/fichiers_insightsip/pdf/ble/ISP3080/isp_uwb_DS3080.pdf), 3). What the
guns, the [explosives](../explosives/README.md#the-processors-pins) and the [hand
transmitter](../explosives/transmitter/README.md) have in common is on the same pins everywhere.

| pads | pins | what |
|---|---|---|
| 57 | P0.10 | the motor: EN of its regulator |
| 61 | P0.22 | the head, a fast one: the code, if it shines; the PPS to it, if it reads |
| 67 | P0.14 | the head, a fast one: its UART, who and where, if it reads |
| 69 | P0.28 | kept for the head: it measures a voltage, AIN4 |
| 73, 74 | P0.21, P0.06 | I2C to BQ25798 and to the head: to MCP4017 and TMP1075, if it shines, to its processor, if it reads |
| 75 | P0.25 | BQ25798: charging on; its interrupt is not wired, the processor asks it |
| 76 | P0.05 | red LED |
| 77, 78 | P0.27, P0.04 | SMBus to BQ40Z50-R2 |
| 79 | P0.26 | the safety; in the sniper rifle the bolt drawn to the end |
| 80 | P0.02 | the trigger |
| 82 | P0.03 | the selector; in the sniper rifle the bolt at home |
| 94 | P1.00 | SWO, to [the connector of the first program](../PROGRAM.md#the-first-program) |

**Fourteen are taken, seven are free,** for whatever a gun gets more.

- **Six pins are for slow signals only,** up to 10 kHz: P0.02, P0.03, P0.09, P0.10, P0.25 and P0.28
  ([Nordic, nRF52833 pins](https://docs.nordicsemi.com/r/bundle/ps_nrf52833/page/pin.html), aQFN73).
- **P0.09 and P0.10 wake as pins of NFC,** the program makes common ones of them.

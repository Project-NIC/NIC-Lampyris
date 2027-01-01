<div align="center">

# The principle

**How Lampyris works: one board for every kind of thing, and what the light says and when.**

↑ [Lampyris](README.md)

</div>

---

## The rule of the design

**Every kind has one board:** all the guns one, all the explosives with the hand transmitter and the
flag another. What the thing is, its program knows by a setting. All the suits have one circuit, and
the power is one for everything; only [the tower](tower/README.md) has a third cell and boards of
its own. Yet every thing has a folder with a picture of its own, the whole circuit in it. **Grey in
it is what the thing has in common with the others, yellow is what only it has or uses in its own
way;** a dashed box is not decided, one with a question mark is optional.

- **UWB is in the helmet, in every gun, every explosive, the hand transmitter, the flag and the
  tower,** always the same module ISP3080-UX. It has the short-range radio and the processor in it
  too.
- **On the boards of the arms is the cheap module** with an nRF52840, the wrist, which speaks with
  what the hand holds.
- **There is no other radio.**

## The code in the light

**A person sends 11011 and a device 11101.** A person is a gun in somebody's hand; a device is what
works by itself once it is thrown, laid or put up: a grenade, a mine, a charge and a tower. Light is
1, dark is 0. With a dark bit on each side that is seven bits, and
everybody has seven bits of his own sixteen times a second.

| bit | | what it is |
|---|---|---|
| 1 | 0 | dark |
| 2 | 1 | the start |
| 3 to 5 | 101 or 110 | what shone: a person or a device |
| 6 | 1 | the stop |
| 7 | 0 | dark |

- **Who it was, says the window, not the light.** Everything sends in a window of its own, a person
  in that of his number, and the windows are timed by UWB. That is why everything has UWB.
- **A shot is two codes,** one in each of two turns, both as strong. As delivered both have to come:
  they confirm each other, and a runner is harder to hit, as in truth. By [a
  register](REGISTERS.md#the-shooting) one of the two is enough, [which hits far
  more](#what-two-codes-do).
- **On automatic the gun shines in every turn as long as the trigger is held,** and every two codes
  are another shot, eight a second; by [a register](REGISTERS.md#the-shooting) every single one,
  sixteen.
- **Both guns of a player shine in his window at once.** They keep together within some 0.4 µs, of
  the 17.5 of a period of the carrier, so their lights add up. Which of the two has hit, the light
  does not say; a hit is one hit.
- **One's own light does not count:** a suit skips the window of its own player, which may come back
  from a wall, and a gun that reads skips that of its own suit.
- **The start and the stop light both,** so they frame the code: one that came only in part is
  thrown away, and a lone flash of a lamp is never a code.
- **The two codes differ in when the second flash begins,** 18 periods of the carrier after the
  first at a person, 24 at a device.
- **What does not hear the time for 3 seconds does not shine.** With the worst crystals its code
  would be read as its neighbour's after some 7.
- **No UART:** a timer shapes the bits, six periods of the 57.1 kHz carrier a bit, at
  [9520 Bd](PARTS.md#light), the same for a person and a device. A code lasts 30 periods, 0.53 ms.
- **It is read on every part of the body by an STM32H523 of its own.** The sensors sit in the
  [plates of the armour](suit/README.md#the-armour), which gather what falls anywhere on them: 27 on
  an arm with its glove and on a leg with its boot, 18 on the chest with the belly and the sides, 18
  on the back and 18 on the head with the neck, 162 together. Those of a part hang on two ports, so
  two looks take them all, 24 times a bit, 228 480 times a second. The looks go into two long lines
  of 17 windows for each port, dark and all, 23 KB together: one is filled while the other is
  searched. UWB times the looks too, so where a code lies in the line says whose window it is.
- **The program measures the time from the beginning of the first flash to that of the second** and
  does not look for the bits where they should be: the sensor gives every edge out [a little sooner
  or later](sheets/README.md) and its flashes longer, but the time between two beginnings hardly
  changes. In every window it waits for the first flash, for the gap, the second flash and its end.
  An edge that no code can have at that time is a jerk of the wire. The sensor gives 0 in the light
  and 1 in the dark; the program turns it back, all the sensors by one instruction and without a
  gate. Where something shines, nothing is turned: 1 lights it.
- **It never stops reading, for nobody knows who will shoot.** It reckons all the sensors at once,
  27 as a rule and 32 at the most, and goes through every window whether something shines there or
  not. With the 27 sensors of an arm it takes 2 % of the processor while nobody shines, 4 with eight
  shooters at once and 22 when all the 85 windows are lit at all of them
  ([`calc/wires.py`](calc/wires.py)).
- **What it found goes by a serial line to the main unit,** one short packet; the main unit reads no
  sensors itself. It names all the parts of the body that saw the light and the one that saw it the
  most, so a shotgun shows by itself.

**A suit that shines has more to say.** This code would say who was hit but not where, so a suit
sends a frame of eleven bits, twice as fast, every part of the body in a bit of its own:

| bit | | what shines |
|---|---|---|
| 1 | 0 | nothing, it is dark |
| 2 | 1 | the start: the whole suit |
| 3 to 9 | 1 | one part in each: the helmet, the chest, the back, the left arm, the right arm, the left leg, the right leg |
| 10 | 1 | the stop: the whole suit |
| 11 | 0 | nothing, it is dark |

- **The gun tells by the time who it was and where:** the window says the player, the bit that
  shines the part of his body. When it sees more parts at once, it names them all and the one that
  shines the most.
- **The bits are plain:** a lit one shines all the time, 19 040 Bd, without the pulses that the
  ready sensor wants. The gun reads them with a photodiode and [a processor only for
  it](guns/README.md#the-head), which looks 16 times at every bit, 304 640 times a second.
- **The dark bits say how light it is round about,** and the program takes that off: the sun and the
  lamps.
- **The start and the stop are for the clocks too:** the gun moves its bits by them, so a suit that
  is 48 µs off, nearly a whole bit, is still read right. The parts of the suit need not shine quite
  at once either, 20 µs between them spoil nothing.
- **The whole suit takes some 4 to 7.5 A while it blinks,** by [the
  strip](suit/README.md#the-armour) that is on it, and may be set lower by the voltage of its LEDs.
- **Nobody else sends this frame,** so it need not say that it is a person. The gun and the barrel
  of the tower only read it; the grenades, the mines and the charges send their 11101 as ever, at
  9520 Bd, and a suit that shines sees them by the same sensors in its plates. The [ring of the
  tower](tower/README.md#the-target-ring) sends 11101 too, for the guns, but without the pulses, so
  the suits do not take it for a blast.
- **A shot is two frames that the gun has read,** and on automatic it reads as long as the trigger
  is held, as above.

**Sixteen turns a second, 85 windows,** a turn in every cycle of UWB. The people and the devices
share them: first the people, each in the window of his number [over UWB](RADIO.md#the-cycle), 1 to
56, right behind them the devices, each in one of its own; a flag and a set of a charge with its
transmitter have a number too. No two share a window. How many are the people's, is a
[register](REGISTERS.md#what-it-is) that UWB gives to all before a match. It is only
a ratio, any other is as good; where fewer play there may be more grenades and mines:

| people | devices, if the gun shines | devices, if the suit shines |
|---|---|---|
| 56 | 29 | 41 |
| 53 | 32 | 43 |
| 40 | 45 | 53 |
| 16 | 69 | 72 |

**The speed is reckoned from that, exactly:** the windows times the bits of one times the turns, 85
× 7 × 16 = 9520 Bd. So one turn has 595 bits, and there are sixteen of them in a second.

**One clock does for both speeds.** A suit that shines goes just twice as fast, 19 040 Bd. The clock
then runs at that, 1190 pulses a turn, and whatever is slower counts by twos: a suit has a bit in
every pulse, a device holds every bit for two. There are no two kinds of frames to switch between.
With 53 people:

| pulses | who | how he counts |
|---|---|---|
| 1 to 583 | 53 people | 11 pulses each, a bit in every one |
| 584 to 1185 | 43 devices | 14 pulses each, seven bits of two pulses |
| 1186 to 1190 | nobody | dark |

- **UWB sets the beginning of every turn,** from there on everybody only counts.
- **They need no gap between them:** every code begins and ends dark, so between the last suit and
  the first device it is dark for some 157 µs.
- **If the gun shines, there is one speed only:** 595 bits, 85 windows of seven
  ([`calc/slots.py`](calc/slots.py)).

**Three counters keep it,** one behind the other: the bit, seven of them a window; the window, 85 a
turn; the turn, sixteen a second. Each that is full adds one to the next, and UWB starts them anew
in every cycle. In ticks of 16 MHz everything is whole: a period of the carrier has 280, a bit 1680,
a window 11 760 and the 85 windows 999 600 of the million of a cycle; the last 25 µs are dark. The
nRF52833 counts so by itself, without the program: its timers have a mode in which they count the
events of another, joined by the PPI ([its
specification](sheets/README.md), 6.15 and 6.28). Beside the UWB program it is to be tried.

**The dark is there for the clocks.** Everything hears the ceiling itself, a gun too, and keeps the
time within some 0.2 µs; a bit lasts 105. At the worst corners of the sensor's
sheet nothing is lost until two neighbours stray towards each other by more than a tenth of a bit
each, 10 µs. The worst crystals do that in two cycles, and UWB tells the time in every one; a
program that has learnt how its crystal runs holds out for 10 seconds. And the lights of
two players never meet, for they could put each other out: both flicker at 57.1 kHz, and one may
shine just when the other is dark.

## What two codes do

Of 100 shots at 1 to 20 m so many hit ([`calc/repeat.py`](calc/repeat.py)). Which of the two holds,
is [a register](REGISTERS.md#the-shooting):

| | he stands | he runs, the gun follows him | he runs, the gun stays |
|---|---|---|---|
| the gun shines, both have to come | 97 | 91 | 42 |
| the gun shines, one is enough | 98 | 98 | 88 |
| the suit shines, both have to come | 86 | 76 | 26 |
| the suit shines, one is enough | 94 | 93 | 76 |

## Why sixteen turns

A shot waits for its window, 31 ms on average and 62 at the most. With eight turns
it would wait twice as long, and a player who runs across at 3 m/s gets 38 cm away in that time. Of
100 shots aimed at where he was, so many hit him by one code:

| | 8 turns | 16 turns | he stands |
|---|---|---|---|
| the gun shines | 61 | 87 | 98 |
| the suit shines | 38 | 56 | 92 |

The suit that shines is reckoned here with strips, the one that the gun shines at with [its
plates](suit/README.md#the-armour). All of this is calculated by
[`calc/windows.py`](calc/windows.py), [`calc/pane.py`](calc/pane.py),
[`calc/reader.py`](calc/reader.py), [`calc/slots.py`](calc/slots.py),
[`calc/wires.py`](calc/wires.py) and [`calc/marks.py`](calc/marks.py).

## The thermometer

**A suit has one, TMP1075, in the helmet beside the light sensor,** on the same I2C. It tells the
program how warm it is, for in the warm an infrared LED shines less, by half a percent for every
degree ([the one for the guns](PARTS.md#light)).

- **In the guns, the explosives and the tower it is optional;** whether it is fitted, is decided
  with the light. In a gun and in the tower it is in the head beside the diode, in the explosives
  beside the light sensor on the board. The hand transmitter needs none.
- **The chips on one I2C do not get in each other's way,** for each has an address of its own:
  TMP1075 0x48, with its three address pins at ground, LTR-329ALS-01 0x29, MCP4017 0x2F, BQ25798
  0x6B.
- **It is right within 1 °C** ([sheet](https://www.ti.com/lit/ds/symlink/tmp1075.pdf)) and costs
  some 8 CZK.
- **The [thermistors on the cells](POWER.md#the-cells) are another thing.**

## What it is made of

| | thing | its picture | what makes it different |
|---|---|---|---|
| **[suit](suit/README.md)** | [main unit](suit/main-unit/README.md), on the back | [blocks](suit/main-unit/blocks.svg) | runs the suit, charges it |
| | [belt](suit/belt/README.md) | [blocks](suit/belt/blocks.svg) | the cells |
| | [head](suit/helmet/README.md), in the helmet | [the whole circuit](suit/helmet/blocks.svg) | UWB, the light sensor, the thermometer |
| | [chest](suit/chest/README.md) | [the whole circuit](suit/chest/blocks.svg) | – |
| | [back](suit/back/README.md) | [the whole circuit](suit/back/blocks.svg) | – |
| | [arm](suit/arm/README.md), two | [the whole circuit](suit/arm/blocks.svg) | the short-range radio, called the wrist |
| | [leg](suit/leg/README.md), two | [the whole circuit](suit/leg/blocks.svg) | – |
| | the suit together | [blocks](suit/blocks.svg), [power](suit/power.svg) | |
| | the [board of a part](suit/README.md#the-board-of-a-part) of the body, seven | it [sees](suit/part-sees.svg) or it [shines](suit/part-shines.svg) | not decided which |
| **[guns](guns/README.md)** | [pistol](guns/pistol/README.md) | [the whole circuit](guns/pistol/blocks.svg) | – |
| | [shotgun](guns/shotgun/README.md), sawn off | [the whole circuit](guns/shotgun/blocks.svg) | – |
| | [assault rifle](guns/assault-rifle/README.md) | [the whole circuit](guns/assault-rifle/blocks.svg) | – |
| | [sniper rifle](guns/sniper-rifle/README.md) | [the whole circuit](guns/sniper-rifle/blocks.svg) | loaded by a bolt, two Hall sensors feel it |
| | the [head](guns/README.md#the-head) of them all | it [shines](guns/head-shines.svg) or it [reads](guns/head-reads.svg) | not decided which |
| **[explosives](explosives/README.md)** | [grenade](explosives/grenade/README.md) | [the whole circuit](explosives/grenade/blocks.svg) | a pin and a lever, then the time |
| | [pressure mine](explosives/pressure-mine/README.md) | [the whole circuit](explosives/pressure-mine/blocks.svg) | two pins, a foot |
| | [tripwire mine](explosives/tripwire-mine/README.md) | [the whole circuit](explosives/tripwire-mine/blocks.svg) | a pin, a cord; its blast goes one way |
| | [remote charge](explosives/remote-charge/README.md) | [the whole circuit](explosives/remote-charge/blocks.svg) | a pin, an order by UWB |
| | [hand transmitter](explosives/transmitter/README.md) | [the whole circuit](explosives/transmitter/blocks.svg) | gives that order, one set with its charge |
| | the [blast](explosives/README.md#whom-it-hits) of them all | [its light](explosives/blast.svg) | the same whoever shines |
| **[flag](flag/README.md)** | flag, one or two a team | [the whole circuit](flag/blocks.svg) | says who carries it and whether it is at home |
| **[tower](tower/README.md)** | tower | [the whole circuit](tower/blocks.svg), [its shape](tower/drawing.svg) | shoots by itself: radars, two servos, processors of its own, a third cell, a ring by which it is shot down |
| **[arena](arena/README.md)** | [anchor](arena/anchor/README.md), 5 to 128 | [blocks](arena/anchor/blocks.svg) | on the ceiling, hears the tags |
| | [server](arena/server/README.md) | [blocks](arena/server/blocks.svg) | joins them together |
| | a [hall with partitions](arena/README.md#an-example-with-partitions) | [from above](arena/plan.svg) | an example of where the anchors hang |

For all of them: the [radio](RADIO.md), the [registers](REGISTERS.md), the [power](POWER.md), the
[program](PROGRAM.md) and how it gets in, the [parts](PARTS.md). What was set aside is in [Why
not](WHY.md).

**In the folder of every thing is its picture and the list of its parts:** what is fitted, how many
pieces, and what does not belong there. Only in the lists are the connectors of the cells and of the
first program, and the smallest parts. The pictures are drawn by
[`tools/blocks.py`](tools/blocks.py), those of the light by
[`tools/circuits.py`](tools/circuits.py), the tower's by [`tools/tower.py`](tools/tower.py), the
hall from above by [`tools/plan.py`](tools/plan.py), the lists written by
[`tools/parts.py`](tools/parts.py), the registers by [`tools/registers.py`](tools/registers.py). A
thing that gets something more has it added on its own line there, and only its picture and its list
change.

<div align="center">

# The explosives

**A grenade, two mines, a charge and its hand transmitter: one board, one program.**

↑ [Lampyris](../README.md)

</div>

---

![The explosives' board](blocks.svg)

**One board for all five,** with one program, and the [flag](../flag/README.md) has it too. The
grenade, both mines, the charge and the hand transmitter differ in what is fitted on it: a part that
a thing does not need is left off and its place stays empty. What the thing is, is a setting written
into it together with the arena's [key](../RADIO.md#the-lock): by it the program knows which of its
inputs it minds and what it does.

| | what sets it off | its picture | its safety | its switches |
|---|---|---|---|---|
| [grenade](grenade/README.md) | the time, from the moment its lever is let go | [the whole circuit](grenade/blocks.svg) | one pin | one, the lever |
| [pressure mine](pressure-mine/README.md) | the time, from the moment the foot that stepped on it leaves | [the whole circuit](pressure-mine/blocks.svg) | two pins | four in parallel, the foot |
| [tripwire mine](tripwire-mine/README.md) | whoever trips over its cord; its blast goes one way | [the whole circuit](tripwire-mine/blocks.svg) | one pin | none, the cord has the second Hall sensor |
| [remote charge](remote-charge/README.md) | its transmitter from afar | [the whole circuit](remote-charge/blocks.svg) | one pin | none |
| [hand transmitter](transmitter/README.md) | – | [the whole circuit](transmitter/blocks.svg) | none | one, the firing button |

## The board

<!-- the list: tools/parts.py -->

| part | what for | [grenade](grenade/README.md) | [pressure mine](pressure-mine/README.md) | [tripwire mine](tripwire-mine/README.md) | [remote charge](remote-charge/README.md) | [hand transmitter](transmitter/README.md) |
|---|---|---|---|---|---|---|
| Insight SiP ISP3080-UX | the processor nRF52833, UWB, the short-range radio, USB | 1 | 1 | 1 | 1 | 1 |
| JST GH, 8 contacts | [the first program](../PROGRAM.md#the-first-program), with 10 kΩ | 1 | 1 | 1 | 1 | 1 |
| Hall sensor DRV5032ZEDBZR | the pin | 1 | 1 | 1 | 1 | – |
| Hall sensor DRV5032ZEDBZR | the second pin | – | 1 | – | – | – |
| Hall sensor DRV5032ZEDBZR | the cord | – | – | 1 | – | – |
| resistor 1 MΩ | holds the Hall sensor's output up | 1 | 2 | 2 | 1 | – |
| magnet, 6 × 6 mm | before the Hall sensor: in the pin, at the cord | 1 | 2 | 2 | 1 | – |
| switch | the lever: let go, it starts the time | 1 | – | – | – | – |
| switch | the foot; in parallel, on one wire | – | 4 | – | – | – |
| switch | the firing button: wakes it, fires | – | – | – | – | 1 |
| JST GH, 2 contacts | the wires to the switches | 1 | 1 | – | – | 1 |
| infrared LED SFH 4240-Z | [the blast](#whom-it-hits): it hits the suits | 33 | 33 | 33 | 33 | – |
| resistor of some 1 Ω | one at every row of three infrared LEDs | 11 | 11 | 11 | 11 | – |
| TPS62933 | the voltage of the infrared LEDs | 1 | 1 | 1 | 1 | – |
| MCP4017 | sets that voltage: how strongly they shine | 1 | 1 | 1 | 1 | – |
| AO3400A | blinks them the code | 1 | 1 | 1 | 1 | – |
| UCC27517DBVR | drives that transistor, with 1 µF; holds it off until the program runs | 1 | 1 | 1 | 1 | – |
| white LED 2835, 5000 K | [the white flash](#the-white-flash) | 32 | 32 | 32 | 32 | – |
| resistor 10 Ω | one at every white LED | 32 | 32 | 32 | 32 | – |
| AL8843SP-13 | holds the current of the flash | 1 | 1 | 1 | 1 | – |
| SS34 | the diode of AL8843 | 1 | 1 | 1 | 1 | – |
| 33 µH, 0.05 Ω, 10 µF | the coil, resistor and capacitor of AL8843 | 1 of each | 1 of each | 1 of each | 1 of each | – |
| LTR-329ALS-01 | the light round about: turns the flash and the red LED down in the dark | 1 | 1 | 1 | 1 | – |
| red LED KT-0603R | shows the state | 1 | 1 | 1 | 1 | 1 |
| FUET-1230 | [the beeper](#the-beeper), with two resistors | 1 | 1 | 1 | 1 | 1 |
| LCM1027A2445F | [the motor](../POWER.md#the-motor) | 1 | 1 | 1 | 1 | 1 |
| TPS7A2033 | 3.3 V for the motor; its pin EN switches it | 1 | 1 | 1 | 1 | 1 |
| B5819W | the diode at the motor | 1 | 1 | 1 | 1 | 1 |
| a magnet at its back | holds it on metal | – | – | – | 1 | – |
| TMP1075DGKR | [the thermometer](../PRINCIPLE.md#the-thermometer); optional | 0 or 1 | 0 or 1 | 0 or 1 | 0 or 1 | – |
| the [common power](../POWER.md#the-parts-of-the-circuit) | cells, guard, charger, supplies | 1 | 1 | 1 | 1 | 1 |

<!-- the list ends -->

- **The full list,** with the numbers for ordering, is in the folder of every one of them, and there
  is also a table of what its red LED blinks. A blink means the same everywhere, in the
  [guns](../guns/README.md#the-board) too.
- **On wires are the parts that every one of them has elsewhere:** the infrared and the white LEDs,
  the switches and the motor.
- **The board has to fit into the smallest of the five,** its size comes with the cases.
- The module sits at the edge of the board with no metal under its antennas. The sensor of movement,
  LIS2DE12, is inside it and takes no pin of the board.

## The Hall sensors

**DRV5032ZE, the kind that needs a strong magnet.** It surely sees one from 63 mT and surely lets it
go under 30 mT ([sheet](https://www.ti.com/lit/ds/symlink/drv5032.pdf), 6.6), so an ordinary magnet
held to the case does not fool it.

- **The magnet has to be strong and near:** a neodymium cylinder of 6 × 6 mm is seen up to some 4.9
  mm and let go from some 7.3 mm (calculated by [`calc/magnet.py`](../calc/magnet.py)), so a wall of
  2 mm fits between them.
- **It takes some 1.6 µA** and looks 20 times a second.
- **Each has a resistor of 1 MΩ to 3.3 V,** for its output only pulls down. The processor's own
  pull-up would take some 250 µA all the time that the pin is in, the resistor takes 3.3
  ([`calc/asleep.py`](../calc/asleep.py)).
- **The motor and the magnetic connector have a magnet in them,** so they stay away from it.

**The switches** are plain ones, all of a thing on one wire. The lever of the grenade holds its one
pressed while it lies, so the processor's pull-up at that wire is on only from the moment the pin is
pulled.

## Whom it hits

**By infrared light, the same whether the guns shine or the suits.** An explosive always sends and
never reads, so it has one circuit for both.

![What a mine shines with](blast.svg)

- **33 infrared LEDs SFH 4240,** eleven rows of three with a resistor of some 1 Ω each. At 200 mA a
  row they take 2.2 A while they are lit. All have as many of them.
- **The infrared code goes first, the white flash right after it.** The code lasts half a
  millisecond, so the eye does not see it, and the cells never feed both at once. From cells nearly
  empty the rows still get some 5.0 V for the 4.8 that three LEDs want.
- **In the grenade, the pressure mine and the charge they look all round. In the [tripwire
  mine](tripwire-mine/README.md) all look to the front:** it is the directional one, and the same
  light in one direction reaches twice as far, every blast up to 15 m.
- **A TPS62933 feeds them, an MCP4017 sets its voltage,** and so how strongly they shine. An AO3400A,
  driven by UCC27517, blinks them the [code of a
  device](../PRINCIPLE.md#the-code-in-the-light), 11101, in the window of this one.
- **The suit sees them by the sensors in its [plates](../suit/README.md#the-armour),** which it has
  whoever shines. Up to 8 m it catches every blast that goes all round, from any side: at 5 m by six
  of its seven parts, at 8 by five; in front it sees one from some 11 m. That is for a usual piece
  of the LED, with the weakest class all of it is a fifth shorter
  ([`calc/level.py`](../calc/level.py), [`calc/blast.py`](../calc/blast.py)).

## How it is armed

1. **The button switches it on** and it [signs in](../RADIO.md#signing-in): it gets its number, its
   settings and the key, and **the red LED blinks three times.** As long as the ceiling has not
   taken it in, it cannot be armed, for it would blink and hit nobody; after 5 minutes it then
   [switches itself off](../POWER.md#how-long-until-it-switches-itself-off).
2. It sleeps, ready for 12 hours, and the pin [wakes it](../POWER.md#asleep-and-awake).
3. The pin is pulled, at the pressure mine both; at the grenade the hand holds the lever. It asks
   [whose wrist is by it](../RADIO.md#pairing-and-unlocking), and the wrist says the player, his
   role and his team. If he may arm it, **the red LED blinks once: it is armed,** and it reports at
   whose hand. No blink means that it did not see such a wrist and stays locked.
4. From then on the LED gives two short weak blinks every 5 seconds, so that everybody who looks
   well sees that it is armed. How often, is a [register](../REGISTERS.md#what-it-shows); 0 means
   dark. The light sensor turns the LED down in the dark. Until it goes off, it [cannot be switched
   off](../POWER.md#the-guard-and-the-button).
5. **The pin put back makes it safe,** when [whoever puts it there may](#who-makes-it-safe). The LED
   blinks once more.

**Who may arm it, is a [register](../REGISTERS.md#the-blast):** a player, a team, a role or anybody,
as delivered anybody. So whoever gets hold of an explosive that is not armed may lay it against
those who brought it.

**Whose it is, the explosive does not know.** It says its number and what happened to it, and its
blast hits everybody who sees it, whoever laid it and his team too. Whether it kills its own and for
whom it counts, decides the game on the [server](../arena/server/README.md).

The hand transmitter has no pin, its [firing button](transmitter/README.md) wakes it.

## When somebody moves it

**An armed mine or charge goes off when somebody lifts it or tilts it,** so nobody just carries it
away. The sensor of movement inside the module feels it, no part is added.

1. The pin is pulled and the thing is put down.
2. When it has lain still for some seconds, it begins to watch how it lies. So it does not go off
   while it is being put down.
3. Whoever tilts it from then on, sets it off.
4. Whoever may, first puts the pin back, which [makes it safe](#who-makes-it-safe), and then takes
   it away.

- **It watches the tilt, not shocks:** those come from everybody who runs past.
- **The pressure mine does not mind the tilt from the moment a foot comes on it,** neither under it
  nor in the seconds after it has left, for only its [own time](pressure-mine/README.md) is to set
  it off.
- **The charge** goes off also when it is torn off the metal that it holds on.
- **The grenade does not watch,** it is made to be thrown.
- **Two [registers](../RADIO.md#one-message-for-everything):** by how many degrees it may be tilted,
  0 means that it does not watch at all, and how long it has to lie still first. The numbers come
  from a trial.

## Who makes it safe

**Whoever the [register](../REGISTERS.md#the-blast) lets: a player, a team, a role or anybody.** As
delivered it is the one who armed it and a pyrotechnician. Since an armed mine cannot be moved, a
pyrotechnician is the way to get rid of another's. He carries a pin of his own, which is only a
magnet, and puts it in without tilting the mine; at the pressure mine one of the two is enough.

The mine asks [whose wrist is by it](../RADIO.md#pairing-and-unlocking), as when it was armed:

| who put the pin in | what an armed mine or charge does |
|---|---|
| somebody who may | is safe, the LED blinks once |
| anybody else | goes off |
| it hears no wrist | nothing: it stays armed and asks again |

- **The last row** is there so that nobody is killed by his own mine only because the radio did not
  hear him.
- **Once safe, it may be armed again** by whoever may arm it, so a pyrotechnician can lay it against
  those who had laid it.
- **Who is a pyrotechnician,** is one of the sixteen [roles](../REGISTERS.md#the-player) in the
  wrist. It is written before the game or over UWB in the middle of it, through the suit. The mine
  asks the wrist alone, never the server, so it works also where it hears no anchor.
- **What it does when somebody else puts a pin in,** is a register too: goes off, as delivered, or
  nothing.

## The white flash

For the eyes only, no device reads it: 32 plain white LEDs of 5000 K, 2 A together, some 1000 lm
(calculated), **one flash of some 0.1 s, never a row of them,** because of epilepsy.

- **AL8843 holds the current,** whatever the warmth, the cells and the pieces of the LEDs
  ([sheet](https://jlcpcb.com/partdetail/C507866), DS40367 Rev. 2). It runs from the charger's SYS,
  5.6 to 7.2 V. The 10 Ω at every LED only share the current out evenly.
- **One wire switches it and dims it,** its pin CTRL. Left alone, that pin means full light, so a
  resistor to ground keeps it dark while the processor starts.
- **In the dark it is turned down** by LTR-329ALS-01, so that it does not blind.

## The beeper

FUET-1230 ([page](https://jlcpcb.com/partdetail/C391037)), a piezo of 12 × 12 mm, some 10 CZK. It
has no magnet, so it does not disturb the Hall sensors, and no oscillator: the program makes its
tone, 4 kHz.

- **It hangs between two pins of the processor,** each through a resistor. When one goes up the
  other goes down, so from 3.3 V it gets 6.6 V from peak to peak and needs no transistor.
- **At least 75 dB at 10 cm from 3 V** by its sheet, from 6.6 V some 82 dB (calculated).
- When it beeps is a rule of the game, as with the motor; before the blast, for example.

## The processor's pins

The [same as in the guns](../guns/README.md#the-processors-pins), but for these:

| pads | pins | what |
|---|---|---|
| 56 | P0.09 | Hall sensor 1: the pin |
| 73, 74 | P0.21, P0.06 | I2C to BQ25798, LTR-329ALS-01, MCP4017 and TMP1075 |
| 79 | P0.26 | the white flash: CTRL of AL8843 |
| 80 | P0.02 | Hall sensor 2: the second pin or the cord |
| 82 | P0.03 | the wire for switches: the lever, the foot or the firing button |
| 84, 86 | P0.11, P0.07 | the beeper |
| 61 | P0.22 | the blast: the code, to UCC27517 |
| 67, 69 | P0.14, P0.28 | free, there is no head |

**Fifteen of the 21 are taken,** the same in all five and in the flag; the pin of a part that is
left off is idle.

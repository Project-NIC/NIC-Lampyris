<div align="center">

# The tower

**It finds whoever comes near, turns to him and shoots.**

↑ [Lampyris](../README.md)

</div>

---

![The tower from the front and from the side](drawing.svg)

**It works whoever shines,** the gun at the suit or the suit at the gun. It finds a player by radar,
not by his light, so what it needs to find him is the same in both games. Only the barrel and the
[target ring](#the-target-ring) go by who shines. The budget asked for the electronics is 5 000 to 6
000 CZK; the parts come to 13 000 CZK, 4 900 of it the radar of the head and 3 700 the two servos,
so the budget is open.

![The whole circuit](blocks.svg)

Grey is what the tower has the same as the other things of the game, yellow is what only it has; a
dashed box is not decided.

## What it does

1. **It sees all round,** by three fixed radars, and finds who is near and from which side.
2. **It turns to him,** on and on in either direction, never back round to its stop.
3. **It looks at him** with a fourth radar on the part that turns, and aims at the middle of
   him, in height too.
4. **It shoots** with its barrel, [never blind](#when-it-shoots), and reports it over UWB under a
   number of its own.
5. **It can be shot down,** by whoever hits [the target ring](#the-target-ring) round it.
6. **It says that it is armed** by [its red LED](#what-the-led-says), and when it is wanted, where
   it stands by [a white beacon](#the-beacon).

What can be set in it and read from it, is in [the registers](../REGISTERS.md): how fast it turns,
how fast it reacts, how clever it is and so on.

## How it finds a player

**Radar, because light and the place in the arena fail.** In a game smoke and flashes blind a
lidar: it measures what comes back, and smoke sends its light back at once. The place of a player
told by the game's radio would need an exact plan of the arena, gives no height, and makes the tower
shoot at walls.

**All round: three TI IWRL6432WMOD in the base,** 120° apart. **On the head: one TI IWR6843ISK,**
looking forward with the barrel ([the figures](../sheets/README.md)).

- **IWRL6432WMOD finds an adult 15 m away straight ahead and 8 m at the edge,** ±60°; it sees 120°
  to the sides and 120° up and down. Six antennas across and two in height give the direction and,
  roughly, the height; two people closer than some 19° merge. It sends a point cloud over SPI and
  does no tracking; the base's processor does it. It takes 3.3 V, up to 1.09 A at the peak, and
  each has [a converter of its own](#the-supplies). The three [take
  turns](#the-three-in-the-base-take-turns).
- **TI sells IWRL6432WMOD at 10.989 USD,** some 260 CZK, by the reel of 600
  ([TI](https://www.ti.com/product/IWRL6432WMOD/part-details/IWRL6432BAFCLIMBBR)); the price of a
  few is not known.
- **IWR6843ISK tracks people to 15 m** with TI's ready firmware for people tracking, in x, y and z,
  120° across and 40° in height (TI, TIDUE71). It is an evaluation board, some 210 USD at Arrow and
  DigiKey, some 4 900 CZK, and [plugs into the head's board](#how-the-radar-of-the-head-is-joined).
- **The base and the head do not disturb each other,** so they measure at the same time and neither
  waits. They send in bands of their own: IWRL6432WMOD between 57.0 and 59.4 GHz by its FCC grant,
  IWR6843 between 60 and 64 GHz. The base's signal is also too weak to blind the head's receiver, by
  16 dB at 20 cm (calculated, `calc/tower.py`).
- **No radar of 24 GHz was found** that tells where a person is beyond some 6 to 8 m.
- **The radars stand still while they measure;** the tower measures when it has turned.
- **Through a thin partition a radar may see.** The tower may then turn to a player behind it, but
  its shot does not pass. That is what [the map of the partitions](#the-map-of-the-partitions) is
  for.
- **20 cm at least between a radar and a person** while it sends: so TI's guide asks for IWR6843ISK
  and the FCC grant for IWRL6432WMOD.

### The three in the base take turns

**They send in the same band, so each looks while the other two are silent.** Otherwise one could
take another's signal for a player who is not there (TI, SWRA662A, 2.3.3). It happens seldom, but
turns rule it out.

1. **The base's processor starts them one after another** over SPI, a third of a period apart: at
   five looks a second 67 ms.
2. **A look sends for 16 ms at the most,** reckoned from what the radar takes, so it fits. If the
   radar pauses inside a look, the look is longer; that is measured on the first piece.
3. **Then each goes on by its own clock,** and the clocks slowly part. Each radar marks the end of
   its look by a pin; when two come near each other, the processor starts one of them anew. With the
   worst clocks that is once in some two minutes.

**Nothing is lost by it:** each looks as often as it would alone.

### How the radar of the head is joined

**It plugs into the head's board and speaks straight by UART, without USB.** IWR6843ISK is 55 ×
68.5 mm with eight holes of 3 mm; the antennas are on its front, on its back is the connector J1 of
60 contacts, Samtec QSH-030-01-L-D-A. The other half, QTH-030-01-L-D-A, is on the head's board, and
the two boards then stand 5 mm apart (TI, SWRR164, revision D).

| contact of J1 | what goes there |
|---|---|
| 57, 59 | the first UART, both ways: the radar gets its settings by it |
| 18 | the second UART, out only: the players it tracks |
| 12 | reset |
| 20, 26, 32, 38, 44, 50 | ground |

- **The first UART runs at 115 200 Bd, the second at 921 600,** as TI's program has them (TI's
  forum, by a search).
- **5 V comes by two wires** to its points TP13 (+) and TP12 (ground), as TI advises for a higher
  current: the plug has a single contact for 5 V, and that bears 1 A.
- **It takes some 2.5 A at the most:** its own input holds it about there (TPS2115A with 200 Ω), and
  its converter gives 3.
- **Its program is loaded once, before it is built in,** from a computer over its own USB. Then its
  switch S1.3 and S1.5 are on, S1.1 and S1.2 off (SWRU546E, 3.5.1 and table 3-3).
- **After every switching on the head sends it its settings.** They are TI's file for 14 m,
  `ISK_14m_extended.cfg`. The tower shoots as far as that and no farther.

## The map of the partitions

**A tiny lidar on the side of the head looks round once, before the game.** It measures one point
straight ahead of it. The head turns it once round, and the tower knows how far the nearest
partition is in every direction.

1. The tower is put in its place and switched on.
2. Somebody has it look round from afar, by [a register](../REGISTERS.md). It is done after every
   switching on and whenever the tower is moved: it does not feel that somebody has turned it, and
   the old map would then mislead it.
3. One turn in some 10 s with 100 measurements a second gives a point every 0.36°, that is 9 cm at
   15 m (calculated).
4. Then the lidar is off for the whole game, by [its own regulator](#the-supplies), so neither smoke
   nor flashes matter to it, and its light does not mix with the game's.

**What it makes of the map:**

- **A player farther than the partition in his direction is behind it,** so the tower [does not
  shoot](#when-it-shoots) at him.
- **Where the distance jumps, a partition ends;** there he may come out.
- **A direction with nothing measured** is either free or ends in a black partition, which the lidar
  does not see from afar. There the tower shoots only as far as the lidar sees a black one too, some
  6 m.

**What it does not see:**

- **It knows only the height of the lidar.** A low partition under it and a window above it are not
  in the map.
- **Whoever stands there while it looks round** is taken for a partition, so it is done with the
  place empty, or once more.

**The lidar is YDLIDAR SDM18:** 21 × 15 × 8 mm, 1.4 g, 3.3 V and 150 mA at the most, over UART, 0.2
to 18 m on a light board ([the figures](../sheets/README.md)); some 750 CZK. On a black one,
which sends back a tenth of the light, some 6 m (calculated; its sheet does not say).

## When it shoots

**Only at a player it has in its sight, never blind.** All of this has to hold at once:

1. It is armed.
2. It has the map of the partitions. Until it has looked round, it does not shoot.
3. The radar on the head has him just now. When it loses him, the tower stops at once: it shoots
   neither at the place where he was nor where he ought to be.
4. He is nearer than the partition in his direction.
5. He is within its reach and in the part it guards. Both are [registers](../REGISTERS.md); the
   direction is counted from a mark on the base.
6. Both servos are where they were sent.
7. The base and the head hear each other. Many times a second each says over the slip ring that it
   runs; without a fresh word from the other each stops what is its own, the head the shooting
   and the tilt, the base the turning. The one that still hears or has UWB reports it.

**Where the suit shines, it is surer still:** the barrel reads the player's own light, and no light
comes through a partition. Without his light there is no hit.

## How clever it is

[A register](../REGISTERS.md) sets it, so one tower can be easy for beginners and hard for others:

| level | what it does |
|---|---|
| 0 | it aims at where the player is when it finds him |
| 1 | it reckons from his last places where he will be when it has turned, and aims there |
| 2 | as 1, and it minds a player behind a partition too: it turns with him and waits where he comes out |

- **At every level it shoots only [at a player in its sight](#when-it-shoots).** The level says only
  where it aims meanwhile.
- **The three radars in the base stand still for good,** so they follow the player also while the
  head turns; from their places in a row the base's processor reckons his way.
- **Level 2 uses that a radar sees through a thin partition.** A metal one hides him from it. How
  far it sees through chipboard, is to be tried.
- **That a partition is between, and where it ends,** says [the map](#the-map-of-the-partitions).

## The barrel

**One barrel with one path of light, the one the game uses:** where the gun shines, an infrared
LED behind a lens that sends the game's code; where the suit shines, [the head of a gun that
reads](../guns/README.md#the-head), whole, with its two lenses and its own processor. The board of
the tower's head serves either game: what the game does not use, is not fitted.

- **It hits a place as large as a palm at 15 m,** some 0.4°; a wider cone can always be made. With
  an emitter of some 1 mm that asks for a focal length of some 150 mm (calculated roughly, not
  measured).
- **The head's processor drives it** on its timers, and fires only [when it may](#when-it-shoots).
- **The light is of 940 nm,** the most common infrared.
- **The sender is LEDs on the board, switched by AO3400A with its driver UCC27517,** as in the guns
  and the explosives, their current set by a current source.
  The receiver and the sender must agree in the wavelength, the carrier, the speed and the code.
- **A carrier of 57.1 kHz and 9520 Bd,** six periods of the carrier a bit (calculated). Vishay's
  ready receiver TSDP34156 takes bursts of 6 periods at least and gaps of 6 at least ([the
  figures](../sheets/README.md)).
- **No UART:** the head's timers make the carrier and shape the bits, six periods of it each.
- **The code is the game's,** [11101](../PRINCIPLE.md#the-code-in-the-light), that of a device, in a
  window of its own, sixteen times a second; by it everybody knows the tower.
- **Where the suit shines, the barrel only reads** its [plain
  bits](../PRINCIPLE.md#the-code-in-the-light), 19 040 Bd, 16 looks at each; in the tower's window
  shines [the target ring](#the-target-ring). Its head gets the PPS by one wire and says by another
  who it was and where, as in a gun.
- **It is one of the [devices](../RADIO.md#the-cycle),** with a number, a window in the light and a
  place over UWB, whoever shines. The windows are timed by UWB, so the UWB module has a wire of its
  own to the head's processor for the beat of the time, the PPS.
- **A thermometer beside the diode,** TMP1075, is optional: in the warm an infrared LED shines less.

## The target ring

**Whoever hits it, hits the tower.** Eight flat plates of some 12 × 10 cm stand in an octagon
on the collar of the part that turns, of the same acrylic and paint as [the plates of the
suit](../suit/README.md#the-armour).

| | the gun shines | the suit shines |
|---|---|---|
| 16 sensors TSDP34156, two in a plate | they see the shots and the blasts | they see the blasts |
| a strip with infrared LEDs, some 1.6 m | – | it shines in the gaps between the plates |
| who reports a shot | the tower: player 12 has hit me | the gun: I have hit number 80 |

- **The plates are flat,** for a strip does not bend on its edge, and so nothing has to be bent hot.
- **The sensors are there whoever shines,** so a grenade or a mine destroys the tower too. They cost
  some 460 CZK.
- **If the suit shines, the target ring sends 11101 in the tower's own window,** without the pulses
  of the carrier, or the sensors of the suits would take it for a blast. It is fed as the LEDs of [a
  part of the suit](../suit/part-shines.svg), by a TPS62933 of its own, and takes some 0.4 to 0.6 A
  while it is lit. A roll of the strip costs some 690 CZK, a third of it is used.
- **Only the windows of the people count as shots,** so its own barrel does not hit it.
- **The tower only reports a hit.** How many it bears, reckons the game and switches it off. Then it
  does not shoot, does not turn and does not shine until the game switches it on.
- **It is on the head,** where the time comes from UWB, and on the collar it does not stand before
  the radar.
- **Only the target ring counts, not the whole tower.** From near, the palm of a gun has to come
  into the 10 cm, at 20 m its dot is 41 cm across. That it is some 30 cm across is a guess, the
  tower has no measures yet.

## The servos

**Two Feetech STS3250 (gears 1 : 345):** one turns the tower, one tilts the barrel. Each holds
50 kg·cm stalled at 12 V, some 16 kg·cm lasting, by the shops' tables
([the figures](../sheets/README.md)).

- **Each knows its place itself:** a magnetic sensor with 4 096 steps a turn, 0.088° a step, which
  is 23 mm at 15 m; a palm there is some 4.5 steps (calculated). The play in its gears may be more,
  up to 0.5° by the sheet of the smaller STS3215, 13 cm at 15 m. No other sensor of the place is
  needed; the tower is calibrated once, by [a register](../REGISTERS.md).
- **It turns on and on in the servo's step mode,** so many steps from where it stands. Its
  multi-turn mode would end after seven turns to one side (the same
  [sheet](../sheets/README.md)).
- **Each has a bus of its own to its processor,** the turning to the one in the base, the tilt to
  the one on the head: half duplex, on one wire, for these servos are made so. They report their
  place, speed, load, voltage, warmth and current; a published program drives the STS3250 by the
  same table as the STS3215
  ([LeRobot](https://github.com/huggingface/lerobot/blob/v0.3.3/src/lerobot/motors/feetech/tables.py)).
- **They run behind the charger, from its output as everything else,** without a converter, from 6
  to 12 V. On a low battery they are weaker, roughly in proportion to the voltage. **Their wires are
  thick,** so that the current of both stalled at once, 4.2 A each at 12 V, drops little on them.
- **Each has an electronic fuse,** [below](#when-a-servo-jams). Should they overload the charger all
  the same, the tower goes dark, and that tells well enough that it is jammed.

### When a servo jams

**Something catches in the mechanics, the servo is switched off before it breaks anything, and the
tower says so over UWB.** Before each servo sits an electronic fuse, TI TPS259461L
([sheet](https://www.ti.com/lit/ds/symlink/tps25946.pdf), SLVSGA8B): 2.7 to 23 V, 28 mΩ.

1. **It lets 2.2 A through for good,** set by 1.5 kΩ, by its tolerance 2.0 to 2.4 A. Under load the
   servo takes 1.4 A (a shop's figure), stalled 2.9 A from a battery nearly empty and 3.8 A from a
   full one (calculated).
2. **A start may take twice as much for a moment,** some 0.4 s, set by 470 nF. A short is cut off at
   once.
3. **What lasts longer is a fault:** its pin FLT tells the processor beside it, and that switches
   the servo off by the fuse's pin EN. It may do so sooner too, above what [a
   register](../REGISTERS.md#the-finding-and-the-turning) says. Should the processor stand, the fuse
   goes off by its own heat and stays off.
4. **The tower reports it by itself** as the [register](../REGISTERS.md) "servo fault": which of the
   two it is. The fault of the turning goes from the base to the head over RS-485, and from there
   out over UWB.
5. **It stops shooting, but it does not go off whole.** Both servos and the barrel are off and the
   tower is not armed; everything else runs on: the processors, the radars, UWB. It answers, its
   registers can be read and set, and it waits for what it is told.
6. **It is told from afar:** 0 written into that register switches the servos on again, and then it
   is armed anew. When it jams again, all of this repeats. The button does the same by switching the
   whole tower off and on.

- **What begins to rub is known before it jams.** The processor sees the current all the time, on
  the fuse's pin ILM, and the servo says how fast it turns. When it takes more or turns more slowly
  than it should, the tower still runs but reports it as the [register](../REGISTERS.md) "servo
  hard", so that somebody looks at the bearings in time. How much is too much, comes from a trial.
- **A servo that brakes** gives its current back to the battery: the fuse lets it through both ways.
- How long the starts last, and so the 470 nF, comes from a trial.

### The cover

**A cloth thrown over the tower must not stop it.** The radars are expected to see through a cloth,
but the mechanics would wind it up and jam. So the part that turns is one smooth cover, round on
top: the cloth slides off it and has nothing to catch on.

- **The barrel is in the middle** and tilts in a slot in front, on an axis held on both sides. On
  one side of it is the servo of the tilt.
- **The radar of the head looks forward through the cover,** under the slot. The head's board is
  behind it, for [the radar plugs into it](#how-the-radar-of-the-head-is-joined), and reaches up
  beside the barrel; there, away from the metal of the radar, is the UWB module.
- **The lidar has a small window on the side,** the beacon is on top.
- **At the bottom it widens into a collar** over the gap above the base, so that nothing gets wound
  up in it. It turns whole; only the base with its three radars stands.
- **It is of ABS, 1.5 mm thick,** pressed over a mould from a sheet, as the helmets of costumes are
  made. Before the radar the thickness decides: 1.5 mm send back 1 to 5 % of its signal, by the kind
  of the ABS, 2 mm a fifth of it (calculated by [`calc/tower.py`](../calc/tower.py) after TI's rule,
  [SWRA705](https://www.ti.com/lit/an/swra705/swra705.pdf), 2.3). The radar's antennas are 4.8 or
  7.3 mm behind it (2.4). No metal and no carbon is in it or in its paint. UWB goes through so thin
  a wall.
- **Not known:** how much of the light goes through a cloth over the slot; it is tried.

## The processors and the talk to the outside

**STM32H743VIT6 in the base and on the head:** Cortex-M7 at up to 480 MHz, 2 MB of flash in two
banks, 1 MB of RAM, four USARTs and four UARTs, six SPIs (ST, DS12110 Rev 7, its first pages). It is
the strongest for its money, some 10 USD, for the tower is the one thing of the game that may
still have to count more.

- **The base:** the three near radars, the servo of the turning, the slip ring, the USB; the guard
  of the cells over SMBus and the charger over I2C; the red LED and the light sensor.
- **The head:** the fine radar, the lidar, the servo of the tilt, the barrel, the slip ring, the UWB
  module, the beacon, the [target ring](#the-target-ring).
- **It runs at 200 MHz,** far under what it can. The head gets the tracked people from IWR6843ISK
  ready made; the base finds the people in the points of three IWRL6432WMOD, five looks a second
  each, and follows them. In a usual game that is 7 % of the base's processor and 4 % of the head's.
- **When there is more to count, the clock goes up,** to 480 MHz at the most. There 500 points in
  every look and twenty people, far more than ever come, take 38 % in the base; and if the head did
  by itself all the tracking that its radar does, 1000 points and twenty people 18 times a second,
  13 %. TI has that on a Cortex-R4F at 200 MHz inside the radar (TIDUE71, 2.3.3.1 and table 5;
  SWRS219F, 8.3.4).
- **Of the RAM the biggest of it asks 55 KB.** All this is calculated by
  [`calc/load.py`](../calc/load.py) on an emulated core, with the cycles of a slower one; nothing is
  measured.
- **The UWB module is on the head:** higher, seen from the anchors on the ceiling, not shaded by the
  base. It is for talk only, the results and the settings; the tower's place is not measured. It is
  Insight SiP ISP3080-UX: UWB and an nRF52833 in one module, which has a processor of its own and
  speaks with the head's processor by UART, with the PPS beside it. It is the module that
  everything in the game has, so the tower talks with it by the same program.
- **It signs in as everything does,** with a code of its own and its kind, both
  [registers](../REGISTERS.md).
- **It is set by the cable or by the ceiling,** [as everything
  is](../RADIO.md#two-ways-to-set-a-thing): the USB is in [the magnetic connector](#the-battery) on
  the base, where the cable does not turn. [The programs of all three
  processors](../PROGRAM.md#the-tower) come that way too.

### Their pins

**Everything fits: of the 82 pins the base takes 49 and the head 47.** Checked against ST's sheet
(DS12110 Rev 7, figure 5 and tables 9 to 14, LQFP100). What both have is on the same pins.

| pins | names | in the base |
|---|---|---|
| 41 to 44 | PE11 to PE14 | the first radar, SPI4: NSS, SCK, MISO, MOSI |
| 37 to 40 | PE7 to PE10 | the same: SPI_BUSY, the end of its look, WAKE_UP, reset |
| 51 to 54 | PB12 to PB15 | the second radar, SPI2, in the same order |
| 57 to 60 | PD10 to PD13 | the same: its four other wires |
| 28 to 31 | PA4 to PA7 | the third radar, SPI1, in the same order |
| 32 to 35 | PC4, PC5, PB0, PB1 | the same: its four other wires |
| 22 to 24 | PA0, PA1, PA2 | [the fuse before the ring](#the-slip-ring): the current, ADC1_INP16; EN, FLT |
| 90, 91 | PB4, PB5 | BQ25798: its interrupt, charging on |
| 95, 96 | PB8, PB9 | I2C4 as SMBus to BQ40Z50-R2 |
| 70, 71 | PA11, PA12 | USB, OTG_FS |

| pins | names | on the head |
|---|---|---|
| 55 to 57 | PD8, PD9, PD10 | the radar's first UART, USART3: TX, RX; its reset |
| 51 | PB12 | its second UART, UART5: RX |
| 24, 25 | PA2, PA3 | ISP3080-UX, USART2: TX, RX |
| 22, 23 | PA0, PA1 | its PPS, TIM2_CH1; its reset |
| 37 to 39 | PE7, PE8, PE9 | the lidar, UART7: RX, TX; EN of its regulator |
| 28 | PA4 | the barrel, if it shines: how strongly, DAC1_OUT1 |
| 30 | PA6 | the barrel, TIM3_CH1: the carrier with the bits, if it shines; the PPS to it, if it reads |
| 69 | PA10 | the barrel, if it reads: who it was and where, USART1 RX |
| 81 to 88 | PD0 to PD7 | the target ring, sensors 1 to 8 |
| 58 to 62 | PD11 to PD15 | sensors 9 to 13 |
| 40 to 42 | PE10 to PE12 | sensors 14 to 16 |
| 31 | PA7 | the target ring, if it shines: its code, TIM14_CH1; how strongly, by PA4, which the barrel does not need then |

| pins | names | in both |
|---|---|---|
| 63 to 65 | PC6, PC7, PC8 | the slip ring, USART6: TX, RX; the speed of THVD1424, its pin SLR |
| 97, 98 | PE0, PE1 | their servo, UART8: RX, TX, which meet on its one wire |
| 15, 16, 36 | PC0, PC1, PB2 | the servo's fuse: the current, ADC123_INP10; EN, FLT |
| 92, 93 | PB6, PB7 | I2C1: BQ25798 and LTR-329ALS-01 in the base, TMP1075 on the head |
| 67 | PA8 | the red LED in the base, the white one on the head |
| 12, 13 | PH0, PH1 | crystal |
| 72, 76, 89 | PA13, PA14, PB3 | SWD: data and clock, and SWO |

- **Three wires go from every fuse to the processor beside it.** EN straight, with 100 kΩ to the
  ground, so the fuse is off until the program runs. FLT, an open drain, with 10 kΩ to 3.3 V. The
  current through 10 kΩ that sit right at the fuse, for its pin ILM bears 50 pF at the most
  ([sheet](https://www.ti.com/lit/ds/symlink/tps25946.pdf), 8.3.4); an ampere is 0.1 V at the head's
  and 0.27 V at a servo's (calculated).
- **Every radar of the base has an SPI of its own,** for TI does not say that a silent one lets the
  shared wire go.
- **Each has a crystal,** the same as [the main unit](../suit/main-unit/README.md): between two
  pulses of the PPS the head counts by it. The light bears [a tenth of a
  bit](../PRINCIPLE.md#the-code-in-the-light), 10 µs, if the tower shines, and 48 µs if it reads.

## What the LED says

**One red LED on the base,** driven by the base's processor. A blink means the same as at the guns
and the explosives:

<!-- the codes: tools/parts.py -->

| LED | what it says |
|---|---|
| three blinks | it is on |
| then five quick ones | its cells run low |
| quick ones without end, three a second | its [head is switched off](#the-slip-ring) for a fault |
| two short weak ones every 5 seconds | it is armed: it shoots at whoever it has [in its sight](#when-it-shoots) |
| a second lit, a second dark | it charges |
| lit all the time | it is on the cable and full |
| dark | it is not armed and does not shoot, has been shot down, or is off |
| the tester's LEDs, after a short press of the button | the more of them are lit, the fuller the cells; then they go dark again |

<!-- the codes end -->

- **A tower that does not blink does not shoot,** unless the blink is turned off. How often it
  blinks when armed, and whether it is armed, are [registers](../REGISTERS.md).
- **The light sensor LTR-329ALS-01** turns the LED down in the dark. It is on the I2C of the
  charger.

## The beacon

**One white LED on top of the head blinks to all sides, so that the tower is found at night.** It is
an option: as delivered it is off, and [a register](../REGISTERS.md) turns it on, from afar over UWB
too, and says how often it blinks.

- **One pin of the head's processor and a resistor,** as at the red LED, no other part. It takes
  some 2 to 3 mA from the 3.3 V (calculated for 220 Ω and a LED of 2.6 to 2.8 V, usual for a white
  one, not read from its sheet). The pin gives 8 mA and keeps 2.9 V at the least (ST, DS12110 Rev 7,
  table 158).
- **A small milky cap over it** spreads the light to all sides; bare, the LED shines mostly upwards.
- **One short blink at a time,** at least a second apart, never a quick row, because of epilepsy.
- **It says only where the tower stands.** Whether it is armed, the red LED says.

## The battery

**Three LiFePO4 cells in series:** 9.6 V, some 10.8 V full and 8.4 V empty, 3.6 and 2.8 V a cell, so
the whole of it lies within the servos' 6 to 12 V and the charging is not held lower. The cells are
guarded by BQ40Z50-R2 and charged by BQ25798; both take one to four cells. The cells are [EVE
C40](../PARTS.md#cells) of 20 Ah. All of it is in the base, and all but the third cell is as in the
other things of the game.

- **The button** is the guard's own, its pin SHUTDN: held for a second it parts the cells from
  everything, held again it joins them. There is no other main switch.
- **The tester** is its pin DISP: after a short press five LEDs show how full the cells are, also
  when the tower is off.
- **It does not sleep, it goes off whole:** when it has heard no anchor for so many hours, [a
  register](../REGISTERS.md), the base's processor orders the guard to part the cells.
- **The magnetic connector,** Promax NF2347-05B, both charges and carries USB: supply, D+, ground,
  D−, supply, 12 V and 1 A at the most. NIV1161 guards the USB data against 12 V, SMF12A takes the
  spikes on the supply.
- **The charger wakes set to 12.6 V, too much for these cells**
  ([sheet](https://www.ti.com/lit/ds/symlink/bq25798.pdf), table 7-2). So a resistor holds the
  charging off by its pin CE, until the base's processor has turned the charger's watchdog off and
  written 10.8 V.
- **Two thermistors** 103AT-2 lie on the cells, one for the guard, one for the charger.
- **A fuse right at their connector,** as in [the other things](../POWER.md#the-cells), but larger
  than their 5 A: the cells give [up to 10.8 A](#the-battery) here. Which, is not chosen.
- **13 Ah are the most that come back overnight,** in some 12 hours from a Quick Charge charger of
  12 V; from 5 V it takes 28. So much the tower may take in a day, some 11 W on average for 10 hours
  of play (calculated by [`calc/tower.py`](../calc/tower.py)); the rest of its
  20 Ah is a reserve.
- **The three cells are screwed together** by two strips at their M6 threads, no welding; together
  they weigh 1.1 kg.
- **The connector of the cells is XT60,** 30 A, and beside it a JST XH of five contacts, as [in the
  other things](../POWER.md#the-cells), only larger: two cells of a gun do not go into the tower,
  nor its three into a gun.
- **Up to 10.8 A go from the cells,** from a full battery: 7.6 A into both servos stalled and 3.2
  into [the converters](#the-supplies); from one nearly empty 5.9 and 4.1. That is for a moment,
  until [the fuses](#when-a-servo-jams) switch them off; for good it is 8.9 A at the most. The cells
  give 60. What the barrel takes is not in it.
- **Four AON7544 part the cells,** in the other things two: one passes the charging, one the
  running, and here each is doubled. At 8.9 A with 50 °C in the case they have some 67 °C, at 10.8 A
  for good 76 °C, two alone 106 °C; they bear 150. For it they need 13 cm² of copper of 70 µm
  (calculated by [`calc/tower.py`](../calc/tower.py)).
- **The guard's limits have to be raised:** from the factory it cuts the cells off after 3 s at 8 A
  and after 6 s at 6 A, and joins them again only on the charger (OCD1 and OCD2 in its
  [manual](https://www.ti.com/lit/ug/sluubk0b/sluubk0b.pdf), 2.6 and 15.9). The base's processor
  writes higher ones, over 11 A, when the cells are first charged.

## The supplies

**Every radar and every processor has a converter of its own, always the same TPS62933 as in the
other things.** It takes 3.8 to 30 V, so it runs straight from the battery's voltage, and gives 3 A
([sheet](https://www.ti.com/lit/ds/symlink/tps62933.pdf)). It sits beside what it feeds.

| where | converter | feeds | at the most |
|---|---|---|---|
| base | three TPS62933, 3.3 V | a radar IWRL6432WMOD each | 1.09 A each |
| base | TPS62933, 3.3 V | the processor, the small chips, THVD1424 | some 0.65 A |
| head | TPS62933, 5 V | the radar IWR6843ISK | [some 2.5 A](#how-the-radar-of-the-head-is-joined) |
| head | TPS62933, 3.3 V | the processor and THVD1424 | some 0.65 A |
| head | TPS62933, 4.0 V, and two TPS7A2033, 3.3 V | ISP3080-UX and the lidar, a regulator each | some 0.3 A |
| head | none here, the battery's voltage | the barrel, which has converters of its own as [the head of a gun](../guns/README.md#the-head) | not known |
| head, only if the suit shines | TPS62933, 6 V | the strip of [the target ring](#the-target-ring) | some 0.6 A while it is lit |

- **One for all three radars would not do:** should their turns ever meet, they take 3.27 A
  together. With one each, the peak of one is not seen by the others, and when one fails, the rest
  see on.
- **They do not get hot:** the peaks are short, on average a radar takes some 0.06 W at 15 m and
  five frames a second (its sheet, 5.5).
- **The processor has it straight, without TPS7A2033 behind,** which gives only 0.3 A: at 200 MHz it
  takes 0.23 A at the worst, but at 480 MHz 0.44 A with the chip at 85 °C and 0.55 at 105 °C, all of
  it running (ST, DS12110 Rev 7, table 129).
- **The lidar is switched off by the pin EN of its regulator,** as the motor in the other things.

## The slip ring

**The tower turns on and on, so power and data go to the turning part through a slip ring** on the
axis: a capsule of 22 mm with 12 circuits of 2 A, such as Adafruit 1196 (up to 300 turns a minute)
or Senring SNM022A-12 ([the figures](../sheets/README.md)).

| circuits | what |
|---|---|
| 4 | battery + |
| 4 | ground |
| 4 | RS-485 in full duplex: one pair down, one up |

- **The servo of the turning stays in the fixed base** and drives the turning part; nothing of it
  goes through the ring.
- **The turning part has a board of its own,** with a processor and [its supplies](#the-supplies).
  It drives the servo of the tilt, reads the radar and drives the barrel on the spot, and sends down
  only a few bytes: where the player is. Fast signals of 3.3 V do not cross the sliding contacts,
  and the light's timing does not wait for the ring.
- **Across goes RS-485 in full duplex,** a plain UART on two differential pairs, one each way:
  it stands the noise of the contacts and never switches a direction. THVD1424 on each side,
  set to full duplex by its pin H/F; up to 20 Mbit/s, or 500 kbit/s with slow edges by its pin
  SLR (TI, SLLSFQ4A).
- **The supplies of the head are made on the head,** from the battery, as the ring adds noise.
- **The current:** from a full battery the servo of the tilt stalled takes 3.8 A and the converters
  of the head some 1.9, from one nearly empty 2.9 and 2.5, with the radar counted as 3 A
  (calculated, with a tenth lost in them). Together that is 5.7 A at the most, and four circuits
  give 8 A a pole; what the barrel takes is not known. Four wires of 28 AWG, 30 cm on each side of
  the ring, have some 0.032 Ω a pole: they lose 0.16 V at 5 A and 0.26 V at 8 A (calculated; the
  contacts not counted).
- **The head has an electronic fuse of its own in the base, before the ring,** the same TPS259461L
  as [the servos](#when-a-servo-jams): 6 A, by its tolerance 5.4 to 6.6, set by 549 Ω. A short on
  the head or in the ring then does not darken the base. The base's processor switches it on when it
  runs itself, and sees its current and its fault.
- **That is the most this fuse has; the processor guards lower.** It sees all the time how much goes
  through and switches off by itself above what its [register](../REGISTERS.md#the-power) says, 5.5
  A as delivered, which the fuse bears for good. The register can be changed while the tower runs,
  the resistor holds the top even when the program does not.
- **When the head has been switched off, the base tries again** after five seconds, three times at
  the most. A head that runs again says by itself over UWB that it was off, as the
  [register](../REGISTERS.md#the-finding-and-the-turning) "head fault", and the tower is not armed
  until somebody arms it anew. One that does not run stays off and [the red LED](#what-the-led-says)
  of the base says so, for UWB is on the head. The server sees it as well: [a tower speaks once a
  second](../RADIO.md#who-says-what), and this one has fallen silent.
- **It lets the voltage rise slowly,** 0.6 V in a millisecond, set by 3.3 nF (its
  [sheet](https://www.ti.com/lit/ds/symlink/tps25946.pdf), 6.7): through the ring go some 0.6 A for
  18 ms. Without it the capacitors on the head would take over 50 A at one blow through the contacts
  (calculated by [`calc/tower.py`](../calc/tower.py)).
- **On each side two connectors:** XT30 for the current, all four wires of a pole soldered into one
  of its contacts, 15 A; and a JST XH of four contacts for RS-485. The half with the hidden contacts
  is always on the side from which the current comes.

**Three filters keep the fast peaks where they are made:**

| where | what | what for |
|---|---|---|
| **on the head, right behind the ring** | a coil of 2.2 µH, 20 µF of ceramics and two polymer capacitors of 470 µF, 16 V | the blinks of the barrel and what the converters and the servo make stay on the head |
| **in the base, before the ring** | a coil of 2.2 µH, 20 µF | what the contacts make does not come to the cells |
| **in the base, before its converters** | a coil of 2.2 µH, 20 µF | the servo of the turning does not pull at the radars and the processor |

The two coils on the way to the head have to bear 7 A. **What lasts long, no filter holds:** a servo
that starts or jams and a look of the head's radar, some 25 ms, go through the ring as they are, and
for that it has its 8 A.

## The list

<!-- the list: tools/parts.py -->

| part | JLCPCB | pieces | what for |
|---|---|---|---|
| TI IWRL6432WMOD | not found there | 3 | [in the base, all round](#how-it-finds-a-player) |
| TI IWR6843ISK | – | 1 | on the head: tracks the player to 15 m |
| Samtec QTH-030-01-L-D-A | C2843756 | 1 | on the head's board: [IWR6843ISK plugs into it](#how-the-radar-of-the-head-is-joined) |
| YDLIDAR SDM18 | – | 1 | on the side of the head: [the map of the partitions](#the-map-of-the-partitions) |
| Feetech STS3250, 1 : 345 | – | 2 | [the turning and the tilt](#the-servos) |
| slip ring, capsule of 22 mm, 12 circuits of 2 A | – | 1 | [battery and RS-485](#the-slip-ring) into the turning part; such as Adafruit 1196 |
| Amass XT30U-F | C99102 | 2 | before the ring and behind it: the battery's current |
| Amass XT30U-M | C99101 | 2 | the other halves |
| JST XH, 4 contacts | C144395 | 2 | RS-485, before the ring and behind it, on the boards |
| JST XHP-4 | C144403, C140573 | 2 | the other halves, on the ring's wires |
| TPS259461L | C3662776 | 3 | the fuses of [the two servos](#when-a-servo-jams) and, before the ring, of [the head](#the-slip-ring) |
| 2.2 µH, 20 µF | – | 3 of each | [the filters](#the-slip-ring): before the ring, behind it and before the base's converters |
| polymer capacitor 470 µF, 16 V | not chosen | 2 | to the filter behind the ring |
| STM32H743VIT6 | C114409 | 2 | the base's processor and the head's |
| crystal 16 MHz | C13738 | 2 | their clocks, each with two capacitors of 10 pF |
| THVD1424 | C5359161 | 2 | RS-485 in full duplex, one each side of the ring |
| Insight SiP ISP3080-UX | C40602885 | 1 | on the head: UWB, the time, the results and the settings |
| JST GH, 8 contacts | C265111 | 3 | one a processor: [the first program](../PROGRAM.md#the-first-program), with 10 kΩ |
| the barrel | not chosen | 1 | [one path, the game's](#the-barrel): an infrared LED behind a lens, or the whole head of a gun that reads |
| sensors TSDP34156 | C511551 | 16 | [the target ring](#the-target-ring), two in each of its eight plates |
| the light of the target ring | not chosen | 0 or 1 | only if the suit shines: some 1.6 m of the [suit's strip](../suit/README.md#the-armour) and what feeds it |
| TMP1075DGKR | C2864807 | 0 or 1 | [the thermometer](../PRINCIPLE.md#the-thermometer), on the head beside the diode; optional |
| red LED KT-0603R | C2286 | 1 | on the base: [its state](#what-the-led-says) |
| white LED 2835, 5000 K | C210317 | 1 | on top of the head: [the beacon](#the-beacon), with a resistor |
| LTR-329ALS-01 | C284894 | 1 | on the base: the light round about, turns the red LED down in the dark |
| LiFePO4 cell EVE C40, 20 Ah | – | 3 | [the battery](#the-battery), in series |
| thermistor 103AT-2 | – | 2 | on the cells: for the guard, for the charger |
| Amass XT60-F | C98734 | 1 | on the cells: their current |
| Amass XT60-M | C98733 | 1 | on the wires soldered into the base's board |
| JST XHP-5 | C144404 | 1 | on the cells: their thin wires |
| JST XH, 5 contacts | C157991 | 1 | its other half, on the board |
| a larger fuse | not chosen | 1 | [the fuse of the cells](#the-battery), right at their connector |
| BQ40Z50-R2 | C2845123 | 1 | [guards the cells](../POWER.md#the-guard-and-the-button) |
| AON7544 | C315567 | 4 | part the cells from the rest |
| switch | any | 1 | the button: held for a second, on or off |
| green LED KT-0805G | C2297 | 5 | the tester: how full the cells are |
| BQ25798 | C2876593 | 1 | [the charger](../POWER.md#the-charger) |
| Promax NF2347-05B | – | 1 | the magnetic connector: charging and USB |
| NIV1161MTWTAG | C2902289 | 1 | guards the USB data against 12 V |
| SMF12A | C19077506 | 1 | takes the spikes on the connector's supply |
| TPS62933 | C3200405 | 3 | [3.3 V in the base](#the-supplies), one a radar |
| TPS62933 | C3200405 | 2 | 3.3 V for the processors, one each, with what is small and THVD1424 |
| TPS62933 | C3200405 | 1 | 5 V on the head, for IWR6843ISK |
| TPS62933 | C3200405 | 1 | 4.0 V on the head |
| TPS7A2033 | C2862740 | 2 | 3.3 V from the 4.0 V: ISP3080-UX and the lidar, one each |

**Not here:** a trigger, a safety, Hall sensors, the beeper, the motor of the recoil, a camera.

<!-- the list ends -->

Coils, capacitors and the small resistors come with the schematic.

**The price** of this list is some 13 000 CZK, without the barrel, the boards and their fitting
([`calc/price.py`](../calc/price.py)).

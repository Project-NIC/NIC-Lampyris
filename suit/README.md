<div align="center">

# The suit

**One main unit with the cells on a belt, and seven parts of the body, each with a board of its
own.**

↑ [Lampyris](../README.md)

</div>

---

<p align="center"><img src="../pictures/suit.jpg" width="600" alt="The suit from the front and from behind"/></p>

*A working picture of the suit as it is designed: its infrared light is drawn in violet, to the eye
it is dark.*

![The suit in blocks](blocks.svg)

![The power of the suit](power.svg)

| part | what is in it | what it does |
|---|---|---|
| [main unit](main-unit/README.md), between the shoulder blades | the processor, the charger, the supplies, the connectors of all the links | nothing runs without it |
| [belt](belt/README.md) | the cells, their guard, the button | feeds the suit, switches it on and off |
| [head](helmet/README.md) | the board of a part, a motor, a small board with UWB and the light sensor | keeps the time, speaks for the suit |
| [chest](chest/README.md) | the board of a part | sees or shines |
| [back](back/README.md) | the board of a part; a motor is not decided | sees or shines |
| [arm](arm/README.md), left and right | the board of a part with the short-range radio, a motor | sees or shines, holds the gun, tells the explosives whose hand is by them |
| [leg](leg/README.md), left and right | the board of a part, a motor | sees or shines |

**It is [modular](../README.md#what-to-build-of-it):** only the chest and the back, as the laser
games of today have it, or the whole man. What is not wanted, is not plugged in.

**All the suits have one circuit,** however many parts are built: each part is one link, and what is
not there, leaves its connector of the main unit empty.

## The armour

**44 plates, the same whoever shines.** Light goes both ways in them: LEDs on the edges make the
plate glow, and the sensors in it see what falls on it.

![A plate cut across](armour/plate.svg)

| part of the body | plates | where | sensors | in a plate |
|---|---|---|---|---|
| each arm | 7 | three round the upper arm, three round the forearm, one on the glove | 27 | three along each round the arm, at most nine on the glove |
| each leg | 7 | three round the thigh, three round the shin, one on the boot | 27 | the same, at most nine on the boot |
| chest and belly | 8 | the chest, two on the belly, two on either side, one below the belt | 18 | six; two each; one each; four |
| back | 4 | the back, two on the ribs, the loins | 18 | six; four each; four |
| head and neck | 4 | three on the helmet, the neck guard | 18 | four each; six |

![Where the 162 sensors are](armour/sensors.png)

- **A plate is one piece of plastic,** clear acrylic of 5 mm, matt on both sides, bent hot to the
  body. Some 9 × 22 cm on a forearm; all of them weigh some 6 kg. It is 5 mm and not 3 for strength:
  bent, it bears nearly three times as much, and 2.5 mm are left over a sensor in place of 0.5.
- **Its back and its edges are painted white,** which sends the light back into the plate. Only the
  two edges with LEDs stay clear, if the suit shines.
- **On its face is a black or a camouflage paint that passes infrared.**
- **The sensors, TSDP34156, go by the suit and not by the plate:** nine on every piece of an arm and
  of a leg, 18 on the chest with the belly, on the back and on the head with the neck, 162 together,
  spread evenly over the plates of the piece. On the glove and on the boot nine are the most: when
  the glove has a wrist or the boot is higher, some of them go to the wrist and to the knee, and the
  limb keeps its 27. **A part is made for these and bears 32 at the most:** a larger suit gets some
  more, where its plates are larger. Each sits in a pocket drilled from below and its case stays
  under the plate, some 4 mm.
- **If the suit shines,** a strip with infrared LEDs of 940 nm is on the two straight edges of the
  plate too, some 15 m on a suit of a middling size, more on a larger one. Its supply holds 6 V, so
  it shines the same from full cells to nearly empty ones. The sensors then see the blasts.

  **Any of these strips will do,** on the same edges and the same board; who builds it, chooses:

  | | bought, 120 LEDs a metre | bought, 240 LEDs a metre | made to measure |
  |---|---|---|---|
  | what it is | [8 mm wide](https://www.superlightingled.com/850nm-security-near-infrared-flood-light-strip-600led-2835-ir-tape-p-7088.html), for 12 V, cut by 25 mm, 330 Ω at every three LEDs | [8 mm wide](https://www.superlightingled.com/high-ir-emittance-smd2835-940nm-ir-led-strip-light-p-7253.html), for 12 V, cut by 12.5 mm, 470 Ω at every three LEDs | 5 mm wide, single LEDs by some 2 cm, for the voltage that we have, 20 Ω at every three |
  | for it | the cheapest, takes the least, and every LED shines more: 6.7 mA | more light in all, and it fits short edges better | as wide as the edge, and little is lost in the resistors |
  | against it | weak at 20 m, if the gun has the lens of 34.5 mm | dearer, and every LED gets less: 4.8 mA | has to be drawn and made |
  | the suit while it blinks | some 4 A | some 6 A | some 7.5 A |
  | an arm or a leg | 0.7 A | 1.1 A | 1.4 A |
  | of 100 shots right, by [the lenses of the gun](../guns/README.md#which-lenses) | 78 to 92 | 88 to 92 | 90 to 92 |
  | for one suit | some 2 100 CZK | some 3 500 CZK | some 4 500 CZK for the first one |

  The resistors are read on the shop's photos; that of the first is of its 850 nm kind, the 940 nm
  one is chosen on the same page. A bought strip of 5 or 6 mm would fit the edge better.
- **One small connector a plate,** on the trunk one for a strip of plates: a contact for each of its
  sensors, 3.3 V, the ground and two for the LEDs, which stay empty if the gun shines; seven on an
  arm, 13 on the glove. Every sensor has a wire of its own: two on one wire could fill the dark
  between the two flashes of a code, six periods, for one gives them out [up to five periods
  later](../sheets/README.md) than another. A broken plate is changed.
- **The trunk is of [strips on hook and loop](armour/strip.svg)** on an elastic overall, three
  plates in one that goes round the belly; **[a limb](armour/plates.svg) has three plates round it**
  on hinges, and a cup on straps over the elbow and the knee.

**What it does,** of 100 shots of a rifle at 1 to 20 m, one sensor in twenty dead:

| | the right part | another | nothing | 15 to 35 cm beside counts |
|---|---|---|---|---|
| the gun shines, one code | 82 | 16 | 2 | 2 |
| the suit shines, a strip of 120 LEDs a metre | 78 | 4 | 18 | 0 |
| the suit shines, one of 240 | 88 | 6 | 6 | 0 |
| the suit shines, one made to measure | 90 | 7 | 3 | 0 |

The gun has the lenses of 34.5 and 16.5 mm; [others](../guns/README.md#which-lenses) find more.
Calculated by [`calc/pane.py`](../calc/pane.py), [`calc/plate.py`](../calc/plate.py) and
[`calc/shine.py`](../calc/shine.py) with a black that passes 90 %. What is open
in it, [an offcut tells](#how-a-plate-is-made).

### How a plate is made

| | what | why this one |
|---|---|---|
| the sheet | Plexiglas Satinice DC, cast, clear, 5 mm | [matt on both sides](https://www.zenit.cz/public/media/Plasty/Zenit_Cenik_Plasty_Plexiglas_Satinice_CZ.pdf) as it is bought; its maker says that it [stays matt when formed hot](https://cdn.shopify.com/s/files/1/0325/6857/3996/files/3773_Satinice_Tech_Data.pdf). Rough, the back should hold its paint better than smooth; under the white it makes no difference to the light |
| the white | Molotow One4All acrylic spray, signal white | mostly water, covers well, holds on glass, plastic and styrofoam by [a shop](https://modulor.de/en/molotow-one4all-acrylic-spray.html); a strong solvent would crack the acrylic |
| the black | Magic Black, matt, a spray | black to the eye, passes 700 to 1400 nm by [its seller](https://www.ebay.com/itm/176690783097); an ordinary black has carbon black in it, which [stops infrared](../OTHERS.md#black-and-camouflage) |

1. The sheet is cut and bent hot to the body, either side out.
2. The pockets are drilled from below, 5.1 mm wide, 2.5 mm deep at the tip of 118°, slowly and with
   a drill for acrylic. They stay matt as the drill leaves them.
3. It is annealed, warmed and cooled slowly: bending and drilling leave stress in it, which has to
   go [before it is
   painted](https://www.zenit.cz/public/media/Plasty/Zenit_Montaz_Plasty_Plexiglas_Upravy_Povrchu.pdf)
   (1.2), or it can crack under the paint.
4. It is washed in warm water with a little dishwashing liquid and dried with a cloth without lint.
5. The pockets are plugged; if the suit shines, the two edges that get LEDs are taped over.
6. The back and all the other edges are sprayed white, in thin coats, until a lamp no longer shines
   through.
7. The face is sprayed black, only so much that it covers: every coat more takes light.
8. The plugs come out and the sensors go in from below.

**First on an offcut, bent and annealed:** whether the black cracks the acrylic, for its solvent is
not known; whether it passes infrared, which the remote control of a television behind it tells,
seen by the camera of a phone; whether both paints hold when scratched and struck. Then one whole
plate with its sensors on a table.

### Pressed, for a series

**The plates may be pressed of layers in place of being sprayed.** The suit, the sensors and the
places of their pockets stay the same. The first suits are of bought sheets and sprays, for they
want no mould; every kind of plate wants one of its own, and there are fifteen.

| from outside | what | why |
|---|---|---|
| 1 | a black film of polycarbonate that passes infrared, [Makrofol ST](https://solutions.covestro.com/-/media/covestro/solution-center/story/brochures/makrofol_st_automotive_flyer_en_digital.pdf) | in place of the black spray; its maker gives it for film insert moulding, laid into the mould with the plastic injected behind it |
| 2 | a thin layer of acrylic | it bends the light less than polycarbonate, so what runs along the plate turns back before it comes to the black |
| 3 | polycarbonate, some 5 mm | the plate itself; it does not break as acrylic does |
| 4 | white, a film or a second plastic | sends the light back and scatters it to the sensors |

**Two ways to make it:**

- **Sheets pressed hot,** for a few pieces: laid on each other, warmed, pressed together and bent by
  the mould at once. The pockets are drilled afterwards from below, through the white; it is missing
  only over the sensor then.
- **Injected into a mould,** for hundreds of suits: the shape, the matt face and the pockets come at
  once, the films are laid in before. **The pockets have to come out matt:** with polished ones 79
  shots of 100 find the right part in place of 86 ([`calc/pane.py`](../calc/pane.py)).

**What the layers do,** four flashes, by [`calc/pressed.py`](../calc/pressed.py):

| the plate | the right part | another | 15 to 35 cm beside counts |
|---|---|---|---|
| acrylic, the black and the white right on it, as sprayed | 87 | 13 | 10 |
| **polycarbonate, acrylic under the black, the white right on it** | 89 | 11 | 5 |
| polycarbonate with acrylic on both sides, white | 88 | 12 | 8 |
| the same with nothing white behind | 54 | 46 | 82 |
| acrylic, a mirror of many layers in place of the white | 86 | 14 | 30 |

- **The white stays, whatever the layers.** A layer turns back only the light that runs along the
  plate; a shot comes straight at it and would go through. The white catches it and scatters it
  aside, which no mirror does.
- **Polycarbonate and acrylic hold together strongly,** by [a
  patent](https://patents.google.com/patent/US12571940) where a film of the two is bent hot, laid
  into a mould and has plastic injected on it. By it they bend the light 1.59 and 1.49, as reckoned
  here.
- **Open:** which film is the white one, and the kinds of the two plastics.

### The board of a part

**All the seven parts have the same board.** What is fitted on it and what its program does, hangs
on who shines, and that is not decided.

| if the gun shines, the part sees | if the suit shines, the part shines |
|---|---|
| ![A part of the body that sees](part-sees.svg) | ![A part of the body that shines](part-shines.svg) |

| part | its sensors, 32 at the most | its strip, if the suit shines, on a middling size | its [bit in the frame](../PRINCIPLE.md#the-code-in-the-light) | the radio on it |
|---|---|---|---|---|
| the head with the neck | 18 | 1.6 m | 3 | ISP3080-UX, UWB |
| the chest with the belly | 18 | 1.4 m | 4 | – |
| the back | 18 | 1 m | 5 | – |
| the left arm | 27 | 2.8 m | 6 | E73, to the gun |
| the right arm | 27 | 2.8 m | 7 | E73, to the gun |
| the left leg | 27 | 2.8 m | 8 | – |
| the right leg | 27 | 2.8 m | 9 | – |

- **Which part it is, tells it [the main unit](main-unit/README.md#the-links),** by the connector,
  for all the seven boards are alike.
- **The program is another one each way.** If the gun shines, it looks at all the sensors all the
  time, finds the codes and tells the main unit whose window it was. If the suit shines, it counts
  the pulses of the PPS and lights three bits of the frame, the start, its own and the stop; in the
  sensors it looks only for the blasts.
- **At the input of every board is a filter,** a coil of 2.2 µH and 20 µF of ceramics, so that its
  converters do not disturb the cable and the others. **On a board that shines two polymer
  capacitors of 470 µF and 10 V belong to it:** an arm or a leg takes up to 1.7 A for a blink, they
  give it, and by the cable goes 0.3 A at the most. The coil with the ceramics alone would let all
  of it through (calculated by [`calc/feed.py`](../calc/feed.py)).
- **If the gun shines,** the converter, the driver and the transistor of the LEDs are not fitted,
  and the two polymer capacitors neither.

### The pins of the processor on a part

**Everything fits: an arm, which has the most on it, takes 40 of the 49 pins of STM32H523RET6, with
32 sensors 45.** Every pin and its function are checked against ST's sheet (DS14540 Rev 3, table 13,
LQFP64). The same board is on every part; what a part has not, stays free.

| pins | names | what |
|---|---|---|
| 8 to 11, 24, 25, 37 to 40, 51 to 53, 2 to 4 | PC0 to PC15 | sensors 1 to 16: port C whole |
| 26 to 28, 56 to 59, 61, 29, 33, 36 | PB0 to PB2, PB4 to PB8, PB10, PB12, PB15 | sensors 17 to 27 |
| 15, 22, 23, 44, 45 | PA1, PA6, PA7, PA11, PA12 | sensors 28 to 32, on a larger suit |
| 42, 43 | PA9, PA10 | the main unit, USART1: TX, RX |
| 16, 17 | PA2, PA3 | the radio of the part, USART2: TX, RX; on an arm and on the head |
| 14 | PA0 | the PPS, TIM2_CH1 |
| 21 | PA5 | the motor: EN of its regulator |
| 41 | PA8 | if the suit shines: the code, TIM1_CH1 |
| 20 | PA4 | if the suit shines: how strongly, DAC1_OUT1 |
| 5, 6 | PH0, PH1 | the crystal, 16 MHz |
| 46, 49, 55 | PA13, PA14, PB3 | SWDIO, SWCLK, SWO, [the first program](../PROGRAM.md#the-first-program) |
| 34, 35, 50, 54 | PB13, PB14, PA15, PD2 | free |

- **27 sensors are on two ports,** so two looks take them all; with more of them a third port is
  looked at too. In which order they hang there, does not matter, the program puts them straight. 32
  take 3 to 27 % of the processor and 34 KB ([`calc/wires.py`](../calc/wires.py)).
- **The processor's own pull-ups are on at all of them,** so a plate that is not plugged in, or a
  torn wire, gives 1, that is the dark, and the suit takes no notice of it. So it is with the
  sensors of the [tower's ring](../tower/README.md#the-target-ring) too.
- **PB13 and PB14 stay free of them:** they are the chip's USB-C pins. PB9 and PB11 are not on this
  package.
- **PC13 to PC15** are weak as outputs (its note 2), as inputs they do. So there is no crystal of 32
  kHz, nobody needs it.
- **PB4** is a pin of JTAG from the start, with a pull-up; the program takes it over, as SWD does
  without it.

## The cables

All of the same patch cable: category 5e, four twisted pairs,
**stranded, AWG 26,** insulation of at most 1.00 mm. At a box it is pressed into a **Molex Picoflex
PF-50,** 8 contacts, 90327-0308 on the cable and 90814-0808 on the board: 1.2 A a contact, 30
matings, so it is opened only for a repair. The connectors are inside the boxes and every cable is
tied fast beside its own.

| cable | how many | pair 1 | pair 2 | pair 3 | pair 4 |
|---|---|---|---|---|---|
| the link of a part of the body | 7 at the most | the battery's voltage and ground | data to it and ground | data from it and ground | the two wires of [the PPS](main-unit/README.md#the-links): from the head, to all the others |
| belt | 1 | [its own wires](belt/README.md#the-cable-up) | | | |

- **The seven links are the same,** and one put into another's connector burns nothing.
- **One pair for the supply is plenty:** the head takes some 0.4 A at the most, with the cells
  nearly empty, and over 1.5 m there and back the cable loses 0.2 V (calculated); the converters in
  the parts run from 3.8 V up.
- **From piece to piece of a part** the sensors of the pieces beside it come to its board by a cable
  of their own, from the upper arm and the glove to the forearm for example; of 17 wires for up to
  nine sensors, as proposed, of a few more on a larger suit. Neither that cable nor its connector is
  chosen.
- **Every cable but the belt's has [a fuse of its own](main-unit/README.md#the-fuses)** in the main
  unit.
- **The belt has its supply by two pairs,** so one broken wire stops nothing.
- **The belt's cable has 10 contacts,** 90327-0310 and 90814-0810, two of them free: its pairs
  carry other things, so it must not fit into the others.

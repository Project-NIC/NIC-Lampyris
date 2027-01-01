<div align="center">

# The power

**One circuit in the suit, the guns, the explosives, the hand transmitter and the flag; the tower
has the same with a third cell.**

↑ [Lampyris](README.md)

</div>

---

The same guard, charger, connector, button and converters, with the same program for them. In the
picture of every gun, explosive, hand transmitter and flag they are grey; yellow is what that one
thing has beside them. [The tower](tower/README.md#the-battery) has the same guard, charger,
connector and button, and more converters of the same kind. The [pistol's](guns/pistol/README.md):

![The pistol, the whole circuit](guns/pistol/blocks.svg)

The anchors and the server have no cells, they are fed [by cable](arena/README.md).

| | suit | gun, explosive, hand transmitter, flag | tower |
|---|---|---|---|
| [LiFePO4 cells](PARTS.md#cells) in series | two 26700, 5 Ah | two 18650, 2 Ah | three [EVE C40](tower/README.md#the-battery), 20 Ah |
| the cells and their guard | on the [belt](suit/belt/README.md) | on the device's one board | in the base |
| the charger and the magnetic connector | in the [main unit](suit/main-unit/README.md) | on the device's one board | in the base |
| the processor that sets them | STM32H563 | ISP3080-UX | STM32H743 in the base |

Two cells are empty at 5.6 V and full at 7.2 V, the tower's three at 8.4 and 10.8 V. What
follows is written for two.

## The parts of the circuit

One set in every device; in the suit it is split between the belt and the main unit.

| part | what for | in the suit |
|---|---|---|
| LiFePO4 cell, thermistor 103AT-2 | [the cells](#the-cells) | belt |
| Amass XT30, JST XH | [their connectors](#the-cells) | belt |
| Littelfuse 0451005.MRL | [their fuse](#the-cells) | belt |
| BQ40Z50-R2 | [the guard](#the-guard-and-the-button) | belt |
| AON7544 | its transistors | belt |
| button, the tester's LEDs | on and off, how full | belt |
| BQ25798 | [the charger](#the-charger) | main unit |
| Promax NF2347-05B | [the magnetic connector](#the-magnetic-connector) | main unit |
| NIV1161 | the guard of its data | main unit |
| SMF12A | takes the spikes on its supply | main unit |
| TPS62933, TPS7A2033 | [4.0 and 3.3 V](#the-converters) | main unit |
| TPS70950 | [5.0 V](#the-converters) | none |

How many pieces, is in the list of every thing. Coils, capacitors and resistors come with the
schematic.

## The cells

- **They are round,** not flat ones, which swell more easily. They sit in foam, not in a spring
  holder, which lets go in a fall.
- **They have the connectors of model makers:** XT30 for the current, 15 A, and beside it a JST XH
  of four contacts for the thin wires: one from the middle of the cells, one for each thermistor and
  one for the thermistors' ground. The tower has the larger [XT60](tower/README.md#the-battery) and
  five thin wires.
- **Neither goes in the wrong way round, nor into the suit's cables, nor to the tower's cells,** so
  nothing burns by a mistake. The half with the hidden contacts is on the cells, for they are always
  live.
- **Everything else is soldered:** from the board hang the thick wires with the other half of XT30;
  that of JST XH sits on the board. The system is one for all, only the thickness of the wires and
  the size of the connector differ.
- **XT30 goes in first and comes out last,** so that the guard has its ground before the thin wires.
- **Right at their connector on the board is a fuse of 5 A,** Littelfuse 0451005.MRL, before the
  guard. A short behind the guard's transistors the guard switches off; one before them, or when a
  transistor has burnt through, only the fuse stops. It breaks 300 A at 32 V
  ([sheet](https://jlcpcb.com/partdetail/C48467)). The tower has [a larger
  one](tower/README.md#the-battery).
- **Two thermistors** 103AT, 10 kΩ, lie on them, one for the guard, one for the charger. So each of
  the two minds the warmth by itself.
- **[Which cells](PARTS.md#cells), is chosen by the current.** An explosive takes 2.4 A at the
  worst, 2.2 of it the [blast](explosives/README.md#whom-it-hits), for the [white
  flash](explosives/README.md#the-white-flash) of 1.6 A comes only after it, and an 18650 gives 6.
  The suit takes some 1.3 A, should it shine 7.5 A more at the most while it blinks. That comes from
  the capacitors on the boards of its parts and leaves some 1.0 A more on the cells, so the fuse of
  5 A bears it; a 26700 gives 15 (calculated by [`calc/cells.py`](calc/cells.py)).
- **Two cells are one block, joined by welded strips** in a shop with batteries; nobody solders on a
  cell, for the heat spoils it. The tower's have threads and are screwed together.

## The guard and the button

**BQ40Z50-R2 with two AON7544,** [in the tower four](tower/README.md#the-battery), watches each
cell's voltage, the current, a short and the temperature, balances the cells and knows how full they
are.

- **The button** is the guard's own, its pin SHUTDN. Held for about a second it parts the cells from
  everything, held again it joins them. Only the guard reads it, never the processor.
- **It is hidden in a hollow, under rubber,** so that nobody presses it in passing. On a thing that
  lies or hangs the hollow is on the side that it lies or hangs on.
- **The tester** is its pin DISP: after a short press the guard shows on five LEDs how full the
  cells are, also when the thing is off, and goes dark again. Whether one button does both is
  tried; if not, there are two. The [guns](guns/README.md) have none: their one LED tells it.
- **An armed grenade, charge or mine cannot be switched off.** The guard does not know who holds the
  button, so on arming the processor forbids it the button (EMSHUT_EN in the guard's
  [DA Configuration](https://www.ti.com/lit/ug/sluubk0b/sluubk0b.pdf), SLUUBK0B) and allows it again
  after the blast, when the pin has [made it safe](explosives/README.md#who-makes-it-safe), and
  whenever it starts. The guard's flash takes 20 000 such
  writes ([sheet](https://www.ti.com/lit/ds/symlink/bq40z50-r2.pdf), 7.30).
- **Off, the guard takes some 52 µA:** by that alone a gun lies over four years, a suit ten; what
  the cells lose by themselves comes on top. When they run low it puts itself to 1.6 µA, and then
  only a charger wakes it.
- **Its settings** are in its own flash; the processor writes them when it is first charged: two
  cells, the limits, the button. Four of them by the
  [manual](https://www.ti.com/lit/ug/sluubk0b/sluubk0b.pdf), or it does not do what is written here:
  - NR and EMSHUT_EN on. Only then is its pin SHUTDN a button (5.6.1); from the factory both are off
    and the pin tells it whether the cells are in a device (15.2.1.15).
  - Power Off, Timeout: 0. From the factory it joins the cells again by itself after 30 minutes
    (15.5.5).
  - Sleep, Voltage Time: 1 s. It says how often the button of a thing that is off is looked at;
    from the factory it is 5 s (15.5.3.3).
  - IN_SYSTEM_SLEEP on, so that it sleeps with the processor and does not wait for the SMBus to go
    low (5.3.2).

## Asleep and awake

| | when nobody plays with it | what brings it back |
|---|---|---|
| [gun](guns/README.md) | sleeps, when no wrist has been by it for so many minutes, [a register](REGISTERS.md) | the trigger |
| [grenade, mine, charge](explosives/README.md) | sleeps, when it has its [number](RADIO.md#signing-in), until it is armed | the pin |
| [hand transmitter](explosives/transmitter/README.md) | sleeps, when nobody has pressed it for so many minutes, a register | the firing button, which [sets off](explosives/transmitter/README.md) by the same press |
| [suit](suit/README.md), [flag](flag/README.md), [tower](tower/README.md) | does not sleep, [goes off whole](#how-long-until-it-switches-itself-off) | its button, a suit's is on the belt, held for a second |

- **Whatever wakes a thing is a switch that it has anyway,** wired straight to the processor. Any
  pin of the nRF52833 can wake it.
- **A thing that is off is not woken by its pin or its trigger:** they have no current either, only
  its button or the cable brings it back. So an explosive sleeps through the day, ready at once.
- **The suit, the flag and the tower do not sleep,** they go off whole. In the tower the base's
  processor does it, in the suit the main unit. It first tells all the parts of the body that it
  ends, then it orders the guard over SMBus to part the cells (0x270C and within 4 s 0x043D, 5.6.2).
  After a set delay, from the factory 15 s (15.5.6), the guard opens the transistors and the whole
  suit has no current, the main unit with it. Only the guard stays on the cells and looks at the
  button. So the suit needs no second button and no more wires from the belt, whose cable is full.
- **A tower whose servo has jammed** [does not go off](tower/README.md#when-a-servo-jams): only its
  servos and its barrel are off, the rest runs on and waits for an order.
- **A gun lies asleep some eight months** on its 2 Ah if it shines, for the driver of its LED takes
  0.2 mA all the time, and a year and a half if it reads (calculated by
  [`calc/asleep.py`](calc/asleep.py), without what the cells lose by themselves). The button is for
  putting it away for longer.
- **An explosive some four months,** if AL8843 of the [white
  flash](explosives/README.md#the-white-flash) takes its 350 µA all the time. Its sheet does not say
  what it takes with its pin CTRL at ground, so it is measured first. The hand transmitter has
  neither a flash nor a driver and lies two years.
- **On the cable** everything wakes, on or off: the charger feeds the processor even when the cells
  are parted, and the processor joins them itself (0x23A7, 5.6.3). A thing that sleeps is woken by
  the [5.0 V](#the-converters), which come with the cable.

### How long until it switches itself off

**One [register](RADIO.md#one-message-for-everything) in everything with cells, in hours.** Then the
processor orders the guard to part the cells, as in the suit. The arena sets it as it likes: at 0 a
gun or an explosive goes off at once instead of falling asleep, and it can be set to never. **What
the ceiling has not taken in** has another register, in minutes.

| | counted from | as delivered |
|---|---|---|
| grenade, mine, charge, hand transmitter with a number | when it fell asleep | 12 hours |
| the same and the flag without one | when it was switched on | 5 minutes |
| flag | when it last heard an anchor | 12 hours |
| gun | when it fell asleep | never |
| suit, tower | when it last heard an anchor | not decided |

- **An explosive forgotten in a box does not run down:** 12 hours asleep take some 0.4 % of its
  cells, off it lies over four years ([`calc/asleep.py`](calc/asleep.py)).
- **Before a game it is switched on by its button** and [signs
  in](explosives/README.md#how-it-is-armed). When somebody forgets and pulls the pin, the red
  LED does not blink: it is not armed.
- **Everything charges, on or off:** the cable wakes it and the processor joins its cells. The time
  does not run on the cable, or it would part them in the middle of charging.
- **An armed explosive never switches itself off,** whatever the register says, and does not sleep.
  Otherwise a mine that lies in wait could die in the middle of a game.

## Put away, and taking the cells out

**Switched off by the button, a thing may lie as it is, over the winter too.** Nothing behind the
guard takes anything, the chip of the white flash neither: the guard parts the cells from all of it.
Only the guard itself stays on them, with [its 52 µA](#the-guard-and-the-button), and that takes a
tenth of a gun's cells in half a year and less of the suit's.

**The cells come out by themselves, without taking the thing apart.** Every case has a lid over them
and nothing else is under it: the lid is opened, both of [their connectors](#the-cells) are pulled
out and the whole block is in the hand. So it is done

- when the cells are old or bad and new ones go in;
- when something is repaired or mended in the thing;
- when it is put away for more than a year.

**What to mind:**

- **XT30 bears 100 matings** by its [manual](PARTS.md#connectors-cable-the-rest), far more than that
  needs; it is not for pulling after every game.
- **Put back, the guard may want a charger to wake up,** [it is tried](#to-be-tried). Then the thing
  goes on the cable for a moment.

## The charger

**BQ25798** takes 3.6 to 24 V in and feeds everything from its output SYS.

- It asks a Quick Charge charger for 12 V, or for 9, when the processor lets it, and takes 5 V from
  any other. Its ILIM_HIZ pin holds the input to the connector's 1 A.
- **A suit is full** in some 3 hours from 12 V, 4 from 9 V, 7 from 5 V. A gun or an explosive takes
  1 A at the most, half of what its cells hold in an hour, and is full in 2 to 3 hours
  ([`calc/cells.py`](calc/cells.py)).
- **It wakes set to 8.4 V and 1 A, too much for our cells,** and goes back to it when its watchdog
  hears nothing from the processor for 40 s
  ([sheet](https://www.ti.com/lit/ds/symlink/bq25798.pdf), 7.3.2 and 7.4). So:
  1. a resistor holds charging off by the pin CE from the moment it wakes;
  2. the processor turns the watchdog off, writes 7.2 V and the current, reads them back, and only
     then lets it charge. From then on it keeps them as long as it has the cells or the cable, and
     ends at 7.2 V by itself even if the processor stops;
  3. BQ40Z50-R2 cuts the cells off, should both fail.
- **Its thermistor** stops charging under 0 °C and over 60 °C, whatever the program does. Without
  one it would not charge at all.
- **The cells want it narrower:** by [their sheets](PARTS.md#cells) they are charged up to 45 °C
  only, and under 10 °C slowly. Under 10 °C the charger goes down to a fifth of the current by
  itself; that it stops over 45 °C, the program sets (its sheet, 7.5.1.20 and 7.5.1.21: JEITA_ISETH
  at 0).
- Charged in the warm and dry only.

## The magnetic connector

Promax NF2347-05B on the thing, NC2347-05B on the cable, whose other end is an ordinary USB plug for
a phone's charger or a computer. Five contacts: supply, D+, ground, D−, supply; 12 V and 1 A at
most. One cable charges and carries the [program](PROGRAM.md).

It is on the lower edge of the main unit, so that a suit is charged on its hanger, and sunk in
everything else. In a car it hangs on a Quick
Charge charger in the lighter's socket.

**The guard against 12 V on the data** is onsemi NIV1161, a transistor in series with D+ and with D−
and a clamp against static. The connector's side bears up to 16 V; the other side gets no more than
its gate less some 1 V. **The charger's D+ and D− are on that other side too,** beside the
processor's: they bear 6 V only (its sheet, 6.1).

- In the main unit the gate has 4.9 V, by 47 and 100 kΩ from SYS. USB is there only with the cable
  on, and then the charger holds SYS at 7.1 to 7.5 V (its sheet, 6.5), however empty the cells are.
- In the tower the gate has 4.5 to 5.6 V, by 100 and 100 kΩ from SYS: with three cells the charger
  holds that at 9.0 to 11.2 V.
- The data pins of the ISP3080-UX bear 3.6 V only, so there the gate has 4.5 V, by 10 and 91 kΩ from
  the 5.0 V, and USB still passes. The transistor's threshold runs from 0.1 to 1.5 V, so the first
  pieces are measured.
- SMF12A from the supply to ground takes the spikes.
- The processor lets BQ25798 look at D+ and D− again once the gate has its voltage.

## The converters

All of them from the charger's SYS. The tower has the same two parts, [more of
them](tower/README.md#the-supplies).

| supply | made by | feeds |
|---|---|---|
| 5.0 V | TPS70950 | the USB of the ISP3080-UX and the gate of its NIV1161, only with the cable on; in the suit there is none |
| 4.0 V | TPS62933 | the regulators of 3.3 V; every part of the body has its own |
| 3.3 V | TPS7A2033 from the 4.0 V | the processor and the small chips |
| 3.3 V for the motor | another TPS7A2033 from the 4.0 V | [the motor](#the-motor): in the guns, the explosives, the hand transmitter, the flag and on the parts of the body |

The white flash of the [explosives](explosives/README.md#the-white-flash) runs from SYS too, its
AL8843 holds the current by itself.

- **5.0 V is an LDO, not a switching converter:** the USB takes 2.4 mA (nRF52840, 6.35.14), so a
  buck would save nothing. The USB of the ISP3080-UX runs only with 4.35 to 5.5 V of its own, on the
  pad VBUS (72); the cable itself may carry 12 V, so it cannot be wired there. The regulator has to
  stand the full battery, 7.2 V; TPS70950 takes 30 V.
- **The cable switches the 5.0 V on:** 220 kΩ from the connector's supply and 100 kΩ to ground at
  the regulator's pin EN. It gets 1.4 V from a cable with 4.5 V and 3.8 V from one with 12 V
  (calculated); it needs 0.9 V and bears 6.5 ([sheet](https://www.ti.com/lit/ds/symlink/tps709.pdf),
  6.3 and 6.5). Without the cable neither the regulator nor the resistors of the gate take anything,
  and when it comes, the voltage on VBUS wakes the processor.
- **TPS62933 is far more than a processor needs,** 3 A, and that does no harm: one part does every
  switching supply, and at a small load it only switches less often
  ([sheet](https://www.ti.com/lit/ds/symlink/tps62933.pdf), 9.3.2, 9.3.5 and 9.3.10).
- **It switches at 500 kHz,** slow for its kind: its pin RT stays free. That and its spread of the
  frequency by 6 % keep the noise low, and TPS7A2033 behind it cleans the 3.3 V for the radio.
- **4 V, not 5 V,** halves the heat of the 3.3 V regulators on the parts of the suit.

## The motor

The same in every gun, in every explosive, in the hand transmitter, in the flag and on the parts of
the body:
LCM1027A2445F. In the suit it is on the head, the arms and the legs, not on the chest; whether on
the back, is not decided. It is made for 2.7 to 3.3 V, runs at 80 mA at the most and starts with 120
mA ([maker](https://leader-w.com/10mm-dc-brush-motor.html)).

- **It is fed by an LDO of its own,** a second TPS7A2033 from the 4.0 V, so no new kind of part
  comes in. It gives 300 mA. 3.3 V is the most the motor is made for, and it runs only in short
  pulses.
- **The processor switches the motor by the LDO's pin EN,** no transistor is needed. By itself the
  pin stays off, so the motor stands while the processor starts
  ([sheet](https://www.ti.com/lit/ds/symlink/tps7a20.pdf), front page).
- **At the motor sit a diode B5819W and capacitors,** 10 µF and 100 nF. The diode takes the spike
  when the motor is switched off, the capacitors its peaks; the LDO bears up to 200 µF (its sheet,
  5.3).
- When it shakes is a rule of the game.

## To be tried

- the cells at the white flash;
- the start and stability of TPS62933;
- one button for the guard's SHUTDN and DISP, that button forbidden and allowed by the processor,
  and how long it has to be held to switch on;
- how much a gun and an explosive take asleep, AL8843 above all, and that the 5.0 V go off when the
  cable is pulled out;
- whether the guard wakes by the button after the cells were unplugged, or needs a charger;
- the ISP3080-UX with BQ40Z50-R2 over SMBus;
- the charger's three guards before a real cell, and BQ25798 on a deeply empty battery;
- NIV1161 with 12 V put on D+ and D−: the processor's side under 3.6 V, and its USB at that gate.

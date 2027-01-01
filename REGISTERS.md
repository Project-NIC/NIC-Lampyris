<div align="center">

# The registers

**What can be read from every thing and what can be set in it.**

↑ [Lampyris](README.md)

</div>

---

<!-- written by tools/registers.py -->

**A register is a numbered box in a thing with one value in it.** It is read and written [by two
ways](RADIO.md#two-ways-to-set-a-thing): from afar over UWB with [the key](RADIO.md#the-lock), or by
the cable over USB, always by [the same message](RADIO.md#one-message-for-everything). What can be
set is here and nowhere else; a new function is a new line.

**Every rule of a game is a register,** and a kind of game is a set of their values that [the
server](arena/server/README.md) keeps and writes into all the things at once.

**One table for every thing, with empty places.** A number means the same everywhere. What a thing
has not, stays empty in it, and asked for it, it answers with no data. So a program that reads one
thing reads them all.

- **R** can only be read, **W** only written, **RW** both; ● the thing has it.
- **The first byte of the number is the group, the second the line.** Every group has room for 255,
  so what comes later finds its place beside its like.
- A value of more bytes goes with the lowest first.
- **What is only planned** has its number already and no size yet.

## What it is

| number | name | bytes | | suit | guns | explosives | hand transmitter | flag | tower | what it says | as delivered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0001 | code | 4 | R | ● | ● | ● | ● | ● | ● | the piece's own, no other has it | from its making |
| 0x0002 | kind | 2 | R | ● | ● | ● | ● | ● | ● | what product it is: a suit, a pistol, a mine, a flag, a tower | from its making |
| 0x0003 | number | 1 | RW | ● | ● | ● | ● | ● | ● | 1 to 97: [its window in the light and its place over UWB](RADIO.md#the-cycle), the people first, the devices behind them; a gun has that of its player, a hand transmitter that of its charge; 0 it has none yet | 0 |
| 0x0004 | hand | 1 | R |  | ● |  |  |  |  | in which hand of its player the gun is: 0 none, 1 the left, 2 the right | 0 |
| 0x0005 | system | 1 | RW | ● | ● | ● | ● | ● | ● | 0 the gun shines, 1 the suit shines | not decided |
| 0x0006 | people | 1 | RW | ● | ● | ● | ● | ● | ● | how many of the numbers are the people's, [the border](RADIO.md#the-cycle) to the devices | 56 |
| 0x0007 | key | 16 | W | ● | ● | ● | ● | ● | ● | [that of the match](RADIO.md#the-lock) | none |
| 0x0008 | bands | 4 | RW | ● | ● |  |  |  |  | [the four of the wrists](RADIO.md#the-short-range-radio), in MHz over 2400; [outdoors](RADIO.md#outdoors-without-uwb) 28, 40, 52, 78 | 2, 26, 50, 78 |
| 0x0009 | channel | 1 | RW | ● | ● | ● | ● | ● | ● | [of UWB](RADIO.md#the-channel): 5 or 9; [outdoors](RADIO.md#outdoors-without-uwb) the band of 2.4 GHz, 66, in MHz over 2400 | 5 |
| 0x000A | turn | 2 | RW |  |  | ● |  |  |  | the charges: [which one in turn](RADIO.md#the-cycle) it is in its set, and how many of them there are | 1 of 1 |

## The power

| number | name | bytes | | suit | guns | explosives | hand transmitter | flag | tower | what it says | as delivered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0101 | cells | 1 | R | ● | ● | ● | ● | ● | ● | how full they are, in hundredths | – |
| 0x0102 | off by itself | 1 | RW | ● | ● | ● | ● | ● | ● | after how many hours [it goes off](POWER.md#how-long-until-it-switches-itself-off); 0 at once, 255 never | explosives, the hand transmitter and the flag 12, guns 255, the suit and the tower not decided |
| 0x0103 | off without a number | 1 | RW |  |  | ● | ● | ● |  | after how many minutes [it goes off](POWER.md#how-long-until-it-switches-itself-off) when the ceiling has not taken it in | 5 |
| 0x0104 | asleep | 1 | RW |  | ● |  | ● |  |  | after how many minutes [it falls asleep](POWER.md#asleep-and-awake): a gun without a wrist, a hand transmitter without a press | 5 |
| 0x0105 | head's current | 1 | RW |  |  |  |  |  | ● | above how many tenths of an ampere the base [switches the head off](tower/README.md#the-slip-ring), 55 at the most; the fuse holds 6 A by itself | 55 |

## What it shows

| number | name | bytes | | suit | guns | explosives | hand transmitter | flag | tower | what it says | as delivered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0201 | armed blink | 1 | RW |  | ● | ● | ● |  | ● | how many seconds between [the red LED's](explosives/README.md#how-it-is-armed) blinks when it is armed; 0 dark | 5 |
| 0x0202 | beacon | 1 | RW |  |  |  |  |  | ● | how many seconds between the blinks of [the white LED](tower/README.md#the-beacon) on its head; 0 off | 0 |
| 0x0203 | motor | – | RW | ● | ● | ● | ● | ● |  | when [it shakes](POWER.md#the-motor) | not decided |
| 0x0204 | beeper | – | RW |  |  | ● | ● | ● |  | when [it beeps](explosives/README.md#the-beeper) | not decided |
| 0x0205 | glow | 1 | RW |  |  |  |  | ● |  | how strongly [the flag shines](flag/README.md), in hundredths; 0 dark | from a trial |

## The shooting

| number | name | bytes | | suit | guns | explosives | hand transmitter | flag | tower | what it says | as delivered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0301 | armed | 1 | R, in the tower RW |  | ● | ● | ● |  | ● | 0 it does nothing, 1 it is armed, 2 it has gone off; the tower is armed from afar and shoots at whoever it has [in its sight](tower/README.md#when-it-shoots), the others by hand | 0 |
| 0x0302 | burst | 1 | RW |  | ● |  |  |  |  | how many shots [a burst](guns/README.md#the-selector) has at the most, 0 as long as the trigger is held; not in the sniper rifle | 0 |
| 0x0303 | burst pace | 1 | RW |  | ● |  |  |  |  | how many shots a second in it: 8, two codes each, or 16, one code each | 8 |
| 0x0304 | wait | 1 | RW |  |  |  |  |  | ● | how many tenths of a second between two shots | not decided |
| 0x0305 | reach | 1 | RW |  |  |  |  |  | ● | how many metres far it shoots, 14 at the most | 14 |
| 0x0306 | bolt | 1 | RW |  | ● |  |  |  |  | the sniper rifle: how many tenths of a second [its bolt](guns/README.md#the-bolt) is held at the end | 5 |
| 0x0307 | light | 1 | RW | ● | ● | ● |  |  | ● | how strongly it shines, in hundredths, if it shines | from a trial |
| 0x0308 | without its wrist | 1 | RW |  | ● |  |  |  |  | how many seconds [it shoots on](RADIO.md#the-short-range-radio) when it does not hear it | not decided |
| 0x0309 | who takes it | 4 | RW |  | ● |  |  |  |  | [whose hand may have it](RADIO.md#pairing-and-unlocking), 4 bytes: whom it lets, added up, 1 a player, 2 a team, 4 a role, 8 anybody; then which player, which team and which role | anybody |
| 0x030A | shots | 2 | R |  | ● |  |  |  | ● | how many it has fired since the match began | 0 |
| 0x030B | codes of a shot | 1 | RW | ● | ● |  |  |  | ● | how many of [the two codes of a shot](PRINCIPLE.md#the-code-in-the-light) have to come for a hit: 2 both, 1 one of them is enough | 2 |

## The blast

| number | name | bytes | | suit | guns | explosives | hand transmitter | flag | tower | what it says | as delivered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0401 | delay | 1 | RW |  |  | ● |  |  |  | after how many tenths of a second it goes off: the grenade since its lever is let go, the pressure mine since [the foot leaves it](explosives/pressure-mine/README.md); 0 at once | the mine 20, the grenade not decided |
| 0x0402 | tilt | 1 | RW |  |  | ● |  |  |  | the mines, the charge: by how many degrees [it may be tilted](explosives/README.md#when-somebody-moves-it); 0 it does not watch | from a trial |
| 0x0403 | lying still | 1 | RW |  |  | ● |  |  |  | the mines, the charge: how many seconds it has to lie still before it watches | from a trial |
| 0x0404 | who makes it safe | 4 | RW |  |  | ● |  |  |  | the mines, the charge: [whose hand](explosives/README.md#who-makes-it-safe), as in who arms it; where no player and no team is given, those of whoever armed it | who armed it, and a pyrotechnician |
| 0x0405 | a stranger's pin | 1 | RW |  |  | ● |  |  |  | the mines, the charge: 0 nothing, 1 it goes off | 1 |
| 0x0406 | who arms it | 4 | RW |  |  | ● |  |  |  | [whose hand](explosives/README.md#how-it-is-armed), 4 bytes: whom it lets, added up, 1 a player, 2 a team, 4 a role, 8 anybody; then which player, which team and which role | anybody |
| 0x0407 | armed by | 1 | R |  |  | ● |  |  |  | the number of the player at whose hand it was armed | 0 |
| 0x0408 | go off | 4 | W |  |  | ● |  |  |  | the charge: in which cycle; all the charges of a set at once | – |
| 0x0409 | pressed | 1 | R |  |  |  | ● |  |  | 1 its firing button is pressed: set off the charges of my set | 0 |

## The finding and the turning

| number | name | bytes | | suit | guns | explosives | hand transmitter | flag | tower | what it says | as delivered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0501 | turning speed | 1 | RW |  |  |  |  |  | ● | how fast it turns and tilts, in hundredths of what the servos can | from a trial |
| 0x0502 | reaction | 1 | RW |  |  |  |  |  | ● | how many tenths of a second from finding a player until it begins to turn; 0 at once | from a trial |
| 0x0503 | cleverness | 1 | RW |  |  |  |  |  | ● | [how the tower thinks](tower/README.md#how-clever-it-is): 0 aims at where the player is, 1 at where he will be, 2 also waits for him behind a partition | not decided |
| 0x0504 | look round | 1 | RW |  |  |  |  |  | ● | 1 written: it makes [the map of the partitions](tower/README.md#the-map-of-the-partitions); read: 0 it has none, 1 it is making it, 2 it has it | 0 after every switching on |
| 0x0505 | guarded direction | 2 | RW |  |  |  |  |  | ● | the middle of what it guards, 0 to 359 degrees from the mark on its base | 0 |
| 0x0506 | guarded width | 2 | RW |  |  |  |  |  | ● | how wide it guards, in degrees; 360 all round | 360 |
| 0x0507 | servo fault | 1 | RW |  |  |  |  |  | ● | [a servo that jams](tower/README.md#when-a-servo-jams) is switched off: 0 none, 1 the turning, 2 the tilt, 3 both; the tower reports it by itself and is no more armed; 0 written switches the servos on | 0 |
| 0x0508 | servo hard | 1 | R |  |  |  |  |  | ● | a servo that [takes more current or turns more slowly](tower/README.md#when-a-servo-jams) than it should but still runs: 0 none, 1 the turning, 2 the tilt, 3 both; the tower reports it by itself | 0 |
| 0x0509 | zero | 1 | RW |  |  |  |  |  | ● | 1 written: where [the servos](tower/README.md#the-servos) stand now is their zero, and they keep it | 0 |
| 0x050A | servo current | 1 | RW |  |  |  |  |  | ● | above how many tenths of an ampere [a servo](tower/README.md#when-a-servo-jams) is switched off, 22 at the most; the start of a servo is not counted | 22 |
| 0x050B | head fault | 1 | RW |  |  |  |  |  | ● | 1 [the head has been switched off](tower/README.md#the-slip-ring) for its current and runs again; the tower reports it by itself and is no more armed; 0 written clears it | 0 |

## The player

| number | name | bytes | | suit | guns | explosives | hand transmitter | flag | tower | what it says | as delivered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0601 | role | 1 | RW | ● |  |  |  |  |  | 1 to 16; what it means, knows [the server](arena/server/README.md) alone | 1 |
| 0x0602 | team | 1 | RW | ● |  |  |  |  |  | which one, 0 none | 0 |
| 0x0603 | forbidden | 1 | RW | ● |  |  |  |  |  | added up: 1 the gun of the left hand, 2 of the right, 4 the left arm with its wrist, 8 the right one, 16 the whole suit | 0 |
| 0x0604 | in his hands | 8 | R | ● |  |  |  |  |  | the codes of the guns in the left and in the right hand, 0 none | 0 |

## What it feels

| number | name | bytes | | suit | guns | explosives | hand transmitter | flag | tower | what it says | as delivered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0701 | light round about | 2 | R | ● |  | ● |  | ● | ● | by LTR-329ALS-01; the suit tells it to its guns | – |
| 0x0702 | warmth | 1 | R | ● | ● | ● |  |  | ● | in degrees, where [the thermometer](PRINCIPLE.md#the-thermometer) is fitted | – |
| 0x0703 | moved | 1 | R |  |  | ● |  | ● |  | 1 somebody has moved it | 0 |
| 0x0704 | place by GPS | 12 | R | ● |  |  |  |  |  | [outdoors](suit/helmet/README.md#gps-for-playing-outdoors): the latitude and the longitude, 4 bytes each, in ten-millionths of a degree; the height, 2, in tenths of a metre; how far off it may be, 1, in tenths of a metre; the last byte of the cycle | no data |

## The match

| number | name | bytes | | suit | guns | explosives | hand transmitter | flag | tower | what it says | as delivered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0801 | match | 5 | RW | ● | ● | ● | ● | ● | ● | 1 it begins, 0 it ends; then the number of the cycle from which that holds | 0 |
| 0x0802 | hit | 4 | R | ● | ● |  |  |  | ● | who shone, or who was hit if the suit shines; which parts of the body, a bit each; the part that got the most, 3 bits, and how strong the light was, 5; the last byte of the cycle | – |
| 0x0803 | hits of all | 4 to 32 | W | ● | ● |  |  |  | ● | [the list](RADIO.md#what-the-anchors-say) that the ceiling says: who, whom, which parts, the last byte of the cycle, four bytes each | – |
| 0x0804 | cycle | 29 | W | ● | ● | ● | ● | ● | ● | [what every cycle begins with](RADIO.md#what-the-anchors-say) | – |

## The flag

| number | name | bytes | | suit | guns | explosives | hand transmitter | flag | tower | what it says | as delivered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0901 | carried by | 1 | R |  |  |  |  | ● |  | the number of the player whose wrist is the nearest, 0 nobody | 0 |
| 0x0902 | at home | 1 | R |  |  |  |  | ● |  | 1 it stands in its stand | – |
| 0x0903 | whose | 1 | RW |  |  |  |  | ● |  | whose flag it is, the number of the team | 0 |

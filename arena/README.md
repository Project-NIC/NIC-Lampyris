<div align="center">

# The arena

**The anchors on the ceiling, their switch and a small server.**

↑ [Lampyris](../README.md)

</div>

---

![The arena in blocks](blocks.svg)

| part | pieces | what it does |
|---|---|---|
| [anchor](anchor/README.md) | 5 to 128 | UWB on the ceiling: hears the tags, confirms, passes on |
| TP-Link TL-SG1218MP | 1 for every 16 anchors | the [switch](#the-switch), feeds the anchors |
| [server](server/README.md) | 1 | a Raspberry Pi 5: finds the places and passes the orders |
| cable of category 6 | as many as anchors and switches together | one to every anchor, one between two switches, one to the server |

Everything is joined by cable, the surest way. The anchors speak with each other over UWB all the
same, for [their clocks](../RADIO.md#one-clock-for-all-the-anchors).

## How many anchors

| the arena | anchors | nothing hides | a third of the ways hidden | a half hidden |
|---|---|---|---|---|
| 15 × 15 m | 5, in the corners and in the middle | 100 % | 46 % | 18 % |
| 20 × 20 m | 6, 2 × 3 | 100 % | 68 % | 35 % |
| 30 × 30 m | 9, 3 × 3 | 100 % | 95 % | 71 % |
| 35 × 35 m | 12, 3 × 4 | 100 % | 99 % | 88 % |
| 45 × 45 m | 16, 4 × 4 | 100 % | 98 % | 88 % |

The shares are of the messages from which a place is found; four anchors at least have to hear each
(calculated by [`calc/radio.py`](../calc/radio.py), a helmet on a head, anchors 4 m high and hearing
35 m far). **It is not the size but the hiding places that ask for more anchors:** five do for a
small open hall, with walls in it nine are better also there. A player speaks 8 times a second, so
one lost place does not matter.

**Over sixteen anchors** go to a bigger hall, or to a low one with many partitions. The radio stays
as it is: those far apart [speak at once](../RADIO.md#more-anchors-than-places). It is calculated up
to 128 of them.

## An example with partitions

![A hall with partitions from above, with nine anchors and their cables](plan.svg)

**A hall of 16 × 24 m, for some 35 to 40 players** at [about 10 m² for
one](https://lasertag.com/laser-tag-facility-layout/). The plan is ours, after [built
arenas](https://cdn.asp.events/CLIENT_DMG_Even_3A648F5C_9502_5004_99E8F7AED794D022/sites/SEA-2023-Arabic/media/libraries/brochures/11627-iCOMBAT_Arena_Designs_Web-29-Dergham-Ziad.pdf)
(iCOMBAT, pages 11 and 14): two starts in opposite corners, booths with two ways out, streets
between them. The partitions are of 19 mm chipboard, one of the boards [a maker of
arenas](https://d123hqvkzp3isa.cloudfront.net/p/images/cms2/12/arena-construction-notes.pdf) builds
them of.

**The higher the anchors hang, the better,** for they see a player over the partitions. Of 100
places so many are seen directly by four anchors at least:

| the hall | anchors | under 3.2 m | 4 m | 5 m | 6 m | 8 m |
|---|---|---|---|---|---|---|
| 16 × 24 m | 9, 3 × 3 | 32 | 64 | 79 | 87 | 93 |
| 16 × 24 m | 16, 4 × 4 | 79 | 92 | 97 | 99 | 100 |
| 32 × 24 m, the plan twice | 12, 4 × 3 | 31 | 68 | 85 | 92 | 96 |
| 32 × 48 m, the plan four times | 16, 4 × 4 | 27 | 69 | 86 | 92 | 97 |

- **Chipboard only weakens the radio,** by 2.5 to 5 dB a board. The anchors hear a player through it
  too, so in every row of the table he has his place in 99 of 100 places at the least. In 95 cases
  of 100 it is off by some half a metre at the most.
- **Plywood takes away 7 to 13 dB.** Under 3.2 m nine anchors then find him in 88 of 100 places of
  the small hall and sixteen in 65 of the big one; under 5 m in all of them and in 96.
- **Sheet metal lets nothing through;** there the table is all there is.
- **A child,** with the helmet at 1.2 m, is seen directly less: by nine anchors in 7 of 100 places
  under 3.2 m and in 62 under 5 m. Through chipboard he is heard as well, in 97 at the least.
- **The anchors hang near the walls and in the middle,** 0.6 m from a wall. With the outer ones 3 m
  from the walls the place is off by 0.8 to 1.1 m.

Calculated by [`calc/arena.py`](../calc/arena.py). Guessed are the partitions
2.4 m high and the helmet at 1.7 m. Not counted are the players' bodies and a second floor, under
which the anchors on the ceiling do not see.

## Outdoors

**The same anchors hang in the trees or on posts every 30 m, each with a battery, and speak with
each other by Wi-Fi in place of the cable.** GPS in the helmets finds the players and gives the
time. UWB is off: behind a tree it does not see, and the other radio of the same module does.

| | in a hall | outdoors |
|---|---|---|
| the place of a player | UWB, four anchors have to hear him: [to some 10 cm](../RADIO.md#how-exact-the-position-is) | GPS: to [0.8 m](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf) in a half of the cases, standing under the open sky (R05, table 1) |
| the common time | from the anchors | [from GPS](../RADIO.md#outdoors-without-uwb) |
| a player with an anchor | UWB, 6.5 GHz | nRF, 2.4 GHz; one anchor is enough |
| an anchor with an anchor | the cable | [Wi-Fi, channel 1](anchor/README.md#outdoors-without-a-cable) |
| the supply of an anchor | the cable | a battery |
| the cycle, the messages, the lock | [ours](../RADIO.md#the-cycle) | the same |

To a suit it adds only [a small board with GPS](../suit/helmet/README.md#gps-for-playing-outdoors);
the guns, the explosives and the flags stay as they are.

| the field | anchors | to the nearest at the most |
|---|---|---|
| 55 × 55 m, as [Opava](https://www.lasertag-opava.cz/), 3 000 m² | 4 | 19 m |
| 75 × 75 m, as [Tuřany](https://www.kudyznudy.cz/aktivity/outdoor-lasergame-v-turanech), 5 600 m² | 9 | 18 m |
| 100 × 100 m | 16 | 18 m |
| 190 × 190 m, as the forest in [Trmice](https://armaareal.cz/laser-game), 35 000 m² | 49 | 19 m |

The three are fields in the Czech Republic, as their owners give them, taken for squares; calculated
by [`calc/outdoor.py`](../calc/outdoor.py). In an open field they may hang farther apart.

- **Nothing is measured out.** The anchors are only hung up, for the places are found by GPS.
- **One of them is joined to the server by a cable,** best one in the middle.
- **Where no anchor hears him, a player plays on:** he has the time from GPS. The server does not
  learn of his hits until he comes near an anchor again, the suit keeps them; nor does the game tell
  him meanwhile that he is out.
- **Only the helmets and the anchors have GPS.** An explosive is where the player stood who armed
  it, a flag where the one who carries it is; the things [say](../REGISTERS.md) who that is. The
  place of a tower is written into the server when it is put down.
- **The place does for a map, for zones and for who is near whom,** not for which side of a wall
  somebody is on. By walls and under trees it is worse; by how much, has to be tried.
- **Who was hit, says the light,** as in a hall. The sun shortens its reach; by how much, has to be
  tried as well.

## Who decides

**The things say what happened, the game says what it means,** and the server carries it between
them:

| what is decided | who decides it |
|---|---|
| whose a gun is | the [gun and the hand](../RADIO.md#pairing-and-unlocking), if its register lets him |
| who was hit and in which parts | whoever saw the light: the suit, the gun or the tower |
| what a hit or a blast does | the game: it [forbids](../REGISTERS.md#the-player) a gun, an arm or the whole suit |
| whose an explosive is and for whom it counts | the game, by the [server's list](server/README.md) |
| who arms an explosive and who makes it safe | the explosive, by [its registers](../explosives/README.md#who-makes-it-safe) and the wrist near it |
| when a grenade or a mine goes off | the explosive itself |
| when a charge goes off | whoever presses its [hand transmitter](../explosives/transmitter/README.md) |
| when a tower fires | the tower |

## The switch

- **TP-Link TL-SG1218MP:** sixteen gigabit ports that feed the anchors, and two more without a
  supply; one of these goes to the server. So all sixteen are for anchors.
- **Over sixteen anchors** another switch comes for every sixteen, joined in a row by their ports
  without a supply, and the server goes to the end of the row. So 32 anchors have two switches and
  128 have eight. The last cable then carries some 86 Mb/s at the most, of its 1000
  ([`calc/cycle.py`](../calc/cycle.py)).
- **It gives 250 W together.** An 802.3af port takes 15.4 W at most, so even sixteen anchors stay
  under it.
- **The other port without a supply** is for whatever the application needs. If that is a Wi-Fi
  point, it runs at 5 GHz only: 2.4 GHz belongs to the wrists and what they hold, and at 6 it would
  reach into [the channel of UWB](../RADIO.md#the-channel).
- **The server and the switch stand in the warm,** also when the field is in frost: they are made
  for 0 to 70 °C and 0 to 50 °C.

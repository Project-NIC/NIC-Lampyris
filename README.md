<div align="center">

<img src="pictures/NIC-Lampyris.jpg" width="450" alt="Lampyris"/>

★ N.I.C. ★

# NIC-Lampyris

**English** · [Čeština](README.cs.md) · [Русский](README.ru.md)

**The design of a laser game for a hall, for anybody who wants to build it.** So far it is on paper
only.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.1 — concept](https://img.shields.io/badge/version-0.1%20concept-blue.svg)

</div>

> ⚠️ **Concept 0.1, a first version on paper.** Nothing is built, measured or programmed, and all
> the numbers are a first reckoning, something to start from. There surely are mistakes in it, some
> things are unfinished and some are still [open](#open). **We ask for your help:** tell us what is
> wrong, what would not work and what you would do otherwise, or answer one of [the
> questions](#help-us).

## What it is

The players have a suit and a gun as in the laser games of today. Besides that the game knows where
on the body somebody was hit and where in the hall he is.

- A hit is carried by infrared light. A suit has up to 162 sensors, so the head, the chest, the
  back, each arm and each leg are told apart.
- The place and the common time come by radio, UWB, from small boxes on the ceiling; we call them
  anchors. It comes out to some 10 cm, in a crowd to half a metre.
- [Outdoors](arena/README.md#outdoors) the same anchors hang in the trees, each with a battery, and
  GPS on the helmet gives the place, to some metre under the open sky.
- The rules are on a server. Neither the gun nor the suit decides anything, they only say what
  happened. Another game is only another setting.
- It is not decided yet whether the gun shines and the suit sees it, or the other way round. Both
  are drawn.

First we designed the game and only then looked [who makes something like
it](OTHERS.md#who-has-put-together-something-like-it), not the other way round. Nobody has the
whole, but its pieces are to be found.

## Help us

<!-- the questions: tools/questions.py -->

**Write to
[n.i.c.laboratories@gmail.com](mailto:n.i.c.laboratories@gmail.com?subject=NIC-Lampyris%3A%20Answers),**
or fill in
[one form on GitHub](https://github.com/Project-NIC/NIC-Lampyris/issues/new?template=questions.md),
where all the questions are written out already. The number of a question and a few words are
enough, and only for those that you care about. One mail or one form for all of them. Nobody has to
read the design for it.

**Do you play?**

1. Would you enjoy a game that knows who hit you and at least roughly where, in an arm, a leg or the
   head?
2. Would you like a suit that you put together yourselves, from a vest up to the whole body, and the
   rest is only set?
3. From how far do you really shoot? We reckon with 1 to 20 metres.
4. Should every gun hit differently, or is one the same as another?
5. What should a hit do: put you out for some seconds, take a life, or put you out till the end?
6. Which guns and which explosives would you really use? Those are built first.
7. Which games do you play: all against all, teams, flags, bombs, something else?
8. Do you play with a gun in each hand, and how often?
9. What do you want to feel or hear when you shoot and when you are hit? So far the gun and the suit
   shake, and only the explosives beep.
10. What bothers you the most on the suit and the gun that you play with now: the weight, the heat,
    the cables, the size?
11. How long does one game last, and how many of them are there in a day?

**Do you run an arena?**

12. How big is the hall, how high is the ceiling, and what are the partitions made of?
13. How many people play at once at the most? Ours bears 56.
14. What lights your hall: fluorescent lamps, ultraviolet ones, and is there smoke or a strobe?
15. Is there Wi-Fi at 2.4 GHz in your hall, and can it be moved to 5 GHz?
16. Can cables be drawn along your ceiling, and where would a small server stand?
17. Do you lend helmets, and how do you clean the things between two players?
18. When do you charge, and how much time is there for it?
19. What breaks the most often? We want to avoid just that.
20. What does your system do today, and should ours join it: the points, the screens, the booking,
    the entrance?
21. What did your set cost, and what do the repairs cost a year?

**Do you build electronics?**

22. How well do UWB anchors keep one clock by radio alone, with a DW3000 or a QM33110, and with
    people in between?
23. Can a DW3000 listen first and send only when nobody else talks? Has yours done it?
24. Have you run a BQ40Z50 with LiFePO4 cells, and did you get TI's table for them into it without
    TI's program and adapter?
25. Which black or camouflage paint for clear acrylic lets 940 nm through and does not crack it?
26. Have you lit a matt plate from its edges? How evenly did 5 mm of acrylic shine, 12 cm across?
27. Have you read a TSDP34156, or a sensor like it, at 9 600 Bd? How much do its edges jump about?
28. Do you know a shop with plastic lenses, 40 mm across with a focal length of 120, and 20 mm with
    70?
29. Have you found a mistake on these pages? On which page, and what should stand there?

<!-- the questions end -->

## The parts

| part | what it is |
|---|---|
| **[The suit](suit/README.md)** | the main unit on the back, the cells on a belt and seven parts of the body, each with a board of its own; 44 plates, 162 sensors |
| **[The guns](guns/README.md)** | pistol, sawn-off shotgun, assault rifle, sniper rifle with a bolt; one board for all |
| **[The explosives](explosives/README.md)** | grenade, pressure mine, tripwire mine, remote charge with its hand transmitter; the blast is light too, a partition stops it |
| **[The flag](flag/README.md)** | shines in the colour of its team, knows who carries it and whether it is at home |
| **[The tower](tower/README.md)** | finds the players by radar, turns and shoots; a ring round it is there to shoot it down |
| **[The arena](arena/README.md)** | 5 to 128 anchors on the ceiling, their switch and a small server |

**What the parts cost,** without the boards, the cases and the light: the whole suit some 3 850 CZK,
a gun 870, a grenade or a mine 1 450, a flag 890, the tower 13 000 ([more](PARTS.md#what-it-costs)).

## What to build of it

These pages hold everything that the system can do. Nobody has to build all of it. The smallest suit
is the chest, the back and one arm; the rest can be added any time, the helmet, the other arm, the
legs, grenades, mines, flags and the tower.

| what is built | what is on the player | what the game tells |
|---|---|---|
| as the laser games of today | the chest and the back | that he was hit, from the front or from behind |
| with the head | and the helmet | the head too |
| with the arms or the legs | and those, both or only the one pair | which arm, which leg |
| everything | [seven parts of the body, 162 sensors](suit/README.md#the-armour) | every part |

- **A part of the body is one plug at the [main unit](suit/main-unit/README.md).** What is not
  plugged in is simply not there, and the rest plays as ever.
- **The same with everything else:** which guns, whether there are grenades, mines, flags and a
  tower, how many anchors hang on the ceiling.
- **Every suit needs four things:** the main unit, the [belt](suit/belt/README.md) with the cells,
  the board with UWB, which is in the [helmet](suit/helmet/README.md) or on a shoulder, and the
  board of one [arm](suit/arm/README.md) at least, for a gun belongs to a hand.

## How it works

![What talks to what](blocks.svg)

1. **The ceiling gives the time.** Sixteen times a second the anchors say by UWB which cycle has
   begun. Everybody keeps time by it within a fraction of a microsecond, and by the same radio the
   server finds where he is, [to some 10 cm, in a crowd to half a
   metre](RADIO.md#how-exact-the-position-is).
2. **Everybody has a window of his own in the light.** A sixteenth of a second is cut into 85
   windows, one for every player and every mine. So who shone, says the time and not the light, and
   two players never spoil each other's shot.
3. **A hit goes to the server** by the wrist, the suit and the helmet, in about a tenth of a second.
   The gun itself only listens to the ceiling.
4. **The game decides:** it forbids a gun, an arm or the whole suit, counts the points and says so
   to all at once.

The rest is in [the principle](PRINCIPLE.md).

## Where to find what

The pages are in English and in Czech.

| page | what it holds |
|---|---|
| [PRINCIPLE.md](PRINCIPLE.md) | the rule of the design, the code in the light, everything that it is made of with its picture |
| [RADIO.md](RADIO.md) | who speaks when, one message for everything, the lock, how exact the position is |
| [REGISTERS.md](REGISTERS.md) | everything that can be set in a thing and read from it |
| [POWER.md](POWER.md) | the cells, their guard, the charging, the same in everything |
| [PROGRAM.md](PROGRAM.md) | how a program gets into every unit |
| [PARTS.md](PARTS.md) | the parts chosen, with their sheets and prices |
| [WHY.md](WHY.md) | what was set aside and why |
| [OTHERS.md](OTHERS.md) | who has built something like it, and how 35 others do it |
| [IDEAS.md](IDEAS.md) | what could be done with what is in it already |
| [CONTRIBUTING.md](CONTRIBUTING.md) | how a change comes in, and what helps most |
| [calc](calc), [tools](tools) | the scripts that reckon the numbers and draw the pictures |

## Open

- **Who shines,** the gun or the suit. The messages and the programs are finished after that.
- **The light itself:** which strip, [which lenses](guns/README.md#which-lenses), which paint, and
  how strongly everything has to shine in a real hall.
- **[The radio](RADIO.md#our-own-program)** with four anchors and two tags is to be tried first,
  then [the power](POWER.md#to-be-tried).
- **The guard of the cells:** its settings, and its table for LiFePO4.
- **[The tower](tower/README.md)** has no measures yet, and its parts cost more than was wanted.
- **The cases and the mechanics** are not drawn at all.

The software under the MIT licence, see [LICENSE](LICENSE); the hardware design, the pages and
the pictures, under the CERN-OHL-P v2, see [LICENSE-HW](LICENSE-HW).

## Acknowledgements

To the AI assistant Claude (Anthropic), for its great help with this project.

Vive la résistance ! ✊

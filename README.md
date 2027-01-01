<div align="center">

<img src="pictures/NIC-Lampyris.jpg" width="450" alt="Lampyris"/>

★ N.I.C. ★

# NIC-Lampyris

**English** · [Čeština](README.cs.md) · [Русский](README.ru.md)

**A free project: laser tag for a hall and for outdoors.** So far it exists on paper only. Take from
it whatever is of use to you.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.1 — concept](https://img.shields.io/badge/version-0.1%20concept-blue.svg)

</div>

> ⚠️ **Concept 0.1, a first version on paper.** Nothing has been built, measured or programmed, and
> all the numbers are first estimates, something to start from. There are certainly mistakes in it,
> some things are unfinished and some are still [open](#open). **We ask for your help:** tell us
> what is wrong, what would not work and what you would do differently, or answer one of [the
> questions](#help-us).

## What it is

The players have a suit and a gun, as in today's laser tag. Besides that, the game knows where on
the body each hit landed and where every player is.

- Hits are carried by infrared light. A suit has up to 162 sensors, so the head, the chest, the
  back, each arm and each leg are told apart.
- Positions and the common time come by radio, UWB, from small boxes on the ceiling; we call them
  anchors. A position is good to about 10 cm, in a crowd to half a metre.
- [Outdoors](arena/README.md#outdoors) the same anchors hang in the trees, each with a battery, and
  GPS on the helmet gives the position, to about a metre under the open sky.
- The rules are on the server. Neither the gun nor the suit decides anything, they only report what
  happened. Another game is only another setting.
- It is not decided yet whether the gun shines and the suit sees it, or the other way round. Both
  are drawn.

We designed the game first and only then looked for [who makes something like
it](OTHERS.md#who-has-put-together-something-like-it), not the other way round. Nobody has the whole
of it, but the separate pieces exist.

## Help us

<!-- the questions: tools/questions.py -->

**Write to
[n.i.c.laboratories@gmail.com](mailto:n.i.c.laboratories@gmail.com?subject=NIC-Lampyris%3A%20Answers),**
or fill in
[one form on GitHub](https://github.com/Project-NIC/NIC-Lampyris/issues/new?template=questions.md),
where all the questions are already written out. The number of a question and a few words are
enough, and only for the ones you care about. One mail or one form for all of them. You do not have
to read the design for it.

**Do you play?**

1. Would you enjoy a game that knows who hit you and at least roughly where, in an arm, a leg or the
   head?
2. Would you like a suit that you put together yourselves, from a vest up to the whole body, with
   the rest only a matter of settings?
3. From how far away do you really shoot? We count on 1 to 20 metres.
4. Should every gun hit differently, or are they all the same to you?
5. What should a hit do: put you out for a few seconds, take a life, or put you out until the end?
6. Which guns and explosives would you really use? Those will be built first.
7. Which games do you play: all against all, teams, flags, bombs, something else?
8. Do you play with a gun in each hand, and how often?
9. What do you want to feel or hear when you shoot and when you are hit? So far the gun and the suit
   vibrate, and only the explosives beep.
10. What bothers you most about the suit and the gun you play with now: the weight, the heat, the
    cables, the size?
11. How long does one game last, and how many games are there in a day?

**Do you run an arena?**

12. How big is the hall, how high is the ceiling, and what are the partitions made of?
13. How many people play at once at most? Ours can take 56.
14. What lights your hall, fluorescent or ultraviolet lamps, and is there smoke or a strobe?
15. Is there Wi-Fi at 2.4 GHz in your hall, and can it be moved to 5 GHz?
16. Could cables be run along your ceiling, and where would a small server stand?
17. Do you lend helmets, and how do you clean the things between two players?
18. When do you charge, and how much time is there for it?
19. What breaks most often? That is exactly what we want to avoid.
20. What does your system do today, and should ours connect to it: points, screens, booking,
    entrance?
21. What did your set cost, and what do repairs cost you in a year?

**Do you build electronics?**

22. How well do UWB anchors keep one clock by radio alone, with a DW3000 or a QM33110, and with
    people in between?
23. Can a DW3000 listen first and send only when nobody else is talking? Have you tried it?
24. Have you run a BQ40Z50 with LiFePO4 cells, and did you get TI's table for them into it without
    TI's program and adapter?
25. Which black or camouflage paint for clear acrylic lets 940 nm through and does not crack it?
26. Have you lit a matt sheet from its edges? How evenly did acrylic 5 mm thick and 12 cm wide
    shine?
27. Have you read a TSDP34156, or a sensor like it, at 9 600 Bd? How much do its edges jitter?
28. Do you know a shop with plastic lenses, 40 mm in diameter with a focal length of 120 mm, and 20
    mm with 70 mm?
29. Have you found a mistake on these pages? On which page, and what should it say?

<!-- the questions end -->

## The parts

| part | what it is |
|---|---|
| **[The suit](suit/README.md)** | the main unit on the back, the batteries on a belt and seven parts of the body, each with a board of its own; 44 plates, 162 sensors |
| **[The guns](guns/README.md)** | pistol, sawn-off shotgun, assault rifle, sniper rifle with a bolt; one board for all |
| **[The explosives](explosives/README.md)** | grenade, pressure mine, tripwire mine, remote charge with its hand transmitter; the blast is light too, and a partition stops it |
| **[The flag](flag/README.md)** | shines in the colour of its team, knows who carries it and whether it is at home |
| **[The tower](tower/README.md)** | finds the players by radar, turns and shoots; the ring round it is there so that it can be shot down |
| **[The arena](arena/README.md)** | 5 to 128 anchors on the ceiling, their switch and a small server; outdoors without cables |

**What the parts cost,** without the boards, the cases and the light: the whole suit about 3 860
CZK, a gun 870, a grenade or a mine 1 450, a flag 890, the tower 13 000
([more](PARTS.md#what-it-costs)).

## What to build of it

These pages hold everything that the system can do, and not all of it has to be built. The smallest
suit is the chest, the back and one arm; the rest can be added at any time: the helmet, the other
arm, the legs, grenades, mines, flags and the tower.

**It is not a kit.** The boards have yet to be drawn and fitted, the cases made and the programs
written.

| what is built | what the player wears | what the game can tell |
|---|---|---|
| like today's laser tag | the chest and the back | that he was hit, from the front or from behind |
| with the head | the helmet as well | the head too |
| with the arms or the legs | the arms, the legs or both as well | which arm, which leg |
| everything | [seven parts of the body, 162 sensors](suit/README.md#the-armour) | every part |

- **A part of the body is one plug in the [main unit](suit/main-unit/README.md).** What is not
  plugged in is simply not there, and the rest plays on.
- **The same goes for everything else:** which guns, whether there are grenades, mines, flags and a
  tower, how many anchors hang on the ceiling.
- **Every suit needs four things:** the main unit, the [belt](suit/belt/README.md) with the
  batteries, the board with UWB, which is in the [helmet](suit/helmet/README.md) or on a shoulder,
  and the board of at least one [arm](suit/arm/README.md), for a gun belongs to a hand.

## How it works

![What talks to what](blocks.svg)

1. **The ceiling gives the time.** Sixteen times a second the anchors say by UWB which cycle has
   begun. Everybody keeps time by it to a fraction of a microsecond, and by the same radio the
   server finds where everyone is, [to about 10 cm, in a crowd to half a
   metre](RADIO.md#how-exact-the-position-is).
2. **In the light everybody has a window of his own.** A sixteenth of a second is cut into 85
   windows, one for every player and every mine. So it is the time, not the light, that says who
   fired, and two players never spoil each other's shots.
3. **A hit goes to the server** through the wrist, the suit and the helmet, in about a tenth of a
   second. The gun itself only listens to the ceiling.
4. **The game decides:** it disables a gun, an arm or the whole suit, counts the points and tells
   everybody at once.

The rest is in [the principle](PRINCIPLE.md).

## Where to find what

The pages are in English, in Czech and in Russian.

| page | what it holds |
|---|---|
| [PRINCIPLE.md](PRINCIPLE.md) | the rule of the design, the code in the light and everything it is made of, with pictures |
| [RADIO.md](RADIO.md) | who speaks when, one message for everything, the lock, how exact the position is |
| [REGISTERS.md](REGISTERS.md) | everything that can be set in a thing and read from it |
| [POWER.md](POWER.md) | the batteries, their guard and the charging, the same in everything |
| [PROGRAM.md](PROGRAM.md) | how the program gets into every unit |
| [PARTS.md](PARTS.md) | the parts chosen, with their sheets and prices |
| [WHY.md](WHY.md) | what was set aside and why |
| [OTHERS.md](OTHERS.md) | who has built something like it and how 35 others do it |
| [IDEAS.md](IDEAS.md) | what else could be done with what is already inside |
| [CONTRIBUTING.md](CONTRIBUTING.md) | how a change gets in and what helps most |
| [calc](calc), [tools](tools) | the scripts that calculate the numbers and draw the pictures |

## Open

- **Who shines,** the gun or the suit. The messages and the programs are finished only after that.
- **The light itself:** which strip, [which lenses](guns/README.md#which-lenses), which paint, and
  how strongly everything has to shine in a real hall.
- **[The radio](RADIO.md#our-own-program)** with four anchors and two tags is to be tried first,
  then [the power](POWER.md#to-be-tried).
- **The battery guard:** its settings and its table for LiFePO4.
- **[The tower](tower/README.md)** has no dimensions yet, and its parts cost more than we wanted.
- **The cases and the mechanics** are not drawn at all.

The software under the MIT licence, see [LICENSE](LICENSE); the hardware design, the pages and
the pictures, under the CERN-OHL-P v2, see [LICENSE-HW](LICENSE-HW).

## Acknowledgements

To the AI assistant Claude (Anthropic), for its great help with this project.

Vive la résistance ! ✊

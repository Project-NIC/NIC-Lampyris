<div align="center">

# The server

**Finds the places and passes the messages on.**

↑ [The arena](../README.md) · [Lampyris](../../README.md)

</div>

---

![The server in blocks](blocks.svg)

| part | pieces | what for |
|---|---|---|
| Raspberry Pi 5, 8 GB | 1 | runs the link program |
| microSD card | 1 | its system |
| supply 5 V, 5 A, USB-C | 1 | feeds it; the switch's port for it gives none |

One cable goes to it from the [switch](../README.md#the-switch). The Pi's Wi-Fi
and Bluetooth stay off. It runs Linux and our link program, and it gets and gives clean data; it
does what no device can do alone:

- **finds the positions** from the times the anchors give it, each from the nearest of those that
  heard it;
- **passes the orders on,** also those of the [hand
  transmitter](../../explosives/transmitter/README.md), each to the nearest anchor that has its
  turn, and the [list of the hits](../../RADIO.md#what-the-anchors-say) to all;
- **takes in whoever [signs in](../../RADIO.md#signing-in):** whom it knows by itself, whom it does
  not know it shows, and somebody adds him by hand;
- **gives every match a [key](../../RADIO.md#the-lock)** of its own;
- **keeps the list of the devices:** which number is what and to whom it belongs, a player, a team
  or nobody, and which charge is one set with which transmitter, for an explosive says [only its
  number](../../explosives/README.md#how-it-is-armed);
- **keeps the kinds of games,** each [a set of values of the registers](../../REGISTERS.md), and
  writes the chosen one into all the things at once;
- **knows which [bands](../anchor/README.md#it-watches-the-band) are clean** and says when to change
  them;
- **says when a helmet or a tower has fallen silent,** for those two [speak all the
  time](../../RADIO.md#who-says-what);
- **carries the registers** between the devices and the application.

**The application** is the game: the players' numbers, the teams, the lives and the score. It runs
on the same computer or on another one on the switch and is not a part of Lampyris. The two speak by
[MQTT](https://mqtt.org), which nearly every language knows.

| a game | what it uses |
|---|---|
| all against all, teams | the hits and what is forbidden |
| last man standing | who was hit, stays switched off |
| capture the flag | the [flags](../../flag/README.md): who carries them, whether they are at home |
| holding a place | a flag that stands and belongs to the team beside it |
| laying and defusing a bomb | the charge, its pin, the role of a pyrotechnician |
| taking a fortress | the [tower](../../tower/README.md) with its target ring, the mines |

**A Raspberry Pi is enough.** At the most some 1600 messages a second come, 530 when nothing
happens. From sixteen anchors that all hear them it is some 11 Mb/s, from 128 some 86
([`calc/cycle.py`](../../calc/cycle.py)); a position is found from the nearest sixteen at the most.
A cycle's places, 109 at the most, take one core of a common computer 1 ms of the 62.5
([`calc/radio.py`](../../calc/radio.py)); on the Pi itself it is not tried. Neither program is
written.

<div align="center">

# The radio

**Who speaks when, over UWB and by the short-range radio, and what he says.**

↑ [Lampyris](README.md)

</div>

---

**Two names of UWB:** an **anchor** hangs on the ceiling and its place is known; a **tag** is
whatever moves and is looked for: a helmet, a gun, an explosive, a hand transmitter, a flag. A tower
is a tag too, but nobody asks where it stands. Several anchors have to hear a tag, then its place is
found.

| band | how | who with whom |
|---|---|---|
| UWB, channel 5; 9 is [in reserve](#the-channel); [outdoors 2.4 GHz](#outdoors-without-uwb) | places in the cycle; the position by the time of arrival, UL-TDoA | tags with anchors, anchors with each other |
| 2.4 GHz | [a band for every hand](#the-short-range-radio), 1 Mb/s | a wrist with its gun, a wrist with an explosive or a flag beside it |

The numbers are calculated by [`calc/radio.py`](calc/radio.py), [`calc/exact.py`](calc/exact.py) and
[`calc/cycle.py`](calc/cycle.py), not measured, and no program is written. **The system is finished
only once it is chosen who shines;** the messages and the cycle below hold for both and are then
fitted to the one.

## Whoever shines

| | the gun shines | the suit shines |
|---|---|---|
| how long a shot waits for [its window](PRINCIPLE.md#the-code-in-the-light) | 31 ms on average, 62 at the most | the same, for the window of whom it hits |
| who knows of the hit first | the suit | the gun |
| the way of the hit | suit, server, shooter | gun, wrist, suit, server, who was hit |
| how long it takes | 0.08 s on average, 0.13 at the most | 0.09 s on average, 0.13 at the most |

## Who does what

1. **A tag speaks** in its own place of the cycle.
2. **Every anchor that hears it** unlocks the message, notes when it came to a fraction of a
   nanosecond, and passes both to the server by cable.
3. **An anchor confirms it** over UWB, by itself. The server has no part in it.
4. **The server** gets clean data: who, what and when. It finds the places and gives the anchors
   what to say; the rest is theirs.

## The cycle

It lasts 62.5 ms, sixteen a second, and has 125 places of 0.5 ms. In each only one speaks. **No two
tags ever have the same one,** but for the new ones, which share the last twelve and [may
meet](#signing-in) there. Two anchors do only where there are [more of them than
places](#more-anchors-than-places), and then such as hang far apart.

| places | from | who speaks |
|---|---|---|
| 16 | 0 ms | the anchors: [what all have to know and whom they heard](#what-the-anchors-say) |
| 56 | 8 ms | the helmets, each for its whole player |
| 41 | 36 ms | the explosives, the towers and the flags, each in its own |
| 12 | 56.5 ms | the anchors with the longer orders of the server, and whoever [signs in](#signing-in) |

- **One number of a thing is everywhere the same:** its [window in the
  light](PRINCIPLE.md#the-code-in-the-light), its place over UWB, number n from 7.5 + n/2 ms, and
  for a player his turn at the wrist. First the people, right behind them the devices: with 56
  people they begin at 57, with 16 at 17.
- **The server sets that border before a match,** never in it, for every device would change its
  number. A device is an explosive, a charge with its transmitter, a tower or a flag. How many of
  them there may be beside so many people, [stands with the
  light](PRINCIPLE.md#the-code-in-the-light).
- **The guns only listen.** All they have to say goes by the wrist and the suit, and the helmet says
  it in its place. So there may be any number of them. A gun speaks over UWB itself only to sign in
  or when it has no wrist.
- **A charge and its [hand transmitter](explosives/transmitter/README.md) share a place,** for they
  are one set: in one cycle a charge speaks, in the next the transmitter, so the button is always as
  quick. **Several charges of a set take turns in their cycles:** of three each has its turn 2.7
  times a second. Which comes when, the server gives them [when they sign in](#signing-in).
- **Whoever has nothing to say is silent.** Only a helmet speaks 8 times a second all the same, so
  that the server knows where the player is. And a tower once a second, so that it is seen when one
  falls silent.
- **Sixteen places are a division of the time, not a number of anchors.** Up to sixteen anchors have
  each its own, and when there are fewer, the places go round among them.
- **With everybody saying the longest message** the nRF52833 of an anchor is busy for 27 % of the
  time, its line to the ESP32 for 84 %, a helmet or a mine for 6 %.

## One message for everything

| field | bytes | for example: player 12 has hit player 30 in the left arm |
|---|---|---|
| whose it is | 2 | player 30, the suit |
| operation | 1 | 3, report; the others are 0 read, 1 write, 2 answer, 4 confirm |
| number of the message | 1 | 17 |
| [register](REGISTERS.md) | 2 | a hit |
| length | 1 | 4, of the data, in bytes |
| data | 0 to 32 | player 12, the left arm, how strong the light was, the cycle; the lowest byte first |
| over the radio the [seal](#the-lock) | 4 | that it is ours |
| check | 2 | that it came whole |

- **The same message goes everywhere:** over UWB, through the suit's cables, by the short-range
  radio and over USB. A new function is a new register, never a new kind of message. Every rule of
  the game is a register; the game itself is an application's, outside Lampyris.
- **Everybody on the way keeps it and says it again** until the next one confirms it: the gun, the
  wrist, the suit, the helmet, the ceiling. **Its number** tells one said again from a new one, so
  no hit counts twice.
- **A hit has 4 bytes,** so eight of them go in one message.
- **By wire** a zero stands between two messages and never in one
  ([COBS](https://datatracker.ietf.org/doc/html/draft-ietf-pppext-cobs-00)), so after a fault the
  next one is found at once.

| over UWB | data | lasts, of a place of 0.5 ms |
|---|---|---|
| only the clocks, or one hit | 4 bytes | 0.18 ms |
| the longest | 32 bytes | 0.22 ms |

Most of it is the run-in by which a receiver catches on, 128 symbols: with so many the maker gives
the module [50 m in the
open](https://www.insightsip.com/fichiers_insightsip/pdf/ble/ISP3080/isp_uwb_DS3080.pdf) (R7, 2.6).

**Whose it is:** the first byte is the number, the second a piece of it.

| number | who |
|---|---|
| 0 | a new thing that has none yet and shows its code |
| 1 to 97 | the people and right behind them the devices |
| 127 | all |
| 128 to 255 | the anchors |

| piece | of a player | of a charge | of a tower |
|---|---|---|---|
| 0 | the main unit, the suit as a whole | the charge | the head |
| 1 to 7 | the head, the chest, the back, the left arm, the right arm, the left leg, the right leg | 1 its transmitter | 1 the base |
| 8 | the UWB board of the helmet | – | its UWB module |
| 9, 10 | the left wrist, the right wrist | – | – |
| 11, 12 | the gun of the left hand, of the right hand | – | – |
| 255 | all of them | all | all |

## Who says what

| who | what | when |
|---|---|---|
| the helmet for the player | a hit: who, whom, which parts of the body | at once |
| | how many shots a gun has fired since the match began | after a shot |
| | what he holds in which hand | when it changes |
| | the cells of the suit and the guns, the faults | when they run low, when one comes |
| | I am here; [outdoors](arena/README.md#outdoors) with GPS also where | 8 times a second |
| an explosive | armed, made safe and at whose hand, somebody moves me, the blast, the cells | at once |
| a hand transmitter | set off my charges, the cells | at once |
| a flag | I stand at home, somebody has taken me, he has dropped me, I am back, the cells | at once |
| the tower | on or off, it has shot, a hit, a fault of a servo or of its head, the cells | at once |
| | I am here | once a second |
| the ceiling to all | what [every cycle](#what-the-anchors-say) begins with | in every cycle |
| | the match begins or ends in cycle X, new bands from cycle X, a new key | when needed |
| | the list of the hits | when somebody hits |
| the ceiling to one | his role of 1 to 16, his team, what is forbidden to him, go off in cycle X, the settings | when needed |

- **What a hit, a blast or a dropped flag means, decides the game.** The things only say what
  happened. Whose an explosive is, whether it kills its own and for whom it counts, stands on the
  [server](arena/server/README.md).
- **What is forbidden** goes from the gun of one hand over the whole arm with its wrist to the whole
  suit of a dead player. The rounds the game reckons from the shots and forbids an empty gun.
- **A role is only a number, 1 to 16;** what it means, a medic or a common soldier, knows the server
  alone.

## Two ways to set a thing

**Whatever can be set is a [register](REGISTERS.md),** and each of them is read and written by both
of these, by the same message:

| way | what it reaches | when |
|---|---|---|
| the cable, USB | whatever has a magnetic connector; by the main unit the whole suit | always; a thing that is [off](POWER.md#asleep-and-awake) wakes by the cable |
| the ceiling, UWB | whatever hears an anchor, one piece or all of them at once | always, in the middle of a match too |

- **A kind of game is a set of values.** Somebody picks capture the flag on the server and it writes
  them into all the things at once; no gun, mine or suit knows what is played.
- **Where there is no arena, one anchor on the table is enough,** a small box beside a computer: it
  sets everything that is switched on near it; four of them are needed only to find a place.
- **Over the radio nobody sets anything without the key.** By the cable [no key is
  asked](#the-lock).

## What the anchors say

**First what all have to know,** 29 bytes at the beginning of every cycle:

| bytes | what |
|---|---|
| 4 | the number of the cycle |
| 1 | which system is played, and whether new ones are called |
| 1 | how many people there are, the border to the devices |
| 14 | whom the anchor heard in the last cycle, a bit for each of its 109 places |
| 9 | a short order for one: whose, which register, the value |

- **So every anchor confirms all that it heard at once,** and one that heard a tag is enough: with
  five anchors and a half of the ways hidden 97 messages of 100 are confirmed in the next cycle,
  with nine nearly all.
- **The list of the hits** goes in the last twelve places, [one for
  all](#who-says-what): both the shooter and the one hit find themselves in it. Said to each apart,
  56 people shooting would want 56 messages a cycle; so it is four, or seven at sixteen shots a
  second.
- **The orders.** The server gives the order for a player to the nearest anchor that speaks in that
  cycle; when his device does not answer, to another one in the next cycle. An order for all, the
  start of a match for example, is said by all the anchors, one after another, and names the cycle
  from which it holds. So everybody starts at the same moment, whichever anchor he heard it from.
- **Nothing to say,** where nobody plays: then an anchor says only the number of the cycle, 4 bytes.

## More anchors than places

A ceiling may have 32, 64 or 128 anchors on the same sixteen places. **In one place several of them
speak at once, each its own message, and only those far apart.** Whoever listens reads the one near
him: it comes first and it is the strongest. The far one he does not hear, and does not need to.

| anchors | who speaks | at once in a place | every anchor reads at least | a tag is confirmed in the next cycle |
|---|---|---|---|---|
| up to 16 | all in every cycle | 1 | all that it hears | see [above](#what-the-anchors-say) |
| up to 32 | all in every cycle | 2 | 3 others | 99 of 100 |
| up to 64 | a half in every cycle | 2 | 7 others | 97 to 100 of 100 |
| up to 128 | a half in every cycle | 4 | 4 others | 97 to 100 of 100 |

- **Over 32 they take turns like the fields of a chessboard:** the black ones in the even cycles,
  the white ones in the odd. So round every tag some of the nearest speak in each cycle.
- **What only the silent ones heard,** the tag says again and they confirm it a cycle later; in two
  cycles over 99 messages of 100 are confirmed. An order for all takes two cycles as well.
- **The server deals the places out** by the plan of the ceiling. In an even grid those who share
  one hang four rows and four columns apart; up to 32 anchors, four rows or four columns.
- **They leave at the same moment,** for they keep one clock.
- **Four at once are the most.** With eight, which is 128 anchors without the turns, more than a
  half of the anchors read no other one and lose the clock.

Calculated by [`calc/radio.py`](calc/radio.py): anchors in a grid 4, 8 and 15 m
apart, up to a half of the ways hidden, the near one [7 dB stronger](#more-at-once) than all the far
ones together. Should our radio want 10 dB, every anchor of 128 still reads 3 others at least and 93
messages of 100 are confirmed in the next cycle.

## One clock for all the anchors

**Every message of an anchor sets the clocks of the others.**

1. The place of every anchor is measured once, so the time in which light flies between them is
   known.
2. The others note when they heard it, take off the flight and see how much their clocks differ. An
   anchor speaks 16 times a second where there are sixteen to 32, more often where there are fewer,
   and 8 times where there are more. The message says whose it is, so it does not matter that
   somebody far off speaks too.
3. **The beat of the cycle** every anchor keeps by the one with the lowest number that it hears. A
   tag keeps it by any anchor that it hears, a gun too.
4. **For the positions** the clocks have to agree to a fraction of a nanosecond; in a whole one
   light flies 30 cm. The server counts that, and **only from when a message was heard, never from
   when an anchor says that it spoke:** so the delay of every anchor's antenna falls out by itself.
   It follows for each of them how far its clock is off and how fast it strays, for two crystals may
   differ by 4 ppm ([each is tuned to 2](sheets/README.md)), and that alone is 75 m in one cycle.

What a tag says cannot set the clocks: nobody knows beforehand where it is. No cable for the time is
needed, only the one for the data.

## The channel

**The whole arena goes on channel 5, and 9 is in reserve.** The module has both and its aerial too
([its
sheet](https://www.insightsip.com/fichiers_insightsip/pdf/ble/ISP3080/isp_uwb_DS3080.pdf), R7, 2.6).

- **When somebody jams 5:** the new Wi-Fi at 6 GHz [reaches into
  it](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12677308). The ceiling says
  from which cycle all go over; who has not heard it, looks for the ceiling on the other channel.
- **Two halls beside each other** have one each, and then neither has one in reserve. So in both of
  them the Wi-Fi at 6 GHz stays off; that at 5 GHz does no harm.
- **Why not 9 at once:** it reaches a fifth less far and a receiver takes 88 mA in place of 72
  (2.4).

## More at once

UWB sends pulses of some 2 ns with long pauses, and codes make the beginnings of messages differ, so
it looks like CDMA. It is not: a receiver has one decoder and reads one message at a time. What
happens when several speak at once was
[measured](https://pablocorbalan.com/files/papers/fire-secon19.pdf) on the older radio of the same
maker, DW1000:

| at once | arrives |
|---|---|
| different messages, each with a code of its own | 42 to 53 % of each |
| different messages from nine, one code | one of them, in under a half of the cases |
| the same message from all | over 99 % |
| different messages from two, one twice as far | nearly always the nearer one (figures 2 and 10) |
| different messages from several, all as far | nearly nothing |

- **So no two tags speak at once:** nobody can say which of them is nearer.
- **The last but one line lets the anchors share a place.** How much stronger the nearer one has to
  be, was measured with [the same message from
  two](https://ewsn.org/file-repository/ewsn2020/132_143_lobba.pdf) (4.3, figure 9): 7 dB, that is
  2.2 times as near. On our radio nobody has measured it.
- **The same message from the whole ceiling** would get through as well, but [it is not
  needed](WHY.md#radio).

## How exact the position is

**Mostly to some 10 cm, among people to some 30.** Of a hall of 16 × 24 m with
[partitions](arena/README.md#an-example-with-partitions) and anchors 5 m high:

| | nine anchors, usually | at the worst | sixteen anchors, usually | at the worst |
|---|---|---|---|---|
| **nothing in the way** | **7 cm** | 17 cm | **6 cm** | 15 cm |
| **now and then somebody in the way** | **10 cm** | 32 cm | **8 cm** | 23 cm |
| **a crowd** | **16 cm** | 48 cm | **11 cm** | 34 cm |
| UWB on a shoulder in place of the helmet | 23 cm | 60 cm | 17 cm | 46 cm |

*Usually* is the middle one of a hundred places, *at the worst* is what 95 of them keep under. In
the rows 0, 15, 30 and 50 of 100 anchors are behind a body. Calculated by
[`calc/exact.py`](calc/exact.py), nothing of it is measured by us. Others who built it with the
older chip DW1000, their anchors keeping one clock by radio alone as well, measured 15 to 16 cm
where nothing was in the way ([TALLA](https://pablocorbalan.com/files/papers/talla-ipin19.pdf),
table I); the calculation gives 19 for that chip.

**What spoils it, and what is against it:**

| what | by how much | what we do |
|---|---|---|
| a body in the way | the message comes late, as if from [60 cm farther](https://arxiv.org/pdf/2104.11042) (table III) | UWB is on the top of the helmet, more anchors hang there, and the server trusts a late message less |
| the clocks of the anchors, counted wrongly | metres | [the server follows](#one-clock-for-all-the-anchors) how far and how fast each of them strays |
| the delay of an anchor's antenna | [25 cm](https://pablocorbalan.com/files/papers/talla-ipin19.pdf) (section VI-A) | the server counts only from when a message was heard, so it falls out |
| a player who crouches | 43 cm in place of 32 | the server looks for the height too |
| where the antennas look | some 7 cm, a guess | it has to be measured, the maker of the module gives nothing |
| an anchor that hangs elsewhere than is written | as much as it is off | its place is measured by a laser to 2 cm |
| the chip itself | [2 cm](https://www.mouser.lt/datasheet/3/1081/1/QM33110W_Data_Sheet.pdf) (table 18) | nothing, it is good enough |

Four anchors at least have to hear a thing, and from six on the server finds out which one is late.
An anchor is taken to hear 35 m far. Outdoors [GPS finds the place](arena/README.md#outdoors), to
some metre. How many an arena needs, is on [its page](arena/README.md#how-many-anchors), how they
hang, on [that of the anchor](arena/anchor/README.md).

## Outdoors, without UWB

**The same cycle with the same messages goes over 2.4 GHz and its clock is GPS.** The processor of
every UWB module, nRF52833, has that radio in it. In a helmet nothing uses it, in an anchor it [only
watches the band](arena/anchor/README.md#it-watches-the-band).

- **UWB does not see behind a tree.** So much is left over what a receiver still reads, in dB, when
  a piece of the way goes through leaves ([`calc/outdoor.py`](calc/outdoor.py), the leaves by
  [Weissberger](https://apps.dtic.mil/sti/pdfs/ADA118343.pdf)); under nothing it is not heard:

| the way | UWB, 6.5 GHz | nRF, 2.4 GHz |
|---|---|---|
| 20 m in the open | 6 | 32 |
| 20 m, 10 of them leaves | −2 | 26 |
| 30 m, all leaves | −14 | 15 |

- **Every message has the same place as in a hall.** At 1 Mb/s the longest takes 0.46 ms of the 0.5.
- **Wi-Fi and nRF never share a band.** The anchors [speak with each other by
  Wi-Fi](arena/anchor/README.md#outdoors-without-a-cable) and that lies under all the rest:

| who | MHz |
|---|---|
| Wi-Fi, channel 1: an anchor with an anchor | 2402 to 2422 |
| nRF, the four bands of [the wrists](#the-short-range-radio) | 2428, 2440, 2452, 2478 |
| nRF, the players and the things with the anchors | 2466 |

- **They are [registers](REGISTERS.md#what-it-is),** written when one goes outdoors. A stranger's
  Wi-Fi may jam them as in a hall, and then the anchors say where to go.
- **A second of GPS is exactly sixteen cycles.** So with each of its pulses a cycle begins, and its
  number everybody counts from the date and the time of GPS. All the helmets and the anchors are
  together without telling each other anything.
- **The pulse comes to some 30 ns**
  ([DAN-F10N](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf),
  R05, table 1). nRF52833 catches it by its hardware, to 1/16 of a µs, and by it sets its own
  crystal. The light needs some 20 µs.
- **A helmet listens in every cycle and speaks when it has what to say,** and its place now and
  then.
- **A gun takes the time from its wrist,** which has [the PPS by a wire](suit/arm/README.md) and
  speaks to it 32 times a second. It cannot listen to the anchors: its one radio for 2.4 GHz is with
  the wrist.
- **The explosives, the flags and the towers** take it from the anchors and, where they hear none,
  from any helmet: each speaks in its own place, so it is known when.
- **Not tried:** how the helmet's radio and the wrist's bear each other on one body, and how far it
  is heard among people and trees.

## The short-range radio

**Every hand has a band of its own, and in every band is the same frame:** the players one after
another in the order of the light, 0.5 ms each. The wrist speaks and what it holds answers. Both
hands of a player have their turn at the same moment. All 56 take 28 ms, so they go round twice in a
cycle, the second time in two other bands:

| | the right hand | the left hand | begins at |
|---|---|---|---|
| for the first time | band 1 | band 2 | (n − 1)/2 ms |
| for the second time | band 3 | band 4 | 31.25 + (n − 1)/2 ms |
| [pairing](#pairing-and-unlocking) | | | 28 and 59.25 ms, for 3.25 ms each |

- **1 Mb/s, 8 bytes each way.** A message takes 0.16 ms, there and back 0.47.
- **The bands are 2402, 2426, 2450 and 2478 MHz, for example.** One Wi-Fi of 20 MHz takes one of the
  four at the most, so no hand goes deaf by it. Two strong ones at once make a hand deaf in 17 cases
  of 100.
- **A jammed band is left.** [The anchors watch the whole 2.4
  GHz](arena/anchor/README.md#it-watches-the-band) and the server knows beforehand which bands are
  clean. The ceiling says where to go and from which cycle, and all go at once. It takes some half a
  second; a hit is kept until it is confirmed.
- **Each speaks only as loudly as the other needs,** more when somebody jams. Even the least, −40
  dBm, is heard some 4 m far, so everybody keeps his own time.
- **A gun that does not hear its wrist** shoots on for some seconds, a
  [register](REGISTERS.md#the-shooting), then no more; when it hears it again, it goes on by itself.

**What is in the 8 bytes.** Nobody else speaks there, so whose it is and the length are left out and
the processor of the arm adds them. The seal is extra, and the next message goes when the last one
is confirmed.

| byte | the wrist says | the gun says |
|---|---|---|
| 1, what has to be at once | may fire, the match runs, which hand, which system | the trigger, the safety, the burst, the cells run low |
| 2 | the operation, two bits; the number of its message and of the last one it got, three bits each | the same |
| 3 and 4 | which [register](REGISTERS.md) | the same |
| 5 to 8 | its value: the light round about, his role, the pace of a burst | its value: a hit, the shots, the cells |

So what is forbidden comes to the gun 32 times a second, whatever else is being said.

## Pairing and unlocking

**A gun finds its hand by two LEDs,** its own red one and one on the [wrist](suit/arm/README.md):

1. The gun is on safe, the sniper rifle has its bolt open, and the trigger is pulled. In the time
   for pairing it asks who is there, at −40 dBm, the least the radio can do (nRF52840, 6.20.14.46).
   The wrists that hear it answer just as quietly.
2. It takes the one it hears the strongest. Its LED and that of the wrist blink together, in a
   rhythm that no other pair has, and the arm shakes.
3. **Both blink on him:** he pulls the trigger again, both blink three times and the gun is his.
4. **A stranger's hand blinks:** he does nothing and the gun tries the next one. In a crowd that
   comes in some 10 to 30 cases of 100, a guess.

- **All of it only on safe,** so nothing is ever fired by it.
- **A gun is taken from its player** when somebody else takes it at his wrist, or by hand: on safe
  the trigger is held for 3 s and both LEDs blink once long.
- **Who may take it,** is a [register](REGISTERS.md#the-shooting): a player, a team, a role or
  anybody.

**An explosive and a flag only ask whose hand is by them,** when the [pin is pulled or put
back](explosives/README.md#how-it-is-armed) and when a [flag is taken](flag/README.md). The wrist
says the player, his role and his team. Here a threshold of −73 dBm leaves 44 cm in the open and
some 14 cm through a hand, which is taken as 10 dB (calculated). A hand transmitter needs no wrist,
[it belongs to its charge](explosives/transmitter/README.md).

## Signing in

1. **Switched on, a thing is silent and does not shine.** It tries the key from the last time, and
   if it fits, goes on with its number. So after a change of cells in the middle of a match it is
   back within a second.
2. **If it does not fit,** it waits till the ceiling calls the new ones and says its code in one of
   the last twelve places, when nobody talks there. Whom nobody heard, waits some cycles at random
   and tries again.
3. **Whom the server knows,** gets his number, his settings and the key by itself. Whom it does not
   know, it shows, and somebody adds him by hand, where he sees what still fits.

**56 suits, 112 guns and 41 other things switched on at once are in within some 5 s.**

**Every piece has a code of its own, 4 bytes, and the kind of product, 2 bytes,** a suit, a pistol,
a mine, a tower and so on. Both are registers. The code is reckoned from the number that the maker
gave every processor (96 bits in an STM32, 64 in an nRF52), so nobody writes it in.

## The lock

**So that no stranger gets into a match,** every message by radio is locked with AES-128 and carries
a seal of 4 bytes (AES-CCM). What the seal does not fit, a device throws away.

| key | where it is from | what it locks |
|---|---|---|
| the arena's | loaded together with the [program](PROGRAM.md), always the same | only the signing in |
| the match's | the server makes a new one for every match | all the rest |

- **A thing gets the key of the match when it signs in,** a gun too; the next one the ceiling says
  to all.
- **A recorded message is worth nothing later:** the number of the cycle, the place and who speaks
  go into the lock. So nothing is locked twice alike either, which [must not
  be](https://www.rfc-editor.org/rfc/rfc3610). The server counts the cycles from a fixed day, in 4
  bytes, so they do not come back in eight years.
- **By the cable nothing is locked:** who has it in his hand, can load another program anyway. At
  the start of a match the server writes all the settings anew.
- **It stops whoever would spoil a match for fun, not an expert:** who gets the arena's key out of a
  thing, can send false messages.
- **It does not slow anything down.** The processor locks a message ahead, in some 30 µs (nRF52840,
  6.7: 7.2 µs for 16 bytes).
- **The anchors hold the keys too.** An anchor unlocks what it hears, throws away what is not ours,
  confirms the rest and passes it on by its cable.
- **The light is not locked.**

## Our own program

It stands over [Qorvo's driver](https://github.com/br101/zephyr-dw3000-decadriver), whose licence
allows it with Qorvo's chips. To be tried first, on bought boards, before any board of ours is
drawn: four anchors and two tags.

- whether an anchor reads a message every 0.5 ms, unlocks it and confirms it in the next cycle;
- how long the anchors keep one clock by each other's messages, and how far they hear;
- whether the chip can send only when nobody talks, which the new ones need;
- two anchors speaking at once, each its own message: how much nearer one has to be to be read;
  the wait for the start of a message has to be set longer than two run-ins, or messages get lost
  (the measurement [above](#more-at-once), V-D);
- one nRF52833 keeping both radios, and how much of its [440 KB](PROGRAM.md#what-fits) their program
  takes;
- UWB through partitions and among people, how exact it is there, which way the antennas are to
  look, and the pairing among people.

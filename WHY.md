# Lampyris, the laser game — what was set aside and why

Back to [Lampyris](README.md).

## Radio

- **868 MHz for the charge and its transmitter.** A second radio, its antenna and a module at the
  server, for one short code that UWB carries as well.
- **All the players at once, told apart by codes** as in CDMA. The UWB receiver reads one message at
  a time; with codes of their own [about a half of the messages is
  lost](RADIO.md#more-at-once).
- **The whole ceiling speaking together,** the same message at the same moment. It works on the
  older radio, on ours it is not tried, and from such a message no anchor learns whose clock it
  heard. In sixteen places the whole ceiling takes its turn within a cycle or two, and an order for
  all names the cycle from which it holds, so it comes to everybody as one.
- **A place of its own for every anchor, however many.** The cycle has its length, so every further
  place is taken from something: 128 anchors would want 64 ms of the 62.5. Those far apart [speak at
  once](RADIO.md#more-anchors-than-places) instead.
- **Sixteen more places over 32 anchors.** They would take 8 ms from the others, and the anchors
  would read each other no better than when they take turns.
- **A regular message for the clocks alone.** What the anchors say to the tags sets them as well;
  the short one is only for an anchor round which nobody plays.
- **Places of 0.2 ms.** A player had three, for his suit, his guns and his explosives, and the
  anchor was busy for 68 % of the time. Now his suit speaks for him and there is room for a run-in
  twice as long.
- **Every gun speaking over UWB itself,** by a setting. With 112 guns there are 265 things and more,
  and 512 of them want 81 ms of a cycle of 62.5 even with the shortest message. A gun has its wrist,
  so it only listens.
- **A free place for a blast** in place of one of its own. Charges set off together all speak at
  once: of six in twelve free places two or more would meet in 78 cases of 100.
- **Twice as many anchors on channels 5 and 9.** They would bring twice as many places, and the
  light has no more windows for them.
- **The ceiling telling every hit to the shooter and to the one hit apart.** In the worst case it is
  56 messages a cycle and the ceiling has 28 places; one list for all does.
- **IEEE 802.15.4 between the wrist and the gun,** the radio of Zigbee. At 250 kb/s a message took 1
  ms and eight players had to share a turn.
- **500 kb/s at the wrist.** All the players would need 72 ms of a cycle of 62.5. At 2 Mb/s the
  radio hears worse.
- **The hand transmitter speaking by a wrist.** A player has two, and with a gun in each hand there
  is none left. It has UWB itself and belongs to its charge.
- **Each tag finding its position itself.** The server needs all of them anyway, for the explosives.
- **Measuring the distance there and back** (two-way ranging). It takes several messages for every
  anchor; ours takes one for all.
- **A cable for the anchors' time.** The UWB itself shows them how their clocks differ.
- **Enhanced ShockBurst between the wrist and the gun.** It is eight times faster than the radio
  chosen, but only Nordic's chips have it.
- **Bluetooth between the wrist and the gun.** Its program keeps a time of its own; here the cycle
  has to say when a radio speaks.
- **Bluetooth for the setting, from a phone.** It would fit: a whole program with it takes 166 KB on
  the same chip ([Nordic's sample as
  built](https://devzone.nordicsemi.com/f/nordic-q-a/116542/need-to-check-build-log)) and the UWB
  driver some 35 KB more, of [440](PROGRAM.md#what-fits). But a phone sets one thing after another
  and [an anchor all of them at once](RADIO.md#two-ways-to-set-a-thing), and it would be a third
  program of a radio and a page for the phone to write. The modules have it, so no board would
  change.
- **A ready UWB program.** It can be bought for the same module, but it is closed and gives at most
  [700 positions a second](https://docs.leapslabs.com/leaps-solutions/comparison/). It is the
  reserve, should our anchors not keep one time.
- **A key asked for by the cable too.** Who has the cable, can load another program anyway.
- **The server confirming every message.** The anchor has heard it already.
- **A key for every device, a key agreed over the air.** A match lasts minutes and nobody breaks a
  key in them.
- **DWM3001C as the spare module.** Some three times the price.
- **UWB outdoors.** Behind a tree it [does not see](RADIO.md#outdoors-without-uwb), and four anchors
  would have to hear everybody. By the rules it might speak there 5 % of the time ([EU 2024/1467,
  point 4.1](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ%3AL_202401467)).
- **The anchors joined by nRF in place of Wi-Fi.** Each has one such radio and it has to listen to
  the players; the program that passes the messages on would be ours to write, Wi-Fi has it ready.
- **The anchors joined by UWB.** Through 30 m of leaves it is not heard.
- **The anchors joined below 1 GHz.** Trees take the least from it, but it is a module more, slow,
  and at 868 MHz [one may speak 1 % of the time](https://gov.cz/vestniky/a9qaats/1531028547.pdf)
  (article 3, g4). At 470 MHz only wireless microphones may (article 10, g).
- **Wi-Fi in the helmets.** It reaches farther: two boards with ESP32-C6, antennas on them, were
  [measured in a field and in a
  forest](https://developer.espressif.com/blog/2024/12/esp-now-for-outdoor-applications/), and
  ordinary Wi-Fi at 150 m in the open brought 60 messages of 100, in the forest at 80 m under a
  half. But it would be a module more in every helmet, explosive, flag and hand transmitter, 382 mA
  when it speaks
  ([ESP32-C6-MINI-1](https://www.espressif.com/sites/default/files/documentation/esp32-c6-mini-1_mini-1u_datasheet_en.pdf)).
  With an anchor every 30 m it is not needed.
- **GPS in the guns, the explosives and the flags.** All of them are where a player is or was, and
  his helmet has it.
- **GPS to a centimetre** (RTK). It wants a station on the field whose corrections, some [300 bytes
  a second](https://docs.px4.io/main/en/advanced/rtk_gps), go to all the helmets, and a dearer
  module with an antenna apart. And it is so exact only under the open sky, not by the walls where
  people hide. For a map and for zones a metre does.
- **A ready box for drones,** [MicoAir MG-F10](https://micoair.com/mg-f10/) for example. The
  receiver in it is as exact as the module alone, it costs some four times as much, and by the
  maker's page its pulse goes only to a LED.

## Light

Where something is compared with 86 shots of 100 and with 11 that go beside, both are reckoned with
four flashes a shot. The design has [two codes](PRINCIPLE.md#what-two-codes-do), and one of them
alone gives 82 and 2.

- **Eight turns a second.** A shot waited up to an eighth of a second, and a player who ran was gone
  meanwhile: of 100 shots at him 61 hit, [with sixteen turns
  87](PRINCIPLE.md#the-code-in-the-light).
- **The whole number in the light.** With a start, a stop and a dark bit it is eleven bits, so only
  54 windows would fit into a turn in place of 85. The window says the number anyway.
- **A dark stop, as on a serial port.** Nothing would mark the end, and a lone flash of a lamp would
  be a code.
- **The stop of one code over the start of the next.** It saves a bit, but two lights of 57.1 kHz
  that meet just against each other put each other out, and the sensor sees nothing.
- **Four digits between the start and the stop.** They leave half a bit of dark on each side in
  place of a whole one, and there is nothing more to say.
- **Which hand fired.** Nobody needs it in the light; a hit is a hit. To tell it would want more
  codes.
- **The two guns of a player in turns,** the right one in the even cycles and the left one in the
  odd. Each would wait twice as long, and of 100 shots at a runner 61 would hit in place of 87. They
  shine at once and their lights add up.
- **Four flashes a shot, weaker and weaker,** the part that still sees the weakest counting. Of 100
  shots 86 found the right part in place of 82, but 11 in place of 2 counted that went 15 to 35 cm
  beside ([`calc/pane.py`](calc/pane.py)), and it gives four shots a second.
- **One flash a shot.** Two confirm each other, or the second mends what the first has missed;
  [which of the two](PRINCIPLE.md#what-two-codes-do), is a register.
- **Only a flash in the window, when the gun shines.** The ready sensor gives it out [4 to 9 periods
  late](sheets/README.md), now sooner, now later, so nearly every second flash of a lamp would be a
  hit.
- **Eight pulses in every bit of a suit that shines,** as the ready sensor wants them. Half of the
  gun's looks fell into the gaps between them. With half the light 96 shots of 100 were read of
  [plain bits](PRINCIPLE.md#the-code-in-the-light) and 74 of pulses; with light enough both did
  ([`calc/marks.py`](calc/marks.py)).
- **One lens, half of it matt, in a gun that reads.** It read three shots of 100 more right than the
  two whole lenses in a tube, 85 and 82 ([`calc/lens.py`](calc/lens.py)), but it has to be sanded,
  and the guns would have another tube when they read than when they shine.
- **A strip of 850 nm for a suit that shines.** From near it can be seen as a weak red, and
  everything else in the game shines at 940 nm.
- **The amplifier of the photodiode at 5 V,** for a higher bias. It could then give the processor
  more than the 3.3 V that its input bears. The bias does not need it: the cathode is at the
  battery's voltage and the amplifier holds the anode at 1.65 V.
- **Counting the pulses** in place of looking at them. It does not say how strongly a part shines,
  and by that the gun chooses when it sees two.
- **Looking at the bits where they should be.** The sensor gives every edge out sooner or later by
  up to 2 periods, and in the worst case 12 codes of 100 were lost by it. The [time between the
  beginnings of the two flashes](PRINCIPLE.md#the-code-in-the-light) hardly changes.
- **XL-2835IR-T202 in the explosives.** Its sheet cannot be right: it would turn two thirds to nine
  tenths of the current into light. Of SFH 4240 it is known how strong it is.
- **Bare sensors, 162 of them.** From near the dot fell between them, and the hundreds of wires
  break. As many of them in the [plates](suit/README.md#the-armour) find the right part a little
  more often, and the plate is the armour too and glows if the suit shines.
- **The same number in every plate,** one, three or four. A plate of the chest is four times one of
  the glove, so the sensors go by the suit. With one alone 77 or 78 shots of 100 find the right part
  in place of 86 and a dead one leaves the whole plate blind ([`calc/pane.py`](calc/pane.py) with 1
  behind it).
- **Little lenses on the sensors.** They only spread what they see: what they add to the sides, they
  take off in front.
- **A plate of three layers,** a film over it, clear plastic and a white shell under it, with air
  between. With four sensors in each it finds the right part hardly more often, 89 shots of 100, and
  there are three things to make in place of one.
- **A plate of 3 mm.** It finds as much, but acrylic is brittle.
- **Chrome spray on the back of the plate** in place of the white. It throws the light back as a
  mirror and does not scatter it, so less of it runs to the sensors: 84 shots of 100 find the right
  part in place of 86 and 38 of those that go beside count in place of 11
  ([`calc/pane.py`](calc/pane.py) with MIRROR=1 WHITE=0.75; how much the spray sends back is a
  guess).
- **Layers that turn the light back in place of the white,** pressed together as in an optical
  fibre. They hold only what runs along the plate; without the white 54 shots of 100 find the right
  part and 82 of those beside count. Under the black they help, [in a pressed
  plate](suit/README.md#pressed-for-a-series).
- **A white film without glue on the back,** soft PVC that clings to what is smooth. Right on the
  plastic it does no more than a paint, and [the maker of
  one](https://generalformulations.com/wp-content/uploads/VSC-NTC-10PT.pdf) gives it three months
  outdoors.
- **A white of a laboratory,** barium sulphate, which sends back some 97 % in place of 85: the same
  86 shots of 100, 9 of those beside in place of 11 (WHITE=0.97).
- **A clear coat under the black,** as round the glass of an optical fibre. An ordinary varnish
  bends the light as the acrylic does and keeps nothing in; it would have to be a silicone or the
  like, on which no paint holds.
- **A half mirror on the plate.** It passes as much out as in.
- **32 looks a bit, by an STM32H563VGT6 and its own converter.** With [a converter of 16
  bits](guns/README.md#the-head) 16 looks read as many frames ([`calc/slots.py`](calc/slots.py)),
  and a smaller processor does.
- **Pieces of the ready infrared strip in an explosive,** eleven of three LEDs each. At 6 V an LED
  of it takes 7 mA, and all together give some 40 mW of light in place of the 3.4 W of 33 SFH 4240.
  In its plates a suit would see the blast from 1 m in place of 11; at 12 V, for which the explosive
  has no supply, from 2 ([`calc/level.py`](calc/level.py)).
- **A blast that hits by the distance over UWB.** It needs nothing more on the board, but it goes
  through thin walls, so the server would need a plan of the arena. A blast hits [by
  light](explosives/README.md#whom-it-hits).
- **9600 Bd,** a round speed. The windows do not come out whole in it; reckoned exactly it is [9520
  Bd](PRINCIPLE.md#the-code-in-the-light).
- **7168 Bd for the ready sensor,** eight periods a bit. A bit is told from the next more easily,
  but there are only 64 windows in place of 85.
- **9520 Bd for a suit that shines too.** With its frame of eleven bits 54 suits would fill the
  cycle and no device would have room. A frame of nine bits has no start and no stop, and without
  them a clock half a bit off spoils most of the shots.
- **Clear sheets lit from their edges,** which glow over their whole surface: dearer by some 700 CZK
  a player, the joints stay dark all the same, and every scratch glows.
- **A camera in the gun** in place of the photodiode: too much for a system at a reasonable price.
- **A lens cut or glued together from two.** Two whole ones one behind the other in a tube do the
  same, and nobody has to cut.
- **A row of white flashes.** Epilepsy.
- **A store of light in a gun,** a capacitor filled through a resistor. The circuit is simpler
  without it.
- **A white or milky plastic over the LEDs.** White with TiO2 passes a quarter of the infrared and
  throws the rest back ([how others do it](OTHERS.md#in-plastic)); white belongs under them.

## The guns

- **An automatic sniper rifle.** It would be a second assault rifle: the board and the head are the
  same.
- **A safety and a selector on the sniper rifle.** A gun that fires one shot at a time has no burst,
  and with the bolt drawn it does not fire.
- **Switches at the bolt.** Contacts wear out with every loading; a magnet touches nothing. And one
  alone, at the front, would take any tug for loading.

- **A button on the wrist by which a gun is taken.** A neighbour would press his. Two LEDs that
  blink together show which hand it is, and the trigger says yes.

## Explosives

- **An explosive that belongs to the player at whose hand it is switched on.** Every game wants it
  otherwise, so who arms it and who makes it safe are registers, and whose it is, knows the server.
- **An E73 beside the UWB module.** ISP3080-UX has the same radio to the wrist, USB and pins enough;
  two processors would be two programs and a line between them.
- **More ways to set off one thing.** A grenade goes by the time, a charge from afar, a mine by the
  foot or by its cord; each minds only its own way, though the board is the same.
- **DRV5032FA as the Hall sensor.** It works from 4.8 mT, so any stray magnet would fool it; the ZE
  needs 63.
- **A pin of the processor for every switch under the foot.** In parallel on one wire they do the
  same.
- **A beeper with a coil.** It has a magnet in it, and beside it are the Hall sensors.
- **PKLCS1212E4001 by Murata as the beeper.** Its maker is [ending
  it](https://www.tti.com/content/dam/ttiinc/products/PCN/Murata/Murata-D08491-A-Q0145.pdf).
- **A magnet in the lid of the pressure mine,** as its pin has. A foot at the edge tilts the lid and
  the middle hardly moves; four switches round it do not mind where the foot is.
- **An order not to go off, by the transmitter.** Real ones have none: a charge is made safe at the
  place, by hand.

## The tower

- **Its own count of the hits it bears.** The game counts them as with a player, and switches it
  off.
- **A bell over the turning part.** The barrel's light, the radars and UWB would all have to get out
  through it. The turning part has [a smooth cover of its own](tower/README.md#the-cover), and the
  barrel looks out through its slot.
- **A camera.** The radars see that somebody ran in.
- **Sixteen ready sensors TSDP34156 all round.** They see only a suit that shines, the radars find a
  player in both games.
- **Two cells, as in the other things.** They give 7.2 V at the most, and the servos go straight
  from the battery and are the stronger the nearer to 12 V.

### Finding a player

- **By the game's radio (where the radio says a player is).** It needs an exact plan of the
  arena, gives no height, and the tower would shoot at walls. The radio is for the talk of the
  devices, the results and the settings.
- **By lidar.** In a game smoke and flashes blind it: it measures what comes back, and smoke sends
  its light back at once. It only makes [the map of the
  partitions](tower/README.md#the-map-of-the-partitions), before the game.
- **HLK-LD6001A.** Made for the ceiling only, looking down, and to be held still.
- **HLK-LD2450 all round.** 24 GHz, but 6 m only; no radar of 24 GHz was found that tells where a
  person is beyond 6 to 8 m (HLK-LD2461, Ai-Thinker Rd-03D: 8 m).
- **HLK-LD6004 on the head.** 6 m only, where IWRL6432WMOD reaches 15 m for less.
- **IWRL6432WMOD on the head.** 15 m only on its axis, the height rough, five frames a second;
  IWR6843ISK tracks to 15 m with TI's firmware.
- **DFRobot C4001.** 25 m, but only the distance, not where.
- **IWR6843ISK over its USB.** The head would have to be a USB host with a driver for the board's
  CP2105; the same data come straight from the UART.
- **The base silent while the head measures.** The head sends nearly half of the time (TIDUE71), so
  one of them would wait; their bands lie apart.
- **Acconeer A121 as the fine look.** It has one antenna to send and one to receive, so it
  measures only the distance, not where the player is in its beam, nor how large he is.

### The map of the partitions

- **A lidar that turns by itself** (LDS02RR from a vacuum cleaner, RPLIDAR C1). It weighs 100 to 200
  g and has a motor of its own; the head turns anyway, and one point at the height of the tower is
  enough.
- **Benewake TF02-Pro.** It sees a black partition up to 13.5 m, but it is 69 × 42 × 26 mm, 50 g,
  and three times as dear.

### The slip ring

- **The servo bus, the radar's UART and the barrel's signals through the ring.** Fast signals of
  3.3 V on sliding contacts catch noise; a board on the head keeps them there.
- **CAN across.** Two circuits only, but with two processors there is no bus to share; RS-485
  in full duplex on four circuits leaves eight for the current all the same.
- **I3C across.** A bus for short runs on a board, not for sliding contacts.
- **THVD1420.** Half duplex only: one pair that switches its direction.
- **A slip ring with a hole on the axis.** Large and dear; the servo of the turning drives the
  turning part from the base, and a plain capsule sits on the axis.

### The processors

- **The suit's STM32H563VGT6.** It would do: in a usual game the work takes 5 % of it, 64 % at the
  very most ([`calc/load.py`](calc/load.py)). But for some 1.70 USD more a piece STM32H743VIT6 has
  2.7 times the strength (1027 DMIPS to 375, ST, DS12110 Rev 7 and DS14258 Rev 6, the first pages)
  and twice the flash, and the tower may still grow.
- **STM32H7A3VIT6.** The same core at 280 MHz, 599 DMIPS (DS13195 Rev 8, the first page), for 26
  USD.
- **An ESP32.** Strong enough, but its Wi-Fi is not needed here: UWB talks to the outside.
- **The first program of the head through the ring,** by ST's own bootloader, which speaks by UART
  too. Its pin BOOT0 would have to be held high on the head, so the head would be open all the same.
- **Six bare pads for the first program,** Tag-Connect's TC2030-NL. They need no part, but their
  cable is held on them by hand, and its six wires leave none for the resistor that tells the
  programmer what the board allows.

### The barrel

- **Both paths of light fitted side by side.** Worth it only if the tower is built before the game
  decides who shines, or serves arenas of both kinds; the pads for both do the same for a few
  crowns.

### The servos

- **A fuse that melts.** It says nothing, somebody has to come and change it, and from a battery
  nearly empty a stalled servo takes too little to blow it soon.
- **TPS25961, the fuse of the suit's branches.** It gives 2 A at the most and lets no start through.
- **A branch for the servos past the charger,** so that they could not overload it. With their fuses
  it is enough as it is: a tower that goes dark is jammed.
- **A converter to 12 V for the servos.** Straight from the battery with thick wires is simpler.
- **Feetech STS3215.** 30 kg·cm stalled at 12 V; the STS3250 gives 50 for a little more.
- **Dynamixel XM430-W350.** 10 to 14.8 V and 4.1 N·m, but over 7 000 CZK a piece.
- **CubeMars G30, a gimbal motor.** 0.08 N·m, too weak for its price, and it needs a driver of
  its own.
- **Four LiFePO4 cells.** Full they give 14.6 V, more than the STS3250's 12 V.

### The cover

- **2 mm of plastic.** Strong and easy to print, but it sends a fifth of the radar's signal back.

### The beacon

- **The white light of the explosives,** 32 LEDs with a chip that holds their current. One LED
  straight from the processor is enough to show where the tower stands.

### The battery

- **A USB connector of its own on the base.** The magnetic connector charges and carries USB.
- **One big transistor in place of two small ones.** AON6512 has 1.7 mΩ and would do, but it costs
  0.52 USD and two AON7544 0.21, and those are in all the other things.
- **Fastons on the board.** They hold so fast that pulling them off breaks the board.

## Power

- **A circuit of its own for guns and grenades,** with one cell. Two circuits mean two programs and
  two ways to repair; one is enough.
- **Flat cells.** They swell more easily.
- **Cells 14500 for the guns and the explosives.** 0.6 Ah, and most of their makers give 0.25 to 0.6
  A where the white flash takes 1.6. An 18650 holds three times as much, gives 6 A and costs less;
  two of them take the room of a pistol's magazine.
- **Molex Picoflex at the cells.** The suit's cables have the same, so the cells could be put into a
  wrong board and burn it.
- **A main switch between the cells and the guard.** It would have to have two poles, for the plus
  and for the middle of the cells: with the plus alone cut, the lower cell still hangs on the guard
  by the wire from the middle, and could run down through it. One more part to break, and the cells
  on their connector come out anyway.
- **The charger on the belt.** The supply, the USB data and the charger's I2C would all have to go
  by the belt's cable; so it carries only the cells' supply and the guard's two wires.
- **A switching converter for the motor.** A coil and more parts to save some 30 mA for the moment
  that the motor shakes; an LDO of the family that is there already does it.
- **A transistor for the motor.** The LDO's own pin switches it.
- **A chip for the button and the tester's LEDs.** The guard of the cells has pins for both.
- **The 5.0 V on all the time.** The resistors of the gate alone would take some 50 µA, and the
  processor would have to look for the cable by itself.
- **The guard's button wired to the processor too,** for an order by several quick presses for
  example. Between its short looks the guard holds that pin at ground (its sheet, 6.1 and
  9.2.2.2.3), so the processor would see the button always pressed.
- **The button blocked or read by the processor,** so that nobody switches a thing off in passing.
  It takes parts, a wire more in the suit and a program; [a hidden
  one](POWER.md#the-guard-and-the-button) takes nothing.
- **A USB socket in every case.** An open hole takes dust; the magnetic connector is a closed face.
- **5 V before the regulators of the helmet and the wrists.** Twice the heat in their regulators
  than from 4 V.

## Suit

- **RS-485 for the data inside the suit.** Over 1.5 m and from one battery plain wires do; it is a
  chip more at both ends of every cable. Only [the PPS](suit/main-unit/README.md#the-links) goes so,
  for it is one signal for all.
- **Buffers for the PPS,** two SN74LVC3G17 in the main unit, with a wire to every unit. One pair by
  RS-485 reaches all the parts at once.
- **The PPS given on by the processor.** The pair does it without a program, and all have the same
  signal.
- **The radio of a wrist and that of the helmet straight at the main unit,** by cables of their own.
  They hang on the processor of their part, so a part has one link.
- **4 V from the main unit to the arms.** Their cable would differ from the others, and in another's
  connector a board would burn.
- **The legs' sensors or lights straight from the back.** Many wires across the hip and the knee; a
  processor on each leg needs one cable.
- **A second cable to the helmet,** for its motor and lights straight from the main unit. The neck
  moves the most, and two cables are twice the wires that break there.
- **The supply of a part by two pairs.** The data and the PPS need the wires.
- **Cable for walls,** with solid wires. Too thick for Picoflex, which takes an insulation of 1.00
  mm at most.
- **A light sensor on every gun.** The helmet's one is enough, its value goes to the gun by radio.

## Arena

- **A switch with Wi-Fi in it.** MikroTik's
  [CRS418](https://servethehome.com/mikrotik-crs418-8p-8g-2s5axq2axq-rm-review-the-all-in-one-poe-switch-router-with-wifi-6)
  feeds eight ports, too few for our anchors. A Wi-Fi point on a free port does the same.

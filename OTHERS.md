# Lampyris, the laser game — how others do it

Back to [Lampyris](README.md). Read from the makers' pages, manuals, patents and application
notes. The numbers are the makers' claims; nothing of it is measured by us. What could not be
opened is said so.

## Who has put together something like it

**First we designed the game and only then looked whether somebody makes it already, not the other
way round.** So nobody in this table inspired us: we found them when the design was already drawn.
How the usual laser games are made we read while designing, and it stands [lower on this
page](#who-shines).

**The whole was found with nobody,** only its pieces, each with somebody else. Under the table is a
short account of each and where to read the rest.

Reddit and the patent offices of China, Korea and Japan were not searched, and the patents are not
judged here by law. The prices are those of the makers, without a tax.

| who | where from | what it does | for how much |
|---|---|---|---|
| [a thesis of Brno](#uwb-in-a-laser-arena-a-thesis-from-brno) with the laser arena in Písek | Czech Republic, 2025 | the players' places in an arena by UWB | a study |
| [Ubisense and DSCI](#uwb-and-hits-together-the-us-army) for the army | USA, 2005 | the place by UWB and the hits together | not told |
| [Cubic](#the-target-shines-and-the-weapon-reads-cubic) | USA, 2019 | the target shines and the weapon reads | a patent only |
| [SureFire](#every-light-at-its-own-frequency-surefire) | USA, 2011 | every light at its own frequency | an application only |
| [Krauss-Maffei](#lights-one-after-another-by-radio-krauss-maffei) | Germany, 1984 | lights one after another by radio | an application only |
| [Laser Ammo](#parts-of-the-body-on-sale) | USA, its laser from Israel | 6 sensors for the head, the body and the limbs | 1 500 USD a set |
| [Mingxin](#parts-of-the-body-on-sale) | China | 30 receivers in 10 parts of the body | not told |
| [Boyu](#parts-of-the-body-on-sale) | China | 36 receivers over the body | not told |
| [Laserwar](#a-mine-that-hits-by-light-laserwar-cerberus) | Russia | a mine that hits by light; vests and guns | a vest 14 700 to 19 200 roubles, a gun mostly 28 000 to 63 000; the mine is not in the price list |
| [Serious Simulations](#a-grenade-that-knows-a-cover-serious-simulations) | USA | a training grenade and mines that know a cover | not told |
| [LasersAndLogic](#a-tower-that-shoots-by-itself-lasersandlogic) | GitHub, 2013 | a tower that shoots by itself | a hobby, not finished |
| [open-laser-tag](#open-designs) | GitHub | a gun with an ESP32 and a game in the phone | free, GPL-3.0 |
| [OpenLaserTag](#open-designs) | GitHub | a gun with an Arduino and a vest | no licence, not finished |

### UWB in a laser arena: a thesis from Brno

[A master's thesis][brno] of Brno University of Technology from 2025, written in Czech, made
together with the laser arena in Písek. It is the nearest to ours.

- **What it wants:** to see the players live on a map, to replay a game and to see where people
  stand and run, over the LaserMaxx system that the arena has already.
- **How:** a module DWM1001C on the vest sends a short message, the anchors on the ceiling note when
  it came and a server counts the place from the differences, as ours does. The anchors keep one
  clock by radio alone; one leads, others pass its time on. They have a cable for the data and the
  supply.
- **What came of it:** tried in a part of the arena with four anchors 2.5 m high and one tag. The
  place was off by 1 to 3 m and drifted to one side although the tag lay still. Its author says that
  it is not tuned yet, and suspects the prototypes on breadboards, the delays of the antennas and
  the clocks of the anchors.
- **Its advice for hanging anchors:** all at one height, above the players, seeing each other, 50 cm
  from walls and from the ceiling and never under 15, at least 3 m apart. For the whole arena 45 of
  them are drawn, and it thinks that half might do.
- **It also tells** of an arena in Brno, closed now, that had a bought-in system of finding players
  joined to its Laser Starter, and that the maker of that is working on one of his own.

### UWB and hits together: the US Army

[Fort Benning, 2005][benning]. Soldiers in training wore tags of Ubisense in the houses and GPS
outside, and the classic MILES lasers on their rifles.

- The place was known to about 30 cm. It was joined to the hits by the time, and the whole fight was
  then played again in 3D.
- **UWB went through the walls,** so the room was not certain. Infrared lamps over the doors and a
  receiver on the vest told it.
- When the power of the tags was raised because of concrete walls, reflections began to spoil it,
  and they had to be filtered.

### The target shines and the weapon reads: Cubic

[The patent US12078454B2][cubic], asked for in 2019 and in force. Training without lasers:

- A beacon on the target blinks in ultraviolet or infrared and a camera on the weapon reads it, so
  the weapon knows whom it aims at and where he is.
- From the place and the tilt of the weapon it is calculated where a real bullet would fall.
- **Against ours:** the way of the light is the same as when our suit shines. We have no camera and
  calculate no flight of a bullet. No product was found.

### Every light at its own frequency: SureFire

[An application from 2011][surefire], withdrawn in Europe.

- Lights on the target each blink at a frequency of their own, from some 11 kHz up by 0.1, and a
  sensor behind a lens on the weapon measures at which angle it sees each of them.
- So it knows where the barrel points against the whole figure, and can tell a hundred lights apart.
- **Against ours:** no common time is needed, but all the lights shine at once, and for 56 players
  with seven parts each there would have to be 392 frequencies.

### Lights one after another by radio: Krauss-Maffei

[An application from 1984][krauss], withdrawn. Training of tanks:

- Every vehicle flashes in infrared, only one at a time, and the order is given by radio from a
  command post. Cameras on the others run in step with it, so the picture in which the flash is
  tells whose it is.
- It even proposes that the front, the side and the rear flash at different times, so that it is
  known which side is seen.
- **Against ours:** the same thought as our windows in the light, forty years older.

### Parts of the body on sale

- **[Shot Body System of Laser Ammo][ammo]:** six sensors that are clipped on the clothes, on the
  head, the body and the limbs. Each shows by a colour who hit it, up to 30 m, and it is set after
  how many hits it is over. Meant for the police and guards. **1 500 USD for a set** with the laser
  for the gun, 7 312 for five and 14 250 for ten; the terminal for setting it another 1 500.
- **[Mingxin][mingxin]** from Beijing: 30 receivers in ten parts of the body, the place by BeiDou
  and GPS, up to a thousand people. No price is given.
- **[Boyu][boyu]** from China: 36 receivers on the head, the chest, the belly, the back, the arms
  and the thighs. No price either.
- **For comparison, [an ordinary vest of Laserwar][lwprice]** has eight sensors and costs 14 700 to
  19 200 roubles, and its guns mostly 28 000 to 63 000 (the price list of 2025).

### A mine that hits by light: Laserwar Cerberus

[A mine for laser tag][cerber], from 2017, Russian.

- It feels movement at 3 m by itself and hits by infrared up to 12 m. It can be shot to pieces, and
  another mine or a grenade beside it sets it off.
- It weighs 580 g, is 21 × 15 × 8 cm and lasts 36 hours. Its team and its player are set by shooting
  at it.
- It is not in the price list of 2025.

### A grenade that knows a cover: Serious Simulations

[Training grenades and mines][serious] for the US Army.

- A real pin, lever and delay of 4 to 5.5 s, and foam round the electronics. On going off it flashes
  and beeps.
- It tells by itself how far everybody was and whether there was a wall between them, or only a
  bush. How it does it, the brochure does not say. A Claymore that hits to one side goes the same
  way.
- No price is given.

### A tower that shoots by itself: LasersAndLogic

[A hobby project on GitHub][logic] from 2013.

- A turret with three ultrasonic sensors finds a player, turns to him and shoots in infrared. It has
  50 lives, and shot down it is out for a minute.
- Its program is not finished. A tower with a radar was not found with anybody.

### Open designs

- **[open-laser-tag][open1]:** a gun with an ESP32, one infrared LED, a receiver and a power bank, a
  game by a phone over Bluetooth. Licence GPL-3.0.
- **[OpenLaserTag][open2]:** an Arduino in a gun, receivers on a vest and a phone that runs the game
  by a file of rules. Not finished, no licence found.
- Neither has UWB, limbs, or a suit that shines.

## Who shines

| | the gun shines | the suit shines |
|---|---|---|
| arenas | 10: Zone, Delta Strike, LaserMaxx, Lasertron, Laser Quest, Q-Zar, Darklight, LaserBlast, Lazer Zone, Laser Game Evolution | 2: Laserforce, Photon |
| outdoor, toys, hobby, military | 23: Laserwar, Netronic, iCombat, Battle Company, Laser Tag Pro, Intager, Lazer Tag, Nerf, Recoil, MilesTag, MILES and others | none |

- **Laserforce** calls itself one of the only makers whose suit shines ([its FAQ][lf]). Its gun
  has a receiver behind a lens; "2.5x, 41 mm from the sensor" stands only in a search excerpt of
  its manual, which could not be opened.
- **Zone:** "an emitter (in phaser) and receptors (in vest and phaser)" ([the manual of Helios
  CE][zone], page 14).

## How exact

- **No arena gives a spot, a divergence, a lens or a code.** There are claims only, such as
  LaserMaxx's "100% accuracy on 35 meters" ([its FAQ][lmx]).
- **A gun with an LED:** Laserwar's Focus has a spot of 22 cm at 10 m ([Laserwar][focus]), a hobby
  tube 15 cm at 10 m ([Tindie][tube]). Our tube comes to 22 cm at 10 m, as [the
  guns](guns/README.md#the-two-lenses) have it.
- **MILES** ([the specification of 2010][miles]): at half the range a hit lies between a circle of
  0.2 m and 1.5 × 2.5 m, and 90 to 95 % of single shots are paired up to nine tenths of the range.
- **Which part counts when several sensors see a shot,** nobody says: all that saw it answer. Only
  [JAYCOR's patent][jaycor] has 7 zones in front and 7 behind, with a circuit that picks one.

## Near shots

A narrow beam passes between the sensors from near. Netronic's [Glock-19][glock] has a wide
emitter for 5 to 7 m beside the narrow one, [Intager][intager] a second, wider tube, [Delta
Strike][delta] a narrow and a wide beam to choose from. The small lens of our tube does the same.

## Parts of the body

No arena has arms or legs, only training and the games outdoors:

- **Arms:** [Netronic's Tactical vest][vests] and [Oerlikon's patent][oerlikon], two detectors on
  each arm.
- **Arms and legs:** [Laser Ammo][ammo] sells six sensors that are clipped on the head, the body and
  the limbs; [Mingxin][mingxin] tells ten parts of the body by 30 receivers; [Boyu][boyu] has 36
  receivers on the head, the chest, the belly, the back, the arms and the thighs. Diehl's patent
  EP0504690A1 has legs too.
- **162 sensors, or a light from every part of the body,** was found with nobody.

## Reflections and the sun

- **Hits off walls and mirrors** are known everywhere ([Netronic][bounce]). The cures: less power
  ([Laserwar][xgen] sets 1 to 100 %), fewer receivers, a narrower aperture.
- **The sun about halves the range:** Laserwar measured 220 m against 440 m in the shade, and 360
  against 610 ([Laserwar][prism]). A build with a bare TSOP falls from 40 m to a few metres
  ([LZRTag][lzr]).

## In plastic

- **Nobody casts a sensor or an LED in resin.** Boards lie between plates under clear covers
  ([Zone][zone], [Laser Quest][lq]), sensors under clear domes ([Darklight][blob]) or in bodies of
  polycarbonate ([Netronic][band]).
- **The makers of LEDs forbid covering the face:** potting "shall not cover the top surface of the
  LEDs" ([Broadcom AN100][bc], page 3); no coating on the lens ([Cree CLD-AP63][cree]).
- **Clear polyurethane over a white LED** takes 7 % at 2 mm, 17 % at 4 mm, 40 % at 8 mm
  ([Electrolube][elube], the chart on page 8).
- **Reckoned from the refraction,** index 1.5: of the light of an LED under a flat clear layer 40 %
  leaves at once and the rest runs sideways; with a white base 73 to 87 % leave; from air through
  a thin cover over a white base 84 to 98 %.
- **The plastic itself takes little at 940 nm:** PMMA passes 94 %, polycarbonate 85 to 88 % ([ST
  AN5231][st], 5.2.1). A plastic white with TiO2 passes only 27 % at 0.8 µm ([Laser Focus
  World][lfw]). So white belongs under the LEDs, not over them.
- **A matt acrylic made for lamps** passes 72 to 92 %, by how far it scatters ([ACRYLITE
  Satinice][satin], 2 mm, visible light).
- **A receiver behind a window** ([Vishay 80075][v80075], Rev. 1.7): 8 % are lost by reflection,
  11 to 16 % of the signal at 1 to 3 mm; it is made for ±50°; the window is a = 5 mm + 2 d
  tan(φ/2) wide ([Vishay 82758][v82758]). Of potting a receiver no maker says anything. A resin of
  the same index would cancel the lens of its case, so air stays before it.
- **Markers of motion capture:** the LED in a chamber of air under a dome, the sealant kept off
  the dome ([US11508081B2][mocap]).

## Black and camouflage

- **A black plastic for the windows of remote controls** passes some 90 % at 940 nm, at 1 mm and
  at 4 mm: Makrolon 2407 971000 ([Vishay 80582][v80582], Fig. 1 and 2).
- **Carbon black absorbs infrared.** Perylene black, Paliogen and Lumogen Black, lets it through
  and reflects only with something white under it ([BASF][basf]).
- **A black that reflects infrared itself:** oxides of chromium and iron, Sicopal Black and
  Shepherd's 10C909. 30 % of the sun's radiation against under 5 % of carbon black ([BASF][basf]);
  up to 85 % of the near infrared over white ([LBNL][lbnl]). No figure for 940 nm was found.

What can be bought for a cover that is black to the eye:

| what | passes | source |
|---|---|---|
| LUXACRYL-IR 1698, cast acrylic, 0.5 to 3 mm, sheets of 850 × 850 mm, ttv in Germany | some 94 % at 940 nm, nothing under 660 nm | [ttv][ttv], sheets of 30.04.2009 |
| Makrofol ST342 and ST362, black polycarbonate film of 0.25 to 0.5 mm, made to be formed by heat | 87 to 89 % at 905 nm | [Covestro][makrofol], 2024 |
| a black screen ink on the inside of a clear shell | 81 % in one pass (Teikoku IRK-HF40908, at 850 nm) to 98 % (artience SSIPBLACK, at 905 nm) | [patent][teikoku], [artience][artience] |
| PLA for printers sold as passing infrared, 1 mm | some 45 % | [MIT][irpla] |
| ordinary black filament, 2 mm | nothing | [Hamp and others][hamp] |

- **Colours of a camouflage:** perylene black and phthalocyanine green and blue pass the near
  infrared; red and brown oxides of iron and the green oxide of chromium scatter it back; carbon
  black, the black oxide of iron and iron blue absorb it ([LBNL][colours], slides 12 and 13).
- **Military cloth with a finish for infrared** is of no use: its brown patches reflect 6 to 24 %
  and its black ones 4 to 10 % ([Rubežienė and others][cloth], table 2).
- **Any cloth over the plates** takes a half to two thirds by scattering: a receiver behind the
  cloth of a loudspeaker reaches 28 ft in place of 40 ([its maker][grille]).
- **Not found:** a foil of camouflage or a spray measured in infrared, and a shop in the Czech
  Republic.

[lf]: https://laserforcetag.com/faqs
[zone]: https://grafe-auction-files.s3.us-west-2.amazonaws.com/auctions/851/Lot%20216%20Laser%20Tag.pdf
[lmx]: https://lasermaxx.com/en/faq/
[focus]: https://laserwar.com/innovations/lasertag-focus-optics
[prism]: https://laserwar.com/innovations/lasertag-prism-optics
[xgen]: https://laserwar.com/innovations/laserwar-x-generation
[tube]: https://www.tindie.com/products/fuzzystudio/infrared-cannon-for-laser-tag-projects/
[miles]: https://imlive.s3.amazonaws.com/Federal%20Government/ID38177464704963220245849170863543704745/Attachment%203_PRF-PT-00434B_MILES_IWS_Specification_26_Mar_2010%28redacted%29....pdf
[jaycor]: https://patents.google.com/patent/US4487583A/en
[glock]: https://lasertag.net/laser-tag-guns/glock-19
[intager]: https://intager.com/laser-tag-equipment/raptor3-laser-tag-gun/
[delta]: https://www.deltastrike.com/en-GB/laser-tag-equipment/phaser-vest
[vests]: https://lasertag.net/outdoor-laser-tag/sensors
[band]: https://lasertag.net/laser-tag-sensors/netronic-headband
[oerlikon]: https://patents.google.com/patent/US5742251A/en
[bounce]: https://lasertag.net/blog/how-troubleshoot-common-laser-tag-system-issues-using-built-diagnostics
[lzr]: https://hackaday.io/project/160804-lzrtag-flexible-diy-lasertag
[lq]: https://en.wikipedia.org/wiki/Laser_Quest
[blob]: https://www.darklightlasertag.com/blob
[bc]: https://docs.broadcom.com/doc/LED-Signage-AN
[cree]: https://downloads.cree-led.com/files/da/x/XLamp-Chemical-Compatibility.pdf
[elube]: https://res.cloudinary.com/electrolube/image/upload/v1573040268/ELCAT_LED_GB4_atm9al.pdf
[st]: https://cdn.sparkfun.com/assets/learn_tutorials/7/8/4/an5231-cover-window-guidelines-for-the-vl53l1x-longdistance-ranging-timeofflight-sensor-stmicroelectronics.pdf
[lfw]: https://www.laserfocusworld.com/industrial-laser-solutions/article/14216422/laser-welding-of-white-polymer-components
[satin]: https://cdn.shopify.com/s/files/1/0325/6857/3996/files/3954-NEW-ACRYLITE_Satinice_Light_Diffusing_Acrylic_for_Backlighting.pdf
[v80075]: https://www.vishay.com/docs/80075/mechnote.pdf
[v82758]: https://www.vishay.com/docs/82758/windowsizemold.pdf
[v80582]: https://www.vishay.com/docs/80582/windowmaterialforproximityreflectivesensors.pdf
[mocap]: https://patents.google.com/patent/US11508081B2/en
[basf]: https://aerospace.basf.com/heat-reflective-cool-pigments.html
[lbnl]: https://coolcolors.lbl.gov/LBNL-Pigment-Database/assets/LBNL-commentary/black+brown.pdf
[ttv]: https://www.go-ttv.com/materials/acrylic/luxacryl-ir/
[makrofol]: https://solutions.covestro.com/-/media/covestro/solution-center/story/brochures/makrofol_st_automotive_flyer_en_digital.pdf
[teikoku]: https://patents.google.com/patent/US9864119B2/en
[artience]: https://www.artiencegroup.com/en/products/functional-inks/optical-control/black-inks.html
[irpla]: https://hcie.csail.mit.edu/research/infraredtags/infraredtags.html
[hamp]: https://opg.optica.org/ao/abstract.cfm?uri=ao-60-22-6573
[colours]: https://www.epa.gov/sites/production/files/2014-07/documents/epa-hi-call-levinson-pigments02.pdf
[cloth]: https://epubl.ktu.edu/object/elaba:5826887/5826887.pdf
[grille]: https://www.snapav.com/shop/en/snapav/infrared/ee-ir-rcvr-sm
[brno]: https://www.vut.cz/en/students/final-thesis/detail/165052
[benning]: https://www.rfidjournal.com/news/u-s-army-uses-uwb-to-track-trainees/78938/
[cubic]: https://patents.google.com/patent/US12078454B2/en
[surefire]: https://patents.google.com/patent/EP2780662A1/en
[krauss]: https://patents.google.com/patent/EP0154809A1/de
[ammo]: https://www.laserammo.com/store/Tactical-Training/Tactical-Training/Shot-Body-System
[mingxin]: https://chnmxkj.com/case_detail?product_id=123
[boyu]: https://www.boyuchina.com.cn/products_details/44.html
[cerber]: https://laserwar.ru/news/lazertag-mina-cerber-nikogo-ne-poschadit_1195/
[serious]: https://serioussimulations.com/wp-content/uploads/2025/12/Sim-Grenades-and-Mines-brochure-Nov-2025.pdf
[logic]: https://github.com/SuddenDeathMelee/LasersAndLogic
[open1]: https://github.com/open-laser-tag/tagger
[open2]: https://github.com/lucullusTheOnly/OpenLaserTag
[lwprice]: https://laserwar.ru/storage/pdfprice/pricelist.pdf

# Lampyris, the laser game — the parts

**The parts chosen, what each is for, and its sheet.** Back to [Lampyris](README.md).

The numbers in the second column are JLCPCB's. Every board comes fitted from its maker; by hand only
wires are soldered to it.

## Processors and radio

| part | JLCPCB | what for | source |
|---|---|---|---|
| STM32H563VGT6 | C18221950 | the main unit | [sheet](https://www.st.com/resource/en/datasheet/stm32h563vg.pdf), [bootloader](https://www.st.com/resource/en/application_note/an5959-migrating-within-the-stm32h5-mcus-stmicroelectronics.pdf) |
| STM32H523RET6 | C22456086 | the board of [a part of the body](suit/README.md#the-board-of-a-part), seven pieces | [sheet](https://www.st.com/resource/en/datasheet/stm32h523re.pdf), DS14540 |
| THVD1424RGTR | C5359161 | RS-485: [the PPS of the suit](suit/main-unit/README.md#the-links), eight pieces, and across the ring of the tower | [sheet](https://www.ti.com/lit/pdf/SLLSFQ4) |
| crystal 16 MHz | C13738 | its clock, one a piece | [page](https://jlcpcb.com/partdetail/C13738) |
| Ebyte E73-2G4M08S1C | C356849 | the wrist, the radio of an arm; nRF52840 | [manual](https://www.rcscomponents.kiev.ua/datasheets/e73-2g4m08s1c_usermanual_v1_9.pdf) |
| Insight SiP ISP3080-UX | C40602885 | UWB and the processor: helmet, guns, explosives, hand transmitter, flag, tower, anchor; nRF52833, both antennas, EU declaration TR240802; [bought at Mouser](#what-it-costs), not at JLCPCB | [maker](https://insightsip.com/uwb-and-aoa-bluetooth-modules/isp3080-ux/), [sheet](https://www.mouser.com/datasheet/3/1572/1/isp_uwb_DS3080.pdf) |
| u-blox DAN-F10N | – | [GPS](suit/helmet/README.md#gps-for-playing-outdoors) of the helmet and the anchor, only outdoors; its antenna on itself; not found at JLCPCB, some 17 USD at [Future](https://www.futureelectronics.com/p/semiconductors--wireless-rf--rf-modules-solutions--gps/dan-f10n-00b-u-blox-5204624) | [sheet](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf), [integration manual](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_IntegrationManual_UBXDOC-963802114-13252.pdf) |
| MinewSemi MS01SF17 | C49827352 | the spare for it, with other pads; it brings no USB out, and no EU declaration of it was found | [sheet](https://store.minewsemi.com/wp-content/uploads/2024/03/MS01SF1-DW3120_Datasheet_K_EN.pdf) |
| Olimex ESP32-POE-IND | – | the anchor | [page](https://www.olimex.com/Products/IoT/ESP32/ESP32-POE-IND/) |

## Light

| part | JLCPCB | what for | source |
|---|---|---|---|
| Vishay TSDP34156 | C511551 | the suit's sensor, in the [plates](suit/README.md#the-armour), 162 together, and 16 in [the target ring](tower/README.md#the-target-ring) of the tower: it sees the guns, if they shine, and the blasts | [sheet](https://www.vishay.com/docs/82667/tsdp341.pdf) |
| ams OSRAM SFH 4240-Z | C2900322 | the [blast](explosives/README.md#whom-it-hits) of the explosives, infrared: 33, [eleven rows of three at 200 mA](explosives/README.md#whom-it-hits); 940 nm, 55 mW at 100 mA, it switches in 12 ns; also the spare for SFH 4725AS, with other pads | [sheet](https://jlcpcb.com/partdetail/C2900322) |
| AO3400A | C20917 | the switch of an infrared light: the explosives, a gun that shines, a suit that shines | [sheet](http://www.aosmd.com/pdfs/datasheet/AO3400A.pdf) |
| MCP4017, 10 kΩ | C48820138 | sets how strongly an infrared light shines: the explosives, a gun that shines | [sheet](https://ww1.microchip.com/downloads/en/DeviceDoc/22147a.pdf) |
| HL-AM-2835H421W-S1-08-HR3, 5000 K | C210317 | the white flash of the explosives, the glow of the [flag](flag/README.md), the [beacon](tower/README.md#the-beacon) of the tower; any white 2835 of 60 mA does | [sheet](https://jlcpcb.com/partdetail/C210317) |
| Samsung LM281B+ Pro, 5000 K: SPMWH1228MD5WAR0VL or SPMWH1228FD5WAR0VG | – | a candidate for the white flash: it bears 200 or 300 mA for good, and at 65 mA it gives some 38 or 34 lm | VG's sheet, Rev. 1.0 of 25 Feb 2021; VL's own is not read: its current is from the sister rank VK, its light from Samsung's catalogue |
| AL8843SP-13 | C507866 | holds the current of the white flash | [sheet](https://jlcpcb.com/partdetail/C507866) |
| SS34 | C8678 | its diode | [page](https://jlcpcb.com/partdetail/C8678) |
| LTR-329ALS-01 | C284894 | the light round about: helmet, explosives, flag, tower | [page](https://jlcpcb.com/partdetail/C284894) |
| TMP1075DGKR | C2864807 | the [thermometer](PRINCIPLE.md#the-thermometer): helmet; optional in the guns, the explosives and the tower | [sheet](https://www.ti.com/lit/ds/symlink/tmp1075.pdf) |

**Only if [the light](README.md) comes out so,** which is not decided:

| part | JLCPCB | what for | source |
|---|---|---|---|
| ams OSRAM SFH 4725AS A01 | C2900419 | the light of a gun, if the gun shines; 10 Ω before it | [sheet](https://jlcpcb.com/partdetail/C2900419) |
| STM32H523CCU6 | C23898421 | reads the light in the [head of a gun](guns/README.md#the-head), if the suit shines; 7 × 7 mm; its spare is STM32H523RET6 | [sheet](https://www.st.com/resource/en/datasheet/stm32h523re.pdf), DS14540 |
| TI ADS8864IDGSR | C2670121 | the converter of that head, 16 bits, 400 000 a second; the type is not agreed | [sheet](https://www.ti.com/lit/ds/symlink/ads8864.pdf), SBAS572B |
| Commonlands CBP940 | – | a filter of 940 nm before the hole of that head, 10 mm across, some 80 nm wide, 9 USD; not agreed | [page](https://commonlands.com/products/940nm-bandpass-filter) |
| two whole lenses of clear acrylic | – | the tube of a gun, whoever shines: 34.5 mm across with a focal length of 106 mm, 16.5 mm with 65 mm; [three other pairs](guns/README.md#which-lenses) | [front](https://pgi-shop.de/en/acrylic-lens-oe-34.5-mm-f-106-mm/), [small](https://pgi-shop.de/acrylglas-linse-oe-16-5-mm-f-65-mm/) |
| Vishay VBPW34FAS | C413453 | the PIN photodiode of a gun, if the suit shines: 7.5 mm² with a filter in itself, 780 to 1050 nm; at 940 nm it gives its best | [sheet](https://www.vishay.com/docs/81127/vbpw34fa.pdf), Rev. 1.3, page 1 and Fig. 6 |
| TI OPA2365 | – | its amplifier, two in one case | [sheet](https://www.ti.com/lit/ds/symlink/opa365.pdf), Rev. G |
| infrared strip of 940 nm, 2835, 8 mm wide, for 12 V: 120 LEDs a metre with 330 Ω, or 240 with 470 Ω | – | on the edges of the plates, if the suit shines: three rolls of 5 m on a middling suit, 30 or 51 USD each; [what speaks for which](suit/README.md#the-armour), and for one made to measure with XL-2835IR-T202, C5221243 | [120](https://www.superlightingled.com/850nm-security-near-infrared-flood-light-strip-600led-2835-ir-tape-p-7088.html), headed 850 nm, 940 is chosen there; [240](https://www.superlightingled.com/high-ir-emittance-smd2835-940nm-ir-led-strip-light-p-7253.html) |
| UCC27517DBVR | C99395 | the driver of every AO3400A: the strips of a suit that shines, one on a part, with a second TPS62933; the explosives, a gun that shines, the barrel of the tower; the code goes to IN+, IN− to the ground, 1 µF at its supply | [page](https://jlcpcb.com/partdetail/C99395) |

**TSDP34156 is read at [9520 Bd](PRINCIPLE.md#the-code-in-the-light),** which is to be tried. A bit
has 6 periods of the carrier, the least that the sensor bears; its maker [lists it for 9600
Bd](sheets/README.md) so. That makes the carrier 57.1 kHz, 0.8 % beside the 57.6 that the sensor is
tuned to; it hears a band of some 8 kHz, so it does not matter. For good it takes 7777 bits a second
by its sheet; more than that it would get only if nearly everybody shone at it in every turn. Should
9520 not do, eight periods a bit are 7168 Bd and 64 windows: only the programs change.

## Power

| part | JLCPCB | what for | source |
|---|---|---|---|
| BQ25798 | C2876593 | the charger | [sheet](https://www.ti.com/lit/ds/symlink/bq25798.pdf) |
| BQ40Z50-R2 | C2845123 | the guard of the cells | [sheet](https://www.ti.com/lit/ds/symlink/bq40z50-r2.pdf), [manual](https://www.ti.com/lit/ug/sluubk0b/sluubk0b.pdf) |
| Littelfuse 0451005.MRL | C48467 | the fuse of the cells, 5 A, 6.1 × 2.7 mm; not in the tower | [sheet](https://jlcpcb.com/partdetail/C48467) |
| AON7544 | C315567 | its two transistors, in the tower four | [sheet](https://jlcpcb.com/partdetail/C315567) |
| TPS62933 | C3200405 | every switching converter | [sheet](https://www.ti.com/lit/ds/symlink/tps62933.pdf) |
| TPS25961 | C5571272 | the electronic fuses of the suit's branches | [sheet](https://www.ti.com/lit/ds/symlink/tps25961.pdf) |
| TPS70950 | C96028 | 5.0 V for the USB of the ISP3080-UX | [sheet](https://www.ti.com/lit/ds/symlink/tps709.pdf) |
| B5819W | C8598 | the diode at the motor | [page](https://jlcpcb.com/partdetail/C8598) |
| TPS7A2033 | C2862740 | 3.3 V for the chips, and one more piece for the motor | [sheet](https://www.ti.com/lit/ds/symlink/tps7a20.pdf) |
| NIV1161MTWTAG | C2902289 | the guard of the USB data | [sheet](https://www.onsemi.com/pdf/datasheet/niv1161-d.pdf) |
| thermistor 103AT-2, 10 kΩ | – | two on the cells of every device | named in the charger's sheet |
| SMF12A | C19077506 | takes the spikes on the supply | [page](https://jlcpcb.com/partdetail/C19077506) |

## Cells

All LiFePO4, 3.2 V, flat at both ends but the tower's. The currents are what the makers give for
good.

| part | JLCPCB | what for | source |
|---|---|---|---|
| FBTECH IFR18650, 2000 mAh | – | the guns, the explosives, the hand transmitter, the flag; 6 A, 18.4 × 65.3 mm, 44 g; 45 CZK | [sheet](https://www.mivvyenergy.cz/en/index.php?controller=attachment&id_attachment=254), [shop](https://www.mivvyenergy.cz/en/battery-cells/cylindrical-cells/cell-lifepo4-2000mah-32v-fbtech-ifr18650.html) |
| FBTECH 26700, 5000 mAh | – | the suit; 15 A, 26.4 × 72 mm, 97 g; 99 CZK | [sheet](https://www.mivvyenergy.cz/en/index.php?controller=attachment&id_attachment=157), [shop](https://www.mivvyenergy.cz/en/battery-cells/cylindrical-cells/cell-lifepo4-5000mah-32v-fbtech-26700fs.html) |
| EVE C40, 20 Ah | – | the tower; 60 A, M6 threads at 6 Nm, 40.5 × 135 mm, 356 g; 299 CZK | [sheet](https://www.mivvyenergy.cz/en/index.php?controller=attachment&id_attachment=152), [shop](https://www.mivvyenergy.cz/en/battery-cells/cylindrical-cells/cell-lifepo4-20ah-32v-eve-c40-grade-a.html) |
| JGNE JGCFR26650-4500, 4.5 Ah | – | the spare for the suit's; 13.5 A by the shop, its sheet was not found | [shop](https://www.nkon.nl/en/jgne-26650-4500mah-13-5a-lifepo4-3-2v.html) |

## Connectors, cable, the rest

| part | JLCPCB | what for | source |
|---|---|---|---|
| Promax NF2347-05B, NC2347-05B | – | the magnetic connector and its cable | [Promax](https://promaxpogopin.com/magnetic-connectors/waterproof/) |
| Amass XT30U-F | C99102 | the current of the cells; in the tower the slip ring's; 15 A | [manual](https://www.rotorama.com/assets/docs/b44c1efac18d74bc06d6cbcc02bbcd47/45426-1/manual-xt30u-en.pdf) |
| Amass XT30U-M | C99101 | its other half | the same |
| JST XH, 4 contacts, B4B-XH-A | C144395 | on the board: the thin wires of the cells, in the tower RS-485 at the slip ring; 3 A | [sheet](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf) |
| JST XHP-4 with contacts SXH-001T-P0.6 | C144403, C140573 | its other half, on the wires | the same |
| KT-0603R, red LED | C2286 | shows the state: guns, explosives, hand transmitter, flag, the tower's base; the wrist, [whose hand it is](suit/arm/README.md#what-the-led-says) | [page](https://jlcpcb.com/partdetail/C2286) |
| KT-0805G, green LED | C2297 | the tester, five of them on the guard's own three pins | [page](https://jlcpcb.com/partdetail/C2297), [TI's board](https://www.ti.com/lit/ug/sluuav7c/sluuav7c.pdf) |
| JST GH, 2 contacts, SM02B-GHS-TB(LF)(SN) | C189893 | the wires to the switches of an explosive and the hand transmitter; it locks and fits into no other connector | [page](https://jlcpcb.com/partdetail/C189893) |
| JST GH, 6 contacts, SM06B-GHS-TB(LF)(SN) | C133065 | the wires between the UWB board of the helmet and [its GPS](suit/helmet/README.md#gps-for-playing-outdoors) | [page](https://jlcpcb.com/partdetail/C133065) |
| neodymium magnet, a cylinder of 6 × 6 mm | – | before the Hall sensors: the pins, the cord, the bolt, the flag's stand | [`calc/magnet.py`](calc/magnet.py) |
| JST GH, 8 contacts, SM08B-GHS-TB(LF)(SN) | C265111 | the first program, on every board with a processor | [sheet](https://www.farnell.com/datasheets/5438.pdf) |
| Molex Picoflex 90327-0308, 90814-0808 | C17451611, C17695965 | the suit's cables | [sheet](https://www.farnell.com/datasheets/5520.pdf) |
| Molex Picoflex 90327-0310, 90814-0810 | C392186, C588744 | the belt's cable | the same |
| patch cable AWG 26/7, insulation 0.9 mm | – | all the suit's cables | [one that fits](https://www.prysmian.com/sites/www.prysmian.com/files/media/documents/uc03u26p_e_0.pdf) |
| LCM1027A2445F | C2759984 | the motor of the guns, the explosives, the hand transmitter, the flag and of the head, the arms and the legs | [sheet](https://jlcpcb.com/partdetail/C2759984), [maker](https://leader-w.com/10mm-dc-brush-motor.html) |
| FUET-1230 | C391037 | the beeper of the explosives, the hand transmitter and the flag; piezo, 4 kHz, some 10 CZK | [page](https://jlcpcb.com/partdetail/C391037) |
| DRV5032ZEDBZR | C266118 | the Hall sensor that needs a strong magnet: the explosives' pins, the tripwire mine's cord, the sniper rifle's bolt, the flag in its stand | [sheet](https://www.ti.com/lit/ds/symlink/drv5032.pdf) |
| TP-Link TL-SG1218MP | – | the switch that feeds the anchors | [sheet](https://static.tp-link.com/upload/product-overview/2026/202609/20260924/TL-SG1218MP%28UN%295.0_datasheet.pdf) |
| cable of category 6 | – | from the switch to every anchor and to the server | – |
| Raspberry Pi 5, 8 GB | – | the server | [sheet](https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-product-brief.pdf) |

## The tower

Only what no other thing has; the figures are in [its datasheets](sheets/README.md).

| part | JLCPCB | what for | source |
|---|---|---|---|
| TI IWRL6432WMOD | not found there | the three radars in the base; whoever fits the board has to be sent them | [sheet](https://www.ti.com/lit/ds/symlink/iwrl6432wmod.pdf) |
| TI IWR6843ISK | – | the radar on the head | [guide](https://ti.com/lit/swru546) |
| Samtec QTH-030-01-L-D-A | C2843756 | the head's half of the connector of IWR6843ISK; some 150 CZK | [sheet](https://extranet.mandieselturbo.com/electronics/datasheets/Samtec/QTH%20Series/Old/QTH.pdf) |
| YDLIDAR SDM18 | – | the map of the partitions | [sheet](https://akizukidenshi.com/goodsaffix/YDLIDAR_SDM18.pdf) |
| Feetech STS3250, 1 : 345 | – | the two servos | [shop](https://www.welectron.com/Feetech-STS3250-Serial-Bus-Servo-12-V-50-kgcm) |
| slip ring of 22 mm, 12 circuits of 2 A, such as Adafruit 1196 | – | battery and RS-485 into the turning part | [page](https://www.adafruit.com/products/1196) |
| STM32H743VIT6 | C114409 | the base's processor and the head's | [sheet](https://datasheet.lcsc.com/datasheet/pdf/880ee2974c46763ce43da1468b8b0b74.pdf?productCode=C114409), DS12110 Rev 7 |
| Amass XT60-F | C98734 | the connector of the cells, their half; 30 A | [sheet](https://mrsdprojects.ri.cmu.edu/2025teamb/wp-content/uploads/sites/84/2025/05/xt60.pdf) |
| Amass XT60-M | C98733 | its other half | the same |
| JST XH, 5 contacts, B5B-XH-A | C157991 | on the board: the thin wires of the three cells | [sheet](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf) |
| JST XHP-5 with the same contacts | C144404 | its other half, on the cells | the same |
| TPS259461L | C3662776 | the electronic fuse of every servo and of the tower's head | [sheet](https://www.ti.com/lit/ds/symlink/tps25946.pdf) |

## The switches

**Any ordinary small one that closes when pressed does,** for the trigger, the safety, the selector,
the lever, the foot, the firing button and the button. It carries a quarter of a milliampere, so one
with gilded contacts lasts longer. Its shape comes with the case.

## Not chosen yet

The light: whether the guns shine or the suits. The cable of 17 wires between the pieces of an arm
or a leg and its connector, and that between the two boards of the head.

## What it costs

The parts of the lists for ten things at once, in CZK, without the boards, their fitting, the
cables, the cases and the light of the suit, the guns and the tower
([`calc/price.py`](calc/price.py)):

| thing | CZK |
|---|---|
| the whole suit: main unit 990, belt 350, head 670, chest and back 240 each, two arms 870, two legs 500 | 3 860 |
| a gun | 870 |
| a grenade, a mine or a charge | 1 420 to 1 500 |
| the hand transmitter | 860 |
| a [flag](flag/README.md) | 890 |
| [the tower](tower/README.md) | 13 000 |

- **ISP3080-UX is the dearest part of nearly everything:** some 380 CZK at Mouser, where it is
  bought and sent to the maker of the boards; at JLCPCB it costs 1 200. Its spare MS01SF17 is some
  310 at DigiKey.
- **An explosive costs so much by its 33 infrared LEDs,** some 500 CZK of it.
- **Guessed are** the magnetic connector, the thermistors and the switches.

**What of it goes where,** with the pieces, is a list in the folder of every thing, written by
[`tools/parts.py`](tools/parts.py), which takes the numbers from here.

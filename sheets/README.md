# The datasheets, and the figures taken from them

Those of [the tower](../tower/README.md), and the figures of the suit's and the guns' light and
processors. The sheets of all the parts are linked in [the parts](../PARTS.md).

All of these are fetched by curl, so they are linked, not kept.

| maker, document | link |
|---|---|
| TI, IWRL6432WMOD datasheet, SWRS350B (September 2026) | [ti.com](https://www.ti.com/lit/ds/symlink/iwrl6432wmod.pdf) |
| TI, IWRL6432WMOD host controller example (BSD) | [GitHub](https://github.com/TexasInstruments-Sandbox/IWRL6432WMOD-Host-Controller-Examples) |
| TI, IWR6843ISK user's guide, SWRU546E | [ti.com](https://ti.com/lit/swru546) |
| TI, IWR6843ISK schematic, parts and assembly, SWRR164 | [ti.com](https://www.ti.com/lit/zip/SWRR164) |
| TI, IWR6843ISK production files with the size, SWRC355 | [ti.com](https://www.ti.com/lit/zip/SWRC355) |
| TI, people tracking reference design, TIDUE71 | [ti.com](https://ti.com/lit/pdf/TIDUE71) |
| TI, 3D people counting, user guide | [dev.ti.com](https://dev.ti.com/tirex/explore/content/mmwave_industrial_toolbox_4_11_0/labs/People_Counting/3D_People_Counting/docs/3d_people_counting_user_guide.html) |
| TI, covers of radars, SWRA705 | [ti.com](https://www.ti.com/lit/an/swra705/swra705.pdf) |
| TI, interference of radars, SWRA662A | [ti.com](https://www.ti.com/lit/an/swra662/swra662.pdf) |
| FCC, grant of IWRL6432WMOD, 2AXJSIWRL6432BAFCLI (July 2026) | [fccid.io](https://fccid.io/2AXJSIWRL6432BAFCLI) |
| TI, IWRL6432 datasheet, SWRS298B: the chip inside | [ti.com](https://www.ti.com/lit/ds/symlink/iwrl6432.pdf) |
| Hi-Link, HLK-LD6004 user manual (set aside) | [alicdn](https://ae01.alicdn.com/kf/S87abd006fa134f908f1d4b5e43b8ab0fK.pdf) |
| Hi-Link, HLK-LD6004 serial protocol (Chinese) | [hlktech](https://r0.hlktech.com/download/HLK-LD6004/1/HLK-LD6004串口通讯协议.pdf) |
| Seengreat, LD6004 product manual Rev 1.0 | [seengreat](https://seengreat.com/upload/file/138%20LD6004/LD6004%20Module%20Product%20Manual_en.pdf) |
| Vishay, TSDP341.., TSDP343.. datasheet (doc 82667) | [vishay](https://www.vishay.com/docs/82667/tsdp341.pdf) |
| Vishay, TSDP receivers, application note (doc 82666) | [vishay](https://www.vishay.com/docs/82666/tsdpreceiver.pdf) |
| Vishay, mechanical design notes of IR receivers (doc 80075, Rev. 1.7) | [vishay](https://www.vishay.com/docs/80075/mechnote.pdf) |
| Vishay, window size of a mold package (doc 82758, Rev. 1.0) | [vishay](https://www.vishay.com/docs/82758/windowsizemold.pdf) |
| XINGLIGHT, XL-2835IR-T202 datasheet (15 pages, November 2025) | [LCSC](https://datasheet.lcsc.com/datasheet/pdf/2f3a8de9e28842bcfdcd1f40cb8b228b.pdf?productCode=C5221243) |
| u-blox, DAN-F10N data sheet, UBXDOC-963802114-13074 R05 (18 November 2026) | [u-blox](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf) |
| u-blox, DAN-F10N integration manual, UBXDOC-963802114-13252 R03 | [u-blox](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_IntegrationManual_UBXDOC-963802114-13252.pdf) |
| Insight SiP, ISP3080-UX datasheet | [Mouser](https://www.mouser.com/datasheet/3/1572/1/isp_uwb_DS3080.pdf) |
| Insight SiP, AN240101, application note on ISP3080, R3 (January 2026): the UWB crystal of every piece is tuned to 2 ppm at 25 °C and that is applied by itself (5.2); its antenna delay is measured and lies in its memory for a program to set (5.1, 5.3) | [Insight SiP](https://www.insightsip.com/fichiers_insightsip/pdf/ble/ISP3080/isp_uwb_AN240101.pdf) |
| Qorvo, QM33110W datasheet, Rev. B (2025): the UWB chip inside. After a calibration a distance is off by 6 cm at the most, with a sigma of 3 (table 14); measured with a clear view some 1.5 cm on channel 5 (table 18, read off the plots); −94.2 dBm at 6.8 Mb/s (table 8) | [Mouser](https://www.mouser.lt/datasheet/3/1081/1/QM33110W_Data_Sheet.pdf) |
| Qorvo, APH301, hardware design guide for DW3000 and QM33100, Rev A (January 2024): a crystal can be trimmed and a TCXO cannot (6.2) | [qorvo.com](https://www.qorvo.com/products/p/QM33110W) |
| Hi-Link, HLK-LD2450 manual (set aside) | [elemon](https://www.elemon.com.ar/images/productos/hojas-de-datos/radar-modulos/hlk-ld2450.pdf) |
| ST, STM32H742xI/G and STM32H743xI/G datasheet, DS12110 Rev 7 (April 2019) | [LCSC](https://datasheet.lcsc.com/datasheet/pdf/880ee2974c46763ce43da1468b8b0b74.pdf?productCode=C114409) |
| ST, STM32H562xx and STM32H563xx datasheet, DS14258 Rev 6 (May 2025): the suit's | [st.com](https://www.st.com/en/microcontrollers-microprocessors/stm32h563vg.html) |
| ST, STM32H523xx datasheet, DS14540 Rev 3 (March 2026): the seven parts of the suit | [st.com](https://www.st.com/en/microcontrollers-microprocessors/stm32h523re.html) |
| ST, STM32H503xx datasheet, DS14053 Rev 5 (December 2026) | [st.com](https://www.st.com/resource/en/datasheet/stm32h503cb.pdf) |
| TI, THVD1400 and THVD1420 datasheet, SLLSF78B (October 2021; set aside) | [ti.com](https://www.ti.com/lit/ds/symlink/thvd1400.pdf) |
| TI, UCC27517A datasheet | [ti.com](https://www.ti.com/lit/ds/symlink/ucc27517a.pdf) |
| Nordic, nRF52833 product specification | [LCSC](https://datasheet.lcsc.com/datasheet/pdf/6ce5772b3d1ea845598860cb92d0e562.pdf?productCode=C504799) |
| ST, STM32H7A3xI/G datasheet, DS13195 Rev 8 (set aside) | [st.com](https://www.st.com/en/microcontrollers-microprocessors/stm32h7a3vi.html) |
| TI, IWR6843 datasheet, SWRS219F (April 2025): the chip in IWR6843ISK | [ti.com](https://www.ti.com/lit/ds/symlink/iwr6843.pdf) |
| ST, bootloaders of STM32 from the factory, AN2606 Rev 71 (November 2026) | [st.com](https://www.st.com/resource/en/application_note/an2606-stm32-microcontroller-system-memory-boot-mode-stmicroelectronics.pdf) |
| TI, BQ25798 datasheet, SLUSDV2C (June 2026) | [ti.com](https://www.ti.com/lit/ds/symlink/bq25798.pdf) |
| TI, BQ40Z50-R2 datasheet | [ti.com](https://www.ti.com/lit/ds/symlink/bq40z50-r2.pdf) |
| TI, BQ40Z50-R2 technical reference manual, SLUUBK0B | [ti.com](https://www.ti.com/lit/ug/sluubk0b/sluubk0b.pdf) |
| TI, a learning cycle of BQ40Z50-R2, SLUA903 | [ti.com](https://www.ti.com/lit/pdf/slua903) |
| TI, the data flash of a gauge read and written by a host, SLUA743 | [ti.com](https://www.ti.com/lit/pdf/slua743) |
| TI, THVD1424 datasheet, SLLSFQ4A | [ti.com](https://www.ti.com/lit/pdf/SLLSFQ4) |
| YDLIDAR, SDM18 datasheet, 1.0 (2024-02-21) | [Akizuki](https://akizukidenshi.com/goodsaffix/YDLIDAR_SDM18.pdf) |
| Benewake, TF02-Pro datasheet, PD-TF02-Pro A02 | [Benewake](https://en.benewake.com/uploadfiles/2024/04/20240426135509321.pdf) |
| Senring, SNM022A-12 slip ring | [SparkFun](https://cdn.sparkfun.com/datasheets/Robotics/SNM022A-12%20updated.pdf) |
| Adafruit, slip ring 1196 | [Adafruit](https://www.adafruit.com/products/1196) |
| Feetech, STS3250, from the shop | [welectron](https://www.welectron.com/Feetech-STS3250-Serial-Bus-Servo-12-V-50-kgcm) |
| Feetech, STS3215 (translated), the same family | [Core Electronics](https://core-electronics.com.au/attachments/uploads/sts3215-smart-servo-datasheet-translated.pdf) |

## TI IWRL6432WMOD (SWRS350B)

- 57.1–59.3 GHz in the table (5.7); the first page gives the antenna 57–61.5 GHz and 4.5 GHz of
  continuous bandwidth (1). 2 TX, 3 RX; 120° across and 120° in height; 19° resolution across
  (5.7).
- By its FCC grant it sends between 57.0 and 59.4 GHz, 78.5 mW EIRP at the peak. TI's example has
  one setting for the USA and Europe, another for Japan. The measured report itself was not read.
- The chip sending takes 0.69 W with one antenna each way, 0.96 W with all (SWRS298B, table 7-12);
  its crystal may be off by ±200 ppm.
- An adult found at 15 m on the axis, 8 m at ±60° (5.7). A virtual array of six across and two in
  height: range, angle and speed across and in height (5.8.1).
- 3.3 V (3.135–3.465 V); peak 1000 mA on VCC, 90 mA on VIO (5.6); 54 mW typical at 15 m and
  5 Hz indoors (5.5).
- SPI, the host the controller, up to 15 MHz; messages of a 16-byte header and up to 106 bytes of
  data (5.11.2). UART for patches only.
- Verbose mode: point cloud; PRESENCE_DETECT toggles at the end of each frame. WAKE_UP keeps it
  awake while the host talks; it does not start a frame (6.3.1).
- Ships with presence and motion firmware in its own flash, set by API (6.3.2).
- 31 × 15.5 mm (6.1); CE, EN 305 550-2 (7).
- TI's example: `ml_sensorStartStopApi` starts and stops it; update rate in a field of 4 bits,
  5 Hz in the example; max range 15.

## ST STM32H743 (DS12110 Rev 7)

- Cortex-M7 with a double-precision FPU, 480 MHz, 1027 DMIPS; 1 MB of RAM (the first page). Its
  flash in two independent banks of 1 MB, each of eight sectors of 128 KB (3.3.1).
- With all its peripherals running, by its own linear regulator, the chip of revision V (table 129):

| clock | typical | at the most at 85 °C | at 105 °C |
|---|---|---|---|
| 200 MHz | 76 mA | 174 mA | 233 mA |
| 300 MHz | 122 mA | 248 mA | 320 mA |
| 480 MHz | 226 mA | 439 mA | 550 mA |

- A pin gives 8 mA with 0.4 V lost at the most (table 158). In LQFP100 PC2 and PC3 come out only
  through an analog switch, as PC2_C and PC3_C (figure 5); they are left free.

## ST STM32H563 (DS14258 Rev 6; the suit's)

- Cortex-M33 with a single-precision FPU, 250 MHz, 375 DMIPS, 1023 CoreMark; 640 KB of RAM (the
  first page). Its flash in two banks, one read while the other is written, pages of 8 KB (3.4).
- At 250 MHz with all its peripherals running, by its own linear regulator: 86.8 mA typical, 140 mA
  at the most with the chip at 105 °C, which is the most at that speed (table 28).
- Six USARTs, six UARTs and LPUART1 (3.37, table 2); in LQFP100 each has a TX and an RX pin
  (tables 14 to 16). Beside the main unit's five, with pins side by side: UART7 on PE7 RX and PE8
  TX (38, 39), UART4 on PC10 TX and PC11 RX (78, 79), USART11 on PA6 TX and PA7 RX (31, 32).
- The pin that turns an RS-485 driver on: for USART3 PD12 (59), for UART9 PD13 (60), for UART7 PE9
  (40), for UART4 PA15 (77). How the port drives it is in RM0481, not read.
- PD8, PD9, PD14 and PD15 bear 5 V while the chip is fed; without its supply 3.6 V (tables 14, 20).

- In LQFP100 port D comes out whole (55 to 62, 81 to 88), port E without PE1 (the pinout and
  table 14).

## ST STM32H523 (DS14540 Rev 3) and STM32H503 (DS14053 Rev 5)

- Both a Cortex-M33 with an FPU at 250 MHz, 1023 CoreMark, like the STM32H563. H523: 272 KB of RAM,
  up to 512 KB of flash, six U(S)ARTs. H503: 32 KB of RAM in two blocks of 16, 128 KB of flash,
  three USARTs. Each has LPUART1 besides and 49 pins to use in LQFP64 (the first pages, table 2).
- In LQFP64 all 64 pins have the same names (figure 7 of one, figure 8 of the other), port C comes
  out whole. Port B of the H523 is there without PB9 and PB11; PC13 to PC15 are weak as outputs
  (table 13, note 2); PB13 and PB14 are UCPD1_CC1 and CC2. The [pins of a part of the
  suit](../suit/README.md#the-pins-of-the-processor-on-a-part).

## TI THVD1400 (SLLSF78B)

- 3 to 5.5 V; the driver's edge 200 to 600 ns, the receiver 110 ns late at the most (5.8); an eighth
  of a unit load.
- A branch may be 0.1 × the edge × the speed in the cable long (equation 1, 8.2.1.2).

## TI BQ40Z50-R2 (manual SLUUBK0B; notes SLUA903, SLUA743)

- A host reads and writes the data flash by the block command 0x44, at 0x4000 to 0x5FFF, 32 bytes
  at a time (manual, 14.1.67). Sealed, the flash is closed; the chip comes with full access
  (11.5.1, 11.5.3). The key that unseals is 0x0414, 0x3672 (11.5.2).
- A flash write needs 3500 mV on the stack at the least (15.5.1); one that fails sets DFW and
  stops further writes (3.22).
- A chemistry is put in by TI's Battery Management Studio, into public and private places of the
  data flash (SLUA903, 1); the chip tells its number by the command 0x0006 (manual, 14.1.7). With
  a wrong one the learning may never end and the state of charge may never be right (SLUA903, 1).
- A whole data flash read from one gauge can be written into another by a host (SLUA743, 2); that
  it holds the private places too, no document says.
- From the factory the chemistry is 1210, LiCoO2 (datasheet SLUSCS4C, table 9-1). LFP_RELAX works
  with the chemistries 4xx (manual, 6.6).

## ST STM32H7A3 (DS13195 Rev 8, table 34; set aside)

- At 280 MHz with all its peripherals running, by its own linear regulator: 133.5 mA typical, 173 mA
  at the most with the chip at 85 °C, 242 mA at 130 °C.

- Flash: two independent banks of 1 MB, each of 128 sectors of 8 KB (3.3.1).
- ST's bootloader (AN2606 Rev 71, 64): started by BOOT0 high with BOOT_ADD1 as from the factory;
  USB at PA11 and PA12 on its inner clock, no crystal needed. It listens as well at USART1 PA9,
  PA10; USART2 PA2, PA3; USART3 PB10, PB11 or PD8, PD9; at SPI1 to 4, I2C1 to 3 and FDCAN1. Its
  version 9.1 leaves PWR_CR3 locked until the power goes off and on, 9.2 does not.
- Zephyr has the board NUCLEO-H7A3ZI-Q with this chip, OpenOCD and probe-rs write its flash (their
  sources).

## TI IWR6843ISK

- People tracking to 15 m with TIDEP-01000, 120° × 40° (TIDUE71, rev D).
- IWR6843: 60–64 GHz (TI's product page of IWR6843). TI's example of tracking to 8 m starts at
  60.75 GHz and sends 25.5 ms out of every 55 (TIDUE71, table 2). Its receiver bears −12 dBm out of
  its band (SWRS219, the RF specification).
- Revision D: 55.00 × 68.46 mm, a corner of 14.14 × 7.83 mm cut out (SWRC355, the fabrication
  drawing); J1 and J6 on the back, both QSH-030-01-L-D-A (SWRR164).
- J1: 57 and 59 the user UART, 18 MSS_LOGGER, 12 reset, 2 the 5 V; the user UART goes there when
  S1.5 is on, otherwise to the board's own converter to USB, CP2105 (SWRR164, sheets 7 and 9).
- Its people tracking runs on the Cortex-R4F in the chip, for 1000 points and 20 people a frame of
  50 ms (TIDUE71, 2.3.3.1 and table 5), at 200 MHz (SWRS219F, 8.3.4).
- 5 V over USB, J1, J6 or the points TP13 and TP12, "for higher power applications" (SWRU546E,
  3.4.1), through TPS2115A with 200 Ω, that is 2.5 A.
- TI's settings for this board: `ISK_6m_default.cfg` and `ISK_14m_extended.cfg` (the user guide).
  The files themselves are in TI's toolbox, not read. The two UARTs run at 115 200 and 921 600 Bd by
  TI's forum (by a search).

## Vishay TSDP34156 (datasheet 82667 Rev. 1.8, 23 May 2025; application note 82666, 27 Aug 2014)

- Carrier 57.6 kHz, data up to 7777 bit/s for good; 2.0 to 5.5 V, 0.45 mA at the most in the dark.
- Bursts of 6 periods at least; after a burst of 6 to 70 periods a gap of 6 periods at least, after
  a longer one a gap of over three times its length; at most 3000 short bursts a second for good.
  The longest flash of [our code](../PRINCIPLE.md#the-code-in-the-light) is three bits, 18 periods.
- Its band is a seventh of the carrier wide, some 8 kHz (at half the power, figure 5), and the
  middle of it may be 5 % off.
- Its output is low in the light (figure 1).
- Its gain falls by some 100 dB a second (the note, page 5), so one code of 0.5 ms takes away
  0.1 dB at the most.
- **The output comes 4 to 9 periods late** and a pulse is 1 period shorter to 3 longer (page 3,
  figure 1). That is up to a bit and a half, so the program [measures the time between the
  beginnings of the two flashes](../PRINCIPLE.md#the-code-in-the-light), not the bits by the clock.
  By the note (page 6) a pulse may be 4 periods longer, and from pulse to pulse it jumps about by up
  to 2 periods.
- It needs 0.08 mW/m² typically, 0.15 at the most (the code RC5); at 45° to the side it reaches half
  as far.
- To the side (figure 11) its reach is 96 % at 10°, 84 at 20, 71 at 30, 57 at 40, 45 at 50, 35 at
  60, 24 at 70 and 13 at 80.
- The case is 6 × 6.95 × 5.6 mm with a half ball of 2.5 mm radius that stands out by 1.7 mm; the
  filter is in its epoxy.
- It is the kind AGC1, for places without disturbed light: fluorescent lamps and dimmed LCD panels
  can make false pulses in it. TSDP34356, AGC3, holds most of them back; it bears bursts of 35
  periods, after longer ones it wants a gap of nine times their length; so it would take our code
  too.
- The note lists it at 9600 bit/s with 6 periods a bit and at 4800 with 12. It reckons the reach by
  the intensity of the LED while it is lit: d² = Ie / Ee (page 6).
- For short flashes, the code XMP, it needs 0.12 mW/m² typically, 0.25 at the most.

## XINGLIGHT XL-2835IR-T202 (datasheet of 15 pages, November 2025)

- 2.8 × 3.5 × 0.8 mm with a clear flat face; 940 nm typically at 100 mA, in classes from 930 to
  960 nm, 35 nm wide at half (pages 1, 4, 5).
- 1.1 to 1.5 V at 100 mA, in classes of 0.1 V (pages 4, 5); by the graph some 1.2 V at 1 mA and
  1.45 V at 100 mA (page 6).
- 30 mW/sr typically at 100 mA, in classes from 15 to 45; 120° (pages 4, 5). Its whole power in mW
  and how fast it switches are not given.
- 100 mA for good; 200 mA in pulses of 0.1 ms a tenth of the time; 150 mW; 5 V backwards (page 3).
- **Its light cannot be so:** 30 mW/sr over 120° are 94 mW of light from some 145 mW, and its own
  curve (page 6) gives 21 mW/sr at 50 mA already, over nine tenths.
- At 80 °C it gives some 80 % of its light, and its wavelength goes from 942 to 958 nm (page 6).
- JLCPCB's page says 1.4 to 2.1 V and 925 to 955 nm, which the sheet does not.
- 0.0675 USD at 500 pieces at JLCPCB, an extended part.

## ams OSRAM SFH 4240 (version 1.5, 26 Aug 2020), SFH 4725AS A01 (version 1.2, 31 Mar 2020)

- **SFH 4240,** 940 nm, half angle 60°: 11 to 28 mW/sr at 100 mA, 18 typically, 55 mW of light; in
  two classes, 11 to 18 and 18 to 28 (pages 1, 3, 4). 1.5 V at 100 mA, some 1.6 at 200 (page 5).
- At 200 mA it gives 1.9 times as much, at 1 A 7.5 times (page 5). 100 mA for good, 1 A for 0.1 ms;
  200 mA half of the time in pulses of 10 µs for good (page 6).
- **SFH 4725AS A01,** 940 nm, half angle 40°, its light comes from 1 × 1 mm: 560 to 900 mW/sr at 1
  A, 760 typically, 1.34 W of light (pages 1, 3). 1.5 A for good (page 2).
- By its graphs 2.24 V at 10 mA, 2.34 at 50, 2.65 at 1 A; its light is 0.7 % of that at 1 A with 10
  mA, 4.5 % with 50, 9.5 % with 100 (page 5).

## Vishay, a receiver behind a window (80075 Rev. 1.7, 82758 Rev. 1.0)

- A window loses 8 % by reflection and some 3 % a millimetre in a tinted one: 89 % pass at 1 mm,
  84 % at 3 mm, 79 % at 5 mm (80075, page 1). 84 % of the signal is some 92 % of the range.
- It is made for ±50° at the least; its width is a = 5 mm + 2 d tan(φ/2), 16.9 mm at 5 mm from
  the receiver (82758, page 1).
- A light pipe takes range and angle (80075, page 2). Of potting a receiver nothing is said, here
  or in the datasheet 82667.

## TI BQ25798 (SLUSDV2C)

- SYS with three cells: 9.0 to 9.55 V while they are low, later at the most 0.44 V over them (6.5).
- Set to three cells it wakes with 12.6 V, 1 A and at least 9 V for the system; it can be set from
  10 to 13.99 V (table 7-2).

## u-blox DAN-F10N (data sheet R05, integration manual R03)

- GPS, Galileo, BeiDou and SBAS on L1 and L5; 0.8 m in a half of the cases, standing for 24 hours,
  by one band as well as by two; up to 7 places a second by both bands; the pulse to 30 ns RMS,
  60 ns in 99 % (table 1). Found after 28 s from cold, 2 s from hot.
- 2.7 to 3.6 V, rising no faster than 25 µs a volt (tables 11 and 12); 24 mA when it follows, 26
  when it looks, all on 3.0 V; up to 100 mA at the start (table 14).
- RXD on pad 9, TXD on 10, RESET_N on 16, TIMEPULSE on 20, VCC on 52 and 53 (table 9). The pulse is
  joined inside by 1 kΩ with SAFEBOOT_N, so it must not be low at the start (note 13). V_BCKP may
  stay open (manual, 4.1.2).
- The antenna is 20 × 20 × 8 mm and wants 70 × 70 mm of copper under it; under 40 × 40 it is much
  worse; 10 mm round it nothing, a cover 5 mm off at the least (manual, 4.3, 4.5). 16.5 to 18.5 g.

## HLK-LD6004 (user manual; set aside)

- ADT6101P, 57–64 GHz, two antennas to send and two to receive.
- Up to 3 people, x, y, z; side or ceiling mounting; 6 m sideways; ±60° both ways.
- Distance accuracy 0.4 m. Angle accuracy: not given.
- 3.3 V, 135 mA typical, 600 mA at most; a supply of at least 1 A, ripple 50 mV at most, a
  switching one at 2 MHz or more (section 6.4 notes).
- One frame each 50 ms by default (serial port output interval). Two drivers on GitHub report
  ten a second; not checked.
- Point cloud: message 0x0A08, x, y, z in metres as float, per point (protocol, 6.8).

## HLK-LD2450 (set aside)

- From the manual: ±60° to the sides, ±35° up and down; 6 m; 15 × 44 mm; up to three
  targets, x, y and speed; 5 V with a supply of more than 200 mA (5.1); UART of 3.3 V,
  256 000 Bd, one stop bit, no parity; wall mounting at 1.5 to 2 m (7).
- From the shops only: 24–24.25 GHz; ten frames a second; angle accuracy "2° to 20°".

## Feetech STS3250, 1 : 345 (from the shops, quoting Feetech's sheet; that sheet not found)

- 6–12 V; 50 kg·cm stalled at 12 V, some 16 kg·cm lasting; 4.2 A stalled at 12 V.
- Magnetic sensor, 4 096 steps a turn; 360° position or multi-turn.
- Half-duplex TTL bus, 38.4 kBd to 1 MBd, IDs 0 to 253.
- It has the table of registers of the STS3215 in LeRobot's program (v0.3.3, `feetech/tables.py`):
  place at 56, speed 58, load 60, voltage 62, warmth 63, moving 66, current 69.

## Feetech STS3215, 12 V, 1 : 345 (from the shop welectron; set aside, kept for the family)

- 4–14 V; 30 kg·cm stalled at 12 V; 2.7 A stalled at 12 V.
- Magnetic sensor, 4 096 steps a turn; position, multi-turn and step modes.
- Half-duplex TTL bus, 38.4 kBd to 1 MBd, up to 253 servos.

## YDLIDAR SDM18 (its datasheet 1.0)

- One point; 0.2 to 18 m on a target that reflects 80 % (chart 1); for a black one nothing is given,
  nor how wide its beam is.
- Off by 30 mm under 1 m, 60 mm from 1 to 6 m, 1 % beyond; 50, 100 or 250 measurements a second.
- 3.3 V, 140 mA, 150 at the most; UART or I2C of 3.3 V, 921 600 Bd by itself (chart 3).
- 905 nm, laser class 1 (chart 4). 21 × 15 × 7.87 mm, 1.35 g.
- 29.95 € with VAT at Elektor, by a search; the page was not read.

## Benewake TF02-Pro (A02; set aside)

- 0.1 to 40 m on a white board, 0.1 to 13.5 m on a black one that reflects 10 %; 3°; 850 nm,
  class 1.
- 5 to 12 V, 200 mA, 300 at the peak; UART of 3.3 V; 69 × 41.5 × 26 mm, 50 g with its cables.
- 91.89 € without VAT at LaskaKit, by a search; the page was not read.

## Slip rings (from the makers' and shops' pages)

- Senring SNM022A-12: 22 mm, 12 circuits of 2 A, 26 mm long; speed not read.
- Adafruit 1196: 22 mm, 12 wires, 2 A, 240 V, up to 300 turns a minute, 19.95 USD.

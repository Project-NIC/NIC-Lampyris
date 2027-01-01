# Lampyris, laserová hra — součástky

**Vybrané součástky, na co která je a její list.** Zpět na [Lampyris](README.cs.md).

Čísla ve druhém sloupci jsou z JLCPCB. Každá deska přijde od výrobce osazená; ručně se na ni pájejí
jen dráty.

## Procesory a rádio

| součástka | JLCPCB | na co | zdroj |
|---|---|---|---|
| STM32H563VGT6 | C18221950 | hlavní jednotka | [list](https://www.st.com/resource/en/datasheet/stm32h563vg.pdf), [bootloader](https://www.st.com/resource/en/application_note/an5959-migrating-within-the-stm32h5-mcus-stmicroelectronics.pdf) |
| STM32H523RET6 | C22456086 | deska [části těla](suit/README.cs.md#deska-části-těla), sedm kusů | [list](https://www.st.com/resource/en/datasheet/stm32h523re.pdf), DS14540 |
| THVD1424RGTR | C5359161 | RS-485: [takt PPS obleku](suit/main-unit/README.cs.md#linky), osm kusů, a přes sběrací kroužky věže | [list](https://www.ti.com/lit/pdf/SLLSFQ4) |
| crystal 16 MHz | C13738 | takt procesoru, jeden na díl | [stránka](https://jlcpcb.com/partdetail/C13738) |
| Ebyte E73-2G4M08S1C | C356849 | zápěstí, rádio ruky; nRF52840 | [manuál](https://www.rcscomponents.kiev.ua/datasheets/e73-2g4m08s1c_usermanual_v1_9.pdf) |
| Insight SiP ISP3080-UX | C40602885 | UWB a procesor: helma, zbraně, výbušniny, odpalovač, vlajka, věž, Anchor; nRF52833, obě antény, EU prohlášení TR240802; [kupuje se u Mouseru](#kolik-to-stojí), ne u JLCPCB | [výrobce](https://insightsip.com/uwb-and-aoa-bluetooth-modules/isp3080-ux/), [list](https://www.mouser.com/datasheet/3/1572/1/isp_uwb_DS3080.pdf) |
| u-blox DAN-F10N | – | [GPS](suit/helmet/README.cs.md#gps-na-hraní-venku) helmy a Anchoru, jen venku; anténu má na sobě; u JLCPCB se nenašel, asi 17 USD u [Future](https://www.futureelectronics.com/p/semiconductors--wireless-rf--rf-modules-solutions--gps/dan-f10n-00b-u-blox-5204624) | [list](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf), [návod k zapojení](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_IntegrationManual_UBXDOC-963802114-13252.pdf) |
| MinewSemi MS01SF17 | C49827352 | náhrada za něj, s jinými ploškami; USB nevyvádí a EU prohlášení se k němu nenašlo | [list](https://store.minewsemi.com/wp-content/uploads/2024/03/MS01SF1-DW3120_Datasheet_K_EN.pdf) |
| Olimex ESP32-POE-IND | – | Anchor | [stránka](https://www.olimex.com/Products/IoT/ESP32/ESP32-POE-IND/) |

## Světlo

| součástka | JLCPCB | na co | zdroj |
|---|---|---|---|
| Vishay TSDP34156 | C511551 | čidlo obleku, v [plátech](suit/README.cs.md#zbroj), dohromady 162, a 16 v [kroužku na sestřelení](tower/README.cs.md#kroužek-na-sestřelení) na věži: vidí zbraně, pokud svítí, a výbuchy | [list](https://www.vishay.com/docs/82667/tsdp341.pdf) |
| ams OSRAM SFH 4240-Z | C2900322 | [výbuch](explosives/README.cs.md#koho-zasáhne) výbušnin, infračervený: 33 kusů, [jedenáct řad po třech při 200 mA](explosives/README.cs.md#koho-zasáhne); 940 nm, 55 mW při 100 mA, spíná za 12 ns; taky náhrada za SFH 4725AS, s jinými ploškami | [list](https://jlcpcb.com/partdetail/C2900322) |
| AO3400A | C20917 | spíná infračervené světlo: výbušniny, zbraň, která svítí, oblek, který svítí | [list](http://www.aosmd.com/pdfs/datasheet/AO3400A.pdf) |
| MCP4017, 10 kΩ | C48820138 | nastavuje, jak silně infračervené světlo svítí: výbušniny, zbraň, která svítí | [list](https://ww1.microchip.com/downloads/en/DeviceDoc/22147a.pdf) |
| HL-AM-2835H421W-S1-08-HR3, 5000 K | C210317 | bílý záblesk výbušnin, světlo [vlajky](flag/README.cs.md), [maják](tower/README.cs.md#maják) věže; stačí jakákoli bílá 2835 na 60 mA | [list](https://jlcpcb.com/partdetail/C210317) |
| Samsung LM281B+ Pro, 5000 K: SPMWH1228MD5WAR0VL or SPMWH1228FD5WAR0VG | – | kandidát na bílý záblesk: trvale snese 200 nebo 300 mA a při 65 mA dá asi 38 nebo 34 lm | list VG, Rev. 1.0 z 25. 2. 2021; vlastní list VL se nečetl: proud je ze sesterské třídy VK, světlo z katalogu Samsungu |
| AL8843SP-13 | C507866 | drží proud bílého záblesku | [list](https://jlcpcb.com/partdetail/C507866) |
| SS34 | C8678 | jeho dioda | [stránka](https://jlcpcb.com/partdetail/C8678) |
| LTR-329ALS-01 | C284894 | světlo v okolí: helma, výbušniny, vlajka, věž | [stránka](https://jlcpcb.com/partdetail/C284894) |
| TMP1075DGKR | C2864807 | [teploměr](PRINCIPLE.cs.md#teploměr): helma; nepovinný ve zbraních, výbušninách a věži | [list](https://www.ti.com/lit/ds/symlink/tmp1075.pdf) |

**Jen když to se [světlem](README.cs.md) dopadne takhle,** a to není rozhodnuto:

| součástka | JLCPCB | na co | zdroj |
|---|---|---|---|
| ams OSRAM SFH 4725AS A01 | C2900419 | světlo zbraně, když svítí zbraň; před ním 10 Ω | [list](https://jlcpcb.com/partdetail/C2900419) |
| STM32H523CCU6 | C23898421 | čte světlo v [hlavě zbraně](guns/README.cs.md#hlava), když svítí oblek; 7 × 7 mm; náhrada je STM32H523RET6 | [list](https://www.st.com/resource/en/datasheet/stm32h523re.pdf), DS14540 |
| TI ADS8864IDGSR | C2670121 | převodník té hlavy, 16 bitů, 400 000 měření za vteřinu; typ není dohodnutý | [list](https://www.ti.com/lit/ds/symlink/ads8864.pdf), SBAS572B |
| Commonlands CBP940 | – | filtr na 940 nm před otvor té hlavy, průměr 10 mm, propouští asi 80 nm na šířku, 9 USD; není dohodnutý | [stránka](https://commonlands.com/products/940nm-bandpass-filter) |
| two whole lenses of clear acrylic | – | trubka zbraně, ať svítí kdokoli: průměr 34,5 mm s ohniskem 106 mm a 16,5 mm s ohniskem 65 mm; [tři další dvojice](guns/README.cs.md#které-čočky) | [přední](https://pgi-shop.de/en/acrylic-lens-oe-34.5-mm-f-106-mm/), [malá](https://pgi-shop.de/acrylglas-linse-oe-16-5-mm-f-65-mm/) |
| Vishay VBPW34FAS | C413453 | fotodioda PIN ve zbrani, když svítí oblek: 7,5 mm² s filtrem přímo v sobě, 780 až 1 050 nm; nejcitlivější je na 940 nm | [list](https://www.vishay.com/docs/81127/vbpw34fa.pdf), Rev. 1.3, strana 1 a obr. 6 |
| TI OPA2365 | – | její zesilovač, dva v jednom pouzdře | [list](https://www.ti.com/lit/ds/symlink/opa365.pdf), Rev. G |
| infrared strip of 940 nm, 2835, 8 mm wide, for 12 V: 120 LEDs a metre with 330 Ω, or 240 with 470 Ω | – | na hrany plátů, když svítí oblek: tři role po 5 m na střední oblek, 30 nebo 51 USD za jednu; [co mluví pro který](suit/README.cs.md#zbroj) a co pro pásek na míru s XL-2835IR-T202, C5221243 | [120](https://www.superlightingled.com/850nm-security-near-infrared-flood-light-strip-600led-2835-ir-tape-p-7088.html), v nadpisu má 850 nm, 940 se tam vybere; [240](https://www.superlightingled.com/high-ir-emittance-smd2835-940nm-ir-led-strip-light-p-7253.html) |
| UCC27517DBVR | C99395 | budič každého AO3400A: pásky obleku, který svítí, jeden na část těla, k němu druhý TPS62933; výbušniny, zbraň, která svítí, hlaveň věže; kód jde na IN+, IN− na zem, 1 µF u napájení | [stránka](https://jlcpcb.com/partdetail/C99395) |

**TSDP34156 se čte na [9 520 Bd](PRINCIPLE.cs.md#kód-ve-světle),** a to se musí vyzkoušet. Bit
má 6 period nosné, nejmíň, co čidlo snese; výrobce ho tak [uvádí pro 9 600 Bd](sheets/README.cs.md).
Nosná je pak 57,1 kHz, o 0,8 % vedle od 57,6, na které je čidlo naladěné. Slyší pásmo široké asi
8 kHz, takže to nevadí. Trvale bere podle listu 7 777 bitů za vteřinu; víc by jich dostalo, jen
kdyby na něj v každém cyklu svítili skoro všichni. Kdyby 9 520 nešlo, osm period na bit dá 7 168 Bd
a 64 okének: mění se jen programy.

## Napájení

| součástka | JLCPCB | na co | zdroj |
|---|---|---|---|
| BQ25798 | C2876593 | nabíječka | [list](https://www.ti.com/lit/ds/symlink/bq25798.pdf) |
| BQ40Z50-R2 | C2845123 | hlídač článků | [list](https://www.ti.com/lit/ds/symlink/bq40z50-r2.pdf), [manuál](https://www.ti.com/lit/ug/sluubk0b/sluubk0b.pdf) |
| Littelfuse 0451005.MRL | C48467 | tavná pojistka článků, 5 A, 6,1 × 2,7 mm; ve věži není | [list](https://jlcpcb.com/partdetail/C48467) |
| AON7544 | C315567 | dva tranzistory hlídače, ve věži čtyři | [list](https://jlcpcb.com/partdetail/C315567) |
| TPS62933 | C3200405 | každý spínaný měnič | [list](https://www.ti.com/lit/ds/symlink/tps62933.pdf) |
| TPS25961 | C5571272 | elektronické pojistky větví obleku | [list](https://www.ti.com/lit/ds/symlink/tps25961.pdf) |
| TPS70950 | C96028 | 5,0 V pro USB modulu ISP3080-UX | [list](https://www.ti.com/lit/ds/symlink/tps709.pdf) |
| B5819W | C8598 | dioda u motorku | [stránka](https://jlcpcb.com/partdetail/C8598) |
| TPS7A2033 | C2862740 | 3,3 V pro čipy a ještě jeden kus pro motorek | [list](https://www.ti.com/lit/ds/symlink/tps7a20.pdf) |
| NIV1161MTWTAG | C2902289 | hlídá data USB | [list](https://www.onsemi.com/pdf/datasheet/niv1161-d.pdf) |
| thermistor 103AT-2, 10 kΩ | – | dva na článcích každé věci | jmenuje ho list nabíječky |
| SMF12A | C19077506 | zachytí špičky na napájení | [stránka](https://jlcpcb.com/partdetail/C19077506) |

## Články

Všechny jsou LiFePO4, 3,2 V, a až na ten z věže mají oba konce ploché. Proudy jsou trvalé, jak je
uvádějí výrobci.

| součástka | JLCPCB | na co | zdroj |
|---|---|---|---|
| FBTECH IFR18650, 2000 mAh | – | zbraně, výbušniny, odpalovač, vlajka; 6 A, 18,4 × 65,3 mm, 44 g; 45 Kč | [list](https://www.mivvyenergy.cz/en/index.php?controller=attachment&id_attachment=254), [obchod](https://www.mivvyenergy.cz/en/battery-cells/cylindrical-cells/cell-lifepo4-2000mah-32v-fbtech-ifr18650.html) |
| FBTECH 26700, 5000 mAh | – | oblek; 15 A, 26,4 × 72 mm, 97 g; 99 Kč | [list](https://www.mivvyenergy.cz/en/index.php?controller=attachment&id_attachment=157), [obchod](https://www.mivvyenergy.cz/en/battery-cells/cylindrical-cells/cell-lifepo4-5000mah-32v-fbtech-26700fs.html) |
| EVE C40, 20 Ah | – | věž; 60 A, závity M6 na 6 Nm, 40,5 × 135 mm, 356 g; 299 Kč | [list](https://www.mivvyenergy.cz/en/index.php?controller=attachment&id_attachment=152), [obchod](https://www.mivvyenergy.cz/en/battery-cells/cylindrical-cells/cell-lifepo4-20ah-32v-eve-c40-grade-a.html) |
| JGNE JGCFR26650-4500, 4.5 Ah | – | náhrada za článek obleku; 13,5 A podle obchodu, jeho list se nenašel | [obchod](https://www.nkon.nl/en/jgne-26650-4500mah-13-5a-lifepo4-3-2v.html) |

## Konektory, kabel a ostatní

| součástka | JLCPCB | na co | zdroj |
|---|---|---|---|
| Promax NF2347-05B, NC2347-05B | – | magnetický konektor a jeho kabel | [Promax](https://promaxpogopin.com/magnetic-connectors/waterproof/) |
| Amass XT30U-F | C99102 | proud článků; ve věži proud sběracích kroužků; 15 A | [manuál](https://www.rotorama.com/assets/docs/b44c1efac18d74bc06d6cbcc02bbcd47/45426-1/manual-xt30u-en.pdf) |
| Amass XT30U-M | C99101 | jeho druhá půlka | totéž |
| JST XH, 4 contacts, B4B-XH-A | C144395 | na desce: tenké dráty článků, ve věži RS-485 u sběracích kroužků; 3 A | [list](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf) |
| JST XHP-4 with contacts SXH-001T-P0.6 | C144403, C140573 | jeho druhá půlka, na drátech | totéž |
| KT-0603R, red LED | C2286 | ukazuje stav: zbraně, výbušniny, odpalovač, vlajka, podstavec věže; na zápěstí, [čí je to ruka](suit/arm/README.cs.md#co-říká-led) | [stránka](https://jlcpcb.com/partdetail/C2286) |
| KT-0805G, green LED | C2297 | tester, pět kusů přímo na třech vývodech hlídače | [stránka](https://jlcpcb.com/partdetail/C2297), [deska od TI](https://www.ti.com/lit/ug/sluuav7c/sluuav7c.pdf) |
| JST GH, 2 contacts, SM02B-GHS-TB(LF)(SN) | C189893 | dráty ke spínačům výbušniny a odpalovače; zacvakne se a do žádného jiného konektoru nejde | [stránka](https://jlcpcb.com/partdetail/C189893) |
| JST GH, 6 contacts, SM06B-GHS-TB(LF)(SN) | C133065 | dráty mezi deskou UWB v helmě a [její GPS](suit/helmet/README.cs.md#gps-na-hraní-venku) | [stránka](https://jlcpcb.com/partdetail/C133065) |
| neodymium magnet, a cylinder of 6 × 6 mm | – | před Hallova čidla: kolíky, lanko, závěr, stojan vlajky | [`calc/magnet.py`](calc/magnet.py) |
| JST GH, 8 contacts, SM08B-GHS-TB(LF)(SN) | C265111 | první program, na každé desce s procesorem | [list](https://www.farnell.com/datasheets/5438.pdf) |
| Molex Picoflex 90327-0308, 90814-0808 | C17451611, C17695965 | kabely obleku | [list](https://www.farnell.com/datasheets/5520.pdf) |
| Molex Picoflex 90327-0310, 90814-0810 | C392186, C588744 | kabel opasku | totéž |
| patch cable AWG 26/7, insulation 0.9 mm | – | všechny kabely obleku | [jeden, který pasuje](https://www.prysmian.com/sites/www.prysmian.com/files/media/documents/uc03u26p_e_0.pdf) |
| LCM1027A2445F | C2759984 | motorek zbraní, výbušnin, odpalovače, vlajky a taky hlavy, rukou a nohou | [list](https://jlcpcb.com/partdetail/C2759984), [výrobce](https://leader-w.com/10mm-dc-brush-motor.html) |
| FUET-1230 | C391037 | pípák výbušnin, odpalovače a vlajky; piezo, 4 kHz, asi 10 Kč | [stránka](https://jlcpcb.com/partdetail/C391037) |
| DRV5032ZEDBZR | C266118 | Hallovo čidlo, které chce silný magnet: kolíky výbušnin, lanko miny s lankem, závěr odstřelovací pušky, vlajka ve stojanu | [list](https://www.ti.com/lit/ds/symlink/drv5032.pdf) |
| TP-Link TL-SG1218MP | – | switch, který napájí Anchory | [list](https://static.tp-link.com/upload/product-overview/2026/202609/20260924/TL-SG1218MP%28UN%295.0_datasheet.pdf) |
| cable of category 6 | – | od switche ke každému Anchoru a k serveru | – |
| Raspberry Pi 5, 8 GB | – | server | [list](https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-product-brief.pdf) |

## Věž

Jen to, co nemá žádná jiná věc; čísla jsou v [jejích listech](sheets/README.cs.md).

| součástka | JLCPCB | na co | zdroj |
|---|---|---|---|
| TI IWRL6432WMOD | tam se nenašel | tři radary v podstavci; kdo desku osazuje, tomu se musí poslat | [list](https://www.ti.com/lit/ds/symlink/iwrl6432wmod.pdf) |
| TI IWR6843ISK | – | radar na hlavě | [příručka](https://ti.com/lit/swru546) |
| Samtec QTH-030-01-L-D-A | C2843756 | půlka konektoru IWR6843ISK na straně hlavy; asi 150 Kč | [list](https://extranet.mandieselturbo.com/electronics/datasheets/Samtec/QTH%20Series/Old/QTH.pdf) |
| YDLIDAR SDM18 | – | mapa přepážek | [list](https://akizukidenshi.com/goodsaffix/YDLIDAR_SDM18.pdf) |
| Feetech STS3250, 1 : 345 | – | obě serva | [obchod](https://www.welectron.com/Feetech-STS3250-Serial-Bus-Servo-12-V-50-kgcm) |
| slip ring of 22 mm, 12 circuits of 2 A, such as Adafruit 1196 | – | baterka a RS-485 do otočné části | [stránka](https://www.adafruit.com/products/1196) |
| STM32H743VIT6 | C114409 | procesor podstavce i hlavy | [list](https://datasheet.lcsc.com/datasheet/pdf/880ee2974c46763ce43da1468b8b0b74.pdf?productCode=C114409), DS12110 Rev 7 |
| Amass XT60-F | C98734 | konektor článků, půlka na jejich straně; 30 A | [list](https://mrsdprojects.ri.cmu.edu/2025teamb/wp-content/uploads/sites/84/2025/05/xt60.pdf) |
| Amass XT60-M | C98733 | jeho druhá půlka | totéž |
| JST XH, 5 contacts, B5B-XH-A | C157991 | na desce: tenké dráty tří článků | [list](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf) |
| JST XHP-5 with the same contacts | C144404 | jeho druhá půlka, na článcích | totéž |
| TPS259461L | C3662776 | elektronická pojistka každého serva a hlavy věže | [list](https://www.ti.com/lit/ds/symlink/tps25946.pdf) |

## Spínače

**Stačí jakýkoli obyčejný malý, který po stisku sepne:** na spoušť, pojistku, přepínač, páku, nohu,
odpalovací tlačítko i na zapínací tlačítko. Teče jím čtvrt miliampéru, takže se zlacenými kontakty
vydrží dýl. Tvar se vybere, až bude krabička.

## Ještě není vybráno

Světlo: jestli svítí zbraně, nebo obleky. Kabel se 17 dráty mezi díly ruky nebo nohy a konektor
k němu a taky kabel mezi dvěma deskami hlavy.

## Kolik to stojí

Součástky ze seznamů při deseti věcech najednou, v Kč, bez desek, jejich osazení, kabelů a krabiček
a bez světla obleku, zbraní a věže ([`calc/price.py`](calc/price.py)):

| věc | Kč |
|---|---|
| celý oblek: hlavní jednotka 990, opasek 350, hlava 670, hruď a záda po 240, obě ruce 870, obě nohy 500 | 3 860 |
| zbraň | 870 |
| granát, mina nebo nálož | 1 420 až 1 500 |
| odpalovač | 860 |
| [vlajka](flag/README.cs.md) | 890 |
| [věž](tower/README.cs.md) | 13 000 |

- **ISP3080-UX je skoro všude to nejdražší:** asi 380 Kč u Mouseru, kde se kupuje a odtud se pošle
  výrobci desek; u JLCPCB stojí 1 200. Jeho náhrada MS01SF17 je asi za 310 u DigiKey.
- **Výbušnina stojí tolik kvůli svým 33 infračerveným LED,** dělají z toho asi 500 Kč.
- **Odhadnuté jsou** magnetický konektor, termistory a spínače.

**Co z toho kam jde,** i s počty kusů, je v seznamu ve složce každé věci. Píše ho
[`tools/parts.py`](tools/parts.py) a čísla si bere odsud.

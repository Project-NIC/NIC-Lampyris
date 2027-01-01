# Lampyris, лазерная игра — детали

**Выбранные детали, для чего каждая и её документация.** Назад к [Lampyris](README.ru.md).

Номера во втором столбце — это номера JLCPCB. Каждая плата приходит от производителя уже собранной;
вручную к ней припаивают только провода.

## Процессоры и радио

| деталь | JLCPCB | для чего | источник |
|---|---|---|---|
| STM32H563VGT6 | C18221950 | главный блок | [документация](https://www.st.com/resource/en/datasheet/stm32h563vg.pdf), [загрузчик](https://www.st.com/resource/en/application_note/an5959-migrating-within-the-stm32h5-mcus-stmicroelectronics.pdf) |
| STM32H523RET6 | C22456086 | плата [части тела](suit/README.ru.md#плата-части-тела), семь штук | [документация](https://www.st.com/resource/en/datasheet/stm32h523re.pdf), DS14540 |
| THVD1424RGTR | C5359161 | RS-485: [импульс PPS костюма](suit/main-unit/README.ru.md#линии), восемь штук, и через контактные кольца башни | [документация](https://www.ti.com/lit/pdf/SLLSFQ4) |
| кварц 16 МГц | C13738 | тактирует процессор, по одному на часть | [страница](https://jlcpcb.com/partdetail/C13738) |
| Ebyte E73-2G4M08S1C | C356849 | запястье, радио руки; nRF52840 | [руководство](https://www.rcscomponents.kiev.ua/datasheets/e73-2g4m08s1c_usermanual_v1_9.pdf) |
| Insight SiP ISP3080-UX | C40602885 | UWB и процессор: шлем, оружие, взрывчатка, ручной пульт, флаг, башня, якорь; nRF52833, обе антенны, декларация ЕС TR240802; [покупаем у Mouser](#сколько-это-стоит), не у JLCPCB | [производитель](https://insightsip.com/uwb-and-aoa-bluetooth-modules/isp3080-ux/), [документация](https://www.mouser.com/datasheet/3/1572/1/isp_uwb_DS3080.pdf) |
| u-blox DAN-F10N | – | [GPS](suit/helmet/README.ru.md#gps-для-игры-на-улице) шлема и якоря, только на улице; антенна прямо на нём; у JLCPCB не нашли, около 17 долл. у [Future](https://www.futureelectronics.com/p/semiconductors--wireless-rf--rf-modules-solutions--gps/dan-f10n-00b-u-blox-5204624) | [документация](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf), [руководство по применению](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_IntegrationManual_UBXDOC-963802114-13252.pdf) |
| MinewSemi MS01SF17 | C49827352 | замена для него, с другими площадками; USB он не выводит, и декларацию ЕС на него не нашли | [документация](https://store.minewsemi.com/wp-content/uploads/2024/03/MS01SF1-DW3120_Datasheet_K_EN.pdf) |
| Olimex ESP32-POE-IND | – | якорь | [страница](https://www.olimex.com/Products/IoT/ESP32/ESP32-POE-IND/) |

## Свет

| деталь | JLCPCB | для чего | источник |
|---|---|---|---|
| Vishay TSDP34156 | C511551 | приёмник костюма, в [пластинах](suit/README.ru.md#броня), всего 162, и 16 в [кольце-мишени](tower/README.ru.md#кольцо-мишень) башни: видит оружие, если оно светит, и взрывы | [документация](https://www.vishay.com/docs/82667/tsdp341.pdf) |
| ams OSRAM SFH 4240-Z | C2900322 | [взрыв](explosives/README.ru.md#в-кого-она-попадает) взрывчатки, инфракрасный: 33 штуки, [одиннадцать рядов по три при 200 мА](explosives/README.ru.md#в-кого-она-попадает); 940 нм, 55 мВт при 100 мА, переключается за 12 нс; он же замена для SFH 4725AS, с другими площадками | [документация](https://jlcpcb.com/partdetail/C2900322) |
| AO3400A | C20917 | включает инфракрасный свет: взрывчатка, оружие, которое светит, костюм, который светит | [документация](http://www.aosmd.com/pdfs/datasheet/AO3400A.pdf) |
| MCP4017, 10 кОм | C48820138 | задаёт яркость инфракрасного света: взрывчатка, оружие, которое светит | [документация](https://ww1.microchip.com/downloads/en/DeviceDoc/22147a.pdf) |
| HL-AM-2835H421W-S1-08-HR3, 5 000 К | C210317 | белая вспышка взрывчатки, свечение [флага](flag/README.ru.md), [маяк](tower/README.ru.md#маяк) башни; подойдёт любой белый 2835 на 60 мА | [документация](https://jlcpcb.com/partdetail/C210317) |
| Samsung LM281B+ Pro, 5 000 К: SPMWH1228MD5WAR0VL или SPMWH1228FD5WAR0VG | – | кандидат для белой вспышки: длительно выдерживает 200 или 300 мА, а при 65 мА даёт около 38 или 34 лм | документация VG, Rev. 1.0 от 25 февраля 2021; собственную документацию VL не читали: ток взят у соседней группы VK, свет — из каталога Samsung |
| AL8843SP-13 | C507866 | держит ток белой вспышки | [документация](https://jlcpcb.com/partdetail/C507866) |
| SS34 | C8678 | его диод | [страница](https://jlcpcb.com/partdetail/C8678) |
| LTR-329ALS-01 | C284894 | свет вокруг: шлем, взрывчатка, флаг, башня | [страница](https://jlcpcb.com/partdetail/C284894) |
| TMP1075DGKR | C2864807 | [термометр](PRINCIPLE.ru.md#термометр): шлем; по желанию в оружии, взрывчатке и башне | [документация](https://www.ti.com/lit/ds/symlink/tmp1075.pdf) |

**Только если со [светом](README.ru.md) решится именно так,** а это не решено:

| деталь | JLCPCB | для чего | источник |
|---|---|---|---|
| ams OSRAM SFH 4725AS A01 | C2900419 | свет оружия, если светит оружие; перед ним 10 Ом | [документация](https://jlcpcb.com/partdetail/C2900419) |
| STM32H523CCU6 | C23898421 | читает свет в [головке оружия](guns/README.ru.md#головка), если светит костюм; 7 × 7 мм; замена — STM32H523RET6 | [документация](https://www.st.com/resource/en/datasheet/stm32h523re.pdf), DS14540 |
| TI ADS8864IDGSR | C2670121 | АЦП этой головки, 16 бит, 400 000 измерений в секунду; тип не согласован | [документация](https://www.ti.com/lit/ds/symlink/ads8864.pdf), SBAS572B |
| Commonlands CBP940 | – | фильтр на 940 нм перед отверстием этой головки, диаметр 10 мм, ширина полосы около 80 нм, 9 долл.; не согласован | [страница](https://commonlands.com/products/940nm-bandpass-filter) |
| две целые линзы из прозрачного акрила | – | трубка оружия, кто бы ни светил: диаметр 34,5 мм с фокусом 106 мм и 16,5 мм с фокусом 65 мм; [ещё три пары](guns/README.ru.md#какие-линзы) | [передняя](https://pgi-shop.de/en/acrylic-lens-oe-34.5-mm-f-106-mm/), [малая](https://pgi-shop.de/acrylglas-linse-oe-16-5-mm-f-65-mm/) |
| Vishay VBPW34FAS | C413453 | PIN-фотодиод оружия, если светит костюм: 7,5 мм² со встроенным фильтром, от 780 до 1 050 нм; самый чувствительный на 940 нм | [документация](https://www.vishay.com/docs/81127/vbpw34fa.pdf), Rev. 1.3, страница 1 и рис. 6 |
| TI OPA2365 | – | его усилитель, два в одном корпусе | [документация](https://www.ti.com/lit/ds/symlink/opa365.pdf), Rev. G |
| инфракрасная лента 940 нм, 2835, ширина 8 мм, на 12 В: 120 светодиодов на метр с 330 Ом или 240 с 470 Ом | – | на края пластин, если светит костюм: три катушки по 5 м на средний костюм, 30 или 51 долл. за штуку; [доводы за каждую](suit/README.ru.md#броня) и за ленту на заказ с XL-2835IR-T202, C5221243 | [120](https://www.superlightingled.com/850nm-security-near-infrared-flood-light-strip-600led-2835-ir-tape-p-7088.html), в заголовке 850 нм, 940 выбирают там же; [240](https://www.superlightingled.com/high-ir-emittance-smd2835-940nm-ir-led-strip-light-p-7253.html) |
| UCC27517DBVR | C99395 | драйвер каждого AO3400A: ленты костюма, который светит, по одному на часть тела, вместе со вторым TPS62933; взрывчатка, оружие, которое светит, ствол башни; код идёт на IN+, IN− на землю, 1 мкФ у питания | [страница](https://jlcpcb.com/partdetail/C99395) |

**TSDP34156 читается на [9 520 бод](PRINCIPLE.ru.md#код-в-свете),** это ещё надо проверить. В
бите 6 периодов несущей, меньше приёмник не принимает; производитель так [указывает его для 9 600
бод](sheets/README.ru.md). Несущая тогда 57,1 кГц, на 0,8 % в стороне от 57,6, на которые приёмник
настроен; он слышит полосу шириной около 8 кГц, так что это не мешает. Длительно он принимает по
документации 7 777 бит в секунду; больше он получил бы, только если бы на него в каждом цикле
светили почти все. Если 9 520 не подойдёт, восемь периодов на бит дают 7 168 бод и 64 окна: меняются
только программы.

## Питание

| деталь | JLCPCB | для чего | источник |
|---|---|---|---|
| BQ25798 | C2876593 | зарядная микросхема | [документация](https://www.ti.com/lit/ds/symlink/bq25798.pdf) |
| BQ40Z50-R2 | C2845123 | защита элементов | [документация](https://www.ti.com/lit/ds/symlink/bq40z50-r2.pdf), [руководство](https://www.ti.com/lit/ug/sluubk0b/sluubk0b.pdf) |
| Littelfuse 0451005.MRL | C48467 | плавкий предохранитель элементов, 5 А, 6,1 × 2,7 мм; в башне его нет | [документация](https://jlcpcb.com/partdetail/C48467) |
| AON7544 | C315567 | два транзистора защиты, в башне четыре | [документация](https://jlcpcb.com/partdetail/C315567) |
| TPS62933 | C3200405 | каждый импульсный преобразователь | [документация](https://www.ti.com/lit/ds/symlink/tps62933.pdf) |
| TPS25961 | C5571272 | электронные предохранители ветвей костюма | [документация](https://www.ti.com/lit/ds/symlink/tps25961.pdf) |
| TPS70950 | C96028 | 5,0 В для USB модуля ISP3080-UX | [документация](https://www.ti.com/lit/ds/symlink/tps709.pdf) |
| B5819W | C8598 | диод у вибромотора | [страница](https://jlcpcb.com/partdetail/C8598) |
| TPS7A2033 | C2862740 | 3,3 В для микросхем и ещё одна штука для вибромотора | [документация](https://www.ti.com/lit/ds/symlink/tps7a20.pdf) |
| NIV1161MTWTAG | C2902289 | защита линий данных USB | [документация](https://www.onsemi.com/pdf/datasheet/niv1161-d.pdf) |
| термистор 103AT-2, 10 кОм | – | два на элементах каждого устройства | назван в документации зарядной микросхемы |
| SMF12A | C19077506 | гасит выбросы на питании | [страница](https://jlcpcb.com/partdetail/C19077506) |

## Элементы

Все LiFePO4, 3,2 В, с плоскими концами, кроме тех, что в башне. Токи длительные, как их указывают
производители.

| деталь | JLCPCB | для чего | источник |
|---|---|---|---|
| FBTECH IFR18650, 2 000 мА·ч | – | оружие, взрывчатка, ручной пульт, флаг; 6 А, 18,4 × 65,3 мм, 44 г; 45 чешских крон | [документация](https://www.mivvyenergy.cz/en/index.php?controller=attachment&id_attachment=254), [магазин](https://www.mivvyenergy.cz/en/battery-cells/cylindrical-cells/cell-lifepo4-2000mah-32v-fbtech-ifr18650.html) |
| FBTECH 26700, 5 000 мА·ч | – | костюм; 15 А, 26,4 × 72 мм, 97 г; 99 крон | [документация](https://www.mivvyenergy.cz/en/index.php?controller=attachment&id_attachment=157), [магазин](https://www.mivvyenergy.cz/en/battery-cells/cylindrical-cells/cell-lifepo4-5000mah-32v-fbtech-26700fs.html) |
| EVE C40, 20 А·ч | – | башня; 60 А, резьба M6 на 6 Н·м, 40,5 × 135 мм, 356 г; 299 крон | [документация](https://www.mivvyenergy.cz/en/index.php?controller=attachment&id_attachment=152), [магазин](https://www.mivvyenergy.cz/en/battery-cells/cylindrical-cells/cell-lifepo4-20ah-32v-eve-c40-grade-a.html) |
| JGNE JGCFR26650-4500, 4,5 А·ч | – | замена для элементов костюма; 13,5 А по данным магазина, документацию не нашли | [магазин](https://www.nkon.nl/en/jgne-26650-4500mah-13-5a-lifepo4-3-2v.html) |

## Разъёмы, кабель и остальное

| деталь | JLCPCB | для чего | источник |
|---|---|---|---|
| Promax NF2347-05B, NC2347-05B | – | магнитный разъём и его кабель | [Promax](https://promaxpogopin.com/magnetic-connectors/waterproof/) |
| Amass XT30U-F | C99102 | ток элементов; в башне ток контактных колец; 15 А | [руководство](https://www.rotorama.com/assets/docs/b44c1efac18d74bc06d6cbcc02bbcd47/45426-1/manual-xt30u-en.pdf) |
| Amass XT30U-M | C99101 | его вторая половина | то же |
| JST XH, 4 контакта, B4B-XH-A | C144395 | на плате: тонкие провода элементов, в башне RS-485 у контактных колец; 3 А | [документация](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf) |
| JST XHP-4 с контактами SXH-001T-P0.6 | C144403, C140573 | его вторая половина, на проводах | то же |
| KT-0603R, красный светодиод | C2286 | показывает состояние: оружие, взрывчатка, ручной пульт, флаг, основание башни; на запястье — [чья это рука](suit/arm/README.ru.md#что-говорит-светодиод) | [страница](https://jlcpcb.com/partdetail/C2286) |
| KT-0805G, зелёный светодиод | C2297 | индикатор заряда, пять штук прямо на трёх выводах защиты | [страница](https://jlcpcb.com/partdetail/C2297), [плата TI](https://www.ti.com/lit/ug/sluuav7c/sluuav7c.pdf) |
| JST GH, 2 контакта, SM02B-GHS-TB(LF)(SN) | C189893 | провода к контактам взрывчатки и ручного пульта; защёлкивается и ни к какому другому разъёму не подходит | [страница](https://jlcpcb.com/partdetail/C189893) |
| JST GH, 6 контактов, SM06B-GHS-TB(LF)(SN) | C133065 | провода между платой UWB в шлеме и [её GPS](suit/helmet/README.ru.md#gps-для-игры-на-улице) | [страница](https://jlcpcb.com/partdetail/C133065) |
| неодимовый магнит, цилиндр 6 × 6 мм | – | напротив датчиков Холла: чеки, леска, затвор, подставка флага | [`calc/magnet.py`](calc/magnet.py) |
| JST GH, 8 контактов, SM08B-GHS-TB(LF)(SN) | C265111 | первая загрузка программы, на каждой плате с процессором | [документация](https://www.farnell.com/datasheets/5438.pdf) |
| Molex Picoflex 90327-0308, 90814-0808 | C17451611, C17695965 | кабели костюма | [документация](https://www.farnell.com/datasheets/5520.pdf) |
| Molex Picoflex 90327-0310, 90814-0810 | C392186, C588744 | кабель пояса | то же |
| патч-корд AWG 26/7, изоляция 0,9 мм | – | все кабели костюма | [один из подходящих](https://www.prysmian.com/sites/www.prysmian.com/files/media/documents/uc03u26p_e_0.pdf) |
| LCM1027A2445F | C2759984 | вибромотор оружия, взрывчатки, ручного пульта, флага, а также головы, рук и ног | [документация](https://jlcpcb.com/partdetail/C2759984), [производитель](https://leader-w.com/10mm-dc-brush-motor.html) |
| FUET-1230 | C391037 | пищалка взрывчатки, ручного пульта и флага; пьезо, 4 кГц, около 10 крон | [страница](https://jlcpcb.com/partdetail/C391037) |
| DRV5032ZEDBZR | C266118 | датчик Холла, которому нужен сильный магнит: чеки взрывчатки, леска мины с растяжкой, затвор снайперской винтовки, флаг в подставке | [документация](https://www.ti.com/lit/ds/symlink/drv5032.pdf) |
| TP-Link TL-SG1218MP | – | коммутатор, который питает якоря | [документация](https://static.tp-link.com/upload/product-overview/2026/202609/20260924/TL-SG1218MP%28UN%295.0_datasheet.pdf) |
| кабель категории 6 | – | от коммутатора к каждому якорю и к серверу | – |
| Raspberry Pi 5, 8 ГБ | – | сервер | [документация](https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-product-brief.pdf) |

## Башня

Только то, чего нет ни в одном другом устройстве; числа — в [её документации](sheets/README.ru.md).

| деталь | JLCPCB | для чего | источник |
|---|---|---|---|
| TI IWRL6432WMOD | там не нашли | три радара в основании; тому, кто собирает плату, их надо прислать | [документация](https://www.ti.com/lit/ds/symlink/iwrl6432wmod.pdf) |
| TI IWR6843ISK | – | радар на голове | [руководство](https://ti.com/lit/swru546) |
| Samtec QTH-030-01-L-D-A | C2843756 | половина разъёма IWR6843ISK со стороны головы; около 150 крон | [документация](https://extranet.mandieselturbo.com/electronics/datasheets/Samtec/QTH%20Series/Old/QTH.pdf) |
| YDLIDAR SDM18 | – | карта перегородок | [документация](https://akizukidenshi.com/goodsaffix/YDLIDAR_SDM18.pdf) |
| Feetech STS3250, 1 : 345 | – | оба сервопривода | [магазин](https://www.welectron.com/Feetech-STS3250-Serial-Bus-Servo-12-V-50-kgcm) |
| контактные кольца 22 мм, 12 цепей по 2 А, например Adafruit 1196 | – | батарея и RS-485 в поворотную часть | [страница](https://www.adafruit.com/products/1196) |
| STM32H743VIT6 | C114409 | процессор основания и процессор головы | [документация](https://datasheet.lcsc.com/datasheet/pdf/880ee2974c46763ce43da1468b8b0b74.pdf?productCode=C114409), DS12110 Rev 7 |
| Amass XT60-F | C98734 | разъём элементов, половина на их стороне; 30 А | [документация](https://mrsdprojects.ri.cmu.edu/2025teamb/wp-content/uploads/sites/84/2025/05/xt60.pdf) |
| Amass XT60-M | C98733 | его вторая половина | то же |
| JST XH, 5 контактов, B5B-XH-A | C157991 | на плате: тонкие провода трёх элементов | [документация](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf) |
| JST XHP-5 с такими же контактами | C144404 | его вторая половина, на элементах | то же |
| TPS259461L | C3662776 | электронный предохранитель каждого сервопривода и головы башни | [документация](https://www.ti.com/lit/ds/symlink/tps25946.pdf) |

## Кнопки и контакты

**Подойдёт любая обычная маленькая кнопка, которая при нажатии замыкается:** для спуска,
предохранителя, переводчика огня, рычага, ступни, подрыва и для кнопки включения. Через неё идёт
четверть миллиампера, поэтому с позолоченными контактами она прослужит дольше. Форму выберем вместе
с корпусом.

## Ещё не выбрано

Свет: светит оружие или костюмы. Кабель на 17 проводов между частями руки или ноги и его разъём, а
также кабель между двумя платами головы.

## Сколько это стоит

Детали по спискам сразу на десять устройств, в кронах, без плат, их сборки, кабелей, корпусов и без
света костюма, оружия и башни ([`calc/price.py`](calc/price.py)):

| устройство | крон |
|---|---|
| весь костюм: главный блок 990, пояс 350, голова 670, грудь и спина по 240, обе руки 870, обе ноги 500 | 3 860 |
| оружие | 870 |
| граната, мина или заряд | от 1 420 до 1 500 |
| ручной пульт | 860 |
| [флаг](flag/README.ru.md) | 890 |
| [башня](tower/README.ru.md) | 13 000 |

- **ISP3080-UX — самая дорогая деталь почти везде:** около 380 крон у Mouser, где его покупают и
  отправляют изготовителю плат; у JLCPCB он стоит 1 200. Его замена MS01SF17 — около 310 у DigiKey.
- **Взрывчатка стоит столько из-за своих 33 инфракрасных светодиодов,** на них уходит около 500
  крон.
- **Оценены на глаз** магнитный разъём, термисторы и кнопки.

**Что из этого куда идёт,** с количеством, — в списке в папке каждого устройства. Его пишет
[`tools/parts.py`](tools/parts.py), а номера берёт отсюда.

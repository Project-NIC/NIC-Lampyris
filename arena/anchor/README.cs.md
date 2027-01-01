<div align="center">

# Anchor

**UWB na stropě: slyší tagy, potvrzuje je a posílá dál.**

↑ [Aréna](../README.cs.md) · [Lampyris](../../README.cs.md)

</div>

---

![Anchor v blocích](blocks.cs.svg)

Je v plastové krabičce a ke každému vede jeden kabel kategorie 6: Ethernet i s napájením. Olimex
mluví rychlostí 100 Mb/s; Anchoru stačí necelý jeden.

| součástka | kusů | na co |
|---|---|---|
| Olimex ESP32-POE-IND | 1 | Ethernet i s napájením a procesor ESP32 |
| Insight SiP ISP3080-UX | 1 | UWB a procesor nRF52833 |
| TPS7A2033 | 1 | dělá mu 3,3 V z 5 V od Olimexu |
| u-blox DAN-F10N | 0 nebo 1 | [GPS, jen venku](../../suit/helmet/README.cs.md#gps-na-hraní-venku), na vlastní desce |
| JST GH, 8 kontaktů | 1 | [jeho první program](../../PROGRAM.cs.md#první-program), s 10 kΩ |

- **Deska UWB** s ISP3080-UX, jeho napájením a konektorem je [ta malá z
  helmy](../../suit/helmet/README.cs.md), jen bez čidla světla a teploměru. Data má na konektoru
  UEXT Olimexu a napájení na vývodu +5V konektoru EXT1, protože UEXT dává jen 3,3 V
  ([manuál](https://raw.githubusercontent.com/OLIMEX/ESP32-POE/master/DOCUMENTS/ESP32-POE-user-manual.pdf),
  2.2 a 2.6).
- **Svou práci dělá sám:** odemkne, co slyší, přes UWB [to
  potvrdí](../../RADIO.cs.md#co-říkají-anchory) a pošle na server i s časem, kdy to přišlo. Co mu dá
  server, řekne ve své přihrádce cyklu.
- **Jeho dva procesory spolu mluví přes TX a RX na 1 MBd,** víc nRF52833 neumí. Když všichni říkají
  nejdelší zprávu, má tahle linka práci 84 % času ([`calc/cycle.py`](../../calc/cycle.py)).
- **Hodiny** si drží podle [zpráv ostatních
  Anchorů](../../RADIO.cs.md#jedny-hodiny-pro-všechny-anchory).
- **V hale zůstávají Wi-Fi a Bluetooth v ESP32 vypnuté:** 2,4 GHz patří zápěstím a tomu, co drží.
- **USB a Ethernet nikdy zároveň:** Olimex není od napájení z Ethernetu galvanicky oddělený.
- **Visí půl metru od stropu i od stěn,** nikdy ne blíž než 15 cm, všechny zhruba ve stejné výšce a
  tak, aby na sebe viděly ([radí ti, kdo to stavěli](https://arxiv.org/pdf/2112.04839), 6.3); na pár
  centimetrů kolem nesmí být kov. Pak se jeho místo změří laserem na 2 cm, protože o kolik je vedle
  on, [o tolik jsou vedle i hráči](../../RADIO.cs.md#jak-přesná-je-poloha).
- **Deska UWB stojí v krabičce na výšku** a kolem antény [není žádná
  měď](../../suit/helmet/README.cs.md). Kam má být natočená, se musí nejdřív změřit.
- **Krabička není jen proti prachu:** v proudícím vzduchu se krystal rozchází skoro o 1 ppm, v
  krabičce o 0,1 ([TALLA](https://pablocorbalan.com/files/papers/talla-ipin19.pdf), oddíl V).
- **V hale** visí ze stropu, hřiště je má [bez kabelu](#venku-bez-kabelu).

## Hlídá pásmo

**nRF52833 má vedle UWB i vlastní rádio na 2,4 GHz,** je to stejný čip jako ve zbraních, a v Anchoru
to rádio nemá nic jiného na práci. Každý Anchor proto poslouchá, jak silně je pásmo obsazené,
pokaždé jeho kousek, a hlásí to serveru.

- **Jeden kanál zabere 0,13 ms** ([nRF52833
  v1.0](https://datasheet.lcsc.com/datasheet/pdf/6ce5772b3d1ea845598860cb92d0e562.pdf?productCode=C504799),
  6.18.13.3). S pěti v každém cyklu obejde celé pásmo za vteřinu.
- **Server předem ví, která pásma jsou čistá,** takže když je některé
  [zarušené](../../RADIO.cs.md#rádio-na-krátkou-vzdálenost), jen řekne, kam přejít. Zápěstí neříkají
  nic, jen že ztrácejí zprávy.

## Venku bez kabelu

Stejný Anchor dostane baterku, [desku s GPS](../../suit/helmet/README.cs.md#gps-na-hraní-venku) a
zapne se mu Wi-Fi. [Kolik jich je a proč](../README.cs.md#venku), stojí u arény.

- **S hráči mluví přes nRF na 2,4 GHz,** ne přes UWB, ve [stejném
  cyklu](../../RADIO.cs.md#venku-bez-uwb). Pásmo tam nehlídá.
- **S ostatními Anchory mluví přes Wi-Fi v ESP32.** Výrobce na to má hotový program,
  [ESP-WIFI-MESH](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/esp-wifi-mesh.html):
  každý kus předává dál, co říkají ostatní, a když jeden zmlkne, najdou si do pár vteřin samy jinou
  cestu. Jeden skok trvá 10 až 30 ms, takže z kraje největšího hřiště v tabulce je to pod 0,2 s.
- **Wi-Fi má sama pro sebe kanál 1, 2402 až 2422 MHz, široký 20 MHz,** a všechna pásma nRF [leží nad
  ním](../../RADIO.cs.md#venku-bez-uwb). Wi-Fi na 5 GHz ESP32 nemá.
- **Když mluví jeho Wi-Fi, je jeho nRF hluché,** ať je kanál jakýkoli, protože jsou v jedné krabici.
  Je to zlomek milisekundy; koho přeslechl, ten to v dalším cyklu řekne znovu.
- **Baterka:** powerbanka do USB na Olimexu. ESP32 bere [100
  mA](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf), když
  poslouchá, nRF a GPS asi 30, Ethernet je vypnutý; podle výpočtu tak 10 Ah vydrží dva dny.
- **Větší anténu** má stejná deska ve verzi
  [ESP32-POE-EA-IND](https://raw.githubusercontent.com/OLIMEX/ESP32-POE/master/DOCUMENTS/ESP32-POE-user-manual.pdf).
- **Není vyzkoušené,** jak daleko je to slyšet v lese a jak se obě rádia snesou v jedné krabici.

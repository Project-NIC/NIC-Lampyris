<div align="center">

# Aréna

**Anchory na stropě, jejich switch a malý server.**

↑ [Lampyris](../README.cs.md)

</div>

---

![Aréna v blocích](blocks.cs.svg)

| část | kusů | co dělá |
|---|---|---|
| [Anchor](anchor/README.cs.md) | 5 až 128 | UWB na stropě: slyší tagy, potvrzuje, posílá dál |
| TP-Link TL-SG1218MP | 1 na každých 16 Anchorů | [switch](#switch), napájí Anchory |
| [server](server/README.cs.md) | 1 | Raspberry Pi 5: hledá polohy a předává příkazy |
| kabel kategorie 6 | kolik je Anchorů a switchů dohromady | jeden ke každému Anchoru, jeden mezi dvěma switchi, jeden k serveru |

Všechno je spojené kabelem, to je nejjistější. Anchory spolu přesto mluví i přes UWB, kvůli [svým
hodinám](../RADIO.cs.md#jedny-hodiny-pro-všechny-anchory).

## Kolik Anchorů

| aréna | Anchorů | nic nepřekáží | zakrytá třetina cest | zakrytá polovina |
|---|---|---|---|---|
| 15 × 15 m | 5, v rozích a uprostřed | 100 % | 46 % | 18 % |
| 20 × 20 m | 6, 2 × 3 | 100 % | 68 % | 35 % |
| 30 × 30 m | 9, 3 × 3 | 100 % | 95 % | 71 % |
| 35 × 35 m | 12, 3 × 4 | 100 % | 99 % | 88 % |
| 45 × 45 m | 16, 4 × 4 | 100 % | 98 % | 88 % |

Podíly jsou ze zpráv, ze kterých se najde poloha; každou musí slyšet aspoň čtyři Anchory (spočítal
to [`calc/radio.py`](../calc/radio.py), helma na hlavě, Anchory 4 m vysoko a slyší na 35 m). **Víc
Anchorů nechce velikost, ale úkryty:** na malou otevřenou halu jich stačí pět, se stěnami je i v ní
lepší devět. Hráč mluví 8krát za vteřinu, takže jedna ztracená poloha nevadí.

**Nad šestnáct Anchorů** se jde ve větší hale, nebo v nízké s hodně přepážkami. Rádio zůstává, jak
je: ty vzdálené [mluví naráz](../RADIO.cs.md#víc-anchorů-než-přihrádek). Spočítané je to do 128.

## Příklad s přepážkami

![Hala s přepážkami shora, s devíti Anchory a jejich kabely](plan.cs.svg)

**Hala 16 × 24 m, asi pro 35 až 40 hráčů** při [asi 10 m² na
jednoho](https://lasertag.com/laser-tag-facility-layout/). Plán je náš, podle [postavených
arén](https://cdn.asp.events/CLIENT_DMG_Even_3A648F5C_9502_5004_99E8F7AED794D022/sites/SEA-2023-Arabic/media/libraries/brochures/11627-iCOMBAT_Arena_Designs_Web-29-Dergham-Ziad.pdf)
(iCOMBAT, strany 11 a 14): dva starty v protějších rozích, kóje se dvěma východy, mezi nimi ulice.
Přepážky jsou z dřevotřísky 19 mm, jedné z desek, ze kterých je staví [výrobce
arén](https://d123hqvkzp3isa.cloudfront.net/p/images/cms2/12/arena-construction-notes.pdf).

**Čím výš Anchory visí, tím líp,** protože vidí na hráče přes přepážky. Tolik míst ze 100 vidí přímo
aspoň čtyři Anchory:

| hala | Anchorů | pod 3,2 m | 4 m | 5 m | 6 m | 8 m |
|---|---|---|---|---|---|---|
| 16 × 24 m | 9, 3 × 3 | 32 | 64 | 79 | 87 | 93 |
| 16 × 24 m | 16, 4 × 4 | 79 | 92 | 97 | 99 | 100 |
| 32 × 24 m, plán dvakrát | 12, 4 × 3 | 31 | 68 | 85 | 92 | 96 |
| 32 × 48 m, plán čtyřikrát | 16, 4 × 4 | 27 | 69 | 86 | 92 | 97 |

- **Dřevotříska rádio jen zeslabí,** o 2,5 až 5 dB na desku. Anchory hráče slyší i přes ni, takže v
  každém řádku tabulky se jeho poloha najde aspoň na 99 místech ze 100. V 95 případech ze 100 je
  vedle nejvýš asi o půl metru.
- **Překližka ubere 7 až 13 dB.** Pod 3,2 m ho pak devět Anchorů najde na 88 místech ze 100 v malé
  hale a šestnáct na 65 ve velké; pod 5 m na všech a na 96.
- **Plech nepustí nic;** tam platí jen to, co je v tabulce.
- **Dítě** s helmou ve výšce 1,2 m je přímo vidět míň: devět Anchorů ho vidí na 7 místech ze 100 pod
  3,2 m a na 62 pod 5 m. Přes dřevotřísku je slyšet taky, aspoň na 97.
- **Anchory visí u stěn a uprostřed,** 0,6 m od stěny. Když jsou ty krajní 3 m od stěn, je poloha
  vedle o 0,8 až 1,1 m.

Spočítal to [`calc/arena.py`](../calc/arena.py). Odhad jsou přepážky vysoké 2,4 m a helma ve výšce
1,7 m. Nepočítají se těla hráčů ani druhé patro, pod které Anchory ze stropu nevidí.

## Venku

**Stejné Anchory visí na stromech nebo na sloupcích každých 30 m, každý má baterku a místo kabelu
si mezi sebou povídají přes Wi-Fi.** Hráče najde GPS v helmách a dá jim i čas. UWB je vypnuté: za
strom nevidí, kdežto druhé rádio ve stejném modulu ano.

| | v hale | venku |
|---|---|---|
| poloha hráče | UWB, slyšet ho musí čtyři Anchory: [asi na 10 cm](../RADIO.cs.md#jak-přesná-je-poloha) | GPS: na [0,8 m](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf) v půlce případů, když stojí pod volným nebem (R05, tabulka 1) |
| společný čas | z Anchorů | [z GPS](../RADIO.cs.md#venku-bez-uwb) |
| hráč s Anchorem | UWB, 6,5 GHz | nRF, 2,4 GHz; stačí jeden Anchor |
| Anchor s Anchorem | kabel | [Wi-Fi, kanál 1](anchor/README.cs.md#venku-bez-kabelu) |
| napájení Anchoru | kabel | baterka |
| cyklus, zprávy, zámek | [naše](../RADIO.cs.md#cyklus) | stejné |

K obleku přibude jen [malá deska s GPS](../suit/helmet/README.cs.md#gps-na-hraní-venku), zbraně,
výbušniny a vlajky zůstanou, jak jsou.

| hřiště | Anchorů | k nejbližšímu nejvýš |
|---|---|---|
| 55 × 55 m, jako [Opava](https://www.lasertag-opava.cz/), 3 000 m² | 4 | 19 m |
| 75 × 75 m, jako [Tuřany](https://www.kudyznudy.cz/aktivity/outdoor-lasergame-v-turanech), 5 600 m² | 9 | 18 m |
| 100 × 100 m | 16 | 18 m |
| 190 × 190 m, jako les v [Trmicích](https://armaareal.cz/laser-game), 35 000 m² | 49 | 19 m |

Ta tři hřiště jsou z Česka, velikost udávají provozovatelé a tady se berou jako čtverec; spočítal to
[`calc/outdoor.py`](../calc/outdoor.py). V otevřeném poli můžou viset dál od sebe.

- **Nic se nevyměřuje.** Anchory se jen pověsí, protože polohu dává GPS.
- **Jeden z nich je se serverem spojený kabelem,** nejlíp ten uprostřed.
- **Kde hráče žádný Anchor neslyší, hraje dál:** čas má z GPS. O jeho zásazích se server dozví, až
  když zase přijde k nějakému Anchoru, do té doby si je oblek pamatuje; a ani jemu mezitím hra
  neřekne, že je vyřazený.
- **GPS mají jen helmy a Anchory.** Výbušnina je tam, kde stál hráč, který ji odjistil, vlajka tam,
  kde je ten, kdo ji nese; kdo to je, [řeknou samy](../REGISTERS.cs.md). Místo věže se do serveru
  zapíše, když se postaví.
- **Poloha stačí na mapu, na zóny a na to, kdo je komu blízko,** ne na to, na které straně zdi někdo
  stojí. U zdí a pod stromy to bude horší; o kolik, to se musí zkusit.
- **Kdo dostal zásah, řekne světlo,** jako v hale. Slunce zkrátí jeho dosah; o kolik, to se musí
  zkusit taky.

## Kdo rozhoduje

**Věci říkají, co se stalo, hra říká, co to znamená,** a server to mezi nimi nosí:

| o čem se rozhoduje | kdo o tom rozhodne |
|---|---|
| čí je zbraň | [zbraň a ruka](../RADIO.cs.md#párování-a-odemknutí), když ho pustí její registr |
| koho to trefilo a do kterých částí | kdo viděl světlo: oblek, zbraň nebo věž |
| co udělá zásah nebo výbuch | hra: [zakáže](../REGISTERS.cs.md#hráč) zbraň, ruku, nebo celý oblek |
| čí je výbušnina a komu se počítá | hra, podle [seznamu na serveru](server/README.cs.md) |
| kdo výbušninu odjistí a kdo ji zajistí | výbušnina, podle [svých registrů](../explosives/README.cs.md#kdo-ji-zajistí) a zápěstí u ní |
| kdy vybuchne granát nebo mina | výbušnina sama |
| kdy vybuchne nálož | kdo zmáčkne její [odpalovač](../explosives/transmitter/README.cs.md) |
| kdy střílí věž | věž |

## Switch

- **TP-Link TL-SG1218MP:** šestnáct gigabitových portů, které napájí Anchory, a další dva bez
  napájení; jeden z nich jde k serveru. Všech šestnáct je tak pro Anchory.
- **Nad šestnáct Anchorů** přijde na každých šestnáct další switch, spojují se do řady přes porty
  bez napájení a server je na konci řady. 32 Anchorů má tedy dva switche a 128 jich má osm. Poslední
  kabel pak nese nejvýš asi 86 Mb/s ze svých 1 000 ([`calc/cycle.py`](../calc/cycle.py)).
- **Dohromady dá 250 W.** Port 802.3af bere nejvýš 15,4 W, takže se do nich vejde i šestnáct
  Anchorů.
- **Druhý port bez napájení** je pro to, co potřebuje aplikace. Když je to přístupový bod Wi-Fi,
  jede jen na 5 GHz: 2,4 GHz patří zápěstím a tomu, co drží, a na 6 by zasahoval do [kanálu
  UWB](../RADIO.cs.md#kanál).
- **Server a switch stojí v teple,** i když je hřiště v mrazu: jsou dělané na 0 až 70 °C a 0 až
  50 °C.

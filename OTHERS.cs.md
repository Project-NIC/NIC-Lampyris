# Lampyris, laserová hra — jak to dělají jiní

Zpět na [Lampyris](README.cs.md). Je to vyčtené ze stránek výrobců, z příruček, patentů a
aplikačních poznámek. Čísla jsou to, co tvrdí výrobci; nic z toho jsme neměřili. Co se nedalo
otevřít, u toho to stojí.

## Kdo dal dohromady něco podobného

**Nejdřív jsme hru navrhli a teprve potom hledali, jestli už to někdo nedělá, ne obráceně.** Nikdo z
téhle tabulky nás proto neinspiroval: našli jsme je, až když byl návrh nakreslený. Jak se dělají
běžné laser game, to jsme si četli už při návrhu, a je to [níž na stránce](#kdo-svítí).

**Celek se nenašel u nikoho,** jen jeho kousky, každý u někoho jiného. Ke každému je pod tabulkou
krátký výtah a odkaz, kde si přečíst zbytek.

Neprohledaly se Reddit ani patentové úřady Číny, Koreje a Japonska a patenty tu nejsou posouzené
právně. Ceny jsou od výrobců, bez daně.

| kdo | odkud | co dělá | za kolik |
|---|---|---|---|
| [diplomka VUT](#uwb-v-laser-aréně-diplomka-z-brna) s Laser arénou Písek | Česko, 2025 | poloha hráčů v aréně přes UWB | studie |
| [Ubisense a DSCI](#uwb-a-zásahy-dohromady-americká-armáda) pro armádu | USA, 2005 | poloha přes UWB a zásahy dohromady | neuvádí |
| [Cubic](#cíl-svítí-a-zbraň-čte-cubic) | USA, 2019 | cíl svítí a zbraň čte | jen patent |
| [SureFire](#každé-světlo-má-svoji-frekvenci-surefire) | USA, 2011 | každé světlo má svou frekvenci | jen přihláška patentu |
| [Krauss-Maffei](#světla-jedno-po-druhém-podle-rádia-krauss-maffei) | Německo, 1984 | světla jedno po druhém podle rádia | jen přihláška patentu |
| [Laser Ammo](#části-těla-v-prodeji) | USA, laser z Izraele | 6 čidel na hlavu, tělo a končetiny | 1 500 USD sada |
| [Mingxin](#části-těla-v-prodeji) | Čína | 30 přijímačů v 10 částech těla | neuvádí |
| [Boyu](#části-těla-v-prodeji) | Čína | 36 přijímačů po těle | neuvádí |
| [Laserwar](#mina-která-trefuje-světlem-cerberus-od-laserwaru) | Rusko | mina, která trefuje světlem; vesty a zbraně | vesta 14 700 až 19 200 rublů, zbraň většinou 28 000 až 63 000; mina v ceníku není |
| [Serious Simulations](#granát-který-pozná-úkryt-serious-simulations) | USA | cvičný granát a miny, které poznají úkryt | neuvádí |
| [LasersAndLogic](#věž-která-střílí-sama-lasersandlogic) | GitHub, 2013 | věž, která střílí sama | amatérské, nedokončené |
| [open-laser-tag](#otevřené-návrhy) | GitHub | zbraň s ESP32 a hra v telefonu | zdarma, GPL-3.0 |
| [OpenLaserTag](#otevřené-návrhy) | GitHub | zbraň s Arduinem a vesta | bez licence, nedokončené |

### UWB v laser aréně: diplomka z Brna

[Diplomka][brno] z Vysokého učení technického v Brně z roku 2025, napsaná česky, ve spolupráci s
Laser arénou Písek. Je nám ze všeho nejblíž.

- **Co chce:** vidět hráče živě na mapě, přehrát si hru znovu a vidět, kde lidi stojí a kudy běhají,
  a to nad systémem LaserMaxx, který už aréna má.
- **Jak:** modul DWM1001C na vestě vyšle krátkou zprávu, Anchory na stropě si poznamenají, kdy
  přišla, a server z rozdílů spočítá polohu, stejně jako u nás. Anchory drží společný čas jen
  rádiem; jeden ho určuje a další ho předávají dál. Kabel mají na data a napájení.
- **Jak to dopadlo:** zkoušelo se to v části arény se čtyřmi Anchory ve výšce 2,5 m a s jedním
  tagem. Poloha se pletla o 1 až 3 m a ujížděla na jednu stranu, i když tag ležel. Autor říká, že to
  ještě není odladěné, a podezírá prototypy na nepájivém poli, zpoždění antén a hodiny Anchorů.
- **Co radí pro věšení Anchorů:** všechny ve stejné výšce, nad hráči, aby na sebe viděly, 50 cm od
  zdí a od stropu a nikdy ne míň než 15, aspoň 3 m od sebe. Pro celou arénu jich má nakreslených 45
  a myslí si, že by mohla stačit půlka.
- **Píše se tam i** o aréně v Brně, dnes zavřené, která měla ke svému systému Laser Starter
  dokoupené hledání hráčů, a o tom, že výrobce vyvíjí vlastní.

### UWB a zásahy dohromady: americká armáda

[Fort Benning, 2005][benning]. Vojáci při výcviku nosili v domech tagy firmy Ubisense, venku GPS a
na puškách klasické lasery MILES.

- Poloha byla známá asi na 30 cm. K zásahům se přiřadila podle času a celý boj se pak přehrál ve 3D.
- **UWB šlo skrz zdi,** takže nebylo jisté, ve které místnosti kdo je. Řekla to infračervená světla
  nade dveřmi a přijímač na vestě.
- Když kvůli betonovým zdem přidali tagům výkon, začaly to kazit odrazy a musely se odfiltrovat.

### Cíl svítí a zbraň čte: Cubic

[Patent US12078454B2][cubic], podaný v roce 2019 a platný. Výcvik bez laserů:

- Maják na cíli bliká ultrafialově nebo infračerveně a kamera na zbrani ho čte, takže zbraň ví, na
  koho míří a kde je.
- Z polohy a náklonu zbraně se spočítá, kam by dopadla skutečná kulka.
- **Proti nám:** světlo jde stejným směrem, jako když u nás svítí oblek. My nemáme kameru a dráhu
  kulky nepočítáme. Výrobek se nenašel.

### Každé světlo má svoji frekvenci: SureFire

[Přihláška z roku 2011][surefire], v Evropě stažená.

- Světla na cíli blikají každé svou frekvencí, od 11 kHz nahoru asi po 0,1, a čidlo za čočkou na
  zbrani měří, pod jakým úhlem které vidí.
- Tak ví, kam hlaveň míří proti celé postavě, a rozezná sto světel od sebe.
- **Proti nám:** není potřeba společný čas, ale všechna světla svítí naráz a pro 56 hráčů po sedmi
  částech těla by bylo potřeba 392 frekvencí.

### Světla jedno po druhém podle rádia: Krauss-Maffei

[Přihláška z roku 1984][krauss], stažená. Výcvik tanků:

- Každé vozidlo bliká infračerveně, vždycky jen jedno, a pořadí dává rádiem velitelské stanoviště.
  Kamery na ostatních jedou ve stejném taktu, takže podle toho, na kterém obrázku záblesk je, se
  pozná, čí je.
- Navrhuje i to, aby předek, bok a záď blikaly každý v jinou dobu, a vědělo se, která strana je
  vidět.
- **Proti nám:** stejná myšlenka jako naše okénka ve světle, jen o čtyřicet let starší.

### Části těla v prodeji

- **[Shot Body System od Laser Ammo][ammo]:** šest čidel, která se připnou na oblečení, na hlavu, na
  tělo a na končetiny. Každé barvou ukáže, kdo ho trefil, až na 30 m, a nastaví se, po kolika
  zásazích je konec. Je to pro policii a ostrahu. **Sada i s laserem na zbraň stojí 1 500 USD,** pět
  7 312 a deset 14 250; terminál na nastavování dalších 1 500.
- **[Mingxin][mingxin]** z Pekingu: 30 přijímačů v deseti částech těla, poloha přes BeiDou a GPS, až
  tisíc lidí. Cena uvedená není.
- **[Boyu][boyu]** z Číny: 36 přijímačů na hlavě, hrudi, břiše, zádech, rukách a stehnech. Cena taky
  ne.
- **Pro srovnání: [obyčejná vesta od Laserwaru][lwprice]** má osm čidel a stojí 14 700 až 19 200
  rublů, jeho zbraně většinou 28 000 až 63 000 (ceník z roku 2025).

### Mina, která trefuje světlem: Cerberus od Laserwaru

[Mina na laser tag][cerber], z roku 2017, ruská.

- Sama pozná pohyb na 3 m a infračerveně trefí až na 12 m. Dá se rozstřílet a odpálí ji i jiná mina
  nebo granát vedle.
- Váží 580 g, má 21 × 15 × 8 cm a vydrží 36 hodin. Tým a hráč se jí nastaví tím, že se na ni
  vystřelí.
- V ceníku z roku 2025 není.

### Granát, který pozná úkryt: Serious Simulations

[Cvičné granáty a miny][serious] pro americkou armádu.

- Skutečný kolík, páka a zpoždění 4 až 5,5 s, kolem elektroniky pěna. Při výbuchu bliká a pípá.
- Sám pozná, jak daleko kdo byl a jestli mezi nimi byla zeď, nebo jen křoví. Jak to dělá, leták
  neříká. Stejně funguje i Claymore, který trefuje jen na jednu stranu.
- Cena uvedená není.

### Věž, která střílí sama: LasersAndLogic

[Amatérský projekt na GitHubu][logic] z roku 2013.

- Věž se třemi ultrazvukovými čidly najde hráče, otočí se na něj a střílí infračerveně. Má 50 životů
  a sestřelená je na minutu mimo.
- Program není dokončený. Věž s radarem se nenašla u nikoho.

### Otevřené návrhy

- **[open-laser-tag][open1]:** zbraň s ESP32, jednou infračervenou LED, přijímačem a powerbankou,
  hra v telefonu přes Bluetooth. Licence GPL-3.0.
- **[OpenLaserTag][open2]:** Arduino ve zbrani, přijímače na vestě a telefon, který hru řídí podle
  souboru s pravidly. Není dokončený, licence se nenašla.
- Ani jeden nemá UWB, končetiny ani oblek, který svítí.

## Kdo svítí

| | svítí zbraň | svítí oblek |
|---|---|---|
| arény | 10: Zone, Delta Strike, LaserMaxx, Lasertron, Laser Quest, Q-Zar, Darklight, LaserBlast, Lazer Zone, Laser Game Evolution | 2: Laserforce, Photon |
| venku, hračky, amatéři, armáda | 23: Laserwar, Netronic, iCombat, Battle Company, Laser Tag Pro, Intager, Lazer Tag, Nerf, Recoil, MilesTag, MILES a další | nikdo |

- **Laserforce** o sobě říká, že je jeden z mála výrobců, u kterých svítí oblek ([jeho FAQ][lf]).
  Jeho zbraň má přijímač za čočkou; „2,5x, 41 mm od čidla“ stojí jen v úryvku z vyhledávače, samotná
  příručka se otevřít nedala.
- **Zone:** „vysílač (ve phaseru) a přijímače (ve vestě a ve phaseru)“ ([příručka Helios CE][zone],
  strana 14).

## Jak přesně

- **Žádná aréna neuvádí velikost stopy, rozbíhavost, čočku ani kód.** Jsou jen tvrzení, třeba
  LaserMaxx a jeho „100% přesnost na 35 metrů“ ([jeho FAQ][lmx]).
- **Zbraň s LED:** Focus od Laserwaru má na 10 m stopu 22 cm ([Laserwar][focus]), amatérský tubus
  15 cm na 10 m ([Tindie][tube]). Našemu tubusu vychází na 10 m 22 cm, jak je to u
  [zbraní](guns/README.cs.md#dvě-čočky).
- **MILES** ([specifikace z roku 2010][miles]): na polovině dostřelu je zásah mezi kruhem 0,2 m a
  plochou 1,5 × 2,5 m a do devíti desetin dostřelu se spáruje 90 až 95 % jednotlivých ran.
- **Která část platí, když ránu vidí víc čidel,** neříká nikdo: ozvou se všechna, která ji viděla.
  Jen [patent firmy JAYCOR][jaycor] má 7 zón vpředu a 7 vzadu a obvod, který jednu vybere.

## Rány zblízka

Úzký paprsek zblízka projde mezi čidly. [Glock-19][glock] od Netronicu má proto vedle úzkého
vysílače i široký na 5 až 7 m, [Intager][intager] druhý, širší tubus, [Delta Strike][delta] úzký a
široký paprsek na výběr. V našem tubusu dělá totéž malá čočka.

## Části těla

Ruce ani nohy nemá žádná aréna, jen výcvik a hry venku:

- **Ruce:** [vesta Tactical od Netronicu][vests] a [patent firmy Oerlikon][oerlikon], dva detektory
  na každé ruce.
- **Ruce i nohy:** [Laser Ammo][ammo] prodává šest čidel, která se připnou na hlavu, na tělo a na
  končetiny; [Mingxin][mingxin] rozezná deset částí těla 30 přijímači; [Boyu][boyu] má 36 přijímačů
  na hlavě, hrudi, břiše, zádech, rukách a stehnech. Nohy má i patent firmy Diehl EP0504690A1.
- **162 čidel, nebo světlo z každé části těla,** se nenašlo u nikoho.

## Odrazy a slunce

- **Zásahy odrazem od stěn a zrcadel** znají všude ([Netronic][bounce]). Pomáhá menší výkon
  ([Laserwar][xgen] ho nastavuje od 1 do 100 %), míň přijímačů, užší clona.
- **Slunce zkrátí dosah asi na polovinu:** Laserwar naměřil 220 m proti 440 m ve stínu a 360 proti
  610 ([Laserwar][prism]). Stavba s holým TSOP spadne ze 40 m na pár metrů ([LZRTag][lzr]).

## V plastu

- **Čidlo ani LED nikdo nezalévá do pryskyřice.** Desky leží mezi pláty pod čirými kryty
  ([Zone][zone], [Laser Quest][lq]), čidla pod čirými kopulkami ([Darklight][blob]) nebo v tělískách
  z polykarbonátu ([Netronic][band]).
- **Výrobci LED zakazují zakrýt jejich čelo:** zálivka „nesmí zakrýt horní plochu LED“ ([Broadcom
  AN100][bc], strana 3); na čočku žádný nátěr ([Cree CLD-AP63][cree]).
- **Čirý polyuretan na bílé LED** sebere 7 % při 2 mm, 17 % při 4 mm, 40 % při 8 mm
  ([Electrolube][elube], graf na straně 8).
- **Spočítáno z lomu světla,** index 1,5: ze světla LED pod rovnou čirou vrstvou vyjde hned 40 % a
  zbytek běží do stran; s bílým podkladem vyjde 73 až 87 %; ze vzduchu přes tenký kryt nad bílým
  podkladem 84 až 98 %.
- **Plast sám na 940 nm sebere málo:** PMMA pustí 94 %, polykarbonát 85 až 88 % ([ST AN5231][st],
  5.2.1). Plast bílý od TiO2 pustí na 0,8 µm jen 27 % ([Laser Focus World][lfw]). Bílá tedy patří
  pod LED, ne na ně.
- **Matné plexi na svítidla** pustí 72 až 92 %, podle toho, jak moc rozptyluje ([ACRYLITE
  Satinice][satin], 2 mm, viditelné světlo).
- **Přijímač za okénkem** ([Vishay 80075][v80075], Rev. 1.7): 8 % se ztratí odrazem, 11 až 16 %
  signálu při 1 až 3 mm; je udělaný na ±50°; okénko je široké a = 5 mm + 2 d tan(φ/2) ([Vishay
  82758][v82758]). O zalití přijímače neříká žádný výrobce nic. Pryskyřice se stejným indexem by
  zrušila čočku jeho pouzdra, proto před ním zůstává vzduch.
- **Značky na snímání pohybu:** LED je ve vzduchové komůrce pod kopulkou a tmel se ke kopulce
  nepustí ([US11508081B2][mocap]).

## Černá a maskáč

- **Černý plast na okénka dálkových ovladačů** pustí na 940 nm asi 90 %, při 1 mm i při 4 mm:
  Makrolon 2407 971000 ([Vishay 80582][v80582], obr. 1 a 2).
- **Saze infračervené světlo pohltí.** Perylenová čerň, Paliogen a Lumogen Black, ho pustí a odráží,
  jen když je pod ní něco bílého ([BASF][basf]).
- **Čerň, která infračervené světlo odráží sama:** oxidy chromu a železa, Sicopal Black a 10C909 od
  firmy Shepherd. Odrazí 30 % slunečního záření, saze pod 5 % ([BASF][basf]); na bílém podkladu až
  85 % blízkého infračerveného ([LBNL][lbnl]). Číslo pro 940 nm se nenašlo.

Co se dá koupit na kryt, který je na pohled černý:

| co | pustí | zdroj |
|---|---|---|
| LUXACRYL-IR 1698, lité plexi, 0,5 až 3 mm, desky 850 × 850 mm, ttv v Německu | asi 94 % na 940 nm, pod 660 nm nic | [ttv][ttv], listy z 30.04.2009 |
| Makrofol ST342 a ST362, černá polykarbonátová fólie 0,25 až 0,5 mm, dělaná na tvarování teplem | 87 až 89 % na 905 nm | [Covestro][makrofol], 2024 |
| černá sítotisková barva na vnitřní straně čiré skořepiny | 81 % na jeden průchod (Teikoku IRK-HF40908, na 850 nm) až 98 % (artience SSIPBLACK, na 905 nm) | [patent][teikoku], [artience][artience] |
| PLA do tiskáren, prodávané jako propustné pro infračervené světlo, 1 mm | asi 45 % | [MIT][irpla] |
| obyčejný černý filament, 2 mm | nic | [Hamp a další][hamp] |

- **Barvy na maskáč:** perylenová čerň a ftalocyaninová zelená a modrá blízké infračervené světlo
  pustí; červené a hnědé oxidy železa a zelený oxid chromu ho rozptýlí zpátky; saze, černý oxid
  železa a berlínská modř ho pohltí ([LBNL][colours], snímky 12 a 13).
- **Vojenská látka s úpravou pro infračervené světlo** není k ničemu: její hnědé skvrny odrazí 6 až
  24 % a černé 4 až 10 % ([Rubežienė a další][cloth], tabulka 2).
- **Jakákoli látka přes pláty** sebere rozptylem polovinu až dvě třetiny: přijímač za látkou
  reproduktoru dosáhne 28 stop místo 40 ([jeho výrobce][grille]).
- **Nenašli jsme:** maskáčovou fólii ani sprej změřené v infračerveném světle a žádný obchod v
  Česku.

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

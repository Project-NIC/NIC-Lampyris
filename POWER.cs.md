<div align="center">

# Napájení

**Jeden obvod v obleku, ve zbraních, ve výbušninách, v odpalovači i ve vlajce. Věž má stejný, jen
s třetím článkem.**

↑ [Lampyris](README.cs.md)

</div>

---

Všude je stejný hlídač článků, nabíječka, konektor, tlačítko i měniče a k nim stejný program. Na
obrázku každé zbraně, výbušniny, odpalovače a vlajky jsou šedé; žluté je to, co má ta jedna věc
navíc. [Věž](tower/README.cs.md#baterka) má stejný hlídač, nabíječku, konektor i tlačítko a víc
měničů stejného druhu. Takhle vypadá [pistole](guns/pistol/README.cs.md):

![Pistole, celý obvod](guns/pistol/blocks.cs.svg)

Anchory a server žádné články nemají, napájejí se [po kabelu](arena/README.cs.md).

| | oblek | zbraň, výbušnina, odpalovač, vlajka | věž |
|---|---|---|---|
| [články LiFePO4](PARTS.cs.md#články) v sérii | dva 26700, 5 Ah | dva 18650, 2 Ah | tři [EVE C40](tower/README.cs.md#baterka), 20 Ah |
| články a jejich hlídač | na [opasku](suit/belt/README.cs.md) | na jediné desce té věci | v podstavci |
| nabíječka a magnetický konektor | v [hlavní jednotce](suit/main-unit/README.cs.md) | na jediné desce té věci | v podstavci |
| procesor, který je nastavuje | STM32H563 | ISP3080-UX | STM32H743 v podstavci |

Dva články jsou prázdné při 5,6 V a plné při 7,2 V, tři články věže při 8,4 a 10,8 V. Všechno další
je napsané pro dva.

## Z čeho se obvod skládá

V každé věci je jedna sada; v obleku je rozdělená mezi opasek a hlavní jednotku.

| součástka | k čemu | v obleku |
|---|---|---|
| článek LiFePO4, termistor 103AT-2 | [články](#články) | opasek |
| Amass XT30, JST XH | [jejich konektory](#články) | opasek |
| Littelfuse 0451005.MRL | [jejich tavná pojistka](#články) | opasek |
| BQ40Z50-R2 | [hlídač článků](#hlídač-a-tlačítko) | opasek |
| AON7544 | jeho tranzistory | opasek |
| tlačítko, LED testeru | zapnutí a vypnutí, jak je nabito | opasek |
| BQ25798 | [nabíječka](#nabíječka) | hlavní jednotka |
| Promax NF2347-05B | [magnetický konektor](#magnetický-konektor) | hlavní jednotka |
| NIV1161 | ochrana jeho dat | hlavní jednotka |
| SMF12A | zachytí špičky na jeho napájení | hlavní jednotka |
| TPS62933, TPS7A2033 | [4,0 a 3,3 V](#měniče) | hlavní jednotka |
| TPS70950 | [5,0 V](#měniče) | není |

Kolik kusů čeho, je v seznamu u každé věci. Cívky, kondenzátory a odpory přijdou až se schématem.

## Články

- **Jsou kulaté,** ne ploché, ty se snáz nafouknou. Leží v pěně, ne v pružinovém držáku, který při
  pádu pustí.
- **Mají konektory od modelářů:** na proud XT30, 15 A, a vedle něj JST XH se čtyřmi kontakty na
  tenké dráty: jeden od středu článků, po jednom na každý termistor a jeden na zem termistorů. Věž
  má větší [XT60](tower/README.cs.md#baterka) a tenkých drátů pět.
- **Ani jeden nejde zapojit obráceně, do kabelů obleku ani k článkům věže,** takže omylem nic
  neshoří. Půlka se schovanými kontakty je na článcích, protože ty jsou pod napětím pořád.
- **Všechno ostatní je připájené:** z desky visí silné dráty s druhou půlkou XT30, druhá půlka
  JST XH sedí na desce. Systém je pro všechny stejný, liší se jen tloušťka drátů a velikost
  konektoru.
- **XT30 se zapojuje první a odpojuje poslední,** aby měl hlídač zem dřív než tenké dráty.
- **Hned u jejich konektoru na desce je tavná pojistka 5 A,** Littelfuse 0451005.MRL, ještě před
  hlídačem. Zkrat za tranzistory hlídače vypne hlídač; zkrat před nimi, nebo když se tranzistor
  prorazí, zastaví jen pojistka. Přeruší 300 A při 32 V
  ([list](https://jlcpcb.com/partdetail/C48467)). Věž má [větší](tower/README.cs.md#baterka).
- **Na článcích leží dva termistory** 103AT, 10 kΩ, jeden pro hlídač, jeden pro nabíječku. Každý
  z nich si tak hlídá teplotu sám.
- **[Jaké články](PARTS.cs.md#články), rozhoduje proud.** Výbušnina bere v nejhorším 2,4 A, z toho
  2,2 A [výbuch](explosives/README.cs.md#koho-zasáhne), protože
  [bílý záblesk](explosives/README.cs.md#bílý-záblesk) s 1,6 A přijde až po něm, a 18650 dá 6 A.
  Oblek bere asi 1,3 A, a kdyby svítil, ještě nejvýš 7,5 A navíc po dobu bliknutí. Ty jdou
  z kondenzátorů na deskách jeho částí a na články z nich zbude asi 1,0 A navíc, takže to tavná
  pojistka 5 A unese; 26700 dá 15 A (spočítáno v [`calc/cells.py`](calc/cells.py)).
- **Dva články jsou jeden blok spojený přivařenými pásky** z obchodu s bateriemi; na článek se
  nikdy nepájí, teplo ho zničí. Články věže mají závity a sešroubují se.

## Hlídač a tlačítko

**BQ40Z50-R2 se dvěma AON7544,** [ve věži se čtyřmi](tower/README.cs.md#baterka), hlídá napětí
každého článku, proud, zkrat a teplotu, vyrovnává články a ví, jak jsou nabité.

- **Tlačítko** patří přímo hlídači, je na jeho vývodu SHUTDN. Když se podrží asi sekundu, hlídač
  odpojí články od všeho, po dalším podržení je zase připojí. Čte ho jen hlídač, procesor nikdy.
- **Je schované v důlku pod gumou,** aby ho nikdo nezmáčkl omylem. U věci, která leží nebo visí, je
  důlek na té straně, na které leží nebo visí.
- **Tester** je jeho vývod DISP: po krátkém stisku hlídač ukáže na pěti LED, jak jsou články nabité,
  i když je věc vypnutá, a zase zhasne. Jestli obojí zvládne jedno tlačítko, se vyzkouší; když ne,
  budou dvě. [Zbraně](guns/README.cs.md) tester nemají, řekne to jejich jediná LED.
- **Odjištěný granát, nálož ani mina nejdou vypnout.** Hlídač neví, kdo drží tlačítko, takže mu ho
  procesor při odjištění zakáže (EMSHUT_EN v jeho
  [DA Configuration](https://www.ti.com/lit/ug/sluubk0b/sluubk0b.pdf), SLUUBK0B) a povolí ho zase
  po výbuchu, po [zajištění kolíkem](explosives/README.cs.md#kdo-ji-zajistí) a při každém startu.
  Flash hlídače vydrží 20 000 takových zápisů
  ([list](https://www.ti.com/lit/ds/symlink/bq40z50-r2.pdf), 7.30).
- **Ve vypnuté věci bere hlídač asi 52 µA:** jen s tím vydrží zbraň ležet přes čtyři roky a oblek
  deset; k tomu se přičte, co články ztratí samy. Když docházejí, hlídač sám přejde na 1,6 µA a pak
  ho probudí jedině nabíječka.
- **Nastavení** má ve vlastní flash; procesor ho tam zapíše při prvním nabíjení: dva články, meze,
  tlačítko. Čtyři položky musí být podle
  [příručky](https://www.ti.com/lit/ug/sluubk0b/sluubk0b.pdf) takhle, jinak nedělá to, co je tu
  napsané:
  - NR a EMSHUT_EN zapnuté. Teprve pak je vývod SHUTDN tlačítko (5.6.1); z výroby je obojí vypnuté
    a vývod hlídači říká, jestli jsou články v zařízení (15.2.1.15).
  - Power Off, Timeout: 0. Z výroby hlídač po 30 minutách články zase sám připojí (15.5.5).
  - Sleep, Voltage Time: 1 s. Říká, jak často se hlídač u vypnuté věci podívá na tlačítko; z výroby
    je to 5 s (15.5.3.3).
  - IN_SYSTEM_SLEEP zapnuté, aby spal spolu s procesorem a nečekal, až SMBus spadne na nulu
    (5.3.2).

## Spánek a probuzení

| | když si s tím nikdo nehraje | co to probudí |
|---|---|---|
| [zbraň](guns/README.cs.md) | spí, když u ní tolik a tolik minut nebylo žádné zápěstí, [registr](REGISTERS.cs.md) | spoušť |
| [granát, mina, nálož](explosives/README.cs.md) | spí, když má své [číslo](RADIO.cs.md#přihlášení), dokud se neodjistí | kolík |
| [odpalovač](explosives/transmitter/README.cs.md) | spí, když ho tolik a tolik minut nikdo nezmáčkl, registr | odpalovací tlačítko, které tím samým stiskem [odpálí](explosives/transmitter/README.cs.md) |
| [oblek](suit/README.cs.md), [vlajka](flag/README.cs.md), [věž](tower/README.cs.md) | nespí, [vypne se celý](#za-jak-dlouho-se-sama-vypne) | jeho tlačítko, u obleku na opasku, podržené sekundu |

- **Věc budí vždycky spínač, který v ní stejně je,** připojený rovnou na procesor. Probudit ho může
  kterýkoli vývod nRF52833.
- **Vypnutou věc kolík ani spoušť neprobudí:** ani ony nemají proud, zapne ji jen její tlačítko nebo
  kabel. Proto výbušnina celý den spí a je hned připravená.
- **Oblek, vlajka a věž nespí,** vypnou se celé. Ve věži to dělá procesor v podstavci, v obleku
  hlavní jednotka. Nejdřív řekne všem částem těla, že končí, a pak po SMBus přikáže hlídači, ať
  odpojí články (0x270C a do 4 s 0x043D, 5.6.2). Po nastavené prodlevě, z výroby 15 s (15.5.6),
  hlídač rozpojí tranzistory a celý oblek je bez proudu, i s hlavní jednotkou. Na článcích zůstane
  jen hlídač a kouká na tlačítko. Oblek tak nepotřebuje druhé tlačítko ani další dráty z opasku,
  jehož kabel je plný.
- **Věž, které se zaseklo servo,** [se nevypne](tower/README.cs.md#když-se-servo-zasekne): vypnutá jsou
  jen její serva a hlaveň, zbytek běží dál a čeká na rozkaz.
- **Zbraň vydrží spát asi osm měsíců** na svých 2 Ah, když svítí, protože budič její LED bere pořád
  0,2 mA, a rok a půl, když čte (spočítáno v [`calc/asleep.py`](calc/asleep.py), bez toho, co články
  ztratí samy). Tlačítko je na delší uložení.
- **Výbušnina vydrží asi čtyři měsíce,** pokud si AL8843 z
  [bílého záblesku](explosives/README.cs.md#bílý-záblesk) bere svých 350 µA pořád. Jeho list
  neříká, kolik bere s vývodem CTRL na zemi, takže se to nejdřív změří. Odpalovač nemá záblesk
  ani budič a vydrží dva roky.
- **Na kabelu** se probudí všechno, zapnuté i vypnuté: nabíječka napájí procesor, i když jsou články
  odpojené, a procesor si je sám připojí (0x23A7, 5.6.3). Věc, která spí, probudí
  [5,0 V](#měniče), které přijde s kabelem.

### Za jak dlouho se sama vypne

**Všechno, co má články, má na to jeden [registr](RADIO.cs.md#jedna-zpráva-na-všechno),
v hodinách.** Po té době procesor přikáže hlídači odpojit články, stejně jako v obleku. Aréna si ho
nastaví, jak chce: při 0 se zbraň nebo výbušnina místo usnutí rovnou vypne a dá se nastavit i nikdy.
**Co strop nepřijal,** na to je jiný registr, v minutách.

| | počítá se od | z výroby |
|---|---|---|
| granát, mina, nálož, odpalovač s číslem | usnutí | 12 hodin |
| totéž a vlajka bez čísla | zapnutí | 5 minut |
| vlajka | chvíle, kdy naposledy slyšela Anchor | 12 hodin |
| zbraň | usnutí | nikdy |
| oblek, věž | chvíle, kdy naposledy slyšely Anchor | není rozhodnuto |

- **Výbušnina zapomenutá v krabici se nevybije:** 12 hodin spánku vezme jejím článkům asi 0,4 %,
  vypnutá vydrží ležet přes čtyři roky ([`calc/asleep.py`](calc/asleep.py)).
- **Před hrou se zapne tlačítkem** a [přihlásí se](explosives/README.cs.md#jak-se-odjistí). Když na to
  někdo zapomene a vytáhne kolík, červená LED nebliká: není odjištěná.
- **Nabíjí se všechno, zapnuté i vypnuté:** kabel věc probudí a procesor připojí její články. Na
  kabelu se doba do vypnutí nepočítá, jinak by se články odpojily uprostřed nabíjení.
- **Odjištěná výbušnina se sama nikdy nevypne,** ať je v registru cokoli, a nespí. Jinak by mohla
  mina, která na někoho čeká, umřít uprostřed hry.

## Uložení a vyndání článků

**Věc vypnutá tlačítkem může ležet, jak je, i přes zimu.** Za hlídačem nebere nic proud, ani čip
bílého záblesku: hlídač od článků odpojí všechno. Na článcích zůstane jen on sám se
[svými 52 µA](#hlídač-a-tlačítko) a to za půl roku vezme desetinu článků zbraně a u obleku
ještě méně.

**Články jdou vyndat samostatně, bez rozebírání věci.** Každé pouzdro má nad nimi víčko a pod ním
nic jiného není: víčko se otevře, oba [jejich konektory](#články) se rozpojí a celý blok je
v ruce. Dělá se to

- když jsou články staré nebo špatné a dávají se nové;
- když se na věci něco opravuje nebo spravuje;
- když se věc ukládá na víc než rok.

**Na co dát pozor:**

- **XT30 vydrží 100 zapojení** podle své [příručky](PARTS.cs.md#konektory-kabel-a-ostatní), a to je
  mnohem víc, než tohle potřebuje; není na rozpojování po každé hře.
- **Po vrácení článků může hlídač k probuzení chtít nabíječku,** [to se vyzkouší](#co-vyzkoušet).
  Pak se věc dá na chvíli na kabel.

## Nabíječka

**BQ25798** bere na vstupu 3,6 až 24 V a ze svého výstupu SYS napájí všechno.

- Od adaptéru s Quick Charge si řekne o 12 V, nebo o 9 V, když mu to procesor dovolí, z každého
  jiného bere 5 V. Její vývod ILIM_HIZ drží vstup na 1 A konektoru.
- **Oblek je nabitý** asi za 3 hodiny z 12 V, za 4 z 9 V, za 7 z 5 V. Zbraň nebo výbušnina bere
  nejvýš 1 A, to je za hodinu polovina toho, co se do jejích článků vejde, a nabitá je za 2 až
  3 hodiny ([`calc/cells.py`](calc/cells.py)).
- **Probouzí se nastavená na 8,4 V a 1 A, na naše články moc,** a vrátí se k tomu, když její
  watchdog 40 s nic neslyší od procesoru
  ([list](https://www.ti.com/lit/ds/symlink/bq25798.pdf), 7.3.2 a 7.4). Proto:
  1. odpor na vývodu CE drží nabíjení vypnuté hned od jejího probuzení;
  2. procesor vypne watchdog, zapíše 7,2 V a proud, přečte si je zpátky a teprve pak nabíjení
     povolí. Od té chvíle je nabíječka drží, dokud má články nebo kabel, a na 7,2 V sama skončí,
     i když se procesor zastaví;
  3. kdyby selhalo obojí, BQ40Z50-R2 články odpojí.
- **Její termistor** zastaví nabíjení pod 0 °C a nad 60 °C, ať dělá program cokoli. Bez něj by
  nenabíjela vůbec.
- **Články to chtějí užší:** podle [svých listů](PARTS.cs.md#články) se nabíjejí jen do 45 °C a pod
  10 °C pomalu. Pod 10 °C jde nabíječka sama na pětinu proudu; to, že nad 45 °C přestane, nastaví
  program (její list, 7.5.1.20 a 7.5.1.21: JEITA_ISETH na 0).
- Nabíjí se jen v teple a v suchu.

## Magnetický konektor

Na věci je Promax NF2347-05B, na kabelu NC2347-05B a druhý konec kabelu je obyčejná USB zástrčka do
nabíječky na telefon nebo do počítače. Pět kontaktů: napájení, D+, zem, D−, napájení; nejvýš 12 V
a 1 A. Jeden kabel nabíjí a nahrává [program](PROGRAM.cs.md).

Je na spodní hraně hlavní jednotky, aby se oblek nabíjel na ramínku, a ve všem ostatním je
zapuštěný. V autě visí na adaptéru Quick Charge v zásuvce zapalovače.

**Před 12 V na datech chrání** onsemi NIV1161, tranzistor v sérii s D+ i s D− a k tomu ochrana proti
statické elektřině. Strana konektoru snese až 16 V; druhá strana nedostane víc než napětí jejího
hradla bez asi 1 V. **Na té druhé straně jsou i D+ a D− nabíječky,** vedle těch od procesoru: snesou
jen 6 V (její list, 6.1).

- V hlavní jednotce má hradlo 4,9 V, přes 47 a 100 kΩ ze SYS. USB tam běží jen s připojeným kabelem
  a to drží nabíječka SYS na 7,1 až 7,5 V (její list, 6.5), ať jsou články jakkoli prázdné.
- Ve věži má hradlo 4,5 až 5,6 V, přes 100 a 100 kΩ ze SYS: se třemi články ho nabíječka drží na 9,0
  až 11,2 V.
- Datové vývody ISP3080-UX snesou jen 3,6 V, takže tam má hradlo 4,5 V, přes 10 a 91 kΩ z 5,0 V,
  a USB ještě projde. Prahové napětí tranzistoru je od 0,1 do 1,5 V, takže se první kusy proměří.
- SMF12A mezi napájením a zemí zachytí špičky.
- Procesor nechá BQ25798 podívat se na D+ a D− znovu, až má hradlo své napětí.

## Měniče

Všechny jedou ze SYS nabíječky. Věž má stejné dvě součástky, jen
[jich má víc](tower/README.cs.md#napájení).

| napětí | dělá ho | napájí |
|---|---|---|
| 5,0 V | TPS70950 | USB modulu ISP3080-UX a hradlo jeho NIV1161, jen s připojeným kabelem; v obleku není |
| 4,0 V | TPS62933 | stabilizátory 3,3 V; každá část těla má svůj vlastní |
| 3,3 V | TPS7A2033 ze 4,0 V | procesor a malé čipy |
| 3,3 V pro motorek | další TPS7A2033 ze 4,0 V | [motorek](#motorek): ve zbraních, ve výbušninách, v odpalovači, ve vlajce a na částech těla |

Bílý záblesk [výbušnin](explosives/README.cs.md#bílý-záblesk) jede taky ze SYS, proud si drží sám
jeho AL8843.

- **5,0 V dělá stabilizátor, ne spínaný měnič:** USB bere 2,4 mA (nRF52840, 6.35.14), takže by měnič
  nic neušetřil. USB modulu ISP3080-UX běží, jen když má vlastních 4,35 až 5,5 V na plošce VBUS
  (72); na kabelu samotném může být 12 V, takže se tam nedá zapojit přímo. Stabilizátor musí snést
  plnou baterii, 7,2 V; TPS70950 snese 30 V.
- **5,0 V zapíná kabel:** na vývodu EN stabilizátoru je 220 kΩ od napájení konektoru a 100 kΩ na
  zem. Z kabelu se 4,5 V dostane 1,4 V a z kabelu s 12 V 3,8 V (spočítáno); potřebuje 0,9 V a snese
  6,5 V ([list](https://www.ti.com/lit/ds/symlink/tps709.pdf), 6.3 a 6.5). Bez kabelu si nic nevezme
  ani stabilizátor, ani odpory hradla, a když se kabel připojí, procesor probudí napětí na VBUS.
- **TPS62933 má mnohem víc, než procesor potřebuje,** 3 A, ale ničemu to nevadí: všechna spínaná
  napájení dělá jedna součástka a při malém odběru prostě spíná méně často
  ([list](https://www.ti.com/lit/ds/symlink/tps62933.pdf), 9.3.2, 9.3.5 a 9.3.10).
- **Spíná na 500 kHz,** na svůj druh pomalu: její vývod RT zůstává volný. To a rozmítání frekvence
  o 6 % drží rušení nízko a TPS7A2033 za ní vyčistí 3,3 V pro rádio.
- **4 V místo 5 V** znamenají poloviční teplo ve stabilizátorech 3,3 V na částech obleku.

## Motorek

Stejný v každé zbrani, v každé výbušnině, v odpalovači, ve vlajce i na částech těla:
LCM1027A2445F. V obleku je na hlavě, na rukou a na nohou, na hrudi není; jestli bude na zádech, není
rozhodnuto. Je dělaný na 2,7 až 3,3 V, za běhu bere nejvýš 80 mA a při rozjezdu 120 mA
([výrobce](https://leader-w.com/10mm-dc-brush-motor.html)).

- **Má vlastní stabilizátor,** druhý TPS7A2033 ze 4,0 V, takže nepřibude žádný nový druh součástky.
  Dá 300 mA. 3,3 V je nejvíc, na co je motorek dělaný, a běží jen v krátkých pulzech.
- **Procesor motorek spíná vývodem EN stabilizátoru,** tranzistor není potřeba. Sám od sebe zůstává
  vývod vypnutý, takže motorek při startu procesoru stojí
  ([list](https://www.ti.com/lit/ds/symlink/tps7a20.pdf), první strana).
- **U motorku sedí dioda B5819W a kondenzátory,** 10 µF a 100 nF. Dioda zachytí špičku při vypnutí
  motorku, kondenzátory jeho odběrové špičky; stabilizátor snese až 200 µF (jeho list, 5.3).
- Kdy se zatřese, je pravidlo hry.

## Co vyzkoušet

- články při bílém záblesku;
- rozběh a stabilitu TPS62933;
- jedno tlačítko na SHUTDN i DISP hlídače, jeho zakázání a povolení procesorem a jak dlouho se musí
  držet, aby se věc zapnula;
- kolik berou zbraň a výbušnina ve spánku, hlavně AL8843, a jestli 5,0 V po vytažení kabelu
  zmizí;
- jestli se hlídač po odpojení článků probudí tlačítkem, nebo potřebuje nabíječku;
- ISP3080-UX s BQ40Z50-R2 po SMBus;
- tři ochrany nabíječky, dřív než přijde skutečný článek, a BQ25798 na hluboko vybité baterii;
- NIV1161 s 12 V na D+ a D−: strana procesoru pod 3,6 V a jeho USB při tomhle napětí hradla.

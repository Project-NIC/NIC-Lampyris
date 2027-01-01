<div align="center">

# Věž

**Najde každého, kdo se přiblíží, otočí se k němu a střílí.**

↑ [Lampyris](../README.cs.md)

</div>

---

![Věž zepředu a z boku](drawing.cs.svg)

**Funguje, ať svítí kdokoli,** zbraň na oblek, nebo oblek na zbraň. Hráče hledá radarem, ne podle
jeho světla, takže na hledání potřebuje v obou hrách to samé. Podle toho, kdo svítí, se mění jen
hlaveň a [kroužek na sestřelení](#kroužek-na-sestřelení). Na elektroniku měl stačit rozpočet 5 000
až 6 000 Kč. Součástky ale vyjdou na 13 000 Kč, z toho 4 900 stojí radar v hlavě a 3 700 obě serva,
takže rozpočet je otevřený.

![Celé zapojení](blocks.cs.svg)

Šedé je to, co má věž stejné jako ostatní věci ve hře, žluté má jen ona. Čárkovaná krabička není
rozhodnutá.

## Co dělá

1. **Vidí kolem dokola** třemi pevnými radary a najde, kdo je blízko a z které strany.
2. **Otočí se k němu,** pořád dokola na obě strany, nikdy se nevrací zpátky k dorazu.
3. **Podívá se na něj** čtvrtým radarem, který je na otočné části, a zamíří na jeho prostředek, i na
   výšku.
4. **Střílí** svou hlavní, [nikdy naslepo](#kdy-střílí), a hlásí to přes UWB pod vlastním
   číslem.
5. **Dá se sestřelit,** stačí trefit [kroužek na sestřelení](#kroužek-na-sestřelení) kolem ní.
6. **Že je odjištěná, řekne** [svou červenou LED](#co-říká-led), a když je to potřeba, ukáže
   [bílým majákem](#maják), kde stojí.

Co se v ní dá nastavit a co se z ní dá přečíst, je v [registrech](../REGISTERS.cs.md): jak rychle se
otáčí, jak rychle reaguje, jak je chytrá a tak dál.

## Jak najde hráče

**Radarem, protože světlo ani poloha v aréně nestačí.** Kouř a záblesky při hře lidar oslepí: měří
to, co se vrátí, a od kouře se jeho světlo vrátí hned. Poloha hráče z rádia hry by chtěla přesný
plán arény, neřekne výšku a věž by podle ní střílela do zdí.

**Kolem dokola: tři TI IWRL6432WMOD v podstavci,** po 120°. **Na hlavě: jeden TI IWR6843ISK,** který
se dívá dopředu spolu s hlavní ([údaje](../sheets/README.cs.md)).

- **IWRL6432WMOD najde dospělého na 15 m přímo před sebou a na 8 m na kraji,** ±60°; vidí 120° do
  stran a 120° na výšku. Šest antén na šířku a dvě na výšku dají směr a zhruba i výšku; dva lidi
  blíž než asi 19° od sebe splynou. Posílá mračno bodů po SPI a sám nikoho nesleduje, to dělá
  procesor podstavce. Bere 3,3 V, ve špičce až 1,09 A, a každý má [svůj měnič](#napájení).
  Všechny tři [se střídají](#tři-radary-v-podstavci-se-střídají).
- **TI prodává IWRL6432WMOD za 10,989 USD,** asi 260 Kč, po cívce 600 kusů
  ([TI](https://www.ti.com/product/IWRL6432WMOD/part-details/IWRL6432BAFCLIMBBR)); kolik stojí pár
  kusů, není známo.
- **IWR6843ISK sleduje lidi do 15 m** s hotovým firmwarem TI na sledování lidí, v x, y a z, 120° na
  šířku a 40° na výšku (TI, TIDUE71). Je to vývojová deska, asi 210 USD u Arrow a DigiKey, asi
  4 900 Kč, a [zasune se do desky hlavy](#jak-je-připojený-radar-hlavy).
- **Podstavec a hlava se neruší,** takže měří zároveň a jeden na druhého nečeká. Každý vysílá ve
  svém pásmu: IWRL6432WMOD mezi 57,0 a 59,4 GHz podle svého schválení FCC, IWR6843 mezi 60 a 64 GHz.
  Signál podstavce je navíc moc slabý na to, aby oslepil přijímač v hlavě, na 20 cm o 16 dB
  (spočítáno, `calc/tower.py`).
- **Žádný radar na 24 GHz se nenašel,** který by řekl, kde člověk je, dál než na nějakých 6 až 8 m.
- **Radary při měření stojí;** věž měří, až když se otočí.
- **Přes tenkou přepážku radar vidět může.** Věž se pak může otočit k hráči za ní, ale její rána
  neprojde. Od toho je [mapa přepážek](#mapa-přepážek).
- **Nejméně 20 cm mezi radarem a člověkem,** když vysílá: chce to příručka TI k IWR6843ISK a
  schválení FCC k IWRL6432WMOD.

### Tři radary v podstavci se střídají

**Vysílají ve stejném pásmu, takže se každý dívá, když ostatní dva mlčí.** Jinak by jeden mohl vzít
signál druhého za hráče, který tam není (TI, SWRA662A, 2.3.3). Stává se to málokdy, ale střídání to
vyloučí.

1. **Procesor podstavce je spouští jeden po druhém** po SPI, vždycky o třetinu periody později: při
   pěti pohledech za vteřinu je to 67 ms.
2. **Jeden pohled vysílá nejvýš 16 ms,** spočítáno z toho, kolik radar bere, takže se to vejde. Když
   radar uprostřed pohledu dělá přestávku, pohled je delší; to se změří na prvním kusu.
3. **Pak jede každý podle svých hodin** a hodiny se pomalu rozcházejí. Konec svého pohledu ukáže
   každý radar na jednom vývodu, a když se dva k sobě přiblíží, procesor jeden z nich spustí znovu.
   S nejhoršími hodinami je to asi jednou za dvě minuty.

**Nic se tím neztratí:** každý se dívá tak často, jako by byl sám.

### Jak je připojený radar hlavy

**Zasune se do desky hlavy a mluví rovnou po UARTu, bez USB.** IWR6843ISK má 55 × 68,5 mm a osm děr
o 3 mm; antény má vpředu a vzadu konektor J1 s 60 kontakty, Samtec QSH-030-01-L-D-A. Druhá půlka,
QTH-030-01-L-D-A, je na desce hlavy a obě desky jsou pak 5 mm od sebe (TI, SWRR164, revize D).

| kontakt J1 | co na něm je |
|---|---|
| 57, 59 | první UART, oběma směry: radar po něm dostává nastavení |
| 18 | druhý UART, jen ven: hráči, které sleduje |
| 12 | reset |
| 20, 26, 32, 38, 44, 50 | zem |

- **První UART běží na 115 200 Bd, druhý na 921 600,** jak je má program TI (fórum TI, podle
  vyhledávače).
- **5 V přijde dvěma dráty** na jeho body TP13 (+) a TP12 (zem), jak TI radí pro větší proud:
  konektor má na 5 V jediný kontakt a ten snese 1 A.
- **Bere nejvýš asi 2,5 A:** zhruba tam ho drží jeho vlastní vstup (TPS2115A s 200 Ω) a jeho měnič
  dá 3.
- **Program se do něj nahraje jednou, než se zabuduje,** z počítače přes jeho vlastní USB. Na jeho
  přepínači jsou pak S1.3 a S1.5 zapnuté, S1.1 a S1.2 vypnuté (SWRU546E, 3.5.1 a tabulka 3-3).
- **Po každém zapnutí mu hlava pošle nastavení.** Je to soubor TI pro 14 m, `ISK_14m_extended.cfg`.
  Na tolik věž i střílí, dál ne.

## Mapa přepážek

**Maličký lidar na boku hlavy se před hrou jednou rozhlédne.** Měří jediný bod přímo před sebou.
Hlava ho jednou otočí dokola a věž pak ví, jak daleko je v každém směru nejbližší přepážka.

1. Věž se postaví na místo a zapne.
2. Někdo ji na dálku nechá rozhlédnout, [registrem](../REGISTERS.cs.md). Dělá se to po každém
   zapnutí a pokaždé, když se věž přenese: sama nepozná, že ji někdo otočil, a stará mapa by ji pak
   mátla.
3. Jedna otáčka asi za 10 s se 100 měřeními za vteřinu dá bod každých 0,36°, to je 9 cm na 15 m
   (spočítáno).
4. Pak je lidar celou hru vypnutý, [svým vlastním stabilizátorem](#napájení), takže mu nevadí
   kouř ani záblesky a jeho světlo se neplete do světla hry.

**Co z mapy pozná:**

- **Hráč, který je dál než přepážka v jeho směru, je za ní,** takže na něj věž
  [nestřílí](#kdy-střílí).
- **Kde vzdálenost skočí, tam přepážka končí;** tam může hráč vyjít.
- **Směr, kde se nic nezměřilo,** je buď volný, nebo končí černou přepážkou, kterou lidar z dálky
  nevidí. Tam věž střílí jen tak daleko, kam lidar vidí i černou, asi 6 m.

**Co nevidí:**

- **Zná jen výšku, ve které je lidar.** Nízká přepážka pod ním a okno nad ním v mapě nejsou.
- **Kdo tam při rozhlížení stojí,** toho vezme za přepážku. Dělá se to proto, když tam nikdo není,
  nebo ještě jednou.

**Lidar je YDLIDAR SDM18:** 21 × 15 × 8 mm, 1,4 g, 3,3 V a nejvýš 150 mA, po UARTu, 0,2 až 18 m na
světlou desku ([údaje](../sheets/README.cs.md)); asi 750 Kč. Na černou, která vrátí desetinu světla,
asi 6 m (spočítáno; jeho list to neříká).

## Kdy střílí

**Jen na hráče, kterého má na mušce, nikdy naslepo.** Musí platit všechno najednou:

1. Je odjištěná.
2. Má mapu přepážek. Dokud se nerozhlédla, nestřílí.
3. Radar na hlavě ho vidí právě teď. Jak ho ztratí, věž hned přestane: nestřílí ani na místo, kde
   byl, ani tam, kde by měl být.
4. Je blíž než přepážka v jeho směru.
5. Je v dosahu a v části, kterou věž hlídá. Obojí jsou [registry](../REGISTERS.cs.md); směr se
   počítá od značky na podstavci.
6. Obě serva jsou tam, kam byla poslaná.
7. Podstavec a hlava se slyší. Mnohokrát za vteřinu si přes sběrací kroužky říkají, že běží. Když od
   druhého nepřijde nic čerstvého, zastaví každý to svoje: hlava střelbu a náklon, podstavec
   otáčení. Kdo ještě slyší nebo má UWB, ten to ohlásí.

**Když svítí oblek, je to ještě jistější:** hlaveň čte přímo světlo hráče a přes přepážku žádné
světlo neprojde. Bez jeho světla není zásah.

## Jak je chytrá

Nastavuje to [registr](../REGISTERS.cs.md), takže jedna věž může být lehká pro začátečníky a těžká
pro ostatní:

| úroveň | co dělá |
|---|---|
| 0 | míří tam, kde hráč je, když ho najde |
| 1 | z jeho posledních míst spočítá, kde bude, až se otočí, a míří tam |
| 2 | jako 1 a počítá i s hráčem za přepážkou: otáčí se s ním a čeká, kde vyjde |

- **Na každé úrovni střílí jen [na hráče, kterého má na mušce](#kdy-střílí).** Úroveň říká jen
  to, kam zatím míří.
- **Tři radary v podstavci pořád stojí,** takže hráče sledují, i když se hlava otáčí; z jeho míst,
  jak jdou po sobě, spočítá procesor podstavce, kudy jde.
- **Úroveň 2 využívá toho, že radar přes tenkou přepážku vidí.** Kovová mu hráče schová. Jak daleko
  vidí přes dřevotřísku, se musí vyzkoušet.
- **Jestli je mezi nimi přepážka a kde končí,** řekne [mapa](#mapa-přepážek).

## Hlaveň

**Jedna hlaveň s jednou cestou světla, tou, kterou hra používá:** když svítí zbraň, je to
infračervená LED za čočkou, která posílá kód hry; když svítí oblek, je to [hlava zbraně, která
čte](../guns/README.cs.md#hlava), celá, s oběma čočkami a vlastním procesorem. Deska hlavy věže
slouží oběma hrám: co hra nepoužívá, to se neosadí.

- **Na 15 m trefí místo velké jako dlaň,** asi 0,4°; širší kužel se dá udělat vždycky. Když má
  zářič asi 1 mm, chce to ohnisko asi 150 mm (spočítáno zhruba, nezměřeno).
- **Řídí ji procesor hlavy** svými časovači a vystřelí, jen [když smí](#kdy-střílí).
- **Světlo má 940 nm,** nejběžnější infračervené.
- **Vysílač jsou LED na desce, které spíná AO3400A s budičem UCC27517,** jako ve zbraních a
  výbušninách, jejich proud drží zdroj proudu. Přijímač a
  vysílač se musí shodnout na vlnové délce, nosné, rychlosti a kódu.
- **Nosná 57,1 kHz a 9 520 Bd,** šest period nosné na bit (spočítáno). Hotový přijímač Vishay
  TSDP34156 bere shluky nejméně 6 period a mezery nejméně 6 ([údaje](../sheets/README.cs.md)).
- **Žádný UART:** nosnou i bity dělají časovače hlavy, na každý bit šest period.
- **Kód je ten ze hry,** [11101](../PRINCIPLE.cs.md#kód-ve-světle), kód zařízení, ve vlastním
  okénku, šestnáctkrát za vteřinu; každý podle něj pozná věž.
- **Když svítí oblek, hlaveň jen čte** jeho [obyčejné bity](../PRINCIPLE.cs.md#kód-ve-světle), 19
  040 Bd, na každý se podívá 16krát; v okénku věže svítí [kroužek na
  sestřelení](#kroužek-na-sestřelení). Její hlava dostává jedním drátem takt PPS a druhým říká, kdo
  to byl a kam, jako ve zbrani.
- **Je to jedno ze [zařízení](../RADIO.cs.md#cyklus),** má číslo, okénko ve světle a přihrádku přes
  UWB, ať svítí kdokoli. Čas okénkům dává UWB, takže modul UWB má do procesoru hlavy vlastní drát na
  takt PPS.
- **Teploměr vedle diody,** TMP1075, je nepovinný: v teple svítí infračervená LED míň.

## Kroužek na sestřelení

**Kdo trefí kroužek, trefí věž.** Osm rovných plátů asi 12 × 10 cm stojí do osmiúhelníku na límci
otočné části. Jsou ze stejného plexi a se stejným nátěrem jako [pláty
obleku](../suit/README.cs.md#zbroj).

| | svítí zbraň | svítí oblek |
|---|---|---|
| 16 čidel TSDP34156, dvě v plátu | vidí rány i výbuchy | vidí výbuchy |
| pásek s infračervenými LED, asi 1,6 m | – | svítí ve štěrbinách mezi pláty |
| kdo ránu hlásí | věž: trefil mě hráč 12 | zbraň: trefila jsem číslo 80 |

- **Pláty jsou rovné,** protože pásek se na hranu neohne, a tak se nic nemusí ohýbat zatepla.
- **Čidla tam jsou, ať svítí kdokoli,** takže věž zničí i granát nebo mina. Stojí asi 460 Kč.
- **Když svítí oblek, kroužek na sestřelení posílá 11101 ve vlastním okénku věže,** bez pulzů nosné,
  jinak by to čidla obleků vzala za výbuch. Napájí se jako LED [části
  obleku](../suit/part-shines.cs.svg), z vlastního TPS62933, a když svítí, bere asi 0,4 až 0,6 A.
  Cívka pásku stojí asi 690 Kč a spotřebuje se z ní třetina.
- **Jako rány se počítají jen okénka lidí,** takže vlastní hlaveň ho netrefí.
- **Věž zásah jen hlásí.** Kolik jich vydrží, počítá hra, a ta ji vypne. Pak věž nestřílí, neotáčí
  se a nesvítí, dokud ji hra zase nezapne.
- **Je na hlavě,** kam jde čas z UWB, a na límci nestojí před radarem.
- **Počítá se jen kroužek na sestřelení, ne celá věž.** Zblízka se musí stopa zbraně velká jako dlaň
  trefit do těch 10 cm, na 20 m má její tečka průměr 41 cm. Že má kroužek průměr asi 30 cm, je
  odhad, věž ještě nemá rozměry.

## Serva

**Dvě Feetech STS3250 (převod 1 : 345):** jedno otáčí věží, druhé naklání hlaveň. Každé udrží
50 kg·cm, když při 12 V stojí zablokované, a asi 16 kg·cm trvale, podle tabulek obchodů
([údaje](../sheets/README.cs.md)).

- **Každé samo ví, kde je:** má magnetické čidlo se 4 096 kroky na otáčku, 0,088° na krok, to je na
  15 m 23 mm; dlaň je tam asi 4,5 kroku (spočítáno). Vůle v převodech může být větší, podle listu
  menšího STS3215 až 0,5°, na 15 m 13 cm. Jiné čidlo polohy není potřeba; věž se jednou zkalibruje,
  [registrem](../REGISTERS.cs.md).
- **Otáčí se pořád dokola v krokovém režimu serva,** o tolik kroků od místa, kde stojí. Jeho
  víceotáčkový režim by po sedmi otáčkách na jednu stranu skončil (stejný
  [list](../sheets/README.cs.md)).
- **Každé má ke svému procesoru vlastní sběrnici,** otáčení k tomu v podstavci, náklon k tomu na
  hlavě: poloduplex po jednom drátu, tak jsou ta serva udělaná. Hlásí svou polohu, rychlost, zátěž,
  napětí, teplotu a proud; zveřejněný program řídí STS3250 podle stejné tabulky jako STS3215
  ([LeRobot](https://github.com/huggingface/lerobot/blob/v0.3.3/src/lerobot/motors/feetech/tables.py)).
- **Jedou za nabíječkou, z jejího výstupu jako všechno ostatní,** bez měniče, od 6 do 12 V. Na
  slabou baterku jsou slabší, zhruba podle napětí. **Dráty mají tlusté,** aby na nich proud obou
  zablokovaných najednou, každé 4,2 A při 12 V, ztratil málo.
- **Každé má elektronickou pojistku,** [níž](#když-se-servo-zasekne). Kdyby nabíječku přesto
  přetížila, věž zhasne, a to dost jasně říká, že se zasekla.

### Když se servo zasekne

**V mechanice se něco zachytí, servo se vypne, než něco zlomí, a věž to řekne přes UWB.** Před
každým servem je elektronická pojistka TI TPS259461L
([list](https://www.ti.com/lit/ds/symlink/tps25946.pdf), SLVSGA8B): 2,7 až 23 V, 28 mΩ.

1. **Trvale pustí 2,2 A,** nastavuje to 1,5 kΩ, s tolerancí 2,0 až 2,4 A. Servo bere pod zátěží
   1,4 A (údaj obchodu), zablokované 2,9 A ze skoro prázdné baterky a 3,8 A z plné (spočítáno).
2. **Rozběh smí na chvilku vzít dvakrát tolik,** asi 0,4 s, nastavuje to 470 nF. Zkrat se odpojí
   hned.
3. **Co trvá déle, je porucha:** vývod pojistky FLT to řekne procesoru vedle ní a ten servo vypne
   jejím vývodem EN. Smí to udělat i dřív, nad tím, co říká
   [registr](../REGISTERS.cs.md#hledání-a-otáčení). Kdyby procesor stál, pojistka se vypne sama
   vlastním teplem a zůstane vypnutá.
4. **Věž to sama hlásí** jako [registr](../REGISTERS.cs.md) „porucha serva“: které z obou to je.
   Porucha otáčení jde z podstavce do hlavy po RS-485 a odtud ven přes UWB.
5. **Přestane střílet, ale nevypne se celá.** Obě serva i hlaveň jsou vypnuté a věž není odjištěná;
   všechno ostatní běží dál: procesory, radary, UWB. Odpovídá, její registry se dají číst i
   nastavovat a čeká, co se jí řekne.
6. **Řekne se jí to na dálku:** 0 zapsaná do toho registru serva zase zapne a pak se věž znovu
   odjistí. Když se zasekne znovu, všechno se opakuje. Tlačítko udělá totéž tím, že celou věž vypne
   a zapne.

- **Co začíná dřít, se pozná dřív, než se to zasekne.** Procesor pořád vidí proud, na vývodu
  pojistky ILM, a servo říká, jak rychle se točí. Když bere víc nebo se točí pomaleji, než má, věž
  jede dál, ale hlásí to jako [registr](../REGISTERS.cs.md) „servo jde ztuha“, aby se někdo včas
  podíval na ložiska. Kolik už je moc, ukáže zkouška.
- **Servo, které brzdí,** vrací proud do baterky: pojistka ho pustí oběma směry.
- Jak dlouho trvá rozběh, a tedy i těch 470 nF, ukáže zkouška.

### Kryt

**Látka hozená přes věž ji nesmí zastavit.** Počítáme s tím, že radary přes látku uvidí, ale
mechanika by ji namotala a zasekla se. Otočná část je proto jeden hladký kryt, nahoře kulatý: látka
z něj sjede a nemá se za co zachytit.

- **Hlaveň je uprostřed** a naklání se ve štěrbině vepředu, na ose držené z obou stran. Na jedné
  straně vedle ní je servo náklonu.
- **Radar hlavy se dívá dopředu přes kryt,** pod štěrbinou. Deska hlavy je za ním, protože [radar se
  do ní zasouvá](#jak-je-připojený-radar-hlavy), a sahá nahoru vedle hlavně; tam, dál od kovu
  radaru, je modul UWB.
- **Lidar má malé okénko na boku,** maják je nahoře.
- **Dole se rozšiřuje do límce** přes mezeru nad podstavcem, aby se v ní nic nenamotalo. Otáčí se
  celý; stojí jen podstavec se třemi radary.
- **Je z ABS, silný 1,5 mm,** vylisovaný z desky přes formu, jako se dělají helmy ke kostýmům. Před
  radarem rozhoduje tloušťka: 1,5 mm vrátí 1 až 5 % jeho signálu, podle druhu ABS, 2 mm pětinu
  (spočítal [`calc/tower.py`](../calc/tower.py) podle pravidla TI,
  [SWRA705](https://www.ti.com/lit/an/swra705/swra705.pdf), 2.3). Antény radaru jsou 4,8 nebo 7,3 mm
  za ním (2.4). V krytu ani v jeho barvě není žádný kov ani uhlík. UWB tak tenkou stěnou projde.
- **Neví se,** kolik světla projde látkou přes štěrbinu; vyzkouší se to.

## Procesory a řeč se světem

**STM32H743VIT6 v podstavci i na hlavě:** Cortex-M7 až na 480 MHz, 2 MB flash ve dvou bankách, 1 MB
RAM, čtyři USART a čtyři UART, šest SPI (ST, DS12110 Rev 7, první strany). Za svoje peníze, asi
10 USD, je nejsilnější, protože věž je jediná věc ve hře, která možná ještě bude muset počítat víc.

- **Podstavec:** tři blízké radary, servo otáčení, sběrací kroužky, USB; hlídač článků po SMBus a
  nabíječka po I2C; červená LED a čidlo světla.
- **Hlava:** přesný radar, lidar, servo náklonu, hlaveň, sběrací kroužky, modul UWB, maják, [kroužek
  na sestřelení](#kroužek-na-sestřelení).
- **Běží na 200 MHz,** hluboko pod tím, co umí. Hlava dostává sledované lidi z IWR6843ISK hotové;
  podstavec hledá lidi v bodech ze tří IWRL6432WMOD, z každého pět pohledů za vteřinu, a sleduje je.
  V běžné hře je to 7 % procesoru podstavce a 4 % procesoru hlavy.
- **Když je co počítat, takt jde nahoru,** nejvýš na 480 MHz. Tam 500 bodů v každém pohledu a dvacet
  lidí, mnohem víc, než kdy přijde, zabere v podstavci 38 %; a kdyby hlava sama dělala všechno
  sledování, které dělá její radar, 1 000 bodů a dvacet lidí 18krát za vteřinu, bylo by to 13 %. TI
  to má na Cortex-R4F na 200 MHz uvnitř radaru (TIDUE71, 2.3.3.1 a tabulka 5; SWRS219F, 8.3.4).
- **Z RAM si to největší řekne o 55 KB.** To všechno spočítal [`calc/load.py`](../calc/load.py) na
  emulovaném jádře, s takty pomalejšího; nic není změřené.
- **Modul UWB je na hlavě:** výš, kam je z Anchorů na stropě vidět a podstavec ho nestíní. Je jen na
  mluvení, výsledky a nastavení; poloha věže se neměří. Je to Insight SiP ISP3080-UX: UWB a nRF52833
  v jednom modulu, který má vlastní procesor a s procesorem hlavy mluví po UARTu, vedle něj jde takt
  PPS. Stejný modul má ve hře všechno, takže s ním věž mluví stejným programem.
- **Přihlásí se jako všechno ostatní,** svým kódem a svým druhem, obojí jsou
  [registry](../REGISTERS.cs.md).
- **Nastavuje se kabelem nebo stropem,** [jako všechno](../RADIO.cs.md#dvě-cesty-jak-věc-nastavit):
  USB je v [magnetickém konektoru](#baterka) na podstavci, kde se kabel netočí. Tudy přijdou i
  [programy všech tří procesorů](../PROGRAM.cs.md#věž).

### Jejich vývody

**Všechno se vejde: z 82 vývodů jich podstavec zabere 49 a hlava 47.** Ověřeno v listu ST (DS12110
Rev 7, obrázek 5 a tabulky 9 až 14, LQFP100). Co mají oba, je na stejných vývodech.

| vývody | názvy | v podstavci |
|---|---|---|
| 41 až 44 | PE11 až PE14 | první radar, SPI4: NSS, SCK, MISO, MOSI |
| 37 až 40 | PE7 až PE10 | týž: SPI_BUSY, konec jeho pohledu, WAKE_UP, reset |
| 51 až 54 | PB12 až PB15 | druhý radar, SPI2, ve stejném pořadí |
| 57 až 60 | PD10 až PD13 | týž: jeho čtyři další dráty |
| 28 až 31 | PA4 až PA7 | třetí radar, SPI1, ve stejném pořadí |
| 32 až 35 | PC4, PC5, PB0, PB1 | týž: jeho čtyři další dráty |
| 22 až 24 | PA0, PA1, PA2 | [pojistka před kroužky](#sběrací-kroužky): proud, ADC1_INP16; EN, FLT |
| 90, 91 | PB4, PB5 | BQ25798: jeho přerušení, zapnutí nabíjení |
| 95, 96 | PB8, PB9 | I2C4 jako SMBus do BQ40Z50-R2 |
| 70, 71 | PA11, PA12 | USB, OTG_FS |

| vývody | názvy | na hlavě |
|---|---|---|
| 55 až 57 | PD8, PD9, PD10 | první UART radaru, USART3: TX, RX; jeho reset |
| 51 | PB12 | jeho druhý UART, UART5: RX |
| 24, 25 | PA2, PA3 | ISP3080-UX, USART2: TX, RX |
| 22, 23 | PA0, PA1 | jeho takt PPS, TIM2_CH1; jeho reset |
| 37 až 39 | PE7, PE8, PE9 | lidar, UART7: RX, TX; EN jeho stabilizátoru |
| 28 | PA4 | hlaveň, když svítí: jak silně, DAC1_OUT1 |
| 30 | PA6 | hlaveň, TIM3_CH1: nosná s bity, když svítí; takt PPS do ní, když čte |
| 69 | PA10 | hlaveň, když čte: kdo to byl a kam, USART1 RX |
| 81 až 88 | PD0 až PD7 | kroužek na sestřelení, čidla 1 až 8 |
| 58 až 62 | PD11 až PD15 | čidla 9 až 13 |
| 40 až 42 | PE10 až PE12 | čidla 14 až 16 |
| 31 | PA7 | kroužek na sestřelení, když svítí: jeho kód, TIM14_CH1; jak silně, přes PA4, který hlaveň v té chvíli nepotřebuje |

| vývody | názvy | v obou |
|---|---|---|
| 63 až 65 | PC6, PC7, PC8 | sběrací kroužky, USART6: TX, RX; rychlost THVD1424, jeho vývod SLR |
| 97, 98 | PE0, PE1 | jejich servo, UART8: RX, TX, které se sejdou na jeho jednom drátu |
| 15, 16, 36 | PC0, PC1, PB2 | pojistka serva: proud, ADC123_INP10; EN, FLT |
| 92, 93 | PB6, PB7 | I2C1: BQ25798 a LTR-329ALS-01 v podstavci, TMP1075 na hlavě |
| 67 | PA8 | červená LED v podstavci, bílá na hlavě |
| 12, 13 | PH0, PH1 | krystal |
| 72, 76, 89 | PA13, PA14, PB3 | SWD: data a hodiny, a SWO |

- **Z každé pojistky jdou k procesoru vedle ní tři dráty.** EN rovnou a se 100 kΩ na zem, takže je
  pojistka vypnutá, dokud neběží program. FLT, výstup open drain, s 10 kΩ na 3,3 V. Proud přes 10 kΩ
  hned u pojistky, protože její vývod ILM snese nejvýš 50 pF
  ([list](https://www.ti.com/lit/ds/symlink/tps25946.pdf), 8.3.4); ampér je u hlavy 0,1 V a u serva
  0,27 V (spočítáno).
- **Každý radar v podstavci má svoje SPI,** protože TI neříká, že by mlčící radar společný drát
  pustil.
- **Každý procesor má krystal,** stejný jako [hlavní jednotka](../suit/main-unit/README.cs.md): mezi
  dvěma pulzy taktu PPS podle něj hlava počítá. Světlo snese [desetinu
  bitu](../PRINCIPLE.cs.md#kód-ve-světle), 10 µs, když věž svítí, a 48 µs, když čte.

## Co říká LED

**Jedna červená LED na podstavci,** řídí ji procesor podstavce. Bliknutí znamená totéž co u zbraní a
výbušnin:

<!-- the codes: tools/parts.py -->

| LED | co říká |
|---|---|
| tři bliknutí | je zapnutá |
| pak pět rychlých | dochází jí články |
| rychle pořád dokola, třikrát za vteřinu | má kvůli poruše [vypnutou hlavu](#sběrací-kroužky) |
| dvě krátká slabá každých 5 vteřin | je odjištěná: střílí na každého, koho má [na mušce](#kdy-střílí) |
| vteřinu svítí, vteřinu ne | nabíjí se |
| svítí pořád | je na kabelu a nabitá |
| nesvítí | není odjištěná a nestřílí, je sestřelená, nebo je vypnutá |
| LED testeru po krátkém stisknutí tlačítka | čím víc jich svítí, tím plnější články; pak zase zhasnou |

<!-- the codes end -->

- **Věž, která nebliká, nestřílí,** ledaže je blikání vypnuté. Jak často bliká, když je odjištěná, a
  jestli odjištěná je, jsou [registry](../REGISTERS.cs.md).
- **Čidlo světla LTR-329ALS-01** LED ve tmě ztlumí. Je na I2C nabíječky.

## Maják

**Jedna bílá LED na vršku hlavy bliká do všech stran, aby se věž v noci našla.** Je to volba navíc:
z výroby je vypnutá, zapne ji [registr](../REGISTERS.cs.md), i na dálku přes UWB, a ten taky říká,
jak často bliká.

- **Jeden vývod procesoru hlavy a odpor,** jako u červené LED, žádná další součástka. Bere asi 2 až
  3 mA ze 3,3 V (spočítáno pro 220 Ω a LED s 2,6 až 2,8 V, jak to u bílé bývá, nečteno z jejího
  listu). Vývod dá 8 mA a udrží přitom nejméně 2,9 V (ST, DS12110 Rev 7, tabulka 158).
- **Malá mléčná čepička na ní** rozloží světlo do všech stran; holá LED svítí hlavně nahoru.
- **Vždycky jedno krátké bliknutí,** nejméně vteřinu od dalšího, nikdy rychlá řada, kvůli epilepsii.
- **Říká jen, kde věž stojí.** Jestli je odjištěná, říká červená LED.

## Baterka

**Tři články LiFePO4 v sérii:** 9,6 V, plná asi 10,8 V a prázdná 8,4 V, na článek 3,6 a 2,8 V, takže
se celá vejde do 6 až 12 V pro serva a nabíjení se kvůli nim nemusí snižovat. Články hlídá
BQ40Z50-R2 a nabíjí BQ25798; oba zvládnou jeden až čtyři články. Články jsou [EVE
C40](../PARTS.cs.md#články) s 20 Ah. Všechno je v podstavci a všechno kromě třetího článku je stejné
jako v ostatních věcech hry.

- **Tlačítko** patří přímo hlídači, je na jeho vývodu SHUTDN: když se podrží vteřinu, odpojí články
  od všeho, když se podrží znovu, připojí je. Jiný hlavní vypínač není.
- **Tester** je jeho vývod DISP: po krátkém stisknutí ukáže pět LED, jak jsou články plné, i když je
  věž vypnutá.
- **Neusíná, vypne se celá:** když neslyší žádný Anchor tolik hodin, kolik říká
  [registr](../REGISTERS.cs.md), procesor podstavce dá hlídači povel, aby články odpojil.
- **Magnetický konektor,** Promax NF2347-05B, nabíjí a vede i USB: napájení, D+, zem, D−, napájení,
  nejvýš 12 V a 1 A. NIV1161 chrání data USB před 12 V, SMF12A bere špičky na napájení.
- **Nabíječka se probudí nastavená na 12,6 V, a to je na tyhle články moc**
  ([list](https://www.ti.com/lit/ds/symlink/bq25798.pdf), tabulka 7-2). Nabíjení proto drží vypnuté
  odpor na jejím vývodu CE, dokud procesor podstavce nevypne její watchdog a nezapíše 10,8 V.
- **Dva termistory** 103AT-2 leží na článcích, jeden pro hlídač, druhý pro nabíječku.
- **Tavná pojistka je hned u jejich konektoru,** jako v [ostatních věcech](../POWER.cs.md#články),
  ale větší než tamních 5 A: články tu dávají [až 10,8 A](#baterka). Která to bude, není
  vybráno.
- **Přes noc se vrátí nejvýš 13 Ah,** asi za 12 hodin z nabíječky Quick Charge na 12 V; z 5 V to
  trvá 28. Tolik smí věž za den spotřebovat, v průměru asi 11 W po 10 hodin hry (spočítal
  [`calc/tower.py`](../calc/tower.py)); zbytek z 20 Ah je rezerva.
- **Tři články jsou sešroubované** dvěma pásky za jejich závity M6, nic se nesvařuje; dohromady váží
  1,1 kg.
- **Konektor článků je XT60,** 30 A, a vedle něj JST XH s pěti kontakty, [jako v ostatních
  věcech](../POWER.cs.md#články), jen větší: dva články ze zbraně se do věže nezapojí a tři z ní
  zase do zbraně.
- **Z článků jde až 10,8 A,** když je baterka plná: 7,6 A do obou zablokovaných serv a 3,2 do
  [měničů](#napájení); ze skoro prázdné 5,9 a 4,1. To je jen na chvilku, než serva vypnou
  [elektronické pojistky](#když-se-servo-zasekne); trvale je to nejvýš 8,9 A. Články dají 60. Co
  bere hlaveň, v tom není.
- **Články odpojují čtyři AON7544,** v ostatních věcech dva: jeden pouští nabíjení, druhý provoz, a
  tady je každý dvojitý. Při 8,9 A a 50 °C v krabičce mají asi 67 °C, při 10,8 A trvale 76 °C, jen
  dva by měly 106 °C; snesou 150. Potřebují na to 13 cm² mědi silné 70 µm (spočítal
  [`calc/tower.py`](../calc/tower.py)).
- **Meze hlídače se musí zvednout:** z výroby odpojí články po 3 s při 8 A a po 6 s při 6 A a
  připojí je zase jen na nabíječce (OCD1 a OCD2 v jeho
  [příručce](https://www.ti.com/lit/ug/sluubk0b/sluubk0b.pdf), 2.6 a 15.9). Procesor podstavce
  zapíše vyšší, přes 11 A, když se články poprvé nabíjejí.

## Napájení

**Každý radar a každý procesor má svůj měnič, vždycky stejný TPS62933 jako v ostatních věcech.**
Bere 3,8 až 30 V, takže jede rovnou z napětí baterky, a dá 3 A
([list](https://www.ti.com/lit/ds/symlink/tps62933.pdf)). Sedí vedle toho, co napájí.

| kde | měnič | napájí | nejvýš |
|---|---|---|---|
| podstavec | tři TPS62933, 3,3 V | každý jeden radar IWRL6432WMOD | každý 1,09 A |
| podstavec | TPS62933, 3,3 V | procesor, malé čipy, THVD1424 | asi 0,65 A |
| hlava | TPS62933, 5 V | radar IWR6843ISK | [asi 2,5 A](#jak-je-připojený-radar-hlavy) |
| hlava | TPS62933, 3,3 V | procesor a THVD1424 | asi 0,65 A |
| hlava | TPS62933, 4,0 V, a dva TPS7A2033, 3,3 V | ISP3080-UX a lidar, každý svůj stabilizátor | asi 0,3 A |
| hlava | tady žádný, napětí baterky | hlaveň, která má vlastní měniče jako [hlava zbraně](../guns/README.cs.md#hlava) | není známo |
| hlava, jen když svítí oblek | TPS62933, 6 V | pásek [kroužku na sestřelení](#kroužek-na-sestřelení) | asi 0,6 A, když svítí |

- **Jeden pro všechny tři radary by nestačil:** kdyby se někdy sešly, berou dohromady 3,27 A. Když
  má každý svůj, špičku jednoho ostatní nepoznají, a když se jeden pokazí, zbytek vidí dál.
- **Nehřejí se:** špičky jsou krátké, v průměru bere radar při 15 m a pěti snímcích za vteřinu asi
  0,06 W (jeho list, 5.5).
- **Procesor ho má rovnou, bez TPS7A2033 za ním,** ten dá jen 0,3 A: na 200 MHz bere procesor v
  nejhorším 0,23 A, ale na 480 MHz 0,44 A s čipem na 85 °C a 0,55 na 105 °C, když v něm běží všechno
  (ST, DS12110 Rev 7, tabulka 129).
- **Lidar se vypíná vývodem EN svého stabilizátoru,** jako motorek v ostatních věcech.

## Sběrací kroužky

**Věž se otáčí pořád dokola, takže napájení a data jdou do otočné části přes sběrací kroužky** na
ose: pouzdro 22 mm s 12 okruhy po 2 A, třeba Adafruit 1196 (do 300 otáček za minutu) nebo Senring
SNM022A-12 ([údaje](../sheets/README.cs.md)).

| okruhů | co |
|---|---|
| 4 | baterka + |
| 4 | zem |
| 4 | RS-485 v plném duplexu: jeden pár dolů, jeden nahoru |

- **Servo otáčení zůstává v pevném podstavci** a pohání otočnou část; přes kroužky z něj nejde nic.
- **Otočná část má vlastní desku,** s procesorem a [vlastním napájením](#napájení). Ta na místě
  řídí servo náklonu, čte radar a řídí hlaveň a dolů posílá jen pár bajtů: kde je hráč. Rychlé
  signály na 3,3 V přes kluzné kontakty nejdou a časování světla na kroužky nečeká.
- **Přes kroužky jde RS-485 v plném duplexu,** obyčejný UART na dvou diferenciálních párech, pro
  každý směr jeden: snese rušení kontaktů a nikdy nepřepíná směr. Na každé straně je THVD1424, na
  plný duplex nastavený vývodem H/F; až 20 Mbit/s, nebo 500 kbit/s s pomalými hranami vývodem SLR
  (TI, SLLSFQ4A).
- **Napětí pro hlavu se dělají na hlavě,** z baterky, protože kroužky přidávají rušení.
- **Proud:** z plné baterky bere zablokované servo náklonu 3,8 A a měniče hlavy asi 1,9, ze skoro
  prázdné 2,9 a 2,5, s radarem počítaným za 3 A (spočítáno, desetina se v nich ztratí). Dohromady je
  to nejvýš 5,7 A a čtyři okruhy dají 8 A na pól; co bere hlaveň, není známo. Čtyři dráty 28 AWG,
  30 cm na každé straně kroužků, mají asi 0,032 Ω na pól: při 5 A ztratí 0,16 V a při 8 A 0,26 V
  (spočítáno; kontakty v tom nejsou).
- **Hlava má v podstavci před kroužky vlastní elektronickou pojistku,** stejnou TPS259461L jako
  [serva](#když-se-servo-zasekne): 6 A, podle tolerance 5,4 až 6,6, nastavuje to 549 Ω. Zkrat na
  hlavě nebo v kroužcích tak nezhasne podstavec. Procesor podstavce ji zapne, až sám běží, a vidí
  její proud i poruchu.
- **Víc tahle pojistka neumí, níž to hlídá procesor.** Pořád vidí, kolik hlavě teče, a sám ji vypne
  nad tím, co říká jeho [registr](../REGISTERS.cs.md#napájení), z výroby 5,5 A, které pojistka snese
  trvale. Registr se dá měnit za chodu a odpor drží horní hranici, i kdyby program selhal.
- **Když se hlava vypne, podstavec to zkusí znovu** po pěti vteřinách, nejvýš třikrát. Hlava, která
  zase běží, sama přes UWB řekne, že byla vypnutá, jako
  [registr](../REGISTERS.cs.md#hledání-a-otáčení) „porucha hlavy“, a věž není odjištěná, dokud ji
  někdo znovu neodjistí. Která neběží, ta zůstane vypnutá a řekne to [červená LED](#co-říká-led) na
  podstavci, protože UWB je na hlavě. Pozná to i server: [věž se hlásí jednou za
  vteřinu](../RADIO.cs.md#kdo-co-říká) a tahle zmlkla.
- **Napětí pouští pomalu,** 0,6 V za milisekundu, nastavuje to 3,3 nF (její
  [list](https://www.ti.com/lit/ds/symlink/tps25946.pdf), 6.7): kroužky jde asi 0,6 A po dobu 18 ms.
  Bez ní by si kondenzátory na hlavě vzaly přes kontakty jednou ranou přes 50 A (spočítal
  [`calc/tower.py`](../calc/tower.py)).
- **Na každé straně dva konektory:** XT30 na proud, všechny čtyři dráty jednoho pólu připájené do
  jednoho jeho kontaktu, 15 A; a JST XH se čtyřmi kontakty na RS-485. Půlka se schovanými kontakty
  je vždycky na straně, odkud proud přichází.

**Tři filtry drží rychlé špičky tam, kde vznikají:**

| kde | co | proč |
|---|---|---|
| **na hlavě hned za kroužky** | tlumivka 2,2 µH, 20 µF keramiky a dva polymerové kondenzátory 470 µF na 16 V | blikání hlavně a to, co dělají měniče a servo, zůstane na hlavě |
| **v podstavci před kroužky** | tlumivka 2,2 µH, 20 µF | rušení z kontaktů nepůjde do článků |
| **v podstavci před jeho měniči** | tlumivka 2,2 µH, 20 µF | servo otáčení necuká s radary a procesorem |

Obě tlumivky na cestě do hlavy musí snést 7 A. **Co trvá dlouho, to žádný filtr nezadrží:** rozjezd
nebo zaseknutí serva a jeden pohled radaru na hlavě, asi 25 ms, jdou přes kroužky tak, jak jsou, a
na to mají svých 8 A.

## Seznam

<!-- the list: tools/parts.py -->

| díl | JLCPCB | kusů | na co |
|---|---|---|---|
| TI IWRL6432WMOD | nemají | 3 | [v podstavci, dokola](#jak-najde-hráče) |
| TI IWR6843ISK | – | 1 | na hlavě: sleduje hráče do 15 m |
| Samtec QTH-030-01-L-D-A | C2843756 | 1 | na desce hlavy: [do něj se zasune IWR6843ISK](#jak-je-připojený-radar-hlavy) |
| YDLIDAR SDM18 | – | 1 | na boku hlavy: [mapa přepážek](#mapa-přepážek) |
| Feetech STS3250, 1 : 345 | – | 2 | [otáčení a náklon](#serva) |
| sběrací kroužky, pouzdro 22 mm, 12 okruhů po 2 A | – | 1 | [baterka a RS-485](#sběrací-kroužky) do otočné části; třeba Adafruit 1196 |
| Amass XT30U-F | C99102 | 2 | před sběracími kroužky a za nimi: proud baterky |
| Amass XT30U-M | C99101 | 2 | druhé půlky |
| JST XH, 4 kontakty | C144395 | 2 | RS-485, před sběracími kroužky a za nimi, na deskách |
| JST XHP-4 | C144403, C140573 | 2 | druhé půlky, na drátech sběracích kroužků |
| TPS259461L | C3662776 | 3 | elektronické pojistky [obou serv](#když-se-servo-zasekne) a před kroužky [hlavy](#sběrací-kroužky) |
| 2,2 µH, 20 µF | – | od každého 3 | [filtry](#sběrací-kroužky): před kroužky, za nimi a před měniči podstavce |
| polymerový kondenzátor 470 µF, 16 V | nevybráno | 2 | k filtru za kroužky |
| STM32H743VIT6 | C114409 | 2 | procesor podstavce a procesor hlavy |
| krystal 16 MHz | C13738 | 2 | jejich hodiny, u každého dva kondenzátory 10 pF |
| THVD1424 | C5359161 | 2 | RS-485 v plném duplexu, na každé straně sběracích kroužků jeden |
| Insight SiP ISP3080-UX | C40602885 | 1 | na hlavě: UWB, čas, výsledky a nastavení |
| JST GH, 8 kontaktů | C265111 | 3 | jeden na procesor: [první program](../PROGRAM.cs.md#první-program), s 10 kΩ |
| hlaveň | nevybráno | 1 | [jedna cesta světla, ta ze hry](#hlaveň): infračervená LED za čočkou, nebo celá hlava zbraně, která čte |
| čidla TSDP34156 | C511551 | 16 | [kroužek na sestřelení](#kroužek-na-sestřelení), dvě v každém z osmi plátů |
| světlo kroužku na sestřelení | nevybráno | 0 nebo 1 | jen když svítí oblek: asi 1,6 m [pásku z obleku](../suit/README.cs.md#zbroj) a co ho napájí |
| TMP1075DGKR | C2864807 | 0 nebo 1 | [teploměr](../PRINCIPLE.cs.md#teploměr), na hlavě vedle diody; nepovinný |
| červená LED KT-0603R | C2286 | 1 | na podstavci: [její stav](#co-říká-led) |
| bílá LED 2835, 5000 K | C210317 | 1 | na vršku hlavy: [maják](#maják), s odporem |
| LTR-329ALS-01 | C284894 | 1 | na podstavci: světlo v okolí, ve tmě ztlumí červenou LED |
| článek LiFePO4 EVE C40, 20 Ah | – | 3 | [baterka](#baterka), v sérii |
| termistor 103AT-2 | – | 2 | na článcích: pro hlídač a pro nabíječku |
| Amass XT60-F | C98734 | 1 | na článcích: jejich proud |
| Amass XT60-M | C98733 | 1 | na drátech připájených do desky podstavce |
| JST XHP-5 | C144404 | 1 | na článcích: jejich tenké dráty |
| JST XH, 5 kontaktů | C157991 | 1 | jeho druhá půlka, na desce |
| větší tavná pojistka | nevybráno | 1 | [tavná pojistka článků](#baterka), hned u jejich konektoru |
| BQ40Z50-R2 | C2845123 | 1 | [hlídá články](../POWER.cs.md#hlídač-a-tlačítko) |
| AON7544 | C315567 | 4 | odpojí články od zbytku |
| spínač | libovolný | 1 | tlačítko: podržet vteřinu, zapnout nebo vypnout |
| zelená LED KT-0805G | C2297 | 5 | tester: jak jsou články plné |
| BQ25798 | C2876593 | 1 | [nabíječka](../POWER.cs.md#nabíječka) |
| Promax NF2347-05B | – | 1 | magnetický konektor: nabíjení a USB |
| NIV1161MTWTAG | C2902289 | 1 | chrání data USB před 12 V |
| SMF12A | C19077506 | 1 | bere špičky na napájení z konektoru |
| TPS62933 | C3200405 | 3 | [3,3 V v podstavci](#napájení), jeden na radar |
| TPS62933 | C3200405 | 2 | 3,3 V pro procesory, každý svůj, i pro drobnosti a THVD1424 |
| TPS62933 | C3200405 | 1 | 5 V na hlavě, pro IWR6843ISK |
| TPS62933 | C3200405 | 1 | 4,0 V na hlavě |
| TPS7A2033 | C2862740 | 2 | 3,3 V ze 4,0 V: ISP3080-UX a lidar, každý svůj |

**Tady není:** spoušť, pojistka, Hallova čidla, pípák, motorek zpětného rázu, kamera.

<!-- the list ends -->

Cívky, kondenzátory a malé odpory přijdou se schématem.

**Cena** tohohle seznamu je asi 13 000 Kč, bez hlavně, desek a jejich osazení
([`calc/price.py`](../calc/price.py)).

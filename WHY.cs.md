# Lampyris, laserová hra — co se odložilo a proč

Zpět na [Lampyris](README.cs.md).

## Rádio

- **868 MHz pro nálož a její odpalovač.** Druhé rádio, jeho anténa a modul u serveru kvůli jednomu
  krátkému kódu, který UWB přenese taky.
- **Všichni hráči naráz, rozlišení kódy** jako u CDMA. Přijímač UWB čte vždycky jen jednu zprávu;
  i když má každý vlastní kód,
  [asi polovina zpráv se ztratí](RADIO.cs.md#víc-naráz).
- **Celý strop mluví spolu,** stejná zpráva ve stejný okamžik. Na starším rádiu to funguje, na našem
  to není vyzkoušené a z takové zprávy žádný Anchor nepozná, čí hodiny slyšel. V šestnácti
  přihrádkách se celý strop vystřídá za cyklus nebo dva a rozkaz pro všechny říká, od kterého cyklu
  platí, takže ke všem dojde jako jeden.
- **Vlastní přihrádka pro každý Anchor, ať jich je kolik chce.** Cyklus má svou délku, takže se
  každá další přihrádka musí něčemu vzít: 128 Anchorů by chtělo 64 ms z 62,5 ms. Místo toho Anchory,
  které jsou daleko od sebe, [mluví naráz](RADIO.cs.md#víc-anchorů-než-přihrádek).
- **Dalších šestnáct přihrádek nad 32 Anchorů.** Ostatním by vzaly 8 ms a Anchory by se navzájem
  nečetly o nic líp, než když se střídají.
- **Pravidelná zpráva jen kvůli hodinám.** Seřídí je i to, co Anchory říkají tagům; krátká zpráva je
  jen pro Anchor, kolem kterého nikdo nehraje.
- **Přihrádky po 0,2 ms.** Hráč měl tři, na oblek, na zbraně a na výbušniny, a Anchor měl 68 % času
  plno. Teď za hráče mluví jeho oblek a zbylo místo na dvakrát delší rozběh.
- **Každá zbraň mluví po UWB sama,** podle nastavení. Se 112 zbraněmi je věcí 265 i víc a 512 jich
  chce i s nejkratší zprávou 81 ms, cyklus má 62,5 ms. Zbraň má své zápěstí, takže jen
  poslouchá.
- **Volná přihrádka pro výbuch** místo jedné vlastní. Nálože odpálené společně mluví všechny naráz:
  ze šesti ve dvanácti volných přihrádkách by se dvě nebo víc potkaly v 78 případech ze 100.
- **Dvakrát tolik Anchorů na kanálech 5 a 9.** Přinesly by dvakrát tolik přihrádek, a na ně už
  světlo nemá další okénka.
- **Strop hlásí každý zásah zvlášť střelci a zvlášť trefenému.** V nejhorším je to 56 zpráv na
  cyklus a strop má 28 přihrádek; stačí jeden seznam pro všechny.
- **IEEE 802.15.4 mezi zápěstím a zbraní,** rádio ze Zigbee. Při 250 kb/s trvala zpráva 1 ms a o
  jedno místo v pořadí se muselo dělit osm hráčů.
- **500 kb/s na zápěstí.** Všichni hráči by potřebovali 72 ms z cyklu 62,5 ms. Na 2 Mb/s rádio hůř
  slyší.
- **Odpalovač mluví přes zápěstí.** Zápěstí má hráč dvě a se zbraní v každé ruce žádné nezbývá.
  Odpalovač má UWB sám a patří ke své náloži.
- **Každý tag si počítá polohu sám.** Server je stejně potřebuje všechny, kvůli výbušninám.
- **Měření vzdálenosti tam a zpátky** (two-way ranging). Na každý Anchor chce několik zpráv; tady
  stačí jedna pro všechny.
- **Kabel pro čas Anchorů.** Jak se jejich hodiny rozcházejí, jim ukáže samo UWB.
- **Enhanced ShockBurst mezi zápěstím a zbraní.** Je osmkrát rychlejší než vybrané rádio, ale mají
  ho jen čipy Nordic.
- **Bluetooth mezi zápěstím a zbraní.** Jeho program se řídí vlastním časem; tady musí cyklus říkat,
  kdy rádio mluví.
- **Bluetooth na nastavování z telefonu.** Vešel by se: celý program s ním zabere na stejném čipu
  166 KB ([příklad od Nordicu, jak se
  přeložil](https://devzone.nordicsemi.com/f/nordic-q-a/116542/need-to-check-build-log)) a ovladač
  UWB asi 35 KB navíc, a to ze [440](PROGRAM.cs.md#co-se-vejde). Jenže telefon nastavuje věci jednu
  po druhé a [Anchor všechny naráz](RADIO.cs.md#dvě-cesty-jak-věc-nastavit), a byl by to třetí
  program jednoho rádia a ještě stránka do telefonu k napsání. Moduly ho mají, takže by se žádná
  deska neměnila.
- **Hotový program pro UWB.** Dá se koupit pro stejný modul, ale je uzavřený a dá nejvýš [700 poloh
  za sekundu](https://docs.leapslabs.com/leaps-solutions/comparison/). Je to záloha, kdyby naše
  Anchory neudržely společný čas.
- **Chtít klíč i po kabelu.** Kdo má kabel, může stejně nahrát jiný program.
- **Server potvrzuje každou zprávu.** Anchor ji už slyšel.
- **Klíč pro každé zařízení, klíč dohodnutý vzduchem.** Hra trvá minuty a za tu dobu nikdo klíč
  neprolomí.
- **DWM3001C jako náhradní modul.** Stojí asi třikrát tolik.
- **UWB venku.** Za strom [nevidí](RADIO.cs.md#venku-bez-uwb) a každého by musely slyšet čtyři
  Anchory. Podle předpisů by tam smělo mluvit 5 % času ([EU 2024/1467, bod
  4.1](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ%3AL_202401467)).
- **Anchory spojené přes nRF místo Wi-Fi.** Každý má takové rádio jen jedno a to musí poslouchat
  hráče; program, který zprávy předává dál, bychom museli napsat, Wi-Fi ho má hotový.
- **Anchory spojené přes UWB.** Přes 30 m listí není slyšet.
- **Anchory spojené pod 1 GHz.** Stromy z toho uberou nejmíň, ale je to modul navíc, pomalý, a na
  868 MHz [se smí mluvit 1 % času](https://gov.cz/vestniky/a9qaats/1531028547.pdf) (článek 3, g4).
  Na 470 MHz smějí jen bezdrátové mikrofony (článek 10, g).
- **Wi-Fi v helmách.** Dosáhne dál: dvě desky s ESP32-C6 a anténou na desce někdo [změřil v poli a v
  lese](https://developer.espressif.com/blog/2024/12/esp-now-for-outdoor-applications/) a obyčejná
  Wi-Fi donesla na 150 m v poli 60 zpráv ze 100, v lese na 80 m ani polovinu. Byl by to ale modul
  navíc do každé helmy, výbušniny, vlajky a odpalovače, 382 mA, když mluví
  ([ESP32-C6-MINI-1](https://www.espressif.com/sites/default/files/documentation/esp32-c6-mini-1_mini-1u_datasheet_en.pdf)).
  S Anchorem každých 30 m není potřeba.
- **GPS ve zbraních, výbušninách a vlajkách.** Všechny jsou tam, kde je nebo byl nějaký hráč, a ten
  ji má v helmě.
- **GPS na centimetr** (RTK). Chce na hřišti stanici, jejíž opravy, asi [300 bajtů za
  vteřinu](https://docs.px4.io/main/en/advanced/rtk_gps), jdou do všech helem, a dražší modul s
  anténou zvlášť. A tak přesná je jen pod volným nebem, ne u zdí, kde se lidi schovávají. Na mapu a
  na zóny stačí metr.
- **Hotová krabička pro drony,** třeba [MicoAir MG-F10](https://micoair.com/mg-f10/). Přijímač v ní
  je stejně přesný jako samotný modul, stojí asi čtyřikrát tolik a pulz jde podle stránky výrobce
  jen na LED.

## Světlo

Kde se něco srovnává s 86 ranami ze 100 a s 11, které jdou vedle, je obojí spočítané se čtyřmi
záblesky na ránu. V návrhu jsou [dva kódy](PRINCIPLE.cs.md#co-dělají-dva-kódy) a jeden z nich sám
dává 82 a 2.

- **Osm cyklů za sekundu.** Rána čekala až osminu sekundy a hráč, který běžel, byl mezitím pryč: ze
  100 ran na něj jich trefilo 61, [se šestnácti cykly 87](PRINCIPLE.cs.md#kód-ve-světle).
- **Celé číslo ve světle.** Se startem, stopem a tmavým bitem je to jedenáct bitů, takže by se do
  cyklu vešlo jen 54 okének místo 85. Číslo stejně řekne okénko.
- **Tmavý stop jako na sériovém portu.** Nic by neoznačilo konec a osamocený záblesk lampy by byl
  kód.
- **Stop jednoho kódu přes start dalšího.** Ušetří bit, ale dvě světla na 57,1 kHz, která se sejdou
  přesně proti sobě, se navzájem zhasnou a čidlo nevidí nic.
- **Čtyři číslice mezi startem a stopem.** Na každé straně po nich zbude jen půl bitu tmy místo
  celého a víc už není co říct.
- **Která ruka vystřelila.** Ve světle to nikdo nepotřebuje; zásah je zásah. Chtělo by to víc kódů.
- **Obě zbraně hráče se střídají,** pravá v sudých cyklech a levá v lichých. Každá by čekala dvakrát
  tak dlouho a ze 100 ran na běžícího by trefilo 61 místo 87. Svítí naráz a jejich světla se
  sčítají.
- **Čtyři záblesky na ránu, čím dál slabší,** a platí část, která vidí i ten nejslabší. Ze 100 ran
  našlo správnou část 86 místo 82, ale počítalo se i 11 místo 2 těch, které šly 15 až 35 cm vedle
  ([`calc/pane.py`](calc/pane.py)), a ran jsou pak jen čtyři za sekundu.
- **Jeden záblesk na ránu.** Dva potvrzují jeden druhého, nebo druhý spraví, co první minul;
  [co z toho platí](PRINCIPLE.cs.md#co-dělají-dva-kódy), je registr.
- **Jen záblesk v okénku, když svítí zbraň.** Hotové čidlo ho vydá
  [o 4 až 9 period později](sheets/README.cs.md), jednou dřív, jednou později, takže by zásahem byl
  skoro každý druhý záblesk lampy.
- **Osm pulzů v každém bitu obleku, který svítí,** jak to chce hotové čidlo. Půlka čtení zbraně
  padla do mezer mezi nimi. S polovičním světlem se ze 100 ran přečetlo 96 s [hladkými
  bity](PRINCIPLE.cs.md#kód-ve-světle) a 74 s pulzy; když bylo světla dost, šlo to s obojím
  ([`calc/marks.py`](calc/marks.py)).
- **Jedna čočka, z půlky matná, ve zbrani, která čte.** Ze 100 ran přečetla správně o tři víc než
  dvě celé čočky v trubce, 85 proti 82 ([`calc/lens.py`](calc/lens.py)), ale musí se brousit
  a zbraně by měly na čtení jinou trubku než na svícení.
- **Pásek 850 nm pro oblek, který svítí.** Zblízka je vidět jako slabá červená a všechno ostatní ve
  hře svítí na 940 nm.
- **Zesilovač fotodiody na 5 V** kvůli vyššímu předpětí. Procesoru by pak mohl dát víc než 3,3 V,
  které jeho vstup snese. Předpětí to nepotřebuje: katoda je na napětí baterie a anodu drží
  zesilovač na 1,65 V.
- **Počítat pulzy** místo toho, aby se četly. Neřekne to, jak silně část svítí, a podle toho zbraň
  vybírá, když vidí dvě.
- **Číst bity tam, kde by měly být.** Čidlo vydá každou hranu dřív nebo později až o 2 periody
  a v nejhorším se tím ztratilo 12 kódů ze 100. [Čas mezi začátky obou
  záblesků](PRINCIPLE.cs.md#kód-ve-světle) se skoro nemění.
- **XL-2835IR-T202 ve výbušninách.** Její list nemůže být správně: měnila by na světlo dvě třetiny
  až devět desetin proudu. U SFH 4240 se ví, jak silná je.
- **Holá čidla, 162 kusů.** Zblízka padla tečka mezi ně a stovky drátů se lámou. Stejný počet čidel
  v [plátech](suit/README.cs.md#zbroj) najde správnou část o něco častěji, plát je zároveň zbroj
  a když oblek svítí, tak září.
- **Stejný počet v každém plátu,** jedno, tři nebo čtyři. Plát na hrudi je čtyřikrát větší než na
  rukavici, takže se čidla řídí oblekem. S jedním samotným najde správnou část 77 nebo 78 ran ze 100
  místo 86 a mrtvé čidlo nechá slepý celý plát ([`calc/pane.py`](calc/pane.py) s 1 za jménem).
- **Malé čočky na čidlech.** Jen roztáhnou to, co čidla vidí: co přidají do stran, uberou vepředu.
- **Plát ze tří vrstev,** nahoře fólie, pod ní čirý plast a bílá skořepina, mezi nimi vzduch. Se
  čtyřmi čidly v každém najde správnou část sotva častěji, 89 ran ze 100, a místo jedné věci se musí
  vyrobit tři.
- **Plát 3 mm.** Najde toho stejně, ale plexi je křehké.
- **Chromový sprej na rubu plátu** místo bílé. Odráží světlo jako zrcadlo a nerozptýlí ho, takže ho
  k čidlům doběhne míň: správnou část najde 84 ran ze 100 místo 86 a z těch, které jdou vedle, se
  jich počítá 38 místo 11 ([`calc/pane.py`](calc/pane.py) s MIRROR=1 WHITE=0.75; kolik sprej vrátí,
  je odhad).
- **Vrstvy, které vracejí světlo, místo bílé,** slisované jako v optickém vlákně. Udrží jen to, co
  běží podél plátu; bez bílé najde správnou část 54 ran ze 100 a z těch vedle se jich počítá 82. Pod
  černou pomáhají, [v lisovaném plátu](suit/README.cs.md#lisované-pro-sérii).
- **Bílá fólie bez lepidla na rubu,** měkké PVC, které drží na hladkém. Přímo na plastu neudělá víc
  než barva a [výrobce jedné
  takové](https://generalformulations.com/wp-content/uploads/VSC-NTC-10PT.pdf) jí venku dává tři
  měsíce.
- **Laboratorní bílá,** síran barnatý, který vrací asi 97 % místo 85: stejných 86 ran ze
  100 a 9 těch vedle místo 11 (WHITE=0.97).
- **Čirá vrstva pod černou,** jako kolem skla optického vlákna. Obyčejný lak láme světlo stejně jako
  plexi a nic uvnitř neudrží; musel by to být silikon nebo něco podobného, a na tom žádná barva
  nedrží.
- **Polopropustné zrcadlo na plátu.** Ven pustí stejně jako dovnitř.
- **32 čtení na bit s STM32H563VGT6 a jeho vlastním převodníkem.** S
  [16bitovým převodníkem](guns/README.cs.md#hlava) přečte stejně rámců i 16 čtení
  ([`calc/slots.py`](calc/slots.py)) a stačí menší procesor.
- **Kousky hotového infračerveného pásku ve výbušnině,** jedenáct po třech LED. Při 6 V bere jedna
  jeho LED 7 mA a všechny dohromady dají asi 40 mW světla místo 3,4 W z 33 SFH 4240. Oblek by výbuch
  ve svých plátech viděl z 1 m místo z 11; při 12 V, na které výbušnina nemá napájení, ze 2
  ([`calc/level.py`](calc/level.py)).
- **Výbuch, který zasahuje podle vzdálenosti po UWB.** Na desce nechce nic navíc, ale jde přes tenké
  zdi, takže by server potřeboval plán arény. Výbuch zasahuje
  [světlem](explosives/README.cs.md#koho-zasáhne).
- **9600 Bd,** kulatá rychlost. Okénka v ní nevyjdou celá; přesně spočítaná je
  [9520 Bd](PRINCIPLE.cs.md#kód-ve-světle).
- **7168 Bd pro hotové čidlo,** osm period na bit. Jeden bit se snáz pozná od druhého, ale okének je
  jen 64 místo 85.
- **9520 Bd i pro oblek, který svítí.** S jeho rámcem jedenácti bitů by cyklus zaplnilo 54 obleků
  a na žádné zařízení by nezbylo místo. Rámec devíti bitů nemá start ani stop a bez nich zkazí
  většinu ran už hodiny vedle o půl bitu.
- **Čiré tabule prosvícené z hran,** které září celou plochou: na hráče jsou dražší asi o 700 Kč,
  spáry stejně zůstanou tmavé a září každý škrábanec.
- **Kamera ve zbrani** místo fotodiody: na systém za rozumnou cenu moc.
- **Čočka vyříznutá nebo slepená ze dvou.** Dvě celé za sebou v trubce udělají to samé a nikdo
  nemusí řezat.
- **Řada bílých záblesků.** Epilepsie.
- **Zásoba světla ve zbrani,** kondenzátor plněný přes odpor. Bez ní je obvod jednodušší.
- **Bílý nebo mléčný plast přes LED.** Bílý s TiO2 pustí čtvrtinu infračerveného a zbytek hodí
  zpátky ([jak to dělají jiní](OTHERS.cs.md#v-plastu)); bílá patří pod ně.

## Zbraně

- **Odstřelovací puška na dávky.** Byla by to druhá útočná puška: deska i hlava jsou stejné.
- **Pojistka a přepínač na odstřelovací pušce.** Zbraň, která střílí po jedné ráně, nemá dávku,
  a s otevřeným závěrem nevystřelí.
- **Spínače u závěru.** Kontakty se opotřebují každým nabitím; magnet se ničeho nedotýká. A jeden
  samotný, vepředu, by za nabití vzal každé cuknutí.

- **Tlačítko na zápěstí, kterým se bere zbraň.** Soused by zmáčkl to svoje. Která je to ruka, ukážou
  dvě LED, které spolu bliknou, a ano řekne spoušť.

## Výbušniny

- **Výbušnina, která patří hráči, u jehož ruky se zapne.** Každá hra to chce jinak, takže kdo ji
  odjistí a kdo zajistí, jsou registry, a čí je, ví server.
- **E73 vedle modulu UWB.** ISP3080-UX má stejné rádio k zápěstí, USB i dost vývodů; dva procesory
  by byly dva programy a linka mezi nimi.
- **Víc způsobů, jak jednu věc odpálit.** Granát vybuchne podle času, nálož na dálku, mina od nohy
  nebo od svého lanka; každá si hlídá jen ten svůj, i když je deska stejná.
- **DRV5032FA jako Hallovo čidlo.** Stačí mu 4,8 mT, takže by ho zmátl každý zatoulaný magnet; ZE
  chce 63 mT.
- **Vývod procesoru pro každý spínač pod nohou.** Zapojené vedle sebe na jednom drátu udělají to
  samé.
- **Pípák s cívkou.** Má v sobě magnet a vedle něj jsou Hallova čidla.
- **PKLCS1212E4001 od Murata jako pípák.** Výrobce [ho přestává
  vyrábět](https://www.tti.com/content/dam/ttiinc/products/PCN/Murata/Murata-D08491-A-Q0145.pdf).
- **Magnet ve víku nášlapné miny,** jako má její kolík. Noha na kraji víko nakloní a střed se skoro
  nepohne; čtyřem spínačům dokola je jedno, kde noha je.
- **Rozkaz odpalovačem, ať nevybuchne.** Skutečné nic takového nemají: nálož se zajistí na místě,
  rukou.

## Věž

- **Vlastní počítání zásahů, kolik jich vydrží.** Počítá je hra, stejně jako u hráče, a věž vypne.
- **Zvon přes otočnou část.** Muselo by přes něj ven světlo hlavně, radary i UWB. Otočná část má
  [vlastní hladký kryt](tower/README.cs.md#kryt) a hlaveň kouká ven jeho štěrbinou.
- **Kamera.** Že někdo vběhl dovnitř, vidí radary.
- **Šestnáct hotových čidel TSDP34156 dokola.** Vidí jen oblek, který svítí, radary najdou hráče
  v obou hrách.
- **Dva články jako v ostatních věcech.** Dají nejvýš 7,2 V a serva jedou rovnou z baterie a jsou
  tím silnější, čím blíž jsou 12 V.

### Jak najít hráče

- **Rádiem hry (kde podle rádia hráč je).** Chce to přesný plán arény, neřekne to výšku a věž by
  střílela do zdí. Rádio je na domluvu zařízení, na výsledky a na nastavení.
- **Lidarem.** Ve hře ho oslepí kouř a záblesky: měří, co se vrátí, a kouř mu jeho světlo vrátí
  hned. Dělá jen [mapu přepážek](tower/README.cs.md#mapa-přepážek), před hrou.
- **HLK-LD6001A.** Dělaný jen na strop, kouká dolů a nesmí se hýbat.
- **HLK-LD2450 dokola.** 24 GHz, ale jen 6 m; žádný radar na 24 GHz, který by řekl, kde člověk je,
  dál než na 6 až 8 m, se nenašel (HLK-LD2461, Ai-Thinker Rd-03D: 8 m).
- **HLK-LD6004 na hlavě.** Jen 6 m, kdežto IWRL6432WMOD dosáhne za míň peněz na 15 m.
- **IWRL6432WMOD na hlavě.** 15 m jen ve své ose, výška jen zhruba, pět snímků za sekundu;
  IWR6843ISK sleduje s firmwarem od TI do 15 m.
- **DFRobot C4001.** 25 m, ale jen vzdálenost, ne kde.
- **IWR6843ISK přes jeho USB.** Hlava by musela být USB host s ovladačem na CP2105 té desky; stejná
  data jdou rovnou z UART.
- **Podstavec mlčí, když hlava měří.** Hlava vysílá skoro půlku času (TIDUE71), takže by jeden
  z nich čekal; jejich pásma jsou od sebe daleko.
- **Acconeer A121 na přesné zaměření.** Má jednu anténu na vysílání a jednu na příjem, takže měří
  jen vzdálenost, ne kde v jeho svazku hráč je, ani jak je velký.

### Mapa přepážek

- **Lidar, který se otáčí sám** (LDS02RR z vysavače, RPLIDAR C1). Váží 100 až 200 g a má vlastní
  motor; hlava se stejně otáčí a stačí jeden bod ve výšce věže.
- **Benewake TF02-Pro.** Černou přepážku vidí až na 13,5 m, ale má 69 × 42 × 26 mm, 50 g a je
  třikrát tak drahý.

### Sběrací kroužky

- **Sběrnice serv, UART radaru a signály hlavně přes kroužky.** Rychlé signály 3,3 V na kluzných
  kontaktech chytají rušení; s deskou na hlavě zůstanou tam.
- **CAN přes kroužky.** Jen dva okruhy, ale se dvěma procesory není žádná sběrnice ke sdílení;
  RS-485 v plném duplexu na čtyřech okruzích nechá na proud osm okruhů tak jako tak.
- **I3C přes kroužky.** Sběrnice na krátké spoje na desce, ne na kluzné kontakty.
- **THVD1420.** Jen poloviční duplex: jeden pár, který přepíná směr.
- **Sběrací kroužky s dírou v ose.** Velké a drahé; servo otáčení pohání otočnou část z podstavce
  a v ose sedí obyčejná kapsle.

### Procesory

- **STM32H563VGT6 z obleku.** Stačil by: v běžné hře ho práce vezme 5 %, úplně nejvýš 64 %
  ([`calc/load.py`](calc/load.py)). Jenže za asi 1,70 USD na kus navíc má STM32H743VIT6 2,7krát
  větší výkon (1027 DMIPS proti 375, ST, DS12110 Rev 7 a DS14258 Rev 6, první strany) a dvakrát
  větší flash, a věž může ještě růst.
- **STM32H7A3VIT6.** Stejné jádro na 280 MHz, 599 DMIPS (DS13195 Rev 8, první strana), za 26 USD.
- **ESP32.** Výkonu má dost, ale jeho Wi-Fi tu není potřeba: ven mluví UWB.
- **První program hlavy přes kroužky,** bootloaderem od ST, který umí i UART. Jeho vývod BOOT0 by se
  na hlavě musel držet v jedničce, takže by se hlava stejně otevírala.
- **Šest holých plošek na první program,** TC2030-NL od Tag-Connect. Nechtějí žádnou součástku, ale
  jejich kabel se na nich drží rukou a z jeho šesti drátů nezbyde žádný na odpor, který programátoru
  říká, co deska dovolí.

### Hlaveň

- **Obě cesty světla osazené vedle sebe.** Vyplatí se to, jen když se věž postaví dřív, než hra
  rozhodne, kdo svítí, nebo když slouží arénám obojího druhu; plošky pro obojí udělají to samé za
  pár korun.

### Serva

- **Tavná pojistka.** Nic neřekne, někdo ji musí přijít vyměnit a ze skoro prázdné baterie bere
  zaseknuté servo moc málo na to, aby ji brzo přepálilo.
- **TPS25961, elektronická pojistka z větví obleku.** Dá nejvýš 2 A a žádný rozběh nepustí.
- **Větev pro serva mimo nabíječku,** aby ji nemohla přetížit. S jejich elektronickými pojistkami to
  stačí, jak to je: věž, která zhasne, je zaseknutá.
- **Měnič na 12 V pro serva.** Rovnou z baterie silnými dráty je to jednodušší.
- **Feetech STS3215.** Zastavené dá při 12 V 30 kg·cm; STS3250 dá 50 kg·cm za o trochu víc peněz.
- **Dynamixel XM430-W350.** 10 až 14,8 V a 4,1 N·m, ale přes 7 000 Kč za kus.
- **CubeMars G30, motor do gimbalu.** 0,08 N·m, na svou cenu moc slabý, a chce vlastní budič.
- **Čtyři články LiFePO4.** Plné dají 14,6 V, víc než 12 V pro STS3250.

### Kryt

- **2 mm plastu.** Pevné a snadno se to tiskne, ale vrátí to pětinu signálu radaru.

### Maják

- **Bílé světlo výbušnin,** 32 LED s čipem, který jim drží proud. Aby bylo vidět, kde věž stojí,
  stačí jedna LED rovnou z procesoru.

### Baterie

- **Vlastní USB konektor na podstavci.** Magnetický konektor nabíjí a přenáší i USB.
- **Jeden velký tranzistor místo dvou malých.** AON6512 má 1,7 mΩ a stačil by, ale stojí 0,52 USD
  a dva AON7544 0,21 USD, a ty jsou ve všech ostatních věcech.
- **Fastony na desce.** Drží tak pevně, že když se strhávají, zlomí desku.

## Napájení

- **Vlastní obvod pro zbraně a granáty,** s jedním článkem. Dva obvody znamenají dva programy a dva
  způsoby oprav; jeden stačí.
- **Ploché články.** Snáz se nafouknou.
- **Články 14500 do zbraní a výbušnin.** 0,6 Ah a většina jejich výrobců dává 0,25 až 0,6 A, kdežto
  bílý záblesk bere 1,6 A. 18650 má třikrát víc, dá 6 A a stojí míň; dva se vejdou tam, kde má
  pistole zásobník.
- **Molex Picoflex na článcích.** Stejný mají kabely obleku, takže by šlo články zapojit do špatné
  desky a spálit ji.
- **Hlavní spínač mezi články a hlídačem.** Musel by být dvoupólový, na plus a na střed článků: když
  se rozpojí jen plus, visí spodní článek na hlídači pořád přes drát od středu a mohl by se přes něj
  vybít. Je to další součástka, která se může rozbít, a články jdou stejně vyndat konektorem.
- **Nabíječka na opasku.** Kabelem opasku by muselo jít napájení, data USB i I2C nabíječky; takhle
  nese jen napájení z článků a dva dráty hlídače.
- **Spínaný měnič pro motorek.** Cívka a další součástky, aby se ušetřilo asi 30 mA na chvíli, kdy
  se motorek třese; zvládne to stabilizátor z rodiny, která tam už je.
- **Tranzistor pro motorek.** Spíná ho vlastní vývod stabilizátoru.
- **Čip na tlačítko a LED testeru.** Na obojí má vývody hlídač článků.
- **5,0 V zapnuté pořád.** Jen odpory hradla by braly asi 50 µA a procesor by musel kabel hlídat
  sám.
- **Tlačítko hlídače připojené i na procesor,** třeba kvůli rozkazu několika rychlými stisky. Mezi
  svými krátkými pohledy drží hlídač ten vývod na zemi (jeho list, 6.1 a 9.2.2.2.3), takže by
  procesor viděl tlačítko pořád zmáčknuté.
- **Tlačítko, které procesor blokuje nebo čte,** aby nikdo věc nevypnul omylem. Chce to součástky,
  v obleku další drát a program;
  [schované tlačítko](POWER.cs.md#hlídač-a-tlačítko) nechce nic.
- **Zásuvka USB v každém pouzdře.** Do otevřené díry jde prach; magnetický konektor je zavřená
  plocha.
- **5 V před stabilizátory helmy a zápěstí.** V jejich stabilizátorech by bylo dvakrát tolik tepla
  než ze 4 V.

## Oblek

- **RS-485 na data uvnitř obleku.** Na 1,5 m a z jedné baterie stačí obyčejné dráty; je to čip navíc
  na obou koncích každého kabelu. Jde tak jen [takt PPS](suit/main-unit/README.cs.md#linky),
  protože je to jeden signál pro všechny.
- **Budiče pro takt PPS,** dva SN74LVC3G17 v hlavní jednotce a drát ke každé jednotce. Jeden pár
  s RS-485 dojde ke všem částem naráz.
- **Takt PPS předávaný procesorem.** Pár to zvládne bez programu a signál mají všichni stejný.
- **Rádio zápěstí a rádio helmy rovnou na hlavní jednotce,** vlastními kabely. Visí na procesoru své
  části, takže má každá část jednu linku.
- **4 V z hlavní jednotky do rukou.** Jejich kabel by se lišil od ostatních a v cizím konektoru by
  deska shořela.
- **Čidla nebo světla nohou rovnou ze zad.** Spousta drátů přes kyčel a koleno; s procesorem na
  každé noze stačí jeden kabel.
- **Druhý kabel do helmy,** pro její motorek a světla rovnou z hlavní jednotky. Krk se hýbe nejvíc
  a dva kabely jsou dvakrát tolik drátů, které se tam zlomí.
- **Napájení části dvěma páry.** Ty dráty potřebují data a takt PPS.
- **Kabel do zdi,** s plnými dráty. Na Picoflex je moc tlustý, ten bere izolaci nejvýš 1,00 mm.
- **Čidlo světla na každé zbrani.** Stačí to jedno v helmě, jeho hodnota jde do zbraně rádiem.

## Aréna

- **Switch s Wi-Fi v sobě.**
  [CRS418](https://servethehome.com/mikrotik-crs418-8p-8g-2s5axq2axq-rm-review-the-all-in-one-poe-switch-router-with-wifi-6)
  od MikroTiku napájí osm portů, na naše Anchory málo. Přístupový bod Wi-Fi na volném portu udělá to
  samé.

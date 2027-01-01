<div align="center">

# Rádio

**Kdo kdy mluví, přes UWB i rádiem na krátkou vzdálenost, a co říká.**

↑ [Lampyris](README.cs.md)

</div>

---

**V UWB jsou dvě jména:** **Anchor** visí na stropě a ví se, kde je; **tag** je všechno, co se hýbe
a co se hledá: helma, zbraň, výbušnina, odpalovač, vlajka. Věž je taky tag, ale nikdo se neptá, kde
stojí. Tag musí slyšet několik Anchorů, pak se najde, kde je.

| pásmo | jak | kdo s kým |
|---|---|---|
| UWB, kanál 5; 9 je [v záloze](#kanál); [venku 2,4 GHz](#venku-bez-uwb) | přihrádky v cyklu; poloha z času příchodu, UL-TDoA | tagy s Anchory, Anchory mezi sebou |
| 2,4 GHz | [každá ruka má svoje pásmo](#rádio-na-krátkou-vzdálenost), 1 Mb/s | zápěstí se svou zbraní, zápěstí s výbušninou nebo vlajkou, která je u něj |

Čísla počítají [`calc/radio.py`](calc/radio.py), [`calc/exact.py`](calc/exact.py) a
[`calc/cycle.py`](calc/cycle.py), změřená nejsou a žádný program ještě není napsaný. **Systém se
dokončí, až když se vybere, kdo svítí;** zprávy a cyklus níž platí pro obojí a potom se přizpůsobí
tomu, co se vybralo.

## Ať svítí kdokoli

| | svítí zbraň | svítí oblek |
|---|---|---|
| jak dlouho rána čeká na [svoje okénko](PRINCIPLE.cs.md#kód-ve-světle) | průměrně 31 ms, nejvýš 62 | stejně dlouho, na okénko toho, koho trefí |
| kdo o zásahu ví první | oblek | zbraň |
| kudy zásah jde | oblek, server, střelec | zbraň, zápěstí, oblek, server, trefený hráč |
| jak dlouho to trvá | průměrně 0,08 s, nejvýš 0,13 | průměrně 0,09 s, nejvýš 0,13 |

## Kdo dělá co

1. **Tag mluví** ve své přihrádce cyklu.
2. **Každý Anchor, který ho slyší,** zprávu odemkne, poznamená si na zlomek nanosekundy, kdy přišla,
   a obojí pošle po kabelu na server.
3. **Anchor ji potvrdí** přes UWB, a to sám. Server se na tom nepodílí.
4. **Server** dostává čistá data: kdo, co a kdy. Najde polohy a dá Anchorům, co mají říct; zbytek je
   na nich.

## Cyklus

Trvá 62,5 ms, za vteřinu jich je šestnáct a má 125 přihrádek po 0,5 ms. V každé mluví jen jeden.
**Dva tagy nikdy nemají stejnou,** kromě nových, které se dělí o posledních dvanáct a v nich se
[můžou potkat](#přihlášení). Dva Anchory ji mají společnou jen tam, kde je jich [víc než
přihrádek](#víc-anchorů-než-přihrádek), a pak jen takové, které visí daleko od sebe.

| přihrádek | od | kdo mluví |
|---|---|---|
| 16 | 0 ms | Anchory: [co musí vědět všichni a koho slyšely](#co-říkají-anchory) |
| 56 | 8 ms | helmy, každá za celého svého hráče |
| 41 | 36 ms | výbušniny, věže a vlajky, každá ve své |
| 12 | 56,5 ms | Anchory s delšími příkazy serveru a každý, kdo se [přihlašuje](#přihlášení) |

- **Věc má všude jedno a to samé číslo:** je to její [okénko ve
  světle](PRINCIPLE.cs.md#kód-ve-světle), její přihrádka přes UWB, číslo n od 7,5 + n/2 ms, a u
  hráče i jeho pořadí na zápěstí. Nejdřív jdou lidi, hned za nimi zařízení: s 56 lidmi začínají na
  57, se 16 na 17.
- **Tuhle hranici nastaví server před hrou,** nikdy během ní, protože každému zařízení by se změnilo
  číslo. Zařízení je výbušnina, nálož se svým odpalovačem, věž nebo vlajka. Kolik jich může být
  vedle kolika lidí, [je napsané u světla](PRINCIPLE.cs.md#kód-ve-světle).
- **Zbraně jen poslouchají.** Všechno, co mají říct, jde přes zápěstí a oblek a řekne to helma ve
  své přihrádce. Proto jich může být libovolný počet. Sama mluví zbraň přes UWB, jen když se
  přihlašuje nebo když nemá zápěstí.
- **Nálož a její [odpalovač](explosives/transmitter/README.cs.md) mají společnou přihrádku,**
  protože jsou jedna sada: v jednom cyklu mluví nálož, v dalším odpalovač, takže tlačítko je pokaždé
  stejně rychlé. **Víc náloží jedné sady se ve svých cyklech střídá:** ze tří přijde každá na řadu
  2,7krát za vteřinu. Kdo je kdy na řadě, jim dá server, [když se přihlásí](#přihlášení).
- **Kdo nemá co říct, mlčí.** Jen helma mluví i tak 8krát za vteřinu, aby server věděl, kde hráč je,
  a věž jednou za vteřinu, aby se poznalo, že zmlkla.
- **Šestnáct přihrádek je rozdělení času, ne počet Anchorů.** Do šestnácti Anchorů má každý svou, a
  když je jich míň, střídají se v přihrádkách dokola.
- **Když všichni říkají nejdelší zprávu,** má nRF52833 v Anchoru práci 27 % času, jeho linka k ESP32
  84 %, helma nebo mina 6 %.

## Jedna zpráva na všechno

| pole | bajtů | třeba: hráč 12 trefil hráče 30 do levé ruky |
|---|---|---|
| čí je | 2 | hráč 30, oblek |
| operace | 1 | 3, hlášení; ostatní jsou 0 čtení, 1 zápis, 2 odpověď, 4 potvrzení |
| číslo zprávy | 1 | 17 |
| [registr](REGISTERS.cs.md) | 2 | zásah |
| délka | 1 | 4, délka dat v bajtech |
| data | 0 až 32 | hráč 12, levá ruka, jak silné bylo světlo, cyklus; nejnižší bajt první |
| po rádiu ještě [pečeť](#zámek) | 4 | že je naše |
| kontrola | 2 | že přišla celá |

- **Všude jde stejná zpráva:** přes UWB, po kabelech obleku, rádiem na krátkou vzdálenost i přes
  USB. Nová funkce je nový registr, nikdy nový druh zprávy. Každé pravidlo hry je registr; hra sama
  je věc aplikace, mimo Lampyris.
- **Každý po cestě si ji nechá a opakuje ji,** dokud mu ji další nepotvrdí: zbraň, zápěstí, oblek,
  helma, strop. **Podle jejího čísla** se pozná zopakovaná od nové, takže se žádný zásah nepočítá
  dvakrát.
- **Zásah má 4 bajty,** takže se jich do jedné zprávy vejde osm.
- **Po kabelu** je mezi dvěma zprávami nula a uvnitř zprávy nikdy
  ([COBS](https://datatracker.ietf.org/doc/html/draft-ietf-pppext-cobs-00)), takže se po chybě hned
  najde další zpráva.

| přes UWB | data | trvá, z přihrádky 0,5 ms |
|---|---|---|
| jen hodiny, nebo jeden zásah | 4 bajty | 0,18 ms |
| nejdelší | 32 bajtů | 0,22 ms |

Většinu z toho zabere rozběh, na kterém se přijímač chytí, 128 symbolů: s tolika udává výrobce u
modulu [50 m na volném
prostranství](https://www.insightsip.com/fichiers_insightsip/pdf/ble/ISP3080/isp_uwb_DS3080.pdf)
(R7, 2.6).

**Čí je:** první bajt je číslo, druhý je díl té věci.

| číslo | kdo |
|---|---|
| 0 | nová věc, která ještě žádné nemá a ukazuje svůj kód |
| 1 až 97 | lidi a hned za nimi zařízení |
| 127 | všichni |
| 128 až 255 | Anchory |

| díl | u hráče | u nálože | u věže |
|---|---|---|---|
| 0 | hlavní jednotka, oblek jako celek | nálož | hlava |
| 1 až 7 | hlava, hruď, záda, levá ruka, pravá ruka, levá noha, pravá noha | 1 její odpalovač | 1 podstavec |
| 8 | deska UWB v helmě | – | její modul UWB |
| 9, 10 | levé zápěstí, pravé zápěstí | – | – |
| 11, 12 | zbraň levé ruky, pravé ruky | – | – |
| 255 | všechny | všechny | všechny |

## Kdo co říká

| kdo | co | kdy |
|---|---|---|
| helma za hráče | zásah: kdo, koho, které části těla | hned |
| | kolik ran zbraň vystřelila od začátku hry | po ráně |
| | co hráč drží ve které ruce | když se to změní |
| | články obleku a zbraní, závady | když docházejí, když se nějaká objeví |
| | jsem tady; [venku](arena/README.cs.md#venku) s GPS i kde | 8krát za vteřinu |
| výbušnina | odjištěná, zajištěná a u čí ruky, někdo se mnou hýbe, výbuch, články | hned |
| odpalovač | odpal moje nálože, články | hned |
| vlajka | stojím doma, někdo mě vzal, upustil mě, jsem zpátky, články | hned |
| věž | zapnutá nebo vypnutá, vystřelila, zásah, porucha serva nebo hlavy, články | hned |
| | jsem tady | jednou za vteřinu |
| strop všem | čím [každý cyklus](#co-říkají-anchory) začíná | v každém cyklu |
| | hra začíná nebo končí v cyklu X, nová pásma od cyklu X, nový klíč | když je potřeba |
| | seznam zásahů | když někdo někoho trefí |
| strop jednomu | jeho role 1 až 16, jeho tým, co má zakázané, vybuchni v cyklu X, nastavení | když je potřeba |

- **Co zásah, výbuch nebo upuštěná vlajka znamená, rozhoduje hra.** Věci říkají jen to, co se stalo.
  Čí výbušnina je, jestli zabíjí i vlastní a komu se počítá, je na
  [serveru](arena/server/README.cs.md).
- **Zakázat se dá** zbraň jedné ruky, celá ruka i se zápěstím, nebo až celý oblek mrtvého hráče.
  Náboje počítá hra podle ran a prázdnou zbraň zakáže.
- **Role je jen číslo, 1 až 16;** co znamená, jestli medika nebo obyčejného vojáka, ví jen server.

## Dvě cesty, jak věc nastavit

**Všechno, co se dá nastavit, je [registr](REGISTERS.cs.md),** a každý se čte i zapisuje oběma
cestami, stejnou zprávou:

| cesta | kam dosáhne | kdy |
|---|---|---|
| kabel, USB | na všechno, co má magnetický konektor; přes hlavní jednotku na celý oblek | vždycky; věc, která je [vypnutá](POWER.cs.md#spánek-a-probuzení), kabel probudí |
| strop, UWB | na všechno, co slyší Anchor, na jeden kus nebo na všechny naráz | vždycky, i uprostřed hry |

- **Druh hry je sada hodnot.** Na serveru se vybere třeba boj o vlajku a server je zapíše do všech
  věcí naráz; žádná zbraň, mina ani oblek neví, co se hraje.
- **Kde není aréna, stačí jeden Anchor na stole,** malá krabička vedle počítače: nastaví všechno, co
  je poblízku zapnuté; čtyři jsou potřeba, jen když se má hledat poloha.
- **Po rádiu nikdo nic nenastaví bez klíče.** Po kabelu [se klíč nechce](#zámek).

## Co říkají Anchory

**Nejdřív to, co musí vědět všichni,** 29 bajtů na začátku každého cyklu:

| bajtů | co |
|---|---|
| 4 | číslo cyklu |
| 1 | který systém se hraje a jestli se volají noví |
| 1 | kolik je lidí, hranice k zařízením |
| 14 | koho Anchor slyšel v minulém cyklu, bit pro každou z jeho 109 přihrádek |
| 9 | krátký příkaz pro jednoho: pro koho, který registr, hodnota |

- **Každý Anchor tak potvrdí naráz všechno, co slyšel,** a stačí jeden, který tag slyšel: s pěti
  Anchory a polovinou zakrytých cest se v dalším cyklu potvrdí 97 zpráv ze 100, s devíti skoro
  všechny.
- **Seznam zásahů** jde v posledních dvanácti přihrádkách, [jeden pro všechny](#kdo-co-říká):
  najde se v něm střelec i ten, koho trefil. Kdyby se to říkalo každému zvlášť, chtělo by 56
  střílejících lidí 56 zpráv za cyklus; takhle jsou čtyři, nebo sedm při šestnácti ranách za
  vteřinu.
- **Příkazy.** Příkaz pro hráče dá server nejbližšímu Anchoru, který v tom cyklu mluví; když hráčovo
  zařízení neodpoví, dá ho v dalším cyklu jinému. Příkaz pro všechny, třeba začátek hry, říkají
  všechny Anchory jeden po druhém a je v něm cyklus, od kterého platí. Všichni tak začnou ve stejnou
  chvíli, ať ho slyšeli od kteréhokoli Anchoru.
- **Když není co říct,** tam, kde nikdo nehraje, řekne Anchor jen číslo cyklu, 4 bajty.

## Víc Anchorů než přihrádek

Na stropě může být 32, 64 nebo 128 Anchorů na stejných šestnácti přihrádkách. **V jedné přihrádce
jich pak mluví několik naráz, každý svou zprávu, a jen ty, které jsou daleko od sebe.** Kdo
poslouchá, přečte ten blízký: přijde první a je nejsilnější. Vzdálený neslyší a ani ho nepotřebuje.

| Anchorů | kdo mluví | naráz v přihrádce | každý Anchor přečte aspoň | tag dostane potvrzení v dalším cyklu |
|---|---|---|---|---|
| do 16 | všechny v každém cyklu | 1 | všechny, které slyší | viz [výš](#co-říkají-anchory) |
| do 32 | všechny v každém cyklu | 2 | 3 jiné | 99 ze 100 |
| do 64 | polovina v každém cyklu | 2 | 7 jiných | 97 až 100 ze 100 |
| do 128 | polovina v každém cyklu | 4 | 4 jiné | 97 až 100 ze 100 |

- **Nad 32 se střídají jako pole na šachovnici:** černé v sudých cyklech, bílé v lichých. Kolem
  každého tagu tak v každém cyklu mluví některé z nejbližších.
- **Co slyšely jen ty, které zrovna mlčí,** tag zopakuje a ony to potvrdí o cyklus později; za dva
  cykly je potvrzených přes 99 zpráv ze 100. I příkaz pro všechny trvá dva cykly.
- **Přihrádky rozděluje server** podle plánu stropu. V pravidelné mřížce visí ty, které mají jednu
  společnou, čtyři řady a čtyři sloupce od sebe; do 32 Anchorů čtyři řady, nebo čtyři sloupce.
- **Vysílají ve stejnou chvíli,** protože mají společné hodiny.
- **Čtyři naráz jsou nejvíc.** S osmi, což je 128 Anchorů bez střídání, nepřečte víc než polovina
  Anchorů žádný jiný a hodiny se jim rozejdou.

Spočítal to [`calc/radio.py`](calc/radio.py): Anchory v mřížce po 4, 8 a 15 m, zakrytá až polovina
cest, blízký o [7 dB silnější](#víc-naráz) než všechny vzdálené dohromady. Kdyby naše rádio
chtělo 10 dB, přečte pořád každý Anchor ze 128 aspoň 3 jiné a v dalším cyklu se potvrdí 93 zpráv ze
100.

## Jedny hodiny pro všechny Anchory

**Každá zpráva Anchoru srovná hodiny ostatních.**

1. Poloha každého Anchoru se jednou změří, takže se ví, jak dlouho mezi nimi letí světlo.
2. Ostatní si poznamenají, kdy ho slyšely, odečtou let a vidí, o kolik se jejich hodiny liší. Anchor
   mluví 16krát za vteřinu tam, kde jich je šestnáct až 32, kde jich je míň, tam častěji, a kde víc,
   tam 8krát. Ve zprávě je, čí je, takže nevadí, že mluví i někdo vzdálený.
3. **Takt cyklu** drží každý Anchor podle toho s nejnižším číslem, který slyší. Tag ho drží podle
   kteréhokoli Anchoru, který slyší, a zbraň taky.
4. **Pro polohy** musí hodiny souhlasit na zlomek nanosekundy, za kterou světlo uletí 30 cm. Počítá
   to server, a **jen z toho, kdy kdo zprávu slyšel, nikdy z toho, kdy ji Anchor podle sebe
   vyslal:** tak zpoždění jeho antény samo zmizí. U každého sleduje, o kolik se jeho hodiny liší a
   jak rychle se rozcházejí, protože dva krystaly se můžou lišit o 4 ppm ([každý je doladěný na
   2](sheets/README.cs.md)), a to samo je za jeden cyklus 75 m.

Podle toho, co říká tag, se hodiny srovnat nedají: nikdo předem neví, kde je. Kabel na čas není
potřeba, jen ten na data.

## Kanál

**Celá aréna jede na kanálu 5 a 9 je v záloze.** Modul i jeho anténa umí oba ([jeho
list](https://www.insightsip.com/fichiers_insightsip/pdf/ble/ISP3080/isp_uwb_DS3080.pdf), R7, 2.6).

- **Když někdo ruší kanál 5:** nová Wi-Fi na 6 GHz [do něj
  zasahuje](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12677308). Strop řekne,
  od kterého cyklu všichni přejdou; kdo to neslyšel, hledá strop na druhém kanálu.
- **Dvě haly vedle sebe** mají každá jeden a záloha pak nezbude žádné. V obou proto musí být vypnutá
  Wi-Fi na 6 GHz; ta na 5 GHz nevadí.
- **Proč ne rovnou 9:** dosáhne o pětinu míň daleko a přijímač bere 88 mA místo 72 (2.4).

## Víc naráz

UWB vysílá pulzy dlouhé asi 2 ns s dlouhými mezerami a začátky zpráv se liší kódem, takže to vypadá
jako CDMA. Není to tak: přijímač má jeden dekodér a čte jednu zprávu po druhé. Co se stane, když
jich mluví několik naráz, [změřili](https://pablocorbalan.com/files/papers/fire-secon19.pdf) na
starším rádiu stejného výrobce, DW1000:

| naráz | dojde |
|---|---|
| různé zprávy, každá s vlastním kódem | 42 až 53 % z každé |
| různé zprávy od devíti, jeden kód | jedna z nich, v necelé polovině případů |
| stejná zpráva od všech | přes 99 % |
| různé zprávy od dvou, jeden je dvakrát dál | skoro vždycky ta bližší (obrázky 2 a 10) |
| různé zprávy od několika, všichni stejně daleko | skoro nic |

- **Proto dva tagy nikdy nemluví naráz:** nikdo neví, který z nich je blíž.
- **Díky předposlednímu řádku můžou mít Anchory společnou přihrádku.** O kolik silnější musí ten
  bližší být, se měřilo se [stejnou zprávou od
  dvou](https://ewsn.org/file-repository/ewsn2020/132_143_lobba.pdf) (4.3, obrázek 9): 7 dB, to je
  2,2krát blíž. Na našem rádiu to nikdo neměřil.
- **Stejná zpráva od celého stropu** by taky prošla, ale [není potřeba](WHY.cs.md#rádio).

## Jak přesná je poloha

**Většinou asi na 10 cm, mezi lidmi asi na 30.** V hale 16 × 24 m s
[přepážkami](arena/README.cs.md#příklad-s-přepážkami) a s Anchory 5 m vysoko:

| | devět Anchorů, běžně | nejhůř | šestnáct Anchorů, běžně | nejhůř |
|---|---|---|---|---|
| **nic nestojí v cestě** | **7 cm** | 17 cm | **6 cm** | 15 cm |
| **sem tam někdo stojí v cestě** | **10 cm** | 32 cm | **8 cm** | 23 cm |
| **mačkanice** | **16 cm** | 48 cm | **11 cm** | 34 cm |
| UWB na rameni místo na helmě | 23 cm | 60 cm | 17 cm | 46 cm |

*Běžně* je prostřední ze sta míst, *nejhůř* je chyba, pod kterou se jich vejde 95. V řádcích je za
tělem 0, 15, 30 a 50 Anchorů ze sta. Spočítal to [`calc/exact.py`](calc/exact.py), sami jsme nic z
toho neměřili. Jiní to postavili se starším čipem DW1000, Anchory jim taky držely společný čas jen
rádiem, a tam, kde nic nestálo v cestě, naměřili 15 až 16 cm
([TALLA](https://pablocorbalan.com/files/papers/talla-ipin19.pdf), tabulka I); výpočet pro ten čip
dává 19.

**Co polohu kazí a co proti tomu je:**

| co | o kolik | co s tím děláme |
|---|---|---|
| tělo v cestě | zpráva přijde pozdě, jako by byla o [60 cm dál](https://arxiv.org/pdf/2104.11042) (tabulka III) | UWB je nahoře na helmě, Anchorů visí víc a server opožděné zprávě míň věří |
| špatně spočítané hodiny Anchorů | metry | [server sleduje](#jedny-hodiny-pro-všechny-anchory), o kolik a jak rychle se který rozchází |
| zpoždění antény Anchoru | [25 cm](https://pablocorbalan.com/files/papers/talla-ipin19.pdf) (oddíl VI-A) | server počítá jen s tím, kdy zprávu kdo slyšel, takže zmizí |
| hráč, který si dřepne | 43 cm místo 32 | server hledá i výšku |
| kam jsou antény natočené | asi 7 cm, odhad | musí se změřit, výrobce modulu nic neuvádí |
| Anchor visí jinde, než je zapsáno | o kolik visí vedle | jeho místo se změří laserem na 2 cm |
| čip sám | [2 cm](https://www.mouser.lt/datasheet/3/1081/1/QM33110W_Data_Sheet.pdf) (tabulka 18) | nic, je dobrý dost |

Věc musí slyšet aspoň čtyři Anchory a od šesti server pozná, který z nich má zpoždění. Počítá se, že
Anchor slyší na 35 m. Venku [dává polohu GPS](arena/README.cs.md#venku), asi na metr. Kolik jich
aréna potřebuje, je na [její stránce](arena/README.cs.md#kolik-anchorů), jak visí, na [stránce
Anchoru](arena/anchor/README.cs.md).

## Venku bez UWB

**Stejný cyklus se stejnými zprávami jde na 2,4 GHz a hodiny mu dělá GPS.** To rádio má v sobě
procesor každého modulu UWB, nRF52833. V helmě ho nic nepoužívá, v Anchoru [jen hlídá
pásmo](arena/anchor/README.cs.md#hlídá-pásmo).

- **UWB za strom nevidí.** Tolik dB zbývá nad tím, co přijímač ještě přečte, když kus cesty vede
  listím ([`calc/outdoor.py`](calc/outdoor.py), listí podle
  [Weissbergera](https://apps.dtic.mil/sti/pdfs/ADA118343.pdf)); pod nulou už není slyšet:

| cesta | UWB, 6,5 GHz | nRF, 2,4 GHz |
|---|---|---|
| 20 m volně | 6 | 32 |
| 20 m, z toho 10 listím | −2 | 26 |
| 30 m, všechno listím | −14 | 15 |

- **Každá zpráva má stejné místo jako v hale.** Při 1 Mb/s zabere ta nejdelší 0,46 ms z 0,5.
- **Wi-Fi a nRF se nikdy nepřekrývají.** Anchory [si mezi sebou povídají přes
  Wi-Fi](arena/anchor/README.cs.md#venku-bez-kabelu) a ta leží pod vším ostatním:

| kdo | MHz |
|---|---|
| Wi-Fi, kanál 1: Anchor s Anchorem | 2402 až 2422 |
| nRF, čtyři pásma [zápěstí](#rádio-na-krátkou-vzdálenost) | 2428, 2440, 2452, 2478 |
| nRF, hráči a věci s Anchory | 2466 |

- **Jsou to [registry](REGISTERS.cs.md#co-to-je),** které se přepíšou, když se jde ven. Cizí Wi-Fi
  je může rušit jako v hale a Anchory pak řeknou, kam se jde.
- **Vteřina GPS je přesně šestnáct cyklů.** S každým jejím pulzem tak začíná cyklus a jeho číslo si
  každý spočítá z data a času GPS. Všechny helmy a Anchory jdou spolu, aniž by si něco říkaly.
- **Pulz chodí asi na 30 ns**
  ([DAN-F10N](https://content.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf),
  R05, tabulka 1). nRF52833 ho zachytí přímo hardwarem, na 1/16 µs, a srovná si podle něj vlastní
  krystal. Světlu stačí asi 20 µs.
- **Helma poslouchá v každém cyklu a mluví, když má co říct,** a svoji polohu řekne jednou za čas.
- **Zbraň si bere čas ze zápěstí,** které má [takt PPS po drátu](suit/arm/README.cs.md) a mluví s ní
  32krát za vteřinu. Anchory poslouchat nemůže: její jediné rádio na 2,4 GHz má práci se zápěstím.
- **Výbušniny, vlajky a věže** si ho berou z Anchorů, a kde žádný neslyší, z kterékoli helmy: každá
  mluví na svém místě, takže se ví kdy.
- **Není vyzkoušené,** jak se na jednom těle snesou rádio helmy a rádio zápěstí a jak daleko je to
  slyšet mezi lidmi a stromy.

## Rádio na krátkou vzdálenost

**Každá ruka má svoje pásmo a v každém pásmu je stejný rámec:** hráči jeden po druhém ve stejném
pořadí jako ve světle, každý 0,5 ms. Zápěstí mluví a to, co drží, odpovídá. Obě ruce hráče jsou na
řadě ve stejnou chvíli. Všech 56 zabere 28 ms, takže se za cyklus vystřídají dvakrát, podruhé ve
dvou jiných pásmech:

| | pravá ruka | levá ruka | začíná v |
|---|---|---|---|
| poprvé | pásmo 1 | pásmo 2 | (n − 1)/2 ms |
| podruhé | pásmo 3 | pásmo 4 | 31,25 + (n − 1)/2 ms |
| [párování](#párování-a-odemknutí) | | | 28 a 59,25 ms, pokaždé 3,25 ms |

- **1 Mb/s, 8 bajtů každým směrem.** Zpráva trvá 0,16 ms, tam a zpátky 0,47.
- **Pásma jsou třeba 2 402, 2 426, 2 450 a 2 478 MHz.** Jedna Wi-Fi široká 20 MHz zabere nejvýš
  jedno ze čtyř, takže kvůli ní žádná ruka neohluchne. Dvě silné naráz udělají ruku hluchou v 17
  případech ze 100.
- **Zarušené pásmo se opustí.** [Anchory hlídají celých
  2,4 GHz](arena/anchor/README.cs.md#hlídá-pásmo) a server předem ví, která pásma jsou čistá.
  Strop řekne, kam přejít a od kterého cyklu, a přejdou všichni naráz. Trvá to asi půl vteřiny;
  zásah se drží, dokud není potvrzený.
- **Každý mluví jen tak nahlas, jak ten druhý potřebuje,** a víc, když někdo ruší. I nejslabší
  vysílání, −40 dBm, je slyšet asi 4 m daleko, takže si každý drží svůj čas.
- **Zbraň, která neslyší svoje zápěstí,** střílí ještě několik vteřin, je na to
  [registr](REGISTERS.cs.md#střelba), a pak už ne; když ho zase uslyší, pokračuje sama.

**Co je v těch 8 bajtech.** Nikdo jiný tam nemluví, takže se vynechá, čí zpráva je a jak je dlouhá,
a doplní to procesor ruky. Pečeť je navíc a další zpráva jde, až když je potvrzená ta minulá.

| bajt | zápěstí říká | zbraň říká |
|---|---|---|
| 1, co musí být hned | smí střílet, hra běží, která ruka, který systém | spoušť, pojistka, dávka, docházejí články |
| 2 | operace, dva bity; číslo svojí zprávy a číslo poslední, kterou dostalo, každé tři bity | to samé |
| 3 a 4 | který [registr](REGISTERS.cs.md) | to samé |
| 5 až 8 | jeho hodnota: okolní světlo, role hráče, tempo dávky | jeho hodnota: zásah, rány, články |

Co je zakázané, se tak zbraň dozví 32krát za vteřinu, ať se zrovna říká cokoli jiného.

## Párování a odemknutí

**Zbraň najde svou ruku podle dvou LED,** své červené a jedné na [zápěstí](suit/arm/README.cs.md):

1. Zbraň je na pojistce, odstřelovací puška má otevřený závěr, a zmáčkne se spoušť. V čase na
   párování se zeptá, kdo tam je, na −40 dBm, nejslabším, co rádio umí (nRF52840, 6.20.14.46).
   Zápěstí, která ji slyší, odpoví stejně potichu.
2. Vezme si to, které slyší nejsilněji. Její LED a LED zápěstí blikají spolu, v rytmu, který nemá
   žádný jiný pár, a ruka zavibruje.
3. **Blikají obě na hráči:** zmáčkne spoušť znovu, obě třikrát bliknou a zbraň je jeho.
4. **Bliká cizí ruka:** hráč nic nedělá a zbraň zkusí další. V houfu se to stane asi v 10 až 30
   případech ze 100, je to odhad.

- **Všechno jen na pojistce,** takže se při tom nikdy nevystřelí.
- **Zbraň se hráči vezme,** když si ji někdo jiný vezme na svoje zápěstí, nebo ručně: na pojistce se
  3 s drží spoušť a obě LED jednou dlouze bliknou.
- **Kdo si ji smí vzít,** je [registr](REGISTERS.cs.md#střelba): hráč, tým, role nebo kdokoli.

**Výbušnina a vlajka se jen zeptají, čí ruka je u nich,** když se [kolík vytáhne nebo
vrátí](explosives/README.cs.md#jak-se-odjistí) a když se [vlajka vezme](flag/README.cs.md). Zápěstí
řekne hráče, jeho roli a jeho tým. Práh −73 dBm tady nechá 44 cm ve volném prostoru a asi 14 cm přes
ruku, která se bere jako 10 dB (spočítáno). Odpalovač zápěstí nepotřebuje, [patří ke své
náloži](explosives/transmitter/README.cs.md).

## Přihlášení

1. **Po zapnutí věc mlčí a nesvítí.** Zkusí klíč z minula, a když sedí, pokračuje se svým číslem. Po
   výměně článků uprostřed hry je tak do vteřiny zpátky.
2. **Když nesedí,** počká, až strop zavolá nové, a řekne svůj kód v jedné z posledních dvanácti
   přihrádek, když tam nikdo nemluví. Koho nikdo neslyšel, ten počká náhodný počet cyklů a zkusí to
   znovu.
3. **Koho server zná,** ten dostane svoje číslo, svoje nastavení a klíč sám od sebe. Koho nezná,
   toho ukáže a někdo ho přidá ručně, přitom vidí, co se ještě vejde.

**56 obleků, 112 zbraní a 41 dalších věcí zapnutých naráz je přihlášených asi do 5 s.**

**Každý kus má svůj vlastní kód, 4 bajty, a druh výrobku, 2 bajty,** oblek, pistole, mina, věž a tak
dál. Obojí je registr. Kód se počítá z čísla, které dal každému procesoru výrobce (96 bitů v STM32,
64 v nRF52), takže ho nikdo nezapisuje.

## Zámek

**Aby se do hry nedostal nikdo cizí,** je každá zpráva po rádiu zamčená pomocí AES-128 a nese pečeť
4 bajty (AES-CCM). Když pečeť nesedí, zařízení zprávu zahodí.

| klíč | odkud je | co zamyká |
|---|---|---|
| arény | nahraje se spolu s [programem](PROGRAM.cs.md), pořád stejný | jen přihlášení |
| hry | pro každou hru udělá server nový | všechno ostatní |

- **Klíč hry dostane věc, když se přihlásí,** zbraň taky; další řekne strop všem.
- **Nahraná zpráva už později nemá cenu:** do zámku vstupuje číslo cyklu, přihrádka a kdo mluví. Nic
  se tak ani nezamkne dvakrát stejně, což se [nesmí](https://www.rfc-editor.org/rfc/rfc3610). Server
  počítá cykly od pevného dne, ve 4 bajtech, takže se osm let neopakují.
- **Po kabelu se nezamyká nic:** kdo má věc v ruce, může do ní stejně nahrát jiný program. Na
  začátku hry zapíše server všechna nastavení znovu.
- **Zastaví to toho, kdo by chtěl hru kazit pro zábavu, ne odborníka:** kdo z věci dostane klíč
  arény, může posílat falešné zprávy.
- **Nic to nezdržuje.** Procesor zamyká zprávu dopředu, asi za 30 µs (nRF52840, 6.7: 7,2 µs na
  16 bajtů).
- **Klíče mají i Anchory.** Anchor odemkne, co slyší, zahodí, co není naše, zbytek potvrdí a pošle
  dál po svém kabelu.
- **Světlo zamčené není.**

## Vlastní program

Stojí na [ovladači od Qorva](https://github.com/br101/zephyr-dw3000-decadriver), jehož licence to s
čipy od Qorva dovoluje. Vyzkoušet jako první, na koupených deskách, než se nakreslí jakákoli
vlastní: čtyři Anchory a dva tagy.

- jestli Anchor zvládne každých 0,5 ms přečíst zprávu, odemknout ji a v dalším cyklu potvrdit;
- jak dlouho si Anchory udrží společné hodiny podle zpráv od ostatních a na jakou dálku slyší;
- jestli čip umí vyslat, jen když nikdo nemluví, což potřebují ti noví;
- dva Anchory, které mluví naráz, každý svou zprávu: o kolik blíž musí jeden být, aby se přečetl;
  čekání na začátek zprávy se musí nastavit delší než dva rozběhy, jinak se zprávy ztrácejí (měření
  [výš](#víc-naráz), V-D);
- jak jeden nRF52833 zvládne obě rádia a kolik z jeho [440 KB](PROGRAM.cs.md#co-se-vejde) zabere
  jejich program;
- UWB přes přepážky a mezi lidmi, jak je tam přesné, kam mají být antény natočené, a párování mezi
  lidmi.

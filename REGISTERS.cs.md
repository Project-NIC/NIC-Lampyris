<div align="center">

# Registry

**Co se dá z každé věci přečíst a co se v ní dá nastavit.**

↑ [Lampyris](README.cs.md)

</div>

---

<!-- píše tools/registers.py -->

**Registr je očíslovaná krabička ve věci a v ní jedna hodnota.** Čte se a zapisuje [dvěma
způsoby](RADIO.cs.md#dvě-cesty-jak-věc-nastavit): na dálku přes UWB s [klíčem](RADIO.cs.md#zámek), nebo
kabelem přes USB, pokaždé [stejnou zprávou](RADIO.cs.md#jedna-zpráva-na-všechno). Co se dá nastavit,
je tady a nikde jinde; nová funkce je nový řádek.

**Každé pravidlo hry je registr** a druh hry je sada jejich hodnot, kterou má [server](arena/server/README.cs.md)
uloženou a zapíše ji do všech věcí naráz.

**Jedna tabulka pro všechny věci, s prázdnými místy.** Číslo znamená všude totéž. Co věc nemá, to
v ní zůstane prázdné, a když se na to někdo zeptá, odpoví bez dat. Program, který přečte jednu věc,
tak přečte všechny.

- **R** se dá jen číst, **W** jen zapsat, **RW** obojí; ● věc ho má.
- **První bajt čísla je skupina, druhý řádek.** V každé skupině je místo pro 255 řádků, takže i to,
  co přibude později, přijde ke svým.
- Hodnota z více bajtů jde od nejnižšího.
- **Co je jen v plánu,** má svoje číslo už teď, ale ještě nemá velikost.

## Co to je

| číslo | jméno | bajtů | | oblek | zbraně | výbušniny | odpalovač | vlajka | věž | co říká | z výroby |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0001 | kód | 4 | R | ● | ● | ● | ● | ● | ● | vlastní kód kusu, žádný jiný ho nemá | z výroby |
| 0x0002 | druh | 2 | R | ● | ● | ● | ● | ● | ● | co je to za výrobek: oblek, pistole, mina, vlajka, věž | z výroby |
| 0x0003 | číslo | 1 | RW | ● | ● | ● | ● | ● | ● | 1 až 97: [okénko ve světle a přihrádka přes UWB](RADIO.cs.md#cyklus), nejdřív lidi, za nimi zařízení; zbraň má číslo svého hráče, odpalovač číslo svojí nálože; 0 ještě žádné nemá | 0 |
| 0x0004 | ruka | 1 | R |  | ● |  |  |  |  | ve které ruce svého hráče zbraň je: 0 v žádné, 1 v levé, 2 v pravé | 0 |
| 0x0005 | systém | 1 | RW | ● | ● | ● | ● | ● | ● | 0 svítí zbraň, 1 svítí oblek | není rozhodnuto |
| 0x0006 | lidi | 1 | RW | ● | ● | ● | ● | ● | ● | kolik čísel patří lidem, [hranice](RADIO.cs.md#cyklus) k zařízením | 56 |
| 0x0007 | klíč | 16 | W | ● | ● | ● | ● | ● | ● | [klíč hry](RADIO.cs.md#zámek) | žádný |
| 0x0008 | pásma | 4 | RW | ● | ● |  |  |  |  | [čtyři pásma zápěstí](RADIO.cs.md#rádio-na-krátkou-vzdálenost), v MHz nad 2400; [venku](RADIO.cs.md#venku-bez-uwb) 28, 40, 52, 78 | 2, 26, 50, 78 |
| 0x0009 | kanál | 1 | RW | ● | ● | ● | ● | ● | ● | [kanál UWB](RADIO.cs.md#kanál): 5 nebo 9; [venku](RADIO.cs.md#venku-bez-uwb) pásmo na 2,4 GHz, 66, v MHz nad 2400 | 5 |
| 0x000A | pořadí | 2 | RW |  |  | ● |  |  |  | nálože: [kolikátá na řadě](RADIO.cs.md#cyklus) v sadě je a kolik jich celkem je | 1 z 1 |

## Napájení

| číslo | jméno | bajtů | | oblek | zbraně | výbušniny | odpalovač | vlajka | věž | co říká | z výroby |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0101 | články | 1 | R | ● | ● | ● | ● | ● | ● | jak jsou plné, v setinách | – |
| 0x0102 | samo se vypne | 1 | RW | ● | ● | ● | ● | ● | ● | po kolika hodinách [se vypne](POWER.cs.md#za-jak-dlouho-se-sama-vypne); 0 hned, 255 nikdy | výbušniny, odpalovač a vlajka 12, zbraně 255, oblek a věž není rozhodnuto |
| 0x0103 | vypne se bez čísla | 1 | RW |  |  | ● | ● | ● |  | po kolika minutách [se vypne](POWER.cs.md#za-jak-dlouho-se-sama-vypne), když ji strop nepřijal | 5 |
| 0x0104 | usne | 1 | RW |  | ● |  | ● |  |  | po kolika minutách [usne](POWER.cs.md#spánek-a-probuzení): zbraň bez zápěstí, odpalovač bez stisknutí | 5 |
| 0x0105 | proud hlavy | 1 | RW |  |  |  |  |  | ● | nad kolika desetinami ampéru podstavec [vypne hlavu](tower/README.cs.md#sběrací-kroužky), nejvýš 55; pojistka sama drží 6 A | 55 |

## Co ukazuje

| číslo | jméno | bajtů | | oblek | zbraně | výbušniny | odpalovač | vlajka | věž | co říká | z výroby |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0201 | bliknutí odjištěné | 1 | RW |  | ● | ● | ● |  | ● | kolik vteřin je mezi bliknutími [červené LED](explosives/README.cs.md#jak-se-odjistí), když je odjištěná; 0 nesvítí | 5 |
| 0x0202 | maják | 1 | RW |  |  |  |  |  | ● | kolik vteřin je mezi bliknutími [bílé LED](tower/README.cs.md#maják) na hlavě věže; 0 vypnuto | 0 |
| 0x0203 | motorek | – | RW | ● | ● | ● | ● | ● |  | kdy [vibruje](POWER.cs.md#motorek) | není rozhodnuto |
| 0x0204 | pípák | – | RW |  |  | ● | ● | ● |  | kdy [pípá](explosives/README.cs.md#pípák) | není rozhodnuto |
| 0x0205 | svit | 1 | RW |  |  |  |  | ● |  | jak silně [vlajka svítí](flag/README.cs.md), v setinách; 0 nesvítí | podle zkoušky |

## Střelba

| číslo | jméno | bajtů | | oblek | zbraně | výbušniny | odpalovač | vlajka | věž | co říká | z výroby |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0301 | odjištěná | 1 | R, ve věži RW |  | ● | ● | ● |  | ● | 0 nic nedělá, 1 je odjištěná, 2 vybuchla; věž se odjišťuje na dálku a střílí na každého, koho má [na mušce](tower/README.cs.md#kdy-střílí), ostatní se odjišťují rukou | 0 |
| 0x0302 | dávka | 1 | RW |  | ● |  |  |  |  | kolik ran má [dávka](guns/README.cs.md#přepínač) nejvýš, 0 dokud se drží spoušť; odstřelovací puška ji nemá | 0 |
| 0x0303 | rychlost dávky | 1 | RW |  | ● |  |  |  |  | kolik ran za vteřinu: 8, každá dva kódy, nebo 16, každá jeden kód | 8 |
| 0x0304 | čekání | 1 | RW |  |  |  |  |  | ● | kolik desetin vteřiny je mezi dvěma ranami | není rozhodnuto |
| 0x0305 | dosah | 1 | RW |  |  |  |  |  | ● | na kolik metrů střílí, nejvýš 14 | 14 |
| 0x0306 | závěr | 1 | RW |  | ● |  |  |  |  | odstřelovací puška: kolik desetin vteřiny se [závěr](guns/README.cs.md#závěr) drží vzadu | 5 |
| 0x0307 | světlo | 1 | RW | ● | ● | ● |  |  | ● | jak silně svítí, v setinách, pokud svítí | podle zkoušky |
| 0x0308 | bez zápěstí | 1 | RW |  | ● |  |  |  |  | kolik vteřin [střílí dál](RADIO.cs.md#rádio-na-krátkou-vzdálenost), když ho neslyší | není rozhodnuto |
| 0x0309 | kdo ji vezme | 4 | RW |  | ● |  |  |  |  | [čí ruka ji smí mít](RADIO.cs.md#párování-a-odemknutí), 4 bajty: koho pustí, sečteno, 1 hráče, 2 tým, 4 roli, 8 kohokoliv; pak který hráč, který tým a která role | kdokoliv |
| 0x030A | rány | 2 | R |  | ● |  |  |  | ● | kolikrát vystřelila od začátku hry | 0 |
| 0x030B | kódů na ránu | 1 | RW | ● | ● |  |  |  | ● | kolik ze [dvou kódů rány](PRINCIPLE.cs.md#kód-ve-světle) musí přijít, aby to byl zásah: 2 oba, 1 stačí jeden | 2 |

## Výbuch

| číslo | jméno | bajtů | | oblek | zbraně | výbušniny | odpalovač | vlajka | věž | co říká | z výroby |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0401 | zpoždění | 1 | RW |  |  | ● |  |  |  | po kolika desetinách vteřiny vybuchne: granát od puštění páky, nášlapná mina od chvíle, kdy [z ní noha sejde](explosives/pressure-mine/README.cs.md); 0 hned | mina 20, granát není rozhodnuto |
| 0x0402 | náklon | 1 | RW |  |  | ● |  |  |  | miny a nálož: o kolik stupňů [se smí naklonit](explosives/README.cs.md#když-s-ní-někdo-hne); 0 nehlídá | podle zkoušky |
| 0x0403 | klid | 1 | RW |  |  | ● |  |  |  | miny a nálož: kolik vteřin musí ležet v klidu, než začne hlídat | podle zkoušky |
| 0x0404 | kdo ji zajistí | 4 | RW |  |  | ● |  |  |  | miny a nálož: [čí ruka](explosives/README.cs.md#kdo-ji-zajistí), stejně jako u toho, kdo ji odjistí; když není daný hráč ani tým, platí ti od toho, kdo ji odjistil | kdo ji odjistil, a pyrotechnik |
| 0x0405 | cizí kolík | 1 | RW |  |  | ● |  |  |  | miny a nálož: 0 nic, 1 vybuchne | 1 |
| 0x0406 | kdo ji odjistí | 4 | RW |  |  | ● |  |  |  | [čí ruka](explosives/README.cs.md#jak-se-odjistí), 4 bajty: koho pustí, sečteno, 1 hráče, 2 tým, 4 roli, 8 kohokoliv; pak který hráč, který tým a která role | kdokoliv |
| 0x0407 | odjistil ji | 1 | R |  |  | ● |  |  |  | číslo hráče, v jehož ruce se odjistila | 0 |
| 0x0408 | odpálit | 4 | W |  |  | ● |  |  |  | nálož: ve kterém cyklu; všechny nálože jedné sady naráz | – |
| 0x0409 | stisknuto | 1 | R |  |  |  | ● |  |  | 1 odpalovací tlačítko je stisknuté: odpal nálože mojí sady | 0 |

## Hledání a otáčení

| číslo | jméno | bajtů | | oblek | zbraně | výbušniny | odpalovač | vlajka | věž | co říká | z výroby |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0501 | rychlost otáčení | 1 | RW |  |  |  |  |  | ● | jak rychle se otáčí a naklání, v setinách toho, co serva umí | podle zkoušky |
| 0x0502 | reakce | 1 | RW |  |  |  |  |  | ● | kolik desetin vteřiny uplyne od nalezení hráče, než se začne otáčet; 0 hned | podle zkoušky |
| 0x0503 | chytrost | 1 | RW |  |  |  |  |  | ● | [jak věž přemýšlí](tower/README.cs.md#jak-je-chytrá): 0 míří tam, kde hráč je, 1 tam, kde bude, 2 na něj i čeká za přepážkou | není rozhodnuto |
| 0x0504 | rozhlédnout se | 1 | RW |  |  |  |  |  | ● | zápis 1: udělá si [mapu přepážek](tower/README.cs.md#mapa-přepážek); čtení: 0 nemá ji, 1 právě ji dělá, 2 má ji | 0 po každém zapnutí |
| 0x0505 | hlídaný směr | 2 | RW |  |  |  |  |  | ● | střed toho, co hlídá, 0 až 359 stupňů od značky na podstavci | 0 |
| 0x0506 | hlídaná šířka | 2 | RW |  |  |  |  |  | ● | jak široko hlídá, ve stupních; 360 dokola | 360 |
| 0x0507 | porucha serva | 1 | RW |  |  |  |  |  | ● | [servo, které se zasekne](tower/README.cs.md#když-se-servo-zasekne), se vypne: 0 žádné, 1 otáčení, 2 náklon, 3 obě; věž to sama ohlásí a už není odjištěná; zápis 0 serva zase zapne | 0 |
| 0x0508 | servo jde ztuha | 1 | R |  |  |  |  |  | ● | servo, které [bere víc proudu nebo se otáčí pomaleji](tower/README.cs.md#když-se-servo-zasekne), než má, ale ještě běží: 0 žádné, 1 otáčení, 2 náklon, 3 obě; věž to sama ohlásí | 0 |
| 0x0509 | nula | 1 | RW |  |  |  |  |  | ● | zápis 1: kde [serva](tower/README.cs.md#serva) právě stojí, tam mají nulu a pamatují si ji | 0 |
| 0x050A | proud serva | 1 | RW |  |  |  |  |  | ● | nad kolika desetinami ampéru se [servo](tower/README.cs.md#když-se-servo-zasekne) vypne, nejvýš 22; rozběh serva se nepočítá | 22 |
| 0x050B | porucha hlavy | 1 | RW |  |  |  |  |  | ● | 1 [hlava byla kvůli proudu vypnutá](tower/README.cs.md#sběrací-kroužky) a zase běží; věž to sama ohlásí a už není odjištěná; zápis 0 to smaže | 0 |

## Hráč

| číslo | jméno | bajtů | | oblek | zbraně | výbušniny | odpalovač | vlajka | věž | co říká | z výroby |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0601 | role | 1 | RW | ● |  |  |  |  |  | 1 až 16; co znamená, ví jen [server](arena/server/README.cs.md) | 1 |
| 0x0602 | tým | 1 | RW | ● |  |  |  |  |  | který, 0 žádný | 0 |
| 0x0603 | zakázáno | 1 | RW | ● |  |  |  |  |  | sečteno: 1 zbraň v levé ruce, 2 v pravé, 4 levá ruka i se zápěstím, 8 pravá, 16 celý oblek | 0 |
| 0x0604 | v rukách | 8 | R | ● |  |  |  |  |  | kódy zbraní v levé a v pravé ruce, 0 žádná | 0 |

## Co cítí

| číslo | jméno | bajtů | | oblek | zbraně | výbušniny | odpalovač | vlajka | věž | co říká | z výroby |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0701 | světlo v okolí | 2 | R | ● |  | ● |  | ● | ● | měří LTR-329ALS-01; oblek ho řekne svým zbraním | – |
| 0x0702 | teplota | 1 | R | ● | ● | ● |  |  | ● | ve stupních, kde je osazený [teploměr](PRINCIPLE.cs.md#teploměr) | – |
| 0x0703 | pohnuto | 1 | R |  |  | ● |  | ● |  | 1 někdo s ní pohnul | 0 |
| 0x0704 | poloha z GPS | 12 | R | ● |  |  |  |  |  | [venku](suit/helmet/README.cs.md#gps-na-hraní-venku): zeměpisná šířka a délka, každá 4 bajty, v desetimiliontinách stupně; výška, 2, v desetinách metru; o kolik může být vedle, 1, v desetinách metru; poslední bajt cyklu | bez dat |

## Hra

| číslo | jméno | bajtů | | oblek | zbraně | výbušniny | odpalovač | vlajka | věž | co říká | z výroby |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0801 | hra | 5 | RW | ● | ● | ● | ● | ● | ● | 1 začíná, 0 končí; pak číslo cyklu, od kterého to platí | 0 |
| 0x0802 | zásah | 4 | R | ● | ● |  |  |  | ● | kdo svítil, nebo koho trefili, když svítí oblek; které části těla, každá jeden bit; část, která dostala nejvíc, 3 bity, a jak silné bylo světlo, 5 bitů; poslední bajt cyklu | – |
| 0x0803 | zásahy všech | 4 až 32 | W | ● | ● |  |  |  | ● | [seznam](RADIO.cs.md#co-říkají-anchory), který říká strop: kdo, koho, které části, poslední bajt cyklu, každý zásah čtyři bajty | – |
| 0x0804 | cyklus | 29 | W | ● | ● | ● | ● | ● | ● | [čím začíná každý cyklus](RADIO.cs.md#co-říkají-anchory) | – |

## Vlajka

| číslo | jméno | bajtů | | oblek | zbraně | výbušniny | odpalovač | vlajka | věž | co říká | z výroby |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0x0901 | nese ji | 1 | R |  |  |  |  | ● |  | číslo hráče, jehož zápěstí je nejblíž, 0 nikdo | 0 |
| 0x0902 | doma | 1 | R |  |  |  |  | ● |  | 1 stojí ve svém stojanu | – |
| 0x0903 | čí je | 1 | RW |  |  |  |  | ● |  | čí je vlajka, číslo týmu | 0 |

<div align="center">

# Program

**Jak se program dostane do každé jednotky, ten první i každý další.**

↑ [Lampyris](README.cs.md)

</div>

---

Zatím žádný napsaný není. Každé rádio dostane [klíč](RADIO.cs.md#zámek) arény spolu se svým
programem; ve veřejném programu klíč není.

**Zbraně mají jeden program, výbušniny s odpalovačem a vlajka druhý.** Která zbraň nebo která
výbušnina to je, je nastavení, které se zapíše spolu s klíčem.

| jednotka | magnetický konektor | další program přijde |
|---|---|---|
| hlavní jednotka | ano | z počítače |
| zbraň, výbušnina, odpalovač, vlajka | ano | z počítače |
| sedm částí těla | ne, jen svou linku | po ní z hlavní jednotky |
| modul UWB hlavy, rádio ruky | ne | z procesoru jejich části přes UART |
| procesor v hlavě zbraně, která čte, když svítí oblek | ne | z procesoru zbraně přes I2C |
| [věž](tower/README.cs.md), její podstavec | ano | z počítače |
| věž, procesor v její hlavě | ne | z podstavce přes sběrací kroužky |
| věž, ISP3080-UX v její hlavě | ne | z procesoru hlavy přes UART |
| Anchor, jeho ESP32 | ne, má vlastní USB | přes Ethernet |
| deska UWB v Anchoru | ne | z jeho ESP32 přes TX a RX |

Hlavní jednotka program pro jednotky na svých kabelech jen předává dál, neukládá si ho, a podstavec
věže dělá to samé pro její hlavu. Trvá to asi 10 až 20 vteřin na jednotku. Tohle předávání se ještě
musí napsat.

## Co se vejde

| procesor | kde | flash | kolik může mít program | kopií |
|---|---|---|---|---|
| nRF52833 | zbraň, výbušnina, odpalovač, vlajka, deska UWB v hlavě a v Anchoru, modul UWB věže | 512 KB | asi 440 KB | jedna |
| nRF52840 | rádio ruky | 1 MB | asi 470 KB | dvě |
| STM32H563VGT6 | hlavní jednotka | 1 MB | asi 440 KB | dvě |
| STM32H523RET6, STM32H523CCU6 | sedm částí těla; hlava zbraně, která čte | 512 a 256 KB | asi 200 a 90 KB | dvě |
| STM32H743VIT6 | podstavec a hlava věže | 2 MB | asi 890 KB | dvě |

Zavaděč a nastavení už jsou odečtené (spočítáno). Náš program, který dělá hodně podobnou práci,
jednotka, co se nosí na sobě, s jedním rádiem, má po sestavení 291 až 331 KB. Jeden se
tedy vejde a ještě kus zbyde, dva se do nRF52833 nevejdou.

- **Kde jsou dvě kopie,** zapíše jednotka nový program vedle starého, vyzkouší ho, a když nefunguje,
  vrátí se sama ke starému
  ([MCUboot](https://github.com/mcu-tools/mcuboot/blob/main/docs/design.md)).
- **Kde je jedna,** zapíše se nový přes starý. Když se to přeruší, zavaděč zůstane, čeká, a kdo
  program posílal, pošle ho znovu; vytažený kabel nic nepokazí.
- **Vešlo by se i Bluetooth,** ale [není potřeba](WHY.cs.md#rádio).
- **Kdyby hlavní jednotce někdy došlo místo,** STM32H563VIT6 má dvojnásobnou flash na stejných
  vývodech.

## První program

Všechny procesory přijdou prázdné. První program se nahraje jednou, než se krabička zavře, přes malý
konektor, který je na každé desce stejný, i na hlavní jednotce a na věži: GH od JST s osmi kontakty,
který má zámek, a osm vodičů podle tabulky. Hlava věže a
hlava a ruce obleku ho mají dvakrát, pro každý ze svých procesorů jeden.

| kontakt | vodič | vývod E73 | vývod ISP3080-UX | STM32: hlavní jednotka, části těla, hlava zbraně, která čte, podstavec a hlava věže |
|---|---|---|---|---|
| 1 | reset | 26 | 66 | NRST |
| 2, 5 | dva odpory | z každého 10 kΩ na zem | to samé | to samé |
| 3 | napájení, 3,3 V | 19 a 23 | 60 | VDD |
| 4 | SWCLK | 39 | 64 | PA14 |
| 6 | SWO | 36 | 94 | PB3 |
| 7 | zem | 21 | 63 | VSS |
| 8 | SWDIO | 37 | 62 | PA13 |

- **Kdo ho nahraje:** náš vlastní programátor, který ještě není postavený; umí to i Raspberry Pi
  Pico s programem [Debugprobe](https://github.com/raspberrypi/debugprobe), nebo výrobce desek po
  osazení ([JLCPCB](https://jlcpcb.com/help/article/pcba-programming-service), asi 8 $ a 8 $ za
  hodinu).
- **Hlavní jednotka dřív než části těla a podstavec věže dřív než její hlava:** bez svého programu
  jim nezapne [pojistky](suit/main-unit/README.cs.md#pojistky) a nemají napájení.
- **Deska mezitím jede z vlastních článků nebo z kabelu.** Podle jejích dvou 10 kΩ programátor
  pozná, že ji nikdy nemá napájet, protože napětí na výstupu TPS7A2033 bez napětí na vstupu ho může
  poškodit ([SBVS338H](https://www.ti.com/lit/ds/symlink/tps7a20.pdf), 6.3.7). Jsou dva, aby se
  poznal špatný kontakt: programátor přečte oba a musí souhlasit.
- **Ve všem, co má magnetický konektor, kromě hlavní jednotky a věže,** je první program [bootloader
  od Adafruitu](https://github.com/adafruit/Adafruit_nRF52_Bootloader) pro nRF52833: deska se s ním
  na USB ukáže jako disk a program vezme jako soubor. **O každý další program si řekne počítač po
  kabelu,** takže zavřená věc zůstane zavřená: program v ní dostane povel a spustí bootloader. Kdyby
  byl program tak rozbitý, že neposlechne, musí se věc otevřít, protože uvnitř udělají to samé dva
  rychlé resety.
- **V hlavní jednotce, na částech těla, v jejich rádiích, na deskách UWB, v hlavě zbraně, která čte,
  a ve všech třech procesorech věže** je to MCUboot.

**ESP32 v Anchoru** nic z toho nepotřebuje: první program vezme přes vlastní USB, s [vytaženým
kabelem Ethernetu](arena/anchor/README.cs.md).

**Kdyby SWD někdy selhalo,** mají hlavní jednotka a podstavec věže z výroby i bootloader od ST: na
USB na PA11 a PA12, spustí se, když má BOOT0 při zapnutí vysokou úroveň
([AN2606](https://www.st.com/resource/en/application_note/an2606-stm32-microcontroller-system-memory-boot-mode-stmicroelectronics.pdf)
Rev 71, 60). Když čeká, nesmí na procesor mluvit nic než USB, protože poslouchá i na jiných vývodech
a zůstane u prvního, kdo ho zavolá:

- **Hlavní jednotka** má při tom odpojené linky obleku, protože linky hlavy, levé ruky, pravé nohy a
  zad jsou na takových vývodech.
- **V podstavci věže** radary a servo jen odpovídají; jestli poslouchá i na PC6 a PC7, kam vedou
  kroužky, se musí dočíst tamtéž, 60 je oddíl o hlavní jednotce.

## Věž

**Jeden kabel do podstavce obslouží všechny tři procesory.** Každý program říká, pro který z nich
je: podstavec si nechá svůj a ostatní pošle nahoru přes sběrací kroužky, hlava si nechá svůj a
poslední předá modulu UWB.

- **Věž mezitím běží dál.** STM32H743 má flash ve dvou nezávislých bankách (DS12110 Rev 7, 3.3.1):
  do jedné zapisuje a z druhé běží. Pak naběhne znovu a jako po každém zapnutí není odjištěná.
- **I nejdelší program, 890 KB, projde kroužky asi za 18 s** při 500 kbit/s, pomalejší rychlosti
  jejich RS-485 (spočítáno).
- **Na radary se nesahá:** IWRL6432WMOD přijde s programem od TI, do IWR6843ISK se program od TI
  nahraje [jednou, než se zabuduje](tower/README.cs.md#jak-je-připojený-radar-hlavy).

<div align="center">

<img src="pictures/NIC-Lampyris.jpg" width="450" alt="Lampyris"/>

★ N.I.C. ★

# NIC-Lampyris

[English](README.md) · **Čeština** · [Русский](README.ru.md)

**Free projekt: laser game do haly i ven.** Zatím je to jen na papíře. Berte si z toho, co se vám
hodí.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.1 — concept](https://img.shields.io/badge/version-0.1%20concept-blue.svg)

</div>

> ⚠️ **Koncept 0.1, první verze na papíře.** Nic není postavené, změřené ani naprogramované a
> všechna čísla jsou první odhad, od kterého se dá začít. Určitě jsou v ní chyby, něco je
> nedodělané a něco ještě [otevřené](#co-je-otevřené). **Prosíme o pomoc:** napište nám, co je
> špatně, co by nefungovalo a co byste udělali jinak, nebo odpovězte na některou z
> [otázek](#pomozte-nám).

## Co to je

Hráči mají oblek a zbraň jako v dnešní laser game. Navíc hra ví, kam kdo dostal zásah a kde
zrovna je.

- Zásah přenáší infračervené světlo. Na obleku je až 162 čidel, takže se rozezná hlava, hruď, záda,
  každá ruka i noha.
- Polohu a společný čas dává rádio UWB z krabiček na stropě, říkáme jim Anchory. Vychází to asi na
  10 cm, v mačkanici na půl metru.
- [Venku](arena/README.cs.md#venku) visí stejné Anchory na stromech, každý s baterkou, a polohu dává
  GPS na helmě, pod volným nebem asi na metr.
- Pravidla má server. Zbraň ani oblek nic nerozhodují, jen hlásí, co se stalo. Jiná hra je jen
  jiné nastavení.
- Ještě není rozhodnuté, jestli bude svítit zbraň a oblek ji uvidí, nebo naopak. Nakreslené je
  obojí.

Nejdřív jsme hru navrhli a teprve potom hledali, [kdo dělá něco
podobného](OTHERS.cs.md#kdo-dal-dohromady-něco-podobného), ne obráceně. Celé to nemá nikdo,
jednotlivé kousky ano.

## Pomozte nám

<!-- the questions: tools/questions.py -->

**Napište na
[n.i.c.laboratories@gmail.com](mailto:n.i.c.laboratories@gmail.com?subject=NIC-Lampyris%3A%20Odpov%C4%9Bdi),**
nebo vyplňte
[jeden formulář na GitHubu](https://github.com/Project-NIC/NIC-Lampyris/issues/new?template=questions.cs.md),
kde už jsou všechny otázky vypsané. Stačí číslo otázky a pár slov, a klidně jen u těch, které vás
zajímají. Na všechno jeden mail nebo jeden formulář. Návrh kvůli tomu nikdo číst nemusí.

**Hrajete?**

1. Bavilo by vás hrát tak, že hra pozná, kdo vás trefil a aspoň zhruba kam, třeba do ruky, do nohy
   nebo do hlavy?
2. Chtěli byste oblek, který si poskládáte sami, od vesty až po celé tělo, a zbytek se jen nastaví?
3. Z jaké dálky opravdu střílíte? Počítáme s 1 až 20 metry.
4. Má každá zbraň trefovat jinak, nebo je jedna jako druhá?
5. Co má zásah udělat: vyřadit na pár vteřin, ubrat život, nebo vyřadit do konce?
6. Které zbraně a výbušniny byste opravdu používali? Ty se postaví nejdřív.
7. Jaké hry hrajete: každý proti každému, týmy, vlajky, bomby, nebo něco jiného?
8. Hrajete se zbraní v každé ruce, a jak často?
9. Co chcete cítit nebo slyšet při výstřelu a při zásahu? Zatím vibruje zbraň i oblek a pípají jen
   výbušniny.
10. Co vám na dnešním obleku a zbrani vadí nejvíc: váha, teplo, kabely, velikost?
11. Jak dlouho trvá jedna hra a kolik jich je za den?

**Máte arénu?**

12. Jak velká je hala, jak vysoký má strop a z čeho jsou přepážky?
13. Kolik lidí hraje najednou nejvíc? Naše hra jich unese 56.
14. Čím se u vás svítí, zářivkami, ultrafialovým světlem, a bývá tam kouř nebo stroboskop?
15. Máte v hale Wi-Fi na 2,4 GHz a dá se přepnout na 5 GHz?
16. Dají se u vás natáhnout kabely po stropě a kde by stál malý server?
17. Půjčujete helmy a jak věci mezi dvěma hráči čistíte?
18. Kdy nabíjíte a kolik je na to času?
19. Co se rozbíjí nejčastěji? Přesně tomu se chceme vyhnout.
20. Co umí váš dnešní systém a má se s ním náš spojit, třeba body, obrazovky, rezervace, vstup?
21. Kolik stála vaše sada a kolik stojí opravy za rok?

**Stavíte elektroniku?**

22. Jak dobře drží UWB Anchory společný čas jen rádiem, s DW3000 nebo QM33110 a s lidmi mezi nimi?
23. Umí DW3000 nejdřív poslouchat a vyslat, jen když nikdo jiný nemluví? Zkoušeli jste to?
24. Provozovali jste BQ40Z50 s články LiFePO4 a dostali jste do něj jejich tabulku od TI bez
    programu a adaptéru TI?
25. Která černá nebo maskáčová barva na čiré plexi pustí 940 nm a plexi po ní nepopraská?
26. Svítili jste do matné desky z hran? Jak rovnoměrně svítilo plexi silné 5 mm a široké 12 cm?
27. Četli jste TSDP34156 nebo podobné čidlo na 9 600 Bd? Jak moc mu poskakují hrany?
28. Víte o obchodě s plastovými čočkami, průměr 40 mm s ohniskem 120 a 20 mm s ohniskem 70?
29. Našli jste na těchhle stránkách chybu? Na které stránce a co by tam mělo být?

<!-- the questions end -->

## Z čeho se skládá

| část | co to je |
|---|---|
| **[Oblek](suit/README.cs.md)** | hlavní jednotka na zádech, baterky na opasku a sedm částí těla, každá se svou deskou; 44 plátů, 162 čidel |
| **[Zbraně](guns/README.cs.md)** | pistole, upilovaná brokovnice, útočná puška a odstřelovací puška se závěrem; všechny mají stejnou desku |
| **[Výbušniny](explosives/README.cs.md)** | granát, nášlapná mina, mina s lankem a nálož s ručním odpalovačem; i výbuch je světlo a přepážka ho zastaví |
| **[Vlajka](flag/README.cs.md)** | svítí barvou svého týmu, ví, kdo ji nese a jestli je doma |
| **[Věž](tower/README.cs.md)** | hledá hráče radarem, otáčí se a střílí; kroužek kolem ní je na to, aby se dala sestřelit |
| **[Aréna](arena/README.cs.md)** | 5 až 128 Anchorů na stropě, jejich switch a malý server; venku bez kabelů |

**Kolik stojí součástky** bez desek, krabiček a světla: celý oblek asi 3 860 Kč, zbraň 870, granát
nebo mina 1 450, vlajka 890, věž 13 000 ([víc](PARTS.cs.md#kolik-to-stojí)).

## Co z toho postavit

Na stránkách je všechno, co systém umí. Stavět se to celé nemusí. Nejmenší oblek je hruď, záda a
jedna ruka, zbytek se dá přidat kdykoli: helma, druhá ruka, nohy, granáty, miny, vlajky i věž.

**Není to stavebnice.** Desky se teprve musí nakreslit a osadit, krabičky vyrobit a programy napsat.

| co se postaví | co má hráč na sobě | co hra pozná |
|---|---|---|
| jako dnešní laser game | hruď a záda | že ho trefili, zepředu nebo zezadu |
| s hlavou | k tomu helmu | i hlavu |
| s rukama nebo nohama | k tomu ruce, nohy, nebo obojí | kterou ruku, kterou nohu |
| všechno | [sedm částí těla, 162 čidel](suit/README.cs.md#zbroj) | každou část |

- **Část těla je jeden konektor v [hlavní jednotce](suit/main-unit/README.cs.md).** Co se nezapojí,
  to prostě není a zbytek hraje dál.
- **Stejně je to se vším ostatním:** které zbraně, jestli budou granáty, miny, vlajky a věž a kolik
  Anchorů visí na stropě.
- **Každý oblek potřebuje čtyři věci:** hlavní jednotku, [opasek](suit/belt/README.cs.md) s
  baterkami, desku s UWB, která je v [helmě](suit/helmet/README.cs.md) nebo na rameni, a desku aspoň
  jedné [ruky](suit/arm/README.cs.md), protože zbraň patří k ruce.

## Jak to funguje

![Co s čím mluví](blocks.cs.svg)

1. **Strop dává čas.** Anchory šestnáctkrát za vteřinu řeknou rádiem UWB, který cyklus právě začal.
   Všichni podle toho drží čas na zlomek mikrosekundy a ze stejného rádia server pozná, kde kdo je,
   [asi na 10 cm, v mačkanici na půl metru](RADIO.cs.md#jak-přesná-je-poloha).
2. **Ve světle má každý svoje okénko.** Šestnáctina vteřiny je rozdělená na 85 okének, jedno pro
   každého hráče a každou minu. Kdo svítil, tedy řekne čas, ne světlo, a dva hráči si rány nikdy
   nezkazí.
3. **Zásah jde na server** přes zápěstí, oblek a helmu, asi za desetinu vteřiny. Zbraň sama strop
   jen poslouchá.
4. **Rozhodne hra:** zakáže zbraň, ruku, nebo celý oblek, spočítá body a řekne to všem naráz.

Zbytek je v [principu](PRINCIPLE.cs.md).

## Kde co najdete

Stránky jsou česky, anglicky i rusky.

| stránka | co na ní je |
|---|---|
| [PRINCIPLE.md](PRINCIPLE.cs.md) | pravidlo návrhu, kód ve světle a všechno, z čeho se to skládá, i s obrázky |
| [RADIO.md](RADIO.cs.md) | kdo kdy mluví, jedna zpráva na všechno, zámek, jak přesná je poloha |
| [REGISTERS.md](REGISTERS.cs.md) | všechno, co se dá ve věci nastavit a co se z ní dá přečíst |
| [POWER.md](POWER.cs.md) | baterky, jejich hlídač a nabíjení, všude stejné |
| [PROGRAM.md](PROGRAM.cs.md) | jak se do každé jednotky dostane program |
| [PARTS.md](PARTS.cs.md) | vybrané součástky, jejich datasheety a ceny |
| [WHY.md](WHY.cs.md) | co jsme zahodili a proč |
| [OTHERS.md](OTHERS.cs.md) | kdo postavil něco podobného a jak to dělá 35 jiných |
| [IDEAS.md](IDEAS.cs.md) | co by se ještě dalo s tím, co už uvnitř je |
| [CONTRIBUTING.md](CONTRIBUTING.cs.md) | jak se sem dostane změna a co pomůže nejvíc |
| [calc](calc), [tools](tools) | skripty, které počítají čísla a kreslí obrázky |

## Co je otevřené

- **Kdo bude svítit,** zbraň, nebo oblek. Zprávy a programy se dokončí až potom.
- **Samo světlo:** který pásek, [které čočky](guns/README.cs.md#které-čočky), která barva a jak
  silně musí všechno svítit ve skutečné hale.
- **[Rádio](RADIO.cs.md#vlastní-program)** se čtyřmi Anchory a dvěma tagy se vyzkouší jako první,
  pak [napájení](POWER.cs.md#co-vyzkoušet).
- **Hlídač baterek:** jeho nastavení a tabulka pro LiFePO4.
- **[Věž](tower/README.cs.md)** ještě nemá rozměry a její součástky vyšly dráž, než jsme chtěli.
- **Krabičky a mechanika** nejsou nakreslené vůbec.

Software pod licencí MIT, viz [LICENSE](LICENSE); návrh hardwaru, stránky a obrázky pod CERN-OHL-P
v2, viz [LICENSE-HW](LICENSE-HW).

## Poděkování

AI asistentovi Claude (Anthropic) za velkou pomoc s tímto projektem.

Vive la résistance ! ✊

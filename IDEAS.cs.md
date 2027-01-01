<div align="center">

# Co by se dalo

**Příklady, co by hra uměla s tím, co už uvnitř je. Nic z toho není rozhodnuté.**

↑ [Lampyris](README.cs.md)

</div>

---

Všechno je to jen program, žádná součástka navíc, a vzniknou z toho další [druhy
her](arena/server/README.cs.md). Zbraň ví, [čí ruka ji drží](RADIO.cs.md#párování-a-odemknutí),
server ví, [kde kdo je](RADIO.cs.md#jak-přesná-je-poloha), asi na 10 až 30 cm, a příkaz [přes
UWB](RADIO.cs.md#dvě-cesty-jak-věc-nastavit) dojde i uprostřed hry.

## Čí je zbraň

- **V cizí ruce vibruje** a nestřílí. Kdo si ji smí vzít, hráč, tým nebo role, už je
  [registr](REGISTERS.cs.md#střelba).
- **Ukořistěná zbraň.** Zvednutá ze země poslouchá novou ruku po pár vteřinách, nebo až když její
  hráč vypadne.
- **Zamknutá a odemknutá z počítače,** jedna nebo všechny, kdykoli.

## Jak střílí

- **Jen určitý počet ran** a nové jen na vlastní základně.
- **Handicap:** lepší hráč má míň ran nebo pomalejší tempo, dítě víc.
- **Tichá místa:** nestřílí tam, kde se hráči převlékají, ani mimo arénu.
- **Stop pro všechny naráz,** když se někomu něco stane.

## Hráč

- **Zpátky do hry** jen na vlastní základně, nebo když u něj chvíli postojí kamarád.
- **Zápěstí, které zavibruje,** když se blíží protihráč.
- **Kapitán:** když vypadne, jeho tým prohrál.

## Aréna

- **Místo patří týmu,** který na něm zůstane.
- **Obrazovka,** která ukazuje, kde kdo je a kdo koho trefil, a potom přehraje hru znovu.
- **Zbraň, kterou někdo nechal ležet,** řekne, kde je, a bliká, dokud ji někdo nenajde.

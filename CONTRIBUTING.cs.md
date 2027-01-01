<div align="center">

# Jak přispět

**Jak se do NIC-Lampyris dostane změna.**

↑ [NIC-Lampyris](README.cs.md)

</div>

---

NIC-Lampyris je koncept a jeho stránky jsou ten návrh. V tomhle repozitáři je zveřejněný návrh;
práce pokračuje v soukromém repozitáři a sem přichází po celých krocích. Změna je vítaná i tak:
stačí otevřít issue nebo diskuzi s tím, na co se přišlo, nebo pull request proti `main`. Přečte se,
vezme se do práce a vyjde s dalším krokem, v jehož commitu je uvedené, od koho je.

## Co pomůže nejvíc

- **Odpovědi ze zkušenosti:** [otázky](README.cs.md#pomozte-nám) na hlavní stránce, pro toho, kdo
  hraje, kdo se stará o arénu a kdo věci staví.
- **Chyby:** číslo, které nesedí, součástka, která nedělá, co stránka říká, dvě stránky, z nichž
  každá říká něco jiného.
- **Co tady nikdo nezkusil:** Anchory UWB, které drží společné hodiny rádiem, černá barva, která
  pustí infračervené světlo, jak svítí matná deska z hran. Co je otevřené, je v
  [README](README.cs.md#co-je-otevřené).

## Stránky

- **Každý údaj patří jedné stránce.** Změna jde na stránku, které patří; jiná stránka ho může
  zopakovat, nikdy mu nesmí odporovat.
- **Stránka říká jen návrh:** co je, ne co bylo nebo co jiného se zvažovalo. Co se zahodilo a proč,
  jde do [`WHY.md`](WHY.cs.md); co ještě není rozhodnuté, do README, [*Co je
  otevřené*](README.cs.md#co-je-otevřené).
- **Každý údaj má svůj zdroj:** list s revizí, normu, článek, měření, skript v `calc/`; a číslo je
  uvedené tak, jak ho dává zdroj.
- **Forma:** mezera mezi tisíci a před jednotkou, v angličtině desetinná tečka (3.2 V, 12 000 mAh),
  v češtině a v ruštině čárka (3,2 V); řádky nejvýš 100 znaků mimo tabulky a odkazy.
- **Ceny jsou hrubé,** jen pro představu, co věc stojí: cena součástky je u součástky, i s tím,
  odkud je, a kolik stojí celá jednotka, je v README, jakmile se to ví; cena, která rozhodla o
  výběru, zůstává ve `WHY.md`. Žádné stavy skladu: mění se rychleji než stránky.
- **Jazyky jdou spolu:** změna v `README.md` se udělá i v `README.cs.md` a `README.ru.md`, na
  stejném místě; každá další stránka `X.md` má vedle sebe českou `X.cs.md` a ruskou `X.ru.md` se
  stejnými nadpisy ve stejném pořadí. Kdo některý z nich neumí, řekne to a doplní se.
- **Odkazy platí:** relativní odkazy a `#anchors` musí dál fungovat; přesunutý oddíl si bere svoje
  odkazy s sebou.
- **Co kreslí nebo vypisuje skript, mění se ve skriptu:** obrázky v `tools/blocks.py`,
  `tools/tower.py`, `tools/circuits.py`, `tools/plan.py`, `tools/light.py` a ty v `tools/armour/`,
  seznamy součástek v `tools/parts.py`, registry v `tools/registers.py`, otázky v
  `tools/questions.py`, české a ruské obrázky v `tools/czech.py`; česká slova seznamů a to, kam
  vedou odkazy obojích stránek, jsou v `tools/cesky.py`, ruská slova v `tools/russky.py`. Každý má
  `--check`, který řekne, jestli s ním stránka ještě souhlasí; jen ty v `tools/armour/` ho nemají.

## Kód

Firmware zatím není žádný. Skripty v `calc/` počítají čísla na stránkách, ty v `tools/` kreslí
obrázky a píšou seznamy; chtějí Python 3, většina z `calc/` i NumPy. Na hardwaru neběželo nic.

## Licence

Kdo přispěje, souhlasí s tím, že jeho příspěvek má stejnou licenci jako repozitář: software licenci
MIT ([`LICENSE`](LICENSE)); návrh hardwaru, stránky a obrázky CERN-OHL-P v2
([`LICENSE-HW`](LICENSE-HW)).

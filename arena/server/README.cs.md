<div align="center">

# Server

**Hledá polohy a předává zprávy dál.**

↑ [Aréna](../README.cs.md) · [Lampyris](../../README.cs.md)

</div>

---

![Server v blocích](blocks.cs.svg)

| součástka | kusů | na co |
|---|---|---|
| Raspberry Pi 5, 8 GB | 1 | běží na něm spojovací program |
| karta microSD | 1 | jeho systém |
| zdroj 5 V, 5 A, USB-C | 1 | napájí ho; port switche pro něj napájení nedává |

Vede k němu jeden kabel od [switche](../README.cs.md#switch). Wi-Fi a Bluetooth na Pi zůstávají
vypnuté. Běží na něm Linux a náš spojovací program, dostává a dává čistá data a dělá to, co žádné
zařízení samo nezvládne:

- **hledá polohy** z časů, které mu dají Anchory, každou z nejbližších, které tag slyšely;
- **předává příkazy,** i ty od [odpalovače](../../explosives/transmitter/README.cs.md), každý
  nejbližšímu Anchoru, který je na řadě, a [seznam zásahů](../../RADIO.cs.md#co-říkají-anchory)
  všem;
- **bere do hry každého, kdo se [přihlásí](../../RADIO.cs.md#přihlášení):** koho zná, toho sám, koho
  nezná, toho ukáže a někdo ho přidá ručně;
- **dá každé hře vlastní [klíč](../../RADIO.cs.md#zámek);**
- **vede seznam zařízení:** které číslo je co a komu patří, hráči, týmu, nebo nikomu, a která nálož
  je jedna sada s kterým odpalovačem, protože výbušnina říká [jen svoje
  číslo](../../explosives/README.cs.md#jak-se-odjistí);
- **má uložené druhy her,** každý je [sada hodnot registrů](../../REGISTERS.cs.md), a ten vybraný
  zapíše do všech věcí naráz;
- **ví, která [pásma](../anchor/README.cs.md#hlídá-pásmo) jsou čistá,** a řekne, kdy je změnit;
- **řekne, když zmlkne helma nebo věž,** protože ty dvě [mluví
  pořád](../../RADIO.cs.md#kdo-co-říká);
- **nosí registry** mezi zařízeními a aplikací.

**Aplikace** je hra: čísla hráčů, týmy, životy a skóre. Běží na stejném počítači nebo na jiném,
který je na switchi, a součástí Lampyris není. Se serverem mluví přes
[MQTT](https://mqtt.org), který umí skoro každý programovací jazyk.

| hra | co používá |
|---|---|
| každý proti každému, týmy | zásahy a co je zakázané |
| poslední přeživší | koho trefili, zůstane vypnutý |
| boj o vlajku | [vlajky](../../flag/README.cs.md): kdo je nese, jestli jsou doma |
| držení místa | vlajka, která stojí a patří týmu, který je u ní |
| položení a zneškodnění bomby | nálož, její kolík, role pyrotechnika |
| dobývání pevnosti | [věž](../../tower/README.cs.md) s kroužkem na sestřelení, miny |

**Raspberry Pi stačí.** Za vteřinu přijde nejvýš asi 1 600 zpráv a 530, když se nic neděje. Od
šestnácti Anchorů, které je slyší všechny, je to asi 11 Mb/s, od 128 asi 86
([`calc/cycle.py`](../../calc/cycle.py)); poloha se hledá nejvýš z nejbližších šestnácti. Polohy z
jednoho cyklu, nejvýš 109, zaberou jednomu jádru běžného počítače 1 ms z 62,5
([`calc/radio.py`](../../calc/radio.py)); na samotném Pi to vyzkoušené není. Ani jeden z obou
programů není napsaný.

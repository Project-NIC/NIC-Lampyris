# The armour, drawn

Draws the suit's armour on a human figure, places the sensors on it and counts how much of the
figure the pieces cover. The pictures are for looking at a layout; nothing here decides the shape
of a piece. The labels are in English; the scripts hold them in Czech and take them through
[`words.py`](words.py), with `--cs` they stay so, with `--ru` they are Russian, from
[`words_ru.py`](words_ru.py). `pictures.sh <folder> cs`, or `ru`, does the same for the pieces, the
cables and the sensors.

```sh
npm install                       # three.js, once
node shoot.js out.png 2 '<json>'  # a picture; 2 is its scale
python3 electronics.py a.svg b.svg c.svg  # the links, the inside of an arm, the head that reads
python3 clock.py d.svg             # the clock of the suit and the frame of the light
python3 plate.py e.svg             # a panel lit from its edges
python3 plates.py f.svg            # a limb of three plates round, open and closed
python3 attach.py g.svg            # how a plate is held on the overall
python3 strip.py h.svg             # a strip of the trunk on hook and loop
python3 slots.py i.svg             # a cycle of the light, suits fast and devices slowly
python3 turned.py c.svg            # the nine sensors of a limb, in line and turned
```

It needs Node with Playwright and its Chromium. `data/body.json` is MakeHuman's body, made by
`body.py`; MakeHuman shares its body, shapes and skeleton under CC0.

## What the json says

`figures` is a list, a figure each: `x` where it stands, `turn` in degrees, `variant` and what
follows from it. `title` and `sub` head the picture, `count` prints what the pieces cover.

| `variant` | the armour |
|---|---|
| none | eleven plates between the joints, the joints free |
| 2 | as a knight's: pieces over the joints too, the trunk in bands |
| 3 | plain pieces, a light helmet |
| 4 | with bands hung from the helmet, wide shoulder plates and plates round the waist |
| 5 | every piece of a limb as a front and a back half |
| 6 | large pieces, a limb's piece with a gap on its inner side; `extras` adds `neck`, `hand`, `hip`, `instep` |
| 7 | the eighteen pieces with panels and edges (`look.js`, `style.js`); `calm` leaves out the lines of colour and the grooves, `gloves` and `belt` add those, `links` the boards and the cables, `parted` parts the trunk into plates with the overall between and draws the seams of the limbs |

- **`sensors`** places them: `each` on every part of the body, or `perPiece` with a count for
  every piece; `rim` is how far from a rim they stay, `size` how large they are drawn; `plates`
  keeps them off the caps and the collar and spreads them evenly, `sensorLabels` says how many.
- **`wiring`** draws the boards and the cables of one board on every part of the body.
- **`count`** prints `COVER`: of what a gun sees of the figure from 36 sides, the share that is a
  piece.

The picture of the eighteen pieces, [`suit/armour/pieces.png`](../../suit/armour/pieces.png), and
that of the cables, [`suit/armour/cables.png`](../../suit/armour/cables.png), and that of the
sensors, [`suit/armour/sensors.png`](../../suit/armour/sensors.png):

```sh
sh pictures.sh ../../suit/armour
```

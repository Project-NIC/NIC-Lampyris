<div align="center">

# Contributing

**How a change comes into NIC-Lampyris.**

↑ [NIC-Lampyris](README.md)

</div>

---

NIC-Lampyris is a concept, and its pages are the design. This repository holds the published design;
the work goes on in a private repository and comes here in whole steps. A change is welcome all the
same: open an issue or a discussion with what you found, or a pull request against `main`. It is
read, taken into the work, and comes out with the next step, credited in its commit.

## What helps most

- **Answers from experience:** the [questions](README.md#help-us) on the main page, for who
  plays, who runs an arena and who builds things.
- **Mistakes:** a number that does not hold, a part that does not do what a page says, two pages
  that say each something else.
- **What nobody here has tried:** UWB anchors that keep one clock by radio, a black paint that lets
  infrared through, how a matt plate shines from its edges. What is open, stands in the
  [README](README.md#open).

## The pages

- **One page owns each fact.** A change goes into the page that owns it; another page may repeat
  it, never contradict it.
- **A page states the design alone:** what is, not what was or what else was weighed. What was
  set aside and why goes into [`WHY.md`](WHY.md); what is not yet decided into
  the README, [*Open*](README.md#open).
- **Every fact cites its source:** the datasheet with its revision, the standard, the paper, a
  measurement, a script in `calc/`; and gives the figure as the source gives it.
- **The form:** English; the decimal point, a space between thousands and before the unit (3.2 V,
  12 000 mAh); lines of 100 characters at most outside tables and links.
- **Prices are rough,** only an idea of what a thing costs: a part's price beside the part, with
  where it comes from, and what a whole unit costs in the README once it is known; a price that
  decides a choice stays in `WHY.md`. No stock: it changes faster than the pages.
- **The languages go together:** a change to `README.md` is made in `README.cs.md` and
  `README.ru.md` too, in the same place; every other page `X.md` has its Czech `X.cs.md` and its
  Russian `X.ru.md` beside it, with the same headings in the same order. Who does not speak one of
  them, says so, and it is added.
- **Links hold:** relative links and `#anchors` keep working; a moved section takes its links with
  it.
- **What is drawn or listed by a script, is changed in the script:** the pictures by
  `tools/blocks.py`, `tools/tower.py`, `tools/circuits.py`, `tools/plan.py`, `tools/light.py` and
  those in `tools/armour/`, the lists of parts by `tools/parts.py`, the registers by
  `tools/registers.py`, the questions by `tools/questions.py`, the
  Czech and the Russian pictures by `tools/czech.py`; the Czech words of the lists and where the
  links of both lead are in `tools/cesky.py`, the Russian words in `tools/russky.py`. Each has
  `--check`, which tells whether the page still agrees with it; only those in `tools/armour/` have
  not.

## The code

There is no firmware yet. The scripts in `calc/` reckon the numbers of the pages, those in `tools/`
draw the pictures and write the lists; they want Python 3, most of `calc/` NumPy too. Nothing has
run on hardware.

## Licence

By contributing you agree that your contribution is licensed as the repository is: the software
under the MIT licence ([`LICENSE`](LICENSE)); the hardware design, the pages and the pictures under
the CERN-OHL-P v2 ([`LICENSE-HW`](LICENSE-HW)).

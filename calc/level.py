"""How strong the lights are by their parts' sheets: from how far a blast is seen, and the current of a gun's LED for a
plate that gathers the shot.

python3 level.py
    some seconds, needs numpy; the plate is that of pane.py, the gun's four flashes those of its LEVELS

A calculation, nothing is measured. The curves are read from the graphs of the sheets, so within some 5 %.
"""

import blast
import lens
import numpy as np
import pane
import plates

# one LED of an explosive, W of light at 100 mA: SFH 4240 (version 1.5: 55 mW typically, its intensity 11 to 28 mW/sr
# with 18 typically); XL-2835IR-T202 by its sheet, 30 mW/sr and 120 degrees; the same by 3.4 mW at 20 mA (plates.py)
ONE = {
    "SFH 4240, a usual piece": blast.FLUX,
    "SFH 4240, the weakest": blast.FLUX * 11 / 18,
    "XL-2835IR-T202 by its sheet": 0.030 * np.pi,
    "XL-2835IR-T202 as a strip's LED was measured": 0.017,
}
MORE = {"100 mA": 1, "200 mA": 1.9}  # the light by the current, SFH 4240, page 5
USUAL = 0.12e-3  # W/m2 that a usual sensor wants
# SFH 4725AS A01 (version 1.2, page 5): A, the light against that at 1 A, V
AMPS = np.array([0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 1.5])
LIGHT = np.array([0.0072, 0.0165, 0.045, 0.095, 0.2, 0.51, 1, 1.47])
VOLTS = np.array([2.24, 2.28, 2.34, 2.40, 2.47, 2.56, 2.65, 2.75])
OHM, CELLS = 10, 5.4  # at the LED; V, what the converter still gives from empty cells
SUN = 12  # times more light does the sensor want under a plate in the full sun (82667, figure 6)


if __name__ == "__main__":
    straight, by, place = pane.reaches((pane.THICK, pane.DEEP, True, pane.FLAT))
    share = pane.lobe(True, straight) + pane.SEEN / np.pi * by
    print(f"the blast of {blast.LEDS} LEDs is seen in front from so many m: bare, in a plate ({share:.2f} of the light)")
    for name, flux in ONE.items():
        for amps, more in MORE.items():
            light = blast.LEDS * flux * more / 4 / np.pi
            said = (f"{np.sqrt(light / w):.0f}, {np.sqrt(light * share / w):.0f}" for w in (pane.NEEDS, USUAL))
            print(f"    {name}, {amps}: " + "; a usual sensor ".join(said))
    for volts in (6, 12):  # eleven pieces of the ready strip, three LEDs with 330 ohm each
        amps = plates.light(volts, lens.DROP)[0]
        light = blast.LEDS * 3.4e-3 * amps / 0.02
        said = (f"{np.sqrt(light * s / 4 / np.pi / pane.NEEDS):.1f}" for s in (1, share))
        print(f"    as many LEDs of the ready strip at {volts} V, {1e3 * amps:.1f} mA, {1e3 * light:.0f} mW: " + ", ".join(said))
    times = pane.BEAM / pane.NEEDS * place.mean()
    print(f"the whole dot on a plate gives its sensor {times:.0f} times what it wants at 1 A; the four flashes:")
    for name, k in (("in a hall", 1), ("in the full sun", SUN)):
        wanted = [k / x / times for x in pane.LEVELS["four times, weaker and weaker"]]
        amps = np.exp(np.interp(np.log(wanted), np.log(LIGHT), np.log(AMPS)))
        volts = np.interp(np.log(amps), np.log(AMPS), VOLTS)
        print(f"    {name}: " + ", ".join(f"{1e3 * a:.0f} mA at {v:.2f} V" for a, v in zip(amps, volts)), end="")
        print(f"; with {OHM} ohm " + ", ".join(f"{v + a * OHM:.2f}" for a, v in zip(amps, volts)) + " V")
    print(f"with {OHM} ohm the LED gets {1e3 * (CELLS - 2.5) / OHM:.0f} mA at the most from {CELLS} V")

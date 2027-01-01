"""Do the chosen cells give what every thing may ask of them, and how long do they charge?

python3 cells.py

The cells by their sheets (PARTS.md, Cells), the loads by the sheets of the parts, each at the most and
all at once. Nothing is measured.
"""

EMPTY, NOMINAL = 2.8, 3.2  # V a cell
PASSED = 0.9  # of what comes in or goes through a converter
MOTOR, WRIST, PART, MAIN = 0.12, 0.03, 0.05, 0.15  # A from the 4.0 V; the processor of a part is a guess
EYES = 7 * 32 * 0.45e-3  # A, the most sensors that a suit bears (82667)
FLASH, HELMET = 1.6, 0.35  # A straight from the cells: the white flash; UWB with a motor
BLAST = 2.2, 5.1  # A and V of an explosive's infrared LEDs while they are lit, eleven rows at 200 mA; the white flash comes after
STRIP = 7.5  # A, should the suit shine: what its LEDs take while it blinks with the strip that takes the most (plate.py)


def from_cells(amps, count):  # what is taken from the 4.0 V, seen at the cells when they are empty
    return 4.0 * amps / PASSED / (count * EMPTY)


suit = HELMET + from_cells(7 * PART + EYES + 5 * MOTOR + 2 * WRIST + MAIN, 2)  # the head's motor is in HELMET
small = max(FLASH, BLAST[0] * BLAST[1] / PASSED / (2 * EMPTY)) + from_cells(MOTOR + 0.13, 2)  # and the motor, UWB, the processor
THINGS = {  # cells in a row, Ah, A for good, mOhm at 1 kHz, A asked, the charging in C at the most
    "an explosive, which takes more than a gun: FBTECH IFR18650": (2, 2, 6, 30, small, 0.5),
    "the suit: FBTECH 26700": (2, 5, 15, 25, suit, 0.5),
    "the suit, should it shine": (2, 5, 15, 25, suit + STRIP, 0.5),
    "the tower: EVE C40": (3, 20, 60, 3, 10.8, 0.5),
}
for name, (count, ah, gives, ohms, asks, rate) in THINGS.items():
    assert asks < gives
    drop = asks * count * ohms * 2 / 1e3  # to direct current a cell has some twice what it has at 1 kHz
    watts = rate * ah * count * NOMINAL
    hours = [ah * count * NOMINAL / min(volts * PASSED, watts) for volts in (12, 9, 5)]
    print(f"{name}: asked {asks:.1f} A of {gives}, {drop:.1f} V lost in them; full in "
          + ", ".join(f"{h:.1f} h from {v} V" for h, v in zip(hours, (12, 9, 5))))

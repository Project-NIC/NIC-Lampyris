"""The clock of the suit: a pulse for every bit of the light, a wide one before the frame of the player's own window.

python3 clock.py

The helmet's nRF52833 makes it by its PWM from a table in its memory, without the program (its product specification,
the chapter of the PWM, DECODER.LOAD = WaveForm). A calculation, nothing is measured.
"""

CYCLE, TICK = 0.0625, 16e6  # s, one of UWB; Hz, the nRF52833's PWM
CARRIER = 280  # ticks, a period of the carrier of 57.1 kHz; six are a bit of a device, three one of a suit that shines
RATES = {"a suit that shines": 3 * CARRIER, "a gun that shines": 6 * CARRIER}
SHORT, WIDE = 10, 30  # us, the two pulses; both end just where a bit begins
BOARDS, ACROSS, SERIES = 8, 2000, 10  # THVD1424s on the pair; ohm across it at each, and in each wire
ROWS, ROW, EACH = 9, 0.100, 3  # of an arm: rows of LEDs, A in a row, LEDs in a row
LED, OHM, CELLS, GOOD = 1.35, 6.8, 6.4, 0.88  # V of an LED at 100 mA, the resistor of a row, V, the converter's share

if __name__ == "__main__":
    for name, each in RATES.items():
        pulses, left = divmod(round(TICK * CYCLE), each)
        print(
            f"{name}: a pulse every {each} ticks, {each / TICK * 1e6:.1f} us; {pulses} in a cycle and {left} ticks, "
            f"{left / TICK * 1e6:.0f} us, of quiet; the table takes {pulses * 8} bytes"
        )
    print(f"by one tick more or less in a cycle the clock moves by {1e6 / TICK / CYCLE:.0f} ppm")
    print(f"{BOARDS} times {ACROSS} ohm across the pair are {ACROSS / BOARDS:.0f} ohm; THVD1424 is given for 54")
    volts, amps = EACH * LED + ROW * OHM, ROWS * ROW
    print(f"an arm while it shines: {amps:.1f} A at {volts:.1f} V, from the cells {amps * volts / GOOD / CELLS:.2f} A")
    mean = 1e3 * amps * volts / GOOD / CELLS * 3 / 1190
    print(f"    it shines in 3 bits of the 1190 of a cycle, so on average {mean:.1f} mA")

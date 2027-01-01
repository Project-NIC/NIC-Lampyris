"""How near a magnet has to be to a DRV5032ZE for it to work, on the axis of a round one.

The equation for a cylinder is from the sensor's sheet (SLVSDC7H, 8.2.1.2), the thresholds from its
6.6. Nothing is measured.
"""

from math import sqrt

BR = 1170  # mT, neodymium N35: the usual low end of the grade, from no sheet yet
ON, OFF = 63, 30  # mT: over this it surely sees the magnet, under this it surely lets it go


def field(d, t, z):  # mm: the diameter, the thickness, the distance from the face
    r = d / 2
    return BR / 2 * ((t + z) / sqrt(r * r + (t + z) ** 2) - z / sqrt(r * r + z * z))


for d, t in ((5, 3), (6, 3), (6, 6), (8, 3), (10, 3)):
    near = max(z / 10 for z in range(300) if field(d, t, z / 10) >= ON)
    far = min(z / 10 for z in range(300) if field(d, t, z / 10) <= OFF)
    print(f"{d} x {t} mm: seen up to {near:.1f} mm, let go from {far:.1f} mm")

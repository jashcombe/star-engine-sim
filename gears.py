"""Gear trains for the Star Engine model.

Everything turns from one input, the year gear, at one revolution per
tropical year. Each train is a product of tooth ratios, so every pointer
turns at an exact fraction of that one crank. That is how the Antikythera
mechanism does it, and how I think this one did.
"""

from fractions import Fraction


def train(*pairs):
    """Revolutions of the last gear per revolution of the first, for a
    chain of (driver, driven) tooth counts."""
    r = Fraction(1)
    for driver, driven in pairs:
        r *= Fraction(driver, driven)
    return r


# The input: one turn a year.
SUN = Fraction(1)

# The moon: 254 sidereal months in 19 years. Same teeth as Antikythera
# (b2 64, c1 38, c2 48, d1 24, d2 127, e2 32).
MOON = train((64, 38), (48, 24), (127, 32))

# Saros: 223 lunar months on a four-turn spiral.
SAROS = train((64, 38), (53, 96), (27, 223), (188, 53), (30, 54))
SAROS_TURNS = 4
SAROS_MONTHS = 223

# Metonic: 235 lunar months in 19 years, on a five-turn spiral.
METONIC = train((64, 38), (53, 96), (15, 53))
METONIC_TURNS = 5
METONIC_MONTHS = 235

# The planets, from the Babylonian period relations (revolutions in so
# many years). Mean motions only: no anomaly, no retrograde.
MERCURY = train((191, 46))  # 191 in 46 years
VENUS = train((52, 32))  # 13 in 8 years
MARS = train((42, 79))  # 42 in 79 years
JUPITER = train((21, 83), (20, 60))  # 7 in 83 years
SATURN = train((24, 59), (10, 120))  # 2 in 59 years

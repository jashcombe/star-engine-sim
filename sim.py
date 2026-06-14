#!/usr/bin/env python3
"""The Star Engine, as a gear model.

Turn the crank to a date and read the pointers.
"""

import argparse
import math

import gears

J2000 = 2451545.0  # 2000 January 1, noon: where the pointers start
YEAR_DAYS = 365.2422

# Pointer angles at J2000 (mean longitudes, degrees).
START = {
    "sun": 280.460,
    "moon": 218.316,
    "mercury": 252.251,
    "venus": 181.980,
    "mars": 355.433,
    "jupiter": 34.351,
    "saturn": 50.077,
}

SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra",
         "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]

SYNODIC_MONTH_YEARS = 19 / 235  # what the trains assume


def julian_day(year, month, day):
    """Julian day at noon. Julian calendar before 1582-10-15, Gregorian
    after. Astronomical years: 1 BC is 0, 2 BC is -1."""
    if month <= 2:
        year -= 1
        month += 12
    gregorian = (year, month, day) >= (1582, 10, 15)
    b = 0
    if gregorian:
        a = math.floor(year / 100)
        b = 2 - a + math.floor(a / 4)
    return (math.floor(365.25 * (year + 4716)) + math.floor(30.6001 * (month + 1))
            + day + b - 1524.5 + 0.5)


def parse_date(text):
    sign = -1 if text.startswith("-") else 1
    y, m, d = text.lstrip("-").split("-")
    return sign * int(y), int(m), int(d)


def pointer(name, rate, years):
    return (START.get(name, 0.0) + 360.0 * float(rate) * years) % 360.0


def sign_of(angle):
    return SIGNS[int(angle // 30) % 12]


def run(date, ring=None):
    years = (julian_day(*date) - J2000) / YEAR_DAYS
    y, m, d = date
    print(f"Star Engine model, {y}-{m:02d}-{d:02d}")
    sun = pointer("sun", gears.SUN, years)
    moon = pointer("moon", gears.MOON, years)
    print(f"  sun      {sun:6.1f}  {sign_of(sun)}")
    phase = (moon - sun) % 360.0
    print(f"  moon     {moon:6.1f}  {sign_of(moon)}, day {phase / 360 * 29.53:4.1f} of the month")
    months = years / SYNODIC_MONTH_YEARS
    m_turns = float(gears.METONIC) * years
    print(f"  metonic  month {int(months % gears.METONIC_MONTHS) + 1} of {gears.METONIC_MONTHS}"
          f" (turn {int(m_turns % gears.METONIC_TURNS) + 1} of {gears.METONIC_TURNS})")
    s_turns = float(gears.SAROS) * years
    print(f"  saros    month {int(s_turns / gears.SAROS_TURNS * gears.SAROS_MONTHS % gears.SAROS_MONTHS) + 1}"
          f" of {gears.SAROS_MONTHS} (turn {int(s_turns % gears.SAROS_TURNS) + 1} of {gears.SAROS_TURNS})")
    for name in ("mercury", "venus", "mars", "jupiter", "saturn"):
        a = pointer(name, getattr(gears, name.upper()), years)
        print(f"  {name:8} {a:6.1f}  {sign_of(a)}")


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--date", default="2026-01-01", help="YYYY-MM-DD; astronomical years, so 7 BC is --date=-6-01-01")
    args = p.parse_args()
    run(parse_date(args.date))


if __name__ == "__main__":
    main()

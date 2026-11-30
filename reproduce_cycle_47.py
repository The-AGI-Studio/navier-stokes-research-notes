"""Check the rational constants in the terminal-collar cancellation."""

import argparse
from fractions import Fraction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--omit-pressure", action="store_true")
    args = parser.parse_args()

    decay = Fraction(1, 20)
    h = decay / 1000
    a = Fraction(1, 2) + h
    assert h == Fraction(1, 20000) and a < 1

    radial_mass = h / (2 * h)
    pressure_mass = 0 if args.omit_pressure else a / (1 + 2 * h)
    endpoint_axial_factor = 2 * (radial_mass - pressure_mass)
    print(f"Normalized endpoint axial factor: {endpoint_axial_factor}.")
    if endpoint_axial_factor != 0:
        raise SystemExit("The pure-power axial terms do not cancel.")

    gain = Fraction(2, 8)
    factor = 4 * a * gain
    assert gain == Fraction(1, 4) and factor == a
    ratio_cap = 4 * decay * h**6 / 219700
    assert ratio_cap == Fraction(1, 70304000000000000000000000000000)
    assert ratio_cap < Fraction(1, 10**31)
    assert 2 * ratio_cap**2 < Fraction(2, 10**62) < 2
    print(f"Ratio cap per cubed distance to the endpoint: {ratio_cap}.")


if __name__ == "__main__":
    main()

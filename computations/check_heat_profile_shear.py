"""Check rational bounds for the heat-profile shear and cone."""

import argparse
from fractions import Fraction


def heat_cap(h: Fraction, radius: int) -> Fraction:
    m = (1 + h) * Fraction(2, radius)
    denominator = 1 - h * m
    assert denominator > 0
    return m / denominator


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius-eight", action="store_true")
    args = parser.parse_args()

    h_cap = Fraction(1, 20000)
    cap = heat_cap(h_cap, 16)
    smaller_radius_cap = heat_cap(h_cap, 8)
    shear_margin = 2 - 2 * Fraction(1, 7) - 2 * Fraction(9, 50)
    ratio_cap = Fraction(3, 20 * 219700 * 20000**6)
    cone_cap = 2 * h_cap * Fraction(1, 10**31)**2

    assert cap == Fraction(400020000, 3199979999) < Fraction(1, 7)
    assert smaller_radius_cap == Fraction(400020000, 1599979999) > Fraction(1, 4)
    assert shear_margin == Fraction(237, 175) > Fraction(4, 3)
    assert 0 < ratio_cap < Fraction(1, 10**31)
    assert cone_cap == Fraction(1, 10**66) < 2

    radius, active_cap = (8, smaller_radius_cap) if args.radius_eight else (16, cap)
    print(f"radius {radius}: heat loss cap per h = {active_cap}")
    if active_cap >= Fraction(1, 4):
        print("rejected: upper bound exceeds the quarter-margin at radius 8")
        return 1

    print(f"shear margin per h: {shear_margin}")
    print(f"physical stress ratio cap: {ratio_cap}")
    print("second stress inequality: left side < 10^-66 < 2")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

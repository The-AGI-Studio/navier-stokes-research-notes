"""Check the rational constants in the terminal heat-profile comparison."""

import argparse
from fractions import Fraction


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-larger-angular-floor", action="store_true")
    args = parser.parse_args()

    angular_floor = Fraction(1, 2)
    taper_coefficient = Fraction(2, 8)
    axial_coefficient = 3 * taper_coefficient
    ratio_coefficient = axial_coefficient / angular_floor
    lambda_cap = Fraction(1, 20)
    h_cap = lambda_cap / 1000
    reference_cap = lambda_cap * h_cap**6 / 219700
    ratio_cap = 2 * ratio_coefficient * reference_cap
    half_unit_cap = ratio_cap * Fraction(1, 2)**3

    assert taper_coefficient == Fraction(1, 4)
    assert axial_coefficient == Fraction(3, 4)
    assert ratio_coefficient == Fraction(3, 2)
    assert h_cap == Fraction(1, 20000)
    assert ratio_cap == Fraction(3, 20 * 219700 * 20000**6)
    assert ratio_cap < Fraction(1, 10**31)
    assert half_unit_cap == Fraction(3, 160 * 219700 * 20000**6)

    print(f"normalized angular floor: {angular_floor}")
    print(f"axial coefficient before division: {axial_coefficient}")
    print(f"ratio coefficient before amplitude cap: {ratio_coefficient}")
    print(f"last-unit ratio cap: {ratio_cap}")
    print(f"half-unit ratio cap: {half_unit_cap}")

    requested_floor = Fraction(3, 4) if args.require_larger_angular_floor else angular_floor
    if angular_floor < requested_floor:
        print(f"rejected: the retained term tends to {angular_floor}, below {requested_floor}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

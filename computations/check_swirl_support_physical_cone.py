"""Check the rational constants with radius written as k*P/(m*lambda)."""

import argparse
from fractions import Fraction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smaller-radius", action="store_true")
    args = parser.parse_args()
    coefficient = 10**9 if args.smaller_radius else 10**10
    reference_ratio = Fraction(1, 100)

    # The bounds use P >= 1, m <= 1, lambda <= 1/20 and e_* <= P.
    relative_swirl = Fraction(86400, coefficient)
    relative_angular = Fraction(2 * 5_000_000, coefficient)
    axial_numerator = Fraction(2 * 4_017_632, coefficient)
    axial_error = 2 * (
        axial_numerator + reference_ratio * (relative_swirl + Fraction(5, 4) * relative_angular)
    )
    print(f"Radius coefficient: {coefficient}; axial error ceiling: {axial_error}")
    if axial_error >= Fraction(1, 400):
        parser.exit(1, "Rejected: the axial error ceiling exceeds the 1/400 allowance.\n")

    assert coefficient >= max(1_244_160_000, 32)
    assert 2 * (2_138_418 + 2 * 86400) < 5_000_000
    assert relative_swirl < Fraction(1, 100_000)
    assert relative_angular <= Fraction(1, 1000)
    assert axial_numerator < Fraction(1, 1000)
    assert (1 - relative_angular) / 2 >= Fraction(1, 4)
    assert reference_ratio + Fraction(1, 400) == Fraction(1, 80)

    angular_floor = 8
    shear_ceiling = 2 + Fraction(3, 20)
    assert angular_floor - shear_ceiling > 5
    assert Fraction(shear_ceiling, angular_floor) < Fraction(1, 2)
    axial_left_ceiling = Fraction(3, 20 * 80**2)
    assert axial_left_ceiling < Fraction(1, 2)
    print(f"Angular margin > 5; normalized axial left side <= {axial_left_ceiling}, right side > 1/2.")


if __name__ == "__main__":
    main()

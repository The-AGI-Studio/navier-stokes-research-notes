"""Check the rational comparisons at the entrance of the second heat patch."""

import argparse
from fractions import Fraction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-cone", action="store_true")
    args = parser.parse_args()

    # The factored schedule has n >= 80. The note gives the monotonic bounds.
    exponent_floor = 80
    radius = 10**12
    assert 110 * 61 < 2**13 and 13 + exponent_floor // 4 <= exponent_floor
    decay_exponent = 40 * Fraction(9, 10)
    assert decay_exponent == 36 and decay_exponent - 1 > 1

    angular_upper = 3 * radius * Fraction(1, 2**exponent_floor)
    angular_margin_upper = angular_upper - 2
    assert angular_margin_upper < -1

    # The odd/even symmetries stated in the note give J_c = 0 at eta = 0.
    axial_stress = Fraction(0)
    axial_margin_lower = 2 * angular_margin_upper**2 - axial_stress**2
    assert axial_margin_lower > 2

    print(f"R = {radius}; P_c <= {angular_upper} < 1")
    print("P_c - v_s < -1: the first physical inequality fails.")
    print("Axial left side = 0, right side > 2: the second passes at this point.")
    if args.require_cone:
        parser.exit(1, "Rejected: the first physical inequality fails at the patch entrance.\n")


if __name__ == "__main__":
    main()

"""Check the rational constants for Cycle 40 and reject the oversized cone input."""

from argparse import ArgumentParser
from fractions import Fraction


def require(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()

    scale = Fraction(1, 20)
    h_cap = scale / 1000
    require(Fraction(1, 2) >= Fraction(3, 4) / 1000, "The plateau decay is too weak.")

    height_derivative = 60 * 324
    squared_derivative = 4 * height_derivative
    one_tail_derivative = Fraction(1, 2) * Fraction(3, 5) * squared_derivative
    require((squared_derivative, one_tail_derivative) == (77760, 23328),
            "The derivative integrals exceed the reported constants.")
    axial_cap = Fraction(4, 3) + 1 + 2 * h_cap + 2 * one_tail_derivative * scale**6
    require(axial_cap == Fraction(7002487, 3000000) < Fraction(5, 2),
            "The axial term exceeds the proposed ceiling.")

    swirl_coefficient = Fraction(48, 240 * 13**3)
    relative_swirl_cap = swirl_coefficient * scale
    require(relative_swirl_cap == Fraction(1, 219700), "The swirl cap differs.")
    ratio_coefficient = Fraction(5, 2) / Fraction(499, 500)
    require(ratio_coefficient == Fraction(1250, 499) < 3, "The ratio rounding is too small.")
    ratio_cap = 3 * relative_swirl_cap
    require(ratio_cap == Fraction(3, 219700), "The rounded ratio cap differs.")

    a = 2 + 3 * scale
    require(a > 2, "The first cone inequality fails.")
    clean = (a - 2) * ratio_cap**2
    oversized = (a - 2) * 4**2
    require(clean == Fraction(27, 965361800000) < Fraction(1, 10**10), "The margin differs.")
    require(oversized == Fraction(12, 5) > 2, "The negative control did not cross the threshold.")
    print(f"PASS: each tail derivative {one_tail_derivative}, axial coefficient {axial_cap} < 5/2")
    print(f"PASS: ratio below {ratio_cap}, second cone bound {clean}")
    cone_value = oversized if args.failing_control else clean
    require(cone_value < 2, f"The oversized cone value {cone_value} is above 2.")


if __name__ == "__main__":
    main()

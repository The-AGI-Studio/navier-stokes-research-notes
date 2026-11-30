"""Check the rational budgets for Cycle 42 and reject equality at the cone limit."""

from argparse import ArgumentParser
from fractions import Fraction


def require(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()

    scale_cap = Fraction(1, 20)
    h_cap = scale_cap / 1000
    angular_factor = 1 - Fraction(1, 1000)
    final_plateau_length = 1 - Fraction(3, 20)
    hold_growth = 1 - h_cap
    require(final_plateau_length == Fraction(17, 20), "The last bump endpoint differs.")
    require(angular_factor == Fraction(999, 1000) > 0, "The angular coefficient differs.")
    require(hold_growth == Fraction(19999, 20000) > 0, "The hold growth differs.")

    radial_cap = 2 / Fraction(3, 2)
    pressure_cap = 1 + 2 * h_cap
    require(pressure_cap == Fraction(10001, 10000) < radial_cap == Fraction(4, 3),
            "The axial budget does not select the radial cap.")
    ratio_factor = radial_cap / angular_factor
    ratio_cap = Fraction(3, 2) * Fraction(1, 219700)
    require(ratio_factor == Fraction(4000, 2997) < Fraction(3, 2),
            "The rounding for the ratio is too small.")
    require(ratio_cap == Fraction(3, 439400), "The uniform ratio cap differs.")

    a = 2 - 2 * (-1)
    cone_cap = (a - 2) * ratio_cap**2
    require(a == 4 and a > 2, "The hold shear differs.")
    require(cone_cap == Fraction(9, 96536180000) < Fraction(1, 10**10),
            "The second cone expression exceeds the reported bound.")
    boundary = (a - 2) * 1**2
    require(boundary == 2, "The boundary control differs.")
    print(f"PASS: angular coefficient {angular_factor}, hold growth at least {hold_growth}")
    print(f"PASS: axial cap {radial_cap}, ratio below {ratio_cap}, cone bound {cone_cap}")
    tested = boundary if args.failing_control else cone_cap
    require(tested < 2, f"The second cone value {tested} does not satisfy the strict limit.")


if __name__ == "__main__":
    main()

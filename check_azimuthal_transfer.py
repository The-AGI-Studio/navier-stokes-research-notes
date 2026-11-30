"""Check sufficient component errors for the azimuthal part of (B.19)."""

import argparse
from fractions import Fraction

from check_axis_profile_bound import PAPER_ENDPOINT, partial_sum
from check_azimuthal_derivative import LOWER_ENDPOINT, SHEAR_TARGET, derivative_sum

EXIT_TARGET = Fraction(11, 5)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative", action="store_true", help="give the two components adverse errors of 1/10")
    args = parser.parse_args()

    if args.negative:
        # t = z/2 is inside the azimuthal interval, and odd sums bound below.
        t = Fraction(199, 100)
        error = Fraction(1, 10)
        f_lower = partial_sum(t, 9)
        g_lower = derivative_sum(t, 9)
        maximum_slack = -2 * g_lower - (SHEAR_TARGET - 2) * f_lower - (2 + SHEAR_TARGET) * error
        print(f"t={t}; lower bound for perturbed profile: {f_lower + error}")
        print(f"perturbed cross-multiplied shear slack < {maximum_slack}")
        if f_lower + error > 0 and maximum_slack < 0:
            print("FAIL: synthetic perturbed data miss the target p1 > 2.3")
            return 1
        print("ERROR: negative control was inconclusive")
        return 2

    f_floor = partial_sum(PAPER_ENDPOINT / 2, 3)
    g_ceiling = derivative_sum(LOWER_ENDPOINT, 4)
    slack = -2 * g_ceiling - (SHEAR_TARGET - 2)
    component_error = Fraction(1, 60)
    cost = (2 + SHEAR_TARGET) * component_error
    profile_floor = f_floor - component_error
    remaining = slack - cost
    exit_margin = SHEAR_TARGET - EXIT_TARGET
    print(f"linear slack > {slack}; equal error {component_error} costs {cost}")
    print(f"perturbed profile >= {profile_floor}; remaining slack > {remaining}")
    print(f"p1 threshold exceeds the example (B.19) target by {exit_margin}")
    if profile_floor <= 0 or remaining <= 0 or exit_margin <= 0:
        print("FAIL: component errors did not guarantee an azimuthal exit bound")
        return 1
    print("PASS: sufficient component errors for azimuthal exit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

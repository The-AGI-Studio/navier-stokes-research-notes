"""Check the rational budgets in the reference-model swirl correction."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()

    scale = Q(1, 20)
    support = Q(3, 20)
    angular_slope = 1 - scale
    pressure_slope_cap = 1 + 2 * scale
    bump_height = 18 / Q(3, 10)
    bump_slope = 1400 / Q(3, 10)**2
    assert bump_height == 60 and bump_slope < 16000
    assert pressure_slope_cap * support == Q(33, 200) < Q(1, 5)

    gap = 2 * angular_slope
    mu_upper = Q(5, 4)
    inverse_first = mu_upper * (1 + 2 / gap)
    inverse_second = 2 * mu_upper / gap
    assert inverse_first == Q(195, 76) < 3
    assert inverse_second == Q(25, 19) < 3
    quadratic = bump_height * mu_upper
    assert quadratic == 75 and 2 * quadratic == 150

    damping = 1 - scale - Q(1, 10)
    parameter_rate = Q(18, 180) * 2 / damping
    assert damping == Q(17, 20) and 1 / damping < 2
    assert parameter_rate == Q(4, 17) < Q(1, 4)
    assert 30 * angular_slope >= 28
    discrepancy = 2 * 27
    inverse_cap = 3
    coefficients = 2 * inverse_cap * discrepancy
    assert coefficients == 324

    fit = 8 * inverse_cap**2 * (2 * quadratic) * discrepancy
    height = 4 * bump_height * inverse_cap * discrepancy
    slope = 8 * 16000 * inverse_cap * discrepancy
    assert (fit, height, slope) == (583200, 38880, 20736000)
    budgets = (fit * scale**5, height * scale**4, slope * scale**6)
    assert budgets == (Q(729, 4000), Q(243, 1000), Q(81, 250))
    assert all(budget < 1 for budget in budgets)
    print("Fit, height and relative slope caps:", ", ".join(map(str, budgets)))

    test_floor = 1 / mu_upper
    proposed = Q(3, 4) if args.failing_control else Q(inverse_cap)
    if test_floor > proposed:
        print("The inverse cap fails the test right hand side.")
        return 1
    assert max(inverse_first, inverse_second) < proposed
    print(f"Inverse upper cap {proposed}, test lower bound {test_floor}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

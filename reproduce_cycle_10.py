"""Evaluate the conditional coefficient bounds from Cycle 10 in exact arithmetic."""

import argparse
from fractions import Fraction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pressure-bound", type=int, default=1000,
                        help="an assumed upper bound for the axis pressure magnitude at zero")
    parser.add_argument("--failing-control", action="store_true",
                        help="halve the sufficient scale while keeping all other inputs fixed")
    args = parser.parse_args()
    if args.pressure_bound < 250:
        parser.error("the pressure bound must allow P_* >= 10 in Lemma A.5")

    radius_denominator = 1_060_000
    rho_denominator = 8 * radius_denominator
    h_cap = Fraction(1, 100)
    assert Fraction(101, 100) + Fraction(1, radius_denominator) < 2
    assert 3 + 8 * h_cap * 2**2 + Fraction(2, 100) < 4
    assert 9 + 4 * 2**3 + Fraction(5, 100) < 42
    assert 1 - 2 * h_cap * 2**2 > Fraction(1, 2)
    assert 57**2 >= 3200

    pressure_bound = args.pressure_bound
    pressure_profile_bound = 2 * (37 * 9 + 4 * 42 + (5 * 16 + 8 * 4) * pressure_bound)
    assert pressure_profile_bound == 1002 + 224 * pressure_bound
    algebra = 16**2
    coefficient = 5 * 40_000 * 2
    per_term = 80 * (80 * rho_denominator) * algebra**3 * coefficient
    inverse = 3**114
    ball_bound = max(inverse, 40 * pressure_profile_bound) + 1
    remainder_bound = 10 * per_term * ball_bound**2
    lipschitz_bound = 20 * per_term * ball_bound

    scale = inverse * remainder_bound * (1 if args.failing_control else 2)
    shift = Fraction(inverse * remainder_bound, 2 * scale)
    contraction = Fraction(inverse * lipschitz_bound, 2 * scale)
    endpoint_error = shift / 16
    target = Fraction(1, 60)
    print(f"Assumed pressure bound: {pressure_bound}; rho = 1/{rho_denominator}.")
    print(f"Uniform per-term factor: {per_term}; selected scale has {len(str(scale))} digits.")
    print(f"Ball shift <= {shift}; contraction factor <= 1/{contraction.denominator}.")
    print(f"Endpoint error bound: {endpoint_error}; target: {target}.")
    if shift > 1 or contraction >= 1 or endpoint_error > target:
        print("FAIL: the derived estimates do not certify the endpoint tolerance.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
